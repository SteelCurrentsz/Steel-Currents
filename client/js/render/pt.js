// DONOTREDO: the PT boat is remade (Dec 2026 remake pass): her own model in the
// Satsuma's colours and look, the model's game traces and strays taken off,
// and checked (no holes, no misshapes, nothing extra; every mounting trains
// about its own seat). Leave her model and this file as they are.
//
// An Elco 80-foot PT boat, cut from the owner's model of one.
//
// Twenty-four metres of plywood and mahogany on three Packards: four Mark 18
// tubes on her deck, two a side, a twin .50 in a tub either side of her
// cockpit and a 20 mm on her stern.
//
// She is cut from the model's own pieces by build/prepare-pt-hull.mjs --
// "Elco 80ft PT" by ThomasBeerens, used with the owner's permission -- and put
// together by krissShip.js, as any ship cut by build/kriss-hull.mjs is.
import * as D from './ptHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'pt', data: D,
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  // Wood: no armour anywhere in her.
  armour: { citadel: [-7, 5], deck: 1.0, foot: -0.6, inset: 0.15, barbette: 0 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const ptSurfaceY = SHIP.surfaceY;
export const buildPt = () => SHIP.build();
export const ptParts = SHIP.parts;
