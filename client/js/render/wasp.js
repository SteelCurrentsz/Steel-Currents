// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// USS Wasp, CV-7: the last treaty carrier, what tonnage was left after the Yorktowns made
// into a ship of her own, broader to port than to starboard to balance her island, and the
// first with a lift at her deck's edge. Twice to Malta with Spitfires, then Guadalcanal, and
// sunk by I-19 in September 1942. She is drawn as she was that August: eight open 5-inch at
// the corners of her flight deck, four quadruple 1.1-inch, one quadruple Bofors on her port
// quarter, thirty-six Oerlikons.
//
// Her hull, her island and every gun of hers were modelled in Blender off the Navy's own
// booklet of her general plans as corrected that September and her photographs of 1942
// (build/ships/wasp.py), cut for the game by build/prepare-wasp-hull.mjs, and are put
// together by carrier.js with her planking, her lifts, her hangar and her air group, and her
// deck evolution. The deck-edge lift is stowed, folded up against her side.
import * as D from './waspHull.data.js';
import { carrier } from './carrier.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = carrier({
  id: 'wasp', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  // One amidships, one aft that stands a foot and a half to port.
  lifts: [
    { z: 8.66, hw: 6.71, hd: 7.32, ch: 0.5 },
    { z: -89.98, x: 0.52, well: true, hw: 6.71, hd: 7.32, ch: 0.5 },
  ],
  // Her after lift is abaft her wires: aeroplanes are struck down by the one amidships.
  strike: 0,
  hangar: { y: 9.35, top: 15.37, z: [-97.9, 59.1], hw: 8.6, open: true, gallery: false, under: 9.05 },
  citadel: { z: [-49, 53], deck: 3.0, top: 3.4, foot: -2.6 },
  // Her deck is rolled down at both ends by her own plating, and carried on under it to meet it.
  ends: { aft: 0, fwd: 0, lap: [0.26, 0.44] },
});

export const { WORKS, LOA, BEAM, FD, HANGAR, FD_FWD, FD_AFT, SPOT, LIFTS, zAt, keelY, shellAt, fdY, LINES, MOUNT_SEATS, ISLAND, hangarSpots, stepDeck } = SHIP;
export const waspSurfaceY = SHIP.surfaceY;
export const buildWasp = () => SHIP.build();
export const waspParts = SHIP.parts;
