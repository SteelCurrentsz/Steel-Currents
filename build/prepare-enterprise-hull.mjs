// DONOTREDO: the Enterprise is remade (Dec 2026 remake pass): her own model in the
// Satsuma's colours and look, the model's game traces and strays taken off,
// and checked (no holes, no misshapes, nothing extra; every mounting trains
// about its own seat). Leave her model and this file as they are.
//
// USS Enterprise (CV-6) off the owner's model of her -- "CV-6 USS Enterprise
// (War Thunder)" by KojfDiscord (https://skfb.ly/pGuss), under Creative
// Commons Attribution 4.0, credited on the game's Credits screen -- through
// build/kriss-hull.mjs: her hull, her island, her galleries and her sponsons
// as one mesh painted in Measure 21; her flight deck taken up and its outline
// kept, for carrier.js to lay her runway over with her three lifts cut
// through it; and her guns cut free of her, each as the model drew it: her
// eight single 5"/38s in their sponsons at the corners of her flight deck,
// her four quadruple mountings fore and aft of her island, and the Oerlikons
// along her galleries.
//
// The model draws a gun in several pieces -- shield, barrels, pedestal -- each
// piece holding that part of every gun of the kind: each mounting is found by
// where it stands, in those pieces.
//
//   npm i --no-save meshoptimizer@0.22 sharp     (see build/sculpt-source.mjs)
//   node build/prepare-enterprise-hull.mjs
import { prepare } from './kriss-hull.mjs';
import { SATSUMA_PAINTS, inSatsuma, usnPaint, BOOT } from './kriss-paints.mjs';

const PI = Math.PI;
// Her 5"/38s: their gunhouses, their barrels, their pedestals and their tubs.
const FIVE = [19, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 52];
const QUADS = [21, 22, 23];
/** A 5"/38 in its sponson at (sgn, z): starboard -1, port +1. */
const five = (sgn, z) => ({ x: sgn < 0 ? [-19.2, -10.8] : [10.8, 19.2], y: [12.6, 16.2], z: [z - 2.8, z + 2.8], nodes: FIVE });

await prepare({
  name: 'Enterprise', script: 'build/prepare-enterprise-hull.mjs',
  src: 'assets/models/cv-6_uss_enterprise_war_thunder-maximum-compressed.glb',
  out: 'client/js/render/enterpriseHull.data.js',
  credit: '"CV-6 USS Enterprise (War Thunder)" by KojfDiscord (https://skfb.ly/pGuss), CC BY 4.0',
  // 251.4 m over all (824 ft 9 in), 7.9 m draught.
  loa: 251.4, draught: 7.9, bow: '+z', groupDepth: 2,
  // The game's stock flag: a flat 388-face cloth.
  removeFaces: [{ node: 3, x: [-11.7, -11.35], y: [48.9, 51.2], z: [-9.5, -6.0] }],
  // Her flight deck is carrier.js's own; the decks left of the model (her
  // hangar deck, her forecastle) are steel, in the Satsuma's grey.
  paints: SATSUMA_PAINTS, deckPaints: ['wood'], paint: inSatsuma(usnPaint, { deck: () => false }), paintLines: [0, BOOT],
  deckFallback: 12,
  // Thinned no further than a hundred and fifty thousand faces (fewer, and
  // her small fittings came out crumpled), her mountings no further than 8000.
  decimate: true, hullTris: 150000, mountTris: 8000, hullError: 0.0008, amax: 2.0,
  // Whatever hangs clear of her goes.
  floaters: {},
  // The War Thunder skeleton's bulkheads and low decks share her plating's
  // nodes (48, 49): only they go. At her bow they stood out through her side
  // as fins from her flight deck down through her boot topping.
  innards: { runs: [48, 49] },
  rigging: { y: 20 },
  // The model's middle is a quarter of a metre to port of her hull's, her
  // island and galleries hung out further to starboard.
  shiftX: 0.23,
  // Her island to starboard, at her deck edge.
  // `tol` 0.12: her flight deck is drawn at two heights 9.5 cm apart (16.05
  // and 16.145 m); at 0.08 the upper plates stayed on, level with her runway,
  // and showed through it in grey patches along her deck edges.
  carrier: { minY: 12, tol: 0.12, island: { x0: -20, x1: -6.0, z0: -25, z1: 47.5, face: -6.4, snug: true } },
  kinds: {
    // Her eight 5"/38 singles, two in each sponson at the corners of her
    // flight deck, each trained out on her beam.
    dp: { boxes: [five(-1, 87.1), five(1, 87.1), five(-1, 78.7), five(1, 78.7),
      five(-1, -94.9), five(1, -94.9), five(-1, -103.2), five(1, -103.2)],
    gun: { guns: 1, minLen: 2.5, tris: 1400, barrelTris: 200, rests: [-PI / 2, PI / 2, -PI / 2, PI / 2, -PI / 2, PI / 2, -PI / 2, PI / 2] } },
    // Her four quadruple mountings on the galleries fore and aft of her
    // island, two at each end, one over the other.
    aa4: { boxes: [
      { x: [-17, -12.5], y: [15.8, 18.8], z: [39.5, 43.5], nodes: QUADS },
      { x: [-17, -12.5], y: [18.6, 21.2], z: [33.6, 37.5], nodes: QUADS },
      { x: [-17, -12.5], y: [18.6, 21.2], z: [-15.2, -11.2], nodes: QUADS },
      { x: [-17, -12.5], y: [16.2, 18.8], z: [-20.2, -16.2], nodes: QUADS },
    ], gun: { whole: true, tris: 1000, error: 0.02 } },
    // And her Oerlikons along her galleries, each its shield and its barrel.
    aa1: { auto: { regions: [{}], nodes: [58, 60, 61, 62, 63, 64], gap: 0.35, size: [0.4, 3.2], minFaces: 600 },
      gun: { whole: true, tris: 260, error: 0.05 } },
  },
});
