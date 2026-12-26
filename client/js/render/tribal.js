// DONOTREDO: the Tribal is remade (Dec 2026 remake pass): her own model in the
// Satsuma's colours and look, the model's game traces and strays taken off,
// and checked (no holes, no misshapes, nothing extra; every mounting trains
// about its own seat). Leave her model and this file as they are.
//
// HMS Tribal, drawn from the owner's model of a Tribal-class destroyer of 1936.
//
// Built to out-gun the big foreign destroyers: eight 4.7-inch in four twin
// gunhouses, A and B forward, X and Y aft, a single bank of tubes amidships,
// and thirty-six knots.
//
// Her hull, bridge, funnels, masts and deckhouses, her four twins, her bank of
// tubes and her Oerlikons are the model -- "Tribal-class Destroyer (1936)" by
// kriss50 (https://skfb.ly/ptwqF), under Creative Commons Attribution 4.0 --
// cut by build/prepare-tribal-hull.mjs (see build/kriss-hull.mjs) and put
// together by krissShip.js with her splinter plating and her insides.
import * as D from './tribalHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'tribal', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  armour: { citadel: [-24, 20], deck: 1.4, foot: -2.4, inset: 0.3 },
  // Her depth charge gear, where she has any, is the model's own.
  gear: { model: true },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const tribalSurfaceY = SHIP.surfaceY;
export const buildTribal = () => SHIP.build();
export const tribalParts = SHIP.parts;
export const tribalCharges = SHIP.charges;
