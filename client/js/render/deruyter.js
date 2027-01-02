// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// HNLMS De Ruyter, drawn from the model made of her for the game.
//
// The Royal Netherlands Navy's flagship in the East Indies in 1941-42: a
// hundred and seventy-one metres, seven 15 cm Bofors in three twin turrets and
// a single, a round tower and one funnel, two Fokker float planes on a Heinkel
// catapult, and five twin 40 mm on their stabilised mountings aft. Rear
// Admiral Doorman was lost in her at the Java Sea.
//
// Her hull, her upperworks and every gun of hers are the model, cut by
// build/prepare-deruyter-hull.mjs (see build/kriss-hull.mjs) and put together
// by krissShip.js with her armour and her insides.
import * as D from './deruyterHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'deruyter', data: D,
  // In the fleet's colours and look, the Satsuma's (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  // Two inches of belt from her after magazines to her forward ones, an inch
  // of deck over it, a metre and a half of it under her waterline.
  armour: { citadel: [-61, 57], deck: 2.4, foot: -1.4, inset: 0.4, barbette: 2.6 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const DRAFT = 4.92;
export const deruyterSurfaceY = SHIP.surfaceY;
export const buildDeRuyter = () => SHIP.build();
export const deruyterParts = () => SHIP.parts();
export const SHIP_DERUYTER = SHIP;
