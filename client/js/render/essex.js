// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// USS Essex, CV-9: the first of the twenty-four that won the Pacific war, two hundred and
// sixty-six metres, a hundred aircraft, thirty-three knots. She is drawn as San Francisco sent
// her back to the fleet in April 1944, her bridges widened and a fighter director's dish on her
// tripod, and as she fought from there to the strikes on Japan.
//
// Her hull, her island and every gun of hers were modelled in Blender off her plan and profile
// and the Navy's photographs of her at San Francisco that April (build/ships/essex.py,
// usn_cv.py), cut for the game by build/prepare-essex-hull.mjs, and are put together by
// carrier.js with her planking, her three lifts -- one forward and one abaft her island on her
// centreline, and the one at her deck's edge to port, which runs up and down the outside of her
// hull -- her hangar and her air group, and her deck evolution.
import * as D from './essexHull.data.js';
import { carrier } from './carrier.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = carrier({
  id: 'essex', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  lifts: [
    // No.1, forward on her centreline.
    { z: 88.70, hw: 6.95, hd: 7.70, ch: 0.6 },
    // No.2, at her deck's edge to port.
    { x: 17.95, z: 17.10, hw: 5.45, hd: 9.15, ch: 0.3 },
    // No.3, abaft her island: the one that works her launches.
    { z: -40.30, hw: 6.95, hd: 7.70, ch: 0.6 },
  ],
  hangar: { y: 8.05, top: 13.7, z: [-116, 107], hw: 9.9, open: true, gallery: false, under: 7.7 },
  citadel: { z: [-70, 74], deck: 3.6, top: 3.9, foot: -3.2 },
  // Her deck is rolled down at both ends by her own plating, and carried on under it to meet it.
  ends: { aft: 0, fwd: 0, lap: [0.2, 0.2] },
});

export const { LOA, BEAM, FD, HANGAR, FD_FWD, FD_AFT, SPOT, LIFTS, zAt, keelY, shellAt, fdY, LINES, MOUNT_SEATS, ISLAND, hangarSpots, stepDeck } = SHIP;
export const essexSurfaceY = SHIP.surfaceY;
export const buildEssex = () => SHIP.build();
export const essexParts = SHIP.parts;
