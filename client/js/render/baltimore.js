// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// USS Baltimore (CA-68), as she left Mare Island in October 1944. Nine 8-inch in three
// triples and twelve 5-inch/38 in six twins, twelve quadruple Bofors, six of them up on
// towers abreast her funnels, two catapults and a pair of cranes at her square stern.
//
// Her hull, her upperworks and every gun of hers were modelled in Blender off the Navy's
// own general plans of her and of her sister Saint Paul, and photographs of 1943 and 1944
// (build/ships/), cut for the game by build/prepare-baltimore-hull.mjs, and are put
// together by krissShip.js with her armour and her insides.
import * as D from './baltimoreHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'baltimore', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  // Her skeg stands down under her bottom where it rises aft: her insides are held inside her plating.
  holdBottom: true,
  // Her six-inch belt from No.3's barbette to No.1's, her armour deck over
  // it, and the barbettes of her turrets.
  armour: { citadel: [-60, 62], deck: 3.3, foot: -2.2, inset: 0.5, barbette: 3.4 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const baltimoreSurfaceY = SHIP.surfaceY;
export const buildBaltimore = () => SHIP.build();
/** Every piece of her and where it sits, for the tests. */
export const baltimoreParts = SHIP.parts;
