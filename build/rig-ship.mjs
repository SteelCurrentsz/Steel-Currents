// node build/rig-ship.mjs nameHull lines.txt : strings a ship's own stays and aerials as thin round wires.
//
// lines.txt holds the wires kriss-hull found in her model (a build with
// `wireTubes` and TUBEDUMP=1: "tube L .. at x,y,z -> x,y,z"). Each is brought
// to the nearest steel of her hull as it is now, and only one that reaches
// something at both ends (her, or a wire already strung) goes on, so none
// hangs in the air. Wires drawn twice side by side become one.
//   R=0.025 radius   REACH=0.7 how far an end may be brought   EXT=5 how far it may be run on along its own line   MINLEN=3   DRY=1 TELL=1
import fs from 'node:fs'; import { readHull, writeHull, tidy } from './heal-hull.mjs';
const E = process.env, [, , name, list] = process.argv, R = Number(E.R || 0.025), REACH = Number(E.REACH || 0.7), EXT = Number(E.EXT || 5), MINLEN = Number(E.MINLEN || 3), COL = (E.COL || '29,30,34').split(',').map(Number);
if (/^(yamato|satsuma2?)Hull$/.test(name)) throw new Error('finished: left alone');
const file = new URL(`../client/js/render/${name}.data.js`, import.meta.url).pathname, src = fs.readFileSync(file, 'utf8'), m = /HULL_B64 = ["'`]([A-Za-z0-9+/=]+)/.exec(src), H = readHull(m[1]);
const sub = (a, b) => a.map((v, i) => v - b[i]), dot = (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2], len = (a) => Math.hypot(...a), X = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]], mix = (a, b, t) => a.map((v, i) => v + (b[i] - v) * t);
// her faces, in metre cells
const G = new Map(), cell = (p) => p.map(Math.floor).join();
for (const s of H.slices) for (let t = 0; t < s.T.length; t += 3) { const f = [0, 1, 2].map((k) => [0, 1, 2].map((j) => s.P[s.T[t + k] * 3 + j] / 100)); if (Math.max(f[0][1], f[1][1], f[2][1]) < 4) continue; const lo = [0, 1, 2].map((k) => Math.floor(Math.min(f[0][k], f[1][k], f[2][k]))), hi = [0, 1, 2].map((k) => Math.floor(Math.max(f[0][k], f[1][k], f[2][k]))); for (let i = lo[0]; i <= hi[0]; i++) for (let j = lo[1]; j <= hi[1]; j++) for (let k = lo[2]; k <= hi[2]; k++) { const q = `${i},${j},${k}`; (G.get(q) || G.set(q, []).get(q)).push(f); } }
/** The point of face f nearest p. */
const onFace = (p, [a, b, c]) => { const ab = sub(b, a), ac = sub(c, a), ap = sub(p, a), n = X(ab, ac), l = dot(n, n); if (l > 1e-10) { const v = dot(X(ap, ac), n) / l, w = dot(X(ab, ap), n) / l; if (v >= 0 && w >= 0 && v + w <= 1) return a.map((e, i) => e + ab[i] * v + ac[i] * w); } let best = null, d = 1e9; for (const [q, r] of [[a, b], [b, c], [c, a]]) { const u = sub(r, q), t = Math.max(0, Math.min(1, dot(sub(p, q), u) / (dot(u, u) || 1))), z = mix(q, r, t), e = len(sub(z, p)); if (e < d) { d = e; best = z; } } return best; };
const steel = (p) => { let best = null, d = REACH; for (let i = -1; i < 2; i++) for (let j = -1; j < 2; j++) for (let k = -1; k < 2; k++) for (const f of G.get(cell([p[0] + i, p[1] + j, p[2] + k])) || []) { const q = onFace(p, f), e = len(sub(q, p)); if (e < d) { d = e; best = q; } } return best; };
let L = [...fs.readFileSync(list, 'utf8').matchAll(/tube L \S+ .*? at (\S+) -> (\S+)/g)].map((q) => [q[1].split(',').map(Number), q[2].split(',').map(Number)]);
const n0 = L.length; L = L.filter(([a, b]) => len(sub(a, b)) >= MINLEN).sort((p, q) => len(sub(q[0], q[1])) - len(sub(p[0], p[1])));
const once = []; for (const w of L) if (!once.some((o) => [[0, 1], [1, 0]].some(([i, j]) => len(sub(o[0], w[i])) < 0.45 && len(sub(o[1], w[j])) < 0.45))) once.push(w);
const strung = [], onWire = (p) => { let best = null, d = REACH; for (const [a, b] of strung) { const u = sub(b, a), t = Math.max(0, Math.min(1, dot(sub(p, a), u) / dot(u, u))), z = mix(a, b, t), e = len(sub(z, p)); if (e < d) { d = e; best = z; } } return best; };
/** Where a wire, run on past its end `a` (away from `b`), first meets steel. */
const on = (a, b) => { const l = len(sub(a, b)), d = sub(a, b).map((v) => v / l); for (let e = 0.2; e <= EXT; e += 0.15) { const p = a.map((v, i) => v + d[i] * e), q = steel(p); if (q && len(sub(q, p)) < 0.3) return q; } return null; };
let left = once; for (let pass = 0; pass < 4; pass++) { const next = []; for (const [a, b] of left) { const p = steel(a) || onWire(a) || on(a, b), q = steel(b) || onWire(b) || on(b, a); if (p && q && len(sub(p, q)) >= MINLEN * 0.8) strung.push([p, q]); else next.push([a, b]); } if (next.length === left.length) break; left = next; }
console.log(`${name}: ${n0} wires in her model, ${once.length} apart, ${strung.length} strung`); for (const w of left) if (E.TELL) console.log('  loose', w.map((p) => p.join()).join(' -> '), steel(w[0]) ? '' : 'a', steel(w[1]) ? '' : 'b');
if (!E.DRY) { const K = { P: [], N: [], C: [], T: [], surface: 0 }; for (const [a, b] of strung) { const d = sub(b, a).map((v) => v / len(sub(b, a))), s = Math.abs(d[1]) > 0.9 ? [1, 0, 0] : [0, 1, 0]; let u = X(d, s); u = u.map((v) => v / len(u)); const w = X(d, u), o = K.P.length / 3, M = 5; for (const p of [a, b]) for (let k = 0; k < M; k++) { const c = Math.cos(k * 2 * Math.PI / M), e = Math.sin(k * 2 * Math.PI / M), n = u.map((v, i) => v * c + w[i] * e); K.P.push(...p.map((v, i) => Math.round((v + n[i] * R) * 100))); K.N.push(...n.map((v) => Math.round(v * 127))); K.C.push(...COL); } for (let k = 0; k < M; k++) { const g = (k + 1) % M; K.T.push(o + k, o + g, o + M + k, o + g, o + M + g, o + M + k); } }
  K.surface = 2; H.slices = tidy([...H.slices, K]); fs.writeFileSync(file, src.replace(m[1], () => writeHull(H))); }
