// N3, the 18-inch battleship the Washington Treaty kept off the slips, traced
// off the owner's reference model of her as she might have been refitted.
//
// Nine 18-inch in three triples, all forward of her machinery -- A and B
// forward, X abaft her tower -- six twin 5.25-inch, and Bofors and Oerlikons.
//
// Every face of her is built afresh by build/prepare-n3-hull.mjs (see
// build/trace-ship.mjs) out of what was measured off the model -- "N3 Class
// Battleship Refit" by HMS Maid Nelson, whose licence lets the game look at
// it but not carry it -- and she is put together by krissShip.js with her
// armour and her insides, as any ship cut by build/kriss-hull.mjs is.
import * as D from './n3Hull.data.js';
import { krissShip } from './krissShip.js';

const SHIP = krissShip({
  id: 'n3', data: D,
  paints: { steel: 0x8a9099, steelDark: 0x585e66, gun: 0x8a9099, gunDark: 0x585e66, deckDark: 0x4a4038 },
  look: 'satsuma',
  // Her belt over her machinery and her magazines, from A's barbette aft,
  // her armour deck over it, and her barbettes.
  armour: { citadel: [-100, 66], deck: 5.2, foot: -3.6, inset: 0.5, barbette: 6.6 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const n3SurfaceY = SHIP.surfaceY;
export const buildN3 = () => SHIP.build();
export const n3Parts = SHIP.parts;
