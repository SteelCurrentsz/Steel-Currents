// DONOTREDO: the Musashi is remade (Dec 2026 remake pass): her own model in the
// Satsuma's colours and look, the model's game traces and strays taken off,
// and checked (no holes, no misshapes, nothing extra; every mounting trains
// about its own seat). Leave her model and this file as they are.
//
// IJN Musashi, drawn from the owner's model of her.
//
// Yamato's sister, the second of the class, as she joined the fleet in 1942:
// nine 46 cm in three triples, all four of her triple 15.5 cm -- the wing
// pair abreast her funnel included -- six twin 12.7 cm in their shields and
// twelve triple 25 mm. She was sunk by aircraft alone in the Sibuyan Sea on
// 24 October 1944, after nineteen torpedoes and seventeen bombs.
//
// Her hull, her tower, her funnel and her mainmast, and every gun of hers, are
// the model -- "IJN Musashi" by KojfDiscord
// (https://skfb.ly/pCEY8), under Creative Commons Attribution 4.0 -- cut by
// build/prepare-musashi-hull.mjs (see build/kriss-hull.mjs), the boats the
// model slings outboard of her and anything it left adrift taken off, and put
// together by krissShip.js with her armour and her insides.
import * as D from './musashiHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'musashi', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  armour: { citadel: [-73, 64], deck: 3.2, foot: -3.6, inset: 0.8, barbette: 6.2 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const musashiSurfaceY = SHIP.surfaceY;
export const buildMusashi = () => SHIP.build();
export const musashiParts = SHIP.parts;
export const musashiGunPiece = SHIP.gunPiece;
