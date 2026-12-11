// DONOTREDO: the Borgia is remade (Dec 2026 remake pass): her own model in the
// Satsuma's colours and look, the model's game traces and strays taken off,
// and checked (no holes, no misshapes, nothing extra; every mounting trains
// about its own seat). Leave her model and this file as they are.
//
// RN Cesare Borgia, drawn from the owner's model of her.
//
// A big Italian light cruiser of the last design studies, "Plan B": two
// hundred and twenty-nine metres, twelve 152 mm/55 in four triple turrets --
// A and B forward, B superfiring; X superfiring over Y aft -- twenty 75 mm
// dual-purpose guns down her sides, fourteen 37 mm Breda twins and two
// quadruple banks of 533 mm tubes.
//
// Her hull, her bridge, her funnels, her masts and her boats are the model --
// "Italian Light Cruiser Cesare Borgia(Plan B) -T10" by 全斗焕
// (https://skfb.ly/prA87), under Creative Commons Attribution 4.0 -- cut by
// build/prepare-borgia-hull.mjs (see build/kriss-hull.mjs) in the Satsuma's
// colours and put together by krissShip.js with her armour and her insides;
// every gun and bank of tubes of hers is the model's own, each training about
// its own seat.
import * as D from './borgiaHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'borgia', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  // A hundred millimetres of belt from A's barbette to Y's, from her armour
  // deck down two and a half metres under her waterline, and the barbettes of
  // her four turrets down to it.
  armour: { citadel: [-60, 54], deck: 2.4, foot: -2.5, inset: 0.4, barbette: 3.0 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const DRAFT = 6.6;
export const borgiaSurfaceY = SHIP.surfaceY;
export const buildBorgia = () => SHIP.build();
export const borgiaParts = () => SHIP.parts();
export const SHIP_BORGIA = SHIP;
