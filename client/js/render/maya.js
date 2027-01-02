// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// (Remodeled)
// IJN Maya as she was in 1944, an anti-aircraft cruiser: eight 20.3 cm in four twins, six twin
// 12.7 cm, thirteen triple 25 mm, four quadruple banks of Long Lances behind the openings in her
// side, two catapults, and the tall bridge she was built with.
//
// Her hull, her bridge and every gun of hers were modelled in Blender: what she shares with the Takao
// off the owner's pictures of her sister, the rest off what is known of her (build/ships/maya.py,
// maya_up.py), cut for the game by
// build/prepare-maya-hull.mjs, and are put together by krissShip.js with her armour and her insides.
import * as D from './mayaHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'maya', data: D,
  // In the Satsuma's colours and her look (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: false, lift: false,
  // Her belt over her machinery and her magazines, her armour deck over it, and her barbettes.
  armour: { citadel: [-62, 64], deck: 2.2, foot: -2.2, inset: 0.4, barbette: 2.8 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const mayaSurfaceY = SHIP.surfaceY;
export const buildMaya = () => SHIP.build();
export const mayaParts = SHIP.parts;
export const mayaGunPiece = SHIP.gunPiece;
