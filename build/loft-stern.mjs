// A ship's stern plated again whole, keel to deck, from `from` aft to her
// end: for a model whose stern is torn past patching (the Großer Kurfürst's,
// open along her counter either side of her centreline, her insides showing
// from aft and below). At every station (`dz` apart) her section is read off
// her outermost plating with level lines, both sides taken as one (the
// fuller of the two at each height), from her deck edge down to where her
// bottom ends (a reading that jumps in -- a rudder, a skeg -- or out --
// a shaft's bossing -- or none);
// the readings are eased, and she is skinned through them, her bottom
// closed flat to her centreline and her end closed across. Every face of
// hers lying in that skin's band (out from `depth` inside it, between her
// bottom and her deck edge) goes: her deck, rails, rudders, screws, skegs
// and insides deeper in stay as the model has them.
export function loftStern(model, { from, end, dz = 0.5, dy = 0.1, keel = -12, top = 9, depth = 3, out = 0.5, boss = 0.6, K = 72 }) {
  const { P, T } = model;
  const nf = T.length / 3;
  const near = [];
  for (let t = 0; t < nf; t++) {
    const v = [T[t * 3], T[t * 3 + 1], T[t * 3 + 2]];
    if (Math.min(...v.map((i) => P[i * 3 + 2])) > from + 1) continue;
    near.push(v);
  }
  const read = (y, z, s) => {
    let best = null;
    for (const v of near) {
      const a = [P[v[0] * 3], P[v[0] * 3 + 1], P[v[0] * 3 + 2]], b = [P[v[1] * 3], P[v[1] * 3 + 1], P[v[1] * 3 + 2]], c = [P[v[2] * 3], P[v[2] * 3 + 1], P[v[2] * 3 + 2]];
      if ((a[2] < z && b[2] < z && c[2] < z) || (a[2] > z && b[2] > z && c[2] > z)) continue;
      if ((a[1] < y && b[1] < y && c[1] < y) || (a[1] > y && b[1] > y && c[1] > y)) continue;
      const d = (b[1] - a[1]) * (c[2] - a[2]) - (c[1] - a[1]) * (b[2] - a[2]);
      if (Math.abs(d) < 1e-12) continue;
      const u = ((y - a[1]) * (c[2] - a[2]) - (c[1] - a[1]) * (z - a[2])) / d;
      const w = ((b[1] - a[1]) * (z - a[2]) - (y - a[1]) * (b[2] - a[2])) / d;
      if (u < -1e-7 || w < -1e-7 || u + w > 1 + 1e-7) continue;
      const x = a[0] + u * (b[0] - a[0]) + w * (c[0] - a[0]);
      if (x * s <= 0) continue;
      if (best === null || x * s > best) best = x * s;
    }
    return best;
  };
  const both = (y, z) => { const a = read(y, z, 1), b = read(y, z, -1); return a === null ? b : b === null ? a : Math.max(a, b); };
  // Her sections, from her deck edge down.
  if (process.env.LOFTDUMP) for (const z of process.env.LOFTDUMP.split(',').map(Number)) {
    const line = [];
    for (let q = 0; q >= keel; q -= 0.5) { const a = read(q, z, 1), b = read(q, z, -1); line.push(`${q}:${a?.toFixed(2) ?? '-'}/${b?.toFixed(2) ?? '-'}`); }
    console.log(`  dump z ${z}: ${line.join(' ')}`);
  }
  // Her deck edge at each station first, then each one the median of its
  // five neighbours (a climb stopped short by a pocket, or carried up a
  // fitting, is an odd one out).
  const tops = [];
  for (let z = from; z >= end - 1e-6; z -= dz) {
    let y = 0, h = both(0, z);
    if (h === null) {
      for (y = 0; y < top && (h = both(y, z)) === null; y += dy);
      if (h === null) continue;
    }
    let yt = y, ht = h;
    for (let q = y + dy; q < top; q += dy / 2) {
      const r = both(q, z);
      if (r === null || Math.abs(r - ht) > 0.25) break;
      yt = q; ht = r;
    }
    tops.push({ z, yt });
  }
  const topAt = new Map(tops.map((t, i) => {
    const w = tops.slice(Math.max(0, i - 2), i + 3).map((q) => q.yt).sort((a, b) => a - b);
    return [t.z, w[w.length >> 1]];
  }));
  const st = [];
  for (const { z } of tops) {
    let yt = topAt.get(z);
    while (yt > keel && both(yt, z) === null) yt -= dy / 2;
    // Down her side: a reading that is missing, jumps in (a rudder, a skeg,
    // her bottom's end) or out past her narrowest by `boss` (a shaft's
    // bossing) ends her section, unless her side is read again within half
    // a metre below it (a seam the line slipped through).
    const rows = [];
    const ok = (r, last, least) => r !== null && r >= last - Math.max(0.35, 2 * dy) && r <= least + boss;
    let least = Infinity;
    for (let q = yt; q >= keel; q -= dy) {
      const r = both(q, z);
      const last = rows.length ? rows[rows.length - 1][1] : r;
      if (rows.length && !ok(r, last, least)) {
        // Her side carrying on smoothly from this reading below it: this is
        // her (the rows above stood on a ledge); taken.
        let on = r !== null && r <= least + boss;
        for (let a = 1; on && a <= 3; a++) { const r2 = both(q - a * dy, z); on = r2 !== null && Math.abs(r2 - r) < 0.12 * a + 0.1; }
        if (!on) {
          // Read again within half a metre below as she was above: a seam
          // the line slipped through, skipped.
          let again = false;
          for (let a = 1; a <= Math.round(0.5 / dy); a++) {
            const r2 = both(q - a * dy, z);
            if (ok(r2, last - a * 0.25, least) && r2 <= last + 0.1) { again = true; break; }
          }
          if (again) continue;
          break;
        }
      }
      if (r === null) break;
      rows.push([q, r]);
      least = Math.min(least, r);
    }
    if (rows.length < 3) continue;
    st.push({ z, rows });
  }
  if (st.length < 2) { console.log('loftStern: too few stations'); return; }
  // Eased: each reading the median of itself and its neighbours along her.
  const hbAt = (s, y) => {
    const R = s.rows;
    if (y > R[0][0] || y < R[R.length - 1][0]) return null;
    const k = Math.min(R.length - 2, Math.max(0, Math.floor((R[0][0] - y) / dy)));
    const f = (R[k][0] - y) / dy;
    return R[k][1] + (R[k + 1][1] - R[k][1]) * Math.max(0, Math.min(1, f));
  };
  for (let i = 0; i < st.length; i++) {
    st[i].eased = st[i].rows.map(([y, h]) => {
      const vals = [h];
      for (const j of [i - 1, i + 1]) if (st[j]) { const o = hbAt(st[j], y); if (o !== null) vals.push(o); }
      vals.sort((a, b) => a - b);
      return [y, vals[Math.floor(vals.length / 2)]];
    });
  }
  // Each section as a line from her centreline under her bottom, out and up
  // to her deck edge, taken at K points evenly along it.
  const lineOf = (s) => {
    const R = s.eased.slice().reverse();
    const pts = [[0, R[0][0]], ...R.map(([y, h]) => [h, y])];
    const len = [0];
    for (let k = 1; k < pts.length; k++) len.push(len[k - 1] + Math.hypot(pts[k][0] - pts[k - 1][0], pts[k][1] - pts[k - 1][1]));
    const L = len[len.length - 1], out = [];
    for (let k = 0, j = 0; k < K; k++) {
      const want = (L * k) / (K - 1);
      while (j < len.length - 2 && len[j + 1] < want) j++;
      const f = len[j + 1] > len[j] ? (want - len[j]) / (len[j + 1] - len[j]) : 0;
      out.push([pts[j][0] + (pts[j + 1][0] - pts[j][0]) * f, pts[j][1] + (pts[j + 1][1] - pts[j][1]) * f]);
    }
    return out;
  };
  for (const s of st) s.line = lineOf(s);
  // What goes: faces of hers in the skin's band.
  const band = (x, y, z) => {
    if (z > from + 1e-3) return false;
    let i = st.findIndex((s) => s.z <= z);
    if (i < 0) return false;
    if (i === 0) i = 1;
    const a = st[i - 1], b = st[i];
    if (z < b.z - dz) return false;
    const f = (a.z - z) / (a.z - b.z);
    const lo = a.rows[a.rows.length - 1][0] * (1 - f) + b.rows[b.rows.length - 1][0] * f;
    const hi = a.rows[0][0] * (1 - f) + b.rows[0][0] * f;
    if (y < lo - 0.05 || y > hi + 0.02) return false;
    const ha = hbAt({ rows: a.eased }, y), hb2 = hbAt({ rows: b.eased }, y);
    const h = ha === null ? hb2 : hb2 === null ? ha : ha * (1 - f) + hb2 * f;
    if (h === null) return Math.abs(x) < 0.5 && y < lo + 0.3;
    return Math.abs(x) <= h + out && Math.abs(x) >= h - depth;
  };
  let gone = 0, like = -1;
  const T2 = [], G2 = [], L2 = [], M2 = [];
  for (let t = 0; t < nf; t++) {
    const v = [T[t * 3], T[t * 3 + 1], T[t * 3 + 2]];
    if (v.every((i) => band(P[i * 3], P[i * 3 + 1], P[i * 3 + 2]))) { gone++; continue; }
    T2.push(...v); G2.push(model.G[t]); L2.push(model.L[t]); M2.push(model.M[t]);
  }
  {
    const s0 = st[0], want = [s0.line[K >> 1][0], s0.line[K >> 1][1], from + 1];
    let bd = Infinity;
    for (let t = 0; t < T2.length / 3; t++) {
      let d = 0;
      for (let c = 0; c < 3; c++) d += ((P[T2[t * 3] * 3 + c] + P[T2[t * 3 + 1] * 3 + c] + P[T2[t * 3 + 2] * 3 + c]) / 3 - want[c]) ** 2;
      if (d < bd) { bd = d; like = t; }
    }
  }
  const G = G2[like], L = L2[like], M = M2[like];
  model.T = T2; model.G = G2; model.L = L2; model.M = M2;
  // The skin, both sides, and her end closed across.
  const put = (x, y, z) => { P.push(x, y, z); model.N.push(0, 1, 0); if (model.NS) model.NS.push(0, 1, 0); if (model.UV) model.UV.push(0, 0); return P.length / 3 - 1; };
  const ids = { 1: [], '-1': [] };
  for (const s of [1, -1]) for (const S of st) ids[s].push(S.line.map(([h, y], k) => put(k === 0 ? 0 : s * h, y, S.z)));
  // Shared centreline points: the port line starts on the starboard line's.
  for (let i = 0; i < st.length; i++) ids['-1'][i][0] = ids[1][i][0];
  const tri = (a, b, c, out) => {
    const p = [a, b, c].map((q) => [P[q * 3], P[q * 3 + 1], P[q * 3 + 2]]);
    const u = [0, 1, 2].map((q) => p[1][q] - p[0][q]), w = [0, 1, 2].map((q) => p[2][q] - p[0][q]);
    const n = [u[1] * w[2] - u[2] * w[1], u[2] * w[0] - u[0] * w[2], u[0] * w[1] - u[1] * w[0]];
    if (Math.hypot(...n) < 1e-10) return;
    const flip = n[0] * out[0] + n[1] * out[1] + n[2] * out[2] < 0;
    model.T.push(...(flip ? [a, c, b] : [a, b, c])); model.G.push(G); model.L.push(L); model.M.push(M);
  };
  let made = 0;
  const skin0 = model.T.length / 3;
  for (const s of [1, -1]) {
    const I = ids[s];
    for (let i = 0; i + 1 < st.length; i++) for (let k = 0; k + 1 < K; k++) {
      const q = [I[i][k], I[i + 1][k], I[i + 1][k + 1], I[i][k + 1]];
      const m = q.map((v) => [P[v * 3], P[v * 3 + 1], P[v * 3 + 2]]);
      const c = [0, 1, 2].map((j) => (m[0][j] + m[1][j] + m[2][j] + m[3][j]) / 4);
      // Out: away from her middle at that height, and down under her bottom.
      const out = [c[0] === 0 ? 0 : c[0], k < 2 ? -1 : 0, 0];
      if (k < 2) out[0] = s * 0.2;
      tri(q[0], q[1], q[2], out); tri(q[0], q[2], q[3], out); made += 2;
    }
  }
  // Her end closed across, starboard line to port.
  const last = st.length - 1;
  for (let k = 0; k + 1 < K; k++) {
    const a = ids[1][last][k], b = ids[1][last][k + 1], c = ids['-1'][last][k + 1], d = ids['-1'][last][k];
    tri(a, b, c, [0, 0, -1]); tri(a, c, d, [0, 0, -1]); made += 2;
  }
  // Her skin's normals: each point's the mean of its faces'.
  {
    const first = ids[1][0][0];
    const acc = new Map();
    for (let t = skin0; t < model.T.length / 3; t++) {
      const v = [model.T[t * 3], model.T[t * 3 + 1], model.T[t * 3 + 2]];
      const p = v.map((q) => [P[q * 3], P[q * 3 + 1], P[q * 3 + 2]]);
      const u = [0, 1, 2].map((q) => p[1][q] - p[0][q]), w = [0, 1, 2].map((q) => p[2][q] - p[0][q]);
      const n = [u[1] * w[2] - u[2] * w[1], u[2] * w[0] - u[0] * w[2], u[0] * w[1] - u[1] * w[0]];
      for (const q of v) { const a = acc.get(q) || [0, 0, 0]; a[0] += n[0]; a[1] += n[1]; a[2] += n[2]; acc.set(q, a); }
    }
    for (const [q, a] of acc) {
      if (q < first) continue;
      const l = Math.hypot(...a) || 1;
      for (const arr of [model.N, model.NS]) if (arr) { arr[q * 3] = a[0] / l; arr[q * 3 + 1] = a[1] / l; arr[q * 3 + 2] = a[2] / l; }
    }
  }
  console.log(`loftStern: ${st.length} stations ${from}..${st[last].z}, ${gone} faces of her old plating taken off, ${made} put in`);
  if (process.env.LOFT) for (const s of st) console.log(`  z ${s.z.toFixed(1)}: deck ${s.rows[0][0].toFixed(2)} hb ${s.rows[0][1].toFixed(2)}, bottom ${s.rows[s.rows.length - 1][0].toFixed(2)} hb ${s.rows[s.rows.length - 1][1].toFixed(2)}, at 0: ${(hbAt({ rows: s.eased }, 0) ?? NaN).toFixed(2)}`);
}

