// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// USS Maine, a Montana as she might have been finished in the 1950s: sixteen 16-inch in four quadruple turrets,
// twenty 5-inch/54 in ten round-shouldered twins, twelve 3-inch in six domed ones and twenty-eight Oerlikons, two
// plated towers and one broad raked funnel between them.
//
// Her hull, her upperworks and every gun of hers were modelled in Blender (build/ships/maine.py,
// usn_dome.py, usn_walls.py, usn_decks.py), cut for the game by build/prepare-maine-hull.mjs, and are
// put together by krissShip.js with her armour and her insides.
import * as D from './maineHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'maine', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  armour: { citadel: [-86, 80], deck: 3.9, foot: -4.6, inset: 0.9, barbette: 5.7 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const maineSurfaceY = SHIP.surfaceY;
export const buildMaine = () => SHIP.build();
export const maineParts = SHIP.parts;
