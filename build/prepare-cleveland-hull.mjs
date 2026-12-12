// DONOTREDO: the Cleveland is remade (Dec 2026 remake pass): her own model in the
// Satsuma's colours and look, the model's game traces and strays taken off,
// and checked (no holes, no misshapes, nothing extra; every mounting trains
// about its own seat). Leave her model and this file as they are.
//
// USS Cleveland off the owner's model of her -- "USS Cleveland (CL-55)" by
// bsterling (https://skfb.ly/oouFu), under Creative Commons Attribution 4.0,
// credited on the game's Credits screen -- through build/kriss-hull.mjs: her
// hull, her bridge, her two funnels, her masts, her crane and her catapults
// as one mesh painted in Measure 22, and every mounting of hers that trains
// cut free of her, each as the model drew it: her four triple 6-inch, A and B
// forward and X and Y aft; her six twin 5"/38s, one on her centreline at
// each end of her superstructure and two a side in her waist; her four
// quadruple Bofors high up abreast her funnels; and her thirteen Oerlikons
// along her decks.
//
// The model is drawn a part to a piece, so each mounting is its own pieces:
// each is found by those pieces, where it stands.
//
//   npm i --no-save meshoptimizer@0.22 sharp     (see build/sculpt-source.mjs)
//   node build/prepare-cleveland-hull.mjs
import { prepare } from './kriss-hull.mjs';
import { SATSUMA_PAINTS, inSatsuma, usnPaint, BOOT } from './kriss-paints.mjs';

const range = (a, b) => [...Array((b - a) / 3 + 1)].map((_, i) => a + i * 3);
// Her gunhouses, their barrels and their rangefinder ears.
const TURRETS = range(153, 198);
const FIVE = range(297, 330);
const QUADS = range(10, 31);
const OERLIKONS = range(34, 109);
const PI = Math.PI;

/** An Oerlikon at (x, z): its pedestal and its shield. */
const oer = (x, z, y = [5.8, 10.2]) => ({ x: [x - 1.6, x + 1.6], y, z: [z - 1.7, z + 1.7], nodes: OERLIKONS });

/** Her two Mk 4 radars as the model stands them, over the fore and after Mk 37 directors. */
const RADARS = [
  { x: [-1.2, 1.2], y: [22.4, 24.4], z: [23.1, 25] },
  { x: [-1.2, 1.2], y: [19.9, 21.9], z: [-23.1, -21.2] },
];
const RADAR_DROP = 1.28;

