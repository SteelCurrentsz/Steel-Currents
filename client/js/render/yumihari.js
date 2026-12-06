// IJN Yumihari, drawn off the Kongo's model made over.
//
// The Kongo's hull -- "IJN Kongo" by oiopu (https://skfb.ly/o88Sz), under
// Creative Commons Attribution 4.0 -- lengthened to 250 m and made a little
// wider, her superstructure taken off her and her four turrets grown for
// 41 cm twins in place of her 35.6 cm (build/prepare-yumihari-hull.mjs), put
// together by krissShip.js with her armour and her insides, in the Satsuma's
// colours and her look, as the Kongo is.
import * as D from './yumihariHull.data.js';
import { krissShip } from './krissShip.js';

const SHIP = krissShip({
  id: 'yumihari', data: D,
  paints: { steel: 0x6b6d73, steelDark: 0x4e5055, gun: 0x6b6d73, gunDark: 0x4e5055, deckDark: 0x736c66 },
  look: 'satsuma', weathered: true, lift: false,
  // Her belt from No.1's barbette to No.4's, as the Kongo's, her armour deck
  // over it, and the barbettes of her four turrets.
  armour: { citadel: [-77, 66], deck: 4.0, foot: -3.0, inset: 0.6, barbette: 4.9 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const yumihariSurfaceY = SHIP.surfaceY;
export const buildYumihari = () => SHIP.build();
export const yumihariParts = SHIP.parts;
