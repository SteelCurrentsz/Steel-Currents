// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// IJN Sōryū. The first carrier the Navy designed as one from the keel up and to her own
// size: two hundred and twenty-seven metres, thirty-four knots on a cruiser's machinery,
// two hangars one over the other, three lifts down her centreline, a small island well
// forward on her starboard side and her two funnels turned out under her starboard deck
// edge and down to the water. Fifty-seven aircraft -- Zeros, Vals and Kates -- at Pearl
// Harbor, Wake, Darwin and in the Indian Ocean, and sunk at Midway on 4 June 1942.
//
// Her hull, her island, her funnels, her galleries, her boats and every gun of hers were
// modelled in Blender (build/ships/soryu.py), cut for the game by
// build/prepare-soryu-hull.mjs, and are put together by carrier.js with her planking, her
// three lifts cut through it, her hangar and her air group.
import * as D from './soryuHull.data.js';
import { carrier } from './carrier.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = carrier({
  id: 'soryu', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js);
  // her flight deck planked, as a Japanese carrier's was, in the Satsuma's teak.
  paints: { ...SATSUMA_GEAR, flightDeck: 0x736c66 }, look: 'satsuma', weathered: true, lift: false,
  lifts: [
    // No.1, forward of her island: the biggest, sixteen metres across.
    { z: 36.4, hw: 8.0, hd: 6.0, ch: 0.6 },
    // No.2, amidships.
    { z: -19.9, hw: 6.5, hd: 6.0, ch: 0.5 },
    // And No.3, aft: the one that works her launches and her recoveries.
    { z: -75.0, hw: 5.9, hd: 5.25, ch: 0.5 },
  ],
  // Her upper hangar, under her flight deck, its deckhead the underside of it.
  hangar: { y: 7.5, top: 12.2, z: [-84, 84], hw: 7.2 },
  citadel: { z: [-52, 56], deck: 3.0, top: 3.4, foot: -2.6 },
  // Her deck is rounded over at both ends by her own plating, and carried on under it to meet it.
  ends: { aft: 0, fwd: 0, lap: [0.1, 0.1] },
});

export const { LOA, BEAM, FD, HANGAR, FD_FWD, FD_AFT, SPOT, LIFTS, zAt, keelY, shellAt, fdY, LINES, MOUNT_SEATS, ISLAND, hangarSpots, stepDeck } = SHIP;
export const soryuSurfaceY = SHIP.surfaceY;
export const buildSoryu = () => SHIP.build();
export const soryuParts = SHIP.parts;
