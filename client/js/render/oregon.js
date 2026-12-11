// DONOTREDO: the Oregon is remade (Dec 2026 remake pass): her own model in the
// Satsuma's colours and look, the model's game traces and strays taken off,
// and checked (no holes, no misshapes, nothing extra; every mounting trains
// about its own seat). Leave her model and this file as they are.
//
// USS Oregon, drawn from the owner's model.
//
// A super battleship of the United States Navy, here armed as the owner
// asked and as the model draws her: ten 18-inch guns in five twin
// turrets -- A and B forward, B superfiring; X, Y and Z aft, Y superfiring
// over the other two -- sixteen 5-inch/54 in eight twins, four a side, 40 mm
// Bofors quadruples and 20 mm Oerlikons; twenty-seven knots, and sixteen
// inches of belt.
//
// Her hull, her superstructure, her funnels, her masts and her boats are the
// model -- "US Super Battleship Oregon" by 全斗焕 (https://skfb.ly/oHGQC),
// under Creative Commons Attribution 4.0 -- cut by build/prepare-oregon-
// hull.mjs (see build/kriss-hull.mjs) and put together by krissShip.js with
// her armour and her insides, in the Satsuma's colours and look; every gun of
// hers is the model's own.
import * as D from './oregonHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'oregon', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  // Sixteen inches of belt over her citadel, her armour deck over it, and
  // the barbettes of her turrets down to it.
  armour: { citadel: [-92, 87], deck: 3.4, foot: -4.5, barbette: 6.5 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const oregonSurfaceY = SHIP.surfaceY;
export const buildOregon = () => SHIP.build();
export const oregonParts = SHIP.parts;
