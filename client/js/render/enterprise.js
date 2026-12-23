// DONOTREDO: the Enterprise is remade (Dec 2026 remake pass): her own model in the
// Satsuma's colours and look, the model's game traces and strays taken off,
// and checked (no holes, no misshapes, nothing extra; every mounting trains
// about its own seat). Leave her model and this file as they are.
//
// USS Enterprise, CV-6, drawn from the owner's model of her.
//
// The Big E: second of the three Yorktowns, laid down at Newport News in 1934,
// at Midway, the Eastern Solomons, Santa Cruz and Guadalcanal, and by the end
// of 1942 the only American carrier still in the fight. Two hundred and
// fifty-one metres, a flight deck over one open hangar, three lifts down her
// centreline and her island to starboard.
//
// Her hull, her island, her galleries and her guns are the model -- "CV-6 USS
// Enterprise (War Thunder)" by KojfDiscord (https://skfb.ly/pGuss), under
// Creative Commons Attribution 4.0 -- cut by build/prepare-enterprise-hull.mjs
// (see build/kriss-hull.mjs), and put together by carrier.js with her runway,
// her three lifts -- a Yorktown's, as her sister the Hornet has them: the
// forward one ahead of her island, the middle one abreast it, and the after
// one, which works her launches -- her hangar and her air group, and her deck
// evolution.
import * as D from './enterpriseHull.data.js';
import { carrier } from './carrier.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = carrier({
  // How far her deck comes down at its ends, to meet the model's own.
  ends: { aft: 0.6, fwd: 0.08 },
  id: 'enterprise', data: D,
  // Measure 21: navy blue all over, her flight deck stained deck blue.
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  lifts: [
    { z: 66.5, hw: 7.0, hd: 7.0, ch: 0.6 },
    { z: -2.5, hw: 7.0, hd: 7.0, ch: 0.6 },
    { z: -71.0, hw: 7.0, hd: 6.6, ch: 0.6 },
  ],
  // Her one open hangar under the flight deck, from abaft her forward lift
  // to over her round-down.
  hangar: { y: 7.4, z: [-98, 84], hw: 10.5 },
  citadel: { z: [-80, 72], deck: 3.0, top: 3.4, foot: -3.2 },
});

export const { LOA, BEAM, FD, HANGAR, FD_FWD, FD_AFT, SPOT, LIFTS, zAt, keelY, shellAt, fdY, LINES, MOUNT_SEATS, ISLAND, hangarSpots, stepDeck } = SHIP;
export const enterpriseSurfaceY = SHIP.surfaceY;
export const buildEnterprise = () => SHIP.build();
export const enterpriseParts = SHIP.parts;
