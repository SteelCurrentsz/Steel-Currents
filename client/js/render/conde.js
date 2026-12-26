// DONOTREDO: the Condé is remade (Dec 2026 remake pass): her own model in the
// Satsuma's colours and look, the model's game traces and strays taken off,
// and checked (no holes, no misshapes, nothing extra; every mounting trains
// about its own seat). Leave her model and this file as they are.
//
// Condé, drawn from the owner's model of her.
//
// The great cruiser France drew to follow the Algérie: nine 240 mm in
// three triples, sixteen 130 mm and sixteen 100 mm.
//
// Her hull, her upperworks and her mountings are the model -- "Conde" by SB-129,
// under Creative Commons Attribution 4.0 -- cut by build/prepare-conde-hull.mjs
// (see build/kriss-hull.mjs), and put together by krissShip.js with her
// armour and her insides.
import * as D from './condeHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'conde', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  // Her belt over her machinery and her magazines, her armour deck over it,
  // and her barbettes.
  armour: { citadel: [-76, 72], deck: 5.0, foot: -2.8, inset: 0.5, barbette: 4.8 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const condeSurfaceY = SHIP.surfaceY;
export const buildConde = () => SHIP.build();
export const condeParts = SHIP.parts;
