// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// USS Massachusetts, third of the South Dakotas, as she fought in the Pacific in 1945: nine 16-inch in
// three triples, twenty 5-inch in ten twins, twelve quadruple Bofors and fifty-two Oerlikons, one tall
// tower with her single funnel built into its back. She fought the Jean Bart at Casablanca.
//
// Her hull, her upperworks and every gun of hers were modelled in Blender (build/ships/massachusetts.py,
// usn_fine.py, usn_walls.py), cut for the game by build/prepare-massachusetts-hull.mjs, and are put
// together by krissShip.js with her armour and her insides.
import * as D from './massachusettsHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'massachusetts', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  armour: { citadel: [-58, 56], deck: 3.0, foot: -6.0, inset: 0.6, barbette: 5.6 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const massachusettsSurfaceY = SHIP.surfaceY;
export const buildMassachusetts = () => SHIP.build();
export const massachusettsParts = SHIP.parts;
