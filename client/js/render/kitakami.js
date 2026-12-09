// DONOTREDO: the Kitakami is remade (Dec 2026 remake pass): her own model in the
// Satsuma's colours and look, the model's game traces and strays taken off,
// and checked (no holes, no misshapes, nothing extra; every mounting trains
// about its own seat). Leave her model and this file as they are.
//
// IJN Kitakami, drawn from the owner's model of her.
//
// A Kuma rebuilt in 1941 as a torpedo cruiser: forty 61 cm tubes in ten
// quadruple banks down her waist.
//
// Her hull, her upperworks and her mountings are the model -- "Japanese Cruiser Kitakami" by kriss50,
// under Creative Commons Attribution 4.0 -- cut by build/prepare-kitakami-hull.mjs
// (see build/kriss-hull.mjs), and put together by krissShip.js with her
// armour and her insides.
import * as D from './kitakamiHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'kitakami', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  // Her belt over her machinery and her magazines, her armour deck over it,
  // and her barbettes.
  armour: { citadel: [-48, 40], deck: 4.4, foot: -2.0, inset: 0.5, barbette: 2.0 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const kitakamiSurfaceY = SHIP.surfaceY;
export const buildKitakami = () => SHIP.build();
export const kitakamiParts = SHIP.parts;
