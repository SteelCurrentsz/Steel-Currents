// DONOTREDO: the Tenryu is remade (Dec 2026 remake pass): her own model in the
// Satsuma's colours and look, the model's game traces and strays taken off,
// and checked (no holes, no misshapes, nothing extra; every mounting trains
// about its own seat). Leave her model and this file as they are.
//
// IJN Tenryu, drawn from the owner's model of her.
//
// The Imperial Navy's first light cruiser: four 14 cm and two triple banks
// of tubes on her centreline. At Savo Island with Mikawa.
//
// Her hull, her upperworks and her mountings are the model -- "Japanese Cruiser Tatsuta" by kriss50,
// under Creative Commons Attribution 4.0 -- cut by build/prepare-tenryu-hull.mjs
// (see build/kriss-hull.mjs), and put together by krissShip.js with her
// armour and her insides.
import * as D from './tenryuHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'tenryu', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  // Her belt over her machinery and her magazines, her armour deck over it,
  // and her barbettes.
  armour: { citadel: [-40, 40], deck: 4.0, foot: -1.8, inset: 0.5, barbette: 2.0 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const tenryuSurfaceY = SHIP.surfaceY;
export const buildTenryu = () => SHIP.build();
export const tenryuParts = SHIP.parts;
