// DONOTREDO: the Liberty is remade (Dec 2026 remake pass): her own model in the
// Satsuma's colours and look, the model's strays taken off, and checked (no
// holes, no misshapes, nothing extra; every mounting trains about its own
// seat). Leave her model and this file as they are.
//
// A Liberty ship, drawn from the owner's model of one -- "Liberty ship" by
// AlanTinka, under Creative Commons Attribution 4.0 (see
// build/prepare-liberty-hull.mjs): ten thousand tons of cargo at eleven
// knots, built by the thousand, in a wartime grey. Her two 4-inch/50, bow and
// stern, are the model's; her eight Oerlikons the owner's own (the King
// George V's), six in the model's tubs and two on her forecastle platform.
//
// Local frame, as everywhere else: +Z is the bow, +Y is up, y = 0 is the
// waterline.
import * as D from './libertyHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'liberty', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  // No armour to speak of: her plating, and a splinter deck over her engine
  // room amidships.
  armour: { citadel: [-12, 12], deck: 3.0, foot: -2.0, inset: 0.3 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const libertySurfaceY = SHIP.surfaceY;
export const buildLiberty = () => SHIP.build();
export const libertyParts = SHIP.parts;
