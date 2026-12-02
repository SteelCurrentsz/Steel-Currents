// The finish of a model that came with no paint of its own, only its relief
// (a normal map baked onto a much-simplified mesh): what it takes to draw it
// as well as the Yamato's own model draws her turrets.
//
//   * Its edges kept sharp: each corner's normal is the mean of only the faces
//     about it within CREASE of its own face, so a flat armour plate is drawn
//     flat, not bowed between its corners as a simplified mesh's smoothed
//     normals bow it.
//   * Its relief kept, re-baked onto those normals: every texel of its normal
//     map turned into the direction it stands for (on the model's own
//     normals, as a glTF normal map is drawn), then back into the frame the
//     game draws a normal map in (three.js's, from the texture's own
//     derivatives) on the new normals. The broad sway its bake left in its
//     plates -- the simplified mesh's ripple, not the turret's -- is taken
//     out (a blur within each of its islands taken away); what is left is its
//     bolts, hatches, rims, ladders and plate edges.
//   * Its colour: a painted picture of its own, the Yamato's grey, darkened
//     where light cannot reach (an ambient-occlusion bake against the model
//     itself), worn bright on its edges, grimed in its creases and streaked
//     down its sides.
//
// No new face is added and none moved: the model is drawn as it is.
import { deflateSync, inflateSync } from 'node:zlib';

// ---------------------------------------------------------------- PNG ----
export function readPng(buf) {
  if (buf.readUInt32BE(0) !== 0x89504e47) throw new Error('not a PNG');
  let o = 8, w = 0, h = 0, depth = 0, type = 0, inter = 0;
  const idat = [];
  while (o < buf.length) {
    const len = buf.readUInt32BE(o), kind = buf.toString('latin1', o + 4, o + 8), d = buf.subarray(o + 8, o + 8 + len);
    if (kind === 'IHDR') { w = d.readUInt32BE(0); h = d.readUInt32BE(4); depth = d[8]; type = d[9]; inter = d[12]; }
    else if (kind === 'IDAT') idat.push(d);
    else if (kind === 'IEND') break;
    o += 12 + len;
  }
  if (depth !== 8 || inter || ![2, 6].includes(type)) throw new Error(`PNG: depth ${depth}, type ${type}, interlace ${inter}`);
  const ch = type === 6 ? 4 : 3, stride = w * ch;
  const raw = inflateSync(Buffer.concat(idat));
  const out = new Uint8Array(w * h * 4);
  const prev = new Uint8Array(stride), cur = new Uint8Array(stride);
  for (let y = 0; y < h; y++) {
    const f = raw[y * (stride + 1)], row = raw.subarray(y * (stride + 1) + 1, (y + 1) * (stride + 1));
    for (let i = 0; i < stride; i++) {
      const a = i >= ch ? cur[i - ch] : 0, b = prev[i], c = i >= ch ? prev[i - ch] : 0;
      let p;
      if (f === 0) p = 0; else if (f === 1) p = a; else if (f === 2) p = b; else if (f === 3) p = (a + b) >> 1;
      else { const pa = Math.abs(b - c), pb = Math.abs(a - c), pc = Math.abs(a + b - 2 * c); p = pa <= pb && pa <= pc ? a : pb <= pc ? b : c; }
      cur[i] = (row[i] + p) & 255;
    }
    for (let x = 0; x < w; x++) {
      for (let k = 0; k < 3; k++) out[(y * w + x) * 4 + k] = cur[x * ch + k];
      out[(y * w + x) * 4 + 3] = ch === 4 ? cur[x * ch + 3] : 255;
    }
    prev.set(cur);
  }
  return { w, h, data: out };
}

