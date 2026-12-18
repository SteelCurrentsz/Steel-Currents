// DONOTREDO: the Illustrious is remade (Dec 2026 remake pass): her own model in the
// Satsuma's colours and look, the model's game traces and strays taken off,
// and checked (no holes, no misshapes, nothing extra; every mounting trains
// about its own seat). Leave her model and this file as they are.
//
// HMS Illustrious, drawn from the owner's model of her.
//
// The first of the armoured carriers: her hangar a steel box under a
// three-inch flight deck, with four and a half inches at its sides -- fewer
// aircraft than an open-hangared carrier of her size, and a ship that could
// be hit and steam on. Her Swordfish crippled the Italian fleet at Taranto in
// November 1940; in January 1941 the Stukas hit her six times off Malta and
// she got into Grand Harbour and away again. She flew fifty-seven aircraft.
//
// Her hull, her island and her guns are the model -- "CV HMS Illustrious (War
// Thunder)" by KojfDiscord, under Creative Commons Attribution 4.0 -- cut by
// build/prepare-illustrious-hull.mjs (see build/kriss-hull.mjs), and put
// together by carrier.js with her runway, her two lifts -- the forward one
// ahead of her island and the after one, which works her launches -- her
// hangar and her air group, and her deck evolution.
import * as D from './illustriousHull.data.js';
import { carrier } from './carrier.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = carrier({
  id: 'illustrious', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js);
  // her armoured flight deck steel, in dark grey.
  paints: { ...SATSUMA_GEAR, flightDeck: 0x55595c }, look: 'satsuma', weathered: true, lift: false,
  lifts: [
    // Her forward lift, 45 ft by 22, ahead of her island.
    { z: 60, hw: 3.35, hd: 6.85, ch: 0.4 },
    // And her after lift, 45 ft by 22: the one that works her launches.
    { z: -70, hw: 3.35, hd: 6.85, ch: 0.4 },
  ],
  // Her one hangar, 458 ft by 62 and sixteen feet high, under the flight deck.
  hangar: { y: 6.6, z: [-76, 68], hw: 9.4 },
  citadel: { z: [-74, 68], deck: 3.0, top: 3.4, foot: -3.2 },
  // Her insides a metre further in at her bow, where her anchors hang.
  insideInset: [[90, 118, 1.0]],
});

export const { LOA, BEAM, FD, HANGAR, LIFTS, zAt, keelY, shellAt, fdY, LINES, MOUNT_SEATS, ISLAND, hangarSpots, stepDeck } = SHIP;
export const illustriousSurfaceY = SHIP.surfaceY;
export const buildIllustrious = () => SHIP.build();
export const illustriousParts = SHIP.parts;
