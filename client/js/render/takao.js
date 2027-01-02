// (Remodeled)
// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// IJN Takao as she was in 1944: ten 20.3 cm in five twins, four twin 12.7 cm in their cups, four
// quadruple banks of Long Lances behind the openings in her side, two catapults, and the bridge
// that had them call her a castle.
//
// Her hull and every gun of hers were modelled in Blender off drawings of her in 1944, her bridge, funnels,
// masts and superstructure traced off the owner's pictures of her (build/ships/takao.py, takao_up.py), cut for the game by
// build/prepare-takao-hull.mjs, and are put together by krissShip.js with her armour and her
// insides.
import * as D from './takaoHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'takao', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: false, lift: false,
  // Her belt over her machinery and her magazines, her armour deck over it, and her barbettes.
  armour: { citadel: [-62, 64], deck: 2.2, foot: -2.2, inset: 0.4, barbette: 2.8 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const takaoSurfaceY = SHIP.surfaceY;
export const buildTakao = () => SHIP.build();
export const takaoParts = SHIP.parts;
export const takaoGunPiece = SHIP.gunPiece;
