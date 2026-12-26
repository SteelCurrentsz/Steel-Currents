// DONOTREDO: the Ajax is remade (Dec 2026 remake pass): her own model in the
// Satsuma's colours and look, the model's strays taken off, and checked (no
// holes, no misshapes, nothing extra; every mounting trains about its own
// seat). Leave her model and this file as they are.
//
// HMS Ajax, drawn from the owner's model of her.
//
// A Leander-class light cruiser of 1935: a hundred and sixty-nine metres,
// eight 6 in in four twin turrets -- A and B forward, B superfiring; X
// superfiring over Y aft -- one great trunked funnel, and thirty-two and a
// half knots. With the Exeter and the Achilles she ran the Admiral Graf Spee
// into Montevideo off the River Plate in December 1939, and she went on to
// Matapan, Crete, the Malta convoys and the Normandy beaches.
//
// Her hull, her upperworks and every gun of hers are the model -- "HMS Ajax"
// by kriss50 (https://skfb.ly/ptKuX), under Creative Commons Attribution 4.0
// -- cut by build/prepare-ajax-hull.mjs (see build/kriss-hull.mjs), and put
// together by krissShip.js with her armour and her insides.
import * as D from './ajaxHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'ajax', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  // Armoured against destroyers and no more: three inches of belt from her
  // after magazines to her forward ones, an inch of deck over it at the top
  // of the belt, a metre and a half of it under her waterline.
  armour: { citadel: [-55, 52], deck: 2.6, foot: -1.5, inset: 0.4, barbette: 3.0 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const DRAFT = 5.8;
export const ajaxSurfaceY = SHIP.surfaceY;
export const buildAjax = () => SHIP.build();
export const ajaxParts = () => SHIP.parts();
export const SHIP_AJAX = SHIP;
