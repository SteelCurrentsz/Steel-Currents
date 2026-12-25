// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// IJN Furutaka, Hiraga's first heavy cruiser, as she was from her rebuilding of 1939 until Cape
// Esperance: six 20.3 cm in three twins, four 12 cm high-angle singles on the shelves in her
// sides, two quadruple banks of Long Lances, four twin 25 mm, and the catapult between her
// after director and her aircraft deck.
//
// Her hull, her upperworks and every gun of hers were modelled in Blender off the photograph of
// her on her trials of June 1939, the US Navy's plate of her class of 1943, one of her sister
// Kako from the air late in 1941 and her published sizes (build/ships/furutaka.py), cut for the
// game by build/prepare-furutaka-hull.mjs, and are put together by krissShip.js with her armour
// and her insides.
import * as D from './furutakaHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'furutaka', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  // Her belt over her machinery and her magazines, her armour deck over it, and her barbettes.
  armour: { citadel: [-59, 62], deck: 2.6, foot: -2.4, inset: 0.5, barbette: 2.8 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const furutakaSurfaceY = SHIP.surfaceY;
export const buildFurutaka = () => SHIP.build();
export const furutakaParts = SHIP.parts;
