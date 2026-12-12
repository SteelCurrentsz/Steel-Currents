// DONOTREDO: the Yodo is remade (Dec 2026 remake pass): her own model in the
// Satsuma's colours and look, the model's game traces and strays taken off,
// and checked (no holes, no misshapes, nothing extra; every mounting trains
// about its own seat). Leave her model and this file as they are.
//
// IJN Yodo off the owner's model -- "Japanese Light Cruiser X-九头龙（Kuzuryu）"
// by 全斗焕 (https://skfb.ly/owptS), under Creative Commons Attribution 4.0,
// credited on the game's Credits screen -- through build/kriss-hull.mjs: her
// hull, her bridge, her funnels, her masts, her rigging and every fitting on
// her as one mesh in the Satsuma's colours, and every mounting of hers that
// trains -- her four triple turrets, her six twin high-angle mountings, her
// twenty twin 40 mm and her twenty 25 mm -- cut free of her, each as the
// model drew it; and her four screws. (Her four quadruple banks of 610 mm tubes stay
// with her hull, as the model stows them.)
//
// The model is a World of Warships export (the Zaō's hull): it names its
// pieces for what they are, and the nets and grilles it drew as flat sheets
// with a see-through picture over them come off by name. None of its
// pictures are used.
//
//   npm i --no-save meshoptimizer@0.22 sharp     (see build/sculpt-source.mjs)
//   node build/prepare-yodo-hull.mjs
import { prepare } from './kriss-hull.mjs';
import { SATSUMA_PAINTS, inSatsuma, ijnPaint, BOOT } from './kriss-paints.mjs';
import { SHIP_CLASSES } from '../shared/ships.js';

const PI = Math.PI;
const CLS = SHIP_CLASSES.yodo;
/** Bow first, starboard (-X) first: the order kriss-hull finds a kind's mountings in. */
const order = (mounts) => [...mounts].sort((a, b) => (Math.abs(b.z - a.z) > 1 ? b.z - a.z : a.x - b.x));
const rests = (mounts) => order(mounts).map((m) => m.rest ?? m.angle);
const aa = (piece) => CLS.aa.guns.find((g) => g.piece === piece).mounts;
// The model's pieces: her turrets' gunhouses and their barrels (drawn as
// another ship's, one piece for all of them), her twin high-angle guns, her
// 40 mm and her 25 mm.
const MAIN = [9, 8];
const HA = [37];
const AA40 = [7];
const AA25 = [36];
// The tripod stays for her aerials on the roofs of Nos. 2 and 3, which train
// with them.
const STAY2 = { x: [-1.6, 1.6], y: [11.3, 16.6], z: [42.8, 45.4], hullToo: true };
const STAY3 = { x: [-1.6, 1.6], y: [11.3, 16.6], z: [-40.3, -37.7], hullToo: true };

await prepare({
  // Each turns on the middle of its ring in her hull (the ring survey, build/turn-audit.html):
  // seated at the middle of its foot, a gunhouse that overhangs aft swung off its ring.
  pivots: {main: [[-0.34, 57.69], [0.0, 44.22], [0.0, -51.48], [0.0, -39.19]], sec: [[-8.31, 18.82], [8.36, 18.82], [-8.31, 8.25], [8.35, 8.25], [-8.38, -3.99], [8.31, -3.99]]},
  name: 'Yodo', script: 'build/prepare-yodo-hull.mjs',
  src: 'assets/models/japanese_light_cruiser_x-kuzuryu-maximum-compressed.glb',
  out: 'client/js/render/yodoHull.data.js',
  credit: '"Japanese Light Cruiser X-九头龙（Kuzuryu）" by 全斗焕 (https://skfb.ly/owptS), CC BY 4.0',
  // The blast bags and the sleeves round the bores go up with the barrels
  // (kriss-hull `bagsUp`).
  bagsUp: true, // every gun kind
  // 221 m over all: the length at which the model's cutters and motor boats
  // come out, between them, at their own sizes; floated at her 7.1 m.
  loa: 221, draught: 7.1, bow: '+z',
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
    // Her four triple turrets: two forward, No.2 superfiring, and two
    // aft, No.3 superfiring over No.4. Each takes its gunhouse and its own
    // barrels, and Nos. 2 and 3 their tripods. (A piece is taken only if it
    // lies wholly in one box, and the first box it lies in takes it: each low
    // turret's box ends under the barrels of the one over it.)
    main: { boxes: [
      { x: [-5, 5], y: [3, 10.3], z: [50.2, 72], nodes: MAIN },
      { x: [-5, 5], y: [3, 15], z: [32, 58], nodes: MAIN, also: [STAY2] },
      { x: [-5, 5], y: [3, 10.3], z: [-72, -44.4], nodes: MAIN },
      { x: [-5, 5], y: [3, 15], z: [-58, -27], nodes: MAIN, also: [STAY3] },
    ], gun: { guns: 3, minLen: 2, tris: 5000, barrelTris: 1500, rests: [0, 0, PI, PI],
      // On their barbettes' centres, as her arcs were surveyed about.
      pivots: [[0.124, 56.58], [0.124, 43.368], [0.124, -50.567], [0.124, -38.277]] } },
    // Her six twin high-angle mountings, three a side abreast her bridge
    // and her funnels.
    sec: { auto: { nodes: HA, regions: [{}], size: [0, 12], minFaces: 100, gap: 0.3 },
      gun: { guns: 2, minLen: 1.0, tris: 2400, barrelTris: 400, rests: rests(CLS.secondary.mounts),
        // Its barrels: long, slim and level, one either side of the middle.
        test: (q) => q.pz1 - q.pz0 > 1.5 && q.py1 - q.py0 < 0.6 && q.px1 - q.px0 < 0.6, cuts: [0], pitch: 0 } },
    // Her twenty twin 40 mm and twenty single 25 mm Type 96.
    aa40: { auto: { nodes: AA40, regions: [{}], size: [0, 6], minFaces: 100, gap: 0.3 },
      gun: { whole: true, tris: 1500, error: 0.01, rests: rests(aa('aa40')) } },
    aa: { auto: { nodes: AA25, regions: [{}], size: [0, 3], minFaces: 40, gap: 0.3 },
      gun: { whole: true, tris: 500, error: 0.01, rests: rests(aa('aa')) } },
    // Her four screws.
    screw: { auto: { names: 'propeller', regions: [{}], size: [0, 8], minFaces: 20, gap: 0.3 } },
  },
});
