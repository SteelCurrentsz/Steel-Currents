// DONOTREDO: the Tosa is remade (Dec 2026 remake pass): her own model in the
// Satsuma's colours and look, the model's game traces and strays taken off,
// and checked (no holes, no misshapes, nothing extra; every mounting trains
// about its own seat). Leave her model and this file as they are.
//
// IJN Tosa off the owner's model of her -- "IJN Tosa Free Model (1920
// Japanese Battleship)" by Mixmamo.studio (https://skfb.ly/pBFBZ), under
// Creative Commons Attribution 4.0, credited on the game's Credits screen --
// through build/kriss-hull.mjs: her hull, her tower, her funnel and her masts
// as one mesh, and every mounting of hers that trains cut free of her, each
// as the model drew it: her five twin 41 cm, two forward and three aft; her
// twenty 14 cm in casemates, ten a side; and her four 8 cm high-angle guns.
//
// The model's pieces are not named for what they are, so each mounting is
// the model's pieces that draw it, by number (LIST=1 lists them): a gunhouse
// and its barrels, a casemate's shield and its gun.
//
//   npm i --no-save meshoptimizer@0.22 sharp     (see build/sculpt-source.mjs)
//   node build/prepare-tosa-hull.mjs
import { prepare } from './kriss-hull.mjs';
import { SATSUMA_PAINTS, inSatsuma, ijnBBPaint, BOOT } from './kriss-paints.mjs';

/** A mounting: the model's pieces that draw it, wherever they stand. */
const by = (...nodes) => ({ x: [-30, 30], y: [-20, 80], z: [-130, 130], nodes, hullToo: true });
/** A casemate a side: its shield and its gun, starboard then port. */
const pair = (s, p) => [by(...s), by(...p)];

await prepare({
  // Each turns on the middle of its ring in her hull (the ring survey, build/turn-audit.html):
  // seated at the middle of its foot, a gunhouse that overhangs aft swung off its ring.
  pivots: {main: [[0.0, 53.18], [0.0, 39.02], [0.0, -25.65], [0.0, -50.23], [0.0, -64.44]]},
  name: 'Tosa', script: 'build/prepare-tosa-hull.mjs',
  src: 'assets/models/ijn_tosa_free_model_1920_japanese_battleship-maximum-compressed.glb',
  out: 'client/js/render/tosaHull.data.js',
  credit: '"IJN Tosa Free Model (1920 Japanese Battleship)" by Mixmamo.studio (https://skfb.ly/pBFBZ), CC BY 4.0',
  // 234.1 m over all, 9.4 m draught: the Tosa's as designed.
  loa: 234.1, draught: 9.4, bow: '+x', groupDepth: 2,
  paints: SATSUMA_PAINTS, deckPaints: ['wood'], paint: inSatsuma((f) => (f.up && f.cy > 2 && !f.kind ? 'wood' : ijnBBPaint(f))), paintLines: [0, BOOT],
  // Thinned no further than a hundred and fifty thousand faces (fewer, and
  // her small fittings came out crumpled), her mountings no further than 8000.
  wireTubes: {},
  innards: {},
  floaters: {},
  // Her stern walk's passage runs right through her side to side; a plate
  // on her centreline closes it (sky showed through her quarter).
  plates: [{ x: 0, y: [1.85, 3.95], z: [-114.7, -110.2], like: [3, 3, -109] },
    // A crack 1-5 cm high runs right through her under her foremost
    // casemates (z 58-61.5, y 4.2-4.3); a plate just inside her side, each
    // side, closes it.
    ...[9.6, -9.6].map((x) => ({ x, y: [4.05, 4.5], z: [57.8, 61.7], like: [Math.sign(x) * 10.35, 3.6, 59.5] }))],
  // At the owner's asking: the boat swung out on its davits at each side of
  // her boat deck, davits and all, and the screen standing along the boat
  // deck's edge before her boats.
  removeFaces: [
    ...[236, 238, 430, 446].map((node) => ({ node, x: [-20, 20], y: [6, 13], z: [11, 19.5] })),
    { node: 262, x: [-13, 13], y: [8.2, 11.4], z: [-14.6, 39] },
    // and the screen's posts.
    { node: 222, x: [7, 11], y: [8.4, 11.2], z: [-4, 5] }, { node: 222, x: [-11, -7], y: [8.4, 11.2], z: [-4, 5] },
    // and her aft boat each side (abreast No.3), with its cradle, its two
    // davits, their falls and their feet.
    ...[284, 348, 282, 360, 270, 450, 256, 428, 444, 414, 268, 422, 442, 266, 426, 438]
      .map((node) => ({ node, x: [-15, 15], y: [4, 9.5], z: [-44.5, -34.5] })),
  ],
  deckFallback: 5, decimate: true, hullTris: 150000, mountTris: 8000, hullError: 0.005, amax: 2.0,
  rigging: { y: 14 },
  kinds: {
    // Her five twin 41 cm/45 3rd Year Type: No.1 on her forecastle and No.2
    // superfiring over it, trained ahead; No.3 abaft her funnel, and No.4
    // superfiring over No.5 on her quarterdeck, trained astern.
    main: { boxes: [by(186, 210), by(140, 184), by(246, 204), by(216, 192), by(230, 264)],
      gun: { guns: 2, minLen: 3, barrelTris: 900, bagsUp: true, bagR: 0.9, test: (q) => q.px1 - q.px0 < 0.90 && q.py1 - q.py0 < 0.90 && q.pz1 - q.pz0 > 9.32, faceFromRoot: 2.45, tris: 3500, error: 0.004, rests: [0, 0, Math.PI, Math.PI, Math.PI] } },
    // Her twenty 14 cm/50 3rd Year Type in casemates, ten a side: six on her
    // main deck and two on her upper deck trained ahead, and two abaft them
    // trained astern.
    sec: { boxes: [
      ...pair([326, 372], [280, 308]),
      ...pair([352, 316], [396, 394]),
      ...pair([332, 368], [392, 390]),
      ...pair([376, 370], [388, 356]),
      ...pair([286, 320], [354, 342]),
      ...pair([314, 300], [340, 294]),
      ...pair([296, 328], [304, 302]),
      ...pair([382, 378], [298, 402]),
      ...pair([288, 318], [400, 290]),
      ...pair([336, 386], [398, 404]),
    ], gun: { whole: true, tris: 500, error: 0.01,
      rests: [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, Math.PI, Math.PI, Math.PI, Math.PI] } },
    // Her four 8 cm/40 3rd Year Type high-angle guns abreast her funnel.
    aa: { boxes: [...pair([440, 416], [432, 436]), ...pair([410, 420], [452, 412])],
      gun: { whole: true, tris: 500, error: 0.01 } },
  },
});
