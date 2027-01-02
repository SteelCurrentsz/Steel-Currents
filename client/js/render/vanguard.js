// Vanguard (Remodeled): final model, over the owner's pictures. A note for the files only; never shown in the game.
// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// HMS Vanguard as she was completed in 1946, the last battleship to be launched: eight 15-inch in the four
// twins the Courageous and the Glorious had carried, sixteen 5.25-inch in eight twins, ten six-barrelled
// Bofors, a twin that aims itself on the roof of B turret and eleven singles.
//
// Her hull, her upperworks and every gun of hers were modelled in Blender for the game
// (build/ships/vanguard.py, her upperworks traced off the owner's pictures in vanguard_up.py), cut for it by build/prepare-vanguard-hull.mjs, and are put
// together by krissShip.js with her armour and her insides.
import * as D from './vanguardHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'vanguard', data: D,
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: false, lift: false,
  // Her bottom is cut up abaft her deadwood, over her rudder and her shafts: her insides
  // are held inside her plating.
  holdBottom: true,
  // Her belt from abaft Y's barbette to forward of A's, her armour deck over it, and her barbettes.
  armour: { citadel: [-77, 62], deck: 3.8, foot: -4.0, inset: 0.6, barbette: 4.6 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const vanguardSurfaceY = SHIP.surfaceY;
export const buildVanguard = () => SHIP.build();
/** Every piece of her and where it sits, for the tests. */
export const vanguardParts = () => SHIP.parts();
