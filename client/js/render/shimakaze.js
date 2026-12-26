// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// IJN Shimakaze, one ship of her class: forty knots, three 12.7 cm twins and fifteen 61 cm tubes in
// three banks of five, no reloads. She was sunk by aircraft in Ormoc Bay on 11 November 1944.
//
// Her hull, her upperworks and every gun of hers were modelled in Blender (build/ships/shimakaze.py,
// dd_fine.py), cut for the game by build/prepare-shimakaze-hull.mjs, and are put together by krissShip.js
// with her insides.
import * as D from './shimakazeHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'shimakaze', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  armour: { citadel: [-26, 24], deck: 1.4, foot: -2.6, inset: 0.3 },
  // Her deadwood thins under her where her bottom rises aft: her insides are held inside her plating.
  holdBottom: true,
  // Her racks and her Y-gun are the model's own, where her datasheet stands them.
  gear: { model: true },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const shimakazeSurfaceY = SHIP.surfaceY;
export const buildShimakaze = () => SHIP.build();
export const shimakazeParts = SHIP.parts;
export const shimakazeCharges = SHIP.charges;
