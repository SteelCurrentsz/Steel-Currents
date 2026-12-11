// DONOTREDO: the Yodo is remade (Dec 2026 remake pass): her own model in the
// Satsuma's colours and look, the model's game traces and strays taken off,
// and checked (no holes, no misshapes, nothing extra; every mounting trains
// about its own seat). Leave her model and this file as they are.
//
// IJN Yodo, drawn from the owner's model.
//
// A big light cruiser of the last Japanese design studies, here armed as the
// owner asked and as the model draws her: twelve 150 mm in four triple
// turrets -- two forward, No.2 superfiring, and two aft, No.3 superfiring
// over No.4 -- twelve 127 mm in six twin high-angle turrets, twenty twin
// 40 mm Type 5 and twenty single 25 mm Type 96; and her sixteen 610 mm tubes
// in four quadruple banks in her torpedo rooms aft.
//
// Her hull, her bridge, her funnels, her masts and her boats are the model --
// "Japanese Light Cruiser X-九头龙（Kuzuryu）" by 全斗焕 (https://skfb.ly/owptS),
// under Creative Commons Attribution 4.0 -- cut by build/prepare-yodo-hull.mjs
// (see build/kriss-hull.mjs) in the Satsuma's colours and put together by
// krissShip.js with her armour and her insides; every gun of hers is the
// model's own, each training about its own seat.
import * as D from './yodoHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'yodo', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  // A hundred millimetres and more of belt from No.1's barbette to No.4's,
  // from her armour deck down two metres and more under her waterline, and
  // the barbettes of her four turrets down to it.
  armour: { citadel: [-56, 64], deck: 2.3, foot: -2.2, inset: 0.4, barbette: 3.2 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const yodoSurfaceY = SHIP.surfaceY;
export const buildYodo = () => SHIP.build();
export const yodoParts = () => SHIP.parts();
export const SHIP_YODO = SHIP;
