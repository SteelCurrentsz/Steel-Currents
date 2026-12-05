// N3, the 18-inch battleship the Admiralty drew in 1921 alongside the G3 and
// never ordered once the Washington Treaty was signed, cut from the owner's
// model of her as she might have been refitted -- "N3 Class
// Battleship Refit" by HMS Maid Nelson
// (https://sketchfab.com/3d-models/n3-class-battleship-refit-0935b26c922e4d8ab49d22b9cd0fdffd).
// Used with the owner's permission (the model is CC BY-NC-ND 4.0). She is cut
// from the model's own pieces by build/kriss-hull.mjs, as any ship is: her
// hull, her upperworks and every mounting, each where the model has it.
//
// Her mountings, as the model has her refitted: three triple 18-inch, A and B
// forward and X abaft her tower, B and X each with a twin STAAG Bofors on her
// roof; six twin 5.25-inch; eight sextuple Bofors, two twin Bofors and four
// more STAAGs; twelve single Bofors and her Oerlikons.
//
//   npm i --no-save meshoptimizer@0.22 sharp     (see build/sculpt-source.mjs)
//   node build/prepare-n3-hull.mjs
import { prepare } from './kriss-hull.mjs';
import { RENOWN_PAINTS, renownPaint, BOOT } from './kriss-paints.mjs';

const PI = Math.PI;

const BASE = {
  name: 'N3', script: 'build/prepare-n3-hull.mjs',
  src: 'assets/models/n3_class_battleship_refit-balanced-compressed.glb',
  // 249.9 m over all (820 ft), 10.1 m draught, as designed.
  loa: 249.9, draught: 10.1, bow: '+z', groupDepth: 2,
  paints: RENOWN_PAINTS, paint: renownPaint, paintLines: [0, BOOT],
  deckFallback: 7, decimate: true, hullTris: 60000, hullError: 0.004, amax: 2.0,
};

// Every mounting of hers, cut from the model where it stands: each kind
// found by the name the model gives its pieces.
await prepare({
  ...BASE,
  out: 'client/js/render/n3Hull.data.js',
  credit: '"N3 Class Battleship Refit" by HMS Maid Nelson (https://sketchfab.com/3d-models/n3-class-battleship-refit-0935b26c922e4d8ab49d22b9cd0fdffd), used with the owner\'s permission',
  rigging: { y: 16 },
  kinds: {
    main: { boxes: [
      { x: [-7, 7], y: [7, 12], z: [46, 75], nodes: [61, 57, 59, 63], hullToo: true },
      { x: [-7, 7], y: [10, 18], z: [28, 57], nodes: [34, 28, 30, 36, 44, 45], hullToo: true },
      { x: [-7, 7], y: [7, 15], z: [-29.5, -0.5], nodes: [13, 7, 9, 15, 23, 24], hullToo: true },
    ], gun: { whole: true, tris: 4500, error: 0.004, rests: [0, 0, PI] } },
    sec: { auto: { regions: [{}], names: 'bgs065', byNode: true, gap: 0.3, size: [3, 12], minFaces: 300 },
      gun: { whole: true, tris: 1600, error: 0.008 } },
    aa6: { auto: { regions: [{}], names: 'bga033_40mm_bofors_mk_vi9', byNode: true, gap: 0.2, size: [2, 7], minFaces: 1000 },
      gun: { whole: true, tris: 1200, error: 0.01 } },
    aa2: { auto: { regions: [{}], names: 'bga033_40mm_bofors_mk_vi(4)?_bga', byNode: true, gap: 0.2, size: [2, 7], minFaces: 1000 },
      gun: { whole: true, tris: 1000, error: 0.01 } },
    staag: { auto: { regions: [{}], names: 'bga036_staag_markv_[13]_bga', byNode: true, gap: 0.2, size: [2, 7], minFaces: 1000 },
      gun: { whole: true, tris: 1200, error: 0.01 } },
    aa1: { auto: { regions: [{}], names: 'bga061', gap: 0.2, size: [1, 4], minFaces: 500 },
      gun: { whole: true, tris: 500, error: 0.02 } },
    oer: { auto: { regions: [{}], names: 'bga007', gap: 0.2, size: [0.5, 3], minFaces: 150 },
      gun: { whole: true, tris: 260, error: 0.05 } },
  },
});
