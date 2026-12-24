// node build/deck-lip.mjs nameHull y0,y1[;y0,y1...] [0.3] : runs a deck's inner edges on under the walls that stand on it.
// Where a model cuts its deck out round a deckhouse and the house's walls stand a hand inside the cut, there is a slit round its foot.
// Every open edge of a plate that lies flat and looks up, between y0 and y1, with a wall standing on it, or under it, within that width beyond it gets a strip as far as
// the wall and 6 cm on, 6 mm lower, in its own paint and surface. Edges by her side (SIDE=1.2 metres in from her outline there) are left, or the strip would stand out over the sea. BOX=x0,z0,x1,z1, DRY=1 lists.
import fs from 'node:fs'; import { readHull, writeHull, tidy } from './heal-hull.mjs';
const [, , name, bands, w = '0.3'] = process.argv, W = Number(w) * 100, SIDE = Number(process.env.SIDE || 1.2) * 100, YS = bands.split(';').map((b) => b.split(',').map((v) => v * 100)), B = process.env.BOX?.split(',').map((v) => v * 100);
if (/^(yamato|satsuma2?)Hull$/.test(name)) throw new Error('finished: left alone');
const file = new URL(`../client/js/render/${name}.data.js`, import.meta.url).pathname, src = fs.readFileSync(file, 'utf8'), m = /HULL_B64 = ["'`]([A-Za-z0-9+/=]+)/.exec(src), H = readHull(m[1]), E = new Map(), half = new Map(), walls = [];
for (const s of H.slices) for (let t = 0; t < s.T.length; t += 3) {
  const v = [0, 1, 2].map((k) => s.T[t + k] * 3), p = v.map((i) => [s.P[i], s.P[i + 1], s.P[i + 2]]);
  { const u = p[1].map((e, k) => e - p[0][k]), w = p[2].map((e, k) => e - p[0][k]), c = [u[1] * w[2] - u[2] * w[1], u[2] * w[0] - u[0] * w[2], u[0] * w[1] - u[1] * w[0]], l = Math.hypot(...c), lo = Math.min(p[0][1], p[1][1], p[2][1]), hi = Math.max(p[0][1], p[1][1], p[2][1]); if (l && Math.abs(c[1]) < 0.35 * l && hi - lo > 40) walls.push({ p, lo, hi }); }
  for (const q of p) { const k = Math.round(q[2] / 100), a = Math.abs(q[0]); if (q[1] > YS[0][0] - 150 && q[1] < YS[0][1] + 20 && a > (half.get(k) || 0)) half.set(k, a); }
  if (p[0].join() === p[1].join() || p[1].join() === p[2].join() || p[0].join() === p[2].join()) continue;
  for (let k = 0; k < 3; k++) { const a = p[k].join(), b = p[(k + 1) % 3].join(), id = a < b ? `${a}|${b}` : `${b}|${a}`; const e = E.get(id); if (e) e.n++; else E.set(id, { n: 1, s, v, p, k }); }
}
// How far from (x, z) along u the first wall crosses at height y; null for none within W.
const wallAt = (x, z, u, y) => { let best = null; for (const { p, lo, hi } of walls) { if (lo > y || hi < y) continue; const q = []; for (let k = 0; k < 3; k++) { const a = p[k], b = p[(k + 1) % 3]; if ((a[1] < y) === (b[1] < y)) continue; const f = (y - a[1]) / (b[1] - a[1]); q.push([a[0] + (b[0] - a[0]) * f, a[2] + (b[2] - a[2]) * f]); }
  if (q.length < 2) continue; const e = [q[1][0] - q[0][0], q[1][1] - q[0][1]], det = u[0] * -e[1] + e[0] * u[1]; if (Math.abs(det) < 1e-6) continue; const r = [q[0][0] - x, q[0][1] - z], d = (r[0] * -e[1] + e[0] * r[1]) / det, t = (u[0] * r[1] - u[1] * r[0]) / det; if (t < 0 || t > 1 || d < -4 || d > W) continue; if (best === null || d < best) best = d; } return best; };
let n = 0, len = 0; const add = new Map();
for (const { n: c, s, v, p, k } of E.values()) {
  if (c > 1) continue; const a = p[k], b = p[(k + 1) % 3], o = p[(k + 2) % 3], y = [a, b, o].map((q) => q[1]);
  if (!YS.some(([l, h]) => Math.min(...y) >= l && Math.max(...y) <= h) || Math.max(...y) - Math.min(...y) > 40 || s.N[v[k] + 1] < 100) continue;
  const mid = [(a[0] + b[0]) / 2, (a[2] + b[2]) / 2], d = [b[0] - a[0], b[2] - a[2]], L = Math.hypot(...d); if (L < 3) continue;
  if (B && (mid[0] < B[0] || mid[1] < B[1] || mid[0] > B[2] || mid[1] > B[3])) continue;
  let u = [d[1] / L, -d[0] / L]; if (u[0] * (o[0] - mid[0]) + u[1] * (o[2] - mid[1]) > 0) u = [-u[0], -u[1]];
  if (Math.abs(mid[0]) + SIDE > (half.get(Math.round(mid[1] / 100)) || 0)) continue;
  const look = (h, need) => { const r = [0.06, 0.3, 0.5, 0.7, 0.94].map((f) => wallAt(a[0] + d[0] * f, a[2] + d[1] * f, u, h)).filter((v) => v !== null); return r.length < need ? 0 : Math.max(...r); };
  // a wall standing on it, or the top of one under it that stands further out
  const up = look(Math.max(...y) + 22, 2), under = look(Math.min(...y) - 22, 2), far = Math.max(up, under); if (far < 0.8) continue; const W2 = up >= under ? far + 6 : far + 0.5;
  const e = [d[0] / L * W2 * 0.6, d[1] / L * W2 * 0.6], q = [[a[0], a[1] - 0.6, a[2]], [b[0], b[1] - 0.6, b[2]], [b[0] + u[0] * W2 + e[0], b[1] - 0.6, b[2] + u[1] * W2 + e[1]], [a[0] + u[0] * W2 - e[0], a[1] - 0.6, a[2] + u[1] * W2 - e[1]]].map((r) => [Math.round(r[0]), Math.floor(r[1]), Math.round(r[2])]);
  if (!add.has(s)) add.set(s, []); add.get(s).push({ q, i: v[k] }); n++; len += L / 100;
}
for (const [s, list] of add) { const P = Array.from(s.P), N = Array.from(s.N), C = Array.from(s.C), T = Array.from(s.T); for (const { q, i } of list) { const o = P.length / 3; for (const r of q) { P.push(...r); N.push(0, 127, 0); C.push(s.C[i], s.C[i + 1], s.C[i + 2]); }
  const [a, b, c] = q, up = (b[2] - a[2]) * (c[0] - a[0]) - (b[0] - a[0]) * (c[2] - a[2]) > 0; T.push(...(up ? [o, o + 1, o + 2, o, o + 2, o + 3] : [o, o + 2, o + 1, o, o + 3, o + 2])); } Object.assign(s, { P, N, C, T }); }
console.log(`${name}: ${n} edges, ${len.toFixed(0)} m of slit closed`);
if (n && !process.env.DRY) { H.slices = tidy(H.slices); fs.writeFileSync(file, src.replace(m[1], () => writeHull(H))); }
