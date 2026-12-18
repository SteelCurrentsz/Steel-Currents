// DONOTREDO: the Pensacola is remade (Dec 2026 remake pass): her own model in the
// Satsuma's colours and look, the model's game traces and strays taken off,
// and checked (no holes, no misshapes, nothing extra; every mounting trains
// about its own seat). Leave her model and this file as they are.
//
// USS Pensacola off the owner's model of her -- "USS Pensacola"
// by KojfDiscord (https://skfb.ly/pLHuu), under Creative Commons Attribution
// 4.0, credited on the game's Credits screen -- through build/kriss-hull.mjs:
// her hull, her tripods, her two funnels and her catapults as one mesh, and
// every mounting of hers that trains cut free of her, each as the model drew
// it: her ten 8-inch/55, a twin turret low and a triple superfiring over it
// forward and the same aft; and her eight single 5-inch/25 high-angle guns,
// four a side.
//
//   npm i --no-save meshoptimizer@0.22 sharp     (see build/sculpt-source.mjs)
//   node build/prepare-pensacola-hull.mjs
import { prepare } from './kriss-hull.mjs';
import { SATSUMA_PAINTS, inSatsuma, usnCruiserPaint, BOOT } from './kriss-paints.mjs';

const box = (x0, x1, y0, y1, z0, z1) => ({ x: [x0, x1], y: [y0, y1], z: [z0, z1], hullToo: true });
const five = (x, z, y0 = 5.4, y1 = 10.6) => box(x - 2.6, x + 2.6, y0, y1, z - 2.6, z + 2.6);

await prepare({
  // Each turns on the middle of its own round base (the ring survey, build/turn-audit.html).
  pivots: { main: [[0, 57], [-0, 40.56], [0, -47.07], [0, -58.93]] },
  name: 'Pensacola', script: 'build/prepare-pensacola-hull.mjs',
  src: 'assets/models/uss_pensacola_war_thunder-maximum-compressed.glb',
  out: 'client/js/render/pensacolaHull.data.js',
  credit: '"USS Pensacola" by KojfDiscord (https://skfb.ly/pLHuu), CC BY 4.0',
  // 178.5 m over all (585 ft 6 in), 5.9 m deep.
  loa: 178.5, draught: 5.9, bow: '+z', groupDepth: 2,
  paints: SATSUMA_PAINTS, deckPaints: ['wood'], paint: inSatsuma(usnCruiserPaint), paintLines: [0, BOOT],
  deckFallback: 6, decimate: true, hullTris: 150000, mountTris: 8000, hullError: 0.004, amax: 2.0,
  rigging: { y: 14 },
  // The flag the model flies: a flat sheet that wanted its picture, grey
  // in her paint.
  removeFaces: [{ node: 7, x: [-0.1, 0.1], y: [10.6, 12.8], z: [-89.5, -86.5] },
    // Her aerials, drawn as flat bands slung between her masts, their
    // lead-ins down to the deck abreast her foremast, and the braces up to
    // them off the after side of her tower.
    { node: 79, x: [-7.6, 7.6], y: [27.5, 33.1], z: [-23.2, 26.6] },
    { node: 79, x: [2.2, 7.7], y: [16.3, 32.8], z: [23.9, 26.6] },
    { node: 79, x: [-7.7, -2.2], y: [16.3, 32.8], z: [23.9, 26.6] },
    { node: 79, x: [-6.5, 6.5], y: [18.3, 30.4], z: [10.6, 14.2] },
    // The aerials' lead-ins fanned down round her mainmast, drawn as
    // blades, and the stay aft off its head.
    { node: 79, x: [-3.6, 3.6], y: [14.2, 30.3], z: [-23.3, -18.3] },
    { node: 79, x: [-0.2, 0.2], y: [16.3, 27.3], z: [-33.6, -23.5] },
    // Her forestay, stem to foremast head.
    { node: 79, x: [-0.2, 0.2], y: [10.7, 31.8], z: [31.4, 70.7] }],
  // What they leave hanging goes.
  wireTubes: {},
  // No rigging (the owner's asking): every stay, shroud and aerial the
  // rigging pass finds comes off her, and what they carried; masts and
  // yards stay.
  noWires: {},
  innards: {},
  floaters: {},
  // Thinned no further than a hundred and fifty thousand faces: fewer, and
  // her small fittings came out crumpled.
  kinds: {
    // Her 8-inch/55 Mk 14: the twin No.1 with the triple No.2 superfiring
    // over it forward, trained ahead; the triple No.3 over the twin No.4 aft,
    // trained astern.
    main: { boxes: [
      box(-5.2, 5.2, 6.6, 11.0, 44.0, 68.0),
      box(-5.6, 5.6, 9.4, 14.6, 33.0, 57.0),
      box(-5.6, 5.6, 7.8, 14.6, -60.0, -35.5),
      box(-5.2, 5.2, 4.7, 9.4, -74.0, -49.0),
    ], gun: { guns: [2,3,3,2], minLen: 3, barrelTris: 900, bagsUp: true, bagR: 0.9, bagReach: 2, test: (q) => q.px1 - q.px0 > 0.15 && q.px1 - q.px0 < 0.55 && q.py1 - q.py0 > 0.15 && q.py1 - q.py0 < 0.55 && q.pz1 - q.pz0 > 4.2, faceFromRoot: 2.61, tris: 2600, error: 0.005, rests: [0, 0, Math.PI, Math.PI] } },
    // Her eight single 5-inch/25 Mk 19 high-angle guns, four a side: a pair
    // abreast her foremast and a pair abaft her after funnel.
    sec: { boxes: [[31.4, 7.0], [22.7, 7.0]].flatMap(([z, x]) => [five(x, z, 9.4, 13.6), five(-x, z, 9.4, 13.6)])
      .concat([-17.0, -24.5].flatMap((z) => [five(6.3, z), five(-6.3, z)])),
      gun: { whole: true, tris: 1200, error: 0.01 } },
  },
});
