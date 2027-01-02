// Hood (Remodeled): final model, over the owner's pictures. A note for the files only; never shown in the game.
// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// HMS Hood as she sailed in May 1941: eight 15-inch in four twins, seven twin 4-inch, three
// eight-barrelled pom-poms and five UP mountings. Her two submerged 21-inch tubes are in her
// bow, under the water.
//
// Her hull, her upperworks and every gun of hers were modelled in Blender for the game
// (build/ships/hood.py), cut for it by build/prepare-hood-hull.mjs, and are put together by
// krissShip.js with her armour and her insides.
import * as D from './hoodHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const HOOD = krissShip({
  id: 'hood', data: D,
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: false, lift: false,
  // Her rudder and shafts stand down where her bottom rises aft: her insides are held
  // inside her plating.
  holdBottom: true,
  // Her twelve-inch belt from Y's barbette to A's, her armour deck over it
  // and the barbettes of her four turrets.
  armour: { citadel: [-94, 81], deck: 3.2, foot: -2.6, inset: 0.6, barbette: 4.6 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = HOOD;
export const hoodSurfaceY = HOOD.surfaceY;
export const buildHood = () => HOOD.build();
/** Every piece of her and where it sits, for the tests. */
export const hoodParts = () => HOOD.parts();
