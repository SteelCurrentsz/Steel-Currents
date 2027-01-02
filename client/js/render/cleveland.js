// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// USS Cleveland, the name ship of the largest class of cruisers ever built, as she first went to war at the end
// of 1942: twelve 6-inch in four triples, twelve 5-inch in six twins, four twin Bofors and thirteen
// Oerlikons, a round bridge of the old sort, two funnels and her boats between them.
//
// Her hull, her upperworks and every gun of hers were modelled in Blender (build/ships/cleveland.py,
// usn_fine.py, usn_walls.py, usn_decks.py), cut for the game by build/prepare-cleveland-hull.mjs, and are
// put together by krissShip.js with her armour and her insides.
import * as D from './clevelandHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'cleveland', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  armour: { citadel: [-56, 60], deck: 3.2, foot: -2.4, inset: 0.5, barbette: 3.2 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const clevelandSurfaceY = SHIP.surfaceY;
export const buildCleveland = () => SHIP.build();
export const clevelandParts = SHIP.parts;
