// DONOTREDO: the G3 is remade (Dec 2026 remake pass): her own model in the
// Satsuma's colours and look, the model's game traces and strays taken off,
// and checked (no holes, no misshapes, nothing extra; every mounting trains
// about its own seat). Leave her model and this file as they are.
//
// G3, the battlecruiser the Washington Treaty cancelled, cut from the
// owner's model of her.
//
// Nine 16-inch in three triples, all forward of her machinery -- A and B
// forward, X abaft her tower -- eight twin 6-inch, and the light guns of a
// wartime refit.
//
// She is cut from the model's own pieces by build/prepare-g3-hull.mjs --
// "G3 Class Battlecruiser" by HMS Maid Nelson, used with the owner's permission -- and put
// together by krissShip.js with her armour
// and her insides, as any ship cut by build/kriss-hull.mjs is.
import * as D from './g3Hull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'g3', data: D,
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  // Her belt over her machinery and her magazines, from A's barbette to her
  // after 6-inch, her armour deck over it, and her barbettes.
  armour: { citadel: [-98, 82], deck: 5.0, foot: -3.4, inset: 0.5, barbette: 6.0 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const g3SurfaceY = SHIP.surfaceY;
export const buildG3 = () => SHIP.build();
export const g3Parts = SHIP.parts;
