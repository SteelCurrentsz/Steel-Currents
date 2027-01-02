// Aki (Remodeled): final model, over the owner's pictures. A note for the files only; never shown in the game.
// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// IJN Aki, a hybrid battleship of the game's own, never laid down: a Yamato's hull with six 46 cm
// in two triples forward of a closed tower, and over her quarter a hangar and a flight deck, her
// dive bombers thrown off a catapult at either side of its fore end.
//
// Her hull, her upperworks and every gun of hers were modelled in Blender (build/ships/aki.py,
// aki_up.py), cut for the game by build/prepare-aki-hull.mjs, and are put together by
// krissShip.js with her armour and her insides.
import * as D from './akiHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'aki', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  // Her belt from under the fore end of her flight deck to No.1's barbette, her armour deck over
  // it, and her barbettes.
  armour: { citadel: [-60, 63], deck: 3.2, foot: -3.6, inset: 0.8, barbette: 6.2 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const akiSurfaceY = SHIP.surfaceY;
export const buildAki = () => SHIP.build();
export const akiParts = SHIP.parts;
