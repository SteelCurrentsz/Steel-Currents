// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// IJN Yūgumo, name ship of the last class of the Navy's fleet destroyers: six 12.7 cm in three twins,
// eight 61 cm tubes with a reload for each, and by 1944 her decks crowded with 25 mm. Sunk off Vella
// Lavella on 6 October 1943.
//
// Her hull, her upperworks and every gun of hers were modelled in Blender (build/ships/yugumo.py,
// dd_fine.py), cut for the game by build/prepare-yugumo-hull.mjs, and are put together by krissShip.js
// with her insides.
import * as D from './yugumoHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'yugumo', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  armour: { citadel: [-24, 22], deck: 1.2, foot: -2.4, inset: 0.3 },
  // Her deadwood thins under her where her bottom rises aft: her insides are held inside her plating.
  holdBottom: true,
  // Her racks and her Y-gun are the model's own, where her datasheet stands them.
  gear: { model: true },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const yugumoSurfaceY = SHIP.surfaceY;
export const buildYugumo = () => SHIP.build();
export const yugumoParts = SHIP.parts;
export const yugumoCharges = SHIP.charges;
