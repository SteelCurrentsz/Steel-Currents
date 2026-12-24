// DONOTREDO: the Matsu is remade (Dec 2026 remake pass): her own model in
// the Satsuma's colours and look, the model's game traces and strays taken
// off, and checked (no holes, no misshapes, nothing extra; every mounting
// trains about its own seat). Leave her model and this file as they are.
//
// IJN Matsu as she was in 1944, off KojfDiscord's model of her (CC BY 4.0,
// credited on the Credits screen), cut by build/prepare-matsu-hull.mjs: her
// single 12.7 cm in its shield forward (`main1`, the piece on her No.1 in
// ships.js) and her open twin aft, her bank of four 61 cm tubes, her four 25 mm
// triples and her thirteen singles are the model's own; so are her depth
// charge rails and throwers.
import * as D from './matsuHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const MATSU = krissShip({
  id: 'matsu', data: D,
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  // Her depth charge gear is her model's own: nothing drawn over it.
  gear: { model: true },
  // A destroyer's: no belt, a splinter deck over her machinery.
  armour: { citadel: [-20, 18], deck: 2.0, foot: -0.8, inset: 0.3 },
  // Her bridge structure as her model draws it: a deckhouse on her forecastle
  // deck, and the wheelhouse over it. Only the forward half of that is a shut
  // room: abaft z 21 her sides are open over the sills.
  house: {
    cabins: { z: [16.7, 25.3], y: [4.5, 6.76], half: 1.45, bulkheads: [19.4, 22.4] },
    bridge: { z: 21.42, floor: 7.23, half: 1.8, close: 0.52 },
  },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = MATSU;
export const matsuSurfaceY = MATSU.surfaceY;
export const buildMatsu = () => MATSU.build();
export const matsuCharges = () => MATSU.charges();
/** Every piece of her and where it sits, for the tests. */
export const matsuParts = () => MATSU.parts();
