// Warspite (Remodeled): final model, over the owner's pictures. A note for the files only; never shown in the game.
// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// HMS Warspite as she was in 1943, rebuilt from the keel up six years before: eight 15-inch in four
// twins, A and B forward and X and Y aft, eight 6-inch in round shields where her side steps out,
// four twin 4-inch high-angle mountings, four eight-barrelled pom-poms and sixteen Oerlikons. Her hangar stands
// abaft her one funnel with her boats on its roof, her catapult lies across the well behind it.
//
// Her hull, her upperworks and every gun of hers were modelled in Blender for the game
// (build/ships/warspite.py, warspite_up.py), cut for it by build/prepare-warspite-hull.mjs, and are put
// together by krissShip.js with her armour and her insides.
import * as D from './warspiteHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'warspite', data: D,
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: false, lift: false,
  // Her bottom is cut up abaft her deadwood, over her rudders and her shafts: her insides
  // are held inside her plating.
  holdBottom: true,
  // Her belt from abaft Y's barbette to forward of A's, her armour deck over it, and her barbettes.
  armour: { citadel: [-66, 58], deck: 3.4, foot: -3.2, inset: 0.6, barbette: 4.6 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const warspiteSurfaceY = SHIP.surfaceY;
export const buildWarspite = () => SHIP.build();
/** Every piece of her and where it sits, for the tests. */
export const warspiteParts = () => SHIP.parts();
