// DONOTREDO: the Dunkerque is remade (Dec 2026 remake pass): her own model in the
// Satsuma's colours and look, the model's game traces and strays taken off,
// and checked (no holes, no misshapes, nothing extra; every mounting trains
// about its own seat). Leave her model and this file as they are.
//
// FS Dunkerque, drawn from the owner's model of her.
//
// The fast battleship of 1935: two hundred and fifteen metres, eight 330 mm
// in two quadruple turrets both forward, sixteen 130 mm dual-purpose in three
// quadruple turrets aft and two twins amidships, and thirty knots.
//
// Her hull, her tower, her funnel and her hangar, her turrets and her light
// guns are the model -- "French Battleship Dunkerque" by kriss50
// (https://skfb.ly/ptKrU), under Creative Commons Attribution 4.0 -- cut by
// build/prepare-dunkerque-hull.mjs (see build/kriss-hull.mjs), and put
// together by krissShip.js with her armour and her insides.
import * as D from './dunkerqueHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'dunkerque', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  // Her inclined belt over her machinery and her magazines, from abaft her
  // after 130 mm to forward of No.1, her armour deck over it, and the
  // barbettes of her two turrets.
  armour: { citadel: [-62, 64], deck: 5.6, foot: -3.6, inset: 0.6, barbette: 6.0 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const dunkerqueSurfaceY = SHIP.surfaceY;
export const buildDunkerque = () => SHIP.build();
export const dunkerqueParts = SHIP.parts;
