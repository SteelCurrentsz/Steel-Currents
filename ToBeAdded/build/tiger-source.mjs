// Take the owner's HMS Tiger models down to what the build works from.
//
//   npm i --no-save meshoptimizer@0.22 draco3d          (see build/sculpt-source.mjs)
//   node build/tiger-source.mjs [ship] [13.5] [3in]
//
// Reads the models as the owner uploaded them, from assets/models/:
//
//   HMSTigerHull-balanced-compressed.glb            her, whole: hull, stem and stern,
//                                                   decks, bridge, funnels, masts,
//                                                   turrets, screws, rigged
//   HMSTigerSuperstructure-balanced-compressed.glb  her again, blunt at both ends
//   13.5InchDualBarrelBritish-balanced-compressed.glb  her 13.5-inch Mk V twin
//   QF3inch-balanced-compressed.glb                 the QF 3-inch 20 cwt on its pedestal
//
// The two models of her are the same ship twice over, drawn bow to opposite
// ends, and lie over each other wherever they are put together. Only one is
// used: the first, "hull", model. The second draws her blunt at both ends --
// no stem to speak of and no counter -- where the first has her whole: her
// raked stem and forefoot, her counter stern, her rudder, her bilge keels;
// and its bridge, funnels and casemates are as good as the second's. So she
// is that one model, whole, with no seam between two.
// (Its screws and shafts are crumpled into the hull, so prepare-tiger-hull
// cuts them off, keeping its skeg and rudder, and tiger.js draws her four
// screws, which turn, on their shafts and A-brackets.)
//
// Here, in order:
//
//   * she is put in the game's frame: her bow +Z, her waterline y = 0, in
//     metres -- 214.6 m stem to stern, floated at 9.9 m, her draught at deep
//     load -- and taken in to 0.8 of the model's breadth, which draws her a
//     good deal too broad for her length (build/prepare-tiger-hull.mjs takes
//     her the rest of the way, to her 27.6 m);
//   * her rigging is taken off her while she is still fine enough to tell a
//     wire from a spar: every stay, shroud, aerial and halyard, and what only
//     the wires held up goes with them;
//   * she is cut along the two level lines of her boot topping, and each
//     triangle given the paint of the band it lies in;
//   * and she is decimated to the budget the fleet renders at.
//
// Her guns are each cleaned of what is not theirs and decimated on their own.
//
// Writes, into assets/models/:
//
//   tiger-ship.glb   her, in her own frame and metres, her paint on every point as _PAINT
//   tiger-135.glb    her 13.5-inch twin (the model's own frame)
//   tiger-3in.glb    the QF 3-inch (the model's own frame)
import path from 'node:path';
import {
  ROOT, simplifier, readCompressed, writeGlb as writeSourceGlb, splitAt, splitByPaint, weldByPaint,
  decimate as decimateWith,
} from './sculpt-source.mjs';
import { components } from './sculpt.mjs';
import { wires, subMesh } from './sculpt-parts.mjs';

const MeshoptSimplifier = await simplifier();
const writeGlb = (file, m) => writeSourceGlb(file, m, 'build/tiger-source.mjs');
const decimate = (m, ratio, error, normalWeight = 0) => decimateWith(MeshoptSimplifier, m, ratio, error, normalWeight);
const asset = (name) => path.join(ROOT, 'assets/models', name);
const only = process.argv.slice(2);
const wanted = (name) => !only.length || only.includes(name);

/** Her paints, as build/prepare-tiger-hull.mjs and the data file number them. */
export const PAINTS = ['grey', 'deck', 'steel deck', 'boot', 'red'];
const GREY = 0, BOOT = 3, RED = 4;

