// node build/wall-greys.mjs nameHull ... : flat walls and decks painted in several steel greys a triangle at a time (dark wedges across a flat side), listed by the lesser paint's area.
// FIX=1 gives each flat sheet its main grey. UP=1 only what faces up, UP=0 only what does not. LEAST=1 m2 of lesser paint in a sheet. GREYS='[[..]]' the paints taken as one steel.
// A lesser patch whose edges run as the wall's own (a painted square, a door: four corners, no wedge) is not told apart: look first.
import fs from 'node:fs'; import { readHull, writeHull, tidy } from './heal-hull.mjs';
const E = process.env, LEAST = Number(E.LEAST || 1), RX = /HULL_B64 = ["'`]([A-Za-z0-9+/=]+)/, GREYS = new Set(JSON.parse(E.GREYS || '[[37,39,44],[29,30,34],[19,20,23]]').map((c) => c.join())), BOX = E.BOX && JSON.parse(E.BOX);
for (const name of process.argv.slice(2)) {
  if (/^(yamato|satsuma2?)Hull$/.test(name) && E.FIX) continue;
  const file = new URL(`../client/js/render/${name}.data.js`, import.meta.url).pathname, src = fs.readFileSync(file, 'utf8'), m = RX.exec(src); if (!m) continue;
  const H = readHull(m[1]), F = [], up = [], edge = new Map();
  const find = (i) => { while (up[i] !== i) i = up[i] = up[up[i]]; return i; };
  for (const s of H.slices) for (let t = 0; t < s.T.length; t += 3) { const v = [s.T[t], s.T[t + 1], s.T[t + 2]], c = [0, 1, 2].map((k) => s.C[v[0] * 3 + k]).join(); if (!GREYS.has(c)) continue; const p = v.map((i) => [s.P[i * 3], s.P[i * 3 + 1], s.P[i * 3 + 2]]); if (BOX && !p.every((q) => q.every((e, k) => e >= BOX[k] * 100 && e <= BOX[k + 3] * 100))) continue; const u = p[1].map((e, k) => e - p[0][k]), w = p[2].map((e, k) => e - p[0][k]), f = [u[1] * w[2] - u[2] * w[1], u[2] * w[0] - u[0] * w[2], u[0] * w[1] - u[1] * w[0]], l = Math.hypot(...f); if (l < 1) continue; const n = f.map((e) => e / l);
    if (E.UP === '1' && n[1] < 0.95) continue; if (E.UP === '0' && Math.abs(n[1]) > 0.5) continue;
    const i = F.length; F.push({ s, t, c, n, a: l / 2e4, p }); up.push(i); for (let k = 0; k < 3; k++) { const a = p[k].join(), b = p[(k + 1) % 3].join(), K = a < b ? `${a}|${b}` : `${b}|${a}`; for (const j of edge.get(K) || []) { const g = F[j].n; if (g[0] * n[0] + g[1] * n[1] + g[2] * n[2] > 0.995) up[find(i)] = find(j); } (edge.get(K) || edge.set(K, []).get(K)).push(i); } }
  const R = new Map(); F.forEach((f, i) => { const k = find(i); (R.get(k) || R.set(k, []).get(k)).push(f); });
  let tot = 0, n = 0; const list = [], news = new Map(), gone = new Set();
  for (const r of R.values()) { const by = new Map(); for (const f of r) by.set(f.c, (by.get(f.c) || 0) + f.a); if (by.size < 2) continue; const o = [...by].sort((x, y) => y[1] - x[1]), less = o.slice(1).reduce((x, y) => x + y[1], 0); if (less < LEAST) continue; tot += less; list.push([less, o[0], r[0]]);
    if (E.FIX) { const to = o[0][0].split(',').map(Number); for (const f of r) if (f.c !== o[0][0]) { n++; gone.add(f); let N = news.get(f.s.surface); if (!N) news.set(f.s.surface, N = { P: [], N: [], C: [], T: [], surface: f.s.surface }); for (let k = 0; k < 3; k++) { const v = f.s.T[f.t + k]; N.T.push(N.P.length / 3); for (let c = 0; c < 3; c++) { N.P.push(f.s.P[v * 3 + c]); N.N.push(f.s.N[v * 3 + c]); N.C.push(to[c]); } } } } }
  if (n) { const G = new Map(); for (const f of gone) (G.get(f.s) || G.set(f.s, new Set()).get(f.s)).add(f.t); for (const [s, g] of G) { const T = []; for (let t = 0; t < s.T.length; t += 3) if (!g.has(t)) T.push(s.T[t], s.T[t + 1], s.T[t + 2]); s.T = T; } H.slices = tidy([...H.slices, ...news.values()].filter((s) => s.T.length)); fs.writeFileSync(file, src.replace(m[1], () => writeHull(H))); }
  if (list.length) console.log(`${tot.toFixed(0)} m2 ${name}: ${list.length} sheets${E.FIX ? `, ${n} faces painted` : ''} ${list.sort((a, b) => b[0] - a[0]).slice(0, 5).map((l) => `${l[0].toFixed(0)} of ${(l[0] + l[1][1]).toFixed(0)} main ${l[1][0].split(',')[0]}@${l[2].p[0].map((e) => (e / 100).toFixed(1)).join()}`).join(' ; ')}`);
}
