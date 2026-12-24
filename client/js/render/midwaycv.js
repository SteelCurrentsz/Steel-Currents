// DONOTREDO: the Midway is remade (Dec 2026 remake pass): her own model in the
// Satsuma's colours and look, the model's game traces and strays taken off,
// and checked (no holes, no misshapes, nothing extra; every mounting trains
// about its own seat). Leave her model and this file as they are.
//
// USS Midway (CVB-41), drawn from the owner's model of her.
//
// The first of the big carriers: an armoured flight deck on a hull too
// broad for the Panama Canal, her 5"/54 singles along her galleries, two
// centreline lifts and one at her deck edge.
//
// Her hull, her island and her guns are the model -- "USS Midway" by
// shangus930, under Creative Commons Attribution 4.0 -- cut by
// build/prepare-midwaycv-hull.mjs (see build/kriss-hull.mjs), and put
// together by carrier.js with her runway, her lifts, her hangar and her air
// group, and her deck evolution. (midway.js is the battle.)
import * as D from './midwaycvHull.data.js';
import { carrier } from './carrier.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = carrier({
  // How far her deck comes down at its ends, to meet the model's own.
  ends: { aft: 0.2, fwd: 0.33 },
  id: 'midwaycv', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  lifts: [
    // Her forward lift, and her after one, which works her launches.
    { z: 98, hw: 8.0, hd: 8.0, ch: 0.6 },
    { z: -96, hw: 8.0, hd: 8.0, ch: 0.6 },
    // And her deck-edge lift, to port amidships.
    { x: 24.0, z: 8, hw: 4.0, hd: 9.0, ch: 0.3 },
  ],
  hangar: { y: 7.8, z: [-125, 120], hw: 13 },
  citadel: { z: [-95, 95], deck: 3.4, top: 3.8, foot: -3.6 },
});

export const { LOA, BEAM, FD, HANGAR, FD_FWD, FD_AFT, SPOT, LIFTS, zAt, keelY, shellAt, fdY, LINES, MOUNT_SEATS, ISLAND, hangarSpots, stepDeck } = SHIP;
export const midwaycvSurfaceY = SHIP.surfaceY;
export const buildMidwayCV = () => SHIP.build();
export const midwaycvParts = SHIP.parts;
