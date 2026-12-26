// DONOTREDO: the Z-57 is remade (Dec 2026 remake pass): her own model in the
// Satsuma's colours and look, the model's game traces and strays taken off,
// and checked (no holes, no misshapes, nothing extra; every mounting trains
// about its own seat). Leave her model and this file as they are.
//
// KMS Z-57, drawn from the owner's model of a Type 1944 destroyer.
//
// The Kriegsmarine's last destroyer design, never finished: four twin
// gunhouses, a quadruple bank of 53.3 cm tubes, 5.5 cm, 3.7 cm and 3 cm flak,
// and diesels for the Atlantic.
//
// Her hull, bridge, funnels, masts and deckhouses, her gunhouses, her bank of
// tubes and her flak are the model -- "German Destroyer Z-57" by 全斗焕
// (https://skfb.ly/o6KVM), under Creative Commons Attribution 4.0 -- cut by
// build/prepare-z57-hull.mjs (see build/kriss-hull.mjs) and put together by
// krissShip.js with her splinter plating and her insides.
import * as D from './z57Hull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'z57', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  armour: { citadel: [-26, 22], deck: 1.6, foot: -2.4, inset: 0.3 },
  // Her depth charge gear, where she has any, is the model's own.
  gear: { model: true },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const z57SurfaceY = SHIP.surfaceY;
export const buildZ57 = () => SHIP.build();
export const z57Parts = SHIP.parts;
export const z57Charges = SHIP.charges;
