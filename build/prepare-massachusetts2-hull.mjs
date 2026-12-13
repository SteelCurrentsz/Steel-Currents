// DONOTREDO: the Massachusetts is remade (Dec 2026 remake pass): her own model in
// the Satsuma's colours and look, the model's game traces and strays taken
// off, and checked (no holes, no misshapes, nothing extra; every mounting
// trains about its own seat). Leave her model and this file as they are.
//
// USS Massachusetts off kriss50's "USS Alabama" (CC BY 4.0, credited on the
// Credits screen): her sister, the same South Dakota as built, through
// build/kriss-hull.mjs.
import { prepare } from './kriss-hull.mjs';
import { SATSUMA_PAINTS, inSatsuma, usnPaint, BOOT } from './kriss-paints.mjs';

const PI = Math.PI;
const at = (x, z, y0, y1, r) => ({ x: [x - r, x + r], y: [y0, y1], z: [z - r, z + r] });
const pair = (list) => list.flatMap(([x, z, y]) => (x ? [[x, z, y], [-x, z, y]] : [[x, z, y]]));
const span = ([x0, x1, y0, y1, z0, z1], m = 0.3) => ({ x: [x0 - m, x1 + m], y: [y0 - m, y1 + m], z: [z0 - m, z1 + m] });
// Her ten 5-inch/38 twins as the model draws them, [x0, x1, y0, y1, z0, z1]:
// the three pairs forward stowed facing ahead, the two pairs aft astern.
const SEC = [
  [6.48, 11.62, 11.7, 15.44, 0.61, 8.28], [-11.62, -6.48, 11.7, 15.44, 0.61, 8.28],
  [10.81, 15.96, 9.41, 13.16, -6.34, 1.33], [-15.96, -10.82, 9.41, 13.15, -6.34, 1.34],
  [6.84, 11.99, 11.7, 15.44, -13.74, -6.07], [-11.99, -6.84, 11.7, 15.44, -13.74, -6.07],
  [10.82, 15.96, 9.41, 13.15, -21.4, -13.72], [-15.96, -10.82, 9.41, 13.16, -21.4, -13.72],
  [6.82, 11.96, 11.7, 15.44, -27.16, -19.49], [-11.96, -6.81, 11.7, 15.44, -27.16, -19.49],
];
// [x, z, foot] of each quadruple Bofors (the first two on No.2's and No.3's
// roofs) and each Oerlikon, off the model.
const QUADS = [[0, 23.54, 13.31], [0, -42.45, 10.99], ...pair([[12.11, -30.27, 6.67], [3.32, -32.21, 11.24],
  [4.79, -99.64, 7.21], [11.29, 11.43, 8.92], [5.73, 4.14, 18.69]])];
const OERS = [...pair([[1.4, 98.75, 9.35], [2.63, 95.94, 9.17], [5.63, 80.32, 8.13], [5.96, 77.83, 7.97],
  [6.27, 73.66, 7.72], [9.18, 34.07, 6.63], [10.88, 31.0, 6.62], [12.02, 27.45, 6.61], [3.04, 13.64, 18.16],
  [12.93, 7.06, 8.92], [6.04, -4.65, 13.63], [14.38, -9.43, 8.92], [4.26, -13.29, 18.18], [2.85, -15.16, 14.35],
  [2.85, -18.13, 14.35], [2.85, -21.12, 14.35], [3.55, -27.45, 13.62], [8.58, -27.5, 8.92], [1.95, -27.6, 15.71],
  [6.13, -27.72, 11.28], [8.62, -35.18, 6.7], [7.45, -36.99, 6.71], [10.44, -65.57, 6.72], [10.4, -68.55, 6.74],
  [10.3, -71.53, 6.76], [1.83, -75.47, 8.81]])];

