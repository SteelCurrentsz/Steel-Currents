// DONOTREDO: the Fargo is remade (Dec 2026 remake pass): her own model in the
// Satsuma's colours and look, the model's game traces and strays taken off,
// and checked (no holes, no misshapes, nothing extra; every mounting trains
// about its own seat). Leave her model and this file as they are.
//
// USS Fargo, drawn from the owner's model of her.
//
// The Cleveland redrawn after the war's lessons: twelve 6-inch, twelve
// 5-inch, a ring of Bofors and one trunked funnel.
//
// Her hull, her upperworks and her mountings are the model -- "USS Fargo" by Jimphf,
// under Creative Commons Attribution 4.0 -- cut by build/prepare-fargo-hull.mjs
// (see build/kriss-hull.mjs), and put together by krissShip.js with her
// armour and her insides.
import * as D from './fargoHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'fargo', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  // Her belt over her machinery and her magazines, her armour deck over it,
  // and her barbettes.
  armour: { citadel: [-62, 66], deck: 5.8, foot: -2.8, inset: 0.5, barbette: 3.8 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const fargoSurfaceY = SHIP.surfaceY;
export const buildFargo = () => SHIP.build();
export const fargoParts = SHIP.parts;
