// DONOTREDO: the Kurfürst is remade (Dec 2026 remake pass): her own model in the
// Satsuma's colours and look, the model's game traces and strays taken off,
// and checked. Leave this script as it is.
//
// KMS Großer Kurfürst off the owner's model of her -- "Grosser Kurfürst
// Battleship (World of Warships)" by KojfDiscord
// (https://sketchfab.com/3d-models/grosser-kurfurst-battleship-world-of-warships-a909ed024ffe4a6680d3fbe172ec7faf),
// under Creative Commons Attribution 4.0, credited on the game's Credits
// screen -- through build/kriss-hull.mjs: her hull, her tower, her funnel,
// her masts and every fitting on her as one mesh in the Satsuma's colours,
// and every gun of hers cut free of her as the model drew it: her four
// triple 42 cm, Anton and Bruno forward and Caesar and Dora aft; her four
// twin 15 cm turrets; her ten twin 12.8 cm; her eight twin 5.5 cm (one on
// Bruno's roof and one on Caesar's, riding them); her six twin 3.7 cm, her
// four 2 cm Vierlinge and her eight single 2 cm; and her three screws.
//
// Nothing of the game it came from is kept: the model's own pictures (its
// camouflage, its deck markings) are never used, her decks are planked and
// her plating painted in the Satsuma's colours, and her rigging is drawn as
// round wires.
//
// The model draws a kind of fitting to a piece (a "material" of it), so each
// kind of gun is found by its pieces: the main turrets are nodes 60 (aft) and
// 61 (forward) with their roof rangefinders (75), the 15 cm 87, the 12.8 cm
// 100-102, the 5.5 cm 51-53, the 3.7 cm 73-74, the Vierlinge 55-56, the
// single 2 cm 39 and the screws 15 and 89. Boats, searchlights and directors
// stay on her.
//
// Floated on the model's own waterline (her keel 8.9 m under it) and made
// 1.5 m taller above it (build/raise-freeboard.mjs), as the old model of her
// was at the owner's asking: on her own she stood lower than the Bismarck.
//
//   npm i --no-save meshoptimizer@0.22 sharp     (see build/sculpt-source.mjs)
//   node build/prepare-kurfurst-hull.mjs
import { prepare } from './kriss-hull.mjs';
import { raised } from './raise-freeboard.mjs';
import { SATSUMA_PAINTS, inSatsuma, kmPaint, BOOT } from './kriss-paints.mjs';

const PI = Math.PI;
// Her weather deck planked all over (onWeatherDeck, in inSatsuma), whichever
// way the model winds its faces (half her deck is wound upside down); the
// model's deck picture, grey patches over it, is not used.
const paint = inSatsuma(kmPaint);
const MAIN = [60, 61, 75];
/** Every mounting of a kind, found by the model's pieces that draw it. */
const auto = (nodes, size, gun, more) => ({ auto: { regions: [{}], nodes, size, minFaces: 40, gap: 0.3, byNode: false, ...more }, gun });

