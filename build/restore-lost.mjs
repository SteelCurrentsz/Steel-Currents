// node build/restore-lost.mjs <fine dir> <old dir> nameHull ... : whole small parts that thinning ate (a mast's lattice, a funnel's pipes, stays), put back.
// <fine dir> holds the hull built with FINE=1, <old dir> her data as first built. A joined run of the fine build none of whose corners is in either her
// data now or her first data, and which lies nowhere on what she has, was dropped by thinning (one she had at first and has not now was let go on purpose, and stays off).
//   MIN=0.15 m2 the least worth having, LOW=1.5 m, NOT='x0,y0,z0,x1,y1,z1;...' boxes to leave alone, TELL=n lists the biggest, WRITE=1 does it
import fs from 'node:fs'; import { readHull, writeHull, tidy } from './heal-hull.mjs';
const E = process.env, [, , FINE, OLD, ...names] = process.argv, MIN = Number(E.MIN || 0.15), LOW = Number(E.LOW || 1.5) * 100, RX = /HULL_B64 = ["'`]([A-Za-z0-9+/=]+)/, DIR = new URL('../client/js/render/', import.meta.url).pathname;
const NOT = (E.NOT || '').split(';').filter(Boolean).map((b) => b.split(',').map((v) => Number(v) * 100)), hull = (f) => { const src = fs.readFileSync(f, 'utf8'), m = RX.exec(src); return { src, b: m[1], H: readHull(m[1]) }; };
const K = (x, y, z) => ((x + 40000) * 80000 + (y + 40000)) * 80000 + (z + 40000), C = 10, M = 100;
for (const name of names) {
  if (/^(yamato|satsuma2?)Hull$/.test(name)) { console.log(`${name}: finished, left alone`); continue; }
  const file = `${DIR}${name}.data.js`, { src, b, H } = hull(file), O = hull(`${OLD}/${name}.data.js`).H, F = hull(`${FINE}/${name}.data.js`).H, have = new Set();
  for (const X of [H, O]) for (const s of X.slices) for (let i = 0; i < s.P.length; i += 3) have.add(K(s.P[i], s.P[i + 1], s.P[i + 2]));
  const U = [], at = new Map(), fd = (i) => { while (U[i] !== i) i = U[i] = U[U[i]]; return i; }, id = (s, v) => { const k = K(s.P[v * 3], s.P[v * 3 + 1], s.P[v * 3 + 2]); let n = at.get(k); if (n === undefined) { at.set(k, n = U.length); U.push(n); } return n; };
  for (const s of F.slices) for (let t = 0; t < s.T.length; t += 3) { const a = id(s, s.T[t]); U[fd(id(s, s.T[t + 1]))] = fd(a); U[fd(id(s, s.T[t + 2]))] = fd(a); }
  const R = new Map(); for (const [k, i] of at) { const r = fd(i); let q = R.get(r); if (!q) R.set(r, q = { n: 0, hit: 0, f: [], a: 0, lo: [1e9, 1e9, 1e9], hi: [-1e9, -1e9, -1e9], c: new Set() }); q.n++; if (have.has(k)) q.hit++; }
  const pts = (s, t) => [0, 1, 2].map((k) => { const i = s.T[t + k] * 3; return [s.P[i], s.P[i + 1], s.P[i + 2]]; }), area = (p) => { const u = [0, 1, 2].map((e) => p[1][e] - p[0][e]), w = [0, 1, 2].map((e) => p[2][e] - p[0][e]); return Math.hypot(u[1] * w[2] - u[2] * w[1], u[2] * w[0] - u[0] * w[2], u[0] * w[1] - u[1] * w[0]) / 2e4; };
  F.slices.forEach((s, si) => { for (let t = 0; t < s.T.length; t += 3) { const q = R.get(fd(id(s, s.T[t]))); if (q.hit > q.n * 0.12) continue; const p = pts(s, t); q.f.push([si, t]); q.a += area(p); for (const v of p) for (let e = 0; e < 3; e++) { q.lo[e] = Math.min(q.lo[e], v[e]); q.hi[e] = Math.max(q.hi[e], v[e]); } } });
  // Rigging stays off: a long run with less than a hand's skin to the metre.
  const wire = (q) => { const L = Math.hypot(...q.hi.map((v, e) => v - q.lo[e])) / 100; return L > 5 && q.a / L < Number(E.WIRE || 0.25); };
  const cand = [...R.values()].filter((q) => q.f.length && q.f.length < 9000 && q.a >= MIN && q.lo[1] >= LOW && q.f.length < q.a * Number(E.DENSE || 250) + 60 && !wire(q) && !NOT.some((n) => [0, 1, 2].every((e) => q.lo[e] >= n[e] && q.hi[e] <= n[e + 3])));
  // Which of them lies on something she has: her faces walked only where a candidate is.
  const big = new Set(), g = (v, c) => K(Math.floor(v[0] / c), Math.floor(v[1] / c), Math.floor(v[2] / c)), split = (p, c, f, keep) => { const st = [p]; while (st.length) { const q = st.pop(); if (keep && !keep(q)) continue; let L = 0, w = 0; for (let e = 0; e < 3; e++) { const l = Math.hypot(...q[e].map((v, i) => v - q[(e + 1) % 3][i])); if (l > L) { L = l; w = e; } } if (L <= c * 0.9) { for (const v of q) f(v); continue; } const A = q[w], B = q[(w + 1) % 3], D = q[(w + 2) % 3], m = A.map((v, i) => (v + B[i]) / 2); st.push([A, m, D], [m, B, D]); } };
  for (const q of cand) for (const [si, t] of q.f) split(pts(F.slices[si], t), C, (v) => { q.c.add(g(v, C)); big.add(g(v, M)); });
  const cells = new Set(), hits = (q) => { const lo = [0, 1, 2].map((e) => Math.floor((Math.min(q[0][e], q[1][e], q[2][e]) - 15) / M)), hi = [0, 1, 2].map((e) => Math.floor((Math.max(q[0][e], q[1][e], q[2][e]) + 15) / M)); if ((hi[0] - lo[0] + 1) * (hi[1] - lo[1] + 1) * (hi[2] - lo[2] + 1) > 4000) return true; for (let x = lo[0]; x <= hi[0]; x++) for (let y = lo[1]; y <= hi[1]; y++) for (let z = lo[2]; z <= hi[2]; z++) if (big.has(K(x, y, z))) return true; return false; };
  for (const X of [H, O]) for (const s of X.slices) for (let t = 0; t < s.T.length; t += 3) split(pts(s, t), C, (v) => cells.add(g(v, C)), hits);
  const near = (k) => { for (let x = -1; x <= 1; x++) for (let y = -1; y <= 1; y++) for (let z = -1; z <= 1; z++) if (cells.has(k + (x * 80000 + y) * 80000 + z)) return true; return false; };
  const lost = cand.filter((q) => { let n = 0; for (const k of q.c) if (near(k)) n++; q.on = n / q.c.size; return q.on < 0.35; }).sort((p, q) => q.a - p.a);
  console.log(`${name}: ${lost.length} parts, ${lost.reduce((n, q) => n + q.a, 0).toFixed(0)} m2, ${lost.reduce((n, q) => n + q.f.length, 0)} faces`, lost.slice(0, Number(E.TELL || 6)).map((q) => `${q.a.toFixed(1)}@${q.lo.map((v, e) => ((v + q.hi[e]) / 200).toFixed(1))}~${q.hi.map((v, e) => ((v - q.lo[e]) / 100).toFixed(1)).join('x')}`).join(' ; '));
  if (!E.WRITE || !lost.length) continue;
  for (const [si, s] of F.slices.entries()) { const N = { P: [], N: [], C: [], T: [], surface: s.surface }; for (const q of lost) for (const [i, t] of q.f) if (i === si) for (let k = 0; k < 3; k++) { const v = s.T[t + k] * 3; N.T.push(N.P.length / 3); for (let e = 0; e < 3; e++) { N.P.push(s.P[v + e]); N.N.push(s.N[v + e]); N.C.push(s.C[v + e]); } } if (N.T.length) H.slices.push(N); }
  H.slices = tidy(H.slices); fs.writeFileSync(file, src.replace(b, () => writeHull(H)));
}
