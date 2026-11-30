// USS Cleveland, drawn from the owner's model of her.
//
// The largest class of cruisers ever built: twelve 6-inch in four triple
// turrets, twelve 5-inch in six twin mounts, two funnels and two catapults on
// her quarterdeck either side of the crane.
//
// Her hull, her upperworks and her mountings are the model -- "USS Cleveland
// (CL-55)" by bsterling (https://skfb.ly/oouFu), under Creative Commons
// Attribution 4.0 -- cut by build/prepare-cleveland-hull.mjs (see
// build/kriss-hull.mjs), and put together by krissShip.js with her armour and
// her insides. Her Kingfishers go off the model's own catapults (see
// seaplaneFits.js).
import * as D from './clevelandHull.data.js';
import { krissShip } from './krissShip.js';

const SHIP = krissShip({
  id: 'cleveland', data: D,
  paints: { steel: 0x7c858e, steelDark: 0x4d545c, gun: 0x7c858e, gunDark: 0x4d545c, deckDark: 0x3e4856 },
  // Her belt over her machinery and her magazines, her armour deck over it,
  // and her barbettes.
  armour: { citadel: [-60, 64], deck: 5.8, foot: -2.8, inset: 0.5, barbette: 3.8 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const clevelandSurfaceY = SHIP.surfaceY;
export const buildCleveland = () => SHIP.build();
export const clevelandParts = SHIP.parts;
