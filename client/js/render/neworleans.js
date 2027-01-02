// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// USS New Orleans (CA-32), as she came out of Mare Island in March 1945. Nine 8-inch
// in three triples and eight 5-inch/25: the treaty cruiser that lost her bow at
// Tassafaronga and came back, her bridge cut down and rebuilt, six quadruple Bofors and
// a wood of Oerlikons on her, one catapult to starboard and one crane to port.
//
// Her hull, her upperworks and every gun of hers were modelled in Blender off the
// Navy's own general plans of the class and the yard's photographs (build/ships/), cut
// for the game by build/prepare-neworleans-hull.mjs, and are put together by
// krissShip.js with her armour and her insides.
import * as D from './neworleansHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'neworleans', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  // Her skeg runs on under her bottom where it rises aft: her insides are held inside her plating.
  holdBottom: true,
  // Her belt over her machinery and her magazines, her armour deck over it,
  // and her barbettes.
  armour: { citadel: [-62, 60], deck: 2.6, foot: -2.6, inset: 0.5, barbette: 3.7 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const neworleansSurfaceY = SHIP.surfaceY;
export const buildNewOrleans = () => SHIP.build();
export const neworleansParts = SHIP.parts;
