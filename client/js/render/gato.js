// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// USS Gato, the fleet boat that went to war: ninety-five metres, six tubes forward and four aft, and the class that
// carried the submarine war across the Pacific from 1942. She stands as she was in 1944, her fairwater cut down to
// an open bridge between two gun platforms, her periscopes' ribs bare with her lookouts' shelf through them.
//
// Her hull, her bridge and her guns were modelled in Blender (build/ships/gato.py, on the lines in balao_lines.py),
// cut for the game by build/prepare-gato-hull.mjs, and are put together by krissShip.js. Her tubes are in her hull;
// she dives as every boat here does (see scene.js), and her periscopes come up out of her shears (scopemasts.js).
import * as D from './gatoHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'gato', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  armour: { citadel: [-38, 36], deck: 0.8, foot: -4.2, inset: 0.6, barbette: 0 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const gatoSurfaceY = SHIP.surfaceY;
export const buildGato = () => SHIP.build();
export const gatoParts = SHIP.parts;
