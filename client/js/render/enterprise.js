// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// USS Enterprise, CV-6: the Big E, second of the three Yorktowns, laid down at Newport News
// in 1934, at Midway, the Eastern Solomons, Santa Cruz and Guadalcanal, and by the end of 1942
// the only American carrier still in the fight. She is drawn as Puget Sound sent her back
// late in 1943 and as she fought through the spring of 1944: blistered, eight open 5-inch at
// the corners of her flight deck, six quadruple and eight twin Bofors, fifty Oerlikons.
//
// Her hull, her island and every gun of hers were modelled in Blender off her own moulded
// offsets, the Navy's booklet of general plans of her class and her photographs of 1943 and
// 1944 (build/ships/enterprise.py), cut for the game by build/prepare-enterprise-hull.mjs, and
// are put together by carrier.js with her planking, her three lifts, her hangar and her air
// group, and her deck evolution.
import * as D from './enterpriseHull.data.js';
import { carrier } from './carrier.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = carrier({
  id: 'enterprise', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  // The middle one stands seven and a half feet to starboard of her centreline, abaft her island.
  lifts: [
    { z: 81.31, hw: 7.50, hd: 6.77, ch: 0.5 },
    { z: -26.10, x: -2.33, well: true, hw: 6.81, hd: 7.50, ch: 0.5 },
    { z: -98.95, hw: 6.95, hd: 7.44, ch: 0.5 },
  ],
  // Her after lift is abaft her wires: aeroplanes are struck down by the one amidships.
  strike: 1,
  hangar: { y: 7.65, top: 13.11, z: [-106.5, 91.4], hw: 9.6, open: true, gallery: false, under: 7.35 },
  citadel: { z: [-73, 69], deck: 3.0, top: 3.4, foot: -3.2 },
  // Her deck is rolled down at both ends by her own plating, and carried on under it to meet it.
  ends: { aft: 0, fwd: 0, lap: [0.25, 0.32] },
});

export const { WORKS, LOA, BEAM, FD, HANGAR, FD_FWD, FD_AFT, SPOT, LIFTS, zAt, keelY, shellAt, fdY, LINES, MOUNT_SEATS, ISLAND, hangarSpots, stepDeck } = SHIP;
export const enterpriseSurfaceY = SHIP.surfaceY;
export const buildEnterprise = () => SHIP.build();
export const enterpriseParts = SHIP.parts;
