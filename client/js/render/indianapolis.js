// DONOTREDO: the Indianapolis is remade (Dec 2026 remake pass): her own model in the
// Satsuma's colours and look, the model's game traces and strays taken off,
// and checked (no holes, no misshapes, nothing extra; every mounting trains
// about its own seat). Leave her model and this file as they are.
//
// USS Indianapolis, drawn from the owner's model of her.
//
// A Portland-class heavy cruiser, the last of the American Treaty cruisers to
// be laid down to ten thousand tons: a hundred and eighty-six metres, nine
// 8 in in three triple turrets -- A and B forward, B superfiring; C aft --
// two funnels between tripod masts, and thirty-two and a half knots. She was
// Spruance's flagship across the Central Pacific, carried the parts of the
// Hiroshima bomb to Tinian in July 1945, and was sunk by I-58 four days
// later.
//
// Her hull, her bridge, her funnels, her masts, her catapults, her boats and
// every gun of hers, as she was armed in 1945, are the model -- "USS
// Indianapolis" by kriss50 (https://skfb.ly/ptOpW), under Creative Commons
// Attribution 4.0 -- cut by build/prepare-indianapolis-hull.mjs (see
// build/kriss-hull.mjs) and put together by krissShip.js with her armour and
// her insides, in the Satsuma's colours and look. The eleven Oerlikons she
// carried that the model does not draw are copies of its own (`copy` in her
// datasheet).
import * as D from './indianapolisHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'indianapolis', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  // Her belt and her armour deck over her machinery and her magazines, and
  // the barbettes of her turrets.
  armour: { citadel: [-70, 62], deck: 3.0, foot: -2.0, inset: 0.4, barbette: 3.2 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const indianapolisSurfaceY = SHIP.surfaceY;
export const buildIndianapolis = () => SHIP.build();
export const indianapolisParts = SHIP.parts;
