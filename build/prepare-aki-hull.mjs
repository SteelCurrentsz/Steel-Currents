// DONOTREDO: the Aki is remade (Dec 2026 remake pass): her own model in the
// Satsuma's colours and look, the model's game traces and strays taken off,
// and checked (no holes, no misshapes, nothing extra; every mounting trains
// about its own seat). Leave her model and this file as they are.
//
// IJN Aki off the owner's model of her -- "Japan Hybrid Warship Dewa(近江)"
// by 全斗焕 (https://skfb.ly/psZAH), under Creative Commons Attribution 4.0,
// credited on the game's Credits screen; the owner sails her as the Aki.
// Since 19 Dec 2026 she is cut from the owner's finer export of the same
// model (Aki-balanced-compressed.glb: the same nodes, 654k faces where the
// old maximum-compressed one had 524k, her barrels round where they were
// faceted boxes) --
// through build/kriss-hull.mjs: her hull, her pagoda, her funnel, her flight
// deck and the aircraft parked on it as one mesh, and every mounting of hers
// that trains cut free of her, each as the model drew it. The model names its
// pieces for what they are (HP_JGM her main battery, HP_JGS her secondaries,
// HP_JGA her light guns), so each kind is found by its name: her two triple
// 46 cm forward; her triple 15.5 cm, six twin 12.7 cm and four twin 10 cm
// about her bridge and funnel; and her triple and twin 25 mm.
//
//   npm i --no-save meshoptimizer@0.22 sharp     (see build/sculpt-source.mjs)
//   node build/prepare-aki-hull.mjs
import { prepare } from './kriss-hull.mjs';
import { loftBottom } from './loft-bottom.mjs';
import { SATSUMA_PAINTS, inSatsuma, ijnPaint, BOOT } from './kriss-paints.mjs';

const num = (re) => (name) => (name.match(re) || [null, name])[1];
const named = (names, size, gun, extra = {}) => ({ auto: { regions: [{ z: [-100, 140] }], names, size, minFaces: 100, gap: 0.3, ...extra }, gun });

