// IJN Hyuga, the battlecarrier, drawn from the owner's model of her.
//
// The Ise's sister as rebuilt in 1943: her two after turrets taken off and a
// hangar and a flight deck built over her quarter in their place, her
// aircraft thrown off two catapults on sponsons abreast No.4. Eight 35.6 cm
// in four twins -- two forward and two amidships facing aft -- eight twin
// 12.7 cm, and 25 mm and rocket launchers all along her flight deck.
//
// Her hull, her pagoda, her funnel, her mainmast and her flight deck, her
// turrets and her guns are the model -- "Ise-class battleship" by kriss50
// (https://skfb.ly/ptM6K), under Creative Commons Attribution 4.0 -- cut by
// build/prepare-hyuga-hull.mjs (see build/kriss-hull.mjs), and put together
// by krissShip.js with her armour and her insides, in the Satsuma's
// colours and her look (satsumaLook.js).
//
// The model draws her hull in sections -- forward, her quarter, and her
// bulges over the citadel in three lengths -- butted together and not
// welded; where the edges do not meet, a bulkhead closes the slit
// (seams.js).
import * as D from './hyugaHull.data.js';
import { krissShip } from './krissShip.js';
import { satsumaGuns } from './yamatoGuns.js';
import { seamPlates, rod } from './seams.js';

const SHIP = krissShip({
  id: 'hyuga', data: D,
  paints: { steel: 0x4c4f5a, steelDark: 0x383a43, gun: 0x4c4f5a, gunDark: 0x383a43, deckDark: 0x67594a },
  look: 'satsuma',
  // Her 12.7 cm twins and her 25 mm triples: the Satsuma's own, textured as
  // her model draws them (yamatoGuns.js).
  own: { light: satsumaGuns },
  // Her belt from forward of No.1 to abaft No.4, her armour deck over it,
  // and the barbettes of her four turrets.
  armour: { citadel: [-30, 68], deck: 4.4, foot: -3.0, inset: 0.6, barbette: 4.4 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const hyugaSurfaceY = SHIP.surfaceY;
/** Where one section of her plating meets the next. */
export const SEAMS = [64.98, 22.43, 17.06, -31.1];
/** The Satsuma's colours for her shell, as build/kriss-paints.mjs paints it. */
export const SHELL = { bottom: 0x5c3427, boot: 0x17181b, side: 0x4c4f5a };
/** Her mainmast yard's two raked arms, from the mast out and down. */
const LIFTS = [[[3.5, 39.95, -42.62], [0.08, 42.15, -42.62]], [[-3.5, 39.95, -42.62], [-0.08, 42.15, -42.62]]];
export const buildHyuga = () => SHIP.build((g, ctx) => {
  seamPlates(g, ctx, SEAMS, SHELL);
  for (const [a, b] of LIFTS) rod(g, ctx.M.steelDark, a, b, 0.07);
});
export const hyugaParts = SHIP.parts;
