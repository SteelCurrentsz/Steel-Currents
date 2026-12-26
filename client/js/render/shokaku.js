// DONOTREDO: the Shōkaku is remade (Dec 2026 remake pass): her own model in the
// Satsuma's colours and look, the model's game traces and strays taken off,
// and checked (no holes, no misshapes, nothing extra; every mounting trains
// about its own seat). Leave her model and this file as they are.
//
// IJN Shōkaku, drawn from the owner's model of her.
//
// The first of the two fleet carriers the Imperial Japanese Navy built once
// it was free of the treaties: two hundred and fifty-seven metres, thirty-two
// thousand tonnes at full load, a flight deck over her hangars, three lifts
// down her centreline and an island well forward on her starboard side, with
// her funnels trunked out through her starboard side and curving down to the
// water. She and her sister Zuikaku were the best carriers Japan ever had;
// Shōkaku was at Pearl Harbor, the Coral Sea and Santa Cruz, and was
// torpedoed by the submarine Cavalla in the Philippine Sea in June 1944.
//
// Her hull, her island, her funnels, her galleries and her sponsons are the
// model -- "IJN CV SHOUKAKU 1960" by 全斗焕 (https://skfb.ly/o6w8T), under
// Creative Commons Attribution 4.0 -- cut by build/prepare-shokaku-hull.mjs
// (see build/kriss-hull.mjs), which takes the jets the model ranged on her
// deck off her, and painted in the Satsuma's colours; her twin 10 cm, her
// 40 mm and her 25 mm are the model's own, each training about its own seat.
// Put together by carrier.js with her planked runway, her three lifts cut
// through it, her hangar and her air group, and her deck evolution.
import * as D from './shokakuHull.data.js';
import { carrier } from './carrier.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = carrier({
  // How far her deck comes down at its ends, to meet the model's own.
  ends: { aft: 0.15, fwd: 0.15 },
  id: 'shokaku', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js);
  // her flight deck planked, as a Japanese carrier's was, in the Satsuma's teak.
  paints: { ...SATSUMA_GEAR, flightDeck: 0x736c66 }, look: 'satsuma', weathered: true, lift: false,
  lifts: [
    // No.1, forward, abaft her island.
    // (No.1 and No.3's trunks are the model's own: carrier.js's stood out
    // past their walls into her open gallery.)
    { z: 45.0, hw: 7.0, hd: 7.8, ch: 2.0, trunk: false },
    // No.2, amidships.
    { z: -17.0, hw: 6.5, hd: 6.5, ch: 1.6 },
    // And No.3, aft: the one that works her launches and recoveries.
    { z: -80.5, hw: 6.5, hd: 7.0, ch: 1.8, trunk: false },
  ],
  // Her upper hangar, under her flight deck.
  hangar: { y: 9.2, top: 13.8, z: [-92, 90], hw: 11.0 },
  // The belt, 165 mm abreast her magazines, and the armour deck over it,
  // under her lower hangar.
  citadel: { z: [-72, 76], deck: 3.65, top: 4.0, foot: -3.8 },
});

export const { LOA, BEAM, FD, HANGAR, FD_FWD, FD_AFT, SPOT, LIFTS, zAt, keelY, shellAt, fdY, LINES, MOUNT_SEATS, ISLAND, hangarSpots, stepDeck } = SHIP;
export const shokakuSurfaceY = SHIP.surfaceY;
export const buildShokaku = () => SHIP.build();
export const shokakuParts = SHIP.parts;