const CRC = (() => { const t = new Int32Array(256); for (let n = 0; n < 256; n++) { let c = n; for (let k = 0; k < 8; k++) c = c & 1 ? 0xedb88320 ^ (c >>> 1) : c >>> 1; t[n] = c; } return t; })();
const crc = (b) => { let c = -1; for (const x of b) c = CRC[(c ^ x) & 255] ^ (c >>> 8); return (c ^ -1) >>> 0; };
/** RGB, eight bits, each row filtered as it packs best. */
export function writePng(w, h, rgba) {
  const stride = w * 3, raw = Buffer.alloc(h * (stride + 1));
  const prev = new Uint8Array(stride), cur = new Uint8Array(stride), tries = [0, 1, 2, 3, 4].map(() => new Uint8Array(stride));
  for (let y = 0; y < h; y++) {
    for (let x = 0; x < w; x++) for (let k = 0; k < 3; k++) cur[x * 3 + k] = rgba[(y * w + x) * 4 + k];
    let best = 0, bestSum = Infinity;
    for (let f = 0; f < 5; f++) {
      let sum = 0;
      for (let i = 0; i < stride; i++) {
        const a = i >= 3 ? cur[i - 3] : 0, b = prev[i], c = i >= 3 ? prev[i - 3] : 0;
        let p;
        if (f === 0) p = 0; else if (f === 1) p = a; else if (f === 2) p = b; else if (f === 3) p = (a + b) >> 1;
        else { const pa = Math.abs(b - c), pb = Math.abs(a - c), pc = Math.abs(a + b - 2 * c); p = pa <= pb && pa <= pc ? a : pb <= pc ? b : c; }
        const v = (cur[i] - p) & 255;
        tries[f][i] = v; sum += v < 128 ? v : 256 - v;
      }
      if (sum < bestSum) { bestSum = sum; best = f; }
    }
    raw[y * (stride + 1)] = best;
    raw.set(tries[best], y * (stride + 1) + 1);
    prev.set(cur);
  }
  const chunk = (kind, d) => { const l = Buffer.alloc(4); l.writeUInt32BE(d.length); const kd = Buffer.concat([Buffer.from(kind, 'latin1'), d]); const c = Buffer.alloc(4); c.writeUInt32BE(crc(kd)); return Buffer.concat([l, kd, c]); };
  const ihdr = Buffer.alloc(13); ihdr.writeUInt32BE(w, 0); ihdr.writeUInt32BE(h, 4); ihdr[8] = 8; ihdr[9] = 2;
  return Buffer.concat([Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]), chunk('IHDR', ihdr), chunk('IDAT', deflateSync(raw, { level: 9 })), chunk('IEND', Buffer.alloc(0))]);
}

// ------------------------------------------------------------ vectors ----
const sub = (a, b) => [a[0] - b[0], a[1] - b[1], a[2] - b[2]];
const cross = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]];
const dot = (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2];
const norm = (a) => { const l = Math.hypot(a[0], a[1], a[2]) || 1; return [a[0] / l, a[1] / l, a[2] / l]; };

// ---------------------------------------------------------- crease -------
/**
 * Sharp-edged normals: a new vertex wherever a corner's normal differs from
 * its neighbour's. Returns new P, UV, NS, T and, for each new vertex, the old
 * one it came from. Triangle order (and so every per-triangle label) is kept.
 */