// The model's frame: length along X with her bow at -X, Y up, beam along Z.
// Her hull runs from her stem at -0.9526 to her stern at 0.9532, which is
// 214.6 m; her keel is flat at -0.2650. Floated at 9.9 m. Her breadth over
// the model's is NARROW: the model draws her far too broad for her length.
export const LOA = 214.6;
export const MODEL = { x0: -0.9526, x1: 0.9532, keel: -0.2650 };
export const UNIT = LOA / (MODEL.x1 - MODEL.x0);
export const DRAFT = 9.9;
export const NARROW = 0.8;
const XC = (MODEL.x0 + MODEL.x1) / 2;
const WL = MODEL.keel + DRAFT / UNIT;
/** The model's point in her frame, metres. */
export const toShip = (x, y, z) => [z * UNIT * NARROW, (y - WL) * UNIT, -(x - XC) * UNIT];
// Her boot topping, from 0.6 m under her waterline to 0.9 m over it.
const BOOT_LO = -0.6, BOOT_HI = 0.9;

/** The triangles of `m` whose middles pass `keep(x, y, z)`. */
function crop(m, keep) {
  const { P, T } = m;
  const kept = [];
  for (let t = 0; t < T.length; t += 3) {
    let cx = 0, cy = 0, cz = 0;
    for (let k = 0; k < 3; k++) { const v = T[t + k]; cx += P[v * 3] / 3; cy += P[v * 3 + 1] / 3; cz += P[v * 3 + 2] / 3; }
    if (keep(cx, cy, cz)) kept.push(T[t], T[t + 1], T[t + 2]);
  }
  return { ...m, T: kept };
}
const compactOf = (m) => subMesh({ P: m.P, N: m.N, T: m.T }, () => true);
/** Every piece of `m` but its biggest that is smaller than `size` across (at `s` a unit) goes. */
function dropSmall(m, s, size, tris) {
  const parts = components(m);
  const drop = new Uint8Array(m.T.length / 3);
  let n = 0;
  for (const c of parts.slice(1)) {
    const d = Math.max(c.hi[0] - c.lo[0], c.hi[1] - c.lo[1], c.hi[2] - c.lo[2]) * s;
    if (d > size && c.tris.length > tris) continue;
    for (const t of c.tris) drop[t] = 1;
    n++;
  }
  console.log(`  ${parts.length} pieces, ${n} small loose ones dropped`);
  return compactOf(subMesh(m, (t) => !drop[t]));
}

// ---- her ----------------------------------------------------------------------------
if (wanted('ship')) {
  const raw = await readCompressed(asset('HMSTigerHull-balanced-compressed.glb'));
  console.log('ship', raw.P.length / 3, 'points', raw.T.length / 3, 'triangles');
  const P = new Array(raw.P.length), N = new Array(raw.N.length);
  for (let i = 0; i < raw.P.length; i += 3) {
    const p = toShip(raw.P[i], raw.P[i + 1], raw.P[i + 2]);
    P[i] = p[0]; P[i + 1] = p[1]; P[i + 2] = p[2];
    // Normals through the inverse transpose of the narrowing.
    const nx = raw.N[i + 2] / NARROW, ny = raw.N[i + 1], nz = -raw.N[i];
    const l = Math.hypot(nx, ny, nz) || 1;
    N[i] = nx / l; N[i + 1] = ny / l; N[i + 2] = nz / l;
  }
  let m = compactOf({ P, N, T: raw.T });
  m = unrigShip(m);
  m = dropSmall(m, 1, +(process.env.SMALL || 1.2), 60);
  for (const y of [BOOT_LO, BOOT_HI]) console.log(`cut level at ${y}: ${splitAt(m, y)} triangles split`);
  const paint = new Uint8Array(m.T.length / 3);
  const tally = [0, 0, 0, 0, 0];
  for (let t = 0; t < m.T.length / 3; t++) {
    let cy = 0;
    for (let j = 0; j < 3; j++) cy += m.P[m.T[t * 3 + j] * 3 + 1] / 3;
    paint[t] = cy < BOOT_LO ? RED : cy < BOOT_HI ? BOOT : GREY;
    tally[paint[t]]++;
  }
  console.log('paint:', PAINTS.map((p, k) => `${p} ${tally[k]}`).join(', '));
  const painted = weldByPaint(splitByPaint(m, paint));
  writeGlb(asset('tiger-ship.glb'), decimate(painted, +(process.env.SHIP_RATIO || 0.07), +(process.env.SHIP_ERROR || 0.0002),
    +(process.env.SHIP_NW ?? 0.02)));
}

