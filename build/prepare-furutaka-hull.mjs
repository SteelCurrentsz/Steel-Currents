// DONOTREDO: the Furutaka is remade (Dec 2026 remake pass): her own model in the
// Satsuma's colours and look, the model's game traces and strays taken off,
// and checked (no holes, no misshapes, nothing extra; every mounting trains
// about its own seat). Leave her model and this file as they are.
//
// IJN Furutaka off the owner's model of her -- "IJN Furutaka" by
// KojfDiscord (https://skfb.ly/pvYqC), under Creative Commons Attribution 4.0,
// credited on the game's Credits screen -- through build/kriss-hull.mjs: her
// hull, her bridge, her two funnels, her masts, her catapult and crane as one
// mesh, and every mounting of hers that trains cut free of her, each as the
// model drew it after her rebuilding of 1937-39: her three twin 20.3 cm
// turrets, two forward and one aft; her four single 12 cm/45 high-angle guns
// on her upper deck; and her two quadruple banks of 61 cm tubes.
//
//   npm i --no-save meshoptimizer@0.22 sharp     (see build/sculpt-source.mjs)
//   node build/prepare-furutaka-hull.mjs
import { prepare } from './kriss-hull.mjs';
import { SATSUMA_PAINTS, inSatsuma, ijnPaint, BOOT } from './kriss-paints.mjs';

/** A 12 cm/45 in her sponson at z, port (+1) or starboard (-1), its barrel trained out on the beam. */
const ha = (side, z) => ({ x: side > 0 ? [4.9, 11.0] : [-11.0, -4.9], y: [4.4, 7.5], z: [z - 1.7, z + 1.7], hullToo: true });

await prepare({
  // Each turns on the middle of its ring in her hull (the ring survey, build/turn-audit.html):
  // seated at the middle of its foot, a gunhouse that overhangs swung off its ring.
  pivots: { main: [null, null, [0.0, -52.18]], tubes: [[5.29, -19.69], [-5.48, -19.69]] },
  name: 'Furutaka', script: 'build/prepare-furutaka-hull.mjs',
  src: 'assets/models/ijn_furutaka_war_thunder-maximum-compressed.glb',
  out: 'client/js/render/furutakaHull.data.js',
  credit: '"IJN Furutaka" by KojfDiscord (https://skfb.ly/pvYqC), CC BY 4.0',
  // 185.17 m over all, 5.6 m draught.
  loa: 185.17, draught: 5.6, bow: '+z', groupDepth: 2,
  // Her decks are planked where they lie flat and low -- her forecastle, her
  // upper deck and her shelter deck -- and grey where they slope or stand
  // high.
  paints: SATSUMA_PAINTS, deckPaints: ['wood'], paintLines: [0, BOOT],
  paint: inSatsuma((f) => (f.up && !f.kind && f.cy > 2 && f.cy < 12 && f.ny > 0.97 ? 'deck' : ijnPaint({ ...f, up: false }))),
  deckFallback: 6, decimate: true, hullTris: 150000, mountTris: 8000, hullError: 0.004, amax: 2.0,
  floaters: {},
  wireTubes: {},
  innards: {},
  // The flag the model flies: a flat sheet that wanted its picture, grey
  // in her paint.
  removeFaces: [{ node: 3, x: [-0.1, 0.1], y: [9, 11], z: [-92.8, -90] }],
  // Thinned no further than a hundred and fifty thousand faces: fewer, and
  // her small fittings came out crumpled.
  kinds: {
    // Her three twin 20.3 cm/50: No.1 on her forecastle and No.2 superfiring
    // over it, trained ahead, and No.3 on her quarterdeck, trained astern.
    // Taken in that order, each takes what stands in its own box and none of
    // the next's.
    main: { boxes: [
      // Each box runs out over her barrels' muzzles (the model's node 67),
      // leaving the deck fittings under them to her hull.
      { x: [-3.6, 3.6], y: [2.7, 8.7], z: [52.0, 69.0], not: [{ x: [-3.6, 3.6], y: [2.7, 7.3], z: [63.8, 69.1] }] },
      { x: [-3.6, 3.6], y: [5.1, 11.9], z: [43.9, 60.5], not: [{ x: [-3.6, 3.6], y: [5.1, 9.9], z: [59.2, 60.6] }] },
      { x: [-3.6, 3.6], y: [0.7, 7.6], z: [-62.0, -44.5], not: [{ x: [-3.6, 3.6], y: [0.7, 6.2], z: [-62.1, -60.6] }] },
    ], gun: { guns: 2, minLen: 6, barrelTris: 900, bagsUp: true, bagR: 1.0, bagReach: 1.2, test: (q) => {
        const w = q.px1 - q.px0, h = q.py1 - q.py0, l = q.pz1 - q.pz0;
        // Her barrels (node 67), the liners in their bores (node 64), and
        // each barrel's sleeve with its blast bag (node 21), whole.
        return (w > 0.5 && w < 0.7 && h > 0.5 && h < 0.7 && l > 8.5)
          || (w > 0.15 && w < 0.25 && h > 0.15 && h < 0.25 && l > 3 && l < 3.3)
          || (w > 0.7 && w < 0.85 && h > 1.6 && h < 1.95 && l > 3 && l < 3.3);
      }, faceFromRoot: -2.5, pitch: 0, pivots: [[-0.02, 59.398], [0.136, 48.89], [0.019, -52.826]], tris: 3000, error: 0.005, rests: [0, 0, Math.PI] } },
    // Her four single 12 cm/45 10th Year Type high-angle guns, in sponsons
    // two a side on her upper deck abreast her funnels, trained out on her beam.
    sec: { boxes: [ha(1, 8.0), ha(-1, 8.0), ha(1, 0.2), ha(-1, 0.2)],
      gun: { whole: true, tris: 1600, error: 0.01, rests: [Math.PI / 2, -Math.PI / 2, Math.PI / 2, -Math.PI / 2] } },
    // Her two quadruple banks of 61 cm Type 92 tubes, one a side on her upper
    // deck abaft her mainmast.
    tubes: { boxes: [
      { x: [2.4, 8.2], y: [4.4, 8.2], z: [-27.0, -15.0] },
      { x: [-8.2, -2.4], y: [4.4, 8.2], z: [-27.0, -15.0] },
    ], gun: { tubes: 4, tris: 1500, rest: 'axis' } },
  },
});
