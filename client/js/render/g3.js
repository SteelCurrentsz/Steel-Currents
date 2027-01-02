// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// (Remodeled 2 Jan 2027.) The G3, the battlecruiser the Admiralty ordered in October 1921 and gave up at Washington, as she
// would have looked in 1944: nine 16-inch in three triples, A and B forward and X abaft her tower,
// sixteen 6-inch in eight twins, six 4.7-inch, nine eight-barrelled pom-poms and forty-nine
// Oerlikons. Her two 24.5-inch tubes are in her bow, under the water.
//
// Her hull, her upperworks and every gun of hers were modelled in Blender for the game
// (build/ships/g3.py; her upperworks traced off the owner's pictures in g3_up.py), cut for it by build/prepare-g3-hull.mjs, and are put
// together by krissShip.js with her armour and her insides.
import * as D from './g3Hull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'g3', data: D,
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: false, lift: false,
  // Her rudder and shafts stand down where her bottom rises aft: her insides are held
  // inside her plating.
  holdBottom: true,
  // Her citadel from A's barbette to her after 6-inch, her armour deck
  // over it and the barbettes of her three turrets.
  armour: { citadel: [-91.6, 66.6], deck: 3.3, foot: -1.6, inset: 0.6, barbette: 5.8 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const g3SurfaceY = SHIP.surfaceY;
export const buildG3 = () => SHIP.build();
/** Every piece of her and where it sits, for the tests. */
export const g3Parts = () => SHIP.parts();
