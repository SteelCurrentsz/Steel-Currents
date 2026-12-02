// The Satsuma's main battery: the owner's model of the 51 cm twin turret
// (assets/models/Shikishima510mmMainGun-maximum-compressed.glb), in the frame
// krissShip.js trains a turret in: its gunhouse about its pivot, and its two
// barrels about their trunnion, as skin.js draws a ship's own mountings.
//
//   node build/prepare-shikishima-gun.mjs
//
// The model is one welded piece, its barrels along -x, compressed hard (5,040
// faces, a normal map and no colour). Turned bow-ways (+z) and stood on its
// pivot:
//
//   * its pivot is the middle of the gunhouse's foot, where the barbette is;
//   * its size: a 51 cm/45 is 23 m long, of which a 46 cm/45 of the Yamato's
//     shows 12.4 m outboard of her gunhouse face -- the same share of a 51 cm
//     is 13.8 m, which is 18.4 m to the model's unit. And the gunhouse that
//     gives (17.1 m across her rangefinder, 20.7 m long, 5.2 m high) is the
//     Yamato's own (15.8 x 18.4 x 4.9 m) grown with the Satsuma. Taken as
//     18.2 m to the unit, between the two;
//   * its gunhouse is drawn as it came, every face of it, finished as the
//     Yamato's model finishes hers (gun-finish.mjs: sharp plates, its relief,
//     a painted and weathered picture);
//   * its barrels, which its compression left as five- and six-sided prisms
//     capped flat, are turned round again on its own lines, with open bores;
//     they and their jackets go up about trunnions behind its face plating,
//     and the gunports, troughs and shields that opens up are closed in steel.
//
// Writes client/js/render/shikishimaGun.data.js, committed.
import { readFileSync } from 'node:fs';
import path from 'node:path';
import { flatten } from './glb-flatten.mjs';
import { ROOT, writeSkinModule } from './kriss-hull.mjs';
import { finish, writePng, bvh } from './gun-finish.mjs';

const SRC = 'assets/models/Shikishima510mmMainGun-maximum-compressed.glb';
const OUT = 'client/js/render/shikishimaGun.data.js';
/** Metres to the model's unit (see above). */
const UNIT = 18.2;
/** How far under her seat -- the top of her barbette -- her gunhouse's foot is let down, metres: into it, so no light shows under her. */
const SINK = 0.3;
/** Her trunnions behind the plating of her gunhouse's face, metres: as the Yamato's are cut (kriss-hull.mjs `inside`). */
const INSIDE = 0.4;
/** Edges sharper than this, degrees, are drawn sharp (see gun-finish.mjs). */
const CREASE = 38;
/** The broad sway taken out of its relief, texels of its 1024 picture. */
const SWAY = 14;
/** Her paint, sRGB. */
const PAINT = [108, 114, 128];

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

// ---- her measure --------------------------------------------------------------------
let roof = -Infinity, wide = 0, aft = Infinity, fore = -Infinity;
for (let v = 0; v < nv; v++) {
  roof = Math.max(roof, P[v * 3 + 1]);
  wide = Math.max(wide, Math.abs(P[v * 3]));
}
for (let t = 0; t < nt; t++) if (!lab[t]) for (let k = 0; k < 3; k++) { const v = T[t * 3 + k]; aft = Math.min(aft, P[v * 3 + 2]); fore = Math.max(fore, P[v * 3 + 2]); }

