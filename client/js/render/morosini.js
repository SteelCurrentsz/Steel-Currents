// Morosini (Remodeled): final model, over the owner's pictures. A note for the files only; never shown in the game.
// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// RN Francesco Morosini, one of the four Caracciolos her navy laid down in 1914 and 1915 and never
// finished: here finished, and rebuilt as the Cavours and the Dorias were. Eight 457 mm in four
// twin turrets, sixteen 135 mm in eight twins, thirty-two 90 mm in sixteen twins down her sides
// and six 37 mm Breda twins.
//
// Her hull is drawn on what is published of the class, and her upperworks over the owner's pictures
// of her; all of her was modelled in Blender for the game
// (build/ships/morosini.py). She is cut for it by build/prepare-morosini-hull.mjs and put
// together by krissShip.js with her armour and her insides.
import * as D from './morosiniHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'morosini', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: false, lift: false,
  // 300 mm of belt from A's barbette to Y's, from her armour deck down two and a half metres
  // under her waterline, and the barbettes of her four turrets down to it.
  armour: { citadel: [-60, 62], deck: 2.6, foot: -2.6, inset: 0.4, barbette: 4.2 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const morosiniSurfaceY = SHIP.surfaceY;
export const buildMorosini = () => SHIP.build();
export const morosiniParts = () => SHIP.parts();
export const DRAFT = 9.2;
export const SHIP_MOROSINI = SHIP;
