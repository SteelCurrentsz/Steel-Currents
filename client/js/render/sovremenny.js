// Sovremenny (Remodeled): final model, over the owner's pictures. A note for the files only; never shown in the game.
// DONOTREDO: the Sovremenny is the game's own model (build/ships/). Leave her and this file as they are.
//
// RF Sovremenny, a Project 956 destroyer: a twin AK-130 forward and another aft, four AK-630s,
// two RBU-1000s, eight Moskits in two quadruple launchers abreast her bridge, two single-arm
// Uragan launchers, two twin tubes behind her side in her waist, and a Ka-27 on her pad.
// Made in Blender by build/ships/sovremenny.py and its sovremenny_*.py, off the owner's
// pictures, cut by build/prepare-sovremenny-hull.mjs.
//
// Local frame, as everywhere else: +Z is the bow, +Y is up, y = 0 is the waterline.
import * as D from './sovremennyHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';
import { fitHelipad } from './helipad.js';
import { SHIP_CLASSES } from '../../../shared/ships.js';

const SHIP = krissShip({
  id: 'sovremenny', data: D,
  // In the Satsuma's colours, her look at its gentler strength: the owner wants her plating clean.
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: false, lift: false,
  // Splinter plating over her machinery and her magazines, and her AK-130s' barbettes.
  armour: { citadel: [-50, 44], deck: 2.0, foot: -1.5, inset: 1.0, barbette: 2.0 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const DRAFT = SHIP_CLASSES.sovremenny.hull.draft;
export const sovremennySurfaceY = SHIP.surfaceY;
export function buildSovremenny() {
  const built = SHIP.build();
  // Her helicopter, on her pad (see helipad.js).
  const P = SHIP_CLASSES.sovremenny.planes;
  fitHelipad(built.group, { pad: P.helipad, kind: P.type });
  return built;
}
/** Every piece of her and where it sits, for the tests. */
export const sovremennyParts = SHIP.parts;
