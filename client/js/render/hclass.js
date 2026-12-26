// DONOTREDO: the H-class is remade (Dec 2026 remake pass): her own model in the
// Satsuma's colours and look, the model's game traces and strays taken off,
// and checked (no holes, no misshapes, nothing extra; every mounting trains
// about its own seat). Leave her model and this file as they are.
//
// HMS H-Class (the Harvester), drawn from the owner's model of her.
//
// The last of the Royal Navy's interwar standard destroyers: four single
// 4.7-inch, two quadruple banks of 21-inch tubes, two quadruple 0.5-inch
// machine guns and thirty-six knots.
//
// Her hull, bridge, funnels, masts and deckhouses, her four 4.7-inch, her two
// banks and her machine guns are the model -- "HMS Harvester 1939" by kriss50
// (https://skfb.ly/ptKqU), under Creative Commons Attribution 4.0 -- cut by
// build/prepare-hclass-hull.mjs (see build/kriss-hull.mjs) and put together
// by krissShip.js with her splinter plating and her insides.
import * as D from './hclassHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'hclass', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  armour: { citadel: [-20, 18], deck: 1.4, foot: -2.2, inset: 0.3 },
  // Her depth charge gear, where she has any, is the model's own.
  gear: { model: true },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const hclassSurfaceY = SHIP.surfaceY;
export const buildHClass = () => SHIP.build();
export const hclassParts = SHIP.parts;
export const hclassCharges = SHIP.charges;
