// DONOTREDO: the Tenryu is remade (Dec 2026 remake pass): her own model in the
// Satsuma's colours and look, the model's game traces and strays taken off,
// and checked (no holes, no misshapes, nothing extra; every mounting trains
// about its own seat). Leave her model and this file as they are.
//
// IJN Tenryū off the owner's model of her sister -- "Japanese Cruiser
// Tatsuta" by kriss50 (https://skfb.ly/ptRpM), under Creative Commons
// Attribution 4.0, credited on the game's Credits screen -- through
// build/kriss-hull.mjs: her hull, bridge, three funnels, masts and deckhouses
// as one painted mesh, and every mounting of hers that trains cut free of
// her, each as the model drew it: her four single 14 cm/50 on her centreline,
// two forward and two aft; and her two triple banks of 53 cm tubes.
//
//   node build/prepare-tenryu-hull.mjs
import { prepare } from './kriss-hull.mjs';
import { loftBottom } from './loft-bottom.mjs';
import { SATSUMA_PAINTS, inSatsuma, ijnPaint, BOOT } from './kriss-paints.mjs';

/**
 * A 14 cm/50 on her centreline at z, its foot at y; `dir` the way the model
 * draws her barrel (+1 ahead, -1 astern). Her barrel reaches out of the box,
 * so a lane along it (`also`, long runs only) gives it to her: left in her
 * hull, it stayed behind when she trained (Guns that aim, 20 Dec 2026).
 */
const gun = (z, y, dir) => ({
  x: [-2.2, 2.2], y: [y - 0.3, y + 3.6], z: [z - 3.4, z + 4.4],
  also: [{ x: [-0.7, 0.7], y: [y + 0.4, y + 3.6], z: dir > 0 ? [z, z + 8] : [z - 8, z], minSize: 2.5 }],
});

await prepare({
  name: 'Tenryu', script: 'build/prepare-tenryu-hull.mjs',
  src: 'assets/models/japanese_cruiser_tatsuta-maximum-compressed.glb',
  out: 'client/js/render/tenryuHull.data.js',
  credit: '"Japanese Cruiser Tatsuta" by kriss50 (https://skfb.ly/ptRpM), CC BY 4.0',
  // 142.9 m over all, 4.0 m draught.
  loa: 142.9, draught: 4.0, bow: '+z',
  paints: SATSUMA_PAINTS, deckPaints: ['wood'], paint: inSatsuma(ijnPaint), paintLines: [0, BOOT],
  // Thinned no further than a hundred and fifty thousand faces (fewer, and
  // her small fittings came out crumpled), her mountings no further than 8000.
  deckFallback: 4.5, decimate: true, hullTris: 150000, mountTris: 8000,
  // Her hull is drawn in five sections (nodes 56, 150, 152, 154, 156) whose
  // bottoms don't meet: light showed through the cracks between them under
  // her. Under water she is plated again in one skin lofted through them
  // (build/loft-bottom.mjs), from forward of her screws.
  reshape: (model) => loftBottom(model, { hull: [56, 150, 152, 154, 156], aft: -60 }),
  floaters: {},
  wireTubes: {},
  innards: {},
  kinds: {
    // Her four 14 cm/50 3rd Year Type: No.1 on her forecastle and No.2 abaft
    // her bridge, No.3 and No.4 on her after deckhouse and quarterdeck.
    main: { boxes: [gun(51.2, 6.5, 1), gun(33.0, 6.5, -1), gun(-31.8, 6.4, 1), gun(-44.6, 6.4, 1)],
      gun: { whole: true, tris: 1400, error: 0.01 } },
    // Her two triple banks of 53 cm tubes on her centreline.
    tubes: { boxes: [
      { x: [-2.6, 2.6], y: [3.6, 6.6], z: [21.0, 30.0] },
      { x: [-2.6, 2.6], y: [3.6, 6.6], z: [-22.6, -13.8] },
    ], gun: { tubes: 3, tris: 1200, rest: 'axis' } },
  },
});
