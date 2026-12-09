// DONOTREDO: the Chapayev is remade (Dec 2026 remake pass): her own model in the
// Satsuma's colours and look, the model's game traces and strays taken off,
// and checked (no holes, no misshapes, nothing extra; every mounting trains
// about its own seat). Leave her model and this file as they are.
//
// Chapayev, drawn from the owner's model of her.
//
// The Project 68 light cruiser, finished in 1950: twelve 152 mm in four
// triples and eight stabilised 100 mm.
//
// Her hull, her upperworks and her mountings are the model -- "Chapayev" by KojfDiscord,
// under Creative Commons Attribution 4.0 -- cut by build/prepare-chapayev-hull.mjs
// (see build/kriss-hull.mjs), and put together by krissShip.js with her
// armour and her insides.
import * as D from './chapayevHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'chapayev', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  // Her belt over her machinery and her magazines, her armour deck over it,
  // and her barbettes.
  armour: { citadel: [-66, 70], deck: 5.2, foot: -2.4, inset: 0.4, barbette: 4.0 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const chapayevSurfaceY = SHIP.surfaceY;
export const buildChapayev = () => SHIP.build();
export const chapayevParts = SHIP.parts;
