// IJN Nagato, drawn from the owner's model of her.
//
// The name ship of the first battleships in the world to carry sixteen-inch
// guns, as she fought in 1944 after her rebuilding of 1934-36: eight 41 cm in
// four twin turrets, eighteen 14 cm in casemates, four twin 12.7 cm and her
// 25 mm, her two funnels trunked into one, her pagoda, her bulges and her
// lengthened stern. She was at Leyte Gulf, and she was the only Japanese
// battleship still afloat at the surrender.
//
// Her hull, her upperworks and every gun of hers are the model -- "IJN Nagato
// (War Thunder) Spearhead" by KojfDiscord, under Creative Commons Attribution
// 4.0 -- cut by build/prepare-nagato-hull.mjs (see build/kriss-hull.mjs), and
// put together by krissShip.js with her armour and her insides.
import * as D from './nagatoHull.data.js';
import { krissShip } from './krissShip.js';

const SHIP = krissShip({
  id: 'nagato', data: D,
  paints: { steel: 0x6e7175, steelDark: 0x4d5155, gun: 0x6e7175, gunDark: 0x4d5155, deckDark: 0x6b5242 },
  // Her belt from abaft No.4's barbette to forward of No.1's, her armour deck
  // over it, and her barbettes.
  armour: { citadel: [-74, 72], deck: 3.0, foot: -3.4, inset: 0.8, barbette: 5.6 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const nagatoSurfaceY = SHIP.surfaceY;
export const buildNagato = () => SHIP.build();
export const nagatoParts = SHIP.parts;
export const nagatoGunPiece = SHIP.gunPiece;
