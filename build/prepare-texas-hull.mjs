// DONOTREDO: the Texas is remade (Dec 2026 remake pass): her own model in the
// Satsuma's colours and look, the model's game traces and strays taken off,
// and checked (no holes, no misshapes, nothing extra; every mounting trains
// about its own seat). Leave her model and this file as they are.
//
// USS Texas off the owner's model of her -- "USS Texas" by kriss50
// (https://skfb.ly/ptOpy), under Creative Commons Attribution 4.0, credited on
// the game's Credits screen -- through build/kriss-hull.mjs: her hull, her
// tripods, her funnel and her deckhouses as one painted mesh, and her five
// twin 14-inch turrets (No.3 with her catapult on its roof), six 5-inch/51
// casemates, ten 3-inch/50, ten quadruple Bofors, Oerlikons and two screws
// cut free of her, each as the model drew it. Her light guns are found by
// the model's own pieces, which draw one kind of gun each.
//
//   node build/prepare-texas-hull.mjs
import { prepare } from './kriss-hull.mjs';
import { SATSUMA_PAINTS, inSatsuma, usnPaint, BOOT } from './kriss-paints.mjs';

await prepare({
  // Each turns on the middle of its ring in her hull (the ring survey, build/turn-audit.html):
  // seated at the middle of its foot, a gunhouse that overhangs aft swung off its ring.
  pivots: {main: [null, [0.0, 38.15], null, null, null]},
  name: 'Texas', script: 'build/prepare-texas-hull.mjs',
  src: 'assets/models/uss_texas-maximum-compressed.glb',
  out: 'client/js/render/texasHull.data.js',
  credit: '"USS Texas" by kriss50 (https://skfb.ly/ptOpy), CC BY 4.0',
  // The blast bags and the sleeves round the bores go up with the barrels
  // (kriss-hull `bagsUp`).
  bagsUp: true, // every gun kind
  loa: 174.65, draught: 8.7, bow: '+z',
  paints: SATSUMA_PAINTS, deckPaints: ['wood'], paint: inSatsuma(usnPaint), paintLines: [0, BOOT],
  // Her deck under her superstructure, given by hand: the reading took a
  // well there, 4.2 m up, for it.
  deckRuns: [{ z: [-16, 3], y: 6.0 }],
  // Thinned no further than a hundred and fifty thousand faces (fewer, and
  // her small fittings came out crumpled), her mountings no further than 8000.
  deckFallback: 8, decimate: true, hullTris: 150000, mountTris: 8000, hullError: 0.004, amax: 2.0,
  // Whatever hangs clear of her goes.
  floaters: {},
  drop: ['Object_26'],
  kinds: {
    sec: { auto: { regions: [{}], nodes: [42, 44], size: [2, 8], minFaces: 1500 }, gun: { whole: true, tris: 900, error: 0.02 } },
    aa3: { auto: { regions: [{}], nodes: [56, 58, 60, 62], size: [2, 6], minFaces: 1500 }, gun: { whole: true, tris: 700, error: 0.03 } },
    aa4: { auto: { regions: [{}], nodes: [64, 66, 68, 70], size: [2, 6], minFaces: 1500 }, gun: { whole: true, tris: 800, error: 0.03 } },
    aa1: { auto: { regions: [{ y: [0, 12.4] }, { y: [16.5, 40] }], nodes: [48, 50, 52, 54], size: [1, 3.5], minFaces: 400, gap: 0.01 }, gun: { whole: true, tris: 220, error: 0.04 } },
    screw: { boxes: [
      { x: [0.3, 5.2], y: [-7.2, -1.2], z: [-80, -77.2] },
      { x: [-5.2, -0.3], y: [-7.2, -1.2], z: [-80, -77.2] },
    ], min: 20, hullToo: true },
    main: { boxes: [
      { x: [-5.4, 5.4], y: [8.6, 12.15], z: [43.2, 66], hullToo: true },
      { x: [-5.4, 5.4], y: [11.5, 16.6], z: [30.6, 53.5] },
      { x: [-7, 7], y: [7.4, 12.8], z: [-35.2, -6.9] },
      { x: [-5.4, 5.4], y: [9.95, 15.6], z: [-61.5, -39] },
      { x: [-5.4, 5.4], y: [6.5, 9.95], z: [-73.5, -51.5] },
    ], gun: { guns: 2, minLen: 4, tris: 3000, barrelTris: 800, rests: [0, 0, Math.PI, Math.PI, Math.PI],
      pivots: [[0, 49.42], [0, 36.89], [0, -19.17], [0, -44.95], [0, -57.69]],
      // Her barrels, the long runs either side of her centreline; and No.3's
      // face found by hand, her catapult over her making her look wider.
      test: (p) => p.pz1 - p.pz0 > 4 && p.px1 - p.px0 < 1.4 && p.py1 - p.py0 < 1.4 && Math.abs(p.px0 + p.px1) / 2 > 0.4 && Math.abs(p.px0 + p.px1) / 2 < 2,
      faces: [null, null, 4.0, null, null] } },
  },
});
