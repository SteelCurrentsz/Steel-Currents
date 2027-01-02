// Graf Zeppelin (Remodeled)
// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// KMS Graf Zeppelin, the only aircraft carrier Germany ever launched, drawn as she was to be
// finished in 1943: a cruiser's clipper bow open under the end of her flight deck, sixteen 15 cm
// in pairs behind round shields in recesses low on her quarters, her bulges, and to starboard
// one long low island, a ball director either end of it, her great flat funnel and her director
// tower between, all her 10.5 cm in line with it.
//
// Her hull, her sides with their boat bays, her island and every gun of hers were modelled in
// Blender (build/ships/grafzeppelin.py), cut for the game by build/prepare-grafzeppelin-hull.mjs,
// and are put together by carrier.js with her planking, her three lifts, her hangar and her air
// group, and her deck evolution.
import * as D from './grafzeppelinHull.data.js';
import { carrier } from './carrier.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = carrier({
  id: 'grafzeppelin', data: D,
  // In the Satsuma's colours and her look at full strength; her flight deck
  // planked, in the Satsuma's teak.
  paints: { ...SATSUMA_GEAR, flightDeck: 0x736c66 }, look: 'satsuma', weathered: true, lift: false,
  lifts: [
    { z: 57, hw: 6.5, hd: 7.0, ch: 0.5 },
    { z: -20.4, hw: 6.5, hd: 7.0, ch: 0.5 },
    { z: -88, hw: 6.5, hd: 7.0, ch: 0.5 },
  ],
  hangar: { y: 6.3, top: 12.7, z: [-105, 74.4], hw: 8.7, gallery: false, trunkHead: 0.25 },
  citadel: { z: [-70, 70], deck: 3.0, top: 3.4, foot: -2.8 },
  // Her deck is rolled over at both ends by her own plating, and carried on under it to meet it.
  ends: { aft: 0, fwd: 0, lap: [0.1, 0.1] },
});

export const { LOA, BEAM, FD, HANGAR, FD_FWD, FD_AFT, SPOT, LIFTS, zAt, keelY, shellAt, fdY, LINES, MOUNT_SEATS, ISLAND, hangarSpots, stepDeck } = SHIP;
export const grafZeppelinSurfaceY = SHIP.surfaceY;
export const buildGrafZeppelin = () => SHIP.build();
export const grafZeppelinParts = SHIP.parts;
