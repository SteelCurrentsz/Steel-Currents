// Condé (Remodeled): final model, over the owner's pictures. A note for the files only; never shown in the game.
// DONOTREDO: the Condé is the game's own model (build/ships/). Leave her and this file as they are.
//
// The Condé: twelve 240 mm in three quadruple turrets, a slab-sided tower behind a closed
// bridge, two flat funnels thrown apart off one trunk, her boats in an open waist between
// two raised decks. Made in Blender by build/ships/conde.py and its conde_*.py, off the
// owner's pictures, cut by build/prepare-conde-hull.mjs.
import * as D from './condeHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'conde', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  // Her belt from abaft her after turret to forward of No.1, her armour deck over
  // it, and the barbettes of her three turrets.
  armour: { citadel: [-74, 68], deck: 3.6, foot: -2.8, inset: 0.6, barbette: 4.3 },
  holdBottom: true,
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const condeSurfaceY = SHIP.surfaceY;
export const buildConde = () => SHIP.build();
export const condeParts = SHIP.parts;
