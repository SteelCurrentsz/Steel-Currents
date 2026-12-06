// IJN Kongo, drawn from the owner's model of her.
//
// The last capital ship built for Japan abroad, as she was in 1942 after her
// two rebuildings: a fast battleship of 222 metres, eight 35.6 cm/45 in four
// twin turrets -- No.1 and No.2 forward, No.3 abaft her mainmast and No.4 on
// her quarterdeck -- fourteen 15.2 cm in casemates in her side, four twin
// 12.7 cm, twin 25 mm and 13.2 mm about her pagoda and her funnels, and a
// catapult on her centreline between No.3 and No.4.
//
// Her hull, her pagoda, her funnels and her mainmast, her turrets and every
// gun of hers are the model -- "IJN Kongo" by oiopu
// (https://skfb.ly/o88Sz),
// under Creative Commons Attribution 4.0 -- cut by
// build/prepare-kongo-hull.mjs (see build/kriss-hull.mjs), and put together
// by krissShip.js with her armour and her insides, in the Satsuma's colours
// and her look (satsumaLook.js): her weathered plating and her teak.
//
// Her catapult is the model's girder taken off her and one that trains
// drawn in its place, a Jake on its car (seaplaneFits.js).
import * as D from './kongoHull.data.js';
import { krissShip } from './krissShip.js';

const SHIP = krissShip({
  id: 'kongo', data: D,
  paints: { steel: 0x6b6d73, steelDark: 0x4e5055, gun: 0x6b6d73, gunDark: 0x4e5055, deckDark: 0x736c66 },
  // In the Satsuma's look at its full strength, her paint the shade it is
  // (not lightened as a dark ship's is).
  look: 'satsuma', weathered: true, lift: false,
  // Her belt from No.1's barbette to No.4's, her armour deck over it, and
  // the barbettes of her four turrets.
  armour: { citadel: [-72, 66], deck: 4.0, foot: -3.0, inset: 0.6, barbette: 4.4 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const kongoSurfaceY = SHIP.surfaceY;
export const buildKongo = () => SHIP.build();
export const kongoParts = SHIP.parts;
