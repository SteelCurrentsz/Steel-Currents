// IJN Samidare, drawn from the owner's model of her.
//
// A Shiratsuyu: a hundred and eleven metres, two twin 12.7 cm gunhouses, and
// eight Long Lances in two quadruple banks on her centreline with a reload
// for every tube -- the first Japanese destroyers built to fire their
// torpedoes and fire them again.
//
// Her hull, her upperworks and her mountings are the model -- "Samidare
// destroyer" by everlasting17th (https://skfb.ly/6sIsW), under Creative
// Commons Attribution 4.0 -- cut by build/prepare-samidare-hull.mjs (see
// build/kriss-hull.mjs), and put together by krissShip.js with her depth
// charge gear, her armour and her insides.
import * as D from './samidareHull.data.js';
import { krissShip } from './krissShip.js';

const SHIP = krissShip({
  id: 'samidare', data: D,
  paints: { steel: 0x6e7175, steelDark: 0x4d5155, gun: 0x6e7175, gunDark: 0x3f4246, deckDark: 0x6b5242 },
  // Splinter plating round her machinery.
  armour: { citadel: [-20, 20], deck: 2.4, foot: -1.0, inset: 0.3 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const samidareSurfaceY = SHIP.surfaceY;
export const buildSamidare = () => SHIP.build();
export const samidareParts = SHIP.parts;
export const samidareCharges = SHIP.charges;
