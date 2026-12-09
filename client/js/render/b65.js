// DONOTREDO: the B-65 is remade (Dec 2026 remake pass): her own model in the
// Satsuma's colours and look, the model's game traces and strays taken off,
// and checked (no holes, no misshapes, nothing extra; every mounting trains
// about its own seat). Leave her model and this file as they are.
//
// IJN B-65, drawn from the owner's model of her.
//
// The super cruiser the Imperial Navy designed in 1941 and never laid
// down: nine 31 cm in three triples and twelve 10 cm/65.
//
// Her hull, her upperworks and her mountings are the model -- "IJN Super heavy Cruiser KUMOTORI（くもとり/雲取）" by 全斗焕,
// under Creative Commons Attribution 4.0 -- cut by build/prepare-b65-hull.mjs
// (see build/kriss-hull.mjs), and put together by krissShip.js with her
// armour and her insides.
import * as D from './b65Hull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'b65', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  // Her belt over her machinery and her magazines, her armour deck over it,
  // and her barbettes.
  armour: { citadel: [-62, 72], deck: 4.4, foot: -3.4, inset: 0.5, barbette: 5.0 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const b65SurfaceY = SHIP.surfaceY;
export const buildB65 = () => SHIP.build();
export const b65Parts = SHIP.parts;
