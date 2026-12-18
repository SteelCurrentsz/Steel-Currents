// DONOTREDO: the Illustrious is remade (Dec 2026 remake pass): her own model in the
// Satsuma's colours and look, the model's game traces and strays taken off,
// and checked (no holes, no misshapes, nothing extra; every mounting trains
// about its own seat). Leave her model and this file as they are.
//
// HMS Illustrious off the owner's model of her -- "CV HMS Illustrious (War
// Thunder)" by KojfDiscord, under Creative Commons Attribution 4.0,
// credited on the game's Credits screen -- through build/kriss-hull.mjs: her
// hull and her island as one mesh in the Satsuma's colours; her flight deck taken up
// and its outline kept for carrier.js to lay her runway over with her two
// lifts cut through it; and her eight twin 4.5-inch in their BD gunhouses at
// the four corners of her flight deck and her six eight-barrelled pom-poms,
// about her island and her deck edge, cut free of her, each as the model drew
// it. Her W/T masts, which the model draws lowered flat thirty metres out
// over the water with their aerial strung between them, come off her.
//
//   npm i --no-save meshoptimizer@0.22 sharp     (see build/sculpt-source.mjs)
//   node build/prepare-illustrious-hull.mjs
import { prepare } from './kriss-hull.mjs';
import { borrowGuns } from './borrow-guns.mjs';
import { SATSUMA_PAINTS, inSatsuma, rnPaint, BOOT } from './kriss-paints.mjs';

await prepare({
  name: 'Illustrious', script: 'build/prepare-illustrious-hull.mjs',
  src: 'assets/models/cv_hms_illustrious_war_thunder-maximum-compressed.glb',
  out: 'client/js/render/illustriousHull.data.js',
  credit: '"CV HMS Illustrious" by KojfDiscord (https://sketchfab.com/3d-models/cv-hms-illustrious-war-thunder-472e192959ae49b3b38a0df8c0340a37), CC BY 4.0',
  // 225.6 m (740 ft) over all, 8.8 m draught. Her length and beam are her
  // hull's, measured low, not the reach of her lowered masts.
  loa: 225.6, draught: 8.8, bow: '+z', endsBelow: 15,
  // Her flight deck is carrier.js's own; the decks left of the model are
  // steel, in the Satsuma's grey.
  paints: SATSUMA_PAINTS, deckPaints: ['wood'], paint: inSatsuma(rnPaint, { deck: () => false }), paintLines: [0, BOOT],
  // Thinned no further than a hundred and fifty thousand faces (fewer, and
  // her small fittings came out crumpled), her mountings no further than 8000.
  deckFallback: 10, decimate: true, hullTris: 150000, mountTris: 8000, hullError: 0.004, amax: 2.0,
  rigging: { y: 14 },
  // Her island to starboard, her funnel built into it.
  // Her lowered W/T masts and their aerial, outboard of her deck edges.
  remove: [{ x: [17.2, 40], y: [5, 14], hullToo: true, wires: true }, { x: [-40, -17.2], y: [5, 14], hullToo: true, wires: true }],
  carrier: { minY: 10, island: { x0: -19.5, x1: -8.4, z0: -6, z1: 44, face: -8.9 } },
  floaters: {},
  wireTubes: {},
  // Her skeleton's bulkheads are drawn in with her shell (node 75).
  innards: { runs: [75] },
  // The strip along her waterline (node 4) is her side: cut along the paint
  // lines with her shell.
  hull: [45, 48, 75, 4],
  cutAll: true,
  // The game's stock flag, flown at her masthead: a flat 388-face cloth.
  removeFaces: [{ node: 6, x: [-13.8, -13.4], y: [42.1, 43.8], z: [21.5, 24.0] },
    // A bulkhead of her skeleton right across her at her bow (z 101.9), welded
    // into her shell's run, stood out through her plating up to 1.6 m either
    // side from her forefoot to her forecastle (18 Dec 2026).
    { x: [-7.2, 7.2], y: [-8.8, 7.8], z: [101.5, 102.3], facing: 'z' }],
  kinds: {
    dp: { auto: { regions: [{}], nodes: [41, 50, 55, 56, 57], size: [3, 8], minFaces: 900, gap: 0.05 }, gun: { whole: true, tris: 1200, error: 0.01 } },
    pp8: { auto: { regions: [{}], nodes: [19, 20, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 77, 82, 83, 88, 91], size: [2.5, 6], minFaces: 5000, gap: 0.05 },
      gun: { whole: true, tris: 4000, error: 0.004 } },
  },
});
// The model draws her 4.5-inch twins as rough blocks with no barrels of
// their own (a thousand faces). They are her own guns all the same, the
// 4.5-inch Mk III twin in its BD gunhouse, drawn off the Renown's model of
// the same mounting (her ten, cut and checked), in the Satsuma's paints:
// their barrels cut free, they elevate. (The Dido's 5.25-inch stood in for
// them from 13 to 18 Dec 2026; the owner asked for her own guns back.)
await borrowGuns('client/js/render/illustriousHull.data.js', { dp: ['renown', 'sec'] }, { paint: [[0x25, 0x27, 0x2c], [0x13, 0x14, 0x17]], retrain: false });
