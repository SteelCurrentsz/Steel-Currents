// donotredo: the Satsuma is finished and checked (no holes, no misshapes,
// nothing extra). Leave her model and this file as they are when the ships
// are redone before release.
//
// IJN Satsuma (the class `satsuma2`): the Shikishima lengthened aft for a
// fourth twin 51 cm turret -- eight guns where she has six.
//
// Her hull is the Yamato's model -- "Yamato" by vvmilleriii
// (https://skfb.ly/pzJ8Q), under Creative Commons Attribution 4.0 -- drawn
// to the Shikishima's length forward, broadened, and lengthened 25.2 m abaft
// her after 15.5 cm, with No.2's barbette drawn again there for her No.4,
// superfiring aft over No.3 (see build/prepare-satsuma2-hull.mjs and
// build/satsuma-reshape.mjs). She is cut from it into satsuma2Hull.data.js
// and drawn as it draws itself, satsuma2Skin.data.js.
//
// Everything on her is built as the Shikishima's is (satsuma.js): her four
// 51 cm twins, the owner's model of the turret, each on a barbette of her
// model's; her two 15.5 cm triples, fore and aft of her superstructure; her
// 100 mm and 40 mm on the Yamato's seats; and a 25 mm triple either side of
// the back of each turret roof. Over her tower's own radars, the model's
// Type 21 and Type 22, she carries a bigger set on the roof of her tower:
// a Type 21 Kai 3 air-search array, standing on two posts at its fore edge.
import * as D from './satsuma2Hull.data.js';
import * as S from './satsuma2Skin.data.js';
import * as THREE from '../../../vendor/three.module.js';
import { skinOf } from './skin.js';
import { typeTwentyOne } from './ijnguns.js';
import { shikishimaShip, skinReady as gunReady } from './satsuma.js';

/** Her length forward, against the Yamato's: the Shikishima's. */
const KZ = 283 / 263;
/** How far she is lengthened, abaft where she is parted (her own metres, before centring again). */
const INSERT = 25.2, CUT = -55.6;
/** A length along the Yamato's citadel, in hers. */
const along = (z) => { const s = z * KZ; return (s < CUT ? s - INSERT : s) + INSERT / 2; };

const SKIN = skinOf(S);

const SHIP = shikishimaShip({
  id: 'satsuma2', data: D, skin: SKIN,
  // Her 25 mm triples at their own size, as the Shikishima's are; her secondary
  // gunhouses keep hers, for the longer 20.3 cm they carry.
  // (They lie trained abeam, so her breadth's stretch is along their barrels.)
  trueSize: { aa2: [1 / KZ, 10.4 / 11.4, 38.9 / 44] },
  // The Shikishima's belt from forward of No.1 to abaft No.3, run aft with
  // her lengthened after part; her deck, foot and barbettes hers.
  armour: { citadel: [along(-75), along(66)], deck: 3.2 * KZ, foot: -3.6 * KZ, inset: 1.6 * KZ, barbette: 6.2 * KZ },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const DRAUGHT = 11.4;
export const satsuma2SurfaceY = SHIP.surfaceY;
/** Her tower roof (her metres): where the Kai 3 array stands on it. */
const ROOF = { y: 45.3, z: 12.1 }, KAI = { w: 4.4, h: 2.4, post: 0.6 };
function kaiThree(g, ctx) {
  const y = ROOF.y + KAI.post + KAI.h / 2;
  typeTwentyOne(g, ctx.M, 0, y, ROOF.z, 0, KAI.w, KAI.h);
  const post = new THREE.BoxGeometry(0.14, KAI.post + 0.1, 0.14);
  for (const x of [-KAI.w / 2 + 0.3, KAI.w / 2 - 0.3]) {
    const m = new THREE.Mesh(post, ctx.M.steelDark);
    m.position.set(x, ROOF.y + (KAI.post + 0.1) / 2, ROOF.z);
    g.add(m);
  }
}
export const buildSatsuma2 = () => SHIP.build(kaiThree);
export const satsuma2Parts = SHIP.parts;
/** Once her pictures have come in (for a picture of her taken at once). */
export const skinReady = () => Promise.all([SKIN.ready(), gunReady()]);
