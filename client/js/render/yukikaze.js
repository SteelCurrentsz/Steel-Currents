// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// IJN Yukikaze, the lucky ship: the only one of nineteen Kagerō and Yūgumo class destroyers
// that were in it from the first day to see the war out. She is drawn as she came through
// 1945: two 12.7 cm twins, two shielded banks of four 61 cm tubes with their spares beside
// them, five triples and fourteen singles of 25 mm, and her sets for the surface and the air.
//
// Her hull, her upperworks and every gun of hers were modelled in Blender off the US Army's
// photographs of her at her berth in 1947, the navy's own of her sister in dry dock in 1942
// and her published sizes (build/ships/yukikaze.py), cut for the game by
// build/prepare-yukikaze2-hull.mjs, and are put together by krissShip.js with her insides.
// (yukikazeHull.js, the owner's older sculpt, stays for the twin the Satsuma borrows.)
import * as D from './yukikaze2Hull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'yukikaze', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  // Her deadwood thins under her where her bottom rises aft: her insides are held inside her plating.
  holdBottom: true,
  // A destroyer's: no belt, a splinter deck over her machinery.
  armour: { citadel: [-24, 22], deck: 1.2, foot: -2.4, inset: 0.3 },
  // Her racks and her Y-gun are the model's own, where her datasheet stands them.
  gear: { model: true },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const yukikazeSurfaceY = SHIP.surfaceY;
export const buildYukikaze = () => SHIP.build();
export const yukikazeParts = SHIP.parts;
export const yukikazeCharges = SHIP.charges;
