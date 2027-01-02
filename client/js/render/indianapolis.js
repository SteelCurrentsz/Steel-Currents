// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// USS Indianapolis, the Treaty cruiser that carried the bomb to Tinian, as she was in July 1945: nine 8-inch in
// three triples, eight single 5-inch/25s, six quadruple Bofors and nineteen twin Oerlikons, a tall bridge on a
// tripod, her hangar flush with her sides, a braced mainmast over her after funnel.
//
// Her hull, her upperworks and every gun of hers were modelled in Blender (build/ships/indianapolis.py,
// usn_fine.py, usn_walls.py, usn_decks.py), cut for the game by build/prepare-indianapolis-hull.mjs, and are
// put together by krissShip.js with her armour and her insides.
import * as D from './indianapolisHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'indianapolis', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  armour: { citadel: [-70, 62], deck: 3.0, foot: -2.0, inset: 0.4, barbette: 3.2 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const indianapolisSurfaceY = SHIP.surfaceY;
export const buildIndianapolis = () => SHIP.build();
export const indianapolisParts = SHIP.parts;
