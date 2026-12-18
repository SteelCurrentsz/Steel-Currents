// DONOTREDO: the Kurfürst is remade (Dec 2026 remake pass): her own model in the
// Satsuma's colours and look, the model's game traces and strays taken off,
// and checked (no holes, no misshapes, nothing extra; every mounting trains
// about its own seat). Leave her model and this file as they are.
//
// KMS Großer Kurfürst off the owner's model of her -- "G.kurfürst" by
// Hhikj789 (https://skfb.ly/o7DPp), under Creative Commons Attribution 4.0,
// credited on the game's Credits screen -- through build/kriss-hull.mjs: her
// hull, her tower, her funnel and her masts as one mesh, and every mounting
// of hers that trains cut free of her, each as the model drew it: her four
// triple 42 cm, Anton and Bruno forward and Caesar and Dora aft, with the
// light guns on their roofs; her six twin 12.8 cm along her sides; and her
// twin 5.5 cm and quadruple 2 cm about her upperworks.
//
// The model is drawn in a handful of pieces with no names, its guns run in
// among her decks, so every turret is found by a box round it, as the model's
// plan of her measures it; a superfiring turret's box leaves out the roof of
// the one under it, over which its barrels reach.
//
//   npm i --no-save meshoptimizer@0.22 sharp     (see build/sculpt-source.mjs)
//   node build/prepare-kurfurst-hull.mjs
import { prepare } from './kriss-hull.mjs';
import { raised } from './raise-freeboard.mjs';
import { loftStern, replateSide } from './loft-stern.mjs';
import { SATSUMA_PAINTS, inSatsuma, kmPaint, BOOT } from './kriss-paints.mjs';

// Her own scheme's decks, planked where they lie on her weather deck
// (onWeatherDeck, in inSatsuma) and grey elsewhere.
const paint = (f) => (f.up && !f.kind && f.cy > 2 ? 'wood' : kmPaint(f));
const box = (x0, x1, y0, y1, z0, z1, not, faces = false) => ({ x: [x0, x1], y: [y0, y1], z: [z0, z1], hullToo: true, faces, ...(not ? { not } : {}) });