// A patch of a ship's side plated again, both sides, in a fair surface fitted
// to her own plating round it, before her stern is lofted (so her sections
// are read off fair plating, not off a torn pocket's shards): every face of
// hers wholly inside the patch (out from `inboard` off her centreline) goes,
// and a smooth surface (a cubic in her length and height, fitted to level
// readings of her plating in `fit` outside the patch, both sides as one,
// the worst thrown out and fitted again) is plated in its place.
export function replateSide(model, { z: [Z0, Z1], y: [Y0, Y1], fit, skip = [], step = 0.25, inboard = 0.3 }) {
  const { P, T } = model;
  const nf = T.length / 3;
  const near = [];
  for (let t = 0; t < nf; t++) {
    const v = [T[t * 3], T[t * 3 + 1], T[t * 3 + 2]];
    const zs = v.map((i) => P[i * 3 + 2]), ys = v.map((i) => P[i * 3 + 1]);
    if (Math.max(...zs) < fit.z[0] - 1 || Math.min(...zs) > fit.z[1] + 1) continue;
    if (Math.max(...ys) < fit.y[0] - 1 || Math.min(...ys) > fit.y[1] + 1) continue;
    near.push(v);
  }
  const read = (y, z, s) => {
    let best = null;
    for (const v of near) {
      const [a, b, c] = v.map((i) => [P[i * 3], P[i * 3 + 1], P[i * 3 + 2]]);
      const d = (b[1] - a[1]) * (c[2] - a[2]) - (c[1] - a[1]) * (b[2] - a[2]);
      if (Math.abs(d) < 1e-9) continue;
      const u = ((y - a[1]) * (c[2] - a[2]) - (c[1] - a[1]) * (z - a[2])) / d;
      const w = ((b[1] - a[1]) * (z - a[2]) - (y - a[1]) * (b[2] - a[2])) / d;
      if (u < -1e-6 || w < -1e-6 || u + w > 1 + 1e-6) continue;
      const x = a[0] + u * (b[0] - a[0]) + w * (c[0] - a[0]);
      if (x * s <= 0) continue;
      if (best === null || x * s > best) best = x * s;
    }
    return best;
  };
  const inside = (y, z, B) => z >= B.z[0] && z <= B.z[1] && y >= B.y[0] && y <= B.y[1];
  const patch = { z: [Z0, Z1], y: [Y0, Y1] };
  const S = [];
  for (let z = fit.z[0]; z <= fit.z[1] + 1e-6; z += 0.25)
    for (let y = fit.y[0]; y <= fit.y[1] + 1e-6; y += 0.25) {
      if (inside(y, z, { z: [Z0 - 0.1, Z1 + 0.1], y: [Y0 - 0.1, Y1 + 0.1] })) continue;
      for (const s of [1, -1]) {
        if (skip.some((B) => inside(y, z, B) && (!B.side || B.side === s))) continue;
        const h = read(y, z, s);
        if (h !== null) S.push([y, z, h]);
      }
    }
  const zc = (Z0 + Z1) / 2, yc = (Y0 + Y1) / 2, zr = (fit.z[1] - fit.z[0]) / 2, yr = (fit.y[1] - fit.y[0]) / 2;
  const terms = [];
  for (let i = 0; i <= 3; i++) for (let j = 0; i + j <= 3; j++) terms.push([i, j]);
  const basis = (y, z) => terms.map(([i, j]) => ((z - zc) / zr) ** i * ((y - yc) / yr) ** j);
  const solve = (pts) => {
    const n = terms.length, A = Array.from({ length: n }, () => new Array(n + 1).fill(0));
    for (const [y, z, h] of pts) {
      const b = basis(y, z);
      for (let r = 0; r < n; r++) { for (let c = 0; c < n; c++) A[r][c] += b[r] * b[c]; A[r][n] += b[r] * h; }
    }
    for (let c = 0; c < n; c++) {
      let p = c; for (let r = c + 1; r < n; r++) if (Math.abs(A[r][c]) > Math.abs(A[p][c])) p = r;
      [A[c], A[p]] = [A[p], A[c]];
      for (let r = 0; r < n; r++) if (r !== c) { const f = A[r][c] / A[c][c]; for (let k = c; k <= n; k++) A[r][k] -= f * A[c][k]; }
    }
    return A.map((row, r) => row[n] / row[r]);
  };
  const hbOf = (k) => (y, z) => basis(y, z).reduce((s, b, i) => s + b * k[i], 0);
  let k = solve(S), hb = hbOf(k), used = S;
  for (let pass = 0; pass < 2; pass++) {
    const res = used.map(([y, z, h]) => Math.abs(hb(y, z) - h)).sort((a, b) => a - b);
    const cut = Math.max(0.05, res[Math.floor(res.length * 0.85)] * 2);
    used = used.filter(([y, z, h]) => Math.abs(hb(y, z) - h) <= cut);
    k = solve(used); hb = hbOf(k);
  }
  const res = used.map(([y, z, h]) => Math.abs(hb(y, z) - h));
  let gone = 0, like = -1;
  const T2 = [], G2 = [], L2 = [], M2 = [];
  for (let t = 0; t < nf; t++) {
    const v = [T[t * 3], T[t * 3 + 1], T[t * 3 + 2]];
    if (v.every((i) => inside(P[i * 3 + 1], P[i * 3 + 2], patch) && Math.abs(P[i * 3]) > inboard)) { gone++; continue; }
    T2.push(...v); G2.push(model.G[t]); L2.push(model.L[t]); M2.push(model.M[t]);
  }
  {
    const want = [hb(yc, Z1 + 1), yc, Z1 + 1];
    let bd = Infinity;
    for (let t = 0; t < T2.length / 3; t++) {
      let d = 0;
      for (let c = 0; c < 3; c++) d += ((P[T2[t * 3] * 3 + c] + P[T2[t * 3 + 1] * 3 + c] + P[T2[t * 3 + 2] * 3 + c]) / 3 - want[c]) ** 2;
      if (d < bd) { bd = d; like = t; }
    }
  }
  const G = G2[like], L = L2[like], M = M2[like];
  model.T = T2; model.G = G2; model.L = L2; model.M = M2;
  const nz = Math.ceil((Z1 - Z0) / step), ny = Math.ceil((Y1 - Y0) / step);
  const e = 1e-3;
  for (const s of [1, -1]) {
    const id = [];
    for (let j = 0; j <= ny; j++) for (let i = 0; i <= nz; i++) {
      const z = Z0 + ((Z1 - Z0) * i) / nz, y = Y0 + ((Y1 - Y0) * j) / ny, h = hb(y, z);
      const hy = (hb(y + e, z) - hb(y - e, z)) / (2 * e), hz = (hb(y, z + e) - hb(y, z - e)) / (2 * e);
      const n = [s, -hy, -hz], l = Math.hypot(...n);
      id.push(P.length / 3);
      P.push(s * h, y, z);
      model.N.push(n[0] / l, n[1] / l, n[2] / l);
      if (model.NS) model.NS.push(n[0] / l, n[1] / l, n[2] / l);
      if (model.UV) model.UV.push(0, 0);
    }
    const at = (i, j) => id[j * (nz + 1) + i];
    const tri = (a, b, c) => {
      const p = [a, b, c].map((q) => [P[q * 3], P[q * 3 + 1], P[q * 3 + 2]]);
      const u = [0, 1, 2].map((q) => p[1][q] - p[0][q]), w = [0, 1, 2].map((q) => p[2][q] - p[0][q]);
      const nx = u[1] * w[2] - u[2] * w[1];
      model.T.push(...(nx * s > 0 ? [a, b, c] : [a, c, b])); model.G.push(G); model.L.push(L); model.M.push(M);
    };
    for (let j = 0; j < ny; j++) for (let i = 0; i < nz; i++) {
      tri(at(i, j), at(i + 1, j), at(i + 1, j + 1));
      tri(at(i, j), at(i + 1, j + 1), at(i, j + 1));
    }
  }
  console.log(`replate: ${gone} faces of her side taken off, ${4 * nz * ny} put in (fitted to ${used.length} of ${S.length} readings, worst ${Math.max(...res).toFixed(3)} m, mean ${(res.reduce((a, b) => a + b, 0) / res.length).toFixed(3)} m)`);
}
