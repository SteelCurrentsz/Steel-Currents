// DONOTREDO: the Massachusetts is remade (Dec 2026 remake pass): her sister's
// model in the Satsuma's colours and look, and checked (no holes, no
// misshapes, nothing extra; every mounting trains about its own seat). Leave
// her model and this file as they are.
//
// USS Massachusetts as the South Dakotas were in 1945, off kriss50's model of
// her sister the Alabama (CC BY 4.0, credited on the Credits screen), cut by
// build/prepare-massachusetts2-hull.mjs: her three 16-inch triples, her ten
// 5-inch/38 twins, her twelve quadruple Bofors (one on No.2's roof and one on
// No.3's) and her fifty-two Oerlikons are the model's own. Her two catapults
// on her fantail are seaplaneFits.js's, on the model's turntables, and their
// Kingfishers.
import * as D from './massachusetts2Hull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'massachusetts', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  // Her inclined belt from No.3's barbette to No.1's, her armour deck over
  // it, and the barbettes of her turrets.
  armour: { citadel: [-58, 56], deck: 3.0, foot: -6.0, inset: 0.6, barbette: 5.6 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const massachusettsSurfaceY = SHIP.surfaceY;
export const buildMassachusetts = () => SHIP.build();
/** Every piece of her and where it sits, for the tests. */
export const massachusettsParts = SHIP.parts;
