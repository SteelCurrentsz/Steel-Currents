// DONOTREDO: the Furutaka is remade (Dec 2026 remake pass): her own model in the
// Satsuma's colours and look, the model's game traces and strays taken off,
// and checked (no holes, no misshapes, nothing extra; every mounting trains
// about its own seat). Leave her model and this file as they are.
//
// IJN Furutaka, drawn from the owner's model of her.
//
// Hiraga's first heavy cruiser, rebuilt in 1937-39 with three twin 20.3 cm
// turrets and two quadruple banks of Long Lances.
//
// Her hull, her upperworks and her mountings are the model -- "IJN Furutaka" by KojfDiscord,
// under Creative Commons Attribution 4.0 -- cut by build/prepare-furutaka-hull.mjs
// (see build/kriss-hull.mjs), and put together by krissShip.js with her
// armour and her insides.
import * as D from './furutakaHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'furutaka', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  // Her belt over her machinery and her magazines, her armour deck over it,
  // and her barbettes.
  armour: { citadel: [-56, 64], deck: 4.0, foot: -2.4, inset: 0.5, barbette: 4.2 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const furutakaSurfaceY = SHIP.surfaceY;
export const buildFurutaka = () => SHIP.build();
export const furutakaParts = SHIP.parts;
