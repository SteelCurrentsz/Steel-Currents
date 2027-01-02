// Kongō (Remodeled): final model, over the owner's pictures. A note for the files only; never shown in the game.
// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// IJN Kongō, the last capital ship built for Japan abroad, as she was in December 1941 after her
// two rebuildings: eight 36 cm in four twins, fourteen 15.2 cm in casemates, four twin 12.7 cm and
// twelve twin 25 mm, two funnels, a tall tower bridge, and a catapult on the raised deck between her
// after turrets.
//
// Her hull, her upperworks and every gun of hers were modelled in Blender off photographs of her
// and pictures of detailed models of the class (build/ships/kongo.py, kongo_bridge.py), cut for
// the game by build/prepare-kongo-hull.mjs, and are put together by krissShip.js with her armour
// and her insides.
import * as D from './kongoHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'kongo', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  // Her belt from No.4's barbette to No.1's, her armour deck over it, and her barbettes.
  armour: { citadel: [-72, 66], deck: 2.6, foot: -3.2, inset: 0.6, barbette: 4.6 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const kongoSurfaceY = SHIP.surfaceY;
export const buildKongo = () => SHIP.build();
export const kongoParts = SHIP.parts;
