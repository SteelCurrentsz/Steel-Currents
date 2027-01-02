// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// KMS Type VIIC/41, the VIIC built again from 1943 with a thicker pressure hull to go deeper, and the flak the
// Biscay had taught the U-boats they needed: an 8.8 cm on her casing forward of the tower, a 2 cm either side of her
// upper Wintergarten and a 3.7 cm behind its shield on her lower one; four bow tubes and one stern tube in her hull.
//
// Her hull, her casing, her tower and her guns were modelled in Blender (build/ships/type7c41.py, type7.py), cut for
// the game by build/prepare-type7c41-hull.mjs, and are put together by krissShip.js. She dives as every boat here
// does (see scene.js), and her periscopes come up out of her tower (scopemasts.js).
import * as D from './type7c41Hull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'type7c41', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  armour: { citadel: [-26, 24], deck: 0.6, foot: -3.6, inset: 0.5, barbette: 0 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const type7c41SurfaceY = SHIP.surfaceY;
export const buildType7c41 = () => SHIP.build();
export const type7c41Parts = SHIP.parts;
