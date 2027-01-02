// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// USS New Mexico, the first battleship driven by electric motors, as she was in 1942 with the tower bridge of her
// rebuilding: twelve 14-inch/50 in four long triples, twelve 5-inch/51 in and over her casemates, eight open
// 5-inch/25, twelve Oerlikons, one funnel with her lamps about it, her cranes and boats abaft it.
//
// Her hull, her upperworks and every gun of hers were modelled in Blender (build/ships/newmexico.py,
// usn_std.py, usn_walls.py, usn_decks.py), cut for the game by build/prepare-newmexico-hull.mjs, and are
// put together by krissShip.js with her armour and her insides.
import * as D from './newmexicoHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'newmexico', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  armour: { citadel: [-60, 54], deck: 4.8, foot: -2.8, inset: 0.6, barbette: 4.75 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const newmexicoSurfaceY = SHIP.surfaceY;
export const buildNewMexico = () => SHIP.build();
export const newmexicoParts = SHIP.parts;
