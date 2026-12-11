// DONOTREDO: the Samidare is remade (Dec 2026 remake pass): her own model in the
// Satsuma's colours and look, the model's game traces and strays taken off,
// and checked (no holes, no misshapes, nothing extra; every mounting trains
// about its own seat). Leave her model and this file as they are.
//
// IJN Samidare off the owner's model of her -- "Samidare destroyer" by
// everlasting17th (https://skfb.ly/6sIsW), under Creative Commons Attribution
// 4.0, credited on the game's Credits screen -- through build/kriss-hull.mjs:
// her hull, her bridge, her two funnels, her masts and her deckhouses as one
// mesh, and every mounting of hers that trains cut free of her, each as the
// model drew it: her two twin 12.7 cm/50 Type 3, one on her forecastle and
// one aft; her two quadruple banks of 61 cm tubes on her centreline, one
// between her funnels and one abaft them; her three 25 mm mountings, one
// before her bridge and two on the platform between her funnels; and her
// eight single 25 mm.
//
// The model is drawn a kind of gun to a piece -- every gun of hers in one,
// every 25 mm in another, both banks of tubes in a third -- so each mounting
// is found by where it stands, in that piece.
//
//   npm i --no-save meshoptimizer@0.22 sharp     (see build/sculpt-source.mjs)
//   node build/prepare-samidare-hull.mjs
import { prepare } from './kriss-hull.mjs';
import { SATSUMA_PAINTS, inSatsuma, ijnPaint, BOOT } from './kriss-paints.mjs';

const PI = Math.PI;
const GUNS = [12];
const TUBES = [9];
const AA = [11];
/** A single 25 mm at (x, z), its barrel at about height y. */
const single = (x, z, y) => ({ x: [x - 0.5, x + 0.5], y: [y - 0.6, y + 0.6], z: [z - 1.2, z + 1.2], nodes: AA });

await prepare({
  name: 'Samidare', script: 'build/prepare-samidare-hull.mjs',
  src: 'assets/models/samidare_destroyer-maximum-compressed.glb',
  out: 'client/js/render/samidareHull.data.js',
  credit: '"Samidare destroyer" by everlasting17th (https://skfb.ly/6sIsW), CC BY 4.0',
  // 111 m over all, 3.5 m draught.
  loa: 111, draught: 3.5, bow: '+x', groupDepth: 2,
  paints: SATSUMA_PAINTS, deckPaints: ['wood'], paint: inSatsuma(ijnPaint), paintLines: [0, BOOT],
  // Thinned no further than a hundred and fifty thousand faces (fewer, and
  // her small fittings came out crumpled), her mountings no further than 8000.
  deckFallback: 4.0, hullTris: 150000, mountTris: 8000, decimate: true, hullError: 0.004, amax: 2.0,
  rigging: { y: 9 },
  // The flag the model flies at her stern goes, and whatever hangs clear of her.
  removeFaces: [{ node: 15, x: [-1.2, 0], y: [4.4, 6.9], z: [-55.7, -52.2] }],
  wireTubes: {},
  innards: {},
  floaters: {},
  kinds: {
    // Her two twin 12.7 cm: No.1 on her forecastle trained ahead, and No.2
    // aft trained astern.
    main: { boxes: [
      { x: [-3, 3], y: [3.5, 7.5], z: [34.6, 44.5], nodes: GUNS },
      { x: [-3, 3], y: [2.8, 6.2], z: [-40.9, -31], nodes: GUNS },
    ], gun: { guns: 2, minLen: 1.5, tris: 2400, barrelTris: 400, rests: [0, PI] } },
    // Her two quadruple banks of 61 cm tubes on her centreline.
    tubes: { boxes: [
      { x: [-3, 3], y: [3.3, 6.4], z: [1.2, 10.6], nodes: TUBES },
      { x: [-3, 3], y: [2.9, 5.2], z: [-15.8, -6.4], nodes: TUBES },
    ], gun: { tubes: 4, tris: 1600, rest: 'axis' } },
    // Her three 25 mm mountings: one on the platform before her bridge and a
    // pair on the platform between her funnels.
    aa3: { boxes: [
      { x: [-1.1, 1.1], y: [7.4, 9.2], z: [29.9, 32.1], nodes: AA },
      { x: [1.7, 3.9], y: [7.7, 9.3], z: [1.7, 3.8], nodes: AA },
      { x: [-3.9, -1.7], y: [7.7, 9.3], z: [1.7, 3.8], nodes: AA },
    ], gun: { whole: true, tris: 700, error: 0.02 } },
    // And her eight single 25 mm: two pairs abreast her bridge, a pair abaft
    // her after tubes and a pair on her quarterdeck.
    aa1: { boxes: [
      single(2.66, 32.55, 5.6), single(-2.66, 32.55, 5.6), single(2.66, 29.2, 5.6), single(-2.66, 29.2, 5.6),
      single(2.0, -29.6, 6.6), single(-2.0, -29.6, 6.6), single(1.84, -50.25, 4.3), single(-1.84, -50.25, 4.3),
    ], gun: { whole: true, tris: 200, error: 0.03 } },
  },
});
