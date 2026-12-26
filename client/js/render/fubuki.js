// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// IJN Fubuki, name ship of the Special Type: six 12.7 cm in three enclosed twins and nine 61 cm tubes on
// a hull of 1928. Sunk off Cape Esperance on 11 October 1942.
//
// Her hull, her upperworks and every gun of hers were modelled in Blender (build/ships/fubuki.py,
// special.py), cut for the game by build/prepare-fubuki-hull.mjs, and are put together by krissShip.js
// with her insides.
import * as D from './fubukiHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'fubuki', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  armour: { citadel: [-24, 20], deck: 1.2, foot: -2.0, inset: 0.3 },
  // Her deadwood thins under her where her bottom rises aft: her insides are held inside her plating.
  holdBottom: true,
  // Her racks are the model's own, where her datasheet stands them.
  gear: { model: true },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const fubukiSurfaceY = SHIP.surfaceY;
export const buildFubuki = () => SHIP.build();
export const fubukiParts = SHIP.parts;
export const fubukiCharges = SHIP.charges;
