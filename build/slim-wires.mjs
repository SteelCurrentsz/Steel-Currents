// node build/slim-wires.mjs <nameHull> [...] : aerials and stays a model draws as bars a hand across, drawn down to wires.
//
// Lists each run of her hull that is nothing but thin bars and runs a long way fore and aft: how long, how thick.
// FIX='[n,...]' (numbers off the list, or 'all') pulls every ring of points round its own middle in to R metres (0.03).
//   MIN=0.045 the thinnest listed   Y=6 the lowest a run's top may be   LEN=8 metres fore and aft
import fs from 'node:fs'; import { readHull, writeHull } from './heal-hull.mjs';
const MIN = +process.env.MIN || 0.045, Y = +process.env.Y || 6, LEN = +process.env.LEN || 8, R = +process.env.R || 0.03, FIX = process.env.FIX;
for (const name of process.argv.slice(2)) {
  if (/^(yamato|satsuma2?)Hull$/.test(name)) continue; const file = new URL(`../client/js/render/${name}.data.js`, import.meta.url); let src; try { src = fs.readFileSync(file, 'utf8'); } catch { continue; }
  const m = /(HULL_B64 = ["'`])([A-Za-z0-9+/=]+)/.exec(src); if (!m) continue; const H = readHull(m[2]);
  const at = new Map(), pts = [], U = [], fd = (i) => { while (U[i] !== i) i = U[i] = U[U[i]]; return i; }, own = [];
  for (const s of H.slices) { const a = []; for (let v = 0; v < s.P.length; v += 3) { const k = s.P[v] + ',' + s.P[v + 1] + ',' + s.P[v + 2]; let n = at.get(k); if (n === undefined) { at.set(k, n = pts.length); pts.push([s.P[v] / 100, s.P[v + 1] / 100, s.P[v + 2] / 100]); U.push(n); } a.push(n); } own.push(a); }
  H.slices.forEach((s, i) => { for (let t = 0; t < s.T.length; t += 3) { const a = fd(own[i][s.T[t]]); U[fd(own[i][s.T[t + 1]])] = a; U[fd(own[i][s.T[t + 2]])] = a; } });
  const runs = new Map(); H.slices.forEach((s, i) => { for (let t = 0; t < s.T.length; t += 3) { const r = fd(own[i][s.T[t]]); let b = runs.get(r); if (!b) runs.set(r, b = { T: [] }); b.T.push([own[i][s.T[t]], own[i][s.T[t + 1]], own[i][s.T[t + 2]]]); } });
  const found = []; for (const b of runs.values()) { if (b.T.length > 1500 || b.T.length < 4) continue; const V = [...new Set(b.T.flat())], lo = [1e9, 1e9, 1e9], hi = [-1e9, -1e9, -1e9]; for (const v of V) pts[v].forEach((x, c) => { lo[c] = Math.min(lo[c], x); hi[c] = Math.max(hi[c], x); }); if (hi[2] - lo[2] < LEN || hi[1] < Y) continue;
    const W = new Map(V.map((v) => [v, v])), f2 = (i) => { while (W.get(i) !== i) i = W.get(i); return i; }, d = (p, q) => Math.hypot(...pts[p].map((x, c) => x - pts[q][c])); let long = 0;
    for (const [p, q, r] of b.T) for (const [x, y] of [[p, q], [q, r], [r, p]]) if (d(x, y) < 0.5) W.set(f2(y), f2(x)); else long += d(x, y) / 2; const C = new Map(); for (const v of V) { const r = f2(v); (C.get(r) || C.set(r, []).get(r)).push(v); }
    const rings = [...C.values()].map((vs) => { const c = [0, 1, 2].map((k) => vs.reduce((q, v) => q + pts[v][k], 0) / vs.length); return { vs, c, r: Math.max(...vs.map((v) => Math.hypot(...pts[v].map((x, k) => x - c[k])))) }; }), rs = rings.map((q) => q.r).sort((x, y) => x - y), mid = rs[rs.length >> 1]; if (rings.length < 2 || mid < MIN || mid > 0.4 || rs[Math.floor(rs.length * 0.9)] > 0.6 || long < 40 * mid) continue; found.push({ b, rings, lo, hi, mid, max: rs.at(-1), long }); }
  if (!found.length) continue; found.sort((a, b) => b.long - a.long); const go = FIX === 'all' ? found.map((_, i) => i) : JSON.parse(FIX || '[]'); console.log(`${name}: ${found.length}`); found.forEach((q, i) => console.log(`   ${i}${go.includes(i) ? ' drawn down' : ''}: ${q.b.T.length} faces ${q.mid.toFixed(2)} m thick (to ${q.max.toFixed(2)}), ${q.lo.map((v, c) => v.toFixed(1) + '..' + q.hi[c].toFixed(1)).join(' ')}`));
  if (!go.length) continue; const move = new Map(); for (const i of go) for (const q of found[i].rings) for (const v of q.vs) { const o = pts[v].map((x, k) => x - q.c[k]), l = Math.hypot(...o); if (l > R) move.set(v, pts[v].map((x, k) => q.c[k] + (o[k] * R) / l)); }
  H.slices.forEach((s, i) => own[i].forEach((n, v) => { const p = move.get(n); if (p) for (let c = 0; c < 3; c++) s.P[v * 3 + c] = Math.round(p[c] * 100); })); fs.writeFileSync(file, src.slice(0, m.index + m[1].length) + writeHull(H) + src.slice(m.index + m[0].length));
}
