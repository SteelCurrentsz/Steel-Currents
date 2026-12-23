// DONOTREDO: the Wasp is remade (Dec 2026 remake pass): her own model in the
// Satsuma's colours and look, the model's game traces and strays taken off,
// and checked (no holes, no misshapes, nothing extra; every mounting trains
// about its own seat). Leave her model and this file as they are.
//
// USS Wasp (CV-7), drawn from the owner's model of her.
//
// The last treaty carrier: a Ranger made over, with an island and a funnel,
// the first deck-edge lift, and seventy-odd aircraft. Malta twice, then
// Guadalcanal, and sunk by I-19 in September 1942.
//
// Her hull, her island and her guns are the model -- "CV-7 USS Wasp (War
// Thunder)" by KojfDiscord, under Creative Commons Attribution 4.0 -- cut by
// build/prepare-wasp-hull.mjs (see build/kriss-hull.mjs), and put together by
// carrier.js with her runway, her lifts, her hangar and her air group, and
// her deck evolution.
import * as D from './waspHull.data.js';
import { carrier } from './carrier.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = carrier({
  // How far her deck comes down at its ends, to meet the model's own.
  ends: { aft: 0.21, fwd: 0.1 },
  id: 'wasp', data: D,
  // Measure 12: sea blue and ocean grey, her flight deck stained deck blue.
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  lifts: [
    // Her forward lift, and her after one, which works her launches.
    { z: 50, hw: 6.4, hd: 6.4, ch: 0.5 },
    { z: -44, hw: 6.4, hd: 6.4, ch: 0.5 },
    // And the first deck-edge lift, to port abreast her island.
    { x: 16.0, z: 4, hw: 4.6, hd: 6.6, ch: 0.3 },
  ],
  hangar: { y: 10.6, z: [-95, 92], hw: 10.5 },
  citadel: { z: [-60, 62], deck: 3.0, top: 3.4, foot: -2.6 },
});

export const { LOA, BEAM, FD, HANGAR, FD_FWD, FD_AFT, SPOT, LIFTS, zAt, keelY, shellAt, fdY, LINES, MOUNT_SEATS, ISLAND, hangarSpots, stepDeck } = SHIP;
export const waspSurfaceY = SHIP.surfaceY;
export const buildWasp = () => SHIP.build();
export const waspParts = SHIP.parts;
