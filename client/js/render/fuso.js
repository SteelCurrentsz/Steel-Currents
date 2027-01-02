// Fuso (Remodeled): final model, over the owner's pictures. A note for the files only; never shown in the game.
// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// IJN Fusō, the first battleship Japan drew for herself, as she was in 1944 after her two
// rebuildings: twelve 36 cm in six twins, No.3 facing forward over the foot of her tower,
// fourteen 15.2 cm in casemates, four twin 12.7 cm and ninety-five 25 mm, one funnel, a
// catapult on her quarter, and the tallest pagoda any ship had. She went down in the Surigao
// Strait on 25 October 1944.
//
// Her hull, her upperworks and every gun of hers were modelled in Blender off the US Navy's
// recognition plate of her class, its intelligence drawing of 1938 and her published sizes,
// with photographs of 1933 and 1938 to look at (build/ships/fuso.py), cut for the game by
// build/prepare-fuso-hull.mjs, and are put together by krissShip.js with her armour and her
// insides. The pairs on the roofs of her inner turrets ride round with them.
import * as D from './fusoHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'fuso', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  // Her belt from No.6's barbette to No.1's, her armour deck over it, and her barbettes.
  armour: { citadel: [-73, 63], deck: 2.4, foot: -3.6, inset: 0.8, barbette: 4.62 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const fusoSurfaceY = SHIP.surfaceY;
export const buildFuso = () => SHIP.build();
export const fusoParts = SHIP.parts;
