// node build/close-gap.mjs nameHull kind[#i] lo back : barrels that begin clear of the sleeve they come out of are drawn on back into it. In the barrels' own
// frame (trunnion 0, +z down the bore), every run of the elevating part that begins within 8 cm of `lo` has its root ring brought back to `back`.
// With `back` past `lo` it is the other end: a run that ends at `lo` has its tip brought forward to `back`, and slivers (8 faces or fewer) that began there go.
import fs from 'node:fs'; import { decode, encode } from './elevate-whole.mjs';
const [name, kk, lo, back] = process.argv.slice(2), [kind, only] = kk.split('#'), LO = +lo, BACK = +back, FORE = +back > +lo; if (/^(yamato|satsuma2?)Hull$/.test(name)) throw new Error('finished: left alone');
const file = new URL(`../client/js/render/${name}.data.js`, import.meta.url).pathname; let src = fs.readFileSync(file, 'utf8'); const m = /export const GUNS = (.*?);\n/s.exec(src), G = JSON.parse(m[1]), g = G[kind], said = [];
const mend = (p, i) => { if (!p?.guns) return; const h = decode(p.guns), n = h.P.length / 3, U = [...Array(n).keys()], fd = (q) => { while (U[q] !== q) q = U[q] = U[U[q]]; return q; }, at = new Map();
  for (let v = 0; v < n; v++) { const k = [0, 1, 2].map((c) => Math.round(h.P[v * 3 + c] * 100)).join(); if (at.has(k)) U[fd(v)] = fd(at.get(k)); else at.set(k, v); } for (let t = 0; t < h.T.length; t += 3) { U[fd(h.T[t + 1])] = fd(h.T[t]); U[fd(h.T[t + 2])] = fd(h.T[t]); }
  const R = new Map(); for (let v = 0; v < n; v++) { const r = fd(v), z = h.P[v * 3 + 2]; let e = R.get(r); if (!e) R.set(r, e = { v: [], lo: 9e9, hi: -9e9, f: [] }); e.v.push(v); e.lo = Math.min(e.lo, z); e.hi = Math.max(e.hi, z); } for (let t = 0; t < h.T.length; t += 3) R.get(fd(h.T[t])).f.push(t);
  const P = [...h.P], gone = new Set(); let c = 0;
  for (const e of R.values()) { const long = e.hi - e.lo > 0.3; if (FORE && long && Math.abs(e.lo - LO) < 0.08 && e.f.length <= 8) { for (const t of e.f) gone.add(t); continue; } if (!long || Math.abs((FORE ? e.hi : e.lo) - LO) >= 0.08) continue;
    c++; for (const v of e.v) if (FORE ? P[v * 3 + 2] > e.hi - 0.03 : P[v * 3 + 2] < e.lo + 0.03) P[v * 3 + 2] = BACK; }
  const T = [...h.T].filter((_, q) => !gone.has(q - q % 3));
  if (c) { p.guns = encode({ P, N: h.N, C: h.C, T }); said.push(`#${i}: ${c}`); } };
if (only === undefined) mend(g, 'own'); (g.each || []).forEach((p, i) => { if (only === undefined || +only === i) mend(p, i); }); if (only !== undefined && !g.each?.[+only]) mend(g, 'own');
fs.writeFileSync(file, src.replace(m[0], () => `export const GUNS = ${JSON.stringify(G)};\n`)); console.log(name, kind, said.join(' ') || 'nothing begins there');
