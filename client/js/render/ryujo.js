// IJN Ryujo, drawn from the owner's model of her.
//
// A treaty light carrier with two hangars on a cruiser's hull, flush-decked,
// her bridge under the fore end of her flight deck: sunk at the Eastern
// Solomons in August 1942.
//
// Her hull and her guns are the model -- "CVL IJN Ryujo (War Thunder)" by
// KojfDiscord, under Creative Commons Attribution 4.0 -- cut by
// build/prepare-ryujo-hull.mjs (see build/kriss-hull.mjs), and put together
// by carrier.js with her runway, her lifts, her hangar and her air group, and
// her deck evolution.
import * as D from './ryujoHull.data.js';
import { carrier } from './carrier.js';

const SHIP = carrier({
  id: 'ryujo', data: D,
  paints: { steel: 0x6f7377, steelDark: 0x4e5256, deckSteel: 0x5a5148 },
  lifts: [
    // Her two lifts on her centreline: the forward one, and the after one,
    // which works her launches.
    { z: 36, hw: 5.6, hd: 6.0, ch: 0.5 },
    { z: -50, hw: 5.0, hd: 5.4, ch: 0.5 },
  ],
  hangar: { y: 9.4, z: [-80, 60], hw: 8.5 },
  citadel: { z: [-55, 50], deck: 2.6, top: 3.0, foot: -2.6 },
});

export const { LOA, BEAM, FD, HANGAR, FD_FWD, FD_AFT, SPOT, LIFTS, zAt, keelY, shellAt, fdY, LINES, MOUNT_SEATS, ISLAND, hangarSpots, stepDeck } = SHIP;
export const ryujoSurfaceY = SHIP.surfaceY;
export const buildRyujo = () => SHIP.build();
export const ryujoParts = SHIP.parts;
