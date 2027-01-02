// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// USS Pensacola (CA-24), as she fought in 1942 from Midway to Tassafaronga. Ten 8-inch,
// a twin under a triple at each end, and eight 5-inch/25: the first of America's treaty
// cruisers, tall on her tripods, the CXAM's mattress over her foretop, two pairs of
// quadruple 1.1-inch, a catapult on its silo either side.
//
// Her hull, her upperworks and every gun of hers were modelled in Blender off the
// Navy's own general plans of her of August 1941 and photographs of the time
// (build/ships/), cut for the game by build/prepare-pensacola-hull.mjs, and are put
// together by krissShip.js with her armour and her insides.
import * as D from './pensacolaHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'pensacola', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  // Her deadwood stands down under her bottom where it rises aft: her insides are held inside her plating.
  holdBottom: true,
  // Her belt over her machinery and her magazines, her armour deck over it,
  // and her barbettes.
  armour: { citadel: [-66, 62], deck: 2.2, foot: -2.4, inset: 0.5, barbette: 3.4 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const pensacolaSurfaceY = SHIP.surfaceY;
export const buildPensacola = () => SHIP.build();
export const pensacolaParts = SHIP.parts;
