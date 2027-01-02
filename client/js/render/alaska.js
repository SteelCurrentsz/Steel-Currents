// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// USS Alaska, CB-1, the first of the "large cruisers", as she ran with the fast carriers in 1945: nine 12-inch
// in three triples, twelve 5-inch in six twins, fourteen quadruple Bofors and thirty-four Oerlikons, a
// round-shouldered tower before one tall funnel, her catapults amidships between them.
//
// Her hull, her upperworks and every gun of hers were modelled in Blender (build/ships/alaska.py,
// usn_fine.py, usn_walls.py, usn_decks.py), cut for the game by build/prepare-alaska-hull.mjs, and are
// put together by krissShip.js with her armour and her insides.
import * as D from './alaskaHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'alaska', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  armour: { citadel: [-74, 70], deck: 2.6, foot: -3.0, inset: 0.4, barbette: 3.8 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const alaskaSurfaceY = SHIP.surfaceY;
export const buildAlaska = () => SHIP.build();
export const alaskaParts = SHIP.parts;
