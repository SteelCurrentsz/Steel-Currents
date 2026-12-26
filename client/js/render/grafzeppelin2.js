// DONOTREDO: the Graf Zeppelin is remade (Dec 2026 remake pass): her own model in
// the Satsuma's colours and look, the model's parked aircraft taken off, and
// checked (no holes, no misshapes, nothing extra; every mounting trains about
// its own seat). Leave her model and this file as they are.
//
// KMS Graf Zeppelin, drawn from "German Graf Zeppelin Aircraft Carrier" by
// Mixmamo.studio (https://skfb.ly/pBIKp), under Creative Commons Attribution
// 4.0, credited on the game's Credits screen -- cut by
// build/prepare-grafzeppelin2-hull.mjs (see build/kriss-hull.mjs), and put
// together by carrier.js with her runway, her lifts, her hangar and her air
// group, and her deck evolution.
import * as D from './grafzeppelin2Hull.data.js';
import { carrier } from './carrier.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = carrier({
  id: 'grafzeppelin', data: D,
  // In the Satsuma's colours and her look at full strength; her flight deck
  // planked, in the Satsuma's teak.
  paints: { ...SATSUMA_GEAR, flightDeck: 0x736c66 }, look: 'satsuma', weathered: true, lift: false,
  lifts: [
    { z: 58, hw: 6.5, hd: 7.0, ch: 0.5 },
    { z: 14, hw: 6.5, hd: 7.0, ch: 0.5 },
    { z: -40, hw: 6.5, hd: 7.0, ch: 0.5 },
  ],
  // Her deckhead under the top of her side plating (15.1 m), and her gallery
  // deck's wall is the model's own (6.4 m out, inside where carrier.js stood
  // one): it stood out through her open starboard gallery under her island.
  // Her lifts' trunks stop under the top of that plating too.
  hangar: { y: 8.3, top: 15.0, z: [-85, 95], hw: 8.0, gallery: false, trunkHead: 0.25 },
  citadel: { z: [-70, 70], deck: 3.0, top: 3.4, foot: -2.8 },
});

export const { LOA, BEAM, FD, HANGAR, FD_FWD, FD_AFT, SPOT, LIFTS, zAt, keelY, shellAt, fdY, LINES, MOUNT_SEATS, ISLAND, hangarSpots, stepDeck } = SHIP;
export const grafZeppelinSurfaceY = SHIP.surfaceY;
export const buildGrafZeppelin = () => SHIP.build();
export const grafZeppelinParts = SHIP.parts;
