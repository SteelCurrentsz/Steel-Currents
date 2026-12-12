// DONOTREDO: the Indianapolis is remade (Dec 2026 remake pass): her own model in the
// Satsuma's colours and look, the model's game traces and strays taken off,
// and checked (no holes, no misshapes, nothing extra; every mounting trains
// about its own seat). Leave her model and this file as they are.
//
// USS Indianapolis off the owner's model of her -- "USS Indianapolis" by
// kriss50 (https://skfb.ly/ptOpW), under Creative Commons Attribution 4.0,
// credited on the game's Credits screen -- through build/kriss-hull.mjs: her
// hull, her bridge, her funnels, her masts, her catapults and her boats as one
// mesh in the Satsuma's colours, and every mounting of hers that trains cut
// free of her, each as the model drew it: her three triple 8 in Mk 14
// turrets, her eight single 5 in/25s, her six quadruple 40 mm Bofors and her
// nineteen single 20 mm Oerlikons, as she was armed in 1945; and her four
// screws.
//
// The model draws her in unnamed pieces: her A turret in one (48), B and C in
// another (46), with the life rafts on their roofs and sides among the rafts
// of three more (RAFTS); her 5 in in two, her Bofors in two, her Oerlikons in
// one; and her four screws in one.
//
//   npm i --no-save meshoptimizer@0.22 sharp     (see build/sculpt-source.mjs)
//   node build/prepare-indianapolis-hull.mjs
import { prepare } from './kriss-hull.mjs';
import { SATSUMA_PAINTS, inSatsuma, usnCruiserPaint, BOOT } from './kriss-paints.mjs';

const RAFTS = [100, 102, 104];
// A turret: its gunhouse and barrels in her box, and the rafts standing on it
// or hung against its sides -- whatever of those stands over `ry` inside its
// plan -- which train with it.
const turret = (y, z, ry) => ({ x: [-4.3, 4.3], y, z, nodes: [46, 48], also: [{ x: [-4.3, 4.3], y: [ry, y[1] + 1.5], z, nodes: RAFTS }] });
const nodes = (n, size, gap, gun) => ({ auto: { regions: [{}], nodes: n, size, minFaces: 30, gap }, gun });

await prepare({
  // Each turns on the middle of its ring in her hull (the ring survey, build/turn-audit.html):
  // seated at the middle of its foot, a gunhouse that overhangs aft swung off its ring.
  pivots: {main: [[0.0, 54.03], [0.0, 38.49], [0.0, -65.13]]},
  name: 'Indianapolis', script: 'build/prepare-indianapolis-hull.mjs',
  src: 'assets/models/uss_indianapolis-maximum-compressed.glb',
  out: 'client/js/render/indianapolisHull.data.js',
  credit: '"USS Indianapolis" by kriss50 (https://skfb.ly/ptOpW), CC BY 4.0',
  // 185.9 m over all, 6.4 m deep.
  loa: 185.9, draught: 6.4, bow: '+z', groupDepth: 2,
  paints: SATSUMA_PAINTS, deckPaints: ['wood'], paint: inSatsuma(usnCruiserPaint), paintLines: [0, BOOT],
  // Thinned no further than a hundred and fifty thousand faces (fewer, and
  // her small fittings came out crumpled), her mountings no further than 8000.
  bagsUp: true, // blast bags and their rims go up with the barrels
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
      turret([9.2, 13.2], [46.4, 63.9], 9.4),
      turret([12.1, 16.1], [30.9, 48.3], 12.3),
      turret([6.0, 10.0], [-74.9, -57.5], 6.2),
    ], gun: { guns: 3, minLen: 2, tris: 4500, error: 0.004, pivots: [[-0.003, 51.627], [0, 36.088], [0, -62.73]] } },
    // Her eight single 5 in/25 Mk 19, four a side on her boat deck.
    sec: nodes([50, 52], [1.5, 8], 1.0, { guns: 1, minLen: 1.0, tris: 1200, error: 0.006 }),
    // Her six quadruple Bofors and her nineteen Oerlikons, which train whole.
    quad: nodes([42, 44], [2, 7], 0.3, { whole: true, tris: 1400, error: 0.006 }),
    oer: nodes([40], [0.6, 3], 0.5, { whole: true, tris: 600, error: 0.01 }),
    // Her four screws, in one piece of the model: a box each.
    screw: { boxes: [[-7.7, -64.7], [7.7, -64.7], [-3.95, -79.4], [3.95, -79.4]].map(([x, z]) => ({ x: [x - 2.2, x + 2.2], y: [-6, -1], z: [z - 2.2, z + 2.2], nodes: [180], hullToo: true })) },
  },
});
