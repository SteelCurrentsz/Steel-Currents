// USS Nevada (BB-36), drawn from the owner's model of her.
//
// Ten 14-inch in two triples and two twins; rebuilt after Pearl Harbor with
// a new bridge, one funnel and eight twin 5-inch/38.
//
// Her hull, her upperworks and her mountings are the model -- "USS Nevada (War Thunder)" by KojfDiscord,
// under Creative Commons Attribution 4.0 -- cut by build/prepare-nevada-hull.mjs
// (see build/kriss-hull.mjs), and put together by krissShip.js with her
// armour and her insides.
import * as D from './nevadaHull.data.js';
import { krissShip } from './krissShip.js';

const SHIP = krissShip({
  id: 'nevada', data: D,
  paints: { steel: 0x7c858e, steelDark: 0x4d545c, gun: 0x7c858e, gunDark: 0x4d545c, deckDark: 0x3e4856 },
  // Her belt over her machinery and her magazines, her armour deck over it,
  // and her barbettes.
  armour: { citadel: [-58, 56], deck: 7.0, foot: -3.4, inset: 0.5, barbette: 5.2 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const nevadaSurfaceY = SHIP.surfaceY;
export const buildNevada = () => SHIP.build();
export const nevadaParts = SHIP.parts;