await prepare({
  name: 'Massachusetts', script: 'build/prepare-massachusetts2-hull.mjs',
  src: 'assets/models/uss_alabama-balanced-compressed.glb',
  out: 'client/js/render/massachusetts2Hull.data.js',
  credit: '"USS Alabama" by kriss50, CC BY 4.0',
  loa: 207.26, draught: 9.0, bow: '+z', groupDepth: 2,
  bagsUp: true,
  paints: SATSUMA_PAINTS, deckPaints: ['wood'], paint: inSatsuma(usnPaint), paintLines: [0, BOOT],
  deckFallback: 10.0, decimate: true, hullTris: 150000, mountTris: 8000, hullError: 0.004, amax: 2.0,
  weldHalves: true,
  wireTubes: {},
  // Not the ladders up her gunhouses' faces: their rails were taken for
  // wires and left standing in her hull when a turret trained.
  rigging: { not: [
    { x: [-5, 5], y: [7.5, 10.6], z: [53, 56] }, { x: [-5, 5], y: [8.7, 12.8], z: [32.8, 35.9] },
    { x: [-5, 5], y: [7.3, 10.5], z: [-54.8, -51.7] },
  ] },
  innards: {},
  floaters: {},
  // The model's two catapult girders on her fantail, which cannot train:
  // seaplaneFits.js draws hers on the same turntables, and their Kingfishers.
  removeFaces: [
    { node: 32, x: [5.4, 12.6], y: [7.0, 10.0], z: [-96.4, -73.6] },
    { node: 32, x: [-12.6, -5.4], y: [7.0, 10.0], z: [-96.4, -73.6] },
  ],
  // Each mounting about the ring under it (the ring survey,
  // build/turn-audit.html): each 16-inch 5.6 m abaft its face, each 5-inch
  // 0.42 m from its gunhouse's middle toward its barrels (deck fittings in
  // their feet dragged the seats off them), each quad on its carriage's base.
  pivots: {
    quad: [[0, 23.34], [0, -42.24], [12.4, -30.22], [-12.4, -30.22], [3.17, -32.15], [-3.17, -32.15],
      [4.8, -99.34], [-4.8, -99.34], [11.7, 11.29], [-11.7, 11.29], [5.5, 4.22], [-5.5, 4.22]],
    main: [[0, 49.97], [0, 29.86], [0, -48.79]],
    sec: [[9.05, 3.51], [-9.05, 3.51], [13.42, -3.38], [-13.42, -3.38], [9.415, -10.77], [-9.415, -10.77],
      [13.4, -16.7], [-13.4, -16.7], [9.39, -22.46], [-9.39, -22.46]],
  },
  kinds: {
    // Her twelve quadruple Bofors, which train whole (their tubs stay hers,
    // or their turret's), taken first so No.2 and No.3 take their roof tubs.
    // (On No.2's and No.3's roofs the gun alone: the tub round it is the
    // turret's, and goes round with it.)
    quad: { boxes: QUADS.map(([x, z, y], i) => (i === 0 ? { x: [-2.3, 2.3], y: [y - 0.2, y + 3.2], z: [z - 1.7, z + 3.4] }
      : i === 1 ? { x: [-2.3, 2.3], y: [y - 0.2, y + 3.2], z: [z - 3.4, z + 1.7] } : at(x, z, y - 0.2, y + 3.2, 2.3))), gun: { whole: true, tris: 1400, error: 0.006 } },
    // No.1 on her forecastle and No.2 superfiring over it; No.3 on her
    // quarterdeck facing astern, each with the tub on its roof; the deck
    // fittings under No.1's and No.3's barrels are hers.
    main: { boxes: [
      { x: [-6.6, 6.6], y: [7.0, 12.2], z: [40.6, 68.6], not: [{ x: [-6.6, 6.6], y: [6.5, 8.2], z: [56.0, 69] }] },
      // (The fittings on her conning tower's face, over No.2's back, are hers.)
      { x: [-6.6, 6.6], y: [8.6, 17.0], z: [20.0, 48.2], not: [{ x: [-2.6, 2.6], y: [15.4, 17.6], z: [20.3, 21.45] }] },
      { x: [-6.6, 6.6], y: [7.0, 14.6], z: [-67.2, -38.9],
        not: [{ x: [-6.6, 6.6], y: [6.5, 8.2], z: [-68, -56.0] }] },
    ], gun: { guns: 3, minLen: 4, tris: 6000, error: 0.004, rests: [0, 0, PI] } },
    // Her ten 5-inch/38 twins, five a side.
    sec: { boxes: SEC.map((b) => span(b)), gun: { guns: 2, minLen: 1.0, tris: 2500, error: 0.004,
      rests: [0, 0, 0, 0, 0, 0, PI, PI, PI, PI],
      // Each face at its gunhouse's front; her barrels long and thin.
      faces: Array(10).fill(2.4),
      test: (p) => p.pz1 - p.pz0 > 1.5 && p.px1 - p.px0 < 0.35 && p.py1 - p.py0 < 0.4 } },
    // Her fifty-two Oerlikons.
    oer: { boxes: OERS.map(([x, z, y]) => at(x, z, y - 0.2, y + 2.2, 1.3)), gun: { whole: true, tris: 600, error: 0.01, shared: true } },
  },
});
