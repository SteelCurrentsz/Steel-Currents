// DONOTREDO: the Alaska is remade (Dec 2026 remake pass): her own model in the
// Satsuma's colours and look, the model's game traces and strays taken off,
// and checked (no holes, no misshapes, nothing extra; every mounting trains
// about its own seat). Leave her model and this file as they are.
//
// USS Alaska, drawn from the owner's model of her.
//
// The first of the "large cruisers", CB-1: neither a battlecruiser nor a
// heavy cruiser, but a cruiser hull brought up to 246 metres and 34,000 tons
// to carry nine 12 in/50 in three triple turrets -- A and B forward, B
// superfiring; C aft -- under a single funnel, at thirty-three knots. Built to
// hunt the cruisers and raiders the Navy believed Japan was building, she
// found none: she screened the fast carriers off Iwo Jima and Okinawa in 1945
// and shot down Japanese aircraft instead.
//
// Her hull, her bridge, her funnel, her masts, her catapults, her boats and
// every gun of hers, as she was completed in 1944, are the model -- "USS
// Alaska" by kriss50 (https://skfb.ly/ptOqN), under Creative Commons
// Attribution 4.0 -- cut by build/prepare-alaska-hull.mjs (see
// build/kriss-hull.mjs) and put together by krissShip.js with her armour and
// her insides, in the Satsuma's colours and look.
import * as D from './alaskaHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'alaska', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  // Her belt over her magazines and her machinery, her armour deck over it,
  // and the barbettes of her turrets.
  armour: { citadel: [-74, 70], deck: 2.6, foot: -3.0, inset: 0.4, barbette: 3.8 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const alaskaSurfaceY = SHIP.surfaceY;
export const buildAlaska = () => SHIP.build();
export const alaskaParts = SHIP.parts;