// Her cradle's trunnion and her muzzles are settled with her barrels, below.
const groups = [
  { key: 'main', kind: 'house' },
  { key: 'main/guns', kind: 'guns', trunnion: null, pitch: 0 },
];
const GUN = {
  trunnion: null, pitch: 0, muzzles: null,
  roof: +roof.toFixed(3), face: +FACE.toFixed(3), half: +wide.toFixed(3), fore: +fore.toFixed(3), aft: +aft.toFixed(3),
  reach: null, unit: UNIT,
  // The model's gunhouse is a shell, open behind its gunports: what is seen
  // through a port with the guns raised is the dark of her inside, a block
  // well within her walls ([x0, y0, z0, x1, y1, z1], metres).
  dark: [-4.2, -0.2, -6, 4.2, 2.6, 4.8],
};
// ---- her barrels' own lines --------------------------------------------------------
// How thick each barrel is, station by station from inside her face to its
// muzzle: the furthest from its bore that its faces cross each station.
const MID = (axisAt(bores[0], FACE)[0] + axisAt(bores[1], FACE)[0]) / 2;
// Its barrels proper: of what goes up with its guns, the strips that run
// out to its muzzles. The rest -- the collars that close its gunports -- stay.
const strip = new Uint8Array(nt);
for (let t = 0; t < nt; t++) strip[t] = lab[t] === 1 && runs.get(find(T[t * 3])).fore > Math.min(...tip) - 1 ? 1 : 0;
const profileOf = (i, from = FACE - 1.0) => {
  const b = bores[i], side = i ? 1 : -1, out = [];
  for (let z = from; z < tip[i] - 0.004; z += 0.05) {
    let r = 0;
    for (let t = 0; t < nt; t++) {
      if (!strip[t]) continue;
      for (let k = 0; k < 3; k++) {
        const a = T[t * 3 + k] * 3, c = T[t * 3 + (k + 1) % 3] * 3;
        const za = P[a + 2], zc = P[c + 2];
        if ((za - z) * (zc - z) > 0 || za === zc) continue;
        const u = (z - za) / (zc - za), x = P[a] + (P[c] - P[a]) * u, y = P[a + 1] + (P[c + 1] - P[a + 1]) * u;
        if (Math.sign(x - MID) !== side) continue;
        const [ax, ay] = axisAt(b, z);
        r = Math.max(r, Math.hypot(x - ax, y - ay));
      }
    }
    out.push([+(z - FACE).toFixed(2), +r.toFixed(3)]);
  }
  return out;
};
// ---- her finish ----------------------------------------------------------------------
// The model comes with its relief only, baked onto a much-simplified mesh:
// its plates drawn flat and sharp-edged, its relief re-baked onto them, and
// a painted picture made for it (see gun-finish.mjs). Its faces are as they came.
const relief = (() => {
  const im = j.images[j.textures[j.materials[0].normalTexture.index].source], b = views[im.bufferView];
  return Buffer.from(b.buffer, b.byteOffset, b.byteLength);
})();
const F = finish({ P, UV, NS, T }, relief, {
  crease: CREASE, blur: SWAY, aoFar: 2.4,
  // The Yamato's 46 cm turrets as her model paints them, as they are seen.
  paint: PAINT,
});
console.log('finish:', JSON.stringify(F.stats));

// ---- her barrels, turned ------------------------------------------------------------
// The model's barrels came out of its compression as five- and six-sided
// prisms in loose strips, capped flat. Each is drawn again round, on the
// model's own lines -- the mean of its two barrels' thickness station by
// station (profileOf, smoothed) -- level on the line through the middle of
// its gunport, with a bore of 51 cm down its muzzle. Its jacket (the collars
// about its root) and the railed platforms on that go up with it, as a gun's
// slide does; everything else of the model is drawn as it came and stays.
const BORE = 0.255;
const SIDES = 40;
/** Barrel and jacket together: what lies within this of a bore goes up with it, metres. */
const JACKET = Infinity;
const TIP = (tip[0] + tip[1]) / 2;
const SEP = Math.abs(axisAt(bores[1], FACE)[0] - axisAt(bores[0], FACE)[0]) / 2;
const BY = (axisAt(bores[0], FACE)[1] + axisAt(bores[1], FACE)[1]) / 2;
const offNew = (x, y) => Math.min(...[-1, 1].map((side) => Math.hypot(x - (MID + side * SEP), y - BY)));

