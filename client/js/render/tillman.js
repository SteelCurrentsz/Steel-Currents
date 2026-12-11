// DONOTREDO: the Tillman is remade (Dec 2026 remake pass): her own model in the
// Satsuma's colours and look, the model's strays taken off, and checked (no
// holes, no misshapes, nothing extra; every mounting trains about its own
// seat). Leave her model and this file as they are.
//
// USS Tillman Modernized, drawn from the owner's model of the super
// battleship Rhode Island.
//
// A super battleship on the lines of the Tillman designs, grown to 115,000
// tons and built: sixteen 24-inch guns in four quadruple turrets, A and B
// forward with B superfiring, X superfiring over Y aft; twenty 5-inch/54 in
// ten twins, five a side; twenty-one 40 mm Bofors quadruples and forty 20 mm
// Oerlikons; and two catapults on her quarterdeck with four Kingfishers.
//
// Her hull, her superstructure, her masts and every gun of hers are the model
// -- "US Super Battleship Rhodeisland" by 全斗焕 (https://skfb.ly/oHGQz), under
// Creative Commons Attribution 4.0 -- cut by build/prepare-tillman-hull.mjs
// (see build/kriss-hull.mjs) and put together by krissShip.js with her armour
// and her insides, in the Satsuma's colours and look. Her catapults are
// seaplaneFits.js's, where the model's stood.
import * as D from './tillmanHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'tillman', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  // Thirteen inches of belt over her citadel, 190 mm of armour deck behind
  // it, and the barbettes of her turrets.
  armour: { citadel: [-86, 89], deck: 3.4, foot: -5.0, inset: 0.6, barbette: 7.0 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const tillmanSurfaceY = SHIP.surfaceY;
export const buildTillman = () => SHIP.build();
export const tillmanParts = SHIP.parts;
