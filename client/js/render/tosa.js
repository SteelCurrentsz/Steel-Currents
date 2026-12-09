// DONOTREDO: the Tosa is remade (Dec 2026 remake pass): her own model in the
// Satsuma's colours and look, the model's game traces and strays taken off,
// and checked (no holes, no misshapes, nothing extra; every mounting trains
// about its own seat). Leave her model and this file as they are.
//
// IJN Tosa, drawn from the owner's model of her.
//
// The second Kaga: ten 41 cm in five twin turrets and twenty casemate 14 cm,
// launched in 1921 and sunk as a target under the Washington Treaty.
//
// Her hull, her upperworks and her mountings are the model -- "IJN Tosa Free Model (1920 Japanese Battleship)" by Mixmamo.studio,
// under Creative Commons Attribution 4.0 -- cut by build/prepare-tosa-hull.mjs
// (see build/kriss-hull.mjs), and put together by krissShip.js with her
// armour and her insides.
import * as D from './tosaHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'tosa', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  // Her belt over her machinery and her magazines, her armour deck over it,
  // and her barbettes.
  armour: { citadel: [-70, 58], deck: 4.4, foot: -3.0, inset: 0.5, barbette: 4.6 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const tosaSurfaceY = SHIP.surfaceY;
export const buildTosa = () => SHIP.build();
export const tosaParts = SHIP.parts;
