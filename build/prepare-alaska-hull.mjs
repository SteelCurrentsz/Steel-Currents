// DONOTREDO: the Alaska is remade (Dec 2026 remake pass): her own model in the
// Satsuma's colours and look, the model's game traces and strays taken off,
// and checked (no holes, no misshapes, nothing extra; every mounting trains
// about its own seat). Leave her model and this file as they are.
//
// USS Alaska off the owner's model of her -- "USS Alaska" by kriss50
// (https://skfb.ly/ptOqN), under Creative Commons Attribution 4.0, credited
// on the game's Credits screen -- through build/kriss-hull.mjs: her hull, her
// bridge, her funnel, her masts, her catapults and her boats as one mesh in
// the Satsuma's colours, and every mounting of hers that trains cut free of
// her, each as the model drew it: her three triple 12 in/50 Mk 8 turrets,
// her six twin 5 in/38s, her fourteen quadruple 40 mm Bofors and her
// thirty-four single 20 mm Oerlikons, as she was completed in 1944; and her
// four screws.
//
// The model draws her in a hundred and four unnamed pieces: her A and C
// turrets in one piece (66) and B in another (68), with the life rafts and
// hoods on their roofs and sides among the rafts of four more (RAFTS); her
// 5 in twins two to a piece, her Bofors in six pieces, her Oerlikons in
// three; and her four screws in one.
//
//   npm i --no-save meshoptimizer@0.22 sharp     (see build/sculpt-source.mjs)
//   node build/prepare-alaska-hull.mjs
import { prepare } from './kriss-hull.mjs';
import { SATSUMA_PAINTS, inSatsuma, usnCruiserPaint, BOOT } from './kriss-paints.mjs';

const RAFTS = [102, 138, 152, 196];
// A turret: its gunhouse and barrels in her box, and the rafts and hoods
// standing on it or hung against its sides -- whatever of those stands
// over `ry`, its foot, inside its plan -- which train with it.
const turret = (x, y, z, ry) => ({ x, y, z, nodes: [66, 68], also: [{ x, y: [ry, y[1] + 1.5], z, nodes: RAFTS }] });
const nodes = (n, size, gap, gun) => ({ auto: { regions: [{}], nodes: n, size, minFaces: 30, gap }, gun });

await prepare({
  // Each turns on the middle of its ring in her hull (the ring survey, build/turn-audit.html):
  // seated at the middle of its foot, a gunhouse that overhangs aft swung off its ring.
  pivots: {main: [[0.0, 58.61], [0.0, 42.96], [0.0, -63.1]], sec: [[0.0, 29.97], [-10.78, 16.68], [10.77, 16.68], [-10.89, -28.81], [10.89, -28.81], [0.0, -50.69]]},
  name: 'Alaska', script: 'build/prepare-alaska-hull.mjs',
  src: 'assets/models/uss_alaska-maximum-compressed.glb',
  out: 'client/js/render/alaskaHull.data.js',
  credit: '"USS Alaska" by kriss50 (https://skfb.ly/ptOqN), CC BY 4.0',
  // The blast bags and the sleeves round the bores go up with the barrels
  // (kriss-hull `bagsUp`).
  bagsUp: true, // every gun kind
  // 246.4 m over all, 9.7 m deep.
  loa: 246.4, draught: 9.7, bow: '+z', groupDepth: 2,
  paints: SATSUMA_PAINTS, deckPaints: ['wood'], paint: inSatsuma(usnCruiserPaint), paintLines: [0, BOOT],
  // Thinned no further than a hundred and fifty thousand faces (fewer, and
  // her small fittings came out crumpled), her mountings no further than 8000.
  deckFallback: 5, decimate: true, hullTris: 150000, mountTris: 8000, hullError: 0.004, amax: 2.0,
  // Whatever hangs clear of her goes.
  floaters: {},
  rigging: { y: 14 },
  kinds: {
    // A on her forecastle and B superfiring over it, C on her quarterdeck
    // facing astern. A's box first, so that what stands on its roof is A's
    // and not B's, whose barrels lie over it. Each trains about the middle of
    // its barbette's ring, not of its gunhouse and the overhang of its back.
    main: { boxes: [
      turret([-6.5, 6.5], [6.0, 9.5], [50.6, 72.6], 6.38),
      turret([-6.5, 6.5], [8.8, 12.3], [35.0, 57.0], 9.17),
      turret([-6.5, 6.5], [5.8, 9.2], [-77.1, -55.1], 6.13),
    ], gun: { guns: 3, minLen: 2, tris: 4500, error: 0.004, pivots: [[0.007, 58.175], [0.007, 42.512], [0.064, -62.631]] } },
    // Her six twin 5 in/38 Mk 38: one at either end of her superstructure,
    // superfiring over B and C, and two a side abreast it.
    sec: nodes([38, 40, 42], [3, 12], 1.0, { guns: 2, minLen: 1.0, tris: 1400, error: 0.006 }),
    // Her fourteen quadruple Bofors and her thirty-four Oerlikons, which
    // train whole.
    quad: nodes([54, 56, 58, 60, 62, 64], [2, 7], 0.3, { whole: true, tris: 1400, error: 0.006 }),
    oer: nodes([48, 50, 52], [0.6, 3], 0.3, { whole: true, tris: 600, error: 0.01 }),
    screw: { auto: { regions: [{}], nodes: [198], size: [2, 8], gap: 0.1, minFaces: 30 } },
  },
});
