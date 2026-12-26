// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// IJN Matsu, the first of the escort destroyers Japan built in a hurry in 1943 and 1944: a
// single 12.7 cm in a tall shield forward and an open twin aft, one shielded bank of four 61 cm
// tubes, four triples and thirteen singles of 25 mm, her horns for the surface and her ladder
// for the air.
//
// Her hull, her upperworks and every gun of hers were modelled in Blender off photographs of
// her sisters Take, Maki and Momo under way in the autumn of 1944 and of Sugi in dock, and her
// published sizes (build/ships/matsu.py), cut for the game by build/prepare-matsu-hull.mjs,
// and are put together by krissShip.js with her insides.
import * as D from './matsuHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'matsu', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  // Her bottom rises to a counter clear of the water: her insides are held inside her plating.
  holdBottom: true,
  // An escort destroyer's: no belt, a splinter deck over her machinery.
  armour: { citadel: [-19, 14], deck: 1.0, foot: -2.0, inset: 0.3 },
  // Her racks and her Y-gun are the model's own, where her datasheet stands them.
  gear: { model: true },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const matsuSurfaceY = SHIP.surfaceY;
export const buildMatsu = () => SHIP.build();
export const matsuParts = SHIP.parts;
export const matsuCharges = SHIP.charges;
