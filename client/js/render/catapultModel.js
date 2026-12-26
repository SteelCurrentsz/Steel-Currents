// The catapult every ship's working catapult is drawn as: a Kure Type 2 No.5, modelled for the
// game in Blender (build/ships/catapult.py) and filed by
// build/prepare-catapult.mjs -- its lattice girder and rails, the turntable
// it trains on and the car with its V cradle.
//
// One girder is laid on every ship's own span: drawn out or drawn in along
// its length to reach from her breech end to her muzzle end, and made no
// deeper than the room under her rails (a girder trained out over a deck
// that stands close under it is drawn shallower, never through the deck).
// The turntable and the car keep their own size.
import * as THREE from '../../../vendor/three.module.js';
import { decodePiece } from './sculpt.js';
import { CATAPULT } from './catapultModel.data.js';

export { CATAPULT };

let base = null;
function pieces() {
  if (!base) {
    base = {
      girder: decodePiece(CATAPULT.girder),
      turntable: decodePiece(CATAPULT.turntable),
      car: decodePiece(CATAPULT.car),
    };
    for (const g of Object.values(base)) {
      g.computeBoundingBox();
      g.computeBoundingSphere();
    }
  }
  return base;
}

/** The model's girder, its length, and its own turntable's place along it. */
export const GIRDER = { back: CATAPULT.back, front: CATAPULT.front, len: CATAPULT.front - CATAPULT.back };

const cache = new Map();

/** A copy of `geo` scaled by (kx, ky, kz) about its origin, then moved dz along it; normals kept true. */
function scaled(geo, kx, ky, kz, dz = 0) {
  const g = geo.clone();
  const p = g.attributes.position.array;
  const n = g.attributes.normal.array;
  for (let i = 0; i < p.length; i += 3) {
    p[i] *= kx; p[i + 1] *= ky; p[i + 2] = p[i + 2] * kz + dz;
    const x = n[i] / kx, y = n[i + 1] / ky, z = n[i + 2] / kz;
    const l = Math.hypot(x, y, z) || 1;
    n[i] = x / l; n[i + 1] = y / l; n[i + 2] = z / l;
  }
  g.computeBoundingBox();
  g.computeBoundingSphere();
  return g;
}

/**
 * The girder laid from `back` to `front` along +Z of its turntable, the
 * rails' top at y = 0, its depth drawn in by `deep` (1 as modelled).
 */
export function girderGeometry(back, front, deep = 1) {
  const key = `g${back.toFixed(3)},${front.toFixed(3)},${deep.toFixed(3)}`;
  if (!cache.has(key)) {
    const kz = (front - back) / GIRDER.len;
    cache.set(key, scaled(pieces().girder, 1, deep, kz, back - GIRDER.back * kz));
  }
  return cache.get(key);
}

/** The turntable, `r` of its own radius across and `deep` of its own depth. */
export function turntableGeometry(r = 1, deep = 1) {
  const key = `t${r.toFixed(3)},${deep.toFixed(3)}`;
  if (!cache.has(key)) cache.set(key, r === 1 && deep === 1 ? pieces().turntable : scaled(pieces().turntable, r, deep, r));
  return cache.get(key);
}

// The car's middle, its V cradle and the members across it: what stays put
// when its arms are spread out under a twin-float scout's floats.
const CORE = 0.45;
// How high its shoes and their frames stand over the rails.
const SHOES = 0.22;

/** How far apart the car's shoes run on the rails, as modelled. */
export const CAR_GAUGE = 0.97;

/**
 * The car, the rails' top at y = 0, about its own middle; drawn `wide` times
 * as broad, to run on rails further apart than its own; and its side arms
 * spread `spread` metres further out each side, for a scout whose floats
 * stand either side of it (the members across it drawn out to reach them).
 */
export function carGeometry(spread = 0, wide = 1) {
  if (!(spread > 0)) {
    if (wide === 1) return pieces().car;
    const key = `c${wide.toFixed(3)}`;
    if (!cache.has(key)) cache.set(key, scaled(pieces().car, wide, 1, 1));
    return cache.get(key);
  }
  const key = `c${spread.toFixed(3)},${wide.toFixed(3)}`;
  if (!cache.has(key)) {
    const g = carGeometry(0, wide).clone();
    const p = g.attributes.position.array;
    for (let i = 0; i < p.length; i += 3) {
      const a = Math.abs(p[i]);
      // Its shoes stay on the rails: only what stands over them goes out.
      const up = Math.max(0, Math.min(1, (p[i + 1] - SHOES) / 0.1));
      if (a > CORE * wide) p[i] = Math.sign(p[i]) * (a + up * spread * Math.min(1, (a - CORE * wide) / 0.25));
    }
    g.computeBoundingBox();
    g.computeBoundingSphere();
    cache.set(key, g);
  }
  return cache.get(key);
}

