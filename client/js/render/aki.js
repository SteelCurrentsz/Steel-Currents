// DONOTREDO: the Aki is remade (Dec 2026 remake pass): her own model in the
// Satsuma's colours and look, the model's game traces and strays taken off,
// and checked (no holes, no misshapes, nothing extra; every mounting trains
// about its own seat). Leave her model and this file as they are.
//
// IJN Aki, drawn from the owner's model of her.
//
// A hybrid battleship: six 46 cm in two triple turrets forward of a pagoda
// bridge, and abaft her funnel a flight deck over her quarter where her after
// turrets would have stood, her dive bombers thrown off by catapult.
//
// Her hull, her upperworks and her mountings are the model -- "Japan Hybrid Warship Dewa(近江)" by 全斗焕,
// under Creative Commons Attribution 4.0 -- cut by build/prepare-aki-hull.mjs
// (see build/kriss-hull.mjs), and put together by krissShip.js with her
// armour and her insides.
import * as D from './akiHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'aki', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  // Her belt from forward of her first turret to under her flight deck, her
  // armour deck over it, and her barbettes; laid in bands up her side
  // (`rows`), as her side steps in under her waterline and a belt run
  // straight from its foot to its top stood out through her plating there;
  // and in lengths of a metre (`stations`), as her bulge starts abruptly 2 m
  // forward of her middle and a belt laid in 4 m lengths cut its corner; each
  // point at the narrowest of her lines a metre about it (`hug`).
  armour: { citadel: [-60, 66], deck: 5.0, foot: -4.0, inset: 0.6, barbette: 6.6, rows: 9, stations: 126, hug: 1 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const akiSurfaceY = SHIP.surfaceY;
export const buildAki = () => SHIP.build();
export const akiParts = SHIP.parts;
