// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// KMS Z1 Leberecht Maass, the Kriegsmarine's first destroyer: five single 12.7 cm behind their tall
// shields, two quadruple banks of tubes, a square wheelhouse under an open bridge with her rangefinder on
// it, two funnels with black caps and thirty-six knots on high-pressure boilers.
//
// Her hull, her upperworks and every gun of hers were modelled in Blender (build/ships/z1.py,
// zerstoerer.py), cut for the game by build/prepare-z1-hull.mjs, and are put together by krissShip.js
// with her insides.
import * as D from './z1Hull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'z1', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  armour: { citadel: [-24, 22], deck: 1.6, foot: -2.6, inset: 0.3 },
  // Her depth charge gear is the model's own.
  gear: { model: true },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const z1SurfaceY = SHIP.surfaceY;
export const buildZ1 = () => SHIP.build();
export const z1Parts = SHIP.parts;
export const z1Charges = SHIP.charges;
