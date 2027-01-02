// Slava (Remodeled): final model, over the owner's pictures. A note for the files only; never shown in the game.
// DONOTREDO: the Slava is the game's own model (build/ships/). Leave her and this file as they are.
//
// RF Slava, a Project 1164 missile cruiser: sixteen Vulcans in pairs of tubes cocked up along
// her forecastle, sixty-four S-300F in eight drums abaft her stacks, two OSA-M launchers in
// wells on her quarter, a twin 130 mm, six AK-630s, two RBU-6000s, and a Ka-27 on her pad.
// Made in Blender by build/ships/slava.py and its slava_*.py, off the owner's pictures, cut by
// build/prepare-slava-hull.mjs.
import * as D from './slavaHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';
import { fitHelipad } from './helipad.js';
import { SHIP_CLASSES } from '../../../shared/ships.js';

const SHIP = krissShip({
  id: 'slava', data: D,
  // In the Satsuma's colours, her look at its gentler strength: the owner wants her plating clean.
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: false, lift: false,
  // Splinter plating over her machinery and her magazines, and her AK-130's barbette.
  armour: { citadel: [-64, 56], deck: 2.4, foot: -1.5, inset: 1.0, barbette: 2.4 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const slavaSurfaceY = SHIP.surfaceY;
export function buildSlava() {
  const built = SHIP.build();
  // Her helicopter, on her pad (see helipad.js).
  const P = SHIP_CLASSES.slava.planes;
  fitHelipad(built.group, { pad: P.helipad, kind: P.type });
  return built;
}
/** Every piece of her and where it sits, for the tests. */
export const slavaParts = SHIP.parts;
