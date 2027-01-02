// Richelieu (Remodeled): final model, over the owner's pictures. A note for the files only; never shown in the game.
// DONOTREDO: the Richelieu is the game's own model (build/ships/). Leave her and this file as they are.
//
// FS Richelieu, the French answer to the Littorios: two quadruple 380 mm
// turrets, both forward, three triple 152 mm aft, and her funnel and mainmast
// in one, the mack, raked aft over her after superstructure. As she came out
// of New York in 1943. Made in Blender by build/ships/richelieu.py and its
// richelieu_*.py, cut by build/prepare-richelieu-hull.mjs.
import * as D from './richelieuHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'richelieu', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  // Her belt from abaft her after 152 mm to forward of I, her armour deck
  // over it, and her barbettes.
  armour: { citadel: [-78, 62], deck: 5.6, foot: -3.8, inset: 0.6, barbette: 6.4 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const richelieuSurfaceY = SHIP.surfaceY;
export const buildRichelieu = () => SHIP.build();
export const richelieuParts = SHIP.parts;
