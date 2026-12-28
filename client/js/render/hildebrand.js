// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// KMS Hildebrand, a large cruiser that was only ever talked of, the Hagen's younger sister: eight 38 cm in four twins,
// a twin 5.5 cm in a tub on the roofs of Bruno and Caesar, a pointed bridge in three steps with her tower on its back,
// two funnels on long houses with floats laid up their shoulders, a waist between them with a catapult across it under
// her boats, and four tubes behind lids in either side.
//
// Her hull, her upperworks and every gun of hers were modelled in Blender (build/ships/hildebrand.py), cut for the
// game by build/prepare-hildebrand-hull.mjs and put together by krissShip.js. Her Arado is thrown off her catapult to
// either beam (seaplaneFits.js).
import * as D from './hildebrandHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'hildebrand', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  armour: { citadel: [-76, 70], deck: 2.0, foot: -2.8, inset: 0.4, barbette: 4.9 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const hildebrandSurfaceY = SHIP.surfaceY;
export const buildHildebrand = () => SHIP.build();
export const hildebrandParts = SHIP.parts;
