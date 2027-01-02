// Which bomb each aeroplane carries, and how it is fitted where hers hangs.
//
// The bombs themselves are ordnanceKit.js's. Nose first along +Z, Y up, about
// their own middle, as every store is hung.
import * as THREE from '../../../vendor/three.module.js';
import { roundJoined, roundOf, meshOf } from './ordnanceKit.js';

/** What a type drops, by its name in the game; a second is what is under her wings. */
const BOMBS = {
  // American
  dauntless: ['us1000', 'us100'], mitchell: ['us500'], kingfisher: ['us100'], fortress: ['us500'],
  avenger: ['us500'], hellcat: ['us500'], corsair: ['us500'], wildcat: ['us100'], devastator: ['us500'], p51: ['us500'],
  silverplate: ['fatman'], stratofortress: ['m117'], a10: ['mk82'],
  // Japanese
  b5n: ['jp250'], tenzan: ['jp250'], b4y: ['jp60'], suisei: ['jp250'], val: ['jp250', 'jp60'], zero: ['jp60'],
  jake: ['jp60'], kor1: ['jp60'], a5m: ['jp60'], betty: ['jp250'],
  // British, French, Italian, German and Dutch
  firefly: ['gb500'], seafire: ['gb500'], walrus: ['gb250'], lancaster: ['gb500'],
  ln401: ['fr225'], pl7: ['fr225'], besson: ['fr225'], loire: ['fr225'], d373: ['fr225'],
  re2001: ['it250'], re2001g: ['it250'], ro43: ['it250'],
  ju87c: ['sc500', 'sc250'], ju87: ['sc500', 'sc250'], bf109: ['sc250'], arado: ['sc50'], heinkel: ['sc250'], junkers: ['sc250', 'sc500'],
  cxiw: ['us100'],
  // The jets
  f18: ['mk82'], f35: ['mk82'], rafale: ['mk82'], su33: ['fab250'], mig29k: ['fab250'], su25: ['fab250'], ka27: ['fab250'], ka52: ['fab250'],
};
/** The bomb a type drops: hers, or her navy's. */
export const bombOf = (kind, wing = false) => (BOMBS[kind] ? BOMBS[kind][wing ? 1 : 0] || BOMBS[kind][0] : 'us500');

const stout = new Map();
/** How far out the body of a round is. */
function bodyR(id) {
  if (!stout.has(id)) {
    const g = roundJoined(id, { cut: 1 }), p = g.attributes.position, L = roundOf(id).len;
    let r = 0;
    for (let i = 0; i < p.count; i++) if (Math.abs(p.getZ(i)) < L * 0.12 && Math.abs(p.getX(i)) > Math.abs(p.getY(i))) r = Math.max(r, Math.hypot(p.getX(i), p.getY(i)));
    stout.set(id, r);
  }
  return stout.get(id);
}

/** A bomb as a mesh: its own size, or as much smaller as goes into `len` by `r`. */
export function bombMesh(id, len = Infinity, r = Infinity) {
  if (!roundOf(id)) return new THREE.Group();
  const size = Math.min(1, (len * 1.03) / roundOf(id).len, (r * 1.15) / bodyR(id));
  const m = meshOf(roundJoined(id, { size }));
  m.name = 'bomb';
  return m;
}

/**
 * A bomb laid where the one an aeroplane's model came with was: as long as that,
 * its middle where that one's was, and its nose the end that one's had (the
 * thin end: a bomb's fins are out at its tail).
 */
export function fitBomb(geo, id) {
  const R = roundOf(id);
  if (!R) return geo;
  const pos = geo.attributes.position;
  geo.computeBoundingBox();
  const size = geo.boundingBox.getSize(new THREE.Vector3()), mid = geo.boundingBox.getCenter(new THREE.Vector3());
  const ends = [0, 0];
  for (let i = 0; i < pos.count; i++) {
    const u = (pos.getZ(i) - mid.z) / (size.z || 1), r = Math.max(Math.abs(pos.getX(i) - mid.x), Math.abs(pos.getY(i) - mid.y));
    if (u > 0.3 && r > ends[1]) ends[1] = r;
    if (u < -0.3 && r > ends[0]) ends[0] = r;
  }
  const out = roundJoined(id, { size: size.z / R.len }).clone();
  if (ends[1] > ends[0]) out.rotateY(Math.PI);
  out.translate(mid.x, mid.y, mid.z);
  return out;
}
