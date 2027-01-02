// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// HMS Agincourt (Remodeled), her upperworks drawn afresh, as she lay at Jutland: seven twin 12-inch turrets on her centreline, more than any battleship
// ever carried, twenty 6-inch in ports along her upper deck, in her two superstructures and behind shields abreast
// her bridge, ten 3-inch, two tripod masts and the admiral's walk round her stern that the Ottoman navy asked for.
//
// Her hull, her upperworks and every gun of hers were modelled in Blender (build/ships/agincourt.py), cut
// for the game by build/prepare-agincourt-hull.mjs, and are put together by krissShip.js with her armour
// and her insides.
import * as D from './agincourtHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'agincourt', data: D,
  holdBottom: true,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  armour: { citadel: [-76, 68], deck: 2.6, foot: -2.6, inset: 0.6, barbette: 4.3 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const agincourtSurfaceY = SHIP.surfaceY;
export const buildAgincourt = () => SHIP.build();
export const agincourtParts = SHIP.parts;
