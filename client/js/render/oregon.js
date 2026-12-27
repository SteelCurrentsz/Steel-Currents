// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// USS Oregon, the Tillman's faster sister as she would have steamed in the nineteen-fifties: ten 18-inch in five
// twin turrets, the Iowas' bridge and towers, a lattice mast over her fore funnel and a tripod behind her second.
//
// Her hull, her upperworks and every gun of hers were modelled in Blender (build/ships/oregon.py,
// superbb.py, usn_fine.py, usn_walls.py), cut for the game by build/prepare-oregon-hull.mjs, and are put
// together by krissShip.js with her armour and her insides.
import * as D from './oregonHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'oregon', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  armour: { citadel: [-98, 94], deck: 4.7, foot: -7.4, inset: 0.8, barbette: 5.9 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const oregonSurfaceY = SHIP.surfaceY;
export const buildOregon = () => SHIP.build();
export const oregonParts = SHIP.parts;
