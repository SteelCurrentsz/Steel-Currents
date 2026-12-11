// DONOTREDO: the Takao is remade (Dec 2026 remake pass): her own model in the
// Satsuma's colours and look, the model's game traces and strays taken off,
// and checked (no holes, no misshapes, nothing extra; every mounting trains
// about its own seat). Leave her model and this file as they are.
//
// IJN Takao and her sister Maya, drawn from the owner's model of the Atago.
//
// Two hundred and four metres of Japanese heavy cruiser: ten twenty-centimetre
// guns in five twin turrets, sixteen Long Lance tubes on the upper deck, and
// thirty-four and a half knots on fifteen thousand tonnes. She is a torpedo
// ship with a heavy gun armament bolted on, and the thing that makes her
// dangerous is not the guns -- the Type 93 is oxygen-driven, forty knots,
// twenty kilometres, and leaves no wake to see it coming.
//
// Her hull, her castle of a bridge and every gun of hers are the model --
// "Japanese Cruiser Atago" by kriss50 (https://skfb.ly/ptQuP), under Creative
// Commons Attribution 4.0 -- cut by build/prepare-takao-hull.mjs (see
// build/kriss-hull.mjs), and put together by krissShip.js with her armour and
// her insides, in the Satsuma's colours and look.
//
// The Maya is the same ship as she came out of her 1944 refit: her No.3
// turret landed and its barbette plated over as a platform for two 25 mm
// triples, a 12.7 cm twin either side of her deck abreast it, and more
// triples on her forecastle and her quarterdeck. Every gun she carries that
// the model does not is a copy of one of the model's own, stood where her
// datasheet puts it (`copy` in her class).
import * as THREE from '../../../vendor/three.module.js';
import * as D from './takaoHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';
import { SHIP_CLASSES } from '../../../shared/ships.js';

const opts = {
  data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  // Her belt from No.5's barbette to No.1's, her armour deck over it, and her
  // barbettes.
  armour: { citadel: [-62, 64], deck: 3.0, foot: -2.2, inset: 0.4, barbette: 2.8 },
};
const TAKAO = krissShip({ id: 'takao', ...opts });
const MAYA = krissShip({ id: 'maya', ...opts });

const PLATE = new THREE.MeshLambertMaterial({ color: SATSUMA_GEAR.steel });
const SCREEN = new THREE.MeshLambertMaterial({ color: SATSUMA_GEAR.steel, side: THREE.DoubleSide });
/**
 * Where the Maya's No.3 turret stood: its barbette, its gunhouse landed,
 * plated over level with the top of it, a platform for the two 25 mm
 * triples her datasheet puts on it, with a splinter screen round its edge.
 */
function landedBarbette(g) {
  const b = SHIP_CLASSES.maya.landed;
  const plate = new THREE.Mesh(new THREE.CylinderGeometry(b.r, b.r, 0.12, 32), PLATE);
  plate.position.set(b.x, b.y + 0.06, b.z);
  plate.userData.landed = true;
  g.add(plate);
  const screen = new THREE.Mesh(new THREE.CylinderGeometry(b.r, b.r, 0.9, 32, 1, true), SCREEN);
  screen.position.set(b.x, b.y + 0.55, b.z);
  g.add(screen);
}

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = TAKAO;
export const takaoSurfaceY = TAKAO.surfaceY;
export const buildTakao = () => TAKAO.build();
export const buildMaya = () => MAYA.build(landedBarbette);
/** Every piece of one of the two and where it sits, for the tests. */
export const takaoParts = (id = 'takao') => (id === 'maya' ? MAYA : TAKAO).parts();
export const takaoGunPiece = TAKAO.gunPiece;
