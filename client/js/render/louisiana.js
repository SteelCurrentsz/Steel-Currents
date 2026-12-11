// DONOTREDO: the Louisiana is remade (Dec 2026 remake pass): her own model in the
// Satsuma's colours and look, the model's game traces and strays taken off,
// and checked (no holes, no misshapes, nothing extra; every mounting trains
// about its own seat). Leave her model and this file as they are.
//
// USS Louisiana, drawn from the owner's model.
//
// A fast battleship of the United States Navy, here armed as the owner asked
// and as the model draws her: her 16-inch/50 in twin turrets, her 5-inch/54
// twins, her 3-inch/50 twin dual-purpose mountings -- here her 76 mm -- and
// her 20 mm Oerlikons; thirty knots, and sixteen inches of belt.
//
// Her hull, her superstructure, her funnels, her masts and her boats are the
// model -- "US Battleship Louisiana" by 全斗焕 (https://skfb.ly/o6Ant), under
// Creative Commons Attribution 4.0 -- cut by build/prepare-louisiana-hull.mjs
// (see build/kriss-hull.mjs) and put together by krissShip.js with her armour
// and her insides, in the Satsuma's colours and look; every gun of hers is the
// model's own.
import * as D from './louisianaHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'louisiana', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  // Sixteen inches of belt over her citadel, her armour deck over it, and
  // the barbettes of her turrets down to it.
  armour: { citadel: [-76, 80], deck: 3.2, foot: -4.0, barbette: 6.0 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const louisianaSurfaceY = SHIP.surfaceY;
export const buildLouisiana = () => SHIP.build();
export const louisianaParts = SHIP.parts;
