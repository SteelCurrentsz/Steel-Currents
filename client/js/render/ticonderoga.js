// DONOTREDO: the Ticonderoga is remade (Dec 2026 remake pass): her own model in
// the Satsuma's colours and look, the model's strays taken off, and checked (no
// holes, no misshapes, nothing extra; every mounting trains about its own
// seat). Leave her model and this file as they are.
//
// The anti-aircraft light cruiser USS Ticonderoga, drawn from the owner's model
// of her.
//
// A light cruiser armed as the owner asked: six single Mk 71 203 mm guns,
// three forward and three aft, each three superfiring one over the next; six
// 76 mm dual-purpose singles, three a side, the gun the Leviathan carries; one
// Phalanx close-in weapon system on her centreline before her bridge; and a
// quintuple torpedo launcher a side abreast her after superstructure.
//
// Her hull, her superstructure, her masts and every gun and launcher of hers
// are the model -- "US CLAA Ticonderoga" by 全斗焕 (https://skfb.ly/oHFAG),
// under Creative Commons Attribution 4.0 -- cut by
// build/prepare-ticonderoga-hull.mjs (see build/kriss-hull.mjs) and put
// together by krissShip.js with her armour and her insides, in the Satsuma's
// colours and look; her Phalanx is the owner's own model of one (phalanx.js).
import * as D from './ticonderogaHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'ticonderoga', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  // Five inches of belt over her machinery and magazines, two of deck over
  // it, and the barbettes of her Mk 71s.
  armour: { citadel: [-60, 62], deck: 3.0, foot: -2.0, inset: 0.4, barbette: 2.2 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const ticonderogaSurfaceY = SHIP.surfaceY;
export const buildTiconderoga = () => SHIP.build();
export const ticonderogaParts = SHIP.parts;