export function crease({ P, UV, T }, degrees) {
  const nt = T.length / 3, nv = P.length / 3, lim = Math.cos((degrees * Math.PI) / 180);
  const pt = (v) => [P[v * 3], P[v * 3 + 1], P[v * 3 + 2]];
  const fn = [], fa = [];
  for (let t = 0; t < nt; t++) {
    const c = cross(sub(pt(T[t * 3 + 1]), pt(T[t * 3])), sub(pt(T[t * 3 + 2]), pt(T[t * 3])));
    fa.push(Math.hypot(...c) / 2); fn.push(norm(c));
  }
  // Corners at one place, whatever their texture coordinates.
  const key = (v) => `${Math.round(P[v * 3] * 1e4)},${Math.round(P[v * 3 + 1] * 1e4)},${Math.round(P[v * 3 + 2] * 1e4)}`;
  const at = new Map();
  for (let t = 0; t < nt; t++) for (let k = 0; k < 3; k++) {
    const kk = key(T[t * 3 + k]);
    if (!at.has(kk)) at.set(kk, []);
    at.get(kk).push(t * 3 + k);
  }
  const angle = (c) => { // the corner's angle, to weight its face by
    const t = (c / 3) | 0, k = c % 3, p = pt(T[c]), a = norm(sub(pt(T[t * 3 + (k + 1) % 3]), p)), b = norm(sub(pt(T[t * 3 + (k + 2) % 3]), p));
    return Math.acos(Math.max(-1, Math.min(1, dot(a, b))));
  };
  const cn = new Float32Array(nt * 9);
  for (const list of at.values()) for (const c of list) {
    const me = fn[(c / 3) | 0], s = [0, 0, 0];
    for (const d of list) {
      const n = fn[(d / 3) | 0];
      if (dot(n, me) < lim) continue;
      const w = angle(d) || 1e-6;
      s[0] += n[0] * w; s[1] += n[1] * w; s[2] += n[2] * w;
    }
    const n = norm(s);
    cn.set(n, c * 3);
  }
  const P2 = [], UV2 = [], NS2 = [], from = [], T2 = new Uint32Array(nt * 3), made = new Map();
  for (let c = 0; c < nt * 3; c++) {
    const v = T[c], k = `${v}|${Math.round(cn[c * 3] * 500)},${Math.round(cn[c * 3 + 1] * 500)},${Math.round(cn[c * 3 + 2] * 500)}`;
    let w = made.get(k);
    if (w === undefined) {
      w = from.length; made.set(k, w); from.push(v);
      P2.push(P[v * 3], P[v * 3 + 1], P[v * 3 + 2]); UV2.push(UV[v * 2], UV[v * 2 + 1]); NS2.push(cn[c * 3], cn[c * 3 + 1], cn[c * 3 + 2]);
    }
    T2[c] = w;
  }
  return { P: Float64Array.from(P2), UV: Float64Array.from(UV2), NS: Float64Array.from(NS2), T: T2, from: Int32Array.from(from), nv: from.length, was: nv };
}

// ----------------------------------------------------- rasterising -------
/** Which triangle covers each texel's middle, and where in it. */
function raster(T, UV, size) {
  const nt = T.length / 3, tri = new Int32Array(size * size).fill(-1), bar = new Float32Array(size * size * 3);
  for (let t = 0; t < nt; t++) {
    const a = T[t * 3], b = T[t * 3 + 1], c = T[t * 3 + 2];
    const x = [UV[a * 2] * size, UV[b * 2] * size, UV[c * 2] * size], y = [UV[a * 2 + 1] * size, UV[b * 2 + 1] * size, UV[c * 2 + 1] * size];
    const ar = (x[1] - x[0]) * (y[2] - y[0]) - (x[2] - x[0]) * (y[1] - y[0]);
    if (Math.abs(ar) < 1e-12) continue;
    const x0 = Math.max(0, Math.floor(Math.min(...x) - 0.5)), x1 = Math.min(size - 1, Math.ceil(Math.max(...x)));
    const y0 = Math.max(0, Math.floor(Math.min(...y) - 0.5)), y1 = Math.min(size - 1, Math.ceil(Math.max(...y)));
    for (let py = y0; py <= y1; py++) for (let px = x0; px <= x1; px++) {
      const X = px + 0.5, Y = py + 0.5;
      const w0 = ((x[1] - X) * (y[2] - Y) - (x[2] - X) * (y[1] - Y)) / ar;
      const w1 = ((x[2] - X) * (y[0] - Y) - (x[0] - X) * (y[2] - Y)) / ar;
      const w2 = 1 - w0 - w1;
      if (w0 < -1e-6 || w1 < -1e-6 || w2 < -1e-6) continue;
      const i = py * size + px;
      tri[i] = t; bar[i * 3] = w0; bar[i * 3 + 1] = w1; bar[i * 3 + 2] = w2;
    }
  }
  return { tri, bar };
}

/**
 * Each triangle's frame as three.js draws a normal map without tangents of
 * its own (perturbNormal2Arb): the gradients of u and v across it, both
 * scaled by the longer, then each taken square to the normal at the texel.
 */
