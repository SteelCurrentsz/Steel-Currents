// DONOTREDO: the Kurfürst is remade (Dec 2026 remake pass): her own model in the
// Satsuma's colours and look, the model's game traces and strays taken off,
// and checked (no holes, no misshapes, nothing extra; every mounting trains
// about its own seat). Leave her model and this file as they are.
//
// KMS Großer Kurfürst, drawn from the owner's model of her.
//
// The last and largest of the H-class studies, the H-41: twelve 42 cm in four
// triple turrets on two hundred and eighty-two metres, a battleship Germany
// drew and never laid down.
//
// Her hull, her upperworks and her mountings are the model -- "Grosser Kurfürst
// Battleship" by KojfDiscord, under Creative Commons Attribution 4.0 (none of its
// pictures used, nothing of the game it was made for left on her) -- cut by build/prepare-kurfurst-hull.mjs
// (see build/kriss-hull.mjs), and put together by krissShip.js with her
// armour and her insides.
import * as D from './kurfurstHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'kurfurst', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  // Her belt over her machinery and her magazines, her armour deck over it,
  // and her barbettes.
  armour: { citadel: [-82, 72], deck: 5.5, foot: -4.6, inset: 0.5, barbette: 6.4 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const kurfurstSurfaceY = SHIP.surfaceY;
export const buildKurfurst = () => SHIP.build();
export const kurfurstParts = SHIP.parts;
