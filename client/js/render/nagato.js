// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// IJN Nagato, the name ship of the first battleships in the world to carry sixteen-inch guns,
// as she fought in 1944 after her rebuilding of 1934-36: eight 41 cm in four twins, eighteen
// 14 cm in casemates, four twin 12.7 cm and ninety-eight 25 mm, one trunked funnel, her pagoda,
// her bulges and her lengthened stern. She was at Leyte Gulf, and she was the only Japanese
// battleship still afloat at the surrender.
//
// Her hull, her upperworks and every gun of hers were modelled in Blender off the US Navy's
// recognition plate of her of October 1942 and her published sizes, with photographs of 1941
// to 1946 to look at (build/ships/nagato.py), cut for the game by build/prepare-nagato-hull.mjs,
// and are put together by krissShip.js with her armour and her insides.
import * as D from './nagatoHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'nagato', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  // Her belt from abaft No.4's barbette to forward of No.1's, her armour deck
  // over it, and her barbettes.
  armour: { citadel: [-70, 72], deck: 2.6, foot: -3.6, inset: 0.8, barbette: 5.05 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const nagatoSurfaceY = SHIP.surfaceY;
export const buildNagato = () => SHIP.build();
export const nagatoParts = SHIP.parts;
