// DONOTREDO: the New Mexico is remade (Dec 2026 remake pass): her own model in the
// Satsuma's colours and look, the model's game traces and strays taken off,
// and checked (no holes, no misshapes, nothing extra; every mounting trains
// about its own seat). Leave her model and this file as they are.
//
// USS New Mexico off the owner's model of her -- "USS New Mexico" by kriss50
// (https://skfb.ly/ptOVP), under Creative Commons Attribution 4.0, credited on
// the game's Credits screen -- through build/kriss-hull.mjs: her hull, her
// tower bridge and her funnel as one painted mesh, and her four triple
// 14-inch/50 turrets, twelve 5-inch/51, eight 5-inch/25, Oerlikons,
// .50-calibres and four screws cut free of her.
//
//   node build/prepare-newmexico-hull.mjs
import { prepare } from './kriss-hull.mjs';
import { SATSUMA_PAINTS, inSatsuma, usnPaint, BOOT } from './kriss-paints.mjs';

await prepare({
  // Each turns on the middle of its ring in her hull (the ring survey, build/turn-audit.html):
  // seated at the middle of its foot, a gunhouse that overhangs aft swung off its ring.
  pivots: {main: [[0.0, 46.11], [0.0, 32.41], [0.0, -41.46], [0.0, -55.51]]},
  name: 'New Mexico', script: 'build/prepare-newmexico-hull.mjs',
  src: 'assets/models/uss_new_mexico-maximum-compressed.glb',
  out: 'client/js/render/newmexicoHull.data.js',
  credit: '"USS New Mexico" by kriss50 (https://skfb.ly/ptOVP), CC BY 4.0',
  // The blast bags go up with the barrels (kriss-hull `bagsUp`).
  bagsUp: true, // every gun kind
  loa: 190.2, draught: 9.1, bow: '+z',
  paints: SATSUMA_PAINTS, deckPaints: ['wood'], paint: inSatsuma(usnPaint), paintLines: [0, BOOT],
  // Her decks, given by hand: the reading takes the ledge her bulges make,
  // 3 m up, for her deck. Forecastle deck 7.5 m forward of the break, main
  // deck 5 m abaft it.
  deckRuns: [{ z: [-96, -19], y: 5.0 }, { z: [-19, 97], y: 7.5 }],
  // Thinned no further than a hundred and fifty thousand faces (fewer, and
  // her small fittings came out crumpled), her mountings no further than 8000.
  deckFallback: 8, decimate: true, hullTris: 150000, mountTris: 8000, hullError: 0.004, amax: 2.0,
  // Whatever hangs clear of her goes.
  floaters: {},
  kinds: {
    // Her twelve 5-inch/51, behind their shields on her upper deck and her
    // 01 level, six a side.
    sec: { auto: { regions: [{}], nodes: [40, 42, 44, 46], size: [2, 8], minFaces: 1500, gap: 0.02 }, gun: { whole: true, tris: 900, error: 0.02 } },
    // Her eight 5-inch/25 high-angle guns, four a side abreast her funnel.
    aa5: { auto: { regions: [{}], nodes: [36, 38], size: [2, 6], minFaces: 1000, gap: 0.02 }, gun: { whole: true, tris: 700, error: 0.03 } },
    // Her Oerlikons, about her bridge and her mainmast.
    aa1: { auto: { regions: [{}], nodes: [34], size: [1, 3.5], minFaces: 400, gap: 0.01 }, gun: { whole: true, tris: 240, error: 0.04 } },
    // And four .50-calibre Brownings in her foretop.
    mg: { auto: { regions: [{}], nodes: [56], size: [0.8, 3], minFaces: 200, gap: 0.01 }, gun: { whole: true, tris: 160, error: 0.04 } },
    // Her four screws, the inner pair aft of the outer.
    screw: { boxes: [
      { x: [1.2, 5.2], y: [-8.6, -4.2], z: [-84.9, -82.3] },
      { x: [-5.2, -1.2], y: [-8.6, -4.2], z: [-84.9, -82.3] },
      { x: [6.6, 9.8], y: [-8.6, -4.0], z: [-72.9, -70.3] },
      { x: [-9.8, -6.6], y: [-8.6, -4.0], z: [-72.9, -70.3] },
    ], min: 20, hullToo: true, nodes: [150] },
    // And her four triple 14-inch/50 turrets, two forward and two aft, the
    // inner of each pair superfiring.
    main: { boxes: [
      { x: [-5.8, 5.8], y: [8.4, 11.75], z: [37.6, 62.6], hullToo: true },
      { x: [-5.8, 5.8], y: [11.9, 15.6], z: [23.7, 48.7], hullToo: true },
      { x: [-5.8, 5.8], y: [9.5, 13.0], z: [-57.7, -32.8], hullToo: true },
      { x: [-5.8, 5.8], y: [6.0, 9.4], z: [-71.8, -46.8], hullToo: true },
    ], gun: { guns: 3, minLen: 4, tris: 3000, barrelTris: 800, rests: [0, 0, Math.PI, Math.PI],
      pivots: [[0, 44.51], [0, 30.58], [0, -39.64], [0, -53.69]],
      test: (p) => p.pz1 - p.pz0 > 4 && p.px1 - p.px0 < 1.2 && p.py1 - p.py0 < 1.2 } },
  },
});