// Her gunports' shields. Raised, her guns take their jackets up with them,
// and the gunports those filled stand open: behind each, as behind a real
// turret's, a plate of steel the barrel slides up through. Each port is found
// from in front -- what of her face is open about each bore -- and its plate
// set just behind the face all round it.
const house = [];
for (let t = 0; t < nt; t++) if (lab[t] === 0) house.push(T[t * 3], T[t * 3 + 1], T[t * 3 + 2]);
const seen = bvh(P, house);
const shields = [-1, 1].map((side) => {
  const cx = MID + side * SEP, D = 0.05, NX = Math.round(5.2 / D), NY = Math.round(5.2 / D);
  const x0 = cx - 2.6, y0 = BY - 2.2, back = FACE - 7;
  const at = new Float64Array(NX * NY);
  for (let j = 0; j < NY; j++) for (let i = 0; i < NX; i++) {
    const h = seen([x0 + i * D, y0 + j * D, back], [0, 0, 1], 9, true);
    at[j * NX + i] = h === false ? Infinity : back + h;
  }
  const open = (k) => at[k] > FACE + 0.6;
  const start = Math.round((BY - y0) / D) * NX + Math.round((cx - x0) / D);
  if (!open(start)) throw new Error(`no gunport about the ${side < 0 ? 'left' : 'right'} bore`);
  const fill = new Uint8Array(NX * NY), q = [start];
  fill[start] = 1;
  let lo = [Infinity, Infinity], hi = [-Infinity, -Infinity], edge = false, wall = Infinity;
  while (q.length) {
    const k = q.pop(), i = k % NX, j = (k / NX) | 0;
    lo = [Math.min(lo[0], i), Math.min(lo[1], j)]; hi = [Math.max(hi[0], i), Math.max(hi[1], j)];
    if (i === 0 || j === 0 || i === NX - 1 || j === NY - 1) edge = true;
    for (const [di, dj] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) {
      const a2 = i + di, b2 = j + dj;
      if (a2 < 0 || b2 < 0 || a2 >= NX || b2 >= NY) continue;
      const n = b2 * NX + a2;
      if (fill[n]) continue;
      if (open(n)) { fill[n] = 1; q.push(n); } else wall = Math.min(wall, at[n]);
    }
  }
  if (edge) throw new Error(`the ${side < 0 ? 'left' : 'right'} gunport runs out of her face`);
  // A little wider than the port all round, and behind her face everywhere
  // it spreads (so no edge of it stands out of her plating).
  const m = 0.12, mi = Math.round(m / D);
  for (let j = Math.max(0, lo[1] - mi); j <= Math.min(NY - 1, hi[1] + mi); j++) for (let i = Math.max(0, lo[0] - mi); i <= Math.min(NX - 1, hi[0] + mi); i++) {
    const k = j * NX + i;
    if (!fill[k] && !open(k)) wall = Math.min(wall, at[k]);
  }
  return [x0 + lo[0] * D - m, y0 + lo[1] * D - m, x0 + hi[0] * D + m, y0 + hi[1] * D + m, wall - 0.08].map((v) => +v.toFixed(3));
});
GUN.shields = shields;
// Her trunnions: INSIDE behind the plating of her face -- the face proper,
// where her gunports are, not the ends of the jackets her barrels run out
// through (where FACE, the first place she is wider than her barrels, is).
const TZ = Math.min(...shields.map((q) => q[4])) + 0.08 - INSIDE;
const Z0 = TZ - 0.3;

