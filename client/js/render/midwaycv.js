// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// USS Midway, CVB-41: the first of the big carriers, an armoured flight deck on a hull too broad
// for the Panama Canal. She is drawn as she was finished in September 1945, her eighteen single
// 5"/54s on tall barbettes along the shelves either side of her hangar.
//
// Her hull, her island and every gun of hers were modelled in Blender off the Navy's photographs
// of her in 1945 and 1946 (build/ships/midwaycv.py, usn_cv.py), cut for the game by
// build/prepare-midwaycv-hull.mjs, and are put together by carrier.js with her planking, her
// three lifts, her hangar and her air group, and her deck evolution. (midway.js is the battle.)
import * as D from './midwaycvHull.data.js';
import { carrier } from './carrier.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = carrier({
  id: 'midwaycv', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  lifts: [
    // Her forward lift, and her after one, which works her launches.
    { z: 98, hw: 8.0, hd: 8.0, ch: 0.6 },
    { z: -96, hw: 8.0, hd: 8.0, ch: 0.6 },
    // And her deck-edge lift, to port amidships.
    { x: 22.28, z: 8.1, hw: 4.92, hd: 8.55, ch: 0.3 },
  ],
  hangar: { y: 7.6, top: 12.9, z: [-118, 108.4], hw: 10.6, open: true, gallery: false, under: 7.3 },
  // Her deck is rolled down at both ends by her own plating, and carried on under it to meet it.
  ends: { aft: 0, fwd: 0, lap: [0.2, 0.2] },
  citadel: { z: [-95, 95], deck: 3.4, top: 3.8, foot: -3.6 },
});

export const { LOA, BEAM, FD, HANGAR, FD_FWD, FD_AFT, SPOT, LIFTS, zAt, keelY, shellAt, fdY, LINES, MOUNT_SEATS, ISLAND, hangarSpots, stepDeck } = SHIP;
export const midwaycvSurfaceY = SHIP.surfaceY;
export const buildMidwayCV = () => SHIP.build();
export const midwaycvParts = SHIP.parts;
