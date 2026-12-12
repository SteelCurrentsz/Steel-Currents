// HMS Tiger's hull, her bridge and conning tower, her three funnels, her
// masts and her boats: the owner's model of her, and her guns.
//
// build/prepare-tiger-hull.mjs reads the owner's models of her (see
// build/tiger-source.mjs): takes off what the decimation left of her
// rigging; draws her funnels again where the decimation spoiled them; lifts
// her turrets and her 3-inch out of her by mounting; opens her 6-inch
// battery in her side and plates it, casemate by casemate, round ports her
// guns train in; paints her and closes her.
//
// She is drawn in three surfaces, each with the texture of what it is: her
// plating in the fleet's steel plate, her weather decks in planking, and the
// plates the model drew as single sheets from both sides, all over her own
// colours.
import * as THREE from '../../../vendor/three.module.js';
import {
  TIGER_HULL_B64, TIGER_SURFACE, TIGER_GUNS, TIGER_MOUNTS, TIGER_LINES,
} from './tigerHull.data.js';
import { decodeSlices, decodePiece, surfaceOf } from './sculpt.js';
import { steelMap, woodMap, finish } from './textures.js';

let cached = null;
function slices() {
  if (!cached) cached = decodeSlices(TIGER_HULL_B64);
  return cached;
}

const surface = surfaceOf(TIGER_SURFACE);

/** Height of her surface at (x, z), or -99 off her. */
export const tigerSurfaceY = surface.surfaceY;

/** Where a mounting stands, at (x, z): the median of her surface round it. */
export const tigerSeatY = surface.seatY;

/** Where every one of her mountings stands: see prepare-tiger-hull.mjs. */
export const MOUNT_SEATS = TIGER_MOUNTS;

/** Her lines, as the model has them: what her interior and armour are fitted under. */
export const SCULPT_LINES = TIGER_LINES;

let mats = null;
export function tigerMaterials() {
  if (mats) return mats;
  const plate = steelMap();
  const planks = woodMap();
  mats = {
    plating: new THREE.MeshPhongMaterial({
      vertexColors: true, map: plate, specularMap: plate,
      specular: 0x2f3439, shininess: 26,
    }),
    deck: new THREE.MeshPhongMaterial({
      vertexColors: true, map: planks, specularMap: planks,
      specular: 0x16181c, shininess: 5,
    }),
    // What the model drew as single sheets, seen from both sides; and every
    // one of her guns, whose shields are the same.
    sheet: new THREE.MeshPhongMaterial({
      vertexColors: true, map: plate, specularMap: plate,
      specular: 0x2f3439, shininess: 26, side: THREE.DoubleSide,
    }),
  };
  finish(mats.plating);
  finish(mats.sheet);
  finish(mats.deck, 'wood');
  return mats;
}

/** Add the model's hull, painted and textured, as its length-wise slices. */
export function buildTigerHull(g) {
  const m = tigerMaterials();
  for (const geo of slices()) {
    g.add(new THREE.Mesh(geo, [m.plating, m.deck, m.sheet][geo.userData.surface] || m.plating));
  }
}

const guns = new Map();
/**
 * One of her guns -- 'main' a 13.5-inch twin, 'aa' a QF 3-inch, 'cas' a
 * 6-inch in its casemate -- decoded once, in the frame of its mounting: the
 * pivot at the origin, the foot of what trains at y = 0, the bore along +Z
 * and level; and where its trunnions and muzzles are.
 */
export function gunPiece(kind) {
  if (!guns.has(kind)) {
    const p = TIGER_GUNS[kind];
    guns.set(kind, {
      house: p.house ? decodePiece(p.house) : null, guns: p.guns ? decodePiece(p.guns) : null,
      trunnion: p.trunnion, muzzles: p.muzzles, pitch: p.pitch || 0, roof: p.roof,
    });
  }
  return guns.get(kind);
}
