// DONOTREDO: the North Carolina is remade (Dec 2026 remake pass): her own model in the
// Satsuma's colours and look, the model's game traces and strays taken off,
// and checked (no holes, no misshapes, nothing extra; every mounting trains
// about its own seat). Leave her model and this file as they are.
//
// USS North Carolina, drawn from the owner's model of her -- "USS North
// Carolina (War Thunder) Heavy Cavalry" by KojfDiscord, under Creative
// Commons Attribution 4.0 (see build/prepare-northcarolina-hull.mjs).
//
// The first of the American fast battleships: two hundred and twenty-two
// metres, nine 16-inch/45 in three triple turrets -- No.1 and No.2 forward,
// No.2 superfiring; No.3 aft -- twenty 5-inch/38 in ten twin mounts, five a
// side, a tower forward of two funnels, and twenty-eight knots. She is armed
// as she was in 1945: fifteen quadruple Bofors and twenty single Oerlikons,
// each the Alaska's, and eight twin Oerlikons, built.
//
// Local frame, as everywhere else: +Z is the bow, +Y is up, y = 0 is the
// waterline.
import * as D from './northcarolinaHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'northcarolina', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  // An all-or-nothing citadel from No.1 barbette to No.3: twelve inches of
  // belt down under her waterline, five and a half of armour deck over it,
  // and the barbettes of her turrets.
  armour: { citadel: [-66, 63], deck: 2.6, foot: -6.0, inset: 0.6, barbette: 5.5 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const northCarolinaSurfaceY = SHIP.surfaceY;
export const buildNorthCarolina = () => SHIP.build();
export const northCarolinaParts = SHIP.parts;
