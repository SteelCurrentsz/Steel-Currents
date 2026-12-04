// G3, the battlecruiser the Washington Treaty cancelled, traced off the
// owner's reference model of her.
//
// Nine 16-inch in three triples, all forward of her machinery -- A and B
// forward, X abaft her tower -- eight twin 6-inch, and the light guns of a
// wartime refit.
//
// Every face of her is built afresh by build/prepare-g3-hull.mjs (see
// build/trace-ship.mjs) out of what was measured off the model -- "G3 Class
// Battlecruiser" by HMS Maid Nelson, whose licence lets the game look at it
// but not carry it -- and she is put together by krissShip.js with her armour
// and her insides, as any ship cut by build/kriss-hull.mjs is.
import * as D from './g3Hull.data.js';
import { krissShip } from './krissShip.js';

const SHIP = krissShip({
  id: 'g3', data: D,
  paints: { steel: 0x8a9099, steelDark: 0x585e66, gun: 0x8a9099, gunDark: 0x585e66, deckDark: 0x4a4038 },
  look: 'satsuma',
  // Her belt over her machinery and her magazines, from A's barbette to her
  // after 6-inch, her armour deck over it, and her barbettes.
  armour: { citadel: [-98, 82], deck: 5.0, foot: -3.4, inset: 0.5, barbette: 6.0 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const g3SurfaceY = SHIP.surfaceY;
export const buildG3 = () => SHIP.build();
export const g3Parts = SHIP.parts;
