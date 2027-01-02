// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// Béarn, France's only carrier of the war: laid down as the fifth Normandie-class battleship
// and finished in 1927 with a flight deck, her island standing out over her starboard side on
// the great rounded chamber where her funnel's smoke was cooled before it was let go.
// She is drawn as she was in the winter of 1939-40: eight 155 mm in drums at her corners,
// six 75 mm high-angle guns, eight single 37 mm and six twin 13.2 mm.
//
// Her hull, her island and every gun of hers were modelled in Blender off the photographs
// taken of her from 1928 to 1940 and her published sizes (build/ships/bearn.py), cut for the
// game by build/prepare-bearn-hull.mjs, and are put together by carrier.js with her planking,
// her lifts, her hangar and her air group, and her deck evolution.
import * as D from './bearnHull.data.js';
import { carrier } from './carrier.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = carrier({
  id: 'bearn', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js); her flight
  // deck planked, in the Satsuma's teak.
  paints: { ...SATSUMA_GEAR, flightDeck: 0x736c66 }, look: 'satsuma', weathered: true, lift: false,
  // For her fighters forward, for her scouts amidships, for her torpedo aeroplanes aft.
  lifts: [
    { z: 38.90, hw: 6.00, hd: 4.00, ch: 0.3 },
    { z: -7.00, hw: 7.50, hd: 5.00, ch: 0.3 },
    { z: -51.50, hw: 7.50, hd: 7.50, ch: 0.3 },
  ],
  // The upper of her two hangars, under her flight deck.
  hangar: { y: 9.2, top: 15.2, z: [-70.1, 43.6], hw: 9.15 },
  citadel: { z: [-56, 56], deck: 3.0, top: 3.4, foot: -3.6 },
  // Her deck is rounded over at both ends by her own plating, and carried on under it to meet it.
  ends: { aft: 0, fwd: 0, lap: [0.1, 0.1] },
});

export const { WORKS, LOA, BEAM, FD, HANGAR, FD_FWD, FD_AFT, SPOT, LIFTS, zAt, keelY, shellAt, fdY, LINES, MOUNT_SEATS, ISLAND, hangarSpots, stepDeck } = SHIP;
export const bearnSurfaceY = SHIP.surfaceY;
export const buildBearn = () => SHIP.build();
export const bearnParts = SHIP.parts;