await prepare({
  // Each turns on the middle of its ring in her hull (the ring survey, build/turn-audit.html):
  // seated at the middle of its foot, a gunhouse that overhangs swung off its ring.
  pivots: {main: [null, null, [0.0, -43.53], null]},
  name: 'Cleveland', script: 'build/prepare-cleveland-hull.mjs',
  src: 'assets/models/uss_cleveland_cl-55-maximum-compressed.glb',
  out: 'client/js/render/clevelandHull.data.js',
  credit: '"USS Cleveland (CL-55)" by bsterling (https://skfb.ly/oouFu), CC BY 4.0',
  // 186 m over all (610 ft 1 in), 7.5 m draught.
  // The blast bags go up with the barrels (kriss-hull `bagsUp`).
  bagsUp: true, // every gun kind
  loa: 186, draught: 7.5, bow: '+x', groupDepth: 2,
  paints: SATSUMA_PAINTS, deckPaints: ['wood'], paint: inSatsuma(usnPaint), paintLines: [0, BOOT],
  // Thinned no further than a hundred and fifty thousand faces (fewer, and
  // her small fittings came out crumpled), her mountings no further than 8000.
  deckFallback: 7.0, decimate: true, hullTris: 150000, mountTris: 8000, hullError: 0.004, amax: 2.0,
  rigging: { y: 14 },
  // The model stands the Mk 4 radar on each Mk 37 director 1.3 m in the
  // air over its roof, with nothing between: set down on the director.
  reshape: (model) => {
    const P = model.P, T = model.T, moved = new Set();
    for (const b of RADARS) {
      for (let t = 0; t < T.length / 3; t++) {
        const v = [T[t * 3], T[t * 3 + 1], T[t * 3 + 2]];
        if (v.every((i) => P[i * 3] > b.x[0] && P[i * 3] < b.x[1] && P[i * 3 + 1] > b.y[0] && P[i * 3 + 1] < b.y[1] && P[i * 3 + 2] > b.z[0] && P[i * 3 + 2] < b.z[1])) for (const i of v) moved.add(i);
      }
    }
    for (const i of moved) P[i * 3 + 1] -= RADAR_DROP;
    console.log(`radars: ${moved.size} points set down ${RADAR_DROP} m on their directors`);
  },
  // What hangs clear of her goes (two spools left by her mast's yard).
  wireTubes: {},
  innards: {},
  floaters: {},
  kinds: {
    // Her four triple 6"/47s: A on her forecastle and B superfiring over it,
    // trained ahead; X superfiring over Y aft, both trained astern.
    main: { boxes: [
      { x: [-5, 5], y: [6, 12], z: [53.3, 67], nodes: TURRETS },
      { x: [-5, 5], y: [8, 13], z: [41, 54.5], nodes: TURRETS },
      { x: [-5, 5], y: [8, 13], z: [-51.5, -38], nodes: TURRETS },
      { x: [-5, 5], y: [6, 12], z: [-62.5, -48.8], nodes: TURRETS },
    ], gun: { guns: 3, minLen: 2, tris: 2600, barrelTris: 500, rests: [0, 0, PI, PI] } },
    // Her six twin 5"/38s: one on her centreline at each end of her
    // superstructure, two a side in her waist -- the forward pair trained
    // ahead and the after pair astern.
    sec: { boxes: [
      { x: [-3, 3], y: [7.5, 13], z: [29.5, 38.5], nodes: FIVE },
      { x: [-10, -3.4], y: [7.5, 12], z: [16.5, 25.5], nodes: FIVE },
      { x: [3.4, 10], y: [7.5, 12], z: [16.5, 25.5], nodes: FIVE },
      { x: [-10.5, -3.9], y: [7.5, 12], z: [-20.2, -11.3], nodes: FIVE },
      { x: [3.9, 10.5], y: [7.5, 12], z: [-20.2, -11.3], nodes: FIVE },
      { x: [-3, 3], y: [8.5, 13], z: [-35, -26], nodes: FIVE },
    ], gun: { guns: 2, minLen: 1.5, tris: 1600, barrelTris: 300, rests: [0, 0, 0, PI, PI, PI] } },
    // Her four quadruple Bofors, high up a pair abreast each funnel.
    aa4: { boxes: [
      { x: [-5.8, -2], y: [14.5, 17.5], z: [18, 22.8], nodes: QUADS },
      { x: [2, 5.8], y: [14.5, 17.5], z: [18, 22.8], nodes: QUADS },
      { x: [-5.5, -2], y: [12.5, 15.5], z: [-17.8, -13.2], nodes: QUADS },
      { x: [2, 5.5], y: [12.5, 15.5], z: [-17.8, -13.2], nodes: QUADS },
    ], gun: { whole: true, tris: 900, error: 0.02 } },
    // Her four screws.
    screw: { boxes: [
      { x: [-6.5, -2.9], y: [-7.2, -3.6], z: [-75.2, -72.6], nodes: [201] },
      { x: [-10, -6.4], y: [-7, -3.4], z: [-59.7, -57.1], nodes: [204] },
      { x: [6.4, 10], y: [-7, -3.4], z: [-59.7, -57.1], nodes: [207] },
      { x: [2.9, 6.5], y: [-7.2, -3.6], z: [-75.2, -72.6], nodes: [210] },
    ], min: 20 },
    // And her thirteen Oerlikons along her decks.
    aa1: { boxes: [
      oer(0, -25.7, [12.5, 15]), oer(-5.1, -25.5), oer(5.1, -23.6), oer(8.5, -6.6), oer(-8.5, -6.6),
      oer(-8.3, 11.6), oer(8.3, 11.6), oer(-8.5, -2.2), oer(-8.5, 0.85), oer(8.5, 0.85), oer(8.5, -2.2),
      oer(-4.9, 28.2), oer(4.9, 28.2),
    ], gun: { whole: true, tris: 300, error: 0.03 } },
  },
});
