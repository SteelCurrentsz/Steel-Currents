// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// IJN Ryujo. A light carrier drawn to slip under the Washington treaty's ten thousand tons and
// given a second hangar on top of the first while she was building: a cruiser's hull with a
// great box of a ship stood on it, no island, her bridge a band of windows under the fore lip
// of her flight deck, two funnels bent down and aft over the water to starboard, and four
// 12.7 cm twins on platforms carried on tapering trunks. So top-heavy that she went back to
// the yard twice. Malaya, the Java Sea, the Indian Ocean and the Aleutians; bombed and
// torpedoed by the Saratoga's aircraft at the Eastern Solomons on 24 August 1942.
//
// Her hull, her bridge, her funnels, her galleries, her boats and every gun of hers were
// modelled in Blender off the United States Navy's drawing of her of 1935 and photographs of
// her from 1933 to 1938 (build/ships/ryujo.py), cut for the game by
// build/prepare-ryujo-hull.mjs, and are put together by carrier.js with her planking, her two
// lifts cut through it, her hangar and her air group, and her deck evolution.
import * as D from './ryujoHull.data.js';
import { carrier } from './carrier.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = carrier({
  id: 'ryujo', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js); her flight
  // deck planked, as a Japanese carrier's was, in the Satsuma's teak.
  paints: { ...SATSUMA_GEAR, flightDeck: 0x736c66 }, look: 'satsuma', weathered: true, lift: false,
  // Her two lifts on her centreline: the broad one forward, and the small one aft, which works
  // her launches.
  lifts: [
    { z: 36.95, hw: 7.85, hd: 5.55, ch: 0.5 },
    { z: -45.00, hw: 4.00, hd: 5.40, ch: 0.5 },
  ],
  // The upper of her two hangars, under her flight deck; ahead of them she is open over her
  // forecastle, and abaft them over her quarterdeck.
  hangar: { y: 8.7, top: 13.3, z: [-66, 60], hw: 7.5, under: (z) => (z > -67 && z < 60 ? 8.7 : z > 0 ? 6.2 : 2.5) },
  citadel: { z: [-46, 44], deck: 2.0, top: 2.4, foot: -3.0 },
  // Her deck is rounded over at both ends by her own plating, and carried on under it to meet it.
  ends: { aft: 0, fwd: 0, lap: [0.1, 0.1] },
});

export const { LOA, BEAM, FD, HANGAR, FD_FWD, FD_AFT, SPOT, LIFTS, zAt, keelY, shellAt, fdY, LINES, MOUNT_SEATS, ISLAND, hangarSpots, stepDeck } = SHIP;
export const ryujoSurfaceY = SHIP.surfaceY;
export const buildRyujo = () => SHIP.build();
export const ryujoParts = SHIP.parts;
