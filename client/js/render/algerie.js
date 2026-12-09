// DONOTREDO: the Algérie is remade (Dec 2026 remake pass): her own model in the
// Satsuma's colours and look, the model's game traces and strays taken off,
// and checked (no holes, no misshapes, nothing extra; every mounting trains
// about its own seat). Leave her model and this file as they are.
//
// Algérie, drawn from the owner's model of her.
//
// The best-protected treaty cruiser of any navy: eight 203 mm in four twins
// behind a 110 mm belt.
//
// Her hull, her upperworks and her mountings are the model -- "Algerie" by KojfDiscord,
// under Creative Commons Attribution 4.0 -- cut by build/prepare-algerie-hull.mjs
// (see build/kriss-hull.mjs), and put together by krissShip.js with her
// armour and her insides.
import * as D from './algerieHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'algerie', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  // Her belt over her machinery and her magazines, her armour deck over it,
  // and her barbettes.
  armour: { citadel: [-50, 58], deck: 5.8, foot: -2.6, inset: 0.5, barbette: 3.6 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const algerieSurfaceY = SHIP.surfaceY;
export const buildAlgerie = () => SHIP.build();
export const algerieParts = SHIP.parts;
