// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// USS Des Moines, the last and fastest-firing of the American gun cruisers, as completed in 1948: nine
// rapid-fire 8-inch in three triples, twelve 5-inch in six twins, twenty 3-inch in ten twins and eight
// Oerlikons, two glazed bridge decks, two tall director towers and one broad funnel.
//
// Her hull, her upperworks and every gun of hers were modelled in Blender (build/ships/desmoines.py,
// usn_late.py, usn_walls.py, usn_decks.py), cut for the game by build/prepare-desmoines-hull.mjs, and are
// put together by krissShip.js with her armour and her insides.
import * as D from './desmoinesHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'desmoines', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  armour: { citadel: [-64, 66], deck: 3.4, foot: -2.0, inset: 0.4, barbette: 3.6 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const desMoinesSurfaceY = SHIP.surfaceY;
export const buildDesMoines = () => SHIP.build();
export const desMoinesParts = SHIP.parts;