const lines = (() => {
  const a = profileOf(0, Z0), b = profileOf(1, Z0), n = Math.min(a.length, b.length) - 1;
  // Never wider than the jacket: where a strip runs into her face plating,
  // that is not the barrel.
  const raw = Array.from({ length: n }, (_, k) => [a[k][0] + FACE, Math.min(1.05, (a[k][1] + b[k][1]) / 2)]);
  // Behind her face plating, where the model draws no barrel, as it is at the plating.
  const first = raw.findIndex((p) => p[1] > 0.4 && a[raw.indexOf(p)][1] > 0.4 && b[raw.indexOf(p)][1] > 0.4);
  for (let k = 0; k < first; k++) raw[k][1] = raw[first][1];
  // A median over 0.35 m takes out the spikes where a strip's edge stands
  // off; a mean over 0.6 m after it, the steps between its strips.
  const med = raw.map((p, k) => { const w = raw.slice(Math.max(0, k - 3), k + 4).map((q) => q[1]).sort((x, y) => x - y); return [p[0], w[w.length >> 1]]; });
  const out = med.map((p, k) => { const w = med.slice(Math.max(0, k - 6), k + 7); return [p[0], w.reduce((s2, q) => s2 + q[1], 0) / w.length]; });
  out.push([TIP, out[out.length - 1][1]]);
  return out;
})();
const rAt = (z) => {
  if (z <= lines[0][0]) return lines[0][1];
  for (let k = 1; k < lines.length; k++) if (z <= lines[k][0]) { const [z0, r0] = lines[k - 1], [z1, r1] = lines[k]; return r0 + (r1 - r0) * ((z - z0) / ((z1 - z0) || 1)); }
  return lines[lines.length - 1][1];
};
const keep = { P: Array.from(F.P), NS: Array.from(F.NS), UV: Array.from(F.UV), T: Array.from(F.T), M: Array.from(M), lab: Array.from(lab) };
// Of what went up with its guns: what the new barrels wholly cover is taken
// off; what else lies within its jacket goes up with them still; the rest
// (plating its strips ran into) stays with the gunhouse.
const off = (v) => offNew(P[v * 3], P[v * 3 + 1]);
let covered = 0, plating = 0, cages = 0;
for (let t = 0; t < nt; t++) {
  const vs = [T[t * 3], T[t * 3 + 1], T[t * 3 + 2]];
  if (lab[t] === 1) {
    if (vs.every((v) => P[v * 3 + 2] >= Z0 - 0.01 && off(v) <= rAt(P[v * 3 + 2]) + 0.1)) { keep.lab[t] = -1; covered++; }
    else if (!vs.every((v) => off(v) <= JACKET)) { keep.lab[t] = 0; plating++; }
  } else if (lab[t] === 0 && vs.every((v) => P[v * 3 + 2] > 9.3 && P[v * 3 + 1] > 0.6)) {
    // The railed platforms on her jackets, out ahead of her face.
    keep.lab[t] = 1; cages++;
  }
}
// The troughs her jackets lie in, ahead of her face, are open to her foot:
// the model leaves their floor out, the jacket lying in each hiding it.
// Raised, her guns would show it -- so each trough is floored, in steel, under
// where the jacket lay and under the lip at the trough's fore end.
const fixed = [];
for (let t = 0; t < nt; t++) if (keep.lab[t] === 0) fixed.push(T[t * 3], T[t * 3 + 1], T[t * 3 + 2]);
const look = bvh(P, fixed);
const top = BY + 0.2;
const chinAt = (x, z) => { const h = look([x, top, z], [0, -1, 0], 4, true); return h === false ? -Infinity : top - h; };
const floors = [-1, 1].map((side, i) => {
  const cx = MID + side * SEP, z0 = shields[i][4];
  // Fore along the middle of the trough until its floor is drawn again.
  let z1 = z0, lip = 0;
  for (let z = z0 + 0.1; z < FACE + 2; z += 0.05) { const y = chinAt(cx, z); if (y > 0.2) { z1 = z; lip = y; break; } }
  if (z1 === z0) throw new Error(`the ${side < 0 ? 'left' : 'right'} trough has no fore end`);
  const y = Math.min(lip, BY - 1.25) - 0.08;
  // Across, out to where its walls stand above the floor.
  const zm = (z0 + z1) / 2;
  let x0 = cx, x1 = cx;
  while (x0 > cx - 2.5 && chinAt(x0, zm) < y + 0.1) x0 -= 0.05;
  while (x1 < cx + 2.5 && chinAt(x1, zm) < y + 0.1) x1 += 0.05;
  return [x0 - 0.15, z0 - 0.05, x1 + 0.15, z1 - 0.04, y].map((v) => +v.toFixed(3));
});
GUN.floors = floors;
// And walled, either side, from its floor up to her barrels' line: inside where
// the jacket lies (so out of sight with her guns run down), standing in for the
// jacket's own sides, which the model draws as the trough's walls.
const walls = [];
floors.forEach(([x0, z0, x1, z1, y], i) => {
  const cx = MID + (i ? 1 : -1) * SEP, w = Math.min(0.98, (x1 - x0) / 2 - 0.15);
  for (const x of [cx - w, cx + w]) walls.push([+x.toFixed(3), z0, z1, y, +BY.toFixed(3)]);
});
GUN.walls = walls;
const vert = (p, n, uv) => { keep.P.push(...p); keep.NS.push(...n); keep.UV.push(...uv); return keep.P.length / 3 - 1; };
const face3 = (a2, b2, c, mat) => { keep.T.push(a2, b2, c); keep.M.push(mat); keep.lab.push(1); };
const BARREL = 1, INNER = 2;
for (const side of [-1, 1]) {
  const cx = MID + side * SEP;
  const ring = (z, r, slope, v, inward = false) => {
    const ids = [];
    for (let k = 0; k <= SIDES; k++) {
      const th = (k / SIDES) * Math.PI * 2, c = Math.cos(th), sn = Math.sin(th);
      let n = [c, sn, -slope];
      const l = Math.hypot(...n); n = n.map((x) => (inward ? -x : x) / l);
      ids.push(vert([cx + c * r, BY + sn * r, z], n, [k / SIDES, v]));
    }
    return ids;
  };
  const band = (A, B, mat) => {
    for (let k = 0; k < SIDES; k++) { face3(A[k], A[k + 1], B[k + 1], mat); face3(A[k], B[k + 1], B[k], mat); }
  };
  // Its outside, root to muzzle.
  const len = TIP - Z0;
  let prev = null;
  for (let k = 0; k < lines.length; k++) {
    const [z, r] = lines[k];
    const za = lines[Math.max(0, k - 1)], zb = lines[Math.min(lines.length - 1, k + 1)];
    const slope = (zb[1] - za[1]) / ((zb[0] - za[0]) || 1);
    const cur = ring(z, r, slope, (z - Z0) / len);
    if (prev) band(prev, cur, BARREL);
    prev = cur;
  }
  // Its muzzle's face, from its outside in to its bore.
  const rm = lines[lines.length - 1][1];
  const fa = [], fb = [];
  for (let k = 0; k <= SIDES; k++) {
    const th = (k / SIDES) * Math.PI * 2, c = Math.cos(th), sn = Math.sin(th);
    fa.push(vert([cx + c * rm, BY + sn * rm, TIP], [0, 0, 1], [k / SIDES, 0.999]));
    fb.push(vert([cx + c * BORE, BY + sn * BORE, TIP], [0, 0, 1], [k / SIDES, 1]));
  }
  band(fa, fb, BARREL);
  // Its bore, a few metres down, dark, and its back.
  const ia = ring(TIP, BORE, 0, 0, true), ib = ring(TIP - 3, BORE, 0, 1, true);
  band(ia, ib, INNER);
  const c0 = vert([cx, BY, TIP - 3], [0, 0, 1], [0.5, 0.5]);
  for (let k = 0; k < SIDES; k++) face3(ib[k], ib[k + 1], c0, INNER);
  // Its breech end, inside the gunhouse, closed.
  const r0 = lines[0][1], c1 = vert([cx, BY, Z0], [0, 0, -1], [0.5, 0]);
  const back = [];
  for (let k = 0; k <= SIDES; k++) { const th = (k / SIDES) * Math.PI * 2; back.push(vert([cx + Math.cos(th) * r0, BY + Math.sin(th) * r0, Z0], [0, 0, -1], [k / SIDES, 0])); }
  for (let k = 0; k < SIDES; k++) face3(back[k + 1], back[k], c1, BARREL);
}
groups[1].trunnion = [0, +BY.toFixed(3), +TZ.toFixed(3)]; groups[1].pitch = 0;
GUN.trunnion = [0, +BY.toFixed(3), +TZ.toFixed(3)]; GUN.pitch = 0;
GUN.muzzles = [-1, 1].map((side) => [+(MID + side * SEP).toFixed(3), 0, +(TIP - TZ).toFixed(3)]);
GUN.reach = +TIP.toFixed(2);
const placeTurned = (g, p, n) => (g.kind !== 'guns' ? [p, n] : [[p[0], p[1] - BY, p[2] - TZ], n]);
console.log(`barrels: ${covered} faces of the old ones taken off, ${plating} left on her face, ${cages} of the platforms on their jackets go up with them; `
  + `${(SEP * 2).toFixed(2)} m apart at ${BY.toFixed(2)} m; ${lines[0][1].toFixed(2)} m radius at the root to ${lines[lines.length - 1][1].toFixed(2)} at the muzzle; `
  + `shields ${JSON.stringify(shields)}, floors ${JSON.stringify(floors)}, walls ${JSON.stringify(walls)}`);

