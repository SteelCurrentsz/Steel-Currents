// DONOTREDO: the Midway is remade (Dec 2026 remake pass): her own model in the
// Satsuma's colours and look, the model's game traces and strays taken off,
// and checked (no holes, no misshapes, nothing extra; every mounting trains
// about its own seat). Leave her model and this file as they are.
//
// USS Midway (CVB-41) off the owner's model of her -- "USS Midway" by
// shangus930 (https://sketchfab.com/3d-models/uss-midway-6925890e1e8b43e6a0f2816becba0d00),
// under Creative Commons Attribution 4.0, credited on the game's Credits
// screen -- through build/kriss-hull.mjs.
//
//   npm i --no-save meshoptimizer@0.22 sharp     (see build/sculpt-source.mjs)
//   node build/prepare-midwaycv-hull.mjs
import { prepare } from './kriss-hull.mjs';
import { SATSUMA_PAINTS, inSatsuma, usnPaint, BOOT } from './kriss-paints.mjs';

const PI = Math.PI;

await prepare({
  name: 'Midway', script: 'build/prepare-midwaycv-hull.mjs',
  src: 'assets/models/uss_midway-balanced-compressed.glb',
  out: 'client/js/render/midwaycvHull.data.js',
  credit: '"USS Midway" by shangus930 (https://sketchfab.com/3d-models/uss-midway-6925890e1e8b43e6a0f2816becba0d00), CC BY 4.0',
  // 295.0 m over all (968 ft), 10.0 m draught, as completed in 1945.
  loa: 295.0, draught: 10.0, bow: '+z', groupDepth: 2,
  // Her flight deck is carrier.js's own; the decks left of the model (her
  // hangar deck, her forecastle) are steel, in the Satsuma's grey.
  paints: SATSUMA_PAINTS, deckPaints: ['wood'], paint: inSatsuma(usnPaint, { deck: () => false }), paintLines: [0, BOOT],
  // Thinned no further than a hundred and fifty thousand faces (fewer, and
  // her small fittings came out crumpled), her mountings no further than 8000.
  deckFallback: 12, decimate: true, hullTris: 150000, mountTris: 8000, hullError: 0.004, amax: 2.0,
  // Whatever hangs clear of her goes.
  floaters: {},
  rigging: { y: 22 },
  // Her island to starboard, and the decks of its galleries.
  carrier: { minY: 13, island: { x0: -30, x1: -13, z0: -22, z1: 34, face: -14.5 } },
  kinds: {
    // Her eighteen single 5"/54 Mk 39 in their gunhouses along her upper
    // galleries, nine a side, each the model's own with its barrel.
    five: { auto: { regions: [{ y: [10, 15] }], nodes: [144, 146], gap: 0.3, size: [2, 11], minFaces: 300, each: 828 },
      gun: { whole: true, tris: 1200, error: 0.01 } },
    // Her twenty-one quadruple Bofors: in the tubs along her lower galleries,
    // two at her bow, two at her stern and two by her island. (The model has
    // no Oerlikons.)
    aa4: { auto: { regions: [{ y: [7.3, 32] }], nodes: [100, 102, 104, 106, 108, 110, 112, 114, 118, 120, 122, 134, 136, 140, 142], gap: 0.3, size: [2, 9], minFaces: 300 },
      gun: { whole: true, tris: 900, error: 0.01 } },
  },
});
