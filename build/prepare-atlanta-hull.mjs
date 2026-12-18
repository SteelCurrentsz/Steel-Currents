// DONOTREDO: the Atlanta is remade (Dec 2026 remake pass): her own model in the
// Satsuma's colours and look, the model's game traces and strays taken off,
// and checked (no holes, no misshapes, nothing extra; every mounting trains
// about its own seat). Leave her model and this file as they are.
//
// USS Atlanta off the owner's model of her -- "USS Atlanta" by
// KojfDiscord (https://skfb.ly/pLHuw), under Creative Commons Attribution
// 4.0, credited on the game's Credits screen -- through build/kriss-hull.mjs:
// her hull, her bridge, her two funnels and her masts as one mesh, and every
// mounting of hers that trains cut free of her, each as the model drew it:
// her eight twin 5-inch/38, three forward and three aft stepped up on her
// centreline and two waist mounts aft; and her two quadruple banks of 21-inch
// tubes.
//
//   npm i --no-save meshoptimizer@0.22 sharp     (see build/sculpt-source.mjs)
//   node build/prepare-atlanta-hull.mjs
import { prepare } from './kriss-hull.mjs';
import { SATSUMA_PAINTS, inSatsuma, usnCruiserPaint, BOOT } from './kriss-paints.mjs';

const box = (x0, x1, y0, y1, z0, z1) => ({ x: [x0, x1], y: [y0, y1], z: [z0, z1], hullToo: true });
const pair = (x0, x1, y0, y1, z0, z1) => [box(x0, x1, y0, y1, z0, z1), box(-x1, -x0, y0, y1, z0, z1)];

await prepare({
  // Each turns on the middle of its ring in her hull (the ring survey, build/turn-audit.html):
  // seated at the middle of its foot, a gunhouse that overhangs swung off its ring.
  // Each gunhouse's ring lies 0.37 m toward its muzzles from the middle of the
  // gunhouse (No.5's and No.6's surveyed rings; the model's base discs).
  // No.1's foot took the cable reel before it and sat 1.37 m forward, and
  // Nos.7 and 8, drawn as No.1, swung 1.3 m wide of their rings.
  pivots: {main: [[0.0, 52.62], [0.0, 43.93], [0.0, 35.47], [0.0, -33.69], [0.0, -42.06], [0.0, -50.47], [5.34, -23.55], [-5.34, -23.55]]},
  name: 'Atlanta', script: 'build/prepare-atlanta-hull.mjs',
  src: 'assets/models/uss_atlanta_war_thunder-maximum-compressed.glb',
  out: 'client/js/render/atlantaHull.data.js',
  credit: '"USS Atlanta" by KojfDiscord (https://skfb.ly/pLHuw), CC BY 4.0',
  // 165.1 m over all (541 ft 6 in), 6.2 m deep.
  loa: 165.1, draught: 6.2, bow: '+z', groupDepth: 2,
  paints: SATSUMA_PAINTS, deckPaints: ['wood'], paint: inSatsuma(usnCruiserPaint), paintLines: [0, BOOT],
  deckFallback: 5, decimate: true, hullTris: 150000, mountTris: 8000, hullError: 0.004, amax: 2.0,
  floaters: {},
  wireTubes: {},
  innards: {},
  rigging: { y: 14 },
  // The flag the model flies: a flat sheet that wanted its picture, grey
  // in her paint.
  removeFaces: [{ node: 2, x: [-0.1, 0.1], y: [23, 25.4], z: [-16.6, -13.2] }],
  // Thinned no further than a hundred and fifty thousand faces: fewer, and
  // her small fittings came out crumpled.
  kinds: {
    // Her eight twin 5-inch/38 Mk 29: Nos.1-3 stepped up forward, trained
    // ahead; Nos.4-6 stepped down aft, trained astern; Nos.7 and 8 in her
    // waist aft, one a side.
    main: { boxes: [
      // The cable reel before No.1 (node 50) stays on her forecastle.
      { ...box(-3.2, 3.2, 5.4, 10.2, 47.5, 59.0), not: [{ x: [-1.1, -0.1], y: [7.0, 8.8], z: [56.4, 58.1] }] },
      box(-3.2, 3.2, 7.0, 11.8, 37.5, 49.0),
      box(-3.2, 3.2, 8.8, 13.8, 29.0, 40.0),
      // No.4's barrels (nodes 29, 62) reach z -38.53: the box runs out over them.
      { ...box(-3.2, 3.2, 8.8, 13.8, -38.8, -29.6), not: [{ x: [-3.2, 3.2], y: [8.8, 10.3], z: [-38.9, -37.95] }] },
      box(-3.2, 3.2, 7.0, 11.8, -47.5, -36.5),
      box(-3.2, 3.2, 5.4, 9.6, -57.0, -47.0),
      // Nos.7 and 8: the box reaches forward to z -20.6, past the front of
      // the gunhouse (node 25, to z -20.85); it stopped at -22.4, left the
      // gunhouse in her hull and drew No.1's over it (two gunhouses a side).
      ...pair(2.4, 9.4, 5.2, 11.6, -29.4, -20.6),
    ], gun: { guns: 2, minLen: 3, barrelTris: 900, bagsUp: true, bagR: 0.6, bagReach: 1.5, test: (q) => q.px1 - q.px0 > 0.08 && q.px1 - q.px0 < 0.41 && q.py1 - q.py0 < 0.41 && q.pz1 - q.pz0 > 2.6, faceFromRoot: -1.07, drawAs: { 3: 2, 6: 0, 7: 0 }, tris: 1600, error: 0.005, rests: [0, 0, 0, Math.PI, Math.PI, Math.PI, Math.PI / 2, -Math.PI / 2] } },
    // Her two quadruple banks of 21-inch tubes, one a side on her main deck
    // abaft her after funnel.
    tubes: { boxes: pair(3.8, 9.8, 4.4, 8.4, -20.2, -9.4), gun: { tubes: 4, tris: 1200, rest: 'axis' } },
  },
});
