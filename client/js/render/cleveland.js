// DONOTREDO: the Cleveland is remade (Dec 2026 remake pass): her own model in the
// Satsuma's colours and look, the model's game traces and strays taken off,
// and checked (no holes, no misshapes, nothing extra; every mounting trains
// about its own seat). Leave her model and this file as they are.
//
// USS Cleveland, drawn from the owner's model of her.
//
// The largest class of cruisers ever built: twelve 6-inch in four triple
// turrets, twelve 5-inch in six twin mounts, two funnels and two catapults on
// her quarterdeck either side of the crane.
//
// Her hull, her upperworks and her mountings are the model -- "USS Cleveland
// (CL-55)" by bsterling (https://skfb.ly/oouFu), under Creative Commons
// Attribution 4.0 -- cut by build/prepare-cleveland-hull.mjs (see
// build/kriss-hull.mjs), and put together by krissShip.js with her armour and
// her insides. Her Kingfishers go off the model's own catapults (see
// seaplaneFits.js).
import * as D from './clevelandHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'cleveland', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  // Her belt over her machinery and her magazines, her armour deck over it,
  // and her barbettes.
  armour: { citadel: [-60, 64], deck: 5.8, foot: -2.8, inset: 0.5, barbette: 3.8 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const clevelandSurfaceY = SHIP.surfaceY;
export const buildCleveland = () => SHIP.build();
export const clevelandParts = SHIP.parts;