await prepare({
  // Each turns on the middle of its ring in her hull (the ring survey, build/turn-audit.html):
  // seated at the middle of its foot, a gunhouse that overhangs aft swung off its ring.
  pivots: {main: [[0.0, 55.65], [0.0, 33.95]]},
  name: 'Aki', script: 'build/prepare-aki-hull.mjs',
  src: 'assets/models/Aki-balanced-compressed.glb',
  out: 'client/js/render/akiHull.data.js',
  credit: '"Japan Hybrid Warship Dewa(近江)" by 全斗焕 (https://skfb.ly/psZAH), CC BY 4.0',
  loa: 263, draught: 10.5, bow: '+z', groupDepth: 2,
  paints: SATSUMA_PAINTS, deckPaints: ['wood'], paint: inSatsuma(ijnPaint), paintLines: [0, BOOT],
  // Thinned no further than a hundred and eighty thousand faces, nor past
  // 0.0015 of her length off her model (about 0.4 m): the finer model held to
  // 150k at 0.004 came out at 112k a metre off it, coarser than the old one.
  // Her mountings no further than 8000.
  wireTubes: {},
  // Off at the owner's asking (19 Dec 2026): the aerial over her 15.5 cm
  // turret -- a short post on its roof with a yard 5.8 m across at 20 m,
  // four wires from the yard up to her bow stays (which stay) and four
  // lead-ins back to her bridge front -- taken off whole, its insulators
  // (nodes 77, 78) and the yard's hub (node 39's runs there) with it. Long
  // faces only (`minLen`), so the turret's own rails and the bridge's
  // platform in the same boxes stay.
  removeFaces: [
    { x: [-8.2, 8.2], y: [19.8, 30.6], z: [18.3, 20.4], minLen: 4 },
    { x: [-2.6, 2.6], y: [18.9, 20.3], z: [5.7, 19.2], minLen: 8 },
    { x: [-3.2, 3.2], y: [19.0, 20.4], z: [18.3, 19.2], minLen: 2.5 },
    { x: [-1.6, 1.6], y: [16.4, 19.5], z: [18.6, 19.7], minLen: 2.5 },
    { node: 77, x: [-2, 2], y: [15, 22], z: [16, 21] },
    { node: 78, x: [-2, 2], y: [15, 22], z: [16, 21] },
    { node: 39, x: [-0.8, 0.8], y: [19.3, 20.3], z: [18.4, 19.0] },
  ],
  innards: {},
  floaters: {},
  // Her bottom (Dec 2026, the owner's iPad shots of it). Her model is built
  // in four hull sections (node 26 her stern, 95 and 39 her midbody, 4 her
  // bow) whose bottoms stand at different depths (her keel at -10.50, -10.11
  // and -9.01, stepping at z -60.14 and 38.9) and which are lopsided under
  // her waterline (a bulge half a metre further out one side than the
  // other). Under her waterline, from forward of her shaft brackets to where
  // her bow's own fine plating takes over, she is plated again in one skin
  // lofted through her own sections (build/loft-bottom.mjs), both sides
  // alike, the steps faired out over her length: her keel eased over 30 m
  // either side, so it slopes gently from one section's depth to the next,
  // her bottom's breadth carried down with it (`deepen`).
  reshape: (model) => loftBottom(model, { hull: [4, 39, 95, 26], aft: -84, fore: 82, fair: 9, keelEase: 30, deepen: true, fineBow: 12 }),
  // Her hull under her waterline, and her belt's sloped strakes over it, are
  // not thinned: thinned, her two sides came out as much as 0.7 m apart (the
  // Revenge's lesson) and her strakes folded into dark slivers.
  pinUnder: true, pinBelow: 4.5,
  // Her plates cut along her paint lines where their edges lie, so the faces
  // either side of her boot topping meet: cut on one side only, they left a
  // hairline crack along it that the eye (and a ray) got in by.
  weldHalves: true,
  // And the faces over her underwater body split where it is cut every 2 m,
  // so the cut leaves no slit where they meet (a hairline under her boot
  // topping's upper edge).
  stationSeal: true,
  deckFallback: 6, decimate: true, hullTris: 180000, mountTris: 8000, hullError: 0.0015, amax: 2.0,
  rigging: { y: 16 },
  kinds: {
    // Her two triple turrets, the second firing over the first.
    main: named('^HP_JGM_1\\.', [10, 35], { whole: true, tris: 5000, error: 0.004 }, { byNode: true }),
    // Her secondaries, each mounting drawn in a piece or two named alike: the
    // triple 15.5 cm before her bridge; her six twin 12.7 cm in her waist; and
    // her four twin 10 cm on the deck over them.
    sec: named('^HP_JGS_1_', [3, 15], { whole: true, tris: 2000, error: 0.008 }),
    ha127: named('^HP_JGS_(2|3|6|7|10|11)_', [3, 12], { whole: true, tris: 1600, error: 0.008 }, { group: num(/^HP_JGS_(\d+)_/) }),
    ha100: named('^HP_JGS_(4|5|8|9)_', [3, 12], { whole: true, tris: 1800, error: 0.008 }, { group: num(/^HP_JGS_(\d+)_/) }),
    // Her triple 25 mm -- two of them on the roof of her second turret,
    // which train for themselves -- and her twin 25 mm.
    aa3: named('^HP_JGA_[1-6]_|^HP_JGM_2_', [1.5, 3], { whole: true, tris: 800, error: 0.01 }, { byNode: true, minFaces: 2000 }),
    aa2: named('^HP_JGA_', [2, 5], { whole: true, tris: 500, error: 0.01 }, { group: num(/^HP_JGA_(\d+)_/), minFaces: 400 }),
  },
});
