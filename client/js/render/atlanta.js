// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// USS Atlanta (CL-51), as she lay in the South Pacific in October 1942, three weeks before
// she was lost off Guadalcanal. Sixteen 5-inch/38 in eight twin mounts, three stepped up
// forward, three aft and one either side abaft her tubes; two quadruple banks of 21-inch
// tubes, four quadruple 1.1-inch, eight Oerlikons: the anti-aircraft cruiser.
//
// Her hull, her upperworks and every gun of hers were modelled in Blender off the Navy's
// own general plans of her class and photographs of the time (build/ships/), cut for the
// game by build/prepare-atlanta-hull.mjs, and are put together by krissShip.js with her
// armour and her insides.
import * as D from './atlantaHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'atlanta', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  // Her deadwood stands down under her bottom where it rises aft: her insides are held inside her plating.
  holdBottom: true,
  // Her belt over her machinery and her magazines, her armour deck over it, and her barbettes.
  armour: { citadel: [-52, 54], deck: 2.0, foot: -2.4, inset: 0.5, barbette: 1.9 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const atlantaSurfaceY = SHIP.surfaceY;
export const buildAtlanta = () => SHIP.build();
export const atlantaParts = SHIP.parts;
