// node build/mend-gun.mjs <nameHull> '<json>' : a hand fix to one mounting's cut.
//   { gun: 'sec#0',
//     as: 'main#2',                 drawn as another of its kind's cut
//     seat: { x, z, y, rest, reach, my },   where it stands and its muzzles are
//     keep: true,                   with a new seat: the piece stays where it stood on her, only what it turns on moves
//     level: true,                  what lifted goes back with the gunhouse first
//     take: [[x0,y0,z0,x1,y1,z1]],  faces of her hull wholly in a box go to it
//     lift: [[...]],                the same, and it lifts with the barrels
//     give: [[...]],                faces of its own wholly in a box go back to her hull
//     runs: [[...]],                the same, but only whole runs of joined faces
//     drop: [[...]],                faces of its own wholly in a box go
//     raise: [[...]],               whole runs of its gunhouse in a box (in the barrels' own frame: trunnion 0, +z down the bore) lift with the barrels; long ones get a muzzle
//     loose: r,                     whole runs of its gunhouse further than r from what it turns on go back to her hull
//     cut: y,                       its faces under this height that share an edge with others of hers go back
//     barrels: { n, z, trunnion?, bags?, r? } }   splits off what lifts: n slim runs reaching out past z, with the trunnion z metres out
// Boxes are in the mounting's own frame, metres: +z where its barrels point, y up from its seat. DRY=1 says only.
import fs from 'node:fs'; import { decode, encode } from './elevate-whole.mjs'; import { readHull, writeHull, tidy } from './heal-hull.mjs';
const [, , name, json] = process.argv, jobs = [].concat(JSON.parse(json)), DRY = !!process.env.DRY; if (/^(yamato|satsuma2?)Hull$/.test(name)) throw new Error('finished: left alone');
const file = new URL(`../client/js/render/${name}.data.js`, import.meta.url); let src = fs.readFileSync(file, 'utf8'); const take = (n) => JSON.parse(new RegExp(`export const ${n} = (.*?);\\n`, 's').exec(src)[1]);
const G = take('GUNS'), M = take('MOUNTS'), hm = /(HULL_B64 = ["'`])([A-Za-z0-9+/=]+)/.exec(src), H = readHull(hm[2]);
const list = (m) => { const F = []; for (let t = 0; t < m.T.length; t += 3) F.push([0, 1, 2].map((k) => { const v = m.T[t + k]; return { p: [m.P[v * 3], m.P[v * 3 + 1], m.P[v * 3 + 2]], n: [m.N[v * 3], m.N[v * 3 + 1], m.N[v * 3 + 2]], c: m.C ? [m.C[v * 3], m.C[v * 3 + 1], m.C[v * 3 + 2]] : [0x25, 0x27, 0x2c] }; })); return F; };
const pack = (F) => { const at = new Map(), q = { P: [], N: [], C: [], T: [] }; for (const f of F) for (const v of f) { const k = v.p.map((x) => x.toFixed(4)).join() + '|' + v.n.map((x) => x.toFixed(2)).join() + '|' + v.c.join(); let w = at.get(k); if (w === undefined) { at.set(k, w = q.P.length / 3); q.P.push(...v.p); q.N.push(...v.n); q.C.push(...v.c); } q.T.push(w); } return encode({ ...q, C: Uint8Array.from(q.C) }); };
const runsOf = (F) => { const U = [], at = new Map(), fd = (i) => { while (U[i] !== i) i = U[i] = U[U[i]]; return i; }, w = F.map((f) => f.map((v) => { const k = v.p.map((x) => Math.round(x * 200)).join(); let n = at.get(k); if (n === undefined) { at.set(k, n = U.length); U.push(n); } return n; })); for (const [a, b, c] of w) { U[fd(b)] = fd(a); U[fd(c)] = fd(a); } const R = new Map(); F.forEach((f, i) => { const r = fd(w[i][0]); let b = R.get(r); if (!b) R.set(r, b = { f: [], lo: [1e9, 1e9, 1e9], hi: [-1e9, -1e9, -1e9] }); b.f.push(f); for (const v of f) v.p.forEach((x, c) => { b.lo[c] = Math.min(b.lo[c], x); b.hi[c] = Math.max(b.hi[c], x); }); }); return [...R.values()]; };
const inBox = (B, f) => (B || []).some((b) => f.every((v) => v.p.every((x, c) => x >= b[c] && x <= b[c + 3])));
for (const J of jobs) {
  const [kind, ix] = J.gun.split('#'), i = +ix, g = G[kind], s = M[kind][i]; g.each ||= []; while (g.each.length < M[kind].length) g.each.push(null); const { each, ...bare } = g, p = JSON.parse(JSON.stringify((J.as ? g.each[+J.as.split('#')[1]] : g.each[i]) || bare)); if (J.as) for (const k of ['reach', 'my']) s[k] = undefined;
  const from = J.as ? M[kind][+J.as.split('#')[1]] : s; if (J.as) { s.reach = from.reach; s.my = +(from.my - from.y + (J.seat?.y ?? s.y)).toFixed(2); }
  let hs = list(decode(p.house)), gs = p.guns ? list(decode(p.guns)) : []; const t0 = p.trunnion || [0, 0, 0], a = Math.cos(p.pitch || 0), b = Math.sin(p.pitch || 0);
  const level = (v) => { const [x, y, z] = v.p, [n, o, q] = v.n; return { p: [x + t0[0], y * a + z * b + t0[1], -y * b + z * a + t0[2]], n: [n, o * a + q * b, -o * b + q * a], c: v.c }; };
  if (J.level || J.barrels) { hs.push(...gs.map((f) => f.map(level))); gs = []; }
  const yaw = (s.rest || 0) + (p.yaw || 0), c = Math.cos(yaw), d = Math.sin(yaw), out = [], was = { ...s }; Object.assign(s, J.seat || {});
  if (J.keep) { const dx = was.x - s.x, dz = was.z - s.z, o = [dx * c - dz * d, was.y - s.y, dx * d + dz * c]; hs = hs.map((f) => f.map((v) => ({ ...v, p: v.p.map((w, k) => w + o[k]) }))); if (p.trunnion) p.trunnion = p.trunnion.map((w, k) => +(w + o[k]).toFixed(3)); else if (p.muzzles) p.muzzles = p.muzzles.map((m) => m.map((w, k) => +(w + o[k]).toFixed(3))); s.reach = +(was.reach + o[2]).toFixed(2); } let got = 0, gave = 0, dropped = 0;
  if (J.lift) J.take = [...(J.take || []), ...J.lift];
  if (J.take) for (const sl of H.slices) { const T = []; for (let t = 0; t < sl.T.length; t += 3) { const f = [0, 1, 2].map((k) => { const v = sl.T[t + k] * 3, x = sl.P[v] / 100 - s.x, z = sl.P[v + 2] / 100 - s.z, nx = sl.N[v] / 127, nz = sl.N[v + 2] / 127; return { p: [x * c - z * d, sl.P[v + 1] / 100 - s.y, x * d + z * c], n: [nx * c - nz * d, sl.N[v + 1] / 127, nx * d + nz * c], c: [sl.C[v], sl.C[v + 1], sl.C[v + 2]] }; }); if (inBox(J.take, f)) { hs.push(f); got++; } else T.push(sl.T[t], sl.T[t + 1], sl.T[t + 2]); } sl.T = T; }
  if (J.give) hs = hs.filter((f) => !(inBox(J.give, f) && out.push(f)));
  if (J.runs) { const go = new Set(); for (const r of runsOf(hs)) if (r.f.every((f) => inBox(J.runs, f))) r.f.forEach((f) => go.add(f)); hs = hs.filter((f) => !(go.has(f) && out.push(f))); }
  if (J.loose) { const go = new Set(); for (const r of runsOf(hs)) if (r.f.every((f) => f.every((v) => Math.hypot(v.p[0], v.p[2]) > J.loose))) r.f.forEach((f) => go.add(f)); hs = hs.filter((f) => !(go.has(f) && out.push(f))); }
  if (J.cut !== undefined) hs = hs.filter((f) => !(f.every((v) => v.p[1] <= J.cut[1]) && Math.min(...f.map((v) => v.p[1])) < J.cut[0] && out.push(f)));
  if (J.drop) { const n = hs.length; hs = hs.filter((f) => !inBox(J.drop, f)); dropped = n - hs.length; }
  if (out.length) { gave = out.length; const q = { surface: 2, P: [], N: [], C: [], T: [] }; for (const f of out) for (const v of f) { const [x, y, z] = v.p, [n, o, r] = v.n; q.P.push(Math.round((s.x + x * c + z * d) * 100), Math.round((s.y + y) * 100), Math.round((s.z - x * d + z * c) * 100)); q.N.push(...[n * c + r * d, o, -n * d + r * c].map((w) => Math.round(w * 127))); q.C.push(...v.c); q.T.push(q.T.length); } H.slices.push(q); }
  if (J.barrels) {
    const B = J.barrels, R = runsOf(hs), slim = R.filter((r) => { const L = r.hi[2] - r.lo[2], W = Math.max(r.hi[0] - r.lo[0], r.hi[1] - r.lo[1]); return r.hi[2] > B.z && L > 2.5 * W && W < (B.r || 0.9) && L > 1; }).sort((x, y) => y.hi[2] - x.hi[2]);
    const bores = []; for (const r of slim) { const x = (r.lo[0] + r.hi[0]) / 2, y = (r.lo[1] + r.hi[1]) / 2; if (bores.length < B.n && !bores.some((q) => Math.hypot(q[0] - x, q[1] - y) < 0.3)) bores.push([x, y, r.hi[2]]); } bores.sort((x, y) => x[0] - y[0]); console.log('   bores', bores.map((q) => q.map((v) => v.toFixed(2)).join()).join(' | '));
    if (bores.length !== B.n) throw new Error(`${bores.length} barrels found of ${B.n}`); const ty = B.trunnion?.[1] ?? bores.reduce((q, r) => q + r[1], 0) / B.n, tr = [0, ty, B.trunnion?.[2] ?? B.at ?? 0], lift = new Set();
    for (const r of R) { const x = (r.lo[0] + r.hi[0]) / 2, y = (r.lo[1] + r.hi[1]) / 2, W = Math.max(r.hi[0] - r.lo[0], r.hi[1] - r.lo[1]), near = bores.some((q) => Math.hypot(q[0] - x, q[1] - y) < (B.near || 0.25)); if (near && W < (B.r || 0.9) && r.hi[2] - r.lo[2] > 2 * W && r.hi[2] > tr[2]) r.f.forEach((f) => lift.add(f)); else if (B.bags && inBox(B.bags, r.f.flat())) r.f.forEach((f) => lift.add(f)); }
    gs = hs.filter((f) => lift.has(f)).map((f) => f.map((v) => ({ ...v, p: v.p.map((w, k) => w - tr[k]) }))); hs = hs.filter((f) => !lift.has(f)); Object.assign(p, { trunnion: tr.map((v) => +v.toFixed(3)), pitch: 0, muzzles: bores.map((q) => q.map((v, k) => +(v - tr[k]).toFixed(3))) });
    s.reach = +Math.max(...bores.map((q) => q[2])).toFixed(2); s.my = +(s.y + ty).toFixed(2); if (!J.level) delete p.yaw0;
  }
  if (J.lift) { const T = p.trunnion, level0 = (v) => { const [x, y, z] = v.p.map((w, k) => w - T[k]), [n, o, q] = v.n; return { p: [x, y * a - z * b, y * b + z * a], n: [n, o * a - q * b, o * b + q * a], c: v.c }; }; hs = hs.filter((f) => !(inBox(J.lift, f) && gs.push(f.map(level0)))); }
  if (J.raise) { const T = p.trunnion, up = new Set(), flat = (v) => { const [x, y, z] = v.p.map((w, k) => w - T[k]), [n, o, q] = v.n; return { p: [x, y * a - z * b, y * b + z * a], n: [n, o * a - q * b, o * b + q * a], c: v.c }; }; for (const r of runsOf(hs)) { const F = r.f.map((f) => f.map(flat)); if (!F.every((f) => inBox(J.raise, f))) continue; r.f.forEach((f) => up.add(f)); gs.push(...F); const V = F.flat().map((v) => v.p), lo = [0, 1, 2].map((k) => Math.min(...V.map((v) => v[k]))), hi = [0, 1, 2].map((k) => Math.max(...V.map((v) => v[k]))), x = (lo[0] + hi[0]) / 2, y = (lo[1] + hi[1]) / 2;
      if (hi[2] - lo[2] > 1 && !p.muzzles.some((m) => Math.hypot(m[0] - x, m[1] - y) < 0.12)) p.muzzles.push([x, y, hi[2]].map((v) => +v.toFixed(3))); } hs = hs.filter((f) => !up.has(f)); console.log(`   raised ${up.size}, muzzles ${JSON.stringify(p.muzzles)}`); }
  p.house = pack(hs); if (gs.length) p.guns = pack(gs); else if (J.level) delete p.guns; g.each[i] = p;
  console.log(`${name} ${J.gun}: ${got} faces off her hull, ${gave} given back, ${dropped} dropped; gunhouse ${hs.length}, lifting ${gs.length}; seat ${JSON.stringify(s)}`);
}
if (!DRY) { H.slices = tidy(H.slices.filter((x) => x.T.length)); for (const [n, v] of [['GUNS', G], ['MOUNTS', M]]) { const gm = new RegExp(`export const ${n} = (.*?);\\n`, 's').exec(src); src = src.slice(0, gm.index) + `export const ${n} = ${JSON.stringify(v)};\n` + src.slice(gm.index + gm[0].length); } const m = /(HULL_B64 = ["'`])([A-Za-z0-9+/=]+)/.exec(src); fs.writeFileSync(file, src.slice(0, m.index + m[1].length) + writeHull(H) + src.slice(m.index + m[0].length)); }
