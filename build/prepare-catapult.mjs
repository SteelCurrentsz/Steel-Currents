// The catapult every drawn catapult in the game is: the Kongo's, off oiopu's
// "IJN Kongo" (assets/models/ijn_kongo-balanced-compressed.glb, CC BY 4.0,
// credited), the finest of the models' own -- a tapering lattice girder with
// its rails, buffers and fittings, a riveted turntable under it and the car
// with its V cradle for a float. Taken off her model whole (her own build
// leaves them off her, build/prepare-kongo-hull.mjs) and written as three
// pieces, in metres, for client/js/render/catapultModel.js:
//
//   girder     the lattice and rails, along +Z, the rails' top at y = 0,
//              from `back` to `front` (her own: 7.04 m abaft the turntable's
//              middle, 12.95 m before it)
//   turntable  the round plate it trains on, its middle at x = z = 0
//   car        the car, the rails' top at y = 0, its middle at z = 0; a
//              float sits in its cradle at `seat` over the rails
//
//   npm i --no-save meshoptimizer@0.22
//   node build/prepare-catapult.mjs
//
// Writes client/js/render/catapultModel.data.js, which is committed.
import { readFileSync, writeFileSync } from 'node:fs';
import path from 'node:path';
import { flatten } from './glb-flatten.mjs';
import { components, packPieceCompact } from './sculpt.mjs';
import { subMesh } from './sculpt-parts.mjs';

const ROOT = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..');
const SRC = 'assets/models/ijn_kongo-balanced-compressed.glb';
const OUT = path.join(ROOT, 'client/js/render/catapultModel.data.js');

const m = await flatten(readFileSync(path.join(ROOT, SRC)), 99);
const nt = m.T.length / 3;
const name = (t) => m.j.nodes[m.L[t]].name || '';

// ---- her metres, as kriss-hull takes them -----------------------------------
// 222.05 m stem to stern, measured over what stands under 16 m over her keel
// (prepare-kongo-hull.mjs's `loa` and `endsBelow`).
const SKIP = /_crack_|Razlom|^flag_mesh/;
const lo = [Infinity, Infinity, Infinity], hi = [-Infinity, -Infinity, -Infinity];
for (let t = 0; t < nt; t++) {
  if (SKIP.test(name(t))) continue;
  for (let k = 0; k < 3; k++) {
    const v = m.T[t * 3 + k];
    for (let c = 0; c < 3; c++) { lo[c] = Math.min(lo[c], m.P[v * 3 + c]); hi[c] = Math.max(hi[c], m.P[v * 3 + c]); }
  }
}
let SCALE = 222.05 / (hi[2] - lo[2]);
for (let pass = 0; pass < 3; pass++) {
  const top = lo[1] + 16 / SCALE;
  let z0 = Infinity, z1 = -Infinity;
  for (let t = 0; t < nt; t++) {
    if (SKIP.test(name(t))) continue;
    for (let k = 0; k < 3; k++) {
      const v = m.T[t * 3 + k];
      if (m.P[v * 3 + 1] > top) continue;
      z0 = Math.min(z0, m.P[v * 3 + 2]); z1 = Math.max(z1, m.P[v * 3 + 2]);
    }
  }
  SCALE = 222.05 / (z1 - z0);
}

// ---- the pieces, in metres --------------------------------------------------
const mesh = { P: m.P.map((v) => v * SCALE), N: m.NS.map((v) => (Number.isFinite(v) ? v : 0)), T: m.T };
const of = (re) => subMesh(mesh, (t) => re.test(name(t)));
const whole = of(/^CatapultShape_/);
const car0 = of(/^Cradle1Shape_/);

const span = (p, c) => {
  let a = Infinity, b = -Infinity;
  for (let i = c; i < p.length; i += 3) { a = Math.min(a, p[i]); b = Math.max(b, p[i]); }
  return [a, b];
};
// The car runs on the rails: its feet are their top.
const [railTop] = span(car0.P, 1);
// The turntable: the lowest of the girder, the round plate under its after
// third, every piece of it standing in that circle under the girder's foot.
const [gy0] = span(whole.P, 1);
const parts = components(whole);
const plate = parts.filter((c) => c.lo[1] < gy0 + 0.02 && c.hi[0] - c.lo[0] > 3);
if (plate.length !== 1) throw new Error(`turntable: ${plate.length} candidates`);
const disc = plate[0];
const cx = (disc.lo[0] + disc.hi[0]) / 2, cz = (disc.lo[2] + disc.hi[2]) / 2;
const R = Math.max(disc.hi[0] - disc.lo[0], disc.hi[2] - disc.lo[2]) / 2;
// And what stands on the plate within its rim, under the girder's foot: its
// rivet heads and bolts, which go round with it.
const onPlate = new Set(disc.tris);
for (const c of parts) {
  if (c === disc) continue;
  const mx = (c.lo[0] + c.hi[0]) / 2 - cx, mz = (c.lo[2] + c.hi[2]) / 2 - cz;
  if (c.hi[1] < disc.hi[1] + 0.06 && Math.hypot(mx, mz) < R && Math.max(c.hi[0] - c.lo[0], c.hi[2] - c.lo[2]) < 0.5) {
    for (const t of c.tris) onPlate.add(t);
  }
}
const turntable = subMesh(whole, (t) => onPlate.has(t));
const girder = subMesh(whole, (t) => !onPlate.has(t));

// The car's middle along the girder, and the bottom of its V cradle: the
// highest of it within a hand of its centreline.
const [c0, c1] = span(car0.P, 2);
const carZ = (c0 + c1) / 2;
let seat = -Infinity;
for (let i = 0; i < car0.P.length; i += 3) if (Math.abs(car0.P[i] - cx) < 0.2) seat = Math.max(seat, car0.P[i + 1]);

const move = (pc, dz) => ({ ...pc, P: pc.P.map((v, i) => (i % 3 === 0 ? v - cx : i % 3 === 1 ? v - railTop : v - dz)) });
const G = move(girder, cz), TT = move(turntable, cz), CAR = move(car0, carZ);
const [back, front] = span(G.P, 2);
const [foot] = span(TT.P, 1);
const [gBottom] = span(G.P, 1);
const r3 = (v) => +v.toFixed(3);
console.log(`scale ${SCALE.toFixed(2)}; girder ${G.T.length / 3} faces ${r3(back)}..${r3(front)} m, foot ${r3(gBottom)};`
  + ` turntable ${TT.T.length / 3} faces r ${r3(R)}, foot ${r3(foot)}; car ${CAR.T.length / 3} faces, seat ${r3(seat - railTop)},`
  + ` stowed ${r3(carZ - cz)} m before the turntable`);

const out = {
  girder: packPieceCompact(G).toString('base64'),
  turntable: packPieceCompact(TT).toString('base64'),
  car: packPieceCompact(CAR).toString('base64'),
  back: r3(back), front: r3(front), foot: r3(foot), bottom: r3(gBottom), radius: r3(R),
  seat: r3(seat - railTop), carHalf: r3((c1 - c0) / 2),
};
writeFileSync(OUT, '// Written by build/prepare-catapult.mjs from ' + SRC + ' ("IJN Kongo" by\n'
  + '// oiopu, CC BY 4.0): her catapult, in metres, the rails\' top at y = 0. `girder` along +Z\n'
  + '// from `back` to `front` about the turntable\'s middle; `turntable` round x = z = 0, its\n'
  + '// underside at `foot`; `car` about its own middle, a float sat in its cradle at `seat`.\n'
  + `export const CATAPULT = ${JSON.stringify(out)};\n`);
console.log(`wrote ${path.relative(ROOT, OUT)}`);
