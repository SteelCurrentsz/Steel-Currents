// node build/round-wires.mjs [nameHull ...] : wires drawn as ribbons, made round.
// A stay or an aerial a centimetre or two across and flat shows as dashes in
// the sky, or not at all edge on. Every loose run of faces that is one long
// thin line (LEN, 2.5 m or more; under WIDE, 3.2 cm, across on the whole) and
// lies on no plate is drawn again as a round wire (R, 2 cm) along its own
// line and sag. DRY=1 only says what it would do.
import fs from 'node:fs';
import { readHull, writeHull, tidy } from './heal-hull.mjs';
const E = process.env, DIR = new URL('../client/js/render/', import.meta.url), WIDE = Number(E.WIDE || 3.2), LEN = Number(E.LEN || 2.5) * 100, R = Number(E.R || 2), DRY = !!E.DRY;
const names = process.argv.length > 2 ? process.argv.slice(2) : fs.readdirSync(DIR).filter((f) => /Hull\.data\.js$/.test(f)).map((f) => f.slice(0, -8));
const sub = (a, b) => [a[0] - b[0], a[1] - b[1], a[2] - b[2]], len = (a) => Math.hypot(...a), dot = (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2], cross = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]];
for (const name of names) {
  if (/^(yamato|satsuma2?)Hull$/.test(name)) continue;
  const file = new URL(`${name}.data.js`, DIR), src = fs.readFileSync(file, 'utf8'), m = /(HULL_B64 = ["'`])([A-Za-z0-9+/=]+)/.exec(src); if (!m) continue;
  const H = readHull(m[2]); if (!H) continue;
  // Runs of faces that meet corner to corner.
  const id = new Map(), up = [], pt = [], ids = H.slices.map((s) => { const r = new Int32Array(s.P.length / 3); for (let v = 0; v < r.length; v++) { const k = ((s.P[v * 3] + 32768) * 65536 + s.P[v * 3 + 1] + 32768) * 65536 + s.P[v * 3 + 2] + 32768; let i = id.get(k); if (i === undefined) { id.set(k, i = up.length); up.push(i); pt.push([s.P[v * 3], s.P[v * 3 + 1], s.P[v * 3 + 2]]); } r[v] = i; } return r; });
  const find = (i) => { while (up[i] !== i) i = up[i] = up[up[i]]; return i; };
  H.slices.forEach((s, q) => { const r = ids[q]; for (let i = 0; i < s.T.length; i += 3) { const a = find(r[s.T[i]]); up[find(r[s.T[i + 1]])] = a; up[find(r[s.T[i + 2]])] = a; } });
  const runs = new Map();
  H.slices.forEach((s, q) => { const r = ids[q]; for (let i = 0; i < s.T.length; i += 3) { const k = find(r[s.T[i]]); let c = runs.get(k); if (!c) runs.set(k, c = { n: 0, a: 0, pts: new Set(), col: [s.C[s.T[i] * 3], s.C[s.T[i] * 3 + 1], s.C[s.T[i] * 3 + 2]], surface: s.surface }); if (++c.n > 200) continue; const p = [0, 1, 2].map((j) => r[s.T[i + j]]); p.forEach((v) => c.pts.add(v)); c.a += len(cross(sub(pt[p[1]], pt[p[0]]), sub(pt[p[2]], pt[p[0]]))) / 2; } });
  const wires = new Map();
  for (const [k, c] of runs) {
    if (c.n > 200) continue; const P = [...c.pts].map((i) => pt[i]), far = (o) => P.reduce((b, p) => (len(sub(p, o)) > len(sub(b, o)) ? p : b), P[0]), a = far(P[0]), b = far(a), L = len(sub(b, a));
    if (L < LEN || c.a / L > WIDE) continue; const d = sub(b, a).map((v) => v / L);
    // Her line, from what lies at each place along it; no wire if anything strays from that.
    const at = P.map((p) => [dot(sub(p, a), d), p]).sort((x, y) => x[0] - y[0]), line = []; let g = [at[0]];
    const shut = () => line.push([0, 1, 2].map((j) => g.reduce((s, q) => s + q[1][j], 0) / g.length)); let ok = true;
    for (const q of at.slice(1)) { if (q[0] - g[0][0] > 12) { shut(); g = [q]; } else { g.push(q); if (len(sub(q[1], g[0][1])) > 18) ok = false; } } shut();
    if (!ok || line.length < 2) continue;
    for (let i = 1; i < line.length && ok; i++) { const e = sub(line[i], line[i - 1]); if (dot(e, d) < 0.8 * len(e)) ok = false; }
    if (ok) wires.set(k, { ...c, line, L });
  }
  // (A sliver of plating lies on other plates all along; a wire does not.)
  const big = new Map(), C = 25, cell = (p) => p.map((v) => Math.floor(v / C)).join(), wanted = new Map();
  for (const w of wires.values()) { w.on = 0; w.s = []; for (let i = 1; i <= 9; i++) { const t = i / 10 * (w.line.length - 1), j = Math.min(w.line.length - 2, Math.floor(t)), f = t - j, p = w.line[j].map((v, c) => v + (w.line[j + 1][c] - v) * f); const s = { p, w, hit: false }; w.s.push(s); for (let x = -1; x <= 1; x++) for (let y = -1; y <= 1; y++) for (let z = -1; z <= 1; z++) { const k = cell([p[0] + x * 10, p[1] + y * 10, p[2] + z * 10]); let l = wanted.get(k); if (!l) wanted.set(k, l = new Set()); l.add(s); } } }
  const S = [...wires.values()].flatMap((w) => w.s).sort((x, y) => x.p[2] - y.p[2]), Z = S.map((s) => s.p[2]), from = (z) => { let l = 0, h = Z.length; while (l < h) { const q = (l + h) >> 1; if (Z[q] < z) l = q + 1; else h = q; } return l; };
  if (S.length) H.slices.forEach((s, q) => { const r = ids[q]; for (let i = 0; i < s.T.length; i += 3) { const k = find(r[s.T[i]]); if (wires.has(k)) continue; const [a, b, c] = [0, 1, 2].map((j) => pt[r[s.T[i + j]]]), n = cross(sub(b, a), sub(c, a)), A = len(n); if (A < 400) continue; const z0 = Math.min(a[2], b[2], c[2]) - 6, z1 = Math.max(a[2], b[2], c[2]) + 6;
    for (let j = from(z0); j < S.length && Z[j] <= z1; j++) { const o = S[j]; if (o.hit) continue; const e = dot(sub(o.p, a), n) / A; if (Math.abs(e) > 6) continue; const p = o.p.map((v, c2) => v - n[c2] / A * e); const u = dot(cross(sub(b, a), sub(p, a)), n), v = dot(cross(sub(c, b), sub(p, b)), n), w = dot(cross(sub(a, c), sub(p, c)), n), t = -A * 6 * 10; if (u >= t && v >= t && w >= t) o.hit = true; } } });
  let laid = 0, lies = 0, metres = 0; const news = [];
  for (const [k, w] of wires) { if (w.s.filter((s) => s.hit).length >= 5) { wires.delete(k); lies++; } }
  const take = (surface) => { let s = news.find((q) => q.surface === surface && q.P.length < 180000); if (!s) news.push(s = { surface, P: [], N: [], C: [], T: [] }); return s; };
  for (const w of wires.values()) {
    laid++; metres += w.L / 100; const s = take(w.surface), rings = [];
    w.line.forEach((p, i) => { const d = sub(w.line[Math.min(i + 1, w.line.length - 1)], w.line[Math.max(i - 1, 0)]), L = len(d), t = d.map((v) => v / L), x = cross(t, Math.abs(t[1]) > 0.8 ? [1, 0, 0] : [0, 1, 0]), X = x.map((v) => v / len(x)), Y = cross(t, X); const ring = []; for (let j = 0; j < 4; j++) { const a = j * Math.PI / 2, n = X.map((v, c) => v * Math.cos(a) + Y[c] * Math.sin(a)); ring.push(s.P.length / 3); for (let c = 0; c < 3; c++) { s.P.push(Math.round(p[c] + n[c] * R)); s.N.push(Math.round(n[c] * 127)); s.C.push(w.col[c]); } } rings.push(ring); });
    for (let i = 1; i < rings.length; i++) for (let j = 0; j < 4; j++) { const a = rings[i - 1][j], b = rings[i - 1][(j + 1) % 4], c = rings[i][(j + 1) % 4], d = rings[i][j], pa = [0, 1, 2].map((q) => s.P[a * 3 + q]), pb = [0, 1, 2].map((q) => s.P[b * 3 + q]), pc = [0, 1, 2].map((q) => s.P[c * 3 + q]), n = cross(sub(pb, pa), sub(pc, pa)), o = [0, 1, 2].map((q) => s.N[a * 3 + q] + s.N[b * 3 + q]); if (dot(n, o) >= 0) s.T.push(a, b, c, a, c, d); else s.T.push(a, c, b, a, d, c); }
  }
  console.log(`${name}: ${laid} wires made round, ${metres.toFixed(0)} m; ${lies} lie on her plating`);
  if (!laid || DRY) continue;
  H.slices.forEach((s, q) => { const r = ids[q], T = []; for (let i = 0; i < s.T.length; i += 3) if (!wires.has(find(r[s.T[i]]))) T.push(s.T[i], s.T[i + 1], s.T[i + 2]); s.T = T; });
  H.slices = tidy([...H.slices.filter((s) => s.T.length), ...news]);
  fs.writeFileSync(file, src.slice(0, m.index + m[1].length) + writeHull(H) + src.slice(m.index + m[0].length));
}
