// The work of making a mesh's coarser copies (see lod.js), on plain arrays.
//
// It is done in a worker of its own, off the page: copying out and welding a
// battleship that has just been hit is a fifth of a second, and even cut up it
// took frames with it. The worker is made out of this function's own source,
// so EVERYTHING IT USES IS INSIDE IT: nothing imported, nothing from outside.
// Where there can be no worker, lod.js runs the same function here, a few
// milliseconds at a time.
//
// What it is given: { attrs: [{ name, array, itemSize, normalized, count }],
// index, box: [x0, y0, z0, x1, y1, z1], radius, cells, shrink }, and `only`, one
// of the cells, where just that copy of it is wanted again; `paints`, where it is
// to be looked at close to, keeps corners of different colours apart.

export function lodWork() {
  // A fingerprint of a buffer's whole contents, for finding the same buffer on
  // another ship.
  function hashArray(h, arr) {
    const n = arr.length;
    const u = new Uint32Array(arr.buffer, arr.byteOffset, (arr.byteLength / 4) | 0);
    for (let i = 0; i < u.length; i++) h = Math.imul(h ^ u[i], 16777619);
    // Whatever does not fill a whole word.
    const tail = arr.byteLength % 4;
    if (tail) {
      const b = new Uint8Array(arr.buffer, arr.byteOffset + arr.byteLength - tail, tail);
      for (let i = 0; i < tail; i++) h = Math.imul(h ^ b[i], 16777619);
    }
    return Math.imul(h ^ n, 16777619);
  }

  function fingerprint(g) {
    let h1 = 2166136261;
    let h2 = 0x9747b28c;
    const parts = [];
    for (const a of g.attrs.slice().sort((p, q) => (p.name < q.name ? -1 : p.name > q.name ? 1 : 0))) {
      parts.push(a.name, a.itemSize, a.normalized ? 1 : 0, a.array.constructor.name, a.count);
      h1 = hashArray(h1, a.array);
      h2 = hashArray(h2 ^ a.count, a.array);
    }
    if (g.index) {
      parts.push('i', g.index.length, g.index.constructor.name);
      h1 = hashArray(h1, g.index);
      h2 = hashArray(h2 ^ 77, g.index);
    }
    return `${parts.join(':')}#${h1 >>> 0}.${h2 >>> 0}`;
  }

  // The direction a normal is binned in: five steps on each axis, which is
  // about twenty degrees either side.
  function bin(nx, ny, nz) {
    const qx = Math.round((nx + 1) * 2);
    const qy = Math.round((ny + 1) * 2);
    const qz = Math.round((nz + 1) * 2);
    return (qx * 5 + qy) * 5 + qz;
  }

  /**
   * `g` welded in cubes `c` on a side: one position for each cube, shared by
   * everything in it so no seam opens, and within the cube one vertex for each
   * way its faces look.
   */
  function* cluster(g, c) {
    const P = g.attrs.find((a) => a.name === 'position');
    const N = g.attrs.find((a) => a.name === 'normal') || null;
    const others = g.attrs.filter((a) => a !== P && a !== N);
    const n = P.count;
    const p = P.array;
    const nrm = N ? N.array : null;
    const C = g.paints ? g.attrs.find((a) => a.name === 'color' && a.itemSize >= 3) : null;
    const col = C ? C.array : null, cs = C ? C.itemSize : 0;
    const full = !C || !C.normalized ? 1 : col instanceof Uint8Array ? 255 : col instanceof Uint16Array ? 65535 : 127;
    const shade = (v) => Math.min(8, Math.round(Math.sqrt(Math.max(0, v / full)) * 8));
    const [ox, oy, oz, hx, hy, hz] = g.box;
    const nx = Math.floor((hx - ox) / c) + 1;
    const ny = Math.floor((hy - oy) / c) + 1;
    const nz = Math.floor((hz - oz) / c) + 1;
    if (nx * ny * nz * (C ? 729 : 1) > 2 ** 53 || n * 128 > 2 ** 31) return null;

    // Which cube each vertex is in, and which vertex of the copy it becomes:
    // two open-addressed tables, because a Map keyed on numbers was most of the
    // time this took.
    const cellOf = new Int32Array(n);
    const outOf = new Int32Array(n);
    let cap = 1;
    while (cap < n * 2) cap <<= 1;
    const mask = cap - 1;
    const ck = new Float64Array(cap).fill(-1);
    const cv = new Int32Array(cap);
    const ok = new Int32Array(cap).fill(-1);
    const ov = new Int32Array(cap);
    let nCells = 0;
    let nOut = 0;
    const cellSum = new Float64Array(n * 4);
    for (let i = 0; i < n; i++) {
      const x = p[i * 3], y = p[i * 3 + 1], z = p[i * 3 + 2];
      const ix = Math.floor((x - ox) / c), iy = Math.floor((y - oy) / c), iz = Math.floor((z - oz) / c);
      let key = (ix * ny + iy) * nz + iz;
      let h = Math.imul(ix, 73856093) ^ Math.imul(iy, 19349663) ^ Math.imul(iz, 83492791);
      if (col) {
        const s = (shade(col[i * cs]) * 9 + shade(col[i * cs + 1])) * 9 + shade(col[i * cs + 2]);
        key = key * 729 + s;
        h ^= Math.imul(s + 1, 40503);
      }
      h &= mask;
      while (ck[h] !== -1 && ck[h] !== key) h = (h + 1) & mask;
      let ci;
      if (ck[h] === -1) { ck[h] = key; ci = cv[h] = nCells++; } else ci = cv[h];
      cellOf[i] = ci;
      cellSum[ci * 4] += x; cellSum[ci * 4 + 1] += y; cellSum[ci * 4 + 2] += z; cellSum[ci * 4 + 3]++;
      const b = nrm ? bin(nrm[i * 3], nrm[i * 3 + 1], nrm[i * 3 + 2]) : 0;
      const okey = ci * 128 + b;
      let q = Math.imul(okey, 2654435761) & mask;
      while (ok[q] !== -1 && ok[q] !== okey) q = (q + 1) & mask;
      let oi;
      if (ok[q] === -1) { ok[q] = okey; oi = ov[q] = nOut++; } else oi = ov[q];
      outOf[i] = oi;
      if ((i & 65535) === 65535) yield;
    }
    // The cube's one position, and how far that moved the furthest vertex in it.
    let err = 0;
    for (let i = 0; i < n; i++) {
      const ci = cellOf[i];
      const w = cellSum[ci * 4 + 3];
      const dx = p[i * 3] - cellSum[ci * 4] / w;
      const dy = p[i * 3 + 1] - cellSum[ci * 4 + 1] / w;
      const dz = p[i * 3 + 2] - cellSum[ci * 4 + 2] / w;
      const d2 = dx * dx + dy * dy + dz * dz;
      if (d2 > err) err = d2;
    }
    err = Math.sqrt(err);
    yield;

    // The triangles, less every one welded down to nothing.
    const src = g.index;
    const triN = (src ? src.length : n) / 3;
    const tri = new Uint32Array(triN * 3);
    let t = 0;
    for (let f = 0; f < triN; f++) {
      const a = src ? src[f * 3] : f * 3;
      const b = src ? src[f * 3 + 1] : f * 3 + 1;
      const d = src ? src[f * 3 + 2] : f * 3 + 2;
      const ca = cellOf[a], cb = cellOf[b], cd = cellOf[d];
      if (ca === cb || cb === cd || ca === cd) continue;
      tri[t++] = outOf[a]; tri[t++] = outOf[b]; tri[t++] = outOf[d];
      if ((f & 32767) === 32767) yield;
    }
    if (!t) return null;

    // Each vertex of the copy: its cube's position, and the average of the
    // normals, colours and texture coordinates welded into it.
    const pos = new Float32Array(nOut * 3);
    const outCell = new Int32Array(nOut);
    const cnt = new Float32Array(nOut);
    for (let i = 0; i < n; i++) { outCell[outOf[i]] = cellOf[i]; cnt[outOf[i]]++; }
    for (let o = 0; o < nOut; o++) {
      const ci = outCell[o];
      const w = cellSum[ci * 4 + 3];
      pos[o * 3] = cellSum[ci * 4] / w;
      pos[o * 3 + 1] = cellSum[ci * 4 + 1] / w;
      pos[o * 3 + 2] = cellSum[ci * 4 + 2] / w;
    }
    const out = [{ name: 'position', array: pos, itemSize: 3, normalized: false }];
    const average = (attr) => {
      const s = attr.itemSize;
      const a = attr.array;
      const sum = new Float64Array(nOut * s);
      for (let i = 0; i < n; i++) {
        const o = outOf[i];
        for (let j = 0; j < s; j++) sum[o * s + j] += a[i * s + j];
      }
      const res = new a.constructor(nOut * s);
      const whole = !(a instanceof Float32Array || a instanceof Float64Array);
      for (let o = 0; o < nOut; o++) {
        for (let j = 0; j < s; j++) {
          const v = sum[o * s + j] / cnt[o];
          res[o * s + j] = whole ? Math.round(v) : v;
        }
      }
      return { name: attr.name, array: res, itemSize: s, normalized: attr.normalized };
    };
    if (N) {
      const v = average(N).array;
      // Four signed bytes each rather than three floats: a third of the memory,
      // on the page and on the card, and half a degree is nothing at the
      // distance a copy is drawn from. (Four, so each starts on a whole word.)
      const packed = new Int8Array(nOut * 4);
      for (let o = 0; o < nOut; o++) {
        const l = (Math.hypot(v[o * 3], v[o * 3 + 1], v[o * 3 + 2]) || 1) / 127;
        for (let j = 0; j < 3; j++) packed[o * 4 + j] = Math.round(v[o * 3 + j] / l);
      }
      out.push({ name: 'normal', array: packed, itemSize: 4, normalized: true });
    }
    yield;
    for (const attr of others) { out.push(average(attr)); yield; }
    const idx = nOut < 65536 ? new Uint16Array(t) : new Uint32Array(t);
    idx.set(tri.subarray(0, t));
    return { attrs: out, index: idx, err };
  }

  /** Every copy worth having, finest first. */
  function* levels(g) {
    const out = [];
    if (g.only) {
      const made = yield* cluster(g, g.radius * g.only);
      return made ? [{ ...made, f: g.only }] : [];
    }
    let tris = (g.index ? g.index.length : g.attrs[0].count) / 3;
    for (const f of g.cells) {
      const made = yield* cluster(g, g.radius * f);
      if (!made) continue;
      const n = made.index.length / 3;
      if (n > tris * g.shrink) continue;
      out.push({ ...made, f });
      tris = n;
      if (n < 200) break;
    }
    return out;
  }

  return { fingerprint, levels };
}

/** What the worker does with it: first the fingerprint, and, if nobody has copies of that already, the copies. */
export function lodWorker(work) {
  const { fingerprint, levels } = work();
  let had = null;
  self.onmessage = (e) => {
    const m = e.data;
    try {
      if (m.g) had = m.g;
      if (m.g && !m.make) { self.postMessage({ id: m.id, key: fingerprint(had) }); return; }
      const g = had;
      had = null;
      if (!m.make || !g) return;
      const it = levels(g);
      let r = it.next();
      while (!r.done) r = it.next();
      const hand = [];
      for (const l of r.value) { for (const a of l.attrs) hand.push(a.array.buffer); hand.push(l.index.buffer); }
      self.postMessage({ id: m.id, levels: r.value }, hand);
    } catch (err) {
      had = null;
      self.postMessage({ id: m.id, fault: String(err) });
    }
  };
}
