// Musashi (Remodeled): final model, over the owner's pictures. A note for the files only; never shown in the game.
// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// IJN Musashi, the Yamato's sister and the second of the class, as she joined the fleet in
// 1942: nine 46 cm in three triples, all four of her triple 15.5 cm, six twin 12.7 cm in
// their round shields and twelve triple 25 mm. She was sunk by aircraft alone in the Sibuyan
// Sea on 24 October 1944, after nineteen torpedoes and seventeen bombs.
//
// Her hull, her upperworks and every gun of hers were modelled in Blender: her tower
// bridge, funnel, after tower and decks drawn over pictures of the class the owner chose,
// each picture's camera worked out so that heights and places could be read off it in
// metres (build/ships/musashi.py, musashi_bridge.py), and her own photographs of 1942. Cut
// for the game by build/prepare-musashi-hull.mjs, put together by krissShip.js with her
// armour and her insides.
import * as D from './musashiHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'musashi', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  // Her belt from No.3's barbette to No.1's, her armour deck over it, and her barbettes.
  armour: { citadel: [-73, 63], deck: 3.2, foot: -3.6, inset: 0.8, barbette: 6.2 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const musashiSurfaceY = SHIP.surfaceY;
export const buildMusashi = () => SHIP.build();
export const musashiParts = SHIP.parts;
export const musashiGunPiece = SHIP.gunPiece;
