// DONOTREDO: the County is remade (Dec 2026 remake pass): her own model in the
// Satsuma's colours and look, the model's strays taken off, and checked (no
// holes, no misshapes, nothing extra; every mounting trains about its own
// seat). Leave her model and this file as they are.
//
// HMS County, drawn from the owner's model of HMS Sussex.
//
// A County-class heavy cruiser of the London group, laid down to the
// Washington Treaty's ten thousand tons: eight 8 in in four twin turrets -- A
// and B forward, B superfiring; X superfiring over Y aft -- three tall
// funnels over a high flush deck, and thirty-two knots out of four shafts.
//
// Her hull, her upperworks and every gun of hers are the model -- "HMS
// Sussex" by kriss50 (https://skfb.ly/ptKSI), under Creative Commons
// Attribution 4.0 -- cut by build/prepare-county-hull.mjs (see
// build/kriss-hull.mjs), and put together by krissShip.js with her armour and
// her insides.
import * as D from './countyHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'county', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  // Four inches of belt over her machinery and boxes round her magazines
  // fore and aft, from her after magazines to her forward ones; her armour
  // deck at the top of the belt, a metre and a half of it under her waterline.
  armour: { citadel: [-70, 70], deck: 2.8, foot: -1.5, inset: 0.4, barbette: 3.5 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const DRAFT = 6.2;
export const countySurfaceY = SHIP.surfaceY;
export const buildCounty = () => SHIP.build();
export const countyParts = () => SHIP.parts();
export const SHIP_COUNTY = SHIP;
