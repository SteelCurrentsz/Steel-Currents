// DONOTREDO: the Chapayev is remade (Dec 2026 remake pass): her own model in the
// Satsuma's colours and look, the model's game traces and strays taken off,
// and checked (no holes, no misshapes, nothing extra; every mounting trains
// about its own seat). Leave her model and this file as they are.
//
// Chapayev off the owner's model of her -- "Chapayev" by
// KojfDiscord (https://skfb.ly/pz8ME), under Creative Commons Attribution
// 4.0, credited on the game's Credits screen -- through build/kriss-hull.mjs:
// her hull, her tower, her two funnels and her masts as one mesh, and every
// mounting of hers that trains cut free of her, each as the model drew it:
// her four triple 152 mm/57, two forward and two aft; her four twin 100 mm/70
// SM-5-1, two a side amidships; and her fourteen twin 37 mm V-11.
//
//   npm i --no-save meshoptimizer@0.22 sharp     (see build/sculpt-source.mjs)
//   node build/prepare-chapayev-hull.mjs
import { prepare } from './kriss-hull.mjs';
import { SATSUMA_PAINTS, inSatsuma, rnPaint, BOOT } from './kriss-paints.mjs';

/** A box round a mounting, as the model's plan of her measures it, with `p` metres to spare all round. */
const box = (x0, x1, y0, y1, z0, z1, p = 0.3) => ({ x: [x0 - p, x1 + p], y: [y0 - p, y1 + p], z: [z0 - p, z1 + p], hullToo: true });
const pair = (x0, x1, y0, y1, z0, z1, p) => [box(x0, x1, y0, y1, z0, z1, p), box(-x1, -x0, y0, y1, z0, z1, p)];

await prepare({
  // Each turns on the middle of its ring in her hull (the ring survey, build/turn-audit.html):
  // seated at the middle of its foot, a gunhouse that overhangs aft swung off its ring.
  pivots: {main: [[0.0, 64.97], [0.0, 52.42], [0.0, -59.82], [0.0, -47.01]]},
  name: 'Chapayev', script: 'build/prepare-chapayev-hull.mjs',
  src: 'assets/models/chapayev_war_thunder-maximum-compressed.glb',
  out: 'client/js/render/chapayevHull.data.js',
  credit: '"Chapayev" by KojfDiscord (https://skfb.ly/pz8ME), CC BY 4.0',
  // 199 m over all, 6.9 m draught.
  loa: 199, draught: 6.9, bow: '+z', groupDepth: 2,
  paints: SATSUMA_PAINTS, deckPaints: ['wood'], paint: inSatsuma(rnPaint), paintLines: [0, BOOT],
  // Thinned no further than a hundred and fifty thousand faces (fewer, and
  // her small fittings came out crumpled), her mountings no further than 8000.
  deckFallback: 6, decimate: true, hullTris: 150000, mountTris: 8000, hullError: 0.006, amax: 2.0,
  floaters: {},
  wireTubes: {},
  innards: {},
  rigging: { y: 14 },
  // The flag the model was made with (a flat sheet of 388 faces) goes.
  removeFaces: [{ node: 2, x: [-0.2, 0.2], y: [27.3, 30.3], z: [-15.5, -11.3] }],
  kinds: {
    // Her four triple 152 mm/57 MK-5-bis: No.1 on her forecastle and No.2
    // superfiring over it, trained ahead; No.3 superfiring over No.4 aft,
    // trained astern. Each low turret is taken first.
    main: { boxes: [
      // Not the fittings on her forecastle under No.1's muzzles.
      { ...box(-4.6, 4.6, 7.2, 11.1, 59.9, 74.6, 0), not: [{ y: [6, 8.2], z: [69.2, 76] }] },
      box(-4.6, 4.6, 9.6, 14.5, 47.3, 62.0, 0),
      box(-4.6, 4.6, 5.4, 9.2, -69.5, -54.8, 0),
      box(-4.6, 4.6, 7.8, 12.6, -56.6, -41.9, 0),
    ], gun: { guns: 3, minLen: 3, barrelTris: 900, bagsUp: true, bagR: 0.9, test: (q) => q.px1 - q.px0 < 0.45 && q.py1 - q.py0 < 0.45 && q.pz1 - q.pz0 > 4.39, faceFromRoot: 1.58, tris: 2600, error: 0.005, rests: [0, 0, Math.PI, Math.PI] } },
    // Her four twin 100 mm/70 SM-5-1, two a side amidships.
    sec: { boxes: [...pair(4.64, 10.34, 7.46, 11.31, -9.14, -1.95), ...pair(4.64, 10.34, 7.46, 11.3, -27.12, -18.16)],
      gun: { whole: true, tris: 1600, error: 0.008 } },
    // Her fourteen twin 37 mm V-11: eight round her tower, six aft.
    aa2: { boxes: [
      ...pair(5.5, 8.55, 6.95, 9.2, 33.6, 36.45, 0.15),
      ...pair(5.5, 8.55, 6.95, 9.2, 29.35, 32.2, 0.15),
      ...pair(5.5, 8.55, 6.95, 9.2, 25.25, 28.1, 0.15),
      ...pair(5.5, 8.55, 6.95, 9.2, 20.9, 23.8, 0.15),
      ...pair(4.05, 6.8, 7.2, 9.45, -29.1, -26.25, 0.15),
      ...pair(4.05, 6.8, 7.2, 9.45, -33.3, -30.45, 0.15),
      ...pair(0.5, 3.2, 10.2, 12.45, -37.85, -34.95, 0.15),
    ], gun: { whole: true, tris: 900, error: 0.01 } },
  },
});
