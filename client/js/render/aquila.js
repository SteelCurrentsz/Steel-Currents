// DONOTREDO: the Aquila is remade (Dec 2026 remake pass): her own model in the
// Satsuma's colours and look, the model's game traces and strays taken off,
// and checked (no holes, no misshapes, nothing extra; every mounting trains
// about its own seat). Leave her model and this file as they are.
//
// RN Aquila, drawn from the owner's model of her.
//
// The Regia Marina's carrier: the liner Roma rebuilt at Genoa, with two
// catapults forward for her Reggianes -- finished at the armistice and never
// commissioned.
//
// Her hull, her island and her guns are the model -- "Aquila (World of
// Warships)" by KojfDiscord, under Creative Commons Attribution 4.0 -- cut by
// build/prepare-aquila-hull.mjs (see build/kriss-hull.mjs), and put together
// by carrier.js with her runway, her lifts, her hangar and her air group, and
// her deck evolution.
import * as D from './aquilaHull.data.js';
import { carrier } from './carrier.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = carrier({
  // How far her deck comes down at its ends, to meet the model's own.
  ends: { aft: 0.14, fwd: 0.19, lap: [0.8, 0] },
  id: 'aquila', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js);
  // her flight deck planked, in the Satsuma's teak.
  paints: { ...SATSUMA_GEAR, flightDeck: 0x736c66 }, look: 'satsuma', weathered: true, lift: false,
  lifts: [
    // Her two lifts on her centreline, forward and aft of her island.
    { z: 52, hw: 7.5, hd: 7.5, ch: 0.5 },
    { z: -56, hw: 7.5, hd: 7.5, ch: 0.5 },
  ],
  hangar: { y: 9.0, z: [-90, 80], hw: 10.5 },
  citadel: { z: [-60, 60], deck: 3.0, top: 3.4, foot: -2.8 },
});

export const { LOA, BEAM, FD, HANGAR, FD_FWD, FD_AFT, SPOT, LIFTS, zAt, keelY, shellAt, fdY, LINES, MOUNT_SEATS, ISLAND, hangarSpots, stepDeck } = SHIP;
export const aquilaSurfaceY = SHIP.surfaceY;
export const buildAquila = () => SHIP.build();
export const aquilaParts = SHIP.parts;