function gradients(T, P, UV) {
  const nt = T.length / 3, G = new Float64Array(nt * 6);
  for (let t = 0; t < nt; t++) {
    const [a, b, c] = [T[t * 3], T[t * 3 + 1], T[t * 3 + 2]];
    const p0 = [P[a * 3], P[a * 3 + 1], P[a * 3 + 2]];
    const e1 = sub([P[b * 3], P[b * 3 + 1], P[b * 3 + 2]], p0), e2 = sub([P[c * 3], P[c * 3 + 1], P[c * 3 + 2]], p0);
    const n = cross(e1, e2), n2 = dot(n, n) || 1e-30;
    const A = cross(e2, n), B = cross(n, e1);
    for (let k = 0; k < 2; k++) {
      const f1 = UV[b * 2 + k] - UV[a * 2 + k], f2 = UV[c * 2 + k] - UV[a * 2 + k];
      for (let i = 0; i < 3; i++) G[t * 6 + k * 3 + i] = (f1 * A[i] + f2 * B[i]) / n2;
    }
  }
  return G;
}
function frameAt(G, t, N) {
  let Tu = [G[t * 6], G[t * 6 + 1], G[t * 6 + 2]], Tv = [G[t * 6 + 3], G[t * 6 + 4], G[t * 6 + 5]];
  Tu = sub(Tu, N.map((x) => x * dot(Tu, N))); Tv = sub(Tv, N.map((x) => x * dot(Tv, N)));
  const s = 1 / (Math.sqrt(Math.max(dot(Tu, Tu), dot(Tv, Tv))) || 1);
  return [Tu.map((x) => x * s), Tv.map((x) => x * s)];
}
const interp = (A, T, t, bar, i, n) => {
  const out = new Array(n).fill(0);
  for (let k = 0; k < 3; k++) { const v = T[t * 3 + k], w = bar[i * 3 + k]; for (let j = 0; j < n; j++) out[j] += A[v * n + j] * w; }
  return out;
};

/** Box blur, `passes` times, of `ch` channels, never across from one island into another or into nothing. */
function islandBlur(src, ch, isl, size, r, passes) {
  let a = Float32Array.from(src), b = new Float32Array(a.length);
  const line = (get, set, len) => {
    let s = 0;
    while (s < len) {
      const id = get.id(s);
      let e = s; while (e < len && get.id(e) === id) e++;
      if (id >= 0) {
        // Running sums over the run [s, e).
        const n = e - s, pre = new Float64Array((n + 1) * ch);
        for (let i = 0; i < n; i++) for (let c = 0; c < ch; c++) pre[(i + 1) * ch + c] = pre[i * ch + c] + get.v(s + i, c);
        for (let i = 0; i < n; i++) {
          const lo = Math.max(0, i - r), hi = Math.min(n, i + r + 1);
          for (let c = 0; c < ch; c++) set(s + i, c, (pre[hi * ch + c] - pre[lo * ch + c]) / (hi - lo));
        }
      }
      s = e;
    }
  };
  for (let p = 0; p < passes; p++) {
    for (let y = 0; y < size; y++) line({ id: (x) => isl[y * size + x], v: (x, c) => a[(y * size + x) * ch + c] }, (x, c, v) => { b[(y * size + x) * ch + c] = v; }, size);
    [a, b] = [b, a];
    for (let x = 0; x < size; x++) line({ id: (y) => isl[y * size + x], v: (y, c) => a[(y * size + x) * ch + c] }, (y, c, v) => { b[(y * size + x) * ch + c] = v; }, size);
    [a, b] = [b, a];
  }
  return a;
}

/** Spread what is drawn out into the empty texels about it, so filtering at an island's edge finds its own colour. */
function bleed(rgba, has, size, times) {
  let h = Uint8Array.from(has);
  for (let it = 0; it < times; it++) {
    const nh = Uint8Array.from(h), add = [];
    for (let y = 0; y < size; y++) for (let x = 0; x < size; x++) {
      const i = y * size + x;
      if (h[i]) continue;
      const s = [0, 0, 0, 0]; let n = 0;
      for (let dy = -1; dy <= 1; dy++) for (let dx = -1; dx <= 1; dx++) {
        const X = x + dx, Y = y + dy;
        if (X < 0 || Y < 0 || X >= size || Y >= size || !h[Y * size + X]) continue;
        for (let k = 0; k < 4; k++) s[k] += rgba[(Y * size + X) * 4 + k]; n++;
      }
      if (n) { add.push([i, s.map((v) => Math.round(v / n))]); nh[i] = 1; }
    }
    for (const [i, s] of add) rgba.set(s, i * 4);
    h = nh;
  }
}

