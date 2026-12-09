// DONOTREDO: the Yugumo is remade (Dec 2026 remake pass): her own model in the
// Satsuma's colours and look, the model's game traces and strays taken off,
// and checked (no holes, no misshapes, nothing extra; every mounting trains
// about its own seat). Leave her model and this file as they are.
//
// IJN Yūgumo, drawn from the owner's model of her.
//
// The last class of Japanese fleet destroyers: three 12.7 cm twins in
// high-angle D-type gunhouses, eight 61 cm tubes in two quadruple banks with
// a reload for each, and thirty-five knots. Sunk off Vella Lavella in
// October 1943.
//
// Her hull, her bridge, her funnels and masts, her twins, her banks of tubes
// and her 25 mm are the model -- "Japanese Destroyer Yūgumo" by kriss50
// (https://skfb.ly/ptTA7), under Creative Commons Attribution 4.0 -- cut by
// build/prepare-yugumo-hull.mjs (see build/kriss-hull.mjs), and put together
// by krissShip.js with her armour and her insides; her depth charge gear aft
// is the model's own.
import * as D from './yugumoHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'yugumo', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  // Splinter plating round her machinery.
  armour: { citadel: [-22, 22], deck: 2.5, foot: -1.0, inset: 0.3 },
  // Her depth charge stowage aft is the model's own, where her datasheet stands it.
  gear: { model: true },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const yugumoSurfaceY = SHIP.surfaceY;
export const buildYugumo = () => SHIP.build();
export const yugumoParts = SHIP.parts;
export const yugumoCharges = SHIP.charges;
