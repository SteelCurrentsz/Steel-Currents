// DONOTREDO: the Slava is remade (Dec 2026 remake pass): her own model in the
// Satsuma's colours and look, the model's strays taken off, and checked (no
// holes, no misshapes, nothing extra; every mounting trains about its own
// seat). Leave her model and this file as they are.
//
// The Project 1164 cruiser Slava off the owner's model of her -- "Project
// 1164" by KlyushnikovAI, under Creative Commons Attribution 4.0, credited on
// the game's Credits screen -- through build/kriss-hull.mjs: her hull, her
// superstructure, her masts, her Vulcan tubes, her S-300F hatches, her OSA-M
// launchers and every fitting on her as one mesh in the Satsuma's colours
// (steel decks, as a ship of her day has), and every mounting of hers that
// trains cut free of her: her twin AK-130, her two RBU-6000s and her six
// AK-630s (in whose place the owner's own model of one is drawn, see
// build/prepare-ak630.mjs); and her two screws.
//
// The model comes in twenty-seven pieces, one to a material, with every gun
// spread through the rest: each mounting is what stands wholly inside its own
// box.
//
//   npm i --no-save meshoptimizer@0.22 sharp     (see build/sculpt-source.mjs)
//   node build/prepare-slava-hull.mjs
import { prepare } from './kriss-hull.mjs';
import { SATSUMA_PAINTS, inSatsuma, usnCruiserPaint, BOOT } from './kriss-paints.mjs';

const OUT = 'client/js/render/slavaHull.data.js';
const box = ([x0, x1, y0, y1, z0, z1]) => ({ x: [x0, x1], y: [y0, y1], z: [z0, z1] });
const pair = ([x0, x1, ...rest]) => [box([x0, x1, ...rest]), box([-x1, -x0, ...rest])];

await prepare({
  name: 'Slava', script: 'build/prepare-slava-hull.mjs',
  src: 'assets/models/RFSlava.glb',
  out: OUT,
  credit: '"Project 1164" by KlyushnikovAI, CC BY 4.0',
  // The blast bags go up with the barrels (kriss-hull `bagsUp`).
  bagsUp: true, // every gun kind
  // 186.4 m over all, floated on the line the model paints her bottom up to,
  // 8.4 m over her keel: her full-load draught.
  loa: 186.4, draught: 8.4, bow: '+z',
  paints: SATSUMA_PAINTS, deckPaints: ['wood'], paint: inSatsuma(usnCruiserPaint, { deck: () => false }), paintLines: [0, BOOT],
  deckFallback: 7, decimate: true, hullTris: 150000, mountTris: 8000, hullError: 0.004, amax: 2.0,
  floaters: {}, innards: {}, wireTubes: {},
  rigging: { y: 18 },
  kinds: {
    // Her twin AK-130 on her forecastle: the gunhouse with its roof sights and
    // two barrels, over the ring it turns on, which stays with her.
    main: { boxes: [box([-2.8, 2.8, 10.3, 15.2, 59.8, 72.5])], gun: { guns: 2, minLen: 3, tris: 6000, error: 0.004, face: 1.2, rests: [0], pivots: [[-0.006, 62.843]],
      test: (q) => q.px1 - q.px0 < 0.6 && q.pz1 - q.pz0 > 3 && q.py1 - q.py0 < 0.6 } },
    // Her six AK-630s: two on the centreline of her forward superstructure,
    // one over the other, and two a side on her after deckhouse abreast her
    // funnel. Cut off her to their seats; the owner's own model of one is
    // drawn on each (ak630.data.js).
    ciws: { boxes: [box([-0.8, 0.8, 15.3, 16.2, 52.3, 54.5]), box([-0.8, 0.8, 16.0, 16.9, 46.6, 48.9]),
      ...pair([7.9, 10.2, 11.85, 12.7, -1.45, 0.25]), ...pair([7.9, 10.2, 11.85, 12.7, -8.5, -6.8])],
    gun: { guns: 1, minLen: 0.8, tris: 2000, error: 0.003, shared: true, whole: true, rests: [0, 0, 1.571, -1.571, 1.571, -1.571],
      pivots: [[0, 53.154], [0, 47.485], [8.818, -0.559], [-8.785, -0.559], [8.818, -7.642], [-8.785, -7.642]] } },
    // Her two RBU-6000s, side by side ahead of her bridge: twelve barrels in a
    // horseshoe on a cradle, on a pedestal that trains.
    rbu: { boxes: pair([1.05, 2.95, 14.46, 16.9, 39.4, 41.7]), gun: { guns: 1, minLen: 0.8, tris: 3000, error: 0.003, shared: true, whole: true, rests: [0, 0],
      pivots: [[1.994, 40.52], [-1.994, 40.52]] } },
    // Her two screws.
    screw: { boxes: pair([3.5, 8.5, -7.3, -2.3, -79.6, -77.5]).map((b) => ({ ...b, hullToo: true })) },
  },
});
