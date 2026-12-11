// DONOTREDO: the Victory Ship is remade (Dec 2026 remake pass): her own model in the
// Satsuma's colours and look, the model's game traces and strays taken off,
// and checked (no holes, no misshapes, nothing extra; every mounting trains
// about its own seat). Leave her model and this file as they are.
//
// A Victory ship, drawn from the owner's model of one.
//
// The VC2 emergency cargo ship of 1944: the Liberty ship's successor, a
// hundred and thirty-nine metres, a geared turbine and fifteen and a half
// knots, armed by the Naval Armed Guard with a 5"/38 on her poop, a 3"/50 on
// her forecastle and four Oerlikons.
//
// Her hull, her house, her masts, booms and kingposts, her two guns and her
// four Oerlikons are the model -- "Victory Cargo" by kriss50 (https://skfb.ly/pt9CU), under
// Creative Commons Attribution 4.0 -- cut by build/prepare-victory-hull.mjs
// (see build/kriss-hull.mjs), and put together by krissShip.js with her
// insides and the splinter plating round her engine room.
import * as D from './victoryHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'victory', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  armour: { citadel: [-30, 10], deck: 4.0, foot: -2.0, inset: 0.4 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const victorySurfaceY = SHIP.surfaceY;
export const buildVictory = () => SHIP.build();
export const victoryParts = SHIP.parts;
