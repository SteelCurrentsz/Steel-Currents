// Lorraine (Remodeled): final model, over the owner's pictures. A note for the files only; never shown in the game.
// DONOTREDO: the Lorraine is the game's own model (build/ships/). Leave her and this file as they are.
//
// FS Lorraine, rebuilt: nine 340 mm in three turrets, three domes of 138.6 mm down her
// middle, her tower in pale stages, mast and funnel in one abaft it, her catapult on the
// quarterdeck. Made in Blender by build/ships/lorraine.py and its lorraine_*.py, off the
// owner's pictures, cut by build/prepare-lorraine-hull.mjs.
import * as D from './lorraineHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'lorraine', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  // Her belt from abaft her after turret to forward of No.1, her armour deck over
  // it, and the barbettes of her three turrets.
  armour: { citadel: [-78, 68], deck: 4.6, foot: -3.8, inset: 0.7, barbette: 6.2 },
  holdBottom: true,
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const lorraineSurfaceY = SHIP.surfaceY;
export const buildLorraine = () => SHIP.build();
export const lorraineParts = SHIP.parts;
