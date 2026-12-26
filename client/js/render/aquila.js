// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// RN Aquila, the carrier the Regia Marina made of the liner Roma at Genoa between 1941 and 1943:
// all but finished at the armistice and never commissioned. Eight 135 mm and twelve 65 mm in
// sponsons down her sides, twenty-two sextuple 20 mm along her deck's edge and about her island.
//
// Her hull, her island and every gun of hers were modelled in Blender off the photographs taken
// of her from 1943 to 1951 and her published sizes (build/ships/aquila.py), cut for the game by
// build/prepare-aquila-hull.mjs, and are put together by carrier.js with her planking, her lifts,
// her hangar and her air group, and her deck evolution.
import * as D from './aquilaHull.data.js';
import { carrier } from './carrier.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = carrier({
  id: 'aquila', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js); her flight
  // deck planked, in the Satsuma's teak.
  paints: { ...SATSUMA_GEAR, flightDeck: 0x736c66 }, look: 'satsuma', weathered: true, lift: false,
  // Both on her centreline, abreast her island.
  lifts: [
    { z: 36.00, hw: 7.20, hd: 7.40, ch: 0.9 },
    { z: -1.00, hw: 7.20, hd: 7.40, ch: 0.9 },
  ],
  hangar: { y: 12.35, top: 17.2, z: [-73.8, 59.8], hw: 9.5 },
  citadel: { z: [-58, 58], deck: 3.0, top: 3.4, foot: -2.8 },
  ends: { aft: 0, fwd: 0, lap: [0.1, 0.1] },
});

export const { LOA, BEAM, FD, HANGAR, FD_FWD, FD_AFT, SPOT, LIFTS, zAt, keelY, shellAt, fdY, LINES, MOUNT_SEATS, ISLAND, hangarSpots, stepDeck } = SHIP;
export const aquilaSurfaceY = SHIP.surfaceY;
export const buildAquila = () => SHIP.build();
export const aquilaParts = SHIP.parts;
