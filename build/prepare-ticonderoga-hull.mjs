// DONOTREDO: the Ticonderoga is remade (Dec 2026 remake pass): her own model in
// the Satsuma's colours and look, the model's strays taken off, and checked (no
// holes, no misshapes, nothing extra; every mounting trains about its own
// seat). Leave her model and this file as they are.
//
// USS Ticonderoga, the anti-aircraft light cruiser of the missile age, off the
// owner's model of her -- "US CLAA Ticonderoga" by 全斗焕
// (https://skfb.ly/oHFAG), under Creative Commons Attribution 4.0, credited
// on the game's Credits screen -- through build/kriss-hull.mjs: her hull, her
// superstructure, her funnels, her masts and every fitting on her as one mesh
// in the Satsuma's colours, and every gun of hers cut free of her as the model
// drew it: her six single Mk 71 8-inch guns, her six 76 mm singles and her two
// quintuple torpedo launchers; and her two screws. Her Phalanx is the owner's
// own model of one (render/phalanx.js), on the seat the model's stood on: the
// model's was a hundred and fifty thousand faces off another model.
//
// The model is drawn to the scale of the same modeller's Missouri, which makes
// her 181 m over all; she floats 7.2 m deep, on the model's own waterline.
//
//   npm i --no-save meshoptimizer@0.22 sharp     (see build/sculpt-source.mjs)
//   node build/prepare-ticonderoga-hull.mjs
import { prepare } from './kriss-hull.mjs';
import { SATSUMA_PAINTS, inSatsuma, usnCruiserPaint, BOOT } from './kriss-paints.mjs';

const OUT = 'client/js/render/ticonderogaHull.data.js';

/** One of her Mk 71s: its gunhouse, the ring it trains on, the radar on its roof, its barrel and sleeve. */
const turret = (z, nodes) => ({ x: [-3.5, 3.5], y: [3, 17], z, nodes, hullToo: true });
const auto = (nodes, size, gap, gun) => ({ auto: { regions: [{}], nodes, size, minFaces: 20, gap }, gun });

await prepare({
  // Each turns on the middle of its ring in her hull (the ring survey, build/turn-audit.html):
  // seated at the middle of its foot, a gunhouse that overhangs aft swung off its ring.
  pivots: {main: [[0.0, 59.11], [0.0, 46.01], [0.0, 36.01], [0.0, -35.23], [0.0, -45.32], [0.0, -56.65]]},
  name: 'Ticonderoga', script: 'build/prepare-ticonderoga-hull.mjs',
  src: 'assets/models/us_claa_ticonderoga-maximum-compressed.glb',
  out: OUT,
  credit: '"US CLAA Ticonderoga" by 全斗焕 (https://skfb.ly/oHFAG), CC BY 4.0',
  // The blast bags and the sleeves round the bores go up with the barrels
  // (kriss-hull `bagsUp`).
  bagsUp: true, // every gun kind
  loa: 181, draught: 7.2, bow: '+z',
  paints: SATSUMA_PAINTS, deckPaints: ['wood'], paint: inSatsuma(usnCruiserPaint), paintLines: [0, BOOT],
  // Thinned no further than a hundred and fifty thousand faces (fewer, and
  // her small fittings came out crumpled), her mountings no further than 8000.
  deckFallback: 5, decimate: true, hullTris: 150000, mountTris: 8000, hullError: 0.004, amax: 2.0,
  // The model's Phalanx, which the owner's own stands in place of.
  drop: [/desirefx/],
  // Whatever hangs clear of her goes.
  floaters: {},
  rigging: { y: 14 },
  kinds: {
    // A, B superfiring over it and C over B forward; X, Y and Z aft, X the
    // highest, all three facing astern.
    main: { boxes: [
      turret([54, 70], [925, 928, 931, 934, 937, 940]),
      turret([41, 56], [972, 975, 969, 978, 963, 966]),
      turret([31, 46], [991, 994, 988, 997, 982, 985]),
      turret([-45, -30], [953, 956, 950, 959, 944, 947]),
      turret([-55, -40], [1010, 1013, 1007, 1016, 1001, 1004]),
      turret([-66, -51], [1029, 1032, 1026, 1035, 1020, 1023]),
    // The barrel and the sleeve it runs in both elevate: everything narrow
    // that reaches out past the gunhouse's face.
    ], gun: { guns: 1, minLen: 2, tris: 4500, error: 0.004, test: (p) => p.px1 - p.px0 < 1.5 && p.pz1 > p.face + 3, rests: [0, 0, 0, Math.PI, Math.PI, Math.PI],
      pivots: [[0, 59.164], [0, 45.734], [0, 35.732], [0, -34.93], [0, -44.976], [0, -56.375]] } },
    // Her six 76 mm singles, a piece of the model each: abreast her bridge,
    // abreast her fore funnel, and abaft her after superstructure facing aft.
    sec: auto([1056, 1059, 1062, 1065, 1068, 1071], [2, 8], 0.5, { guns: 1, minLen: 1.2, tris: 2500, error: 0.004,
      rests: [0, 0, 0, 0, Math.PI, Math.PI] }),
    // Her two quintuple launchers, one a side abaft her fore funnel.
    tubes: { boxes: [
      { x: [4, 9], y: [4, 7.5], z: [-19, -10], nodes: [301], hullToo: true },
      { x: [-9, -4], y: [4, 7.5], z: [-19, -10], nodes: [304], hullToo: true },
    ], gun: { tubes: 5, tris: 2400, rest: 'axis' } },
    // Her two screws.
    screw: auto([278, 281], [1, 6], 0.3),
  },
});
