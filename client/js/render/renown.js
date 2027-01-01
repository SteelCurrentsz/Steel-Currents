// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// HMS Renown as she was in 1942, three years after she was rebuilt from her forecastle deck up:
// six 15-inch in three twins, A and B forward and Y aft, twenty 4.5-inch in ten low round
// houses, three eight-barrelled pom-poms, twenty Oerlikons and eight fixed 21-inch tubes behind
// doors in her side. Her hangars stand either side of her after funnel, her catapult lies across her.
//
// Her hull, her upperworks and every gun of hers were modelled in Blender for the game
// (build/ships/renown.py), cut for it by build/prepare-renown-hull.mjs, and are put
// together by krissShip.js with her armour and her insides.
import * as D from './renownHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'renown', data: D,
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  // Her bottom is cut up abaft her deadwood, over her rudder and her shafts: her insides
  // are held inside her plating.
  holdBottom: true,
  // Her belt from abaft Y's barbette to forward of A's, her armour deck over it, and her barbettes.
  armour: { citadel: [-84, 67], deck: 3.0, foot: -2.8, inset: 0.6, barbette: 4.5 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const renownSurfaceY = SHIP.surfaceY;
export const buildRenown = () => SHIP.build();
/** Every piece of her and where it sits, for the tests. */
export const renownParts = () => SHIP.parts();
