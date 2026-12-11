// DONOTREDO: the Shinano is remade (Dec 2026 remake pass): her own model in the
// Satsuma's colours and look, the model's game traces and strays taken off,
// and checked (no holes, no misshapes, nothing extra; every mounting trains
// about its own seat). Leave her model and this file as they are.
//
// IJN Shinano off the owner's model of her -- "IJN Shinano (World of
// Warships)" by KojfDiscord (https://skfb.ly/pv9CJ), under Creative Commons
// Attribution 4.0, credited on the game's Credits screen -- through
// build/kriss-hull.mjs: her hull, her island with its raked funnel, and her
// galleries as one mesh in the Satsuma's colours; her flight deck taken up and
// its outline kept, for carrier.js to lay her runway over with her two lifts
// cut through it; and every gun of hers cut free, each as the model drew it:
// her eight twin 12.7 cm Type 89 in their sponsons, her thirty-five triple
// and forty single 25 mm along her galleries, and her twelve 12 cm rocket
// launchers at her bow and her stern.
//
// The model draws a mounting, or a few, to a piece: each is found by its
// pieces, where it stands.
//
//   npm i --no-save meshoptimizer@0.22 sharp     (see build/sculpt-source.mjs)
//   node build/prepare-shinano-hull.mjs
import { prepare } from './kriss-hull.mjs';
import { SATSUMA_PAINTS, inSatsuma, ijnPaint, BOOT } from './kriss-paints.mjs';

const range = (a, b) => [...Array(b - a + 1)].map((_, i) => a + i);
// Her 25 mm: a triple, or several, or a row of singles, to a piece.
const TWENTY_FIVE = range(28, 68);

await prepare({
  name: 'Shinano', script: 'build/prepare-shinano-hull.mjs',
  src: 'assets/models/ijn_shinano_world_of_warships-maximum-compressed.glb',
  out: 'client/js/render/shinanoHull.data.js',
  credit: '"IJN Shinano" by KojfDiscord (https://skfb.ly/pv9CJ), CC BY 4.0',
  // 266 m over all, 10.3 m draught.
  loa: 266, draught: 10.3, bow: '+z', groupDepth: 2,
  // Her flight deck is carrier.js's own; the decks left of the model are
  // steel, in the Satsuma's grey.
  paints: SATSUMA_PAINTS, deckPaints: ['wood'], paint: inSatsuma(ijnPaint, { deck: () => false }), paintLines: [0, BOOT],
  deckFallback: 12,
  // Thinned no further than a hundred and fifty thousand faces (fewer, and
  // her small fittings came out crumpled), her mountings no further than 8000.
  decimate: true, hullTris: 150000, mountTris: 8000, hullError: 0.004, amax: 2.0,
  rigging: { y: 18 },
  // The model's middle is two metres to starboard of her hull's: her island
  // and her galleries hang out over that side.
  shiftX: 1.97,
  // Her island to starboard, out over her side, its funnel raked outboard.
  carrier: { minY: 11, island: { x0: -32, x1: -18.5, z0: -24, z1: 16, face: -19 } },
  // Her bollards at her bow and quarters, each a hand clear of its base.
  floaters: { keep: [
    { x: [12.9, 13.9], y: [12.3, 13.4], z: [123.3, 124.2] }, { x: [-13.9, -12.9], y: [12.3, 13.4], z: [123.3, 124.2] },
    { x: [18.5, 19.5], y: [12.3, 13.4], z: [-113.2, -111.4] }, { x: [-19.5, -18.5], y: [12.3, 13.4], z: [-113.2, -111.4] },
  ] },
  wireTubes: {},
  innards: {},
  kinds: {
    // Her eight twin 12.7 cm, in sponsons two a side forward and aft, each
    // trained out on her beam.
    dp: { auto: { regions: [{}], nodes: range(122, 129), size: [3, 7], minFaces: 3000, byNode: true },
      gun: { guns: 2, minLen: 2.5, tris: 1400, barrelTris: 300 } },
    // Her thirty-five triple 25 mm.
    aa3: { auto: { regions: [{}], nodes: TWENTY_FIVE, gap: 0.3, size: [1.5, 3.2], minFaces: 2500, byNode: true },
      gun: { whole: true, tris: 700, error: 0.02 } },
    // Her forty single 25 mm.
    aa1: { auto: { regions: [{}], nodes: TWENTY_FIVE, gap: 0.3, size: [0.6, 2.6], minFaces: 500, byNode: true },
      gun: { whole: true, tris: 260, error: 0.04 } },
    // And her twelve 12 cm rocket launchers, six at her bow and six at her
    // stern.
    rk: { auto: { regions: [{}], nodes: range(96, 101), gap: 0.3, size: [1, 3.2], minFaces: 2000, byNode: true },
      gun: { whole: true, tris: 500, error: 0.02 } },
  },
});
