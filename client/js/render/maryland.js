// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// USS Maryland, the first American battleship with sixteen-inch guns, as she fought from Tarawa to the Surigao
// Strait: eight 16-inch in four twins, eight 5-inch/51s in casemates under eight open 5-inch/25s, eight
// quadruple Bofors and thirty-four Oerlikons, a basket mast up through her bridge, two round funnels.
//
// Her hull, her upperworks and every gun of hers were modelled in Blender (build/ships/maryland.py,
// usn_std.py, usn_walls.py, usn_decks.py), cut for the game by build/prepare-maryland-hull.mjs, and are
// put together by krissShip.js with her armour and her insides.
import * as D from './marylandHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'maryland', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  armour: { citadel: [-62, 52], deck: 4.8, foot: -2.8, inset: 0.6, barbette: 4.8 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const marylandSurfaceY = SHIP.surfaceY;
export const buildMaryland = () => SHIP.build();
export const marylandParts = SHIP.parts;
