// CNS Guangzhou (Remodeled)
// DONOTREDO: the Guangzhou is the game's own model (build/ships/). Leave her and this file as they are.
//
// The PLA Navy destroyer Guangzhou: a twin AK-130 130 mm gun forward and another aft, a twin
// 57 mm superfiring over each, four AK-630s, two a side amidships, four RBU-1200 launchers,
// two on her forecastle and two on her quarterdeck, and six fixed tubes for homing torpedoes,
// three a side. Made in Blender by build/ships/guangzhou.py and its guangzhou_*.py, off the
// owner's pictures, cut by build/prepare-guangzhou-hull.mjs.
//
// Local frame, as everywhere else: +Z is the bow, +Y is up, y = 0 is the waterline.
import * as D from './guangzhouHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';
import { SHIP_CLASSES } from '../../../shared/ships.js';

const SHIP = krissShip({
  id: 'guangzhou', data: D,
  // In the Satsuma's colours, her look at its gentler strength: the owner wants her plating clean.
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: false, lift: false,
  // Splinter plating over her machinery and her magazines, and her AK-130s'
  // barbettes.
  armour: { citadel: [-44, 44], deck: 2.0, foot: -1.5, inset: 1.0, barbette: 2.0 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const DRAFT = SHIP_CLASSES.guangzhou.hull.draft;
export const guangzhouSurfaceY = SHIP.surfaceY;
export const buildGuangzhou = () => SHIP.build();
/** Every piece of her and where it sits, for the tests. */
export const guangzhouParts = SHIP.parts;
