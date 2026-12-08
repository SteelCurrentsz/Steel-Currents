// The 8.8 cm Flak 37, off Arkikon's model of it ("88mmFlak37",
// https://skfb.ly/S8Ls, CC BY 4.0, credited on the Credits screen), turned
// into the game's pieces by build/prepare-vehicles.mjs (ONLY=flak88):
//
//   the cruciform platform, which stays where it was dug in;
//   the mounting -- pedestal, carriage, shield, layers' seats, fuze setter --
//     which trains on it;
//   the cradle with the gun in it, which elevates about its trunnions;
//   and the bare length of the tube forward of the cradle, which runs back
//     through it as the gun fires.
//
// Local frame, as everywhere else: +Z the way the gun points, +Y up, metres,
// standing on the ground at y = 0.
import * as THREE from '../../../vendor/three.module.js';
import {
  FLAK88_BASE, FLAK88_MOUNT, FLAK88_CRADLE, FLAK88_TUBE, FLAK88_RING, FLAK88_TRUNNIONS,
  FLAK88_MUZZLE, FLAK88_BORE_Y,
} from './flak88.data.js';
import { decode } from './vehicles.js';

const cache = new Map();
function geo(key, b64) {
  if (!cache.has(key)) cache.set(key, decode(b64));
  return cache.get(key);
}

let MAT = null;
function material() {
  if (!MAT) {
    MAT = new THREE.MeshPhongMaterial({
      vertexColors: true, specular: 0x1b1d1f, shininess: 14, side: THREE.DoubleSide,
      // A little of its own paint in the shade, so the gun against the light
      // is grey-olive steel and not a black cut-out.
      emissive: 0x15160f,
    });
  }
  return MAT;
}

/**
 * Put the gun in `g`. `elev` is how far its barrel is laid up, radians:
 * at readiness for the sky, as a Flak crew left it. Returns the mounting
 * (which trains) and the gun as the battery's gun list wants it.
 */
export function buildFlak37(g, elev = 0.45) {
  const M = material();
  const base = new THREE.Mesh(geo('flak88-base', FLAK88_BASE), M);
  base.castShadow = true;
  base.receiveShadow = true;
  g.add(base);
  const turn = new THREE.Group();
  turn.position.set(...FLAK88_RING);
  const mount = new THREE.Mesh(geo('flak88-mount', FLAK88_MOUNT), M);
  mount.castShadow = true;
  turn.add(mount);
  // The cradle, on its trunnions.
  const arm = new THREE.Group();
  arm.position.set(...FLAK88_TRUNNIONS);
  arm.rotation.x = -elev;
  turn.add(arm);
  const cradle = new THREE.Mesh(geo('flak88-cradle', FLAK88_CRADLE), M);
  cradle.castShadow = true;
  arm.add(cradle);
  // The tube, on the bore's line, so it runs back along it.
  const rec = new THREE.Group();
  rec.userData.dynamic = true;
  rec.position.set(0, FLAK88_BORE_Y, 0);
  arm.add(rec);
  const tube = new THREE.Mesh(geo('flak88-tube', FLAK88_TUBE), M);
  tube.position.set(0, -FLAK88_BORE_Y, 0);
  tube.castShadow = true;
  rec.add(tube);
  return {
    turn,
    arm,
    gun: { node: rec, muzzleZ: FLAK88_MUZZLE, bore: 0.088, stroke: 0.27 },
  };
}
