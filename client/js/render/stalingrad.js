// DONOTREDO: the Stalingrad is the game's own model (build/ships/). Leave her and this file as they are.
//
// RF Stalingrad, Project 82: nine 305 mm in three triple turrets, eight quadruple 130 mm,
// a round bridge tower with its ribbed galleries, two flat-sided funnels under raked black
// caps, her forties in tiers amidships. Made in Blender by build/ships/stalingrad.py and
// its stalingrad_*.py, off the owner's pictures, cut by build/prepare-stalingrad-hull.mjs.
import * as D from './stalingradHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'stalingrad', data: D,
  // In the Satsuma's colours, her look at its gentler strength: the owner wants her plating clean.
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: false, lift: false,
  // Her belt over her machinery and her magazines, her armour deck over it,
  // and her barbettes.
  armour: { citadel: [-84, 68], deck: 4.4, foot: -3.6, inset: 0.6, barbette: 5.3 },
  holdBottom: true,
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const stalingradSurfaceY = SHIP.surfaceY;
export const buildStalingrad = () => SHIP.build();
export const stalingradParts = SHIP.parts;
