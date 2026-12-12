// DONOTREDO: the Baltimore is remade (Dec 2026 remake pass): her own model in
// the Satsuma's colours and look, the model's game traces and strays taken
// off, and checked (no holes, no misshapes, nothing extra; every mounting
// trains about its own seat). Leave her model and this file as they are.
//
// USS Baltimore as she was in 1945, off KojfDiscord's model of her (CC BY
// 4.0, credited on the Credits screen), cut by
// build/prepare-baltimore2-hull.mjs: her three 8-inch triples, her six
// 5-inch/38 twins, her twelve quadruple Bofors and her twenty-four Oerlikons
// are the model's own. Her two catapults on her fantail are seaplaneFits.js's,
// on the turntables the model stands them on, and their Kingfishers.
//
// (The old sculpt's baltimoreHull.js stays only while the Massachusetts
// borrows its 5-inch from it.)
import * as D from './baltimore2Hull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'baltimore', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  // Her six-inch belt from No.3's barbette to No.1's, her armour deck over
  // it, and the barbettes of her turrets.
  armour: { citadel: [-60, 62], deck: 3.6, foot: -2.2, inset: 0.4, barbette: 3.4 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const baltimoreSurfaceY = SHIP.surfaceY;
export const buildBaltimore = () => SHIP.build();
/** Every piece of her and where it sits, for the tests. */
export const baltimoreParts = SHIP.parts;
