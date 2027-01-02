// Dunkerque (Remodeled): final model, over the owner's pictures. A note for the files only; never shown in the game.
// DONOTREDO: the Dunkerque is the game's own model (build/ships/). Leave her and this file as they are.
//
// FS Dunkerque, the fast battleship of 1935: two quadruple 330 mm turrets, both
// forward, sixteen 130 mm aft and amidships, her square tower with three
// directors one over another, and her hangar and catapult on the quarterdeck.
// Made in Blender by build/ships/dunkerque.py and its dunkerque_*.py, cut by
// build/prepare-dunkerque-hull.mjs.
import * as D from './dunkerqueHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'dunkerque', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  // Her inclined belt from abaft her after 130 mm to forward of No.1, her
  // armour deck over it, and the barbettes of her two turrets.
  armour: { citadel: [-62, 62], deck: 5.2, foot: -3.6, inset: 0.6, barbette: 6.0 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const dunkerqueSurfaceY = SHIP.surfaceY;
export const buildDunkerque = () => SHIP.build();
export const dunkerqueParts = SHIP.parts;
