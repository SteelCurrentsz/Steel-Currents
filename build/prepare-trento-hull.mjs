// DONOTREDO: the Trento is remade (Dec 2026 remake pass): her own model in the
// Satsuma's colours and look, the model's game traces and strays taken off,
// and checked (no holes, no misshapes, nothing extra; every mounting trains
// about its own seat). Leave her model and this file as they are.
//
// RN Trento off the owner's model of her -- "RN Trento" by
// KojfDiscord (https://skfb.ly/pyzQZ), under Creative Commons Attribution
// 4.0, credited on the game's Credits screen -- through build/kriss-hull.mjs:
// her hull, her tower and tripod, her two funnels and her mainmast as one
// mesh, and every mounting of hers that trains cut free of her, each as the
// model drew it: her four twin 203 mm/50, two forward and two aft; and her
// twin 100 mm/47 on sponsons abreast her funnels.
//
//   npm i --no-save meshoptimizer@0.22 sharp     (see build/sculpt-source.mjs)
//   node build/prepare-trento-hull.mjs
import { prepare } from './kriss-hull.mjs';
import { SATSUMA_PAINTS, inSatsuma, rmPaint, BOOT } from './kriss-paints.mjs';

const box = (x0, x1, y0, y1, z0, z1) => ({ x: [x0, x1], y: [y0, y1], z: [z0, z1], hullToo: true });
const pair = (x0, x1, y0, y1, z0, z1) => [box(x0, x1, y0, y1, z0, z1), box(-x1, -x0, y0, y1, z0, z1)];

await prepare({
  // Each turns on the middle of its ring in her hull (the ring survey, build/turn-audit.html):
  // seated at the middle of its foot, a gunhouse that overhangs swung off its ring.
  pivots: {main: [null, null, [0.0, -45.52], null]},
  name: 'Trento', script: 'build/prepare-trento-hull.mjs',
  src: 'assets/models/rn_trento_war_thunder-maximum-compressed.glb',
  out: 'client/js/render/trentoHull.data.js',
  credit: '"RN Trento" by KojfDiscord (https://skfb.ly/pyzQZ), CC BY 4.0',
  // 196.96 m over all, 6.8 m draught.
  loa: 196.96, draught: 6.8, bow: '+z', groupDepth: 2,
  paints: SATSUMA_PAINTS, deckPaints: ['wood'], paint: inSatsuma((f) => (f.up && !f.kind && f.cy > 2 && f.cy < 11 && Math.abs(f.ny) > 0.97 ? 'deck' : rmPaint(f))), paintLines: [0, BOOT],
  // Thinned no further than a hundred and fifty thousand faces (fewer, and
  // her small fittings came out crumpled), her mountings no further than 8000.
  deckFallback: 6, decimate: true, hullTris: 150000, mountTris: 8000, hullError: 0.004, amax: 2.0,
  floaters: {},
  wireTubes: {},
  innards: {},
  rigging: { y: 14 },
  // The flag the model was made with (a flat sheet of 388 faces) goes.
  removeFaces: [{ node: 16, x: [-0.2, 0.2], y: [11.5, 14], z: [-99, -95] }],
  kinds: {
    // Her four twin 203 mm/50 Model 1924: No.1 on her forecastle and No.2
    // superfiring over it, trained ahead; No.3 superfiring over No.4 aft,
    // trained astern.
    main: { boxes: [
      box(-3.8, 3.8, 3.2, 11.2, 46.5, 62.0),
      box(-3.8, 3.8, 6.0, 13.8, 37.6, 54.0),
      box(-3.8, 3.8, 6.0, 13.8, -55.0, -41.6),
      box(-3.8, 3.8, 3.2, 11.2, -67.0, -50.0),
    ], gun: { guns: 2, minLen: 3, barrelTris: 900, bagsUp: true, bagR: 0.9, test: (q) => q.px1 - q.px0 < 0.8 && q.py1 - q.py0 < 0.8 && q.pz1 - q.pz0 > 6, faceFromRoot: 0.2, tris: 2400, error: 0.005, rests: [0, 0, Math.PI, Math.PI] } },
    // Her twin 100 mm/47 OTO 1928, on sponsons in her side abreast her
    // funnels, one a side forward and one a side aft.
    sec: { boxes: [
      ...pair(6.4, 10.6, 5.6, 9.2, 8.0, 13.6), ...pair(6.4, 10.6, 5.6, 9.2, -21.6, -16.2),
    ], gun: { whole: true, tris: 1400, error: 0.01 } },
  },
});
