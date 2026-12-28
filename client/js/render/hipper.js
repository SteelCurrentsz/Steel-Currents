// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// KMS Admiral Hipper, the heavy cruiser that rammed nothing and was rammed by the Glowworm, that fought at the
// Barents Sea and ended in dock at Kiel. She is as she was in 1942 and 1943: her tower with its stages and her
// two radars, the four balls of her flak directors on their posts, the raked black cap on her funnel and the
// broad platform round it, her hangar with her catapult on the drum abaft it.
//
// Her hull, her upperworks and every gun of hers were modelled in Blender (build/ships/hipper.py), cut for the
// game by build/prepare-hipper-hull.mjs and put together by krissShip.js. Her Arado is thrown off her catapult
// (seaplaneFits.js).
import * as D from './hipperHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'hipper', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  armour: { citadel: [-64, 64], deck: 3.4, foot: -2.8, inset: 0.4, barbette: 3.4 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const hipperSurfaceY = SHIP.surfaceY;
export const buildHipper = () => SHIP.build();
export const hipperParts = SHIP.parts;