await prepare(raised({
  name: 'Großer Kurfürst', script: 'build/prepare-kurfurst-hull.mjs',
  src: 'assets/models/GrosserKurfurst.glb',
  out: 'client/js/render/kurfurstHull.data.js',
  credit: '"Grosser Kurfürst Battleship" by KojfDiscord, CC BY 4.0',
  loa: 282, draught: 8.9, bow: '+z', groupDepth: 2,
  bagsUp: true,
  paints: SATSUMA_PAINTS, deckPaints: ['wood'], paint, paintLines: [0, BOOT],
  // Thinned no further than a hundred and fifty thousand faces, her
  // mountings hardly at all: thinned hard, her 12.8 cm and 5.5 cm came out
  // crumpled and their barrels worn thin.
  deckFallback: 5, decimate: true, hullTris: 150000, mountTris: 8000, hullError: 0.004, amax: 2.0,
  weldHalves: true,
  // Her weather deck, read off her as built (a column of rays at her side
  // every 2 m, faired): read for itself it came and went where her fittings
  // stand, and the planks with it, in bands across her deck.
  deckRuns: [
    { z: [-132, -128], y: 5.25 }, { z: [-128, -124], y: 5.23 }, { z: [-124, -120], y: 5.21 }, { z: [-120, -116], y: 5.19 },
    { z: [-116, -112], y: 5.16 }, { z: [-112, -108], y: 5.14 }, { z: [-108, -104], y: 5.12 }, { z: [-104, -100], y: 5.1 },
    { z: [-100, -96], y: 5.08 }, { z: [-96, -92], y: 5.07 }, { z: [-92, -88], y: 5.07 }, { z: [-88, -84], y: 5.07 },
    { z: [-84, -80], y: 5.07 }, { z: [-80, -76], y: 5.07 }, { z: [-76, -72], y: 5.07 }, { z: [-72, -68], y: 5.07 },
    { z: [-68, -64], y: 5.07 }, { z: [-64, -60], y: 5.07 }, { z: [-60, -56], y: 5.07 }, { z: [-56, -52], y: 5.07 },
    { z: [-52, -48], y: 5.07 }, { z: [-48, -44], y: 5.07 }, { z: [-44, -40], y: 5.07 }, { z: [-40, -36], y: 5.07 },
    { z: [-36, -32], y: 5.07 }, { z: [-32, -28], y: 5.07 }, { z: [-28, -24], y: 5.07 }, { z: [-24, -20], y: 5.07 },
    { z: [-20, -16], y: 5.07 }, { z: [-16, -12], y: 5.07 }, { z: [-12, -8], y: 5.07 }, { z: [-8, -4], y: 5.07 },
    { z: [-4, 0], y: 5.07 }, { z: [0, 4], y: 5.07 }, { z: [4, 8], y: 5.07 }, { z: [8, 12], y: 5.07 },
    { z: [12, 16], y: 5.07 }, { z: [16, 20], y: 5.07 }, { z: [20, 24], y: 5.07 }, { z: [24, 28], y: 5.07 },
    { z: [28, 32], y: 5.07 }, { z: [32, 36], y: 5.07 }, { z: [36, 40], y: 5.07 }, { z: [40, 44], y: 5.07 },
    { z: [44, 48], y: 5.07 }, { z: [48, 52], y: 5.07 }, { z: [52, 56], y: 5.08 }, { z: [56, 60], y: 5.1 },
    { z: [60, 64], y: 5.12 }, { z: [64, 68], y: 5.15 }, { z: [68, 72], y: 5.18 }, { z: [72, 76], y: 5.23 },
    { z: [76, 80], y: 5.29 }, { z: [80, 84], y: 5.36 }, { z: [84, 88], y: 5.45 }, { z: [88, 92], y: 5.55 },
    { z: [92, 96], y: 5.67 }, { z: [96, 100], y: 5.8 }, { z: [100, 104], y: 5.95 }, { z: [104, 108], y: 6.13 },
    { z: [108, 112], y: 6.32 }, { z: [112, 116], y: 6.54 }, { z: [116, 120], y: 6.78 }, { z: [120, 124], y: 7.05 },
  ],
  floaters: {},
  // The game's crest plates on her bows (node 72, one a side by her stem), and
  // her starboard stern anchor in its pocket: crumpled in the model, and her
  // port quarter has none, so the port plating is copied across in its place.
  // (Boxes in her metres before she is raised; raised() lifts them with her.)
  removeFaces: [
    { node: 72, x: [-3.6, 3.6], y: [4.6, 7.0], z: [130.4, 133.6] },
    { x: [0.3, 6], y: [0.4, 6.2], z: [-139, -131.2] },
  ],
  mirrorBox: [{ x: [-6, -0.3], y: [0.4, 6.2], z: [-139, -131.2] }],
  innards: {},
  wireTubes: {},
  rigging: { y: 14 },
  // Her turrets turn on their barbettes, the rings the model draws round them.
  pivots: { main: [[0, 64.875], [0, 43.335], [0, -52.59], [0, -74.12]],
    sec: [[-14.86, 0.94], [14.86, 0.95], [-13.67, -27.28], [13.65, -27.28]],
    dp: [[-8.81, 19.72], [8.83, 19.73], [-11.23, 9.45], [11.26, 9.46], [-11.3, -7.55], [11.29, -7.55], [-11.28, -19.21], [11.26, -19.22], [-8.03, -30.84], [8.02, -30.82]],
    aa55: [[0.04, 41.45], [-7.29, 31.81], [7.24, 31.85], [-7.84, 9.49], [7.87, 9.49], [-5.01, -33.57], [5.01, -33.54], [-0.01, -50.69]] },
  // Pinned: moved onto their drums, the after 12.8 cm's worked-out rest swung to the beam.
  rests: { sec: [0, 0, PI, PI], dp: [0, 0, 0, 0, 0, 0, PI, PI, PI, PI] },
  kinds: {
    main: { boxes: [
      // Anton on her forecastle.
      { x: [-7.7, 7.7], y: [6.6, 10.45], z: [53.5, 82.5], nodes: MAIN },
      // Bruno over him, his barrels out over Anton's roof.
      { x: [-7.7, 7.7], y: [9.8, 14.9], z: [32.5, 64], nodes: MAIN, not: [{ z: [53.5, 83], y: [0, 10.45] }] },
      // Caesar superfiring aft over Dora, both trained astern.
      { x: [-7.7, 7.7], y: [9.8, 14.9], z: [-72.5, -41.5], nodes: MAIN, not: [{ z: [-92, -54], y: [0, 10.45] }] },
      { x: [-7.7, 7.7], y: [6.6, 10.45], z: [-92, -64.5], nodes: MAIN },
    ], gun: { guns: 3, minLen: 4, tris: 8000, barrelTris: 600, rests: [0, 0, PI, PI] } },
    // Her four twin 15 cm turrets on her upper deck.
    sec: auto([87], [5, 11], { guns: 2, minLen: 2, tris: 6000, barrelTris: 400 }),
    // Her ten twin 12.8 cm, five a side.
    dp: auto([100, 101, 102], [5, 11], { guns: 2, minLen: 2, tris: 5000, barrelTris: 300 }),
    // Her eight twin 5.5 cm.
    aa55: auto([51, 52, 53], [3, 6], { guns: 2, minLen: 1, tris: 5000, barrelTris: 300 }),
    // Her six twin 3.7 cm, her four 2 cm Vierlinge and her eight single 2 cm,
    // each turned whole.
    aa37: auto([73, 74], [2, 4], { whole: true, tris: 4000, error: 0.002 }),
    aa20q: auto([55, 56], [1.8, 3.5], { whole: true, tris: 4000, error: 0.002 }),
    aa20: auto([39], [0.5, 1.6], { whole: true, tris: 1500, error: 0.002 }, { minFaces: 200 }),
    screw: auto([15, 89], [1.5, 6], undefined, { minFaces: 100 }),
  },
}, { by: 1.5, deck: 4.7 }));
