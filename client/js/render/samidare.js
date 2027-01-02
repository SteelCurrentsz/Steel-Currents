// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// IJN Samidare of the Shiratsuyu class: two 12.7 cm twins and two banks of four 61 cm tubes with a reload
// for each. Torpedoed off Palau in August 1944.
//
// Her hull, her upperworks and every gun of hers were modelled in Blender (build/ships/samidare.py,
// special.py, dd_fine.py), cut for the game by build/prepare-samidare-hull.mjs, and are put together by
// krissShip.js with her insides.
import * as D from './samidareHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'samidare', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  armour: { citadel: [-22, 20], deck: 1.1, foot: -2.2, inset: 0.3 },
  // Her deadwood thins under her where her bottom rises aft: her insides are held inside her plating.
  holdBottom: true,
  // Her racks and throwers are the model's own, where her datasheet stands them.
  gear: { model: true },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const samidareSurfaceY = SHIP.surfaceY;
export const buildSamidare = () => SHIP.build();
export const samidareParts = SHIP.parts;
export const samidareCharges = SHIP.charges;
