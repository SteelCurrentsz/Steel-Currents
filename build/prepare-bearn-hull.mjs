// DONOTREDO: the Béarn is remade (Dec 2026 remake pass): her own model in the
// Satsuma's colours and look, the model's game traces and strays taken off,
// and checked (no holes, no misshapes, nothing extra; every mounting trains
// about its own seat). Leave her model and this file as they are.
//
// Béarn off the owner's model of her -- "Béarn" by
// KojfDiscord
// (https://sketchfab.com/3d-models/bearn-world-of-warships-c761167e76af4478b4b87f46e636b25d),
// under Creative Commons Attribution 4.0, credited on the game's Credits
// screen -- through build/kriss-hull.mjs.
//
//   npm i --no-save meshoptimizer@0.22 sharp     (see build/sculpt-source.mjs)
//   node build/prepare-bearn-hull.mjs
import { prepare } from './kriss-hull.mjs';
import { SATSUMA_PAINTS, inSatsuma, mnPaint, BOOT } from './kriss-paints.mjs';

const PI = Math.PI;

await prepare({
  name: 'Bearn', script: 'build/prepare-bearn-hull.mjs',
  src: 'assets/models/bearn_world_of_warships-balanced-compressed.glb',
  out: 'client/js/render/bearnHull.data.js',
  credit: '"Béarn" by KojfDiscord (https://sketchfab.com/3d-models/bearn-world-of-warships-c761167e76af4478b4b87f46e636b25d), CC BY 4.0',
  // 182.6 m over all, 9.3 m draught.
  loa: 182.6, draught: 9.3, bow: '+z', groupDepth: 2,
  // Her flight deck is carrier.js's own; the decks left of the model are
  // steel, in the Satsuma's grey.
  paints: SATSUMA_PAINTS, deckPaints: ['wood'], paint: inSatsuma(mnPaint, { deck: () => false }), paintLines: [0, BOOT],
  // Thinned no further than a hundred and fifty thousand faces (fewer, and
  // her small fittings came out crumpled), her mountings no further than 8000.
  deckFallback: 9, decimate: true, hullTris: 150000, mountTris: 8000, hullError: 0.004, amax: 2.0,
  shiftX: 1.77, rigging: { y: 20 },
  // The flag at her masthead.
  drop: ['Object_27'],
  ...(process.env.NOCV ? {} : { carrier: { minY: 12, island: { x0: -20, x1: -10.5, z0: 3, z1: 43, face: -11 } } }),
  floaters: {},
  wireTubes: {},
  innards: {},
  kinds: {
    // Her 155 mm singles in their shields on sponsors at her deck edge, two
    // pairs forward and a pair aft.
    main: { auto: { regions: [{ y: [9, 15] }], nodes: [47, 75, 76, 77], gap: 0.3, size: [2, 5], minFaces: 2000 },
      gun: { whole: true, tris: 900, error: 0.01 } },
    // Her 75 mm high-angle singles, four at either end.
    dp: { auto: { regions: [{ y: [9, 15] }], nodes: [72, 73], gap: 0.2, size: [0.8, 3], minFaces: 800 },
      gun: { whole: true, tris: 600, error: 0.01 } },
    // Her 37 mm twins in the galleries aft.
    aa2: { auto: { regions: [{ y: [13, 16] }], nodes: [53, 54], gap: 0.2, size: [1, 3], minFaces: 800 },
      gun: { whole: true, tris: 500, error: 0.01 } },
    // Her 13.2 mm quadruple Hotchkiss.
    mg: { auto: { regions: [{ y: [9, 29] }], nodes: [79], gap: 0.2, size: [0.8, 3], minFaces: 300 },
      gun: { whole: true, tris: 400, error: 0.02 } },
  },
});
