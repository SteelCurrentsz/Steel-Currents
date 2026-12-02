// The Satsuma's main battery: the owner's model of the 51 cm twin turret
// (assets/models/Shikishima510mmMainGun-maximum-compressed.glb), drawn as it
// came -- every face of it, its own normals, its own picture -- in the frame
// krissShip.js trains a turret in: its gunhouse about its pivot, and its two
// barrels about their trunnion, as skin.js draws a ship's own mountings.
//
//   node build/prepare-shikishima-gun.mjs
//
// The model is one welded piece, its barrels along -x. Turned bow-ways (+z)
// and stood on its pivot:
//
//   * its pivot is the middle of the gunhouse's foot, where the barbette is;
//   * its barrels are what stands forward of the gunhouse's face within a
//     barrel's breadth of either bore, with the collars round their roots at
//     the face (which go up with them);
//   * its size: a 51 cm/45 is 23 m long, of which a 46 cm/45 of the Yamato's
//     shows 12.4 m outboard of her gunhouse face -- the same share of a 51 cm
//     is 13.8 m, which is 18.4 m to the model's unit. And the gunhouse that
//     gives (17.1 m across her rangefinder, 20.7 m long, 5.2 m high) is the
//     Yamato's own (15.8 x 18.4 x 4.9 m) grown with the Satsuma. Taken as
//     18.2 m to the unit, between the two.
//
// Writes client/js/render/shikishimaGun.data.js, committed.
import { readFileSync } from 'node:fs';
import path from 'node:path';
import { flatten } from './glb-flatten.mjs';
import { ROOT, writeSkinModule } from './kriss-hull.mjs';

const SRC = 'assets/models/Shikishima510mmMainGun-maximum-compressed.glb';
const OUT = 'client/js/render/shikishimaGun.data.js';
/** Metres to the model's unit (see above). */
const UNIT = 18.2;
/** How far under her seat -- the top of her barbette -- her gunhouse's foot is let down, metres: into it, so no light shows under her. */
const SINK = 0.3;
/** Her trunnions behind her gunhouse's face, metres: as the Yamato's are cut (kriss-hull.mjs `inside`). */
const INSIDE = 0.4;

const model = await flatten(readFileSync(path.join(ROOT, SRC)), 3);
const { P, NS, UV, T, M, j, views } = model;
const nv = P.length / 3, nt = T.length / 3;

// ---- turned bow-ways ----------------------------------------------------------------
// About her height, a quarter turn: the model's -x (her muzzles) to +z.
for (let v = 0; v < nv; v++) {
  const x = P[v * 3], z = P[v * 3 + 2];
  P[v * 3] = z; P[v * 3 + 2] = -x;
  const nx = NS[v * 3], nz = NS[v * 3 + 2];
  NS[v * 3] = nz; NS[v * 3 + 2] = -nx;
}

