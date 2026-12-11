// DONOTREDO: the Sevastopol is remade (Dec 2026 remake pass): her own model in the
// Satsuma's colours and look, the model's game traces and strays taken off,
// and checked (no holes, no misshapes, nothing extra; every mounting trains
// about its own seat). Leave her model and this file as they are.
//
// Sevastopol, drawn from the owner's model of her.
//
// The second Project 69 heavy cruiser, taken on the slip in 1941: nine
// 305 mm in three triples on a thirty-three knot hull.
//
// Her hull, her upperworks and her mountings are the model -- "Sevastopol (War Thunder) Leviathans" by KojfDiscord,
// under Creative Commons Attribution 4.0 -- cut by build/prepare-sevastopol-hull.mjs
// (see build/kriss-hull.mjs), and put together by krissShip.js with her
// armour and her insides.
import * as D from './sevastopolHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'sevastopol', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  // Her belt over her machinery and her magazines, her armour deck over it,
  // and her barbettes.
  armour: { citadel: [-74, 80], deck: 4.4, foot: -3.6, inset: 0.5, barbette: 5.0 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const sevastopolSurfaceY = SHIP.surfaceY;
export const buildSevastopol = () => SHIP.build();
export const sevastopolParts = SHIP.parts;
