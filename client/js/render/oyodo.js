// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// IJN Ōyodo, built to lead the submarine fleet and made the Combined Fleet's flagship: six
// 15.5 cm in two triples before her bridge, eight 10 cm high-angle in four twins on their round
// shelves, six triple 25 mm, a hangar over the whole of her after part and one great catapult
// along her quarterdeck.
//
// Her hull, her upperworks and every gun of hers were modelled in Blender off photographs of
// her (build/ships/oyodo.py), cut for the game by build/prepare-oyodo-hull.mjs, and are put
// together by krissShip.js with her armour and her insides.
import * as D from './oyodoHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'oyodo', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  // Her belt over her machinery and her magazines, her armour deck over it, and her barbettes.
  armour: { citadel: [-40, 60], deck: 2.2, foot: -2.4, inset: 0.4, barbette: 4.2 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const oyodoSurfaceY = SHIP.surfaceY;
export const buildOyodo = () => SHIP.build();
export const oyodoParts = SHIP.parts;
