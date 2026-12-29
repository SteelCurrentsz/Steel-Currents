// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// HMS Revenge as she was completed in 1916: eight 15-inch in four twin turrets, twelve 6-inch set back in steps
// along the sides of her forecastle with two more behind shields on the deck above, her three bridges stacked round
// one leg of her tripod, her one broad funnel and her boats on the deck abaft it.
//
// Her hull, her upperworks and every gun of hers were modelled in Blender (build/ships/revenge.py), cut
// for the game by build/prepare-revenge-hull.mjs, and are put together by krissShip.js with her armour
// and her insides.
import * as D from './revengeHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'revenge', data: D,
  holdBottom: true,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  armour: { citadel: [-64, 58], deck: 3.4, foot: -2.8, inset: 0.6, barbette: 4.9 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const revengeSurfaceY = SHIP.surfaceY;
export const buildRevenge = () => SHIP.build();
export const revengeParts = SHIP.parts;
