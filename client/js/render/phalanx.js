// A Phalanx Mk 15 close-in weapon system, the owner's own model of it
// (build/prepare-phalanx.mjs, phalanx.data.js), for any ship built by
// krissShip (`build: 'phalanx'` on a battery of her datasheet): on a square
// pedestal 1.25 m high that does not train, the turntable and its yoke,
// which train, and between the yoke's arms what elevates -- the radome, the
// six-barrelled gun under it and the drum that feeds it. It slews faster
// than anything else aboard.
import * as THREE from '../../../vendor/three.module.js';
import { arm } from './mounts.js';
import { box } from './shipkit.js';
import { decodePiece } from './sculpt.js';
import { PHALANX } from './phalanx.data.js';

export const PEDESTAL = 1.25;

let geo = null, mat = null;

/** (g, M, x, y, z, ry) => the mounting, standing on its pedestal at (x, y, z). */
export function phalanx(g, M, x, y, z, ry) {
  if (!geo) {
    geo = { house: decodePiece(PHALANX.house), guns: decodePiece(PHALANX.guns) };
    mat = new THREE.MeshPhongMaterial({ vertexColors: true, specular: 0x2a2e33, shininess: 24, side: THREE.DoubleSide });
  }
  // The pedestal, in her own grey.
  box(g, M.steel, 2.3, PEDESTAL, 2.3, x, y + PEDESTAL / 2, z);
  const m = new THREE.Group();
  m.position.set(x, y + PEDESTAL, z);
  m.rotation.y = ry;
  m.userData.rest = ry;
  m.userData.dynamic = true;
  m.userData.trainRate = 2.4;
  m.userData.ciws = true;
  m.add(new THREE.Mesh(geo.house, mat));
  const cradle = new THREE.Group();
  cradle.position.set(...PHALANX.trunnion);
  cradle.add(new THREE.Mesh(geo.guns, mat));
  m.add(cradle);
  arm(m, cradle, PHALANX.muzzles);
  g.add(m);
  return m;
}
