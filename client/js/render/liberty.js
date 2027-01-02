// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// A Liberty ship, the Maritime Commission's EC2-S-C1, as she sailed in 1944.
//
// Her hull, her upperworks and every gun of hers were modelled in Blender off photographs of the
// Jeremiah O'Brien (build/ships/liberty.py), cut for the game by build/prepare-liberty-hull.mjs. She
// wears the Satsuma's paints and her look.
//
// Local frame, as everywhere else: +Z is the bow, +Y is up, y = 0 is the waterline.
import * as D from './libertyHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'liberty', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  armour: { citadel: [-12, 12], deck: 3.0, foot: -2.0, inset: 0.3 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const libertySurfaceY = SHIP.surfaceY;
export const buildLiberty = () => SHIP.build();
export const libertyParts = SHIP.parts;
