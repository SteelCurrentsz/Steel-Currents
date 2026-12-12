// DONOTREDO: the Des Moines is remade (Dec 2026 remake pass): her own model in the
// Satsuma's colours and look, the model's game traces and strays taken off,
// and checked (no holes, no misshapes, nothing extra; every mounting trains
// about its own seat). Leave her model and this file as they are.
//
// USS Des Moines off the owner's model of her sister Salem -- "USS Salem
// (CA-139)" by kriss50 (https://skfb.ly/ptKUo), under Creative Commons
// Attribution 4.0, credited on the game's Credits screen -- through
// build/kriss-hull.mjs: her hull, her bridge, her funnels, her masts and her
// boats as one mesh in the Satsuma's colours, and every mounting of hers that
// trains cut free of her, each as the model drew it: her three triple 8 in/55
// Mk 16 turrets, her six twin 5 in/38s, her ten twin 3 in/50s and her eight
// single Oerlikons, as the class was completed; and her four screws.
//
// The model carries more light guns than she did: twelve twin 3 in/50s and
// twelve Oerlikons, where the Navy's history of her gives her twenty 3 in and
// eight 20 mm as completed. The two twin 3 in/50s on her forecastle (pieces
// 66 and 68) and two pairs of the Oerlikons are taken off her.
//
//   npm i --no-save meshoptimizer@0.22 sharp     (see build/sculpt-source.mjs)
//   node build/prepare-desmoines-hull.mjs
import { prepare } from './kriss-hull.mjs';
import { SATSUMA_PAINTS, inSatsuma, usnCruiserPaint, BOOT } from './kriss-paints.mjs';

const turret = (z, nodes, also) => ({ x: [-6.5, 6.5], y: [7, 18], z, nodes, hullToo: true, ...(also ? { also: [also] } : {}) });
const auto = (nodes, size, gap, gun) => ({ auto: { regions: [{}], nodes, size, minFaces: 20, gap }, gun });

await prepare({
  // Each turns on the middle of its ring in her hull (the ring survey, build/turn-audit.html):
  // seated at the middle of its foot, a gunhouse that overhangs aft swung off its ring.
  pivots: {main: [[0.0, 59.57], [0.0, 44.93], [0.0, -55.88]], sec: [[0.0, 31.88], [-8.48, 21.42], [8.46, 21.42], [-9.34, -25.53], [9.36, -25.53], [0.0, -42.81]]},
  name: 'Salem', script: 'build/prepare-desmoines-hull.mjs',
  src: 'assets/models/uss_salem_ca-139-maximum-compressed.glb',
  out: 'client/js/render/desmoinesHull.data.js',
  credit: '"USS Salem (CA-139)" by kriss50 (https://skfb.ly/ptKUo), CC BY 4.0',
  // The blast bags go up with the barrels (kriss-hull `bagsUp`).
  bagsUp: true, // every gun kind
  // 218.4 m over all, 7.0 m deep. Her weather deck was teak, as the Salem's
  // still is.
  loa: 218.4, draught: 7.0, bow: '+z', groupDepth: 2,
  paints: SATSUMA_PAINTS, deckPaints: ['wood'], paint: inSatsuma(usnCruiserPaint), paintLines: [0, BOOT],
  // Thinned no further than a hundred and fifty thousand faces (fewer, and
  // her small fittings came out crumpled), her mountings no further than 8000.
  deckFallback: 5, decimate: true, hullTris: 150000, mountTris: 8000, hullError: 0.004, amax: 2.0,
  // The light guns she did not carry as completed: the two twin 3 in/50s on
  // her forecastle, and the Oerlikons abreast B's barbette and the after pair
  // on her quarterdeck.
  drop: [/^Object_6[68]$/],
  removeFaces: [{ node: 44, z: [33.45, 34.95] }, { node: 44, z: [-70.15, -68.65] }],
  // Whatever hangs clear of her goes.
  floaters: {},
  rigging: { y: 14 },
  kinds: {
    // A on her forecastle and B superfiring over it, C on her quarterdeck
    // facing astern. B's and C's gunhouses are one piece of the model (76);
    // A's (78) also draws the rangefinder hood and the fittings on B's roof,
    // which go round with B.
    main: { boxes: [
      turret([50, 72], [78]),
      turret([30, 62], [76], { x: [-6.5, 6.5], y: [7, 18], z: [30, 50], nodes: [78] }),
      turret([-72, -38], [76]),
    ], gun: { guns: 3, minLen: 2, tris: 4500, error: 0.004, pivots: [[0, 58.398], [0, 43.764], [0, -54.71]] } },
    // Her six twin 5 in/38 Mk 38: two a side abreast her superstructure, one
    // on her centreline at either end of it.
    sec: auto([46, 48, 50], [3, 12], 1.0, { guns: 2, minLen: 1.0, tris: 2500, error: 0.004 }),
    // Her ten twin 3 in/50 Mk 33, a piece apiece; and her eight Oerlikons,
    // which train whole.
    tri: auto([52, 54, 56, 58, 60, 62, 64, 70, 72, 74], [2, 7], 0.5, { guns: 2, minLen: 1.2, tris: 2500, error: 0.004 }),
    oer: auto([44], [0.6, 3], 0.3, { whole: true, tris: 600, error: 0.01 }),
    // Her four screws, in one piece of the model (194): a box each.
    screw: { boxes: [[-8.27, -72.24], [8.27, -72.24], [-4.87, -89.31], [4.87, -89.31]].map(([x, z]) => ({ x: [x - 2.3, x + 2.3], y: [-7.2, -2.4], z: [z - 2.3, z + 2.3], nodes: [194], hullToo: true })) },
  },
});
