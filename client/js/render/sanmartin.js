// DONOTREDO: the San Martín is remade (Dec 2026 remake pass): her own model in the
// Satsuma's colours and look, the model's game traces and strays taken off,
// and checked (no holes, no misshapes, nothing extra; every mounting trains
// about its own seat). Leave her model and this file as they are.
//
// ARA San Martín, drawn from the owner's model of her.
//
// A light cruiser for the Armada Argentina on the lines of the American
// cruisers of 1945: ten 152 mm and thirty-six Bofors.
//
// Her hull, her upperworks and her mountings are the model -- "San Martín (World of Warships)" by KojfDiscord,
// under Creative Commons Attribution 4.0 -- cut by build/prepare-sanmartin-hull.mjs
// (see build/kriss-hull.mjs), and put together by krissShip.js with her
// armour and her insides.
import * as D from './sanmartinHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'sanmartin', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  // Her belt over her machinery and her magazines, her armour deck over it,
  // and her barbettes.
  armour: { citadel: [-62, 64], deck: 4.8, foot: -2.6, inset: 0.4, barbette: 4.4 },
  // Her insides held inside her bottom as drawn: aft, her floor came out
  // through her plating either side of her keel (z -65 to -69), a pale patch
  // under her (18 Dec 2026).
  holdBottom: true,
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const sanmartinSurfaceY = SHIP.surfaceY;
export const buildSanMartin = () => SHIP.build();
export const sanmartinParts = SHIP.parts;
