// DONOTREDO: the Kirov is remade (Dec 2026 remake pass): her own model in the
// Satsuma's colours and look, the model's game traces and strays taken off,
// and checked (no holes, no misshapes, nothing extra; every mounting trains
// about its own seat). Leave her model and this file as they are.
//
// Kirov off the owner's model of her sister -- "Soviet Cruiser Voroshilov" by
// kriss50 (https://skfb.ly/ptMsq), under Creative Commons Attribution 4.0,
// credited on the game's Credits screen -- through build/kriss-hull.mjs: her
// hull, her tower bridge, her two funnels, her masts and her catapult as one
// painted mesh, and every mounting of hers that trains cut free of her, each
// as the model drew it: her three triple 180 mm/57, two forward and one aft;
// her six single 100 mm/56 B-34, three a side abreast her after funnel; and
// her two triple banks of 533 mm tubes.
//
//   node build/prepare-kirov-hull.mjs
import { prepare } from './kriss-hull.mjs';
import { SATSUMA_PAINTS, inSatsuma, rnPaint, BOOT } from './kriss-paints.mjs';

const box = (x0, x1, y0, y1, z0, z1) => ({ x: [x0, x1], y: [y0, y1], z: [z0, z1] });
const pair = (x0, x1, y0, y1, z0, z1) => [box(x0, x1, y0, y1, z0, z1), box(-x1, -x0, y0, y1, z0, z1)];

await prepare({
  // Each turns on the middle of its ring in her hull (the ring survey, build/turn-audit.html):
  // seated at the middle of its foot, a gunhouse that overhangs aft swung off its ring.
  pivots: {main: [[0.0, 59.89], [0.0, 48.92], [0.0, -53.35]], tubes: [[6.85, -2.95], [-6.83, -2.95]]},
  name: 'Kirov', script: 'build/prepare-kirov-hull.mjs',
  src: 'assets/models/soviet_cruiser_voroshilov-maximum-compressed.glb',
  out: 'client/js/render/kirovHull.data.js',
  credit: '"Soviet Cruiser Voroshilov" by kriss50 (https://skfb.ly/ptMsq), CC BY 4.0',
  // 191.4 m over all, 6.3 m draught.
  loa: 191.4, draught: 6.3, bow: '+z',
  paints: SATSUMA_PAINTS, deckPaints: ['wood'], paint: inSatsuma(rnPaint), paintLines: [0, BOOT],
  // Thinned no further than a hundred and fifty thousand faces (fewer, and
  // her small fittings came out crumpled), her mountings no further than 8000.
  deckFallback: 6, decimate: true, hullTris: 150000, mountTris: 8000, hullError: 0.004, amax: 2.0,
  // Whatever hangs clear of her goes.
  floaters: {},
  kinds: {
    // Her three triple 180 mm/57 MK-3-180: No.1 on her forecastle and No.2
    // superfiring over it, trained ahead, and No.3 aft, trained astern.
    main: { boxes: [
      // The lockers and reels on her deck under No.1's and No.3's barrels are
      // her deck's: cut in with the turrets, they swung round when trained,
      // and seated at the middle of a foot that took them in, the turrets
      // swung 2 m off their rings (measured: R 3.18 m, No.1 z 59.89, No.3 -53.33).
      { ...box(-4.6, 4.6, 6.0, 11.0, 54.0, 72.0), not: [{ y: [6.0, 8.0], z: [64.0, 72.0] }, { x: [1.35, 4.6], y: [6.0, 9.5], z: [64.0, 72.0] }, { x: [-4.6, -1.35], y: [6.0, 9.5], z: [64.0, 72.0] }] },
      box(-4.6, 4.6, 8.4, 13.2, 42.0, 62.0),
      { ...box(-4.6, 4.6, 5.4, 9.4, -66.0, -48.0), not: [{ y: [5.0, 6.5], z: [-66.0, -57.0] }, { x: [1.35, 4.6], y: [5.0, 7.6], z: [-66.0, -57.0] }, { x: [-4.6, -1.35], y: [5.0, 7.6], z: [-66.0, -57.0] }] },
    ], gun: { guns: 3, minLen: 3, barrelTris: 900, bagsUp: true, bagR: 0.6, bagReach: 2, test: (q) => q.px1 - q.px0 < 0.36 && q.py1 - q.py0 < 0.36 && q.pz1 - q.pz0 > 4.78, faceFromRoot: 2.02, tris: 2400, error: 0.005, rests: [0, 0, Math.PI] } },
    // Her six single 100 mm/56 B-34, three a side abreast her after funnel.
    sec: { boxes: [...pair(4.2, 9.0, 4.6, 10.8, -16.9, -9.9), ...pair(4.2, 9.0, 4.6, 10.8, -23.7, -16.9), ...pair(4.2, 9.0, 4.6, 10.8, -32.8, -25.9)],
      gun: { whole: true, tris: 1400, error: 0.01 } },
    // Her two triple banks of 533 mm tubes, one a side amidships.
    tubes: { boxes: pair(4.8, 9.0, 5.0, 7.8, -6.8, -0.8), gun: { tubes: 3, tris: 1200, rest: 'axis' } },
  },
});
