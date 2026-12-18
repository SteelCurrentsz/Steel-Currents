// DONOTREDO: the Fargo is remade (Dec 2026 remake pass): her own model in the
// Satsuma's colours and look, the model's game traces and strays taken off,
// and checked (no holes, no misshapes, nothing extra; every mounting trains
// about its own seat). Leave her model and this file as they are.
//
// USS Fargo off the owner's model of her -- "USS Fargo" by Jimphf
// (https://skfb.ly/pFCKK), under Creative Commons Attribution 4.0, credited
// on the game's Credits screen -- through build/kriss-hull.mjs: her hull, her
// compact bridge, her single trunked funnel, her masts and her catapults as
// one mesh, and every mounting of hers that trains cut free of her, each as
// the model drew it: her four triple 6-inch/47, two forward and two aft; her
// six twin 5-inch/38; and her quadruple 40 mm Bofors.
//
//   npm i --no-save meshoptimizer@0.22 sharp     (see build/sculpt-source.mjs)
//   node build/prepare-fargo-hull.mjs
import { prepare } from './kriss-hull.mjs';
import { SATSUMA_PAINTS, inSatsuma, usnCruiserPaint, BOOT } from './kriss-paints.mjs';

const box = (x0, x1, y0, y1, z0, z1) => ({ x: [x0, x1], y: [y0, y1], z: [z0, z1], hullToo: true });
const pair = (x0, x1, y0, y1, z0, z1) => [box(x0, x1, y0, y1, z0, z1), box(-x1, -x0, y0, y1, z0, z1)];

await prepare({
  // Each turns on the middle of its ring in her hull (the ring survey, build/turn-audit.html):
  // seated at the middle of its foot, a gunhouse that overhangs aft swung off its ring.
  pivots: {sec: [null, null, null, [6.88, -20.38], [-6.88, -20.38], null], aa4: [[6.63, 15.48], [-6.62, 15.47], null, null, null, null], main: [null, null, [0.0, -52.89], null]},
  name: 'Fargo', script: 'build/prepare-fargo-hull.mjs',
  src: 'assets/models/uss_fargo_war_thunder-maximum-compressed.glb',
  out: 'client/js/render/fargoHull.data.js',
  credit: '"USS Fargo" by Jimphf (https://skfb.ly/pFCKK), CC BY 4.0',
  // 185.9 m over all (610 ft 1 in), 7.5 m deep.
  loa: 185.9, draught: 7.5, bow: '+z', groupDepth: 2,
  paints: SATSUMA_PAINTS, deckPaints: ['wood'], paint: inSatsuma(usnCruiserPaint), paintLines: [0, BOOT],
  deckFallback: 6, decimate: true, hullTris: 150000, mountTris: 8000, hullError: 0.004, amax: 2.0,
  floaters: {},
  wireTubes: {},
  // Her long rigging off (owner's asking, 18 Dec 2026): the forestay to her
  // stem, the aerials between her masts and down to her decks, the stays to
  // her flagstaff. Her rigging is the model's node 20 (with her rails); every
  // run of it nine metres long or more that climbs goes, bar her foremast's
  // shrouds that stay her SK radar's mast (`not`); her rails stay.
  remove: [{ x: [-14, 14], y: [5, 45], z: [-100, 100], nodes: [20], minSize: 9, minRise: 0.4, hullToo: true,
    not: [{ x: [-5, 5], y: [9, 36], z: [-1, 13] }] }],
  innards: {},
  rigging: { y: 14 },
  // The flag the model flies: a flat sheet that wanted its picture, grey
  // in her paint.
  removeFaces: [{ node: 5, x: [-0.1, 0.1], y: [26, 28.2], z: [-14, -10.6] },
    // And a second set of wings and floats the model draws for each of her
    // two floatplanes, grey and a little aft of the plane's own, hanging in
    // the air over her quarterdeck and out over her sides.
    { node: 43, x: [-12.7, 12.7], y: [8.7, 10.9], z: [-71.7, -68.4] },
    { node: 32, x: [-12.7, 12.7], y: [8.7, 10.9], z: [-71.7, -68.4] }],
  // Thinned no further than a hundred and fifty thousand faces: fewer, and
  // her small fittings came out crumpled.
  kinds: {
    // Her four triple 6-inch/47 Mk 16: No.1 and No.2 superfiring forward,
    // trained ahead; No.4 and No.3 superfiring aft, trained astern.
    main: { boxes: [
      box(-5.2, 5.2, 6.2, 9.8, 50.0, 70.0),
      box(-5.2, 5.2, 7.4, 11.4, 38.0, 60.0),
      box(-5.2, 5.2, 6.2, 9.4, -68.0, -48.0),
      box(-5.2, 5.2, 7.4, 11.4, -54.0, -36.0),
    ], gun: { guns: 3, minLen: 3, barrelTris: 900, bagsUp: true, bagR: 0.9, test: (q) => q.px1 - q.px0 < 0.5 && q.py1 - q.py0 < 0.5 && q.pz1 - q.pz0 > 4.5 && q.py1 < 2.6, faceFromRoot: 0.3, tris: 2600, error: 0.005, rests: [0, 0, Math.PI, Math.PI] } },
    // Her six twin 5-inch/38 Mk 32: one on her centreline over No.2 and one
    // over No.3, and two a side abreast her bridge and her after tower.
    sec: { boxes: [
      box(-3.0, 3.0, 7.4, 12.2, 31.5, 40.5),
      ...pair(2.4, 9.6, 8.2, 12.6, 22.4, 31.0),
      ...pair(3.6, 10.6, 6.0, 12.6, -26.0, -17.4),
      box(-3.0, 3.0, 7.4, 12.2, -36.0, -26.0),
    ], gun: { whole: true, tris: 1600, error: 0.01, rests: [0, 0, 0, Math.PI, Math.PI, Math.PI] } },
    // Her quadruple 40 mm Bofors in their tubs, three a side.
    aa4: { boxes: [
      ...pair(4.6, 9.8, 8.4, 12.0, 12.6, 19.6), ...pair(4.6, 9.8, 9.6, 12.6, -0.2, 5.4), ...pair(4.4, 9.8, 8.4, 12.0, -13.4, -8.2),
    ], gun: { whole: true, tris: 1200, error: 0.01 } },
  },
});
