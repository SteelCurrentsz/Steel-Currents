// DONOTREDO: the S-100 is remade (Dec 2026 remake pass): her own model in the
// Satsuma's colours and look, the model's game traces and strays taken off,
// and checked (no holes, no misshapes, nothing extra; every mounting trains
// about its own seat). Leave her model and this file as they are.
//
// S-100, a Schnellboot of the S-100 class, drawn from the owner's model of her.
//
// Thirty-five metres, a hundred and seventeen tonnes, and forty-three knots
// on three Daimler-Benz diesels: the Allies called her an E-boat, and in the
// Channel and the North Sea she was the most dangerous small craft afloat.
// Her two tubes are in her forecastle, the armoured Kalottenbrücke is over her
// wheelhouse.
//
// Her hull, her bridge and her guns are the model -- "S-100 (War Thunder)" by
// KojfDiscord (https://skfb.ly/pvYrn), under Creative Commons Attribution 4.0
// -- cut by build/prepare-sboat-hull.mjs (see build/kriss-hull.mjs), and put
// together by krissShip.js. Built here: her three diesels in her bilge.
//
// Local frame, as everywhere else: +Z is the bow, +Y is up, y = 0 is the
// waterline.
import * as THREE from '../../../vendor/three.module.js';
import * as D from './sboatHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';
import { box, tubeZ } from './shipkit.js';

const SHIP = krissShip({
  id: 'sboat', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  // Wood, all of her: the only plate aboard is the Kalottenbrücke's.
  armour: { citadel: [-8, 6], deck: 1.2, foot: -0.8, inset: 0.2, barbette: 0 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const sboatSurfaceY = SHIP.surfaceY;
export const sboatParts = SHIP.parts;

// ------------------------------------------------------------- engines --

/**
 * Her three Daimler-Benz MB 501s, low in the bilge amidships: twenty-cylinder
 * diesels lying fore and aft, one on each shaft. A motor boat has no double
 * bottom to stand them on, so they sit right down in her, and they are what
 * a hole amidships opens on to.
 */
function engines(g, M) {
  const inside = new THREE.Group();
  inside.userData.inside = true;
  for (const x of [-0.75, 0, 0.75]) {
    box(inside, M.steelDark, 0.46, 0.30, 3.2, x, -0.82, -0.4);              // the sump
    tubeZ(inside, M.gunDark, 0.21, 3.0, x, -0.68, -0.4, 16);                // the crankcase
    for (const z of [-1.9, 1.1]) tubeZ(inside, M.steel, 0.27, 0.14, x, -0.68, z, 16);  // flywheel, gearbox
    for (let i = 0; i < 5; i++) box(inside, M.steel, 0.36, 0.22, 0.48, x, -0.38, -1.6 + i * 0.6);  // the heads
  }
  g.add(inside);
}

export function buildSboat() {
  return SHIP.build((g, ctx) => {
    engines(g, ctx.M);
  });
}
