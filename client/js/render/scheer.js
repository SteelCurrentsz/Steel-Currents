// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// KMS Admiral Scheer late in the war: her sister's hull and batteries, and a tower of her own, a tubular mast
// with its stages stepped up round it to a closed fore top and her 10 m rangefinder's hood, a raked cap on her
// funnel, and four 4 cm and eight fourfold 2 cm among her flak.
//
// Her hull, her upperworks and every gun of hers were modelled in Blender (build/ships/scheer.py, on panzer.py),
// cut for the game by build/prepare-scheer-hull.mjs and put together by krissShip.js. The 4 cm on the roofs of her
// two turrets ride round with them. Her Arado is thrown off her catapult (seaplaneFits.js).
import * as D from './scheerHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'scheer', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  armour: { citadel: [-48, 54], deck: 2.6, foot: -2.6, inset: 0.4, barbette: 4.3 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const scheerSurfaceY = SHIP.surfaceY;
export const buildScheer = () => SHIP.build();
export const scheerParts = SHIP.parts;
