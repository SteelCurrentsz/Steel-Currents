// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// KMS Hildebrand (Remodeled), a large cruiser that was only ever talked of, the Hagen's younger sister, drawn afresh
// off her owner's pictures of her: eight 38 cm in four twins, a twin 5.5 cm in a tub on the roofs of Bruno and Caesar,
// a tall block bridge under a stout tower with galleries round its back and a pointed foretop, two raked funnels on
// long houses with floats laid up their shoulders, her tubes in hollows in her sides, and between the funnels a waist
// with a catapult across it under the deck that carries her boats.
//
// Her hull, her upperworks and every gun of hers were modelled in Blender (build/ships/hildebrand.py), cut for the
// game by build/prepare-hildebrand-hull.mjs and put together by krissShip.js. Her Arado is thrown off her catapult to
// either beam (seaplaneFits.js).
import * as D from './hildebrandHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'hildebrand', data: D,
  // In the Satsuma's colours and her look with no weather on it (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: false, lift: false,
  armour: { citadel: [-76, 70], deck: 2.0, foot: -2.7, inset: 0.4, barbette: 4.9 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const hildebrandSurfaceY = SHIP.surfaceY;
export const buildHildebrand = () => SHIP.build();
export const hildebrandParts = SHIP.parts;
