// An Elco 80-foot PT boat, traced off the owner's reference model of one.
//
// Twenty-four metres of plywood and mahogany on three Packards: four Mark 18
// tubes on her deck, two a side, a twin .50 in a tub either side of her
// cockpit and a 20 mm on her stern.
//
// Every face of her is built afresh by build/prepare-pt-hull.mjs (see
// build/trace-ship.mjs) out of what was measured off the model -- "Elco 80ft
// PT" by ThomasBeerens, whose licence lets the game look at it but not carry
// it -- and she is put together by krissShip.js, as any ship cut by
// build/kriss-hull.mjs is.
import * as D from './ptHull.data.js';
import { krissShip } from './krissShip.js';

const SHIP = krissShip({
  id: 'pt', data: D,
  paints: { steel: 0x6f7a72, steelDark: 0x454d47, gun: 0x5c625e, gunDark: 0x33383a },
  look: 'satsuma',
  // Wood: no armour anywhere in her.
  armour: { citadel: [-7, 5], deck: 1.0, foot: -0.6, inset: 0.15, barbette: 0 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const ptSurfaceY = SHIP.surfaceY;
export const buildPt = () => SHIP.build();
export const ptParts = SHIP.parts;
