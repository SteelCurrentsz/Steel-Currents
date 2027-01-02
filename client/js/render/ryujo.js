// Ryujo (Remodeled): final model, over the owner's pictures. A note for the files only; never shown in the game.
// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// IJN Ryujo. A light carrier drawn to slip under the Washington treaty's ten thousand tons and
// given a second hangar on top of the first while she was building: a cruiser's hull with a
// great box of a ship stood on it, no island, her bridge a band of windows under the fore lip
// of her flight deck, two funnels bent down and aft over the water to starboard, and six
// 12.7 cm twins on platforms carried on tapering trunks. So top-heavy that she went back to
// the yard twice. Malaya, the Java Sea, the Indian Ocean and the Aleutians; bombed and
// torpedoed by the Saratoga's aircraft at the Eastern Solomons on 24 August 1942.
//
// Her hull, her bridge, her funnels, her galleries, her boats and every gun of hers were
// modelled in Blender over the owner's pictures of her, each picture's camera worked out so
// that places could be read off it in metres (build/ships/ryujo_up.py, ryujo_hull.py), cut for the game by
// build/prepare-ryujo-hull.mjs, and are put together by carrier.js with her planking, her two
// lifts cut through it, her hangar and her air group, and her deck evolution.
import * as D from './ryujoHull.data.js';
import { carrier } from './carrier.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = carrier({
  id: 'ryujo', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js); her flight
  // deck planked, as a Japanese carrier's was, in the Satsuma's teak.
  paints: { ...SATSUMA_GEAR, flightDeck: 0x736c66 }, look: 'satsuma', weathered: false, lift: false,
  // Her two lifts on her centreline: the broad one forward, and the small one aft, which works
  // her launches.
  lifts: [
    { z: 24.50, hw: 7.70, hd: 6.00, ch: 0.5 },
    { z: -64.20, hw: 4.00, hd: 5.40, ch: 0.5 },
  ],
  // The upper of her two hangars, under her flight deck; ahead of them she is open over her
  // forecastle, and abaft them over her quarterdeck.
  hangar: { y: 9.6, top: 14.5, z: [-68.6, 58], hw: 7.3, under: (z) => (z > -68.6 && z < 60 ? 9.6 : z > 0 ? 7.0 : 2.5) },
  citadel: { z: [-46, 44], deck: 2.0, top: 2.4, foot: -2.6 },
  // Her deck is rounded over at both ends by her own plating, and carried on under it to meet it.
  ends: { aft: 0, fwd: 0, lap: [0.1, 0.1] },
});

export const { LOA, BEAM, FD, HANGAR, FD_FWD, FD_AFT, SPOT, LIFTS, zAt, keelY, shellAt, fdY, LINES, MOUNT_SEATS, ISLAND, hangarSpots, stepDeck } = SHIP;
export const ryujoSurfaceY = SHIP.surfaceY;
export const buildRyujo = () => SHIP.build();
export const ryujoParts = SHIP.parts;
