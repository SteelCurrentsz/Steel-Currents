// Shokaku (Remodeled): final model, over the owner's pictures. A note for the files only; never shown in the game.
// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// IJN Shōkaku. The first of the two fleet carriers the Navy built once it was free of the
// treaties: two hundred and fifty-seven metres, thirty-two thousand tonnes at full load,
// two hangars under her flight deck, three lifts down her centreline, a tall narrow island
// well forward on her starboard side and her two funnels turned out through her side and
// down to the water. She and her sister Zuikaku were the best carriers Japan ever had;
// she was at Pearl Harbor, the Coral Sea and Santa Cruz, and was torpedoed by the
// submarine Cavalla in the Philippine Sea in June 1944.
//
// Her hull, her island, her funnels, her galleries, her boats and every gun of hers were
// modelled in Blender (build/ships/shokaku.py), cut for
// the game by build/prepare-shokaku-hull.mjs, and are put together by carrier.js with her
// planking, her three lifts cut through it, her hangar, her air group and her deck
// evolution.
import * as D from './shokakuHull.data.js';
import { carrier } from './carrier.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = carrier({
  // Her deck is rounded over at both ends by her own plating, and carried on under it to meet it.
  ends: { aft: 0, fwd: 0, lap: [0.1, 0.1] },
  id: 'shokaku', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js);
  // her flight deck planked, as a Japanese carrier's was, in the Satsuma's teak.
  paints: { ...SATSUMA_GEAR, flightDeck: 0x736c66 }, look: 'satsuma', weathered: false, lift: false,
  lifts: [
    // No.1, abreast of her island: the biggest.
    { z: 40.1, x: 0.3, well: true, hw: 8.5, hd: 6.8, ch: 2.0 },
    // No.2, amidships.
    { z: -21.15, x: 0.3, well: true, hw: 6.5, hd: 6.95, ch: 1.6 },
    // And No.3, aft: the one that works her launches and recoveries.
    { z: -84.2, x: 0.8, well: true, hw: 6.5, hd: 6.8, ch: 1.5 },
  ],
  // Her upper hangar, under her flight deck.
  hangar: { y: 9.2, top: 13.8, z: [-92, 92], hw: 9.6 },
  // The belt, 165 mm abreast her magazines, and the armour deck over it,
  // under her lower hangar.
  citadel: { z: [-72, 76], deck: 3.65, top: 4.0, foot: -3.8 },
});

export const { LOA, BEAM, FD, HANGAR, FD_FWD, FD_AFT, SPOT, LIFTS, zAt, keelY, shellAt, fdY, LINES, MOUNT_SEATS, ISLAND, hangarSpots, stepDeck } = SHIP;
export const shokakuSurfaceY = SHIP.surfaceY;
export const buildShokaku = () => SHIP.build();
export const shokakuParts = SHIP.parts;
