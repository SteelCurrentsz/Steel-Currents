// DONOTREDO: the Implacable is remade (Dec 2026 remake pass): her own model in the
// Satsuma's colours and look, the model's game traces and strays taken off,
// and checked (no holes, no misshapes, nothing extra; every mounting trains
// about its own seat). Leave her model and this file as they are.
//
// HMS Implacable, drawn from the owner's model of her.
//
// The last of the armoured carriers: two hundred and thirty-three metres, two
// hangars one over the other under an armoured flight deck, eighty-one
// aircraft, thirty-two knots, eight twin 4.5-inch at the edges of her flight
// deck and pom-poms, Bofors and Oerlikons all round her.
//
// Her hull, her island and her guns are the model -- "HMS Implacable" by
// kriss50 (https://skfb.ly/ptKt7), under Creative Commons Attribution 4.0 --
// cut by build/prepare-implacable-hull.mjs (see build/kriss-hull.mjs), and put
// together by carrier.js with her runway, her two lifts -- the forward one, the
// bigger, ahead of her island, and the after one, which works her launches --
// her hangar and her air group, and her deck evolution.
import * as D from './implacableHull.data.js';
import { carrier } from './carrier.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = carrier({
  // How far her deck comes down at its ends, to meet the model's own.
  ends: { aft: 0.18, fwd: 0.14 },
  id: 'implacable', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js);
  // her armoured flight deck steel, in dark grey.
  paints: { ...SATSUMA_GEAR, flightDeck: 0x55595c }, look: 'satsuma', weathered: true, lift: false,
  lifts: [
    // Her forward lift, 45 ft by 33, ahead of her island.
    { z: 58, hw: 5.0, hd: 6.85, ch: 0.5 },
    // And her after lift, 45 ft by 22: the one that works her launches.
    { z: -76, hw: 3.35, hd: 6.85, ch: 0.4 },
  ],
  // Her upper hangar, 458 ft by 62 under the flight deck; at 8.0 the upright
  // blades of what is stowed in it stood up through her runway.
  hangar: { y: 7.65, z: [-83.2, 72], hw: 9.4 },
  citadel: { z: [-76, 72], deck: 3.0, top: 3.4, foot: -3.2 },
});

export const { LOA, BEAM, FD, HANGAR, LIFTS, zAt, keelY, shellAt, fdY, LINES, MOUNT_SEATS, ISLAND, hangarSpots, stepDeck } = SHIP;
export const implacableSurfaceY = SHIP.surfaceY;
export const buildImplacable = () => SHIP.build();
export const implacableParts = SHIP.parts;
