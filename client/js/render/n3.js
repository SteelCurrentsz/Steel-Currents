// DONOTREDO: the N3 is remade (Dec 2026 remake pass): her own model in the
// Satsuma's colours and look, the model's game traces and strays taken off,
// and checked (no holes, no misshapes, nothing extra; every mounting trains
// about its own seat). Leave her model and this file as they are.
//
// N3, the 18-inch battleship the Washington Treaty kept off the slips, cut
// from the owner's model of her as she might have been refitted.
//
// Nine 18-inch in three triples, all forward of her machinery -- A and B
// forward, X abaft her tower -- six twin 5.25-inch, and Bofors and Oerlikons.
//
// She is cut from the model's own pieces by build/prepare-n3-hull.mjs --
// "N3 Class Battleship Refit" by HMS Maid Nelson, used with the owner's permission -- and put
// together by krissShip.js with her armour
// and her insides, as any ship cut by build/kriss-hull.mjs is.
import * as D from './n3Hull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'n3', data: D,
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  // Her belt over her machinery and her magazines, from A's barbette aft,
  // her armour deck over it, and her barbettes.
  armour: { citadel: [-100, 66], deck: 5.2, foot: -3.6, inset: 0.5, barbette: 6.6 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const n3SurfaceY = SHIP.surfaceY;
export const buildN3 = () => SHIP.build();
export const n3Parts = SHIP.parts;