// ---- her bores ----------------------------------------------------------------------
// Each barrel's axis: through the middle of its muzzle and the middle of the
// barrel a little forward of its gunhouse, where there is nothing else of
// her -- the middle of what of her stands in a thin slice across it there,
// either side of her centreline.
let zMax = -Infinity;
for (let v = 0; v < nv; v++) zMax = Math.max(zMax, P[v * 3 + 2]);
// Where her faces cross the plane at z, either side: the middle of that.
const slice = (z0, side) => {
  let x0 = Infinity, x1 = -Infinity, y0 = Infinity, y1 = -Infinity;
  for (let t = 0; t < nt; t++) {
    for (let k = 0; k < 3; k++) {
      const a = T[t * 3 + k] * 3, b = T[t * 3 + (k + 1) % 3] * 3;
      const za = P[a + 2], zb = P[b + 2];
      if ((za - z0) * (zb - z0) > 0 || za === zb) continue;
      const u = (z0 - za) / (zb - za);
      const x = P[a] + (P[b] - P[a]) * u, y = P[a + 1] + (P[b + 1] - P[a + 1]) * u;
      if (Math.sign(x) !== side) continue;
      x0 = Math.min(x0, x); x1 = Math.max(x1, x); y0 = Math.min(y0, y); y1 = Math.max(y1, y);
    }
  }
  return [(x0 + x1) / 2, (y0 + y1) / 2, z0];
};
const bores = [-1, 1].map((side) => {
  const a = slice(zMax - 0.01, side);
  const b = slice(zMax - 0.42, side);
  const bx = (a[0] - b[0]) / (a[2] - b[2]), by = (a[1] - b[1]) / (a[2] - b[2]);
  return { ax: a[0] - bx * a[2], bx, ay: a[1] - by * a[2], by, n: 2, a, b };
});
const axisAt = (b, z) => [b.ax + b.bx * z, b.ay + b.by * z];
const offAxis = (x, y, z) => Math.min(...bores.map((b) => { const [ax, ay] = axisAt(b, z); return Math.hypot(x - ax, y - ay); }));
// ---- her gunhouse's face, and her foot ----------------------------------------------
// The face: coming aft from her muzzles, the first place she is wider than
// her two barrels and their collars -- the front of her gunhouse, where her
// barrels go into it.
let foot = Infinity, half = 0;
for (let v = 0; v < nv; v++) { foot = Math.min(foot, P[v * 3 + 1]); half = Math.max(half, Math.abs(P[v * 3])); }
const breadthAt = (z0) => {
  let x0 = Infinity, x1 = -Infinity;
  for (let t = 0; t < nt; t++) for (let k = 0; k < 3; k++) {
    const a = T[t * 3 + k] * 3, b = T[t * 3 + (k + 1) % 3] * 3;
    const za = P[a + 2], zb = P[b + 2];
    if ((za - z0) * (zb - z0) > 0 || za === zb) continue;
    const x = P[a] + (P[b] - P[a]) * ((z0 - za) / (zb - za));
    x0 = Math.min(x0, x); x1 = Math.max(x1, x);
  }
  return x1 - x0;
};
let face = zMax;
const pair = (z) => 2 * (Math.max(...bores.map((b) => Math.abs(axisAt(b, z)[0]))) + 0.075);
while (face > -zMax && !(breadthAt(face) > pair(face))) face -= 0.002;
// Her pivot: the middle of her foot, fore and aft and across.
let fx0 = Infinity, fx1 = -Infinity, fz0 = Infinity, fz1 = -Infinity;
for (let v = 0; v < nv; v++) {
  if (P[v * 3 + 1] > foot + 0.02) continue;
  fx0 = Math.min(fx0, P[v * 3]); fx1 = Math.max(fx1, P[v * 3]);
  fz0 = Math.min(fz0, P[v * 3 + 2]); fz1 = Math.max(fz1, P[v * 3 + 2]);
}
const pivot = [(fx0 + fx1) / 2, foot, (fz0 + fz1) / 2];
// Into metres, about her pivot, her foot let down into her barbette.
for (let v = 0; v < nv; v++) {
  P[v * 3] = (P[v * 3] - pivot[0]) * UNIT;
  P[v * 3 + 1] = (P[v * 3 + 1] - pivot[1]) * UNIT - SINK;
  P[v * 3 + 2] = (P[v * 3 + 2] - pivot[2]) * UNIT;
}
for (const b of bores) {
  // x = ax + bx z, in the model's unit about its origin: into metres about her pivot.
  b.ax = (b.ax + b.bx * pivot[2] - pivot[0]) * UNIT;
  b.ay = (b.ay + b.by * pivot[2] - pivot[1]) * UNIT - SINK;
}
const FACE = (face - pivot[2]) * UNIT;

// ---- what goes up with her guns ------------------------------------------------------
// The model is drawn as many small runs of faces, each its own: a barrel is
// a run from its muzzle back in through the face, a collar round its root
// another. Every run that lies wholly within a collar's breadth of a bore
// and reaches out to the face goes up with the guns, whole -- the part of a
// barrel inside the gunhouse with the rest of it.
const R = 0.085 * UNIT;
const up = Array.from({ length: nv }, (_, i) => i);
const find = (a) => { while (up[a] !== a) { up[a] = up[up[a]]; a = up[a]; } return a; };
for (let t = 0; t < nt; t++) { up[find(T[t * 3 + 1])] = find(T[t * 3]); up[find(T[t * 3 + 2])] = find(T[t * 3]); }
const runs = new Map();
for (let v = 0; v < nv; v++) {
  const r = find(v);
  let q = runs.get(r);
  if (!q) runs.set(r, q = { near: true, fore: -Infinity });
  const x = P[v * 3], y = P[v * 3 + 1], z = P[v * 3 + 2];
  const d = Math.min(...bores.map((b) => { const [ax, ay] = axisAt(b, z); return Math.hypot(x - ax, y - ay); }));
  // Wider toward the breech, where a barrel thickens and its collar is.
  if (d > (z < FACE + 1.5 ? R * 1.5 : R)) q.near = false;
  q.fore = Math.max(q.fore, z);
}
if (process.env.RUNS) {
  const ext = new Map();
  for (let v = 0; v < nv; v++) { const r = find(v); let e = ext.get(r); if (!e) ext.set(r, e = { lo: [1e9, 1e9, 1e9], hi: [-1e9, -1e9, -1e9], n: 0 }); e.n++; for (let c = 0; c < 3; c++) { e.lo[c] = Math.min(e.lo[c], P[v * 3 + c]); e.hi[c] = Math.max(e.hi[c], P[v * 3 + c]); } }
  for (const [r, q] of runs) if (q.fore > FACE + 0.5) { const e = ext.get(r); console.log(q.near ? 'GUN ' : 'house', e.n, e.lo.map((v) => v.toFixed(2)).join(','), '..', e.hi.map((v) => v.toFixed(2)).join(',')); }
  console.log('bores', JSON.stringify(bores), 'face', FACE);
}
const lab = new Int32Array(nt);
let tip = [-Infinity, -Infinity];
for (let t = 0; t < nt; t++) {
  const q = runs.get(find(T[t * 3]));
  const goes = q.near && q.fore > FACE + 0.8;
  lab[t] = goes ? 1 : 0;
  if (goes) for (let k = 0; k < 3; k++) {
    const v = T[t * 3 + k];
    const i = P[v * 3] < (bores[0].ax + bores[1].ax) / 2 ? 0 : 1;
    tip[i] = Math.max(tip[i], P[v * 3 + 2]);
  }
}

