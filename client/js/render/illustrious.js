// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// HMS Illustrious, the first of the armoured carriers: her hangar a steel box under a
// three-inch flight deck, with four and a half inches at its sides -- fewer aircraft than an
// open-hangared carrier of her size, and a ship that could be hit and steam on. Her Swordfish
// crippled the Italian fleet at Taranto in November 1940; in January 1941 the Stukas hit her
// six times off Malta, and she got into Grand Harbour and away again.
//
// Her hull, her island and every gun of hers were modelled in Blender off the Admiralty's
// own drawings of her of November 1936, her profile, her flight deck, her bridges, her
// galleries and twelve sections (build/ships/illustrious.py), cut for the game by
// build/prepare-illustrious-hull.mjs, and are put together by carrier.js with her runway, her
// two lifts, her hangar and her air group, and her deck evolution.
import * as D from './illustriousHull.data.js';
import { carrier } from './carrier.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = carrier({
  id: 'illustrious', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js);
  // her armoured flight deck steel, in dark grey.
  paints: { ...SATSUMA_GEAR, flightDeck: 0x55595c }, look: 'satsuma', weathered: true, lift: false,
  // Forty-five feet by twenty-two, one before her island and one well abaft it, which works her launches.
  lifts: [
    { z: 70.41, hw: 3.38, hd: 6.89, ch: 0.3 },
    { z: -85.33, hw: 3.38, hd: 6.89, ch: 0.3 },
  ],
  // Her one hangar, 456 ft by 62 and sixteen feet high, under the flight deck.
  hangar: { y: 4.95, z: [-91.9, 77.0], hw: 9.4 },
  citadel: { z: [-74, 68], deck: 3.0, top: 3.4, foot: -3.2 },
  // Her deck is rolled down aft by her own plating.
  ends: { aft: 0, fwd: 0 },
});

export const { LOA, BEAM, FD, HANGAR, LIFTS, zAt, keelY, shellAt, fdY, LINES, MOUNT_SEATS, ISLAND, hangarSpots, stepDeck } = SHIP;
export const illustriousSurfaceY = SHIP.surfaceY;
export const buildIllustrious = () => SHIP.build();
export const illustriousParts = SHIP.parts;
