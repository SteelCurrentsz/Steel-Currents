// DONOTREDO: the Yukikaze is remade (Dec 2026 remake pass): her own model in
// the Satsuma's colours and look, the model's game traces and strays taken
// off, and checked (no holes, no misshapes, nothing extra; every mounting
// trains about its own seat). Leave her model and this file as they are.
//
// IJN Yukikaze as she was in 1945, off KojfDiscord's model of her (CC BY 4.0,
// credited on the Credits screen), cut by build/prepare-yukikaze2-hull.mjs:
// her two 12.7 cm Type 3 twins (No.1 on her forecastle, No.3 on her
// quarterdeck), her two quadruple banks of 61 cm tubes, her five 25 mm
// triples and her fourteen singles are the model's own; so are her depth
// charge rails and throwers.
//
// (yukikazeHull.js and its data, the owner's old sculpts of her, stay only for
// the Satsuma, which borrows their 12.7 cm twin.)
import * as D from './yukikaze2Hull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const YUKIKAZE = krissShip({
  id: 'yukikaze', data: D,
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  // Her depth charge gear is her model's own: nothing drawn over it.
  gear: { model: true },
  // A destroyer's: no belt, a splinter deck over her machinery.
  armour: { citadel: [-24, 22], deck: 2.4, foot: -0.9, inset: 0.3 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = YUKIKAZE;
export const yukikazeSurfaceY = YUKIKAZE.surfaceY;
export const buildYukikaze = () => YUKIKAZE.build();
export const yukikazeCharges = () => YUKIKAZE.charges();
/** Every piece of her and where it sits, for the tests. */
export const yukikazeParts = () => YUKIKAZE.parts();
