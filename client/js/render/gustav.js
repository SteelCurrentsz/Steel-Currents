// Schwerer Gustav, off Leafia dev.'s model of it ("Gustav",
// https://sketchfab.com/3d-models/gustav-830ec297e9364c138a0934983403eba2,
// CC BY 4.0, credited on the Credits screen), cut by
// build/prepare-vehicles.mjs (ONLY=gustav) into:
//
//   the carriage -- bogies, girders, decks, gantry -- which never moves;
//   the cradle, which elevates about its trunnions;
//   and the barrel, which runs back through it as the gun fires.
//
// Local frame: +Z the way the gun points, +Y up, metres, on the ground at y 0.
import * as THREE from '../../../vendor/three.module.js';
import {
  GUSTAV_BASE, GUSTAV_CRADLE, GUSTAV_TUBE, GUSTAV_TRUNNIONS, GUSTAV_MUZZLE,
} from './gustav.data.js';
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
      emissive: 0x111214,
    });
  }
  return MAT;
}

/** Treads of her wheels, metres off her centreline: two double tracks. */
export const GUSTAV_RAILS = [-4.4, -2.0, 2.0, 4.4];

/**
 * Put the gun in `g`, its barrel laid up `elev` radians and its wheels `lift`
 * metres up (on the rails' heads). Returns the gun.
 */
export function buildGustavModel(g, elev = 0.2, lift = 0) {
  const M = material();
  const base = new THREE.Mesh(geo('gustav-base', GUSTAV_BASE), M);
  base.castShadow = true;
  base.receiveShadow = true;
  base.position.y = lift;
  g.add(base);
  const arm = new THREE.Group();
  arm.position.set(...GUSTAV_TRUNNIONS);
  arm.position.y += lift;
  arm.rotation.x = -elev;
  g.add(arm);
  const cradle = new THREE.Mesh(geo('gustav-cradle', GUSTAV_CRADLE), M);
  cradle.castShadow = true;
  arm.add(cradle);
  const rec = new THREE.Group();
  rec.userData.dynamic = true;
  arm.add(rec);
  const tube = new THREE.Mesh(geo('gustav-tube', GUSTAV_TUBE), M);
  tube.castShadow = true;
  rec.add(tube);
  return { arm, gun: { node: rec, muzzleZ: GUSTAV_MUZZLE, bore: 0.8, stroke: 1.35 } };
}