// Her barrels' own picture: her paint, darker toward the root in the
// gunhouse's lee, a shade darker beneath, sooted at the muzzle, with the
// light lengthwise wear of a barrel run in and out.
const barrelPng = (() => {
  const W = 64, H = 512, px = new Uint8Array(W * H * 4);
  const hsh = (a, b) => { let h = (a * 374761393 + b * 668265263) | 0; h = Math.imul(h ^ (h >>> 13), 1274126177); return ((h ^ (h >>> 16)) >>> 0) / 4294967296; };
  const sm = (a, b) => { const A = Math.floor(a), B = Math.floor(b), fa = a - A, fb = b - B; const l = (x, y, t) => x + (y - x) * t; return l(l(hsh(A, B), hsh(A + 1, B), fa), l(hsh(A, B + 1), hsh(A + 1, B + 1), fa), fb); };
  for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) {
    const v = (y + 0.5) / H, th = ((x + 0.5) / W) * Math.PI * 2, z = Z0 + v * (TIP - Z0);
    const lee = Math.min(1, Math.max(0, (z - FACE) / 1.6));
    const under = Math.sin(th) < 0 ? 1 + Math.sin(th) * 0.12 : 1 + Math.sin(th) * 0.04;
    const soot = Math.max(0, 1 - (TIP - z) / 0.9);
    const wear = (sm(x / 3, y / 40) - 0.5) * 0.06 + (sm(x / 9, y / 9) - 0.5) * 0.04;
    const k = (0.62 + 0.38 * lee) * under * (1 - soot * 0.45) * (1 + wear);
    for (let c = 0; c < 3; c++) px[(y * W + x) * 4 + c] = Math.max(0, Math.min(255, Math.round(PAINT[c] * k)));
    px[(y * W + x) * 4 + 3] = 255;
  }
  return writePng(W, H, px);
})();
const png = (b) => `data:image/png;base64,${b.toString('base64')}`;
writeSkinModule(path.join(ROOT, OUT), {
  dress: (MATS) => ({
    MATS: [
      ...MATS.map((m) => ({ ...m, tex: 1, normal: 0, normalY: 1, color: [1, 1, 1, 1] })),
      { name: 'barrel', tex: 2, normal: -1, color: [1, 1, 1, 1], alpha: 'OPAQUE', cutoff: 0.5, double: false },
      { name: 'bore', tex: -1, normal: -1, color: [0.006, 0.006, 0.007, 1], alpha: 'OPAQUE', cutoff: 0.5, double: true },
    ],
    IMAGES: [png(F.normalPng), png(F.colourPng), png(barrelPng)],
  }),
  script: 'build/prepare-shikishima-gun.mjs',
  credit: 'the owner\'s 51 cm twin turret, assets/models/Shikishima510mmMainGun-maximum-compressed.glb',
  what: 'Her 51 cm twin turret as it came: its gunhouse about its pivot, its barrels about their trunnion',
  more: `// Her trunnion, her muzzles in the frame of her cradle, and her measure, metres.\nexport const GUN = ${JSON.stringify(GUN)};\n`,
}, { groups, lab: keep.lab, T: keep.T, M: keep.M, P: keep.P, NS: keep.NS, UV: keep.UV, j, views, place: placeTurned });
console.log(`51 cm: ${nt} faces, ${lab.filter((l) => l).length} of its barrels turned again; face ${FACE.toFixed(2)} m, `
  + `trunnion ${BY.toFixed(2)}/${TZ.toFixed(2)}, muzzles ${GUN.muzzles.map((m) => m.join(',')).join(' ')}, `
  + `roof ${roof.toFixed(2)}, ${(wide * 2).toFixed(1)} m across, ${aft.toFixed(1)}..${fore.toFixed(1)} fore and aft, bores ${bores.map((b) => b.n).join('/')} points`);