const tall = raised({
  // Each turns on the middle of its ring in her hull (the ring survey, build/turn-audit.html):
  // seated at the middle of its foot, a gunhouse that overhangs swung off its ring.
  pivots: { main: [[0, 64.88], [0, 43.32], [0, -52.57], [0, -74.13]] },
  name: 'Großer Kurfürst', script: 'build/prepare-kurfurst-hull.mjs',
  src: 'assets/models/g.kurfurst-maximum-compressed.glb',
  out: 'client/js/render/kurfurstHull.data.js',
  credit: '"G.kurfürst" by Hhikj789 (https://skfb.ly/o7DPp), CC BY 4.0',
  // 282 m over all and 11.1 m draught: the H-41 design's.
  // At the owner's asking: she sat low beside the Bismarck, so her hull is made
  // 3.5 m taller above her waterline (her side drawn out up to her deck,
  // all over it lifted whole, and the heights below with her;
  // build/raise-freeboard.mjs `raised`), her draught kept.
  loa: 282, draught: 11.1, bow: '+z', groupDepth: 2,
  paints: SATSUMA_PAINTS, deckPaints: ['wood'], paint: inSatsuma(paint), paintLines: [0, BOOT],
  // Thinned no further than a hundred and fifty thousand faces (fewer, and
  // her small fittings came out crumpled), her mountings no further than 8000.
  deckFallback: 5, decimate: true, hullTris: 150000, mountTris: 8000, hullError: 0.004, amax: 2.0,
  // Whatever hangs clear of her goes.
  floaters: {},
  // The model's flag, a flat sheet off her mainmast gaff on her centreline.
  removeFaces: [{ node: 7, x: [-0.05, 0.05], y: [15, 45], z: [-38.2, -31] }],
  rigging: { y: 14 },
  kinds: {
    main: { boxes: [
      // Anton on her forecastle, trained ahead.
      box(-7.5, 7.5, 4.3, 8.0, 55, 83, null, true),
      // Bruno over it, whose barrels reach out over Anton's roof.
      box(-8, 8, 7.6, 16.5, 32, 61, [{ z: [54, 74], y: [0, 8.0] }], true),
      // Caesar superfiring aft over Dora, trained astern.
      // Their gunhouses are run in with her decks, so they are taken face by face.
      box(-8, 8, 7.0, 16.5, -71.5, -42.4, [{ z: [-83, -63], y: [0, 8.8] }], true),
      box(-7.5, 7.5, 4.2, 8.8, -93.5, -63, null, true),
    ], gun: { whole: true, tris: 4500, error: 0.004, rests: [0, 0, Math.PI, Math.PI] } },
    sec: { auto: { regions: [{ x: [10.5, 18], y: [4, 12] }, { x: [-18, -10.5], y: [4, 12] }], size: [3, 10], minFaces: 300, gap: 0.12 },
      gun: { whole: true, tris: 1600, error: 0.008 } },
    // Her twin 5.5 cm and her quadruple 2 cm about her tower, her funnel and
    // her after deckhouse, each found by its size and how finely it is drawn.
    aa55: { auto: { regions: [{ x: [-14, 14], y: [7, 30], z: [-45, 32] }], size: [3.5, 5.5], height: [1.5, 4.5], minFaces: 1550, maxFaces: 2500, gap: 0.1 },
      gun: { whole: true, tris: 800, error: 0.01 } },
    aa20: { auto: { regions: [{ x: [-14, 14], y: [7, 30], z: [-45, 32] }], size: [1.5, 3.5], height: [1.5, 4.5], minFaces: 1900, maxFaces: 2300, gap: 0.1 },
      gun: { whole: true, tris: 700, error: 0.01 } },
  },
}, { by: 3.5, deck: 2.7 });
const raise = tall.reshape;
// Her stern, keel to deck, plated again once she is raised: the model's is
// torn -- her stern anchor's pocket cut into her quarter, sky showing through,
// and her counter open either side of her centreline (her deck's underside
// showed from aft and below), and forward of it her quarters open a side at a
// time (her starboard side waterline to deck abreast z -96 to -108, her port
// side under her waterline abreast z -112 to -121) -- and her raise drew it
// out twice as tall. Her
// stern anchor (node 7, on her starboard quarter) goes first, so her side is
// read without it; then the pocket is plated over and she is lofted through her own sections
// (build/loft-stern.mjs). Her rudders, screws and skegs are the model's.
// The torn pocket on her quarters is first plated over in a fair patch
// fitted to her plating round it, so her sections are read off fair plating.
const POCKET = { z: [-136.6, -132.4], y: [-0.8, 5.3], fit: { z: [-137.5, -129.5], y: [-1.75, 6.25] } };
const ANCHOR = { x: [0.85, 3.9], y: [-0.8, 10.1], z: [-135.1, -130.4] };
const dropAnchor = (model) => {
  const { P, T } = model;
  const inA = (i) => P[i * 3] >= ANCHOR.x[0] && P[i * 3] <= ANCHOR.x[1] && P[i * 3 + 1] >= ANCHOR.y[0] && P[i * 3 + 1] <= ANCHOR.y[1] && P[i * 3 + 2] >= ANCHOR.z[0] && P[i * 3 + 2] <= ANCHOR.z[1];
  const T2 = [], G2 = [], L2 = [], M2 = [];
  for (let t = 0; t < T.length / 3; t++) {
    const v = [T[t * 3], T[t * 3 + 1], T[t * 3 + 2]];
    if (model.L[t] === 7 && v.every(inA)) continue;
    T2.push(...v); G2.push(model.G[t]); L2.push(model.L[t]); M2.push(model.M[t]);
  }
  console.log(`stern anchor: ${T.length / 3 - T2.length / 3} faces taken off`);
  model.T = T2; model.G = G2; model.L = L2; model.M = M2;
};
await prepare({ ...tall, reshape: (model) => { const r = raise(model); dropAnchor(model); replateSide(model, POCKET); loftStern(model, { from: -92, end: -140 }); return r; } });