/** How far out from its middle the car's arms stand, as modelled. */
export const CAR_ARM = 0.8;

/**
 * How far under the rails the girder's foot stands at each point along it
 * (`n` stations from `back` to `front`), drawn on that span at full depth:
 * deep by the turntable it was built round, shallow at its muzzle.
 */
export function girderFoot(back, front, n) {
  const geo = girderGeometry(back, front, 1);
  const p = geo.attributes.position.array;
  const foot = new Float32Array(n).fill(0);
  const step = (front - back) / n;
  for (let i = 0; i < p.length; i += 3) {
    const k = Math.min(n - 1, Math.max(0, Math.floor((p[i + 2] - back) / step)));
    if (p[i + 1] < foot[k]) foot[k] = p[i + 1];
  }
  return foot;
}

// The car's top, a height over the rails on a grid across and along it.
const CELL = 0.1;
const tops = new Map();

/**
 * The car's top surface: for a point (x, z) about its middle, how high the
 * car stands there over the rails, or -Infinity off it. Read off its faces,
 * each sampled across its area, so a long rail or a wide plate counts all
 * along, not only at its corners.
 */
export function carTop(spread = 0, wide = 1) {
  const key = `${spread > 0 ? spread.toFixed(3) : 0},${wide.toFixed(3)}`;
  if (!tops.has(key)) {
    const geo = carGeometry(spread, wide);
    const b = geo.boundingBox;
    const nx = Math.ceil((b.max.x - b.min.x) / CELL) + 1, nz = Math.ceil((b.max.z - b.min.z) / CELL) + 1;
    const h = new Float32Array(nx * nz).fill(-Infinity);
    const p = geo.attributes.position.array, ix = geo.index.array;
    const put = (x, y, z) => {
      const i = Math.round((x - b.min.x) / CELL), k = Math.round((z - b.min.z) / CELL);
      if (i >= 0 && i < nx && k >= 0 && k < nz && y > h[k * nx + i]) h[k * nx + i] = y;
    };
    for (let t = 0; t < ix.length; t += 3) {
      const a = ix[t] * 3, c = ix[t + 1] * 3, d = ix[t + 2] * 3;
      const span = Math.max(Math.hypot(p[a] - p[c], p[a + 2] - p[c + 2]), Math.hypot(p[a] - p[d], p[a + 2] - p[d + 2]),
        Math.hypot(p[c] - p[d], p[c + 2] - p[d + 2]));
      const n = Math.min(40, Math.ceil(span / (CELL / 2)) + 1);
      for (let u = 0; u <= n; u++) {
        for (let v = 0; u + v <= n; v++) {
          const w0 = 1 - (u + v) / n, w1 = u / n, w2 = v / n;
          put(p[a] * w0 + p[c] * w1 + p[d] * w2, p[a + 1] * w0 + p[c + 1] * w1 + p[d + 1] * w2,
            p[a + 2] * w0 + p[c + 2] * w1 + p[d + 2] * w2);
        }
      }
    }
    tops.set(key, (x, z) => {
      const i = Math.round((x - b.min.x) / CELL), k = Math.round((z - b.min.z) / CELL);
      return i >= 0 && i < nx && k >= 0 && k < nz ? h[k * nx + i] : -Infinity;
    });
  }
  return tops.get(key);
}

/**
 * How high to set an aeroplane over the rails so she rests on the car:
 * `pts` her points (x, y, z, flat) about the car's middle, with y measured
 * from where she stands now, on the car `wide` and spread by `spread`. The highest the
 * car's top comes up into her anywhere over it, and never lower than to
 * clear the rails by `clear`.
 */
export function restOnCar(pts, spread = 0, wide = 1, clear = 0.05) {
  const at = carTop(spread, wide);
  let lift = -Infinity, low = Infinity;
  for (let i = 0; i < pts.length; i += 3) {
    const x = pts[i], y = pts[i + 1], z = pts[i + 2];
    if (y < low) low = y;
    const h = at(x, z);
    if (h > -Infinity && h - y > lift) lift = h - y;
  }
  return Math.max(lift, clear - low);
}

/**
 * How far a scout's floats (or wheels) stand out either side of the car's
 * arms: her lowest points, if they lie outside the car, else 0. `pts` as
 * for restOnCar.
 */
export function floatSpread(pts, wide = 1) {
  let low = Infinity;
  for (let i = 1; i < pts.length; i += 3) low = Math.min(low, pts[i]);
  // Her lowest points, within a hand of the lowest: a float's keel, both
  // floats', or a central float's.
  let sum = 0, n = 0;
  for (let i = 0; i < pts.length; i += 3) {
    if (pts[i + 1] > low + 0.05) continue;
    sum += Math.abs(pts[i]); n++;
  }
  const out = n ? sum / n : 0;
  const arm = CAR_ARM * wide;
  return out > arm + 0.3 ? +(out - arm).toFixed(2) : 0;
}