// --------------------------------------------------------------- BVH -----
export function bvh(P, T) {
  const nt = T.length / 3, lo = new Float32Array(nt * 3), hi = new Float32Array(nt * 3), mid = new Float32Array(nt * 3);
  for (let t = 0; t < nt; t++) for (let c = 0; c < 3; c++) {
    const v = [P[T[t * 3] * 3 + c], P[T[t * 3 + 1] * 3 + c], P[T[t * 3 + 2] * 3 + c]];
    lo[t * 3 + c] = Math.min(...v); hi[t * 3 + c] = Math.max(...v); mid[t * 3 + c] = (lo[t * 3 + c] + hi[t * 3 + c]) / 2;
  }
  const order = Int32Array.from({ length: nt }, (_, i) => i), nodes = [];
  const make = (s, e) => {
    const n = { lo: [Infinity, Infinity, Infinity], hi: [-Infinity, -Infinity, -Infinity], s, e, l: null, r: null };
    for (let i = s; i < e; i++) for (let c = 0; c < 3; c++) { n.lo[c] = Math.min(n.lo[c], lo[order[i] * 3 + c]); n.hi[c] = Math.max(n.hi[c], hi[order[i] * 3 + c]); }
    nodes.push(n);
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
  const pts = (t) => [0, 1, 2].map((k) => [P[T[t * 3 + k] * 3], P[T[t * 3 + k] * 3 + 1], P[T[t * 3 + k] * 3 + 2]]);
  const TP = Array.from({ length: nt }, (_, t) => pts(t));
  /** How far along `d` from `o` the model is hit within `far` (the first hit found, or with `nearest` the nearest), or false. */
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
        const [p0, p1, p2] = TP[order[i]];
        const e1 = sub(p1, p0), e2 = sub(p2, p0), pv = cross(d, e2), det = dot(e1, pv);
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

// ------------------------------------------------------------- finish ----
/**
 * @param model  { P, UV, NS, T } in metres (NS the model's own normals)
 * @param relief the model's normal map, PNG bytes
 * @param opts   { crease: degrees, blur: texels, paint: sRGB [r, g, b], aoFar: metres, colourSize, rays }
 * @returns { P, UV, NS, T, normalPng, colourPng, stats }
 */
export function finish(model, relief, opts) {
  const { crease: deg = 38, blur = 14, paint = [120, 124, 133], aoFar = 2.4, colourSize = 512, rays = 28 } = opts || {};
  const sharp = crease(model, deg);
  const { P, UV, NS, T, from } = sharp;
  const nt = T.length / 3;
  // The model's own normals, at the new vertices.
  const NS0 = new Float64Array(sharp.nv * 3);
  for (let v = 0; v < sharp.nv; v++) for (let c = 0; c < 3; c++) NS0[v * 3 + c] = model.NS[from[v] * 3 + c];
  const G = gradients(T, P, UV);

  // ---- the relief, re-baked ----
  const src = readPng(relief), size = src.w;
  const { tri, bar } = raster(T, UV, size);
  // Islands: faces joined by a shared vertex (a seam in the picture splits them).
  const up = Int32Array.from({ length: model.P.length / 3 }, (_, i) => i);
  const find = (a) => { while (up[a] !== a) { up[a] = up[up[a]]; a = up[a]; } return a; };
  for (let t = 0; t < nt; t++) { const a = find(from[T[t * 3]]); up[find(from[T[t * 3 + 1]])] = a; up[find(from[T[t * 3 + 2]])] = a; }
  const isl = new Int32Array(size * size).fill(-1);
  const N0 = new Float32Array(size * size * 3), NC = new Float32Array(size * size * 3), dev = new Float32Array(size * size * 3);
  for (let i = 0; i < size * size; i++) {
    const t = tri[i];
    if (t < 0) continue;
    isl[i] = find(from[T[t * 3]]);
    // What the model's map says, on the model's own normal (its green the
    // other way up, as skin.js has drawn it).
    const ns = norm(interp(NS0, T, t, bar, i, 3));
    const [tu, tv] = frameAt(G, t, ns);
    const mx = src.data[i * 4] / 127.5 - 1, my = -(src.data[i * 4 + 1] / 127.5 - 1), mz = src.data[i * 4 + 2] / 127.5 - 1;
    const n = norm([0, 1, 2].map((c) => tu[c] * mx + tv[c] * my + ns[c] * mz));
    const nc = norm(interp(NS, T, t, bar, i, 3));
    N0.set(n, i * 3); NC.set(nc, i * 3);
    dev.set(sub(n, nc), i * 3);
  }
  const sway = islandBlur(dev, 3, isl, size, blur, 3);
  const nmap = new Uint8Array(size * size * 4), has = new Uint8Array(size * size), NF = new Float32Array(size * size * 3);
  for (let i = 0; i < size * size; i++) {
    const t = tri[i];
    if (t < 0) continue;
    const nc = [NC[i * 3], NC[i * 3 + 1], NC[i * 3 + 2]];
    const want = norm([0, 1, 2].map((c) => N0[i * 3 + c] - sway[i * 3 + c]));
    NF.set(want, i * 3);
    // Into the frame three.js will draw it in (normalScale 1, 1): solve
    // tu x + tv y + nc z = want.
    const [tu, tv] = frameAt(G, t, nc);
    const det = dot(tu, cross(tv, nc));
    let m;
    if (Math.abs(det) < 1e-9) m = [0, 0, 1];
    else m = norm([dot(want, cross(tv, nc)) / det, dot(tu, cross(want, nc)) / det, dot(tu, cross(tv, want)) / det]);
    if (m[2] < 0.05) m = norm([m[0], m[1], 0.05]);
    nmap[i * 4] = Math.round((m[0] * 0.5 + 0.5) * 255);
    nmap[i * 4 + 1] = Math.round((m[1] * 0.5 + 0.5) * 255);
    nmap[i * 4 + 2] = Math.round((m[2] * 0.5 + 0.5) * 255);
    nmap[i * 4 + 3] = 255; has[i] = 1;
  }
  // Surface curvature from the finished relief, for wear and grime: how the
  // normal opens out (an edge) or closes in (a crease) from texel to texel.
  const curv = new Float32Array(size * size);
  for (let y = 1; y < size - 1; y++) for (let x = 1; x < size - 1; x++) {
    const i = y * size + x;
    if (tri[i] < 0) continue;
    const ok = (j) => isl[j] === isl[i];
    const r = i + 1, l = i - 1, d = i + size, u = i - size;
    if (!(ok(r) && ok(l) && ok(d) && ok(u))) continue;
    const dx = (nmap[r * 4] - nmap[l * 4]) / 255, dy = (nmap[d * 4 + 1] - nmap[u * 4 + 1]) / 255;
    curv[i] = dx + dy;
  }
  bleed(nmap, has, size, 6);
  for (let i = 0; i < size * size; i++) if (!nmap[i * 4 + 3]) { nmap[i * 4] = 128; nmap[i * 4 + 1] = 128; nmap[i * 4 + 2] = 255; nmap[i * 4 + 3] = 255; }

  // ---- its colour ----
  const S = colourSize, sc = size / S;
  const r2 = raster(T, UV, S);
  const hit = bvh(P, T);
  const col = new Uint8Array(S * S * 4), chas = new Uint8Array(S * S);
  const dirs = [];
  for (let k = 0; k < rays; k++) { // a fixed spread of directions over the hemisphere, cosine-weighted
    const u = (k + 0.5) / rays, phi = k * 2.399963;
    const rr = Math.sqrt(u);
    dirs.push([rr * Math.cos(phi), rr * Math.sin(phi), Math.sqrt(1 - u)]);
  }
  let aoSum = 0, aoN = 0;
  let foot = Infinity, roof = -Infinity;
  for (let v = 0; v < sharp.nv; v++) { foot = Math.min(foot, P[v * 3 + 1]); roof = Math.max(roof, P[v * 3 + 1]); }
  for (let y = 0; y < S; y++) for (let x = 0; x < S; x++) {
    const i = y * S + x, t = r2.tri[i];
    if (t < 0) continue;
    const p = interp(P, T, t, r2.bar, i, 3);
    const X = Math.min(size - 1, Math.floor((x + 0.5) * sc)), Y = Math.min(size - 1, Math.floor((y + 0.5) * sc)), J = Y * size + X;
    const n = tri[J] >= 0 ? [NF[J * 3], NF[J * 3 + 1], NF[J * 3 + 2]] : norm(interp(NS, T, t, r2.bar, i, 3));
    const fnn = norm(interp(NS, T, t, r2.bar, i, 3));
    // Ambient occlusion: how much of the sky about it is open.
    const a = Math.abs(fnn[0]) < 0.9 ? [1, 0, 0] : [0, 1, 0];
    const tx = norm(cross(a, fnn)), ty = cross(fnn, tx);
    const rot = hash(x, y, 7) * Math.PI * 2, cr = Math.cos(rot), sr = Math.sin(rot);
    const o = [p[0] + fnn[0] * 0.02, p[1] + fnn[1] * 0.02, p[2] + fnn[2] * 0.02];
    let open = 0;
    for (const d of dirs) {
      const dx = d[0] * cr - d[1] * sr, dy = d[0] * sr + d[1] * cr;
      const w = [0, 1, 2].map((c) => tx[c] * dx + ty[c] * dy + fnn[c] * d[2]);
      if (!hit(o, w, aoFar)) open++;
    }
    const ao = open / rays;
    aoSum += ao; aoN++;
    // Wear and grime: bright on its edges, dark in its creases.
    let cv = 0, cn = 0;
    for (let dy = 0; dy < sc; dy++) for (let dx = 0; dx < sc; dx++) { const j = (Math.floor(y * sc) + dy) * size + Math.floor(x * sc) + dx; if (tri[j] >= 0) { cv += curv[j]; cn++; } }
    cv = cn ? cv / cn : 0;
    // Weather: blotches of paint a shade lighter or darker, streaks run down
    // its upright sides, soot and salt low on it.
    const blot = fbm(p[0] * 0.35, p[1] * 0.35, p[2] * 0.35) - 0.5;
    const fine = fbm(p[0] * 2.2, p[1] * 2.2, p[2] * 2.2, 3) - 0.5;
    const upright = 1 - Math.abs(n[1]);
    const streak = upright * Math.max(0, fbm(p[0] * 2.6 + p[2] * 0.7, p[1] * 0.18, p[2] * 2.6 - p[0] * 0.7, 3) - 0.52) * 2.6;
    const low = Math.max(0, 1 - (p[1] - foot) / 1.4);
    const topside = Math.max(0, n[1]) * 0.05;
    let shade = (0.5 + 0.5 * ao ** 1.15) * (1 + blot * 0.08 + fine * 0.03 + topside) * (1 - streak * 0.14 - low * 0.1);
    shade *= 1 + Math.max(-0.14, Math.min(0.1, cv * 0.6));
    const rust = Math.min(1, streak * 0.25 + low * 0.06);
    const c = [0, 1, 2].map((k) => {
      const base = paint[k] * (1 - rust) + [112, 86, 70][k] * rust;
      return Math.max(0, Math.min(255, Math.round(base * shade)));
    });
    col.set([...c, 255], i * 4); chas[i] = 1;
  }
  bleed(col, chas, S, 4);
  for (let i = 0; i < S * S; i++) if (!col[i * 4 + 3]) col.set([...paint, 255], i * 4);
  return {
    P, UV, NS, T,
    normalPng: writePng(size, size, nmap),
    colourPng: writePng(S, S, col),
    stats: { vertices: `${sharp.was} -> ${sharp.nv}`, ao: +(aoSum / aoN).toFixed(3) },
  };
}
