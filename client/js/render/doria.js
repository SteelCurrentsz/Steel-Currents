// DONOTREDO: the Andrea Doria is remade (Dec 2026 remake pass): her own model in the
// Satsuma's colours and look, the model's game traces and strays taken off,
// and checked (no holes, no misshapes, nothing extra; every mounting trains
// about its own seat). Leave her model and this file as they are.
//
// RN Andrea Doria, drawn from the owner's model of her.
//
// A dreadnought of 1916 rebuilt from the keel up in 1937-40: ten 320 mm, a
// triple under a twin at each end, twelve 135 mm grouped round her tower and
// ten 90 mm.
//
// Her hull, her upperworks and her mountings are the model -- "Andrea Doria" by KojfDiscord,
// under Creative Commons Attribution 4.0 -- cut by build/prepare-doria-hull.mjs
// (see build/kriss-hull.mjs), and put together by krissShip.js with her
// armour and her insides.
import * as D from './doriaHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'doria', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  // Her belt over her machinery and her magazines, her armour deck over it,
  // and her barbettes.
  armour: { citadel: [-64, 52], deck: 7.0, foot: -3.4, inset: 0.5, barbette: 5.4 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const doriaSurfaceY = SHIP.surfaceY;
export const buildDoria = () => SHIP.build();
export const doriaParts = SHIP.parts;
