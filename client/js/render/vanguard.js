// DONOTREDO: the Vanguard is remade (Dec 2026 remake pass): her own model in the
// Satsuma's colours and look, the model's game traces and strays taken off,
// and checked (no holes, no misshapes, nothing extra; every mounting trains
// about its own seat). Leave her model and this file as they are.
//
// HMS Vanguard, drawn from the owner's model of her.
//
// The last battleship ever launched: eight 15-inch in four twins, sixteen
// 5.25-inch and ten sextuple Bofors on a thirty-knot hull.
//
// Her hull, her upperworks and her mountings are the model -- "Vanguard" by KojfDiscord,
// under Creative Commons Attribution 4.0 -- cut by build/prepare-vanguard-hull.mjs
// (see build/kriss-hull.mjs), and put together by krissShip.js with her
// armour and her insides.
import * as D from './vanguardHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'vanguard', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  // Her belt over her machinery and her magazines, her armour deck over it,
  // and her barbettes.
  armour: { citadel: [-78, 66], deck: 6.0, foot: -4.2, inset: 0.5, barbette: 5.6 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const vanguardSurfaceY = SHIP.surfaceY;
export const buildVanguard = () => SHIP.build();
export const vanguardParts = SHIP.parts;
