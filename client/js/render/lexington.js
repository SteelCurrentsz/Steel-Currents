// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// USS Lexington, CV-2: a battlecruiser's hull and turbo-electric machinery under a flight deck,
// two hundred and seventy metres, thirty-three knots, ninety aircraft. She is drawn as she was
// at the Coral Sea in May 1942, her 8-inch turrets landed for quadruple 1.1-inch, Oerlikons in
// the recesses her boats had left.
//
// Her hull, her bridge, her great funnel and every gun of hers were modelled in Blender off the
// Navy's photographs of her (build/ships/lexington.py, usn_cv.py), cut for the game by
// build/prepare-lexington-hull.mjs, and are put together by carrier.js with her planking, her
// two lifts on her centreline, her hangar and her air group, and her deck evolution.
import * as D from './lexingtonHull.data.js';
import { carrier } from './carrier.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = carrier({
  id: 'lexington', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  lifts: [
    // Her forward lift, the big one, ahead of her island.
    { z: 84, hw: 6.9, hd: 5.5, ch: 0.4 },
    // And her small after lift, which works her launches.
    { z: -86, hw: 5.5, hd: 4.6, ch: 0.3 },
  ],
  hangar: { y: 8.2, top: 14.6, z: [-93, 90.4], hw: 9.7, open: true, gallery: false },
  // Her deck is rolled down at both ends by her own plating, and carried on under it to meet it.
  ends: { aft: 0, fwd: 0, lap: [0.2, 0.2] },
  citadel: { z: [-80, 80], deck: 3.0, top: 3.4, foot: -4.0, turns: [1.0, -1.5] },
});

export const { LOA, BEAM, FD, HANGAR, LIFTS, zAt, keelY, shellAt, fdY, LINES, MOUNT_SEATS, ISLAND, hangarSpots, stepDeck } = SHIP;
export const lexingtonSurfaceY = SHIP.surfaceY;
export const buildLexington = () => SHIP.build();
export const lexingtonParts = SHIP.parts;
