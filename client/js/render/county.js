// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// HMS County, the heavy cruiser Sussex as she was in 1943: eight 8-inch in four twin turrets, three tall raking
// funnels over a high flush deck, a bridge built up tier on tier from a gallery on lattice legs, and her 4-inch
// on a deck of their own over her torpedo tubes.
//
// Her hull, her upperworks and every gun of hers were modelled in Blender (build/ships/county.py, rncr.py), cut
// for the game by build/prepare-county-hull.mjs, and are put together by krissShip.js with her armour -- four
// inches round her magazines, her deck at the top of her belt -- and her insides.
import * as D from './countyHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'county', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  armour: { citadel: [-70, 70], deck: 2.8, foot: -1.5, inset: 0.4, barbette: 3.4 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const countySurfaceY = SHIP.surfaceY;
export const buildCounty = () => SHIP.build();
export const countyParts = SHIP.parts;
export const DRAFT = 6.2;
export const SHIP_COUNTY = SHIP;
