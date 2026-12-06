// IJN Yumihari's hull: the Kongo's (see kongoHull.js), lengthened and made a
// little wider. No data of her own -- she is the Kongo's sculpt, decoded and
// reshaped as it is loaded:
//
//   * wider by WIDEN, every point of her moved out from her centreline in
//     proportion, so her blisters, her casemates and her deck edge all go out
//     together; her heights are the Kongo's;
//   * longer by plugs let into her where nothing stands that would show being
//     drawn out: her forecastle forward of No.1, her quarterdeck either side of
//     her catapult's turntable, and her run abaft No.4. Within a plug she is
//     stretched smoothly, more in its middle than at its ends, so her waterline
//     and her sheer carry through without a knuckle; outside the plugs she is
//     the Kongo's own, only moved forward or aft. Her turrets' seats, her
//     bridge, her funnels and her casemates are not stretched at all.
//
// Her frame is the game's: +Z her bow, +Y up, the waterline at y = 0, centred
// on her length.
import * as THREE from '../../../vendor/three.module.js';
import { KONGO_HULL_B64, KONGO_LINES } from './kongoHull.data.js';
import { decodeSlices } from './sculpt.js';
import { kongoMaterials, kongoSurfaceY, kongoSeatY } from './kongoHull.js';

/** How much wider than the Kongo she is, at every height. */
export const WIDEN = 1.06;

/**
 * Her plugs, in the Kongo's own stations: [from z, to z, metres let in].
 * The forecastle plug lengthens her bow forward of No.1's barbette; the two
 * quarterdeck plugs are between No.4 and No.3, kept clear of the catapult's
 * turntable (z -49.5 to -45.5); the last is her run, abaft No.4 and over her
 * screws.
 */
export const PLUGS = [
  [-106, -70, 6],
  [-59.5, -50.5, 3],
  [-44.5, -30.5, 5],
  [63.5, 104, 14],
];

const ADDED = PLUGS.reduce((s, p) => s + p[2], 0);
const AFT_ADDED = PLUGS.filter((p) => p[1] <= 0).reduce((s, p) => s + p[2], 0);
// Her plugs aft move everything abaft them aft, those forward move everything
// forward of them forward; and she is then re-centred on her new length.
const SHIFT = (AFT_ADDED - (ADDED - AFT_ADDED)) / 2;

/** The Kongo's length, and hers. */
export const KONGO_LOA = 222.05;
export const LOA = KONGO_LOA + ADDED;

/** Where a point at Kongo station z lies along her. */
export function stretchZ(z) {
  let out = z;
  for (const [a, b, d] of PLUGS) {
    const fwd = a >= 0;
    const len = b - a;
    const u = Math.max(0, Math.min(1, (z - a) / len));
    // How much of the plug lies on the far side of z from her middle.
    const s = u - Math.sin(2 * Math.PI * u) / (2 * Math.PI);
    out += fwd ? d * s : -d * (1 - s);
  }
  return out + SHIFT;
}

/** How much she is drawn out at Kongo station z: dz'/dz. */
function stretchRate(z) {
  let r = 1;
  for (const [a, b, d] of PLUGS) {
    if (z <= a || z >= b) continue;
    const len = b - a;
    const u = (z - a) / len;
    r += (d / len) * (1 - Math.cos(2 * Math.PI * u));
  }
  return r;
}

/** The Kongo station that lies at z along her: stretchZ undone. */
export function unstretchZ(z) {
  let lo = -200, hi = 200;
  for (let i = 0; i < 48; i++) {
    const mid = (lo + hi) / 2;
    if (stretchZ(mid) < z) lo = mid; else hi = mid;
  }
  return (lo + hi) / 2;
}

/** A point of the Kongo, [x, y, z], where it lies on her. */
export const toYumihari = ([x, y, z]) => [x * WIDEN, y, stretchZ(z)];

let cached = null;
function slices() {
  if (cached) return cached;
  cached = decodeSlices(KONGO_HULL_B64).map((geo) => {
    const pos = geo.attributes.position;
    const nrm = geo.attributes.normal;
    const n = new THREE.Vector3();
    for (let i = 0; i < pos.count; i++) {
      const z = pos.getZ(i);
      const rate = stretchRate(z);
      pos.setXYZ(i, pos.getX(i) * WIDEN, pos.getY(i), stretchZ(z));
      // Normals go by the inverse of the stretch.
      if (nrm) {
        n.set(nrm.getX(i) / WIDEN, nrm.getY(i), nrm.getZ(i) / rate).normalize();
        nrm.setXYZ(i, n.x, n.y, n.z);
      }
    }
    pos.needsUpdate = true;
    if (nrm) nrm.needsUpdate = true;
    geo.computeBoundingBox();
    geo.computeBoundingSphere();
    return geo;
  });
  return cached;
}

/** Height of her surface at (x, z), or -99 off her. */
export const yumihariSurfaceY = (x, z) => kongoSurfaceY(x / WIDEN, unstretchZ(z));

/** Where a mounting stands, at (x, z): the median of her surface round it. */
export const yumihariSeatY = (x, z, r) => kongoSeatY(x / WIDEN, unstretchZ(z), r);

/**
 * Her lines, as the Kongo's are given (see KONGO_LINES): the deck, keel and
 * half-breadth tables resampled at her own stations, a metre apart.
 */
export const YUMIHARI_LINES = (() => {
  const K = KONGO_LINES;
  const z0 = stretchZ(K.z0);
  const z1 = stretchZ(K.z0 + (K.nz - 1) * K.dz);
  const nz = Math.floor((z1 - z0) / K.dz) + 1;
  const deck = new Float32Array(nz), keel = new Float32Array(nz), half = new Float32Array(nz * K.ny);
  for (let i = 0; i < nz; i++) {
    const f = Math.max(0, Math.min(K.nz - 1.0001, (unstretchZ(z0 + i * K.dz) - K.z0) / K.dz));
    const a = Math.floor(f), u = f - a;
    // A station off her (her keel table marks those over 50) is not blended.
    const mix = (arr, ia, ib) => (arr[ia] > 50 || arr[ib] > 50 ? arr[u < 0.5 ? ia : ib] : arr[ia] * (1 - u) + arr[ib] * u);
    deck[i] = mix(K.deck, a, a + 1);
    keel[i] = mix(K.keel, a, a + 1);
    for (let j = 0; j < K.ny; j++) half[i * K.ny + j] = mix(K.half, a * K.ny + j, (a + 1) * K.ny + j) * WIDEN;
  }
  return { ...K, z0, nz, deck, keel, half };
})();

/** Add her hull, painted and textured as the Kongo's, as its length-wise slices. */
export function buildYumihariHull(g) {
  const m = kongoMaterials();
  for (const geo of slices()) {
    g.add(new THREE.Mesh(geo, geo.userData.surface === 1 ? m.deck : m.plating));
  }
}
