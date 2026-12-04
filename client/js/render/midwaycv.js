// USS Midway (CVB-41), drawn from the owner's model of her.
//
// The first of the big carriers: an armoured flight deck on a hull too
// broad for the Panama Canal, her 5"/54 singles along her galleries, two
// centreline lifts and one at her deck edge.
//
// Her hull, her island and her guns are the model -- "USS Midway" by
// shangus930, under Creative Commons Attribution 4.0 -- cut by
// build/prepare-midwaycv-hull.mjs (see build/kriss-hull.mjs), and put
// together by carrier.js with her runway, her lifts, her hangar and her air
// group, and her deck evolution. (midway.js is the battle.)
import * as D from './midwaycvHull.data.js';
import { carrier } from './carrier.js';

const SHIP = carrier({
  id: 'midwaycv', data: D,
  paints: { steel: 0x7a828c, steelDark: 0x4d545c, deckSteel: 0x3e4856 },
  lifts: [
    // Her forward lift, and her after one, which works her launches.
    { z: 98, hw: 8.0, hd: 8.0, ch: 0.6 },
    { z: -96, hw: 8.0, hd: 8.0, ch: 0.6 },
    // And her deck-edge lift, to port amidships.
    { x: 24.0, z: 8, hw: 4.0, hd: 9.0, ch: 0.3 },
  ],
  hangar: { y: 7.8, z: [-125, 120], hw: 13 },
  citadel: { z: [-95, 95], deck: 3.4, top: 3.8, foot: -3.6 },
});

export const { LOA, BEAM, FD, HANGAR, FD_FWD, FD_AFT, SPOT, LIFTS, zAt, keelY, shellAt, fdY, LINES, MOUNT_SEATS, ISLAND, hangarSpots, stepDeck } = SHIP;
export const midwaycvSurfaceY = SHIP.surfaceY;
export const buildMidwayCV = () => SHIP.build();
export const midwaycvParts = SHIP.parts;
