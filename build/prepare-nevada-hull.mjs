// DONOTREDO: the Nevada is remade (Dec 2026 remake pass): her own model in the
// Satsuma's colours and look, the model's game traces and strays taken off,
// and checked (no holes, no misshapes, nothing extra; every mounting trains
// about its own seat). Leave her model and this file as they are.
//
// USS Nevada (BB-36), as rebuilt after Pearl Harbor, off the owner's model of
// her -- "USS Nevada (War Thunder)" by KojfDiscord (https://sketchfab.com/3d-models/uss-nevada-war-thunder-5da2b73f8e1c44218999666ccb9530c3),
// under Creative Commons Attribution 4.0, credited on the game's Credits
// screen -- through build/kriss-hull.mjs.
//
//   npm i --no-save meshoptimizer@0.22 sharp     (see build/sculpt-source.mjs)
//   node build/prepare-nevada-hull.mjs
import { prepare } from './kriss-hull.mjs';
const PI = Math.PI;
/** A twin 5"/38 gunhouse at (x, z), its deck at y0, its barrels trained ahead (dir 1) or astern (-1). */
const five = (x, z, y0, dir) => ({ x: [x - 2.9, x + 2.9], y: [y0 - 0.1, y0 + 3.9],
  z: dir > 0 ? [z - 2.6, z + 4.6] : [z - 4.6, z + 2.6] });
/** A quadruple Bofors in its tub at (x, z), the foot of its mounting at y0. */
const quad = (x, z, y0) => ({ x: [x - 2.2, x + 2.2], y: [y0 - 0.3, y0 + 2.6], z: [z - 2.4, z + 2.4] });
import { SATSUMA_PAINTS, inSatsuma, usnCruiserPaint, BOOT } from './kriss-paints.mjs';

await prepare({
  // Each turns on the middle of its ring in her hull (the ring survey, build/turn-audit.html):
  // seated at the middle of its foot, a gunhouse that overhangs swung off its ring.
  pivots: { aa4: [null, null, null, [10.29, 3.37], null, [5.94, -13.05], null, null], main: [[0, 46.64], [0, 33.23], [0, -34.95], [0, -48.29]], sec: [[11.47, 19.88], [-11.47, 19.88], [11.69, 10.1], [-11.7, 10.1], [11.7, -3.31], [-11.7, -3.31], [11.69, -12.69], [-11.7, -12.69]] },
  name: 'Nevada', script: 'build/prepare-nevada-hull.mjs',
  src: 'assets/models/uss_nevada_war_thunder-balanced-compressed.glb',
  out: 'client/js/render/nevadaHull.data.js',
  credit: '"USS Nevada (War Thunder)" by KojfDiscord (https://sketchfab.com/3d-models/uss-nevada-war-thunder-5da2b73f8e1c44218999666ccb9530c3), CC BY 4.0',
  // 177.7 m over all (583 ft), 8.7 m draught.
  loa: 177.7, draught: 8.7, bow: '+z', groupDepth: 2,
  paints: SATSUMA_PAINTS, deckPaints: ['wood'], paint: inSatsuma(usnCruiserPaint), paintLines: [0, BOOT],
  // Thinned no further than a hundred and fifty thousand faces (fewer, and
  // her small fittings came out crumpled), her mountings no further than 8000.
  deckFallback: 8, decimate: true, hullTris: 150000, mountTris: 8000, hullError: 0.004, amax: 2.0,
  // Her deck read off the top of her bulges (2.7 m) from the break of her
  // forecastle (z -17, slanted) to abaft No.4, and her forecastle deck under
  // her bridge off its roofs: given by hand.
  deckRuns: [{ z: [-64, -18], y: 4.9 }, { z: [-17, -6], y: 7.2 }],
  rigging: { y: 16 },
  // What the export left adrift: a plate hung in the sky over her bridge.
  floaters: {},
  // Her ensign and her masthead flag, flat cards with a picture on them.
  drop: ['Object_9'],
  kinds: {
    // Her ten 14-inch/45: No.1, a triple, on her forecastle with No.2, a
    // twin, superfiring over it, trained ahead; No.3, a twin, superfiring
    // over No.4, a triple, aft, trained astern.
    main: { boxes: [
      { x: [-5.05, 5.05], y: [8.2, 11.45], z: [38.3, 62.0], hullToo: true },
      { x: [-5.0, 5.0], y: [11.45, 14.4], z: [26.2, 50.0], hullToo: true },
      { x: [-5.0, 5.0], y: [9.35, 12.3], z: [-50.0, -27.9], hullToo: true },
      { x: [-5.05, 5.05], y: [6.1, 9.35], z: [-63.0, -40.2], hullToo: true },
    ], gun: { guns: [3,2,2,3], minLen: 3, barrelTris: 900, bagsUp: true, bagR: 0.9, bagReach: 2, test: (q) => q.px1 - q.px0 < 1.25 && q.py1 - q.py0 < 1.25 && q.pz1 - q.pz0 > 6, faces: [0.81, null, null, 0.47], drawAs: { 1: 2 }, tris: 3600, error: 0.005, rests: [0, 0, PI, PI] } },
    // Her sixteen 5-inch/38 in eight twin gunhouses, four a side along her
    // superstructure deck: the end pairs a deck lower than the middle two.
    sec: { boxes: [
      five(11.5, 18.6, 7.6, 1), five(-11.5, 18.6, 7.6, 1), five(11.7, 9.1, 10.1, 1), five(-11.7, 9.1, 10.1, 1),
      five(11.7, -2.3, 10.1, -1), five(-11.7, -2.3, 10.1, -1), five(11.7, -11.7, 7.6, -1), five(-11.7, -11.7, 7.6, -1),
    ], gun: { whole: true, tris: 1600, error: 0.01,
      rests: [0, 0, 0, 0, PI, PI, PI, PI] } },
    // Her eight quadruple Bofors in their tubs about her superstructure.
    aa4: { boxes: [
      quad(0, 20.2, 15.6), quad(6.35, 16.3, 12.7), quad(-6.35, 16.3, 12.7), quad(10.5, 3.4, 13.3),
      quad(-10.5, 3.4, 13.3), quad(6.15, -13.1, 12.7), quad(-6.15, -13.1, 12.7), quad(0, -20.7, 12.9),
    ], gun: { whole: true, tris: 1000, error: 0.01 } },
    // And her Oerlikons along her decks and galleries.
    aa1: { auto: { regions: [{}], nodes: [21, 80, 81, 83], gap: 0.3, size: [0.5, 2.4], minFaces: 150 },
      gun: { whole: true, tris: 260, error: 0.05 } },
  },
});
