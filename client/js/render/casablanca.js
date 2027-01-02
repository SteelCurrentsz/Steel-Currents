// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs). DONOTREDO.
//
// USS Casablanca (CVE-55): the first of fifty sisters, a light hull with a hangar and a
// flight deck built on it, launched at Vancouver, Washington, in April 1943.
//
// Her hull, her island and her guns were modelled in Blender (build/cve/), cut for the
// game by build/prepare-casablanca-hull.mjs (see build/kriss-hull.mjs), and are put together by
// carrier.js with her runway, her lifts, her hangar and her air group, and her deck
// evolution.
import * as D from './casablancaHull.data.js';
import { carrier } from './carrier.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = carrier({
  id: 'casablanca', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  // Two lifts on her centreline, before her island and well aft. Her hangar's
  // deckhead is open under them, so they are seen going down into it.
  lifts: [
    { z: 31.0, hw: 5.2, hd: 6.4, ch: 0.3 },
    { z: -30.0, hw: 5.2, hd: 6.4, ch: 0.3 },
  ],
  hangar: { y: 5.5, under: 5.15, top: 12.0, z: [-55, 43], hw: 8.7, open: true, gallery: false },
  citadel: { z: [-40, 30], deck: 1.6, top: 1.9, foot: -3.6 },
});

export const { LOA, BEAM, FD, HANGAR, FD_FWD, FD_AFT, SPOT, LIFTS, zAt, keelY, shellAt, fdY, LINES, MOUNT_SEATS, ISLAND, hangarSpots, stepDeck } = SHIP;
export const casablancaSurfaceY = SHIP.surfaceY;
export const buildCasablanca = () => SHIP.build();
export const casablancaParts = SHIP.parts;
