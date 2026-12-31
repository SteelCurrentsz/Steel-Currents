// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// HMS Implacable, the last design of the armoured carriers, as she was after the war: her bow
// plated up in one sweep to a square-ended flight deck, eight twin 4.5-inch at the deck's four
// corners, sextuple Bofors before her island and along her port side, and to starboard the island
// with two glazed bridges round its fore end and four galleries of light guns hung outboard of it.
//
// Her hull, her sides with their galleries and boats, her island and every gun of hers were
// modelled in Blender (build/ships/implacable.py), cut for the game by
// build/prepare-implacable-hull.mjs, and are put together by carrier.js with her runway, her two
// lifts, her hangar and her air group, and her deck evolution.
import * as D from './implacableHull.data.js';
import { carrier } from './carrier.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = carrier({
  // Her deck is rolled over at both ends by her own plating.
  ends: { aft: 0, fwd: 0 },
  id: 'implacable', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js);
  // her armoured flight deck steel, in dark grey.
  paints: { ...SATSUMA_GEAR, flightDeck: 0x55595c }, look: 'satsuma', weathered: true, lift: false,
  lifts: [
    // Her forward lift, 45 ft by 33, ahead of her island.
    { z: 58, hw: 5.0, hd: 6.85, ch: 0.5 },
    // And her after lift, 45 ft by 22: the one that works her launches.
    { z: -76, hw: 3.35, hd: 6.85, ch: 0.4 },
  ],
  // Her upper hangar, 458 ft by 62 under the flight deck.
  hangar: { y: 7.65, z: [-83.2, 72], hw: 9.4 },
  citadel: { z: [-76, 72], deck: 3.0, top: 3.4, foot: -3.2 },
});

export const { LOA, BEAM, FD, HANGAR, LIFTS, zAt, keelY, shellAt, fdY, LINES, MOUNT_SEATS, ISLAND, hangarSpots, stepDeck } = SHIP;
export const implacableSurfaceY = SHIP.surfaceY;
export const buildImplacable = () => SHIP.build();
export const implacableParts = SHIP.parts;
