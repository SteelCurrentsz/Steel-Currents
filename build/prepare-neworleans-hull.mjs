// DONOTREDO: the New Orleans is remade (Dec 2026 remake pass): her own model in the
// Satsuma's colours and look, the model's game traces and strays taken off,
// and checked (no holes, no misshapes, nothing extra; every mounting trains
// about its own seat). Leave her model and this file as they are.
//
// USS New Orleans off the owner's model of her -- "USS New Orleans (War
// Thunder)" by KojfDiscord (https://skfb.ly/pBB8p), under Creative Commons
// Attribution 4.0, credited on the game's Credits screen -- through
// build/kriss-hull.mjs: her hull, her bridge, her two funnels, her masts and
// her catapults as one mesh, and every mounting of hers that trains cut free
// of her, each as the model drew it: her three triple 8-inch/55, two forward
// and one aft; and her eight single 5-inch/25, four a side.
//
//   npm i --no-save meshoptimizer@0.22 sharp     (see build/sculpt-source.mjs)
//   node build/prepare-neworleans-hull.mjs
import { prepare } from './kriss-hull.mjs';
import { SATSUMA_PAINTS, inSatsuma, usnCruiserPaint, BOOT } from './kriss-paints.mjs';

const box = (x0, x1, y0, y1, z0, z1) => ({ x: [x0, x1], y: [y0, y1], z: [z0, z1], hullToo: true });
const five = (x, z) => box(x - 2.6, x + 2.6, 5.8, 10.6, z - 2.6, z + 2.6);

await prepare({
  // Each turns on the middle of its own round base (the ring survey, build/turn-audit.html).
  pivots: { main: [[-0, 55.42], [-0.01, 37.88], [0, -58.1]] },
  name: 'New Orleans', script: 'build/prepare-neworleans-hull.mjs',
  src: 'assets/models/uss_new_orleans_war_thunder-maximum-compressed.glb',
  out: 'client/js/render/neworleansHull.data.js',
  credit: '"USS New Orleans" by KojfDiscord (https://skfb.ly/pBB8p), CC BY 4.0',
  // 179.2 m over all (588 ft), 6.9 m deep.
  loa: 179.2, draught: 6.9, bow: '+z', groupDepth: 2,
  paints: SATSUMA_PAINTS, deckPaints: ['wood'], paint: inSatsuma(usnCruiserPaint), paintLines: [0, BOOT],
  // The model is centred on all it draws, which reaches further out to
  // port than to starboard: her hull's middle was 1.11 m off her centreline.
  shiftX: 1.11,
  deckFallback: 6, decimate: true, hullTris: 150000, mountTris: 8000, hullError: 0.004, amax: 2.0,
  floaters: {},
  wireTubes: {},
  innards: {},
  rigging: { y: 14 },
  // Thinned no further than a hundred and fifty thousand faces: fewer, and
  // her small fittings came out crumpled.
  kinds: {
    // Her three triple 8-inch/55 Mk 15: No.1 on her forecastle and No.2
    // superfiring over it, trained ahead, and No.3 aft, trained astern.
    main: { boxes: [
      box(-5.4, 5.4, 6.6, 10.4, 45.0, 66.0),
      box(-5.4, 5.4, 8.4, 13.6, 30.0, 54.0),
      box(-5.4, 5.4, 4.6, 9.4, -70.0, -48.0),
    ], gun: { guns: 3, minLen: 3, barrelTris: 900, bagsUp: true, bagR: 0.9, test: (q) => q.px1 - q.px0 < 0.6 && q.py1 - q.py0 < 0.6 && q.pz1 - q.pz0 > 4, faceFromRoot: 3.6, tris: 2600, error: 0.005, rests: [0, 0, Math.PI] } },
    // Her eight single 5-inch/25 Mk 19, four a side on her boat deck.
    sec: { boxes: [26.8, 13.7, 4.8, -4.4].flatMap((z) => [five(7.2, z), five(-7.2, z)]),
      gun: { whole: true, tris: 1200, error: 0.01 } },
  },
});
