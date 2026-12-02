// The finish of a model that came with no paint of its own -- the owner's
// 51 cm twin turret, which is its shape and nothing else: no picture, and no
// texture coordinates to put one on. It is painted at its own corners
// instead (there are nearly half a million of them, a few centimetres apart):
// the Yamato's turret grey, darkened where light cannot reach it (an
// ambient-occlusion bake against the model itself), worn bright on its edges,
// grimed in its creases, blotched and streaked down its sides, sooted low.
//
// No face is added, moved or taken off: the model is drawn as it is.

// --------------------------------------------------------------- BVH -----
const sub = (a, b) => [a[0] - b[0], a[1] - b[1], a[2] - b[2]];
const cross = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]];
const dot = (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2];
const norm = (a) => { const l = Math.hypot(a[0], a[1], a[2]) || 1; return [a[0] / l, a[1] / l, a[2] / l]; };

/**
 * A ray caster over triangles `T` of points `P`: hit(o, d, far, nearest)
 * is how far along `d` from `o` the model is hit within `far` (the first hit
 * found, or with `nearest` the nearest), or false.
 */
export function bvh(P, T) {
  const nt = T.length / 3, lo = new Float32Array(nt * 3), hi = new Float32Array(nt * 3), mid = new Float32Array(nt * 3);
  for (let t = 0; t < nt; t++) for (let c = 0; c < 3; c++) {
    const a = P[T[t * 3] * 3 + c], b = P[T[t * 3 + 1] * 3 + c], d = P[T[t * 3 + 2] * 3 + c];
    lo[t * 3 + c] = Math.min(a, b, d); hi[t * 3 + c] = Math.max(a, b, d); mid[t * 3 + c] = (lo[t * 3 + c] + hi[t * 3 + c]) / 2;
  }
  const order = Int32Array.from({ length: nt }, (_, i) => i);
  const make = (s, e) => {
    const n = { lo: [Infinity, Infinity, Infinity], hi: [-Infinity, -Infinity, -Infinity], s, e, l: null, r: null };
    for (let i = s; i < e; i++) for (let c = 0; c < 3; c++) { n.lo[c] = Math.min(n.lo[c], lo[order[i] * 3 + c]); n.hi[c] = Math.max(n.hi[c], hi[order[i] * 3 + c]); }
    if (e - s > 4) {
      const ext = [0, 1, 2].map((c) => n.hi[c] - n.lo[c]), ax = ext.indexOf(Math.max(...ext));
      const part = Array.from(order.subarray(s, e)).sort((a, b) => mid[a * 3 + ax] - mid[b * 3 + ax]);
      order.set(part, s);
      const m = (s + e) >> 1;
      n.l = make(s, m); n.r = make(m, e);
    }
    return n;
  };
  const root = make(0, nt);
  const TP = new Float64Array(nt * 9);
  for (let t = 0; t < nt; t++) for (let k = 0; k < 3; k++) for (let c = 0; c < 3; c++) TP[t * 9 + k * 3 + c] = P[T[t * 3 + k] * 3 + c];
  return function hit(o, d, far, nearest = false) {
    let best = false;
    const inv = [1 / d[0], 1 / d[1], 1 / d[2]], stack = [root];
    while (stack.length) {
      const n = stack.pop();
      let t0 = 0, t1 = far;
      for (let c = 0; c < 3; c++) {
        let a = (n.lo[c] - o[c]) * inv[c], b = (n.hi[c] - o[c]) * inv[c];
        if (a > b) [a, b] = [b, a];
        t0 = Math.max(t0, a); t1 = Math.min(t1, b);
        if (t0 > t1) break;
      }
      if (t0 > t1) continue;
      if (n.l) { stack.push(n.l, n.r); continue; }
      for (let i = n.s; i < n.e; i++) {
        const q = order[i] * 9;
        const p0 = [TP[q], TP[q + 1], TP[q + 2]];
        const e1 = [TP[q + 3] - p0[0], TP[q + 4] - p0[1], TP[q + 5] - p0[2]], e2 = [TP[q + 6] - p0[0], TP[q + 7] - p0[1], TP[q + 8] - p0[2]];
        const pv = cross(d, e2), det = dot(e1, pv);
        if (Math.abs(det) < 1e-12) continue;
        const id = 1 / det, tv = sub(o, p0), u = dot(tv, pv) * id;
        if (u < 0 || u > 1) continue;
        const qv = cross(tv, e1), v = dot(d, qv) * id;
        if (v < 0 || u + v > 1) continue;
        const tt = dot(e2, qv) * id;
        if (tt > 1e-3 && tt < far) { if (!nearest) return tt; far = tt; best = tt; }
      }
    }
    return best;
  };
}

