// DONOTREDO: the Trento is remade (Dec 2026 remake pass): her own model in the
// Satsuma's colours and look, the model's game traces and strays taken off,
// and checked (no holes, no misshapes, nothing extra; every mounting trains
// about its own seat). Leave her model and this file as they are.
//
// RN Trento, drawn from the owner's model of her.
//
// Italy's first treaty cruiser: eight 203 mm in four twins on a fast,
// lightly protected hull.
//
// Her hull, her upperworks and her mountings are the model -- "RN Trento" by KojfDiscord,
// under Creative Commons Attribution 4.0 -- cut by build/prepare-trento-hull.mjs
// (see build/kriss-hull.mjs), and put together by krissShip.js with her
// armour and her insides.
import * as D from './trentoHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'trento', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  // Her belt over her machinery and her magazines, her armour deck over it,
  // and her barbettes.
  armour: { citadel: [-62, 60], deck: 6.0, foot: -2.6, inset: 0.5, barbette: 3.6 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const trentoSurfaceY = SHIP.surfaceY;
export const buildTrento = () => SHIP.build();
export const trentoParts = SHIP.parts;
