// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// USS Brooklyn, the name ship of the American six-inch cruisers, as she was in 1945: fifteen 6-inch in five
// triples, eight single 5-inch/25s, four quadruple Bofors and eighteen Oerlikons, a wedge-fronted bridge under
// a flat open one, two raked funnels with her searchlights' tower between them.
//
// Her hull, her upperworks and every gun of hers were modelled in Blender (build/ships/brooklyn.py,
// usn_fine.py, usn_walls.py, usn_decks.py), cut for the game by build/prepare-brooklyn-hull.mjs, and are
// put together by krissShip.js with her armour and her insides.
import * as D from './brooklynHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'brooklyn', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  armour: { citadel: [-56, 60], deck: 3.0, foot: -2.0, inset: 0.4, barbette: 3.2 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const brooklynSurfaceY = SHIP.surfaceY;
export const buildBrooklyn = () => SHIP.build();
export const brooklynParts = SHIP.parts;
