// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// Algérie, the best-protected treaty cruiser of any navy, as she steamed out of Toulon in
// 1941: eight 203 mm in four twins behind a 110 mm belt, twelve 100 mm in six, two triple
// banks of tubes under her gallery, one funnel under its hood and the tower that no French
// cruiser before her had.
//
// Her hull, her upperworks and every gun of hers were modelled in Blender off the US Navy's
// recognition plate of her of October 1942 and her published sizes, with photographs of 1935
// and 1941 to look at (build/ships/algerie.py), cut for the game by
// build/prepare-algerie-hull.mjs, and are put together by krissShip.js with her armour and
// her insides.
import * as D from './algerieHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'algerie', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  // Her belt over her machinery and her magazines, her armour deck over it, and her barbettes.
  armour: { citadel: [-43, 57], deck: 4.2, foot: -1.6, inset: 0.6, barbette: 2.9 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const algerieSurfaceY = SHIP.surfaceY;
export const buildAlgerie = () => SHIP.build();
export const algerieParts = SHIP.parts;
