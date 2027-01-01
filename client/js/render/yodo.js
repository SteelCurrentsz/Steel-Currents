// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// IJN Yodo, a big light cruiser Japan never built: four triple 15 cm turrets, two at either end
// of her, six twin 12.7 cm on shelves down her sides, four quadruple banks of Long Lances behind
// the openings in her side, a deck for her aeroplanes abaft her mainmast with a catapult at
// either side, twenty twin 40 mm and twenty single 25 mm.
//
// Her hull, her upperworks and every gun of hers were modelled in Blender as the last cruisers
// her navy did build would have grown, off the photographs of the Tone and the Suzuya
// (build/ships/yodo.py), cut for the game by build/prepare-yodo-hull.mjs, and are put together
// by krissShip.js with her armour and her insides.
import * as D from './yodoHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'yodo', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  // Her belt over her machinery and her magazines, her armour deck over it, and her barbettes.
  armour: { citadel: [-76, 68], deck: 2.6, foot: -2.6, inset: 0.4, barbette: 4.4 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const yodoSurfaceY = SHIP.surfaceY;
export const buildYodo = () => SHIP.build();
export const yodoParts = SHIP.parts;
