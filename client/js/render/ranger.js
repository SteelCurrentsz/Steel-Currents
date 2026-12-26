// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// USS Ranger, CV-4: the first American ship laid down as a carrier from the keel up, her
// flight deck standing over an open hangar on her main deck, six small funnels that fold
// down outboard, and a narrow island hung out to starboard. Too slow and too lightly built
// for the Pacific, she fought in the Atlantic: Torch, and the raid on Bodø in October 1943.
// She is drawn as she was the winter after it: eight open 5-inch at the corners of her
// flight deck, six quadruple Bofors, forty-six Oerlikons.
//
// Her hull, her island and every gun of hers were modelled in Blender off the Navy's own
// booklet of her general plans as corrected in July 1944 and her wartime photographs
// (build/ships/ranger.py), cut for the game by build/prepare-ranger-hull.mjs, and are put
// together by carrier.js with her planking, her lifts, her hangar and her air group, and her
// deck evolution. Her funnels stand up.
import * as D from './rangerHull.data.js';
import { carrier } from './carrier.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = carrier({
  id: 'ranger', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  // Two amidships, both to starboard of her middle and hard against her hangar's side, and a
  // narrow one right aft.
  lifts: [
    { z: 25.42, x: -3.81, well: true, hw: 6.25, hd: 7.99, ch: 0.5 },
    { z: -7.86, x: -3.81, well: true, hw: 6.25, hd: 8.11, ch: 0.5 },
    { z: -99.91, hw: 5.43, hd: 6.16, ch: 0.5 },
  ],
  // Her after lift is abaft her wires: aeroplanes are struck down by the one before her funnels.
  strike: 1,
  hangar: { y: 9.27, top: 15.67, z: [-107.3, 60.5], hw: 10.2, inset: 0.1, open: true, gallery: false, under: 8.97 },
  citadel: { z: [-70, 57], deck: 3.0, top: 3.4, foot: -2.6 },
  // Her deck is rolled down at both ends by her own plating, and carried on under it to meet it.
  ends: { aft: 0, fwd: 0, lap: [0.2, 0.3] },
});

export const { WORKS, LOA, BEAM, FD, HANGAR, FD_FWD, FD_AFT, SPOT, LIFTS, zAt, keelY, shellAt, fdY, LINES, MOUNT_SEATS, ISLAND, hangarSpots, stepDeck } = SHIP;
export const rangerSurfaceY = SHIP.surfaceY;
export const buildRanger = () => SHIP.build();
export const rangerParts = SHIP.parts;
