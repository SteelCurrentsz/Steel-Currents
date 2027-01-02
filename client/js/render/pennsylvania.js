// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// USS Pennsylvania, for twenty years the flagship of the fleet, as she put to sea again in 1942 after Pearl Harbor:
// twelve 14-inch in four triples, ten 5-inch/51 in casemates under eight open 5-inch/25, four quadruple Bofors and
// eight Oerlikons, two tripods with their three-storeyed tops, one round funnel, a catapult on her third turret.
//
// Her hull, her upperworks and every gun of hers were modelled in Blender (build/ships/pennsylvania.py,
// usn_std.py, usn_walls.py, usn_decks.py), cut for the game by build/prepare-pennsylvania-hull.mjs, and are
// put together by krissShip.js with her armour and her insides.
import * as D from './pennsylvaniaHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'pennsylvania', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  armour: { citadel: [-60, 54], deck: 4.8, foot: -2.8, inset: 0.6, barbette: 4.65 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const pennsylvaniaSurfaceY = SHIP.surfaceY;
export const buildPennsylvania = () => SHIP.build();
export const pennsylvaniaParts = SHIP.parts;
