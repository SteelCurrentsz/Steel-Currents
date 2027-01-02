// RN Soldati (Remodeled)
// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// RN Soldati, the Regia Marina's fleet destroyer of 1937 to 1942: three twin 120 mm, two
// triple banks of 533 mm tubes, Breda 20 mm and 13.2 mm, and thirty-eight knots under a
// single funnel.
//
// Her hull, her bridge, her funnel and every gun of hers were modelled in Blender
// (build/ships/soldati.py), cut for the game by build/prepare-soldati-hull.mjs, and are put
// together by krissShip.js with her splinter plating and her insides.
import * as D from './soldatiHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'soldati', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  armour: { citadel: [-22, 18], deck: 1.5, foot: -2.2, inset: 0.3 },
  // Her rails, thrower and charges are modelled on her.
  gear: { model: true },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const soldatiSurfaceY = SHIP.surfaceY;
export const buildSoldati = () => SHIP.build();
export const soldatiParts = SHIP.parts;
export const soldatiCharges = SHIP.charges;
