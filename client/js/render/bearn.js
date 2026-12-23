// DONOTREDO: the Béarn is remade (Dec 2026 remake pass): her own model in the
// Satsuma's colours and look, the model's game traces and strays taken off,
// and checked (no holes, no misshapes, nothing extra; every mounting trains
// about its own seat). Leave her model and this file as they are.
//
// Béarn, drawn from the owner's model of her.
//
// France's only carrier of the war: a Normandie-class battleship finished as
// a flat-top in 1927, her island and funnels to starboard.
//
// Her hull, her island and her guns are the model -- "Béarn (World of
// Warships)" by KojfDiscord, under Creative Commons Attribution 4.0 -- cut by
// build/prepare-bearn-hull.mjs (see build/kriss-hull.mjs), and put together
// by carrier.js with her runway, her lifts, her hangar and her air group, and
// her deck evolution.
import * as D from './bearnHull.data.js';
import { carrier } from './carrier.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = carrier({
  // How far her deck comes down at its ends, to meet the model's own.
  ends: { aft: 0.19, fwd: 0.13, lap: [0.8, 0.8] },
  id: 'bearn', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js);
  // her flight deck planked, in the Satsuma's teak.
  paints: { ...SATSUMA_GEAR, flightDeck: 0x736c66 }, look: 'satsuma', weathered: true, lift: false,
  lifts: [
    // Her three lifts on her centreline, forward, amidships and aft.
    { z: 38, hw: 7.0, hd: 7.5, ch: 0.5 },
    { z: -6, hw: 7.0, hd: 7.5, ch: 0.5 },
    { z: -46, hw: 7.0, hd: 7.5, ch: 0.5 },
  ],
  hangar: { y: 8.0, z: [-62, 60], hw: 10 },
  citadel: { z: [-50, 50], deck: 3.0, top: 3.4, foot: -3.0 },
});

export const { LOA, BEAM, FD, HANGAR, FD_FWD, FD_AFT, SPOT, LIFTS, zAt, keelY, shellAt, fdY, LINES, MOUNT_SEATS, ISLAND, hangarSpots, stepDeck } = SHIP;
export const bearnSurfaceY = SHIP.surfaceY;
export const buildBearn = () => SHIP.build();
export const bearnParts = SHIP.parts;
