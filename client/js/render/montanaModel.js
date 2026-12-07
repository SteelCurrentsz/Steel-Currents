// USS Montana (BB-67), drawn from the Iowa's model made over to the
// Montana class's size: 280.8 m over all and 36.9 m in the beam, against the
// Iowa's 270.4 m and 33 m.
//
// Her hull, her upperworks and her mountings are the model the Iowa is drawn
// from -- "USS Missouri (World of Warships)" by KojfDiscord, under Creative
// Commons Attribution 4.0 -- lengthened and broadened by
// build/prepare-montana-hull.mjs (see build/montana-reshape.mjs and
// shared/montanaLines.js), and put together by krissShip.js with her armour
// and her insides, as the Iowa is. She wears a dazzle of her own in the
// Tillman's colours, and the Iowa's two catapults and their Kingfishers,
// moved aft with her quarterdeck, are fitted by seaplaneFits.js.
import * as D from './montanaHull.data.js';
import { krissShip } from './krissShip.js';
import { montanaZ, montanaMount } from '../../../shared/montanaLines.js';

const SHIP = krissShip({
  id: 'montana', data: D,
  // The Iowa's colours (build/iowa-camo.mjs).
  paints: { steel: 0x8a9ba4, steelDark: 0x3e4b57, gun: 0x8a9ba4, gunDark: 0x3e4b57, deckDark: 0x2f3a44 },
  lift: 0.12,
  // The Iowa's belt, armour deck and barbettes (see iowaModel.js), her
  // citadel carried with her ends (aft, with her No.4 moved aft).
  armour: { citadel: [montanaMount(-80), montanaZ(70)], deck: 3.7, foot: -4.6, inset: 0.5, barbette: 6.0 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const montanaSurfaceY = SHIP.surfaceY;
export const buildMontanaModel = () => SHIP.build();
export const montanaParts = SHIP.parts;
