// USS Iowa, drawn from the owner's model of her.
//
// The name ship of the fast battleships: nine 16-inch in three triple
// turrets, twenty 5"/38 in ten twins, and thirty-three knots on two hundred
// and seventy metres.
//
// Her hull, her upperworks and her mountings are the model -- "USS Missouri (World of Warships)" by KojfDiscord (her sister Missouri),
// under Creative Commons Attribution 4.0 -- cut by build/prepare-iowa-hull.mjs
// (see build/kriss-hull.mjs), and put together by krissShip.js with her
// armour and her insides. She wears a dazzle in the Tillman's colours
// (build/iowa-camo.mjs), and her two catapults and their Kingfishers, which
// the model never drew, are fitted by seaplaneFits.js.
// iowa.js, her own hull lofted through her lines, is what she was drawn as
// before; it is kept for the tests of it, and this is what the game draws.
import * as D from './iowaHull.data.js';
import { krissShip } from './krissShip.js';

const SHIP = krissShip({
  id: 'iowa', data: D,
  // In her dazzle in the Tillman's colours (build/iowa-camo.mjs); what is
  // built for her here, her pale grey and her navy blue.
  paints: { steel: 0x8a9ba4, steelDark: 0x3e4b57, gun: 0x8a9ba4, gunDark: 0x3e4b57, deckDark: 0x2f3a44 },
  // Lifted to the Tillman's own lightness, so the two read alike: her
  // plating's map darkens her paint where the Tillman's pictures do not.
  lift: 0.12,
  // Her belt over her machinery and her magazines, her armour deck over it,
  // and her barbettes. The armour deck under her main deck at its lowest
  // (4.26 m abaft Turret II and about Turret III): laid at 4.6 m it stood
  // through her deck in pale wedges beside her turrets.
  armour: { citadel: [-80, 70], deck: 3.7, foot: -4.6, inset: 0.5, barbette: 6.0 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const iowaSurfaceY = SHIP.surfaceY;
export const buildIowaModel = () => SHIP.build();
export const iowaParts = SHIP.parts;
