// DONOTREDO: the Akizuki is remade (Dec 2026 remake pass): her own model in the
// Satsuma's colours and look, the model's game traces and strays taken off,
// and checked (no holes, no misshapes, nothing extra; every mounting trains
// about its own seat). Leave her model and this file as they are.
//
// IJN Akizuki, drawn from the owner's model of her.
//
// The anti-aircraft destroyer: eight 10 cm/65 Type 98 in four twin turrets,
// the best high-angle gun Japan built, a single quadruple bank of Long
// Lances, and a hundred and thirty-four metres -- the largest destroyers of
// the Imperial Navy, built to screen its carriers.
//
// Her hull, her upperworks and her mountings are the model -- "IJN Akizuki" by KojfDiscord, under Creative Commons Attribution 4.0 -- cut
// by build/prepare-akizuki-hull.mjs (see build/kriss-hull.mjs), and put
// together by krissShip.js with her armour and her insides.
import * as D from './akizukiHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'akizuki', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  // Her depth charges are her model's own: nothing drawn over them.
  gear: { model: true },
  // A destroyer's: no belt, a splinter deck over her machinery.
  armour: { citadel: [-26, 24], deck: 3.0, foot: -1.0, inset: 0.3 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const akizukiSurfaceY = SHIP.surfaceY;
export const buildAkizuki = () => SHIP.build();
export const akizukiParts = SHIP.parts;
