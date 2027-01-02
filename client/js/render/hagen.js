// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// KMS Hagen (Remodeled), the O-class battlecruiser Plan Z called for in 1939, three ordered and none ever laid down,
// drawn afresh off her owner's pictures of her: a long, light hull for the Atlantic, nine 30.5 cm in three triples,
// fourteen 12.8 cm in seven twins, a curved bridge under a tall tower, two raked funnels on long houses with floats
// laid up their shoulders, her tubes in hollows in her sides, and between the funnels a waist with a catapult across
// it under the deck that carries her boats.
//
// Her hull, her upperworks and every gun of hers were modelled in Blender (build/ships/hagen.py), cut for the game
// by build/prepare-hagen-hull.mjs and put together by krissShip.js. Her Arado is thrown off her catapult to either
// beam (seaplaneFits.js).
//
// Local frame, as everywhere else: +Z is the bow, +Y is up, y = 0 is the waterline.
import * as D from './hagenHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'hagen', data: D,
  // In the Satsuma's colours and her look with no weather on it (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: false, lift: false,
  armour: { citadel: [-78, 66], deck: 3.0, foot: -2.8, inset: 0.4, barbette: 5.0 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const hagenSurfaceY = SHIP.surfaceY;
export const buildHagen = () => SHIP.build();
export const hagenParts = SHIP.parts;
export const DRAFT = SHIP.CLS.hull.draft;
/** Her hull and upperworks alone, for the tests. */
export const buildHagenHull = (g) => SHIP.hull(g);
export const hagenMaterials = () => SHIP.materials();
