// DONOTREDO: the Tennessee is remade (Dec 2026 remake pass): her own model in the
// Satsuma's colours and look, the model's game traces and strays taken off,
// and checked (no holes, no misshapes, nothing extra; every mounting trains
// about its own seat). Leave her model and this file as they are.
//
// USS Tennessee off the owner's model of her sister -- "USS California" by
// HappySunpore (https://skfb.ly/oP7AS), under Creative Commons Attribution
// 4.0, credited on the game's Credits screen -- through build/kriss-hull.mjs:
// her hull and bulges, her tower bridge, her single funnel and her masts as
// one mesh, and every mounting of hers that trains cut free of her, each as
// the model drew it as the two sisters were rebuilt after Pearl Harbor: her
// four triple 14-inch/50, two forward and two aft; and her eight twin
// 5-inch/38, four a side.
//
//   npm i --no-save meshoptimizer@0.22 sharp     (see build/sculpt-source.mjs)
//   node build/prepare-tennessee-hull.mjs
import { prepare } from './kriss-hull.mjs';
import { SATSUMA_PAINTS, inSatsuma, usnCruiserPaint, BOOT } from './kriss-paints.mjs';
import { plantGuns } from './borrow-guns.mjs';
import { SHIP_CLASSES } from '../shared/ships.js';

const box = (x0, x1, y0, y1, z0, z1) => ({ x: [x0, x1], y: [y0, y1], z: [z0, z1], hullToo: true });
const at = (x, z, r, y0, y1) => box(x - r, x + r, y0, y1, z - r, z + r);
const pair = (x, z, r, y0, y1) => [at(x, z, r, y0, y1), at(-x, z, r, y0, y1)];

const OUT = 'client/js/render/tennesseeHull.data.js';

await prepare({
  name: 'Tennessee', script: 'build/prepare-tennessee-hull.mjs',
  src: 'assets/models/uss_california-maximum-compressed.glb',
  out: OUT,
  credit: '"USS California" by HappySunpore (https://skfb.ly/oP7AS), CC BY 4.0',
  // 190.3 m over all (624 ft), 9.2 m deep.
  loa: 190.3, draught: 9.2, bow: '+x', groupDepth: 2,
  paints: SATSUMA_PAINTS, deckPaints: ['wood'], paint: inSatsuma(usnCruiserPaint), paintLines: [0, BOOT],
  // Thinned no further than a hundred and fifty thousand faces (fewer, and
  // her small fittings came out crumpled), her mountings no further than 8000.
  deckFallback: 8, decimate: true, hullTris: 150000, mountTris: 8000, hullError: 0.004, amax: 2.0,
  // Whatever hangs clear of her goes.
  floaters: {},
  // The model leaves her port bulge open along its top: her starboard
  // bulge and the side over it copied across.
  mirrorBox: [{ x: [10.5, 17.6], y: [-0.8, 6.6], z: [-96, 96] }],
  // Her pennant at the foremast head, and the SK radar her mainmast's pole
  // held (the pole is too thin to survive her thinning).
  removeFaces: [
    { node: 19234, x: [-1, 1], y: [38.5, 41.2], z: [-2.3, 2] },
    { x: [-1.6, 1.6], y: [34.9, 39.5], z: [-14.5, -11] },
  ],
  rigging: { y: 16 },
  kinds: {
    // Her four triple 14-inch/50 Mk 4: No.1 on her forecastle and No.2
    // superfiring over it, trained ahead; No.3 superfiring over No.4 aft,
    // trained astern.
    main: { boxes: [
      box(-6.6, 6.6, 7.0, 12.6, 39.0, 62.5),
      box(-6.6, 6.6, 9.6, 16.4, 25.0, 50.0),
      box(-6.6, 6.6, 8.0, 14.6, -62.0, -32.4),
      box(-6.6, 6.6, 5.4, 12.0, -76.0, -46.0),
    ], gun: { guns: 3, minLen: 6, barrelTris: 900, bagsUp: true, bagR: 0.9, bagReach: 2, test: (q) => (q.px1 - q.px0 > 0.9 && q.px1 - q.px0 < 1.3 && q.pz1 - q.pz0 > 11) || (q.px1 - q.px0 < 0.3 && q.py1 - q.py0 < 0.5 && q.pz1 - q.pz0 > 6 && Math.abs(q.px0 + q.px1) < 0.8), faceFromRoot: -1.7, tris: 3600, error: 0.005, rests: [0, 0, Math.PI, Math.PI],
      pivots: [[0, 45.6], [0, 32.8], [0, -40.8], [0, -54.3]] } },
    // Her eight twin 5-inch/38 Mk 28, four a side about her superstructure.
    sec: { boxes: [...pair(9.1, 14.8, 3.0, 9.0, 18.0), ...pair(9.5, 10.4, 3.0, 9.0, 18.0), ...pair(6.9, -12.7, 3.0, 9.0, 18.0), ...pair(8.9, -17.5, 3.4, 9.0, 18.0)],
      gun: { whole: true, tris: 1600, error: 0.01 } },
  },
});

// Her light battery: her model draws its tubs empty, so each gun in them is
// the Alaska's model's own (no gun built in code), in the Satsuma's grey and
// its dark, on the deck where her datasheet stands it.
const at = (name) => SHIP_CLASSES.tennessee.aa.guns.find((g) => g.name === name).mounts.map((m) => [m.x, m.z, m.rest]);
await plantGuns(OUT, {
  aa4: { from: ['alaska', 'quad'], r: 1.2, at: at('40mm Bofors quad') },
  oer: { from: ['alaska', 'oer'], r: 0.5, at: at('20mm Oerlikon') },
}, { paint: [[0x25, 0x27, 0x2c], [0x13, 0x14, 0x17]] });
