// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// KMS Hagen, the O-class battlecruiser Plan Z called for in 1939, three ordered and none ever laid down: a long, light
// hull for the Atlantic, nine 30.5 cm in three triples, fourteen 12.8 cm in seven twins, a stepped bridge under a tall
// tower, two funnels on long houses with floats laid up their shoulders, and between them a waist with a catapult
// across it under a grid of beams that carries her boats.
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
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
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
