// node build/mend-hull.mjs <nameHull> '<json>' : a hand fix to a ship's hull data.
//   drop: [{ x:[a,b], y:[a,b], z:[a,b], long?: m, short?: m, thin?: m }]  loose runs wholly inside a box go
//         (long: only runs this long or more; short: no longer than this; thin: this wide on the whole at most)
//   faces: [{ x, y, z }]           every face wholly inside goes, joined to her or not
//   across: [{ at: y, x, z }]     every face wholly inside that reaches both sides of a height goes
//   posts: [{ x, z, y:[a,b], r, x1?, z1?, sides? }]  a round post the model leaves out, foot to head
// Metres, in her own frame. DRY=1 only lists the runs. Runs meet corner to corner.
import fs from 'node:fs';
import { readHull, writeHull, tidy } from './heal-hull.mjs';
const [, , name, json] = process.argv, DRY = !!process.env.DRY, J = JSON.parse(json), file = new URL(`../client/js/render/${name}.data.js`, import.meta.url);
if (/^(yamato|satsuma2?)Hull$/.test(name)) throw new Error('finished: left alone');
const src = fs.readFileSync(file, 'utf8'), m = /(HULL_B64 = ["'`])([A-Za-z0-9+/=]+)/.exec(src), H = readHull(m[2]);
const id = new Map(), up = [], ids = H.slices.map((s) => { const r = new Int32Array(s.P.length / 3); for (let v = 0; v < r.length; v++) { const k = `${s.P[v * 3]},${s.P[v * 3 + 1]},${s.P[v * 3 + 2]}`; let i = id.get(k); if (i === undefined) { id.set(k, i = up.length); up.push(i); } r[v] = i; } return r; });
const find = (i) => { while (up[i] !== i) i = up[i] = up[up[i]]; return i; }, C = 'xyz';
H.slices.forEach((s, q) => { const r = ids[q]; for (let i = 0; i < s.T.length; i += 3) { const a = find(r[s.T[i]]); up[find(r[s.T[i + 1]])] = a; up[find(r[s.T[i + 2]])] = a; } });
const runs = new Map(), P = (s, v) => [s.P[v * 3] / 100, s.P[v * 3 + 1] / 100, s.P[v * 3 + 2] / 100], inside = (b, lo, hi) => [0, 1, 2].every((c) => !b[C[c]] || (lo[c] >= b[C[c]][0] && hi[c] <= b[C[c]][1]));
H.slices.forEach((s, q) => { const r = ids[q]; for (let i = 0; i < s.T.length; i += 3) { const k = find(r[s.T[i]]); let c = runs.get(k); if (!c) runs.set(k, c = { n: 0, a: 0, lo: [1e9, 1e9, 1e9], hi: [-1e9, -1e9, -1e9] }); c.n++; const p = [0, 1, 2].map((j) => P(s, s.T[i + j])); for (const t of p) for (let j = 0; j < 3; j++) { c.lo[j] = Math.min(c.lo[j], t[j]); c.hi[j] = Math.max(c.hi[j], t[j]); } const u = p[1].map((v, j) => v - p[0][j]), w = p[2].map((v, j) => v - p[0][j]); c.a += Math.hypot(u[1] * w[2] - u[2] * w[1], u[2] * w[0] - u[0] * w[2], u[0] * w[1] - u[1] * w[0]) / 2; } });
const go = new Set();
for (const b of J.drop || []) for (const [k, c] of runs) { if (!inside(b, c.lo, c.hi)) continue; const L = Math.hypot(...c.hi.map((v, j) => v - c.lo[j])); if (b.long && L < b.long) continue; if (b.short && L > b.short) continue; if (b.thin && c.a / L > b.thin) continue; go.add(k); console.log(`   ${c.n} faces ${L.toFixed(1)} m ${c.lo.map((v, j) => `${v.toFixed(1)}..${c.hi[j].toFixed(1)}`).join(' ')}`); }
let gone = 0; H.slices.forEach((s, q) => { const r = ids[q], T = []; for (let i = 0; i < s.T.length; i += 3) { const p = [0, 1, 2].map((j) => P(s, s.T[i + j])); if (go.has(find(r[s.T[i]])) || (J.faces || []).some((b) => p.every((t) => inside(b, t, t))) || (J.across || []).some((b) => Math.min(...p.map((t) => t[1])) < b.at && Math.max(...p.map((t) => t[1])) > b.at && p.every((t) => inside(b, t, t)))) { gone++; continue; } T.push(s.T[i], s.T[i + 1], s.T[i + 2]); } s.T = T; });
const news = { surface: 0, P: [], N: [], C: [], T: [] };
for (const o of J.posts || []) {
  // In the paint of whatever of hers stands nearest its foot.
  let near = null, nd = 1e9; for (const s of H.slices) for (const v of new Set(s.T)) { const p = P(s, v), d = Math.hypot(p[0] - o.x, p[1] - o.y[0], p[2] - o.z); if (d < nd) { nd = d; near = [s.C[v * 3], s.C[v * 3 + 1], s.C[v * 3 + 2]]; } }
  const n = o.sides || 8, x1 = o.x1 ?? o.x, z1 = o.z1 ?? o.z, R1 = o.r1 ?? o.r, at = news.P.length / 3, col = o.colour || near;
  for (let i = 0; i <= n; i++) { const a = i / n * Math.PI * 2, c = Math.cos(a), s = Math.sin(a); for (const [x, y, z, r] of [[o.x, o.y[0], o.z, o.r], [x1, o.y[1], z1, R1]]) { news.P.push(Math.round((x + c * r) * 100), Math.round(y * 100), Math.round((z + s * r) * 100)); news.N.push(Math.round(c * 127), 0, Math.round(s * 127)); news.C.push(...col); } }
  for (let i = 0; i < n; i++) { const a = at + i * 2; news.T.push(a, a + 1, a + 3, a, a + 3, a + 2); }
  const top = news.P.length / 3; for (let i = 0; i <= n; i++) { news.P.push(...news.P.slice((at + i * 2 + 1) * 3, (at + i * 2 + 1) * 3 + 3)); news.N.push(0, 127, 0); news.C.push(...col); } for (let i = 1; i < n - 1; i++) news.T.push(top, top + i + 1, top + i);
}
console.log(`${name}: ${gone} faces off, ${news.T.length / 3} put in`);
if (!DRY) { H.slices = tidy([...H.slices.filter((s) => s.T.length), ...(news.T.length ? [news] : [])]); fs.writeFileSync(file, src.slice(0, m.index + m[1].length) + writeHull(H) + src.slice(m.index + m[0].length)); }
