// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// ARA San Martín, the light cruiser the Armada Argentina might have bought from the United
// States in 1946. Ten 152 mm in two triples and two twins, the twins superfiring, nine
// quadruple Bofors, eight twin Oerlikons, two funnels, a catapult and the crane at her stern.
//
// She was never built. Her hull is the American light cruiser's own, off the Navy's general
// plans of the Miami, grown to two hundred metres, and her upperworks are laid out in the
// manner of the last of them; all of her was modelled in Blender for the game
// (build/ships/sanmartin.py). She is cut for it by build/prepare-sanmartin-hull.mjs and put
// together by krissShip.js with her armour and her insides.
import * as D from './sanmartinHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'sanmartin', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  // Her skeg stands down under her bottom where it rises aft: her insides are held inside her plating.
  holdBottom: true,
  // Her five-inch belt over her machinery and her magazines, her armour deck
  // over it, and her barbettes.
  armour: { citadel: [-56, 58], deck: 3.4, foot: -2.4, inset: 0.5, barbette: 3.4 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const sanmartinSurfaceY = SHIP.surfaceY;
export const buildSanMartin = () => SHIP.build();
export const sanmartinParts = SHIP.parts;