/**
 * Her rigging, in metres (see wires) -- but not her decks. A deck drawn as
 * long slivers is as thin as a wire to wires(); a wire is round, and no
 * face of it lies flat among others that do, so a flat face with two or more
 * flat neighbours level with it is deck and stays.
 */
function unrigShip(m) {
  if (process.env.KEEP_WIRES) return m;
  const rig = wires(m, { r: 0.22, minLen: 2.0, girth: 1.0, air: 1.4, loose: true, near: 0.35, crowd: 3,
    ...JSON.parse(process.env.RIG || '{}') });
  const { P, T } = m;
  const nf = T.length / 3;
  const flat = new Uint8Array(nf);
  const level = new Float64Array(nf);
  for (let t = 0; t < nf; t++) {
    const a = T[t * 3] * 3, b = T[t * 3 + 1] * 3, c = T[t * 3 + 2] * 3;
    const ux = P[b] - P[a], uy = P[b + 1] - P[a + 1], uz = P[b + 2] - P[a + 2];
    const vx = P[c] - P[a], vy = P[c + 1] - P[a + 1], vz = P[c + 2] - P[a + 2];
    const nx = uy * vz - uz * vy, ny = uz * vx - ux * vz, nz = ux * vy - uy * vx;
    flat[t] = Math.abs(ny) > 0.97 * Math.hypot(nx, ny, nz) ? 1 : 0;
    level[t] = (P[a + 1] + P[b + 1] + P[c + 1]) / 3;
  }
  const at = new Map();
  const key = (i) => `${P[i * 3].toFixed(4)},${P[i * 3 + 1].toFixed(4)},${P[i * 3 + 2].toFixed(4)}`;
  const edge = (i, j) => { const a = key(i), b = key(j); return a < b ? `${a}|${b}` : `${b}|${a}`; };
  for (let t = 0; t < nf; t++) {
    if (!flat[t] || !rig[t]) continue;
    for (let j = 0; j < 3; j++) {
      const e = edge(T[t * 3 + j], T[t * 3 + (j + 1) % 3]);
      if (!at.has(e)) at.set(e, []);
      at.get(e).push(t);
    }
  }
  for (let t = 0; t < nf; t++) {
    if (!flat[t] || rig[t]) continue;
    for (let j = 0; j < 3; j++) {
      const e = edge(T[t * 3 + j], T[t * 3 + (j + 1) % 3]);
      if (at.has(e)) at.get(e).push(t);
    }
  }
  let kept = 0;
  for (let t = 0; t < nf; t++) {
    if (!rig[t] || !flat[t]) continue;
    let n = 0;
    for (let j = 0; j < 3; j++) {
      for (const o of at.get(edge(T[t * 3 + j], T[t * 3 + (j + 1) % 3])) || []) {
        if (o !== t && Math.abs(level[o] - level[t]) < 0.02) n++;
      }
    }
    if (n >= 2) { rig[t] = 0; kept++; }
  }
  console.log('  rigging:', rig.reduce((n, v) => n + v, 0), 'faces;', kept, 'flat faces of a deck kept');
  return compactOf(subMesh(m, (t) => !rig[t]));
}

// ---- her guns ---------------------------------------------------------------------
if (wanted('13.5')) {
  const raw = await readCompressed(asset('13.5InchDualBarrelBritish-balanced-compressed.glb'));
  const gun = dropSmall(compactOf(raw), 10, 0.3, 30);
  writeGlb(asset('tiger-135.glb'), decimate(gun, +(process.env.MAIN_RATIO || 0.04), 0.002, 0.02));
}
if (wanted('3in')) {
  const raw = await readCompressed(asset('QF3inch-balanced-compressed.glb'));
  const gun = dropSmall(compactOf(raw), 3, 0.2, 20);
  writeGlb(asset('tiger-3in.glb'), decimate(gun, +(process.env.AA_RATIO || 0.02), 0.002, 0.02));
}
