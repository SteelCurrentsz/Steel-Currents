// DONOTREDO: the Suzuya is remade (Dec 2026 remake pass): her own model in the
// Satsuma's colours and look, the model's game traces and strays taken off,
// and checked (no holes, no misshapes, nothing extra; every mounting trains
// about its own seat). Leave her model and this file as they are.
//
// IJN Suzuya off the owner's model -- "Japanese Light Cruiser 7-铃鹿（Suzuka）"
// by 全斗焕 (https://skfb.ly/owptP), under Creative Commons Attribution 4.0,
// credited on the game's Credits screen -- through build/kriss-hull.mjs: her
// hull, her bridge, her funnel, her masts, her rigging and every fitting on
// her as one mesh in the Satsuma's colours, and every mounting of hers that
// trains -- her four triple 155 mm turrets, her four twin 127 mm and her
// 25 mm twins, triples and singles -- cut free of her, each as the model drew
// it; and her four screws. (Her four quadruple banks of 610 mm tubes stay
// with her hull, as the model stows them.)
//
// The model is a World of Warships export (the Myōkō's hull, the Mogami's
// turrets): it names its pieces for what they are, and the nets and grilles
// it drew as flat sheets with a see-through picture over them come off by
// name. None of its pictures are used.
//
//   npm i --no-save meshoptimizer@0.22 sharp     (see build/sculpt-source.mjs)
//   node build/prepare-suzuya-hull.mjs
import { prepare } from './kriss-hull.mjs';
import { SATSUMA_PAINTS, inSatsuma, ijnPaint, BOOT } from './kriss-paints.mjs';
import { SHIP_CLASSES } from '../shared/ships.js';

const PI = Math.PI;
const CLS = SHIP_CLASSES.suzuya;
/** Bow first, starboard (-X) first: the order kriss-hull finds a kind's mountings in. */
const order = (mounts) => [...mounts].sort((a, b) => (Math.abs(b.z - a.z) > 1 ? b.z - a.z : a.x - b.x));
const rests = (mounts) => order(mounts).map((m) => m.rest ?? m.angle);
const aa = (piece) => CLS.aa.guns.find((g) => g.piece === piece).mounts;
// The model's pieces: her turrets (gunhouses and barrels, one piece for all
// four), her 127 mm twins (two pieces), and her 25 mm twins, triples and
// singles.
const MAIN = [38];
const HA = [39, 40];
const AA2 = [36];
const AA3 = [37];
const AA1 = [35];
// The tripod stays for her aerials on the roofs of Nos. 2 and 3, which train
// with them.
const STAY2 = { x: [-1.6, 1.6], y: [9.9, 15.6], z: [43.6, 46.6], hullToo: true };
const STAY3 = { x: [-1.6, 1.6], y: [10.7, 18.7], z: [-48.2, -45.4], hullToo: true };

await prepare({
  // Each turns on the middle of its ring in her hull (the ring survey, build/turn-audit.html):
  // seated at the middle of its foot, a gunhouse that overhangs aft swung off its ring.
  pivots: {main: [[0.0, 56.76], [0.0, 44.93], [0.0, -55.58], [0.0, -46.54]]},
  name: 'Suzuya', script: 'build/prepare-suzuya-hull.mjs',
  src: 'assets/models/japanese_light_cruiser_7-suzuka-maximum-compressed.glb',
  out: 'client/js/render/suzuyaHull.data.js',
  credit: '"Japanese Light Cruiser 7-铃鹿（Suzuka）" by 全斗焕 (https://skfb.ly/owptP), CC BY 4.0',
  // 200.6 m over all, the Mogamis' length -- within a metre of the length at
  // which the model's 11 m motor boats and 12 m cutters are their own sizes --
  // floated at her 6.3 m.
  // The blast bags go up with the barrels (kriss-hull `bagsUp`).
  bagsUp: true, // every gun kind
  loa: 200.6, draught: 6.3, bow: '+z',
  paints: SATSUMA_PAINTS, deckPaints: ['wood'],
  paint: inSatsuma((f) => (f.up && !f.kind && f.cy > 2 && f.cy < 12 && f.ny > 0.97 ? 'deck' : ijnPaint({ ...f, up: false }))),
  paintLines: [0, BOOT],
  deckFallback: 6, decimate: true, hullTris: 150000, mountTris: 8000, hullError: 0.004, amax: 2.0,
  // The nets and grilles the model drew as flat sheets with a see-through
  // picture over them, which drawn solid are black slabs.
  drop: [/net_alpha|grid_\d+_alpha/],
  floaters: {}, wireTubes: {}, innards: {}, wireCards: true,
  rigging: { y: 8 },
  kinds: {
    // Her four triple 155 mm turrets: two forward, No.2 superfiring, and two
    // aft, No.3 superfiring over No.4. The model draws all four as one piece,
    // the superfiring turrets' barrels lying over the roofs of the turrets
    // before them: each takes its gunhouse and its own barrels, and Nos. 2
    // and 3 the tripod stays for her aerials on their roofs, which train with
    // them.
    // (A piece is taken only if it lies wholly in one box, and the first box
    // it lies in takes it: each low turret's box ends under the barrels of
    // the one over it, and the superfiring turret's takes the rest.)
    main: { boxes: [
      { x: [-5, 5], y: [3, 9.3], z: [50.2, 70], nodes: MAIN },
      { x: [-5, 5], y: [3, 14], z: [35, 58], nodes: MAIN, also: [STAY2] },
      { x: [-5, 5], y: [3, 9.3], z: [-70, -50.2], nodes: MAIN },
      { x: [-5, 5], y: [3, 14], z: [-58, -35], nodes: MAIN, also: [STAY3] },
    ], gun: { guns: 3, minLen: 2, tris: 5000, barrelTris: 1500, rests: [0, 0, PI, PI],
      // On their barbettes' centres, as her arcs were surveyed about.
      pivots: [[-0.05, 56.125], [-0.05, 44.303], [0.002, -54.952], [0.053, -45.913]] } },
    // Her four twin 127 mm/40 Type 89, two a side abreast her funnel.
    sec: { auto: { nodes: HA, regions: [{}], size: [0, 8], minFaces: 100, gap: 0.3 },
      gun: { guns: 2, minLen: 1.0, tris: 2400, barrelTris: 400, rests: rests(CLS.secondary.mounts),
        test: (q) => q.pz1 - q.pz0 > 1.5 && q.py1 - q.py0 < 0.6 && q.px1 - q.px0 < 0.6 } },
    // Her 25 mm Type 96 twins, triples and singles.
    aa2: { auto: { nodes: AA2, regions: [{}], size: [0, 4], minFaces: 40, gap: 0.3 },
      gun: { whole: true, tris: 900, error: 0.01, rests: rests(aa('aa2')) } },
    aa3: { auto: { nodes: AA3, regions: [{}], size: [0, 4], minFaces: 40, gap: 0.3 },
      gun: { whole: true, tris: 1200, error: 0.01, rests: rests(aa('aa3')) } },
    aa1: { auto: { nodes: AA1, regions: [{}], size: [0, 3], minFaces: 40, gap: 0.3 },
      gun: { whole: true, tris: 500, error: 0.01, rests: rests(aa('aa1')) } },
    // Her four screws.
    screw: { auto: { names: 'propeller', regions: [{}], size: [0, 8], minFaces: 20, gap: 0.3 } },
  },
});
