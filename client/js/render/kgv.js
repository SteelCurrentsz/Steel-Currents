// DONOTREDO: the King George V is remade (Dec 2026): the Lion's model, her
// successor's, in the Satsuma's colours and look, with the King George V's
// own armament. Leave her model and this file as they are.
//
// HMS King George V, the first of the five of her class and the Home Fleet's
// flagship when it caught Bismarck.
//
// Her hull, her upperworks, her 5.25-inch twins and her pom-poms are the
// model of HMS Lion -- "HMS Lion (War Thunder) Sky Odyssey" by KojfDiscord,
// under Creative Commons Attribution 4.0 -- brought to her length and cut by
// build/prepare-kgv2-hull.mjs (see build/kriss-hull.mjs). Her 14-inch, the
// quadruple A and Y and the twin B, and her Bofors and Oerlikons are the
// owner's sculpts of them, the game's own, in the Satsuma's paints; all put
// together by krissShip.js with her armour and her insides.
import * as D from './kgv2Hull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'kgv', data: D,
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  // Her belt from abaft Y's barbette to forward of A's, her armour deck over
  // it, and her barbettes.
  armour: { citadel: [-67, 56], deck: 5.6, foot: -3.6, inset: 0.5, barbette: 5.6 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const kgvSurfaceY = SHIP.surfaceY;
export const buildKgv = () => SHIP.build();
export const kgvParts = SHIP.parts;
