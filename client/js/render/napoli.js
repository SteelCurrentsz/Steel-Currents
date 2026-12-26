// DONOTREDO: the Napoli is remade (Dec 2026 remake pass): her own model in the
// Satsuma's colours and look, the model's game traces and strays taken off,
// and checked (no holes, no misshapes, nothing extra; every mounting trains
// about its own seat). Leave her model and this file as they are.
//
// RN Napoli, drawn from the owner's model of her.
//
// The super cruiser the Regia Marina drew and never laid down: nine
// 254 mm in three triples, eight 135 mm and six stabilised 90 mm.
//
// Her hull, her upperworks and her mountings are the model -- "Napoli" by SB-129,
// under Creative Commons Attribution 4.0 -- cut by build/prepare-napoli-hull.mjs
// (see build/kriss-hull.mjs), and put together by krissShip.js with her
// armour and her insides.
import * as D from './napoliHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'napoli', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  // Her belt over her machinery and her magazines, her armour deck over it,
  // and her barbettes.
  armour: { citadel: [-70, 60], deck: 4.2, foot: -2.8, inset: 0.5, barbette: 4.6 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const napoliSurfaceY = SHIP.surfaceY;
export const buildNapoli = () => SHIP.build();
export const napoliParts = SHIP.parts;
