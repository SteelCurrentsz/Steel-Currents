// (Remodeled) Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// Arkhangelsk: HMS Royal Sovereign of 1916, lent to the Soviet Navy in May 1944 and handed back
// in 1949. Eight 15-inch in four twins, eight 6-inch in her battery, four twin 4-inch, two
// eight-barrelled pom-poms, two four-barrelled ones and eighteen Oerlikons, a tripod foremast and one tall funnel.
//
// She was modelled in Blender for the game (build/ships/arkhangelsk.py), her upperworks traced
// off the owner's pictures of the Royal Sovereign. She is cut for it
// by build/prepare-arkhangelsk-hull.mjs and put together by krissShip.js with her armour and her
// insides. The pom-poms and Oerlikons on the roofs of B and X ride round with them.
import * as D from './arkhangelskHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'arkhangelsk', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: false, lift: false,
  // Her belt from abaft Y's barbette to forward of A's, her armour deck over
  // it, and her barbettes.
  armour: { citadel: [-60, 56], deck: 3.0, foot: -3.6, inset: 0.8, barbette: 4.72 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const arkhangelskSurfaceY = SHIP.surfaceY;
export const buildArkhangelsk = () => SHIP.build();
export const arkhangelskParts = SHIP.parts;
