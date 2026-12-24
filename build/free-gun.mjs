// A light gun the model draws that was left in her hull as scenery, cut free as a mounting of hers:
//   node build/free-gun.mjs <nameHull> <kind> x0,y0,z0,x1,y1,z1[,rest] ...     (metres, one box a gun; DRY=1 lists the runs in it)
// Every run of steel wholly in its box is the gun's. It stands on the middle of its foot, or at PIVOT=x,z in each box (x outboard),
// and is drawn whole, at `rest`, until elevate-whole.mjs has split its barrels off.
import fs from 'node:fs'; import { encode } from './elevate-whole.mjs'; import { readHull, writeHull } from './heal-hull.mjs';
const [name, kind, ...boxes] = process.argv.slice(2), file = new URL(`../client/js/render/${name}.data.js`, import.meta.url).pathname;
if (/^(yamato|satsuma2?)/.test(name)) throw new Error('finished: left alone');
let src = fs.readFileSync(file, 'utf8');
const J = (q) => JSON.parse(new RegExp(`export const ${q} = (.*?);\\n`).exec(src)[1]), put = (q, v) => { src = src.replace(new RegExp(`(export const ${q} = ).*?;\\n`), () => `export const ${q} = ${JSON.stringify(v)};\n`); };
const G = J('GUNS'), M = J('MOUNTS'), H = readHull(J('HULL_B64'));
const each = [], mounts = [];
for (const box of boxes) {
  const [x0, y0, z0, x1, y1, z1, rest = Math.sign(x0 + x1) * Math.PI / 2] = box.split(',').map(Number), lo = [x0, y0, z0], hi = [x1, y1, z1];
  // Runs: faces joined corner to corner, over all her slices.
  const id = new Map(), U = [], fd = (i) => { while (U[i] !== i) i = U[i] = U[U[i]]; return i; }, F = [];
  H.slices.forEach((s) => { for (let t = 0; t < s.T.length; t += 3) {
    const v = [0, 1, 2].map((k) => s.T[t + k]), near = v.some((i) => lo.every((l, c) => s.P[i * 3 + c] / 100 >= l - 2 && s.P[i * 3 + c] / 100 <= hi[c] + 2)); if (!near) continue;
    const k = v.map((i) => { const q = `${s.P[i * 3]},${s.P[i * 3 + 1]},${s.P[i * 3 + 2]}`; let n = id.get(q); if (n === undefined) { n = U.length; U.push(n); id.set(q, n); } return n; });
    U[fd(k[0])] = fd(k[1]); U[fd(k[1])] = fd(k[2]); F.push({ s, t, v, k });
  } });
  const R = new Map(); for (const f of F) { const r = fd(f.k[0]); (R.get(r) || R.set(r, []).get(r)).push(f); }
  const mine = [];
  for (const fs_ of R.values()) {
    const a = [1e9, 1e9, 1e9], b = [-1e9, -1e9, -1e9]; for (const f of fs_) for (const i of f.v) for (let c = 0; c < 3; c++) { const q = f.s.P[i * 3 + c] / 100; a[c] = Math.min(a[c], q); b[c] = Math.max(b[c], q); }
    const all = lo.every((l, c) => a[c] >= l && b[c] <= hi[c]), some = lo.every((l, c) => b[c] >= l && a[c] <= hi[c]);
    if (process.env.DRY && some) console.log(all ? 'IN ' : 'out', fs_.length, a.map((q) => q.toFixed(2)).join(), b.map((q) => q.toFixed(2)).join());
    if (all) mine.push(...fs_);
  }
  if (process.env.DRY) continue;
  const pts = mine.flatMap((f) => f.v.map((i) => [0, 1, 2].map((c) => f.s.P[i * 3 + c] / 100))), foot = Math.min(...pts.map((p) => p[1]));
  const low = pts.filter((p) => p[1] < foot + 0.12), mid = (c) => (Math.min(...low.map((p) => p[c])) + Math.max(...low.map((p) => p[c]))) / 2;
  const [px, pz] = process.env.PIVOT ? process.env.PIVOT.split(',').map(Number) : [];
  const seat = { x: +(px === undefined ? mid(0) : px * Math.sign(x0 + x1)).toFixed(3), y: +foot.toFixed(3), z: +(pz ?? mid(2)).toFixed(3) };
  const cs = Math.cos(rest), sn = Math.sin(rest), turn = (x, z) => [x * cs - z * sn, x * sn + z * cs], q = { P: [], N: [], C: [], T: [] }, at = new Map();
  for (const f of mine) for (const i of f.v) {
    const p = turn(f.s.P[i * 3] / 100 - seat.x, f.s.P[i * 3 + 2] / 100 - seat.z), n = turn(f.s.N[i * 3] / 127, f.s.N[i * 3 + 2] / 127);
    const v = [p[0], f.s.P[i * 3 + 1] / 100 - seat.y, p[1], n[0], f.s.N[i * 3 + 1] / 127, n[1], ...f.s.C.slice(i * 3, i * 3 + 3)], k = v.map((e) => Math.round(e * 100)).join();
    let j = at.get(k); if (j === undefined) { j = q.P.length / 3; at.set(k, j); q.P.push(...v.slice(0, 3)); q.N.push(...v.slice(3, 6)); q.C.push(...v.slice(6)); } q.T.push(j);
  }
  const reach = Math.max(...q.P.filter((_, k) => k % 3 === 2)), top = Math.max(...q.P.filter((_, k) => k % 3 === 1));
  each.push({ house: encode(q), guns: null, trunnion: [0, +(top * 0.6).toFixed(3), 0], muzzles: [[0, 0, +reach.toFixed(3)]] });
  mounts.push({ x: seat.x, z: seat.z, y: seat.y, rest: +rest.toFixed(4), reach: +reach.toFixed(2), my: +(seat.y + top * 0.6).toFixed(2) });
  const gone = new Map(); for (const f of mine) (gone.get(f.s) || gone.set(f.s, new Set()).get(f.s)).add(f.t);
  for (const [s, g] of gone) { const T = []; for (let t = 0; t < s.T.length; t += 3) if (!g.has(t)) T.push(s.T[t], s.T[t + 1], s.T[t + 2]); s.T = T; }
  console.log(name, kind, mine.length, 'faces', JSON.stringify(mounts.at(-1)));
}
if (!process.env.DRY) {
  const { house, trunnion, muzzles } = each[0]; G[kind] = { house, trunnion, muzzles, pitch: 0, each }; M[kind] = mounts;
  for (const e of each) delete e.guns;
  put('GUNS', G); put('MOUNTS', M); put('HULL_B64', writeHull(H)); fs.writeFileSync(file, src);
}
