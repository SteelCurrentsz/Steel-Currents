// DONOTREDO: the Pensacola is remade (Dec 2026 remake pass): her own model in the
// Satsuma's colours and look, the model's game traces and strays taken off,
// and checked (no holes, no misshapes, nothing extra; every mounting trains
// about its own seat). Leave her model and this file as they are.
//
// USS Pensacola, drawn from the owner's model of her.
//
// The first American treaty cruiser: ten 8-inch, a twin under a triple at
// each end, and eight 5-inch/25.
//
// Her hull, her upperworks and her mountings are the model -- "USS Pensacola" by KojfDiscord,
// under Creative Commons Attribution 4.0 -- cut by build/prepare-pensacola-hull.mjs
// (see build/kriss-hull.mjs), and put together by krissShip.js with her
// armour and her insides.
import * as D from './pensacolaHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'pensacola', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  // Her belt over her machinery and her magazines, her armour deck over it,
  // and her barbettes.
  armour: { citadel: [-66, 62], deck: 5.8, foot: -2.4, inset: 0.5, barbette: 3.8 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const pensacolaSurfaceY = SHIP.surfaceY;
export const buildPensacola = () => SHIP.build();
export const pensacolaParts = SHIP.parts;
