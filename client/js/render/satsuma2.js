// IJN Satsuma (the class `satsuma2`): the Shikishima lengthened aft for a
// fourth twin 51 cm turret -- eight guns where she has six.
//
// Her hull is the Yamato's model -- "Yamato" by vvmilleriii
// (https://skfb.ly/pzJ8Q), under Creative Commons Attribution 4.0 -- drawn
// to the Shikishima's length forward, broadened, and lengthened 22 m abaft
// her superstructure, with No.2's barbette drawn again there for her No.4,
// superfiring aft over No.3 (see build/prepare-satsuma2-hull.mjs and
// build/satsuma-reshape.mjs). She is cut from it into satsuma2Hull.data.js
// and drawn as it draws itself, satsuma2Skin.data.js.
//
// Everything on her is built as the Shikishima's is (satsuma.js): her four
// 51 cm twins, the owner's model of the turret, each on a barbette of her
// model's; her 100 mm and 40 mm on the Yamato's seats; and a 25 mm triple
// either side of the back of each turret roof. She does not carry the
// Shikishima's after 15.5 cm, which stood where her No.4 does.
import * as D from './satsuma2Hull.data.js';
import * as S from './satsuma2Skin.data.js';
import { skinOf } from './skin.js';
import { shikishimaShip, skinReady as gunReady } from './satsuma.js';

/** Her length forward, against the Yamato's: the Shikishima's. */
const KZ = 283 / 263;
/** How far she is lengthened, abaft where she is parted (her own metres, before centring again). */
const INSERT = 22, CUT = -56.4;
/** A length along the Yamato's citadel, in hers. */
const along = (z) => { const s = z * KZ; return (s < CUT ? s - INSERT : s) + INSERT / 2; };

const SKIN = skinOf(S);

const SHIP = shikishimaShip({
  id: 'satsuma2', data: D, skin: SKIN,
  // The Shikishima's belt from forward of No.1 to abaft No.3, run aft with
  // her lengthened after part; her deck, foot and barbettes hers.
  armour: { citadel: [along(-75), along(66)], deck: 3.2 * KZ, foot: -3.6 * KZ, inset: 1.6 * KZ, barbette: 6.2 * KZ },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const DRAUGHT = 11.4;
export const satsuma2SurfaceY = SHIP.surfaceY;
export const buildSatsuma2 = () => SHIP.build();
export const satsuma2Parts = SHIP.parts;
/** Once her pictures have come in (for a picture of her taken at once). */
export const skinReady = () => Promise.all([SKIN.ready(), gunReady()]);
