// Admiral Nakhimov (Remodeled): final model, over the owner's pictures. A note for the files only; never shown in the game.
// DONOTREDO: the Nakhimov is the game's own model (build/ships/). Leave her and this file as they are.
//
// Admiral Nakhimov, a Project 1144 nuclear battlecruiser: twenty Granits under their
// lids before her bridge, ninety-six S-300F forward of them, two AK-100 aft and eight
// AK-630s, one great tower for a mast and stacks, a helicopter deck on her quarter.
// Made in Blender by build/ships/nakhimov.py and its nakhimov_*.py, off the owner's
// pictures, cut by build/prepare-nakhimov-hull.mjs.
import * as D from './nakhimovHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'nakhimov', data: D,
  // In the Satsuma's colours, her look at its gentler strength: the owner wants her plating clean.
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: false, lift: false,
  // Her belt over her machinery and her magazines, her armour deck over it,
  // and her barbettes.
  armour: { citadel: [-80, 64], deck: 5.4, foot: -4.0, inset: 0.5, barbette: 2.4 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const nakhimovSurfaceY = SHIP.surfaceY;
export const buildNakhimov = () => SHIP.build();
export const nakhimovParts = SHIP.parts;
