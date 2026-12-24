// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs). DONOTREDO.
//
// USS Bogue (CVE-9): a C3 merchant hull finished as an escort carrier at Seattle-Tacoma in
// 1942, whose aircraft and escorts sank more U-boats than any other carrier's.
//
// Her hull, her island and her guns were modelled in Blender (build/cve/), cut for the
// game by build/prepare-bogue-hull.mjs (see build/kriss-hull.mjs), and are put together by
// carrier.js with her runway, her lifts, her hangar and her air group, and her deck
// evolution.
import * as D from './bogueHull.data.js';
import { carrier } from './carrier.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = carrier({
  id: 'bogue', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  // Two lifts on her centreline, abreast her island and well aft. Her hangar's
  // deckhead is open under them, so they are seen going down into it.
  lifts: [
    { z: 30.0, hw: 5.2, hd: 6.4, ch: 0.3 },
    { z: -31.0, hw: 5.2, hd: 6.4, ch: 0.3 },
  ],
  hangar: { y: 6.4, under: 6.05, top: 13.5, z: [-57, 39], hw: 9.3, open: true, gallery: false },
  citadel: { z: [-36, 26], deck: 1.8, top: 2.1, foot: -4.4 },
});

export const { LOA, BEAM, FD, HANGAR, FD_FWD, FD_AFT, SPOT, LIFTS, zAt, keelY, shellAt, fdY, LINES, MOUNT_SEATS, ISLAND, hangarSpots, stepDeck } = SHIP;
export const bogueSurfaceY = SHIP.surfaceY;
export const buildBogue = () => SHIP.build();
export const bogueParts = SHIP.parts;
