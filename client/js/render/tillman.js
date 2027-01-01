// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// USS Tillman, modernized: the battleship of Senator Tillman's question as 1945 would have answered it, sixteen
// 24-inch in four quadruple turrets on three hundred metres of hull, under the Iowas' own bridge and towers.
//
// Her hull, her upperworks and every gun of hers were modelled in Blender (build/ships/tillman.py,
// superbb.py, usn_fine.py, usn_walls.py), cut for the game by build/prepare-tillman-hull.mjs, and are put
// together by krissShip.js with her armour and her insides.
import * as D from './tillmanHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'tillman', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  armour: { citadel: [-88, 92], deck: 3.6, foot: -8.5, inset: 0.8, barbette: 6.6 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const tillmanSurfaceY = SHIP.surfaceY;
export const buildTillman = () => SHIP.build();
export const tillmanParts = SHIP.parts;
