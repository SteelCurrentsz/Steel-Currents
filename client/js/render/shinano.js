// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// IJN Shinano. The third hull of the Yamato's class, taken off the slip half-built after
// Midway and finished as an armoured carrier: two hundred and sixty-six metres, seventy-two
// thousand tonnes at full load, and the largest warship built to fly aircraft until the
// nuclear carriers. Seventy-five millimetres of armour over her flight deck, one hangar open
// down half its sides, and her island out on a great sponson over her starboard side with her
// funnel leaning away from it. Sunk by the submarine Archerfish on 29 November 1944, ten days
// after she was commissioned, on her first voyage.
//
// Her hull, her island, her galleries, her boats and every gun of hers were modelled in
// Blender off the one photograph of her under way, the side view of her by Shizuo Fukui and
// the figures published of her (build/ships/shinano.py), cut for the game by
// build/prepare-shinano-hull.mjs, and are put together by carrier.js with her planking, her
// two lifts cut through it, her hangar and her air group, and her deck evolution.
import * as D from './shinanoHull.data.js';
import { carrier } from './carrier.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = carrier({
  id: 'shinano', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js); her flight
  // deck planked, as a Japanese carrier's was, in the Satsuma's teak.
  paints: { ...SATSUMA_GEAR, flightDeck: 0x736c66 }, look: 'satsuma', weathered: true, lift: false,
  // Her two lifts on her centreline: No.1 at the fore end of her armoured deck, and No.2 at
  // the after end of it, which works her launches and her recoveries.
  lifts: [
    { z: 64.00, hw: 7.50, hd: 7.00, ch: 0.5 },
    { z: -66.00, hw: 6.50, hd: 6.50, ch: 0.5 },
  ],
  // Her one hangar, under her armoured flight deck; ahead of it she is open over her
  // forecastle, and abaft it over her quarterdeck.
  hangar: { y: 8.6, top: 13.6, z: [-97, 90], hw: 10.5, under: (z) => (z > -98.5 && z < 91.5 ? 8.6 : z > 0 ? 7.6 : 4.9) },
  // The Yamato's belt and armour deck under her.
  citadel: { z: [-78, 80], deck: 5.6, top: 6.2, foot: -4.2 },
  // Her deck is rounded over at both ends by her own plating, and carried on under it to meet it.
  ends: { aft: 0, fwd: 0, lap: [0.1, 0.1] },
});

export const { LOA, BEAM, FD, HANGAR, FD_FWD, FD_AFT, SPOT, LIFTS, zAt, keelY, shellAt, fdY, LINES, MOUNT_SEATS, ISLAND, hangarSpots, stepDeck } = SHIP;
export const shinanoSurfaceY = SHIP.surfaceY;
export const buildShinano = () => SHIP.build();
export const shinanoParts = SHIP.parts;
