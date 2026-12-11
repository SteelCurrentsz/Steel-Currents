// DONOTREDO: the Morosini is remade (Dec 2026 remake pass): her own model in the
// Satsuma's colours and look, the model's game traces and strays taken off,
// and checked (no holes, no misshapes, nothing extra; every mounting trains
// about its own seat). Leave her model and this file as they are.
//
// RN Francesco Morosini, drawn from the owner's model of her.
//
// A battleship on the lines of the Caracciolo class -- the four fast
// battleships laid down in 1914 and 1915 and never finished, the Morosini
// among them -- here completed as the owner asked: eight 457 mm in four twin
// turrets, A and B forward with B superfiring, X superfiring over Y aft;
// sixteen 135 mm in eight twins, four a side; thirty-two 90 mm in sixteen
// twins down her upper deck; and 37 mm Breda twins on her forecastle and her
// quarterdeck.
//
// Her hull, her superstructure, her funnels, her masts and her boats are the
// model -- "Italian Battleship Francesco Morosini" by 全斗焕
// (https://skfb.ly/osPxN), under Creative Commons Attribution 4.0 -- cut by
// build/prepare-morosini-hull.mjs (see build/kriss-hull.mjs) in the
// Satsuma's colours and put together by krissShip.js with her armour and her
// insides; every gun of hers is the model's own, each training about its own
// seat. Her catapult is the model's girder on her quarterdeck, worked by
// seaplaneFits.js.
import * as D from './morosiniHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'morosini', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  // 300 mm of belt from A's barbette to Y's, from her armour deck down two
  // and a half metres under her waterline, and the barbettes of her four
  // turrets down to it.
  armour: { citadel: [-62, 60], deck: 2.6, foot: -2.6, inset: 0.4, barbette: 4.6 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const DRAFT = 7.9;
export const morosiniSurfaceY = SHIP.surfaceY;
export const buildMorosini = () => SHIP.build();
export const morosiniParts = () => SHIP.parts();
export const SHIP_MOROSINI = SHIP;
