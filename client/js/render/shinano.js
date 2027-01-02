// Shinano (Remodeled): final model, over the owner's pictures. A note for the files only; never shown in the game.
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
// Blender (build/ships/shinano.py, shinano_form.py, shinano_up.py), cut for the game by
// build/prepare-shinano-hull.mjs, and are put together by carrier.js with her planking, her
// two lifts cut through it, her hangar and her air group, and her deck evolution.
import * as D from './shinanoHull.data.js';
import { carrier } from './carrier.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = carrier({
  id: 'shinano', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js); her flight
  // deck planked, as a Japanese carrier's was, in the Satsuma's teak.
  paints: { ...SATSUMA_GEAR, flightDeck: 0x736c66 }, look: 'satsuma', weathered: false, lift: false,
  // Her two lifts on her centreline: No.1 a little abaft her hangar's fore end, and No.2 well aft,
  // over her quarterdeck. It lies where her aeroplanes pick up their wires, so No.1 works her launches and her recoveries.
  strike: 0,
  lifts: [
    { z: 66.40, hw: 7.50, hd: 7.00, ch: 0.5 },
    { z: -102.80, hw: 6.60, hd: 7.00, ch: 0.5 },
  ],
  // Her one hangar, under her armoured flight deck; ahead of it she is open over her
  // forecastle, and abaft it over her quarterdeck.
  hangar: { y: 7.9, top: 12.9, z: [-113.5, 79], hw: 10.5, under: (z) => (z > -97.5 && z < 80.5 ? 7.9 : z > 0 ? 7.2 : 5.9) },
  // The Yamato's belt and armour deck under her.
  citadel: { z: [-78, 80], deck: 5.6, top: 6.2, foot: -4.2 },
  // Her deck is rounded over at both ends by her own plating, and carried on under it to meet it.
  ends: { aft: 0, fwd: 0, lap: [0.1, 0.1] },
});

export const { LOA, BEAM, FD, HANGAR, FD_FWD, FD_AFT, SPOT, LIFTS, zAt, keelY, shellAt, fdY, LINES, MOUNT_SEATS, ISLAND, hangarSpots, stepDeck } = SHIP;
export const shinanoSurfaceY = SHIP.surfaceY;
export const buildShinano = () => SHIP.build();
export const shinanoParts = SHIP.parts;
