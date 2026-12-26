// The owner's B-52H, as the game draws her.
//
// build/b52-source.mjs turns the model into her airframe and her glass, each
// painted at every point off the model's own textures, and cuts her bomb bay
// out of her belly: two doors, each about the hinge it swings on, and the
// dark inside of the bay. This decodes them and hangs her doors on their
// hinges; planekit's b52Bomber hangs her bombs in the bay.
import * as THREE from '../../../vendor/three.module.js';
import { decodePiece } from './sculpt.js';

// Fetched by loadB52() -- which loadShips waits on with the other aircraft --
// and not imported with the game.
let PIECES = null;
/** Her measurements, once loadB52() is in. */
export let B52 = null;
let loading = null;

export function loadB52() {
  loading ||= import('./b52Model.data.js').then((m) => {
    PIECES = m.B52_PIECES;
    B52 = m.B52_META;
  }, (e) => { loading = null; throw e; });
  return loading;
}

/** Whether she can be built now, without waiting for anything. */
export function b52Ready() { return !!PIECES; }

let GEOS = null;
/** Every piece of her, decoded once and shared by everything that draws her. */
export function b52Geometries() {
  if (GEOS) return GEOS;
  GEOS = {
    body: PIECES.body.map(decodePiece),
    glass: decodePiece(PIECES.glass),
    doorL: PIECES.doorL ? decodePiece(PIECES.doorL) : null,
    doorR: PIECES.doorR ? decodePiece(PIECES.doorR) : null,
    bay: PIECES.bay ? decodePiece(PIECES.bay) : null,
  };
  return GEOS;
}

let MATS = null;
/** What she is made of: her grey paint, her glass, and the inside of her bay. */
export function b52Materials() {
  if (MATS) return MATS;
  MATS = {
    skin: new THREE.MeshPhongMaterial({ vertexColors: true, specular: 0x30363c, shininess: 22 }),
    glass: new THREE.MeshPhongMaterial({
      color: 0x2d3a42, specular: 0xe6eef2, shininess: 120,
      transparent: true, opacity: 0.55, depthWrite: false, side: THREE.DoubleSide,
    }),
    bay: new THREE.MeshLambertMaterial({ vertexColors: true, side: THREE.DoubleSide, emissive: 0x0a0b0c }),
  };
  for (const m of Object.values(MATS)) m.userData.painted = true;
  return MATS;
}

/**
 * A whole B-52H, nose +z, in her own group with the origin at her middle.
 * `userData.parts` is her two bay doors, each on its hinge (swung by
 * rotation.z, `open` radians when wide open); `userData.bay` the bay's
 * measurements, for whatever hangs her bombs in it.
 */
export function b52Model() {
  const g = b52Geometries();
  const M = b52Materials();
  const p = new THREE.Group();
  for (const geo of g.body) p.add(new THREE.Mesh(geo, M.skin));
  const glass = new THREE.Mesh(g.glass, M.glass);
  glass.renderOrder = 2;
  p.add(glass);
  const bay = B52 && B52.bay;
  p.userData.parts = [];
  if (bay && g.doorL && g.doorR) {
    if (g.bay) {
      const well = new THREE.Mesh(g.bay, M.bay);
      well.userData.bayWell = true;
      p.add(well);
    }
    // Each door on the hinge along its outer edge, swinging down and out:
    // the port one (on -x) the other way round from the starboard.
    const zc = (bay.z0 + bay.z1) / 2;
    for (const [geo, name, sx] of [[g.doorL, 'bayPort', -1], [g.doorR, 'bayStbd', 1]]) {
      const hinge = new THREE.Group();
      hinge.position.set(sx * bay.x, bay.y, zc);
      hinge.add(new THREE.Mesh(geo, M.skin));
      p.add(hinge);
      p.userData.parts.push({ name, node: hinge, axis: 'z', open: sx * bay.open });
    }
  }
  p.userData.bay = bay || null;
  p.userData.rack = [];
  p.userData.props = [];
  p.userData.turrets = [];
  p.userData.kind = 'stratofortress';
  p.userData.span = 56.39;
  p.userData.length = 48.5;
  p.userData.sculpt = true;
  return p;
}
