// DONOTREDO: the Mutsu is remade (Dec 2026 remake pass): her own model in the
// Satsuma's colours and look, the model's strays taken off, and checked (no
// holes, no misshapes, nothing extra; every mounting trains about its own
// seat). Leave her model and this file as they are.
//
// IJN Mutsu, drawn from the owner's model of her.
//
// Two hundred and sixteen metres of Japanese battleship: eight
// forty-one-centimetre guns in four twin turrets -- the first sixteen-inch
// guns on any battleship in the world -- twenty 14 cm in casemates along her
// sides, and twenty-five knots on thirty-nine thousand tonnes. She and her
// sister Nagato were the Combined Fleet's pride between the wars, and the
// Washington Treaty was nearly written round her: she was all but finished
// when it was signed, and Japan would not give her up.
//
// Her hull, her upperworks and every gun of hers are the model -- "Japanese
// Battleship Mutsu" by kriss50 (https://skfb.ly/ptQvY), under Creative
// Commons Attribution 4.0 -- cut by build/prepare-mutsu-hull.mjs (see
// build/kriss-hull.mjs), and put together by krissShip.js with her armour and
// her insides.
import * as D from './mutsuHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'mutsu', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  // Her 305 mm belt from No.4's barbette to No.1's, her armour deck over it,
  // and her barbettes.
  armour: { citadel: [-72, 62], deck: 2.2, foot: -3.0, inset: 0.6, barbette: 5.2 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const mutsuSurfaceY = SHIP.surfaceY;
export const buildMutsu = () => SHIP.build();
export const mutsuParts = SHIP.parts;
export const mutsuGunPiece = SHIP.gunPiece;
