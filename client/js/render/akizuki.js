// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// IJN Akizuki, the first of the carriers' anti-aircraft destroyers and the largest class of
// destroyer the Imperial Navy built: eight 10 cm in four twin gunhouses, one bank of four
// 61 cm tubes with its spares beside it. She is drawn as she was fitted out by the autumn
// of 1944, five triples and fourteen singles of 25 mm, her horns for the surface and her
// ladders for the air on her two masts.
//
// Her hull, her upperworks and every gun of hers were modelled in Blender off the US Navy's
// 1943 plate of her class, the photographs the US Navy and the Allies took of her sisters
// in 1945 and 1947 and her published sizes (build/ships/akizuki.py), cut for the game by
// build/prepare-akizuki-hull.mjs, and are put together by krissShip.js with her insides.
import * as D from './akizukiHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'akizuki', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  // A destroyer's: no belt, a splinter deck over her machinery.
  armour: { citadel: [-27, 26], deck: 1.2, foot: -2.6, inset: 0.3 },
  // Her racks and her Y-gun are the model's own, where her datasheet stands them.
  gear: { model: true },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const akizukiSurfaceY = SHIP.surfaceY;
export const buildAkizuki = () => SHIP.build();
export const akizukiParts = SHIP.parts;
export const akizukiCharges = SHIP.charges;
