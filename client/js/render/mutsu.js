// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// IJN Mutsu as she lay with the Combined Fleet in 1933, the year before her rebuilding: eight
// 41 cm in four twins, the first sixteen-inch guns on any battleship in the world but her sister's,
// twenty 14 cm in casemates, four twin 12.7 cm and two twin 40 mm; two funnels, the fore one bent
// back in a long S off her bridge, and the pagoda round the seven legs of her foremast.
//
// Her hull, her upperworks and every gun of hers were modelled in Blender off photographs of her
// and her sister and pictures of detailed models of them (build/ships/mutsu.py, mutsu_bridge.py,
// mutsu_works.py), cut for the game by build/prepare-mutsu-hull.mjs, and are put together by krissShip.js with her
// armour and her insides.
import * as D from './mutsuHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'mutsu', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  // Her 305 mm belt from No.4's barbette to No.1's, her armour deck over it, and her barbettes.
  armour: { citadel: [-74, 66], deck: 2.6, foot: -3.4, inset: 0.6, barbette: 5.05 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const mutsuSurfaceY = SHIP.surfaceY;
export const buildMutsu = () => SHIP.build();
export const mutsuParts = SHIP.parts;
export const mutsuGunPiece = SHIP.gunPiece;
