// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// USS Evarts, DE-5, the first of the short-hulled destroyer escorts, as she was in August 1944.
//
// Her hull, her upperworks and every gun of hers were modelled in Blender off the Navy's photograph of
// her (build/ships/evarts.py), cut for the game by build/prepare-evarts-hull.mjs, and are put together
// by krissShip.js with her insides.
import * as D from './evartsHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'evarts', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  armour: { citadel: [-16, 14], deck: 1.2, foot: -1.6, inset: 0.3 },
  // Her deadwood thins under her where her bottom rises aft: her insides are held inside her plating.
  holdBottom: true,
  // Her racks and throwers are the model's own, where her datasheet stands them.
  gear: { model: true },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const evartsSurfaceY = SHIP.surfaceY;
export const buildEvarts = () => SHIP.build();
export const evartsParts = SHIP.parts;
export const evartsCharges = SHIP.charges;