// ---- her trunnions and her muzzles ---------------------------------------------------
const tz = FACE - INSIDE;
const ty = (axisAt(bores[0], tz)[1] + axisAt(bores[1], tz)[1]) / 2;
const pitch = Math.atan((bores[0].by + bores[1].by) / 2);
const pc = Math.cos(pitch), ps = Math.sin(pitch);
const level = (x, y, z) => { const dy = y - ty, dz = z - tz; return [x, dy * pc - dz * ps, dy * ps + dz * pc]; };
const muzzles = bores.map((b, i) => level(axisAt(b, tip[i])[0], axisAt(b, tip[i])[1], tip[i]).map((v) => +v.toFixed(3)));
let roof = -Infinity, wide = 0, aft = Infinity, fore = -Infinity;
for (let v = 0; v < nv; v++) {
  roof = Math.max(roof, P[v * 3 + 1]);
  wide = Math.max(wide, Math.abs(P[v * 3]));
}
for (let t = 0; t < nt; t++) if (!lab[t]) for (let k = 0; k < 3; k++) { const v = T[t * 3 + k]; aft = Math.min(aft, P[v * 3 + 2]); fore = Math.max(fore, P[v * 3 + 2]); }

const groups = [
  { key: 'main', kind: 'house' },
  { key: 'main/guns', kind: 'guns', trunnion: [0, +ty.toFixed(3), +tz.toFixed(3)], pitch: +pitch.toFixed(4) },
];
const place = (g, p, n) => {
  if (g.kind !== 'guns') return [p, n];
  return [level(...p), [n[0], n[1] * pc - n[2] * ps, n[1] * ps + n[2] * pc]];
};
const GUN = {
  trunnion: [0, +ty.toFixed(3), +tz.toFixed(3)], pitch: +pitch.toFixed(4), muzzles,
  roof: +roof.toFixed(3), face: +FACE.toFixed(3), half: +wide.toFixed(3), fore: +fore.toFixed(3), aft: +aft.toFixed(3),
  reach: +(muzzles[0][2] * pc - muzzles[0][1] * ps + tz).toFixed(2), unit: UNIT,
  // The model's gunhouse is a shell, open behind its gunports: what is seen
  // through a port with the guns raised is the dark of her inside, a block
  // well within her walls ([x0, y0, z0, x1, y1, z1], metres).
  dark: [-4.2, -0.2, -6, 4.2, 2.6, 4.8],
};
writeSkinModule(path.join(ROOT, OUT), {
  script: 'build/prepare-shikishima-gun.mjs',
  credit: 'the owner\'s 51 cm twin turret, assets/models/Shikishima510mmMainGun-maximum-compressed.glb',
  what: 'Her 51 cm twin turret as it came: its gunhouse about its pivot, its barrels about their trunnion',
  // The model has no colour of its own, only its relief: painted the grey
  // the Yamato's model paints her 46 cm turrets (the middle of its picture).
  paint: [81, 85, 96],
  more: `// Her trunnion, her muzzles in the frame of her cradle, and her measure, metres.\nexport const GUN = ${JSON.stringify(GUN)};\n`,
}, { groups, lab, T, M, P, NS, UV, j, views, place });
console.log(`51 cm: ${nt} faces, ${lab.filter((l) => l).length} go up with her guns; face ${FACE.toFixed(2)} m, `
  + `trunnion ${ty.toFixed(2)}/${tz.toFixed(2)}, pitch ${(pitch * 180 / Math.PI).toFixed(2)} deg, muzzles ${muzzles.map((m) => m.join(',')).join(' ')}, `
  + `roof ${roof.toFixed(2)}, ${(wide * 2).toFixed(1)} m across, ${aft.toFixed(1)}..${fore.toFixed(1)} fore and aft, bores ${bores.map((b) => b.n).join('/')} points`);
