// DONOTREDO: the Algérie is remade (Dec 2026 remake pass): her own model in the
// Satsuma's colours and look, the model's game traces and strays taken off,
// and checked (no holes, no misshapes, nothing extra; every mounting trains
// about its own seat). Leave her model and this file as they are.
//
// Algérie off the owner's model of her -- "Algerie (War Thunder) Sky Odyssey"
// by KojfDiscord (https://skfb.ly/pOtYK), under Creative Commons Attribution
// 4.0, credited on the game's Credits screen -- through build/kriss-hull.mjs:
// her hull, her tower, her single funnel, her mainmast and her catapult as one
// mesh, and every mounting of hers that trains cut free of her, each as the
// model drew it: her four twin 203 mm/50, two forward and two aft; and her
// six twin 100 mm/45, three a side.
//
//   npm i --no-save meshoptimizer@0.22 sharp     (see build/sculpt-source.mjs)
//   node build/prepare-algerie-hull.mjs
import { prepare } from './kriss-hull.mjs';
import { SATSUMA_PAINTS, inSatsuma, mnPaint, BOOT } from './kriss-paints.mjs';

const box = (x0, x1, y0, y1, z0, z1) => ({ x: [x0, x1], y: [y0, y1], z: [z0, z1], hullToo: true });
const pair = (x0, x1, y0, y1, z0, z1) => [box(x0, x1, y0, y1, z0, z1), box(-x1, -x0, y0, y1, z0, z1)];

await prepare({
  // Each turns on the middle of its own round base (the ring survey, build/turn-audit.html).
  pivots: { main: [[0, 51.58], [0, 41.4], [0, -33.8], [0, -42.2]] },
  name: 'Algerie', script: 'build/prepare-algerie-hull.mjs',
  src: 'assets/models/algerie_war_thunder_sky_odyssey-maximum-compressed.glb',
  out: 'client/js/render/algerieHull.data.js',
  credit: '"Algerie" by KojfDiscord (https://skfb.ly/pOtYK), CC BY 4.0',
  // 186.2 m over all, 6.15 m draught.
  loa: 186.2, draught: 6.15, bow: '+z', groupDepth: 2,
  // Her catapult, swung out over her side, stands the model's middle 1.8 m
  // off her own.
  shiftX: -1.8,
  paints: SATSUMA_PAINTS, deckPaints: ['wood'], paint: inSatsuma((f) => (f.up && f.cy > 2 && !f.kind ? 'wood' : mnPaint(f))), paintLines: [0, BOOT],
  // Thinned no further than a hundred and fifty thousand faces (fewer, and
  // her small fittings came out crumpled), her mountings no further than 8000.
  deckFallback: 6, decimate: true, hullTris: 150000, mountTris: 8000, hullError: 0.004, amax: 2.0,
  rigging: { y: 14 },
  // The flag the model was made with (a flat sheet of 388 faces) goes.
  removeFaces: [{ node: 6, x: [-2.5, 2.5], y: [8.5, 13.5], z: [-93.5, -87.5] }],
  wireTubes: {},
  innards: {},
  floaters: {},
  kinds: {
    // Her four twin 203 mm/50 Model 1924: No.1 on her forecastle and No.2
    // superfiring over it, trained ahead; No.3 superfiring over No.4 aft,
    // trained astern.
    main: { boxes: [
      box(-3.6, 3.6, 5.4, 8.9, 47.0, 62.0),
      // No.2's box reaches over No.1's roof: its sighting hoods are No.1's.
      { ...box(-3.6, 3.6, 7.0, 11.6, 36.0, 54.0), not: [{ x: [-1.8, 1.8], y: [7.0, 10.15], z: [46.5, 54.5] }] },
      // No.3's box reaches aft over No.4's gunhouse front: No.4's sleeves are No.4's.
      { ...box(-3.6, 3.6, 7.0, 11.6, -46.0, -24.0), not: [{ x: [-1.6, 1.6], y: [6.4, 7.9], z: [-46.5, -43.6] }] },
      box(-3.6, 3.6, 5.0, 8.9, -60.0, -38.0),
    ], gun: { guns: 2, minLen: 3, barrelTris: 900, bagsUp: true, bagR: 0.9, test: (q) => q.px1 - q.px0 < 0.6 && q.py1 - q.py0 < 0.6 && q.pz1 - q.pz0 > 4.5, faceFromRoot: 1.8,
      tris: 2400, error: 0.005, rests: [0, 0, Math.PI, Math.PI],
      // Each turned about the middle of its gunhouse, as the plan of her shows it.
      pivots: [[0, 50.1], [0, 41.4], [0, -33.8], [0, -42.2]] } },
    // Her six twin 100 mm/45 Model 1930, three a side on her shelter deck.
    sec: { boxes: [...pair(6.6, 11.8, 6.0, 10.6, -16.6, -11.0), ...pair(6.6, 11.8, 6.0, 10.6, -9.4, -3.8), ...pair(6.0, 11.4, 6.0, 10.6, 24.6, 31.0)],
      gun: { whole: true, tris: 1400, error: 0.01 } },
  },
});
