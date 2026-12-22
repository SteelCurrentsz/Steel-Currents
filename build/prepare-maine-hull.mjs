// DONOTREDO: the Maine is remade (Dec 2026 remake pass): her own model in the
// Satsuma's colours and look, the model's game traces and strays taken off,
// and checked (no holes, no misshapes, nothing extra; every mounting trains
// about its own seat). Leave her model and this file as they are.
//
// USS Maine off the owner's model of her -- "Maine" by vvmilleriii
// (https://skfb.ly/pzRIK), under Creative Commons Attribution 4.0, credited on
// the game's Credits screen -- through build/kriss-hull.mjs: her hull, her
// two towers, her funnels and her masts as one mesh, and every mounting of
// hers that trains cut free of her, each as the model drew it: her sixteen
// 16-inch in four quadruple turrets, two forward and two aft; her twin 5-inch
// dual-purpose mounts about her superstructure; and her twin 3-inch.
//
//   npm i --no-save meshoptimizer@0.22 sharp     (see build/sculpt-source.mjs)
//   node build/prepare-maine-hull.mjs
import { prepare } from './kriss-hull.mjs';
import { sealBottom } from './seal-bottom.mjs';
import { SATSUMA_PAINTS, inSatsuma, usnCruiserPaint, BOOT } from './kriss-paints.mjs';
import { plantGuns } from './borrow-guns.mjs';
import { SHIP_CLASSES } from '../shared/ships.js';

const box = (x0, x1, y0, y1, z0, z1) => ({ x: [x0, x1], y: [y0, y1], z: [z0, z1], hullToo: true });
/** A mounting whose middle stands at (x, z), `r` metres round, from y0 to y1. */
const at = (x, z, r, y0, y1) => box(x - r, x + r, y0, y1, z - r, z + r);
const pair = (x, z, r, y0, y1) => [at(x, z, r, y0, y1), at(-x, z, r, y0, y1)];

const OUT = 'client/js/render/maineHull.data.js';

await prepare({
  // Each turns on the middle of its ring in her hull (the ring survey, build/turn-audit.html):
  // seated at the middle of its foot, a gunhouse that overhangs aft swung off its ring.
  pivots: { main: [[0, 73.05], [0, 48.03], [0, -51], [0, -77.87]], sec: [[0, 25.48], [13.56, 7.91], [-13.56, 7.91], [7.72, 1.5], [-7.72, 1.5], [8.97, -8.73], [-8.97, -8.73], [13.58, -12.7], [-13.58, -12.7], [-0.01, -30.26]] },
  // Each stowed as before its pivot moved (kriss-hull `rests`).
  rests: { sec: [-3.1416, -0.8132, 1.0538, 1.4898, -1.4899, 1.2864, -1.3047, -1.628, 1.6099, 3.1385] },
  // Her model's hull is drawn in sections whose bottoms don't meet: under her
  // waterline one faired skin, laced to her side and her ends (seal-bottom.mjs),
  // held through the thinning point for point.
  reshape: (model) => sealBottom(model, { aft: -60, fore: 105 }), pinUnder: true, weldHalves: true, stationSeal: true, edgeSeal: { y: [-12, 2.6] },
  name: 'Maine', script: 'build/prepare-maine-hull.mjs',
  src: 'assets/models/maine-maximum-compressed.glb',
  out: OUT,
  credit: '"Maine" by vvmilleriii (https://skfb.ly/pzRIK), CC BY 4.0',
  // 280.8 m over all (921 ft 3 in), 11 m deep.
  loa: 280.8, draught: 11.0, bow: '+z', groupDepth: 2,
  paints: SATSUMA_PAINTS, deckPaints: ['wood'], paint: inSatsuma(usnCruiserPaint), paintLines: [0, BOOT],
  // Thinned no further than a hundred and fifty thousand faces (fewer, and
  // her small fittings came out crumpled), her mountings no further than 8000.
  deckFallback: 8, decimate: true, hullTris: 165000, mountTris: 8000, hullError: 0.004, amax: 2.0,
  // Whatever hangs clear of her goes.
  floaters: {},
  rigging: { y: 16 },
  kinds: {
    // Her four quadruple 16-inch/50: No.1 on her forecastle and No.2
    // superfiring over it, trained ahead; No.3 superfiring over No.4 aft,
    // trained astern.
    main: { boxes: [
      { ...box(-8.0, 8.0, 5.8, 10.8, 62.0, 90.5), not: [{ x: [-4.7, 4.7], y: [5.0, 6.42], z: [86.5, 91] }, { x: [-8, -5], y: [5.0, 7.0], z: [86.5, 91] }, { x: [5, 8], y: [5.0, 7.0], z: [86.5, 91] }] },
      box(-8.0, 8.0, 8.4, 14.2, 38.0, 74.0),
      box(-8.0, 8.0, 6.0, 14.6, -71.0, -44.0),
      { ...box(-8.0, 8.0, 3.6, 11.4, -96.0, -68.0), not: [{ x: [-8, 8], y: [3.0, 5.85], z: [-96.5, -91.5] }] },
    ], gun: { guns: 4, minLen: 6, barrelTris: 900, bagsUp: true, bagR: 0.9, bagReach: 2, test: (q) => q.px1 - q.px0 > 0.8 && q.px1 - q.px0 < 1.2 && q.py1 - q.py0 < 1.2 && q.pz1 - q.pz0 > 4.5, faceFromRoot: -0.3, tris: 3600, error: 0.005, rests: [0, 0, Math.PI, Math.PI],
      // Each turned about the middle of its gunhouse, as the plan of her shows it.
      pivots: [[0, 71.0], [0, 47.0], [0, -51.0], [0, -76.0]] } },
    // Her ten twin 5-inch/54 dual-purpose mounts: four a side about her
    // superstructure and one on her centreline at each end of it.
    sec: { boxes: [
      at(0, 24.4, 3.4, 9.0, 16.0), ...pair(14.6, 6.2, 3.4, 6.0, 12.0), ...pair(9.2, 1.4, 3.8, 7.0, 16.0),
      ...pair(9.2, -8.4, 3.8, 7.0, 16.0), ...pair(14.6, -13.8, 3.4, 6.0, 12.0), at(0, -31.5, 3.4, 9.0, 16.0),
    ], gun: { whole: true, tris: 1600, error: 0.01 } },
    // Her twin 3-inch/50 dual-purpose mounts.
    dp: { boxes: [
      at(0, 31.6, 2.8, 8.0, 15.0), ...pair(10.4, 15.7, 3.0, 7.0, 15.0), ...pair(11.0, -25.0, 3.0, 7.0, 15.0), at(0, -39.5, 2.8, 8.0, 15.0),
    ], gun: { whole: true, tris: 1000, error: 0.01 } },
  },
});

// Her Oerlikons: her model draws none, so each is the Alaska's model's own
// (no gun built in code), in the Satsuma's grey and its dark, on the deck
// where her datasheet stands it.
const seats = (name) => SHIP_CLASSES.maine.aa.guns.find((g) => g.name === name).mounts.map((m) => [m.x, m.z, m.rest]);
await plantGuns(OUT, {
  oer: { from: ['alaska', 'oer'], r: 0.5, at: seats('20mm Oerlikon') },
}, { paint: [[0x25, 0x27, 0x2c], [0x13, 0x14, 0x17]] });
