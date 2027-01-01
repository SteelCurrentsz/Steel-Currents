// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// A Victory ship, the Maritime Commission's VC2-S-AP2, as she sailed in 1945.
//
// Her hull, her upperworks and every gun of hers were modelled in Blender off photographs of the
// American Victory (build/ships/victory.py), cut for the game by build/prepare-victory-hull.mjs. She
// wears the Satsuma's paints and her look.
//
// Local frame, as everywhere else: +Z is the bow, +Y is up, y = 0 is the waterline.
import * as D from './victoryHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'victory', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  armour: { citadel: [-14, 14], deck: 3.6, foot: -2.2, inset: 0.3 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const victorySurfaceY = SHIP.surfaceY;
export const buildVictory = () => SHIP.build();
export const victoryParts = SHIP.parts;
