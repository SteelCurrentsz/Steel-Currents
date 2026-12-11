// DONOTREDO: the Hannover is remade (Dec 2026 remake pass): her own model in the
// Satsuma's colours and look, the model's game traces and strays taken off,
// and checked (no holes, no misshapes, nothing extra; every mounting trains
// about its own seat). Leave her model and this file as they are.
//
// KMS Hannover, drawn from the owner's model of her.
//
// The H-class battleship the Kriegsmarine never finished: eight 40.6 cm in
// four twins and sixteen twin 12.8 cm dual-purpose turrets.
//
// Her hull, her upperworks and her mountings are the model -- "Hannover (World of Warships)" by KojfDiscord,
// under Creative Commons Attribution 4.0 -- cut by build/prepare-hannover-hull.mjs
// (see build/kriss-hull.mjs), and put together by krissShip.js with her
// armour and her insides.
import * as D from './hannoverHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'hannover', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  // Her belt over her machinery and her magazines, her armour deck over it,
  // and her barbettes.
  armour: { citadel: [-90, 92], deck: 3.5, foot: -4.2, inset: 0.5, barbette: 6.0 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const hannoverSurfaceY = SHIP.surfaceY;
export const buildHannover = () => SHIP.build();
export const hannoverParts = SHIP.parts;