// -------------------------------------------------------------- noise ----
const hash = (x, y, z) => { let h = (x * 374761393 + y * 668265263 + z * 2147483647) | 0; h = Math.imul(h ^ (h >>> 13), 1274126177); return ((h ^ (h >>> 16)) >>> 0) / 4294967296; };
function vnoise(x, y, z) {
  const X = Math.floor(x), Y = Math.floor(y), Z = Math.floor(z), fx = x - X, fy = y - Y, fz = z - Z;
  const s = (t) => t * t * (3 - 2 * t), u = s(fx), v = s(fy), w = s(fz);
  const l = (a, b, t) => a + (b - a) * t;
  return l(l(l(hash(X, Y, Z), hash(X + 1, Y, Z), u), l(hash(X, Y + 1, Z), hash(X + 1, Y + 1, Z), u), v),
    l(l(hash(X, Y, Z + 1), hash(X + 1, Y, Z + 1), u), l(hash(X, Y + 1, Z + 1), hash(X + 1, Y + 1, Z + 1), u), v), w);
}
const fbm = (x, y, z, o = 4) => { let s = 0, a = 0.5, f = 1; for (let i = 0; i < o; i++) { s += vnoise(x * f, y * f, z * f) * a; a *= 0.5; f *= 2.03; } return s / (1 - 0.5 ** o); };

// ------------------------------------------------------------- paint -----
/**
 * Paint at every corner of the model, sRGB bytes RGBA.
 *
 * @param model  { P, NS, T }: the model, metres, its own normals, its faces
 * @param shade  a coarser cut of it to cast its shadows with: { P, T }
 * @param opts   { paint: sRGB [r, g, b], aoFar: metres, rays, foot: the
 *               height of its foot, metres }
 */
export function paintVertices({ P, NS, T }, shade, opts) {
  const { paint, aoFar = 2.4, rays = 12, foot = 0 } = opts;
  const nv = P.length / 3;
  // How the surface turns at each corner: its neighbours' normals opening
  // out from its own (an edge) or closing in on it (a crease), per metre.
  const curv = new Float32Array(nv), cn = new Uint16Array(nv);
  for (let t = 0; t < T.length; t += 3) for (let k = 0; k < 3; k++) {
    const a = T[t + k], b = T[t + (k + 1) % 3];
    const d = [P[a * 3] - P[b * 3], P[a * 3 + 1] - P[b * 3 + 1], P[a * 3 + 2] - P[b * 3 + 2]], l2 = dot(d, d) || 1e-9;
    const k2 = ((NS[a * 3] - NS[b * 3]) * d[0] + (NS[a * 3 + 1] - NS[b * 3 + 1]) * d[1] + (NS[a * 3 + 2] - NS[b * 3 + 2]) * d[2]) / l2;
    curv[a] += k2; curv[b] += k2; cn[a]++; cn[b]++;
  }
  for (let v = 0; v < nv; v++) curv[v] = cn[v] ? curv[v] / cn[v] : 0;
  const hit = bvh(shade.P, shade.T);
  const dirs = [];
  for (let k = 0; k < rays; k++) { // a fixed cosine-weighted spread over the hemisphere
    const u = (k + 0.5) / rays, phi = k * 2.399963, rr = Math.sqrt(u);
    dirs.push([rr * Math.cos(phi), rr * Math.sin(phi), Math.sqrt(1 - u)]);
  }
  const out = new Uint8Array(nv * 4);
  let aoSum = 0;
  for (let v = 0; v < nv; v++) {
    const p = [P[v * 3], P[v * 3 + 1], P[v * 3 + 2]], n = norm([NS[v * 3], NS[v * 3 + 1], NS[v * 3 + 2]]);
    const a = Math.abs(n[0]) < 0.9 ? [1, 0, 0] : [0, 1, 0];
    const tx = norm(cross(a, n)), ty = cross(n, tx);
    const rot = hash(v, 3, 7) * Math.PI * 2, cr = Math.cos(rot), sr = Math.sin(rot);
    // Off the surface by more than the coarse cut stands off the fine one.
    const o = [p[0] + n[0] * 0.04, p[1] + n[1] * 0.04, p[2] + n[2] * 0.04];
    let open = 0;
    for (const d of dirs) {
      const dx = d[0] * cr - d[1] * sr, dy = d[0] * sr + d[1] * cr;
      if (!hit(o, [tx[0] * dx + ty[0] * dy + n[0] * d[2], tx[1] * dx + ty[1] * dy + n[1] * d[2], tx[2] * dx + ty[2] * dy + n[2] * d[2]], aoFar)) open++;
    }
    const ao = open / rays;
    aoSum += ao;
    const blot = fbm(p[0] * 0.35, p[1] * 0.35, p[2] * 0.35) - 0.5;
    const fine = fbm(p[0] * 2.2, p[1] * 2.2, p[2] * 2.2, 3) - 0.5;
    const upright = 1 - Math.abs(n[1]);
    const streak = upright * Math.max(0, fbm(p[0] * 2.6 + p[2] * 0.7, p[1] * 0.18, p[2] * 2.6 - p[0] * 0.7, 3) - 0.52) * 2.6;
    const low = Math.max(0, 1 - (p[1] - foot) / 1.4);
    let s = (0.5 + 0.5 * ao ** 1.15) * (1 + blot * 0.08 + fine * 0.03 + Math.max(0, n[1]) * 0.05) * (1 - streak * 0.14 - low * 0.1);
    s *= 1 + Math.max(-0.16, Math.min(0.12, curv[v] * 0.05));
    const rust = Math.min(1, streak * 0.4 + low * 0.08);
    for (let c = 0; c < 3; c++) {
      const base = paint[c] * (1 - rust) + [112, 86, 70][c] * rust;
      out[v * 4 + c] = Math.max(0, Math.min(255, Math.round(base * s)));
    }
    out[v * 4 + 3] = 255;
  }
  return { colour: out, ao: aoSum / nv };
}
