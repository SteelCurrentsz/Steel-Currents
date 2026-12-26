// DONOTREDO: the Agincourt is remade (Dec 2026 remake pass): her own model in the
// Satsuma's colours and look, the model's game traces and strays taken off,
// and checked (no holes, no misshapes, nothing extra; every mounting trains
// about its own seat). Leave her model and this file as they are.
//
// HMS Agincourt, drawn from the owner's model of her as she fought at
// Jutland: the only battleship ever built with seven turrets -- fourteen
// 12-inch, Sunday to Saturday, every one on her centreline -- ten 3-inch on
// her superstructure and three submerged 21-inch tubes.
//
// Her hull, her two tripods, her funnels, her flying deck and her boats are
// the model -- "HMS Agincourt (1913)" by kriss50 (https://skfb.ly/ptuBZ),
// under Creative Commons Attribution 4.0 -- cut by
// build/prepare-agincourt-hull.mjs (see build/kriss-hull.mjs) in the
// Satsuma's colours and put together by krissShip.js with her armour and her
// insides; every gun of hers is the model's own, each training about its own
// seat. Her tubes fire through sluice doors in her side under the water.
import * as D from './agincourtHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'agincourt', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  // Nine inches of belt over her machinery and magazines, from Sunday's
  // barbette to Saturday's, the armour deck at its top, and the barbettes of
  // her turrets down to it.
  armour: { citadel: [-72, 64], deck: 1.8, foot: -2.4, inset: 0.6, barbette: 4.4 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const DRAFT = 8.2;
export const agincourtSurfaceY = SHIP.surfaceY;
export const buildAgincourt = () => SHIP.build();
export const agincourtParts = () => SHIP.parts();
export const SHIP_AGINCOURT = SHIP;
