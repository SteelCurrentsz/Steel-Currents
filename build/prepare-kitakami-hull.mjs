// DONOTREDO: the Kitakami is remade (Dec 2026 remake pass): her own model in the
// Satsuma's colours and look, the model's game traces and strays taken off,
// and checked (no holes, no misshapes, nothing extra; every mounting trains
// about its own seat). Leave her model and this file as they are.
//
// IJN Kitakami off the owner's model of her -- "Japanese Cruiser Kitakami" by
// kriss50 (https://skfb.ly/ptTKo), under Creative Commons Attribution 4.0,
// credited on the game's Credits screen -- through build/kriss-hull.mjs: her
// hull, bridge, three funnels, masts and deckhouses as one painted mesh, and
// every mounting of hers that trains cut free of her, each as the model drew
// it as she was rebuilt in 1941 as a torpedo cruiser: her 14 cm/50 abreast
// her bridge; her ten quadruple banks of 61 cm tubes, five a side on the
// sponsons along her waist; and her twin 25 mm on her bridge.
//
//   node build/prepare-kitakami-hull.mjs
import { prepare } from './kriss-hull.mjs';
import { loftBottom } from './loft-bottom.mjs';
import { SATSUMA_PAINTS, inSatsuma, ijnPaint, BOOT } from './kriss-paints.mjs';

/** A quadruple bank of 61 cm tubes on her sponson, its housing aft and its tubes reaching forward from z0 to z1. */
const bank = (side, z0, z1) => ({ x: side > 0 ? [2.6, 8.2] : [-8.2, -2.6], y: [4.0, 8.0], z: [z0, z1] });

await prepare({
  // Each turns on the middle of its own round base (the ring survey, build/turn-audit.html).
  pivots: { tubes: [[5.1, -41.65], [-5.1, -41.68], [5.46, -27.18], [-5.47, -27.19], [5.62, -13.04], [-5.6, -13], [5.86, 1.81], [-5.87, 1.79], [5.58, 15.21], [-5.61, 15.24]] },
  // Each stowed as before its pivot moved (kriss-hull `rests`).
  rests: { tubes: [0, 0, 0, 0, 0, 0, 0, 0, 0, 0] },
  name: 'Kitakami', script: 'build/prepare-kitakami-hull.mjs',
  src: 'assets/models/japanese_cruiser_kitakami-maximum-compressed.glb',
  out: 'client/js/render/kitakamiHull.data.js',
  credit: '"Japanese Cruiser Kitakami" by kriss50 (https://skfb.ly/ptTKo), CC BY 4.0',
  // 162.15 m over all, 4.8 m draught.
  loa: 162.15, draught: 4.8, bow: '+z',
  paints: SATSUMA_PAINTS, deckPaints: ['wood'], paint: inSatsuma(ijnPaint), paintLines: [0, BOOT],
  // Thinned no further than a hundred and fifty thousand faces (fewer, and
  // her small fittings came out crumpled), her mountings no further than 8000.
  deckFallback: 5, decimate: true, hullTris: 150000, mountTris: 8000, hullError: 0.004, amax: 2.0,
  // Her hull is drawn in five sections (nodes 76, 78, 136, 138, 144) whose
  // bottoms don't meet: light showed through the cracks between them under
  // her. Under water she is plated again in one skin lofted through them
  // (build/loft-bottom.mjs), from forward of her screws.
  reshape: (model) => loftBottom(model, { hull: [76, 78, 136, 138, 144], aft: -67 }),
  floaters: {},
  wireTubes: {},
  innards: {},
  kinds: {
    // Her 14 cm/50 3rd Year Type, a pair abreast her bridge, trained ahead.
    main: { boxes: [
      { x: [2.6, 6.6], y: [6.6, 10.4], z: [35.6, 44.0] },
      { x: [-6.6, -2.6], y: [6.6, 10.4], z: [35.6, 44.0] },
    ], gun: { whole: true, tris: 1400, error: 0.01 } },
    // Her forty 61 cm Type 92 tubes in ten quadruple banks, five a side.
    tubes: { boxes: [[-46.4, -35.4], [-32.0, -21.4], [-18.0, -7.4], [-3.0, 7.6], [11.6, 20.8]].flatMap(([a, b]) => [bank(1, a, b), bank(-1, a, b)]),
      gun: { tubes: 4, tris: 1400, rest: 'axis' } },
    // Her twin 25 mm Type 96, one a side on her bridge.
    // her sighting telescopes, no guns: left on her hull
    //     aa2: { auto: { regions: [{ y: [11, 15], z: [40, 48] }], nodes: [160], size: [0.8, 3], minFaces: 300, gap: 0.2 },
    //       gun: { whole: true, tris: 500, error: 0.02 } },
  },
});
