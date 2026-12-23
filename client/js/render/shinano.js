// DONOTREDO: the Shinano is remade (Dec 2026 remake pass): her own model in the
// Satsuma's colours and look, the model's game traces and strays taken off,
// and checked (no holes, no misshapes, nothing extra; every mounting trains
// about its own seat). Leave her model and this file as they are.
//
// IJN Shinano, drawn from the owner's model of her.
//
// The third Yamato hull, taken off the slip half-built and finished as an
// armoured aircraft carrier: two hundred and sixty-six metres, seventy-three
// thousand tonnes at deep load, and the largest warship ever built to fly
// aircraft until the nuclear carriers. Her flight deck is seventy-five
// millimetres of armour over one hangar, with a lift at each end of it, and
// her island stands out over her starboard side with its funnel raked
// outboard.
//
// Her hull, her island, her galleries and her guns are the model -- "IJN
// Shinano (World of Warships)" by KojfDiscord (https://skfb.ly/pv9CJ), under
// Creative Commons Attribution 4.0 -- cut by build/prepare-shinano-hull.mjs
// (see build/kriss-hull.mjs), and put together by carrier.js with her
// runway, her two lifts, her hangar and her air group, and her deck
// evolution.
import * as D from './shinanoHull.data.js';
import { carrier } from './carrier.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = carrier({
  // How far her deck comes down at its ends, to meet the model's own.
  ends: { aft: 0.75, fwd: 0.25 },
  id: 'shinano', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js);
  // her flight deck planked, as a Japanese carrier's was, in the Satsuma's teak.
  paints: { ...SATSUMA_GEAR, flightDeck: 0x736c66 }, look: 'satsuma', weathered: true, lift: false,
  lifts: [
    // No.1, forward, at the fore end of her armoured deck.
    { z: 54.0, hw: 7.5, hd: 7.0, ch: 0.5 },
    // And No.2, aft, at the after end of it: the one that works her
    // launches and her recoveries.
    { z: -65.0, hw: 7.5, hd: 7.0, ch: 0.5 },
  ],
  // Her one hangar, under her armoured flight deck.
  hangar: { y: 7.0, top: 12.5, z: [-104, 104], hw: 12.0 },
  // The Yamato's belt and armour deck under her.
  citadel: { z: [-80, 82], deck: 6.0, top: 6.6, foot: -4.2 },
});

export const { LOA, BEAM, FD, HANGAR, FD_FWD, FD_AFT, SPOT, LIFTS, zAt, keelY, shellAt, fdY, LINES, MOUNT_SEATS, ISLAND, hangarSpots, stepDeck } = SHIP;
export const shinanoSurfaceY = SHIP.surfaceY;
export const buildShinano = () => SHIP.build();
export const shinanoParts = SHIP.parts;
