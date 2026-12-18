// DONOTREDO: the Baltimore is remade (Dec 2026 remake pass): her own model in
// the Satsuma's colours and look, the model's game traces and strays taken
// off, and checked (no holes, no misshapes, nothing extra; every mounting
// trains about its own seat). Leave her model and this file as they are.
//
// USS Baltimore off KojfDiscord's "USS Baltimore (War Thunder)" (CC BY 4.0,
// credited on the Credits screen), through build/kriss-hull.mjs.
import { prepare } from './kriss-hull.mjs';
import { SATSUMA_PAINTS, inSatsuma, usnPaint, BOOT } from './kriss-paints.mjs';

const PI = Math.PI;
const at = (x, z, y0, y1, r) => ({ x: [x - r, x + r], y: [y0, y1], z: [z - r, z + r] });
const pair = (list) => list.flatMap(([x, z, y]) => (x ? [[x, z, y], [-x, z, y]] : [[x, z, y]]));
// [x, z, foot] of each quadruple Bofors and each Oerlikon, off the model.
const QUADS = [[0, 74.95, 7.14], [1.47, -99.67, 7.86], ...pair([[7.08, -37.44, 6.25], [7.53, -17.08, 10.96],
  [6.65, -5.12, 10.96], [7.3, 7.27, 10.96], [5.9, 38.69, 6.2]])];
const OERS = pair([[2.05, 95.8, 8.66], [1.49, 36.4, 8.42], [5.07, 29.28, 8.55], [5.67, 27.02, 8.55],
  [9.2, 2.4, 8.55], [9.3, -11.1, 8.7], [8.4, -21.1, 6.1], [8.4, -23.8, 6.1], [3.6, -22.2, 13.0],
  [2.9, -26.6, 13.0], [2.9, -30.4, 13.0], [7.8, -65.1, 6.72]]);

await prepare({
  name: 'Baltimore', script: 'build/prepare-baltimore2-hull.mjs',
  src: 'assets/models/UssBaltimore-balanced-compressed.glb',
  out: 'client/js/render/baltimore2Hull.data.js',
  credit: '"USS Baltimore (War Thunder)" by KojfDiscord, CC BY 4.0',
  loa: 205.3, draught: 7.3, bow: '+z', groupDepth: 2,
  bagsUp: true,
  paints: SATSUMA_PAINTS, deckPaints: ['wood'], paint: inSatsuma(usnPaint), paintLines: [0, BOOT],
  deckFallback: 9.0, decimate: true, hullTris: 150000, mountTris: 8000, hullError: 0.004, amax: 2.0,
  weldHalves: true,
  // Her main deck from No.3 to No.1 is a piece of its own, not of her hull,
  // and her deck was read off a flat inside her (3.6 m): given here, as
  // measured at her deck edge; and on her fantail, where it was read off her
  // catapults' turntables.
  deckRuns: [
    { z: [-88.5, -74.5], y: 6.85 },
    { z: [-53.5, -44], y: 6.4 }, { z: [-44, -34], y: 6.3 }, { z: [-34, -14], y: 6.1 }, { z: [-14, 15], y: 6.05 },
    { z: [15, 35], y: 6.1 }, { z: [35, 45], y: 6.2 }, { z: [45, 52], y: 6.35 }, { z: [52, 58], y: 6.45 },
    { z: [58, 62.5], y: 6.5 },
  ],
  wireTubes: {},
  innards: {},
  floaters: {},
  // The model's catapult girders and the Kingfishers on them: seaplaneFits.js
  // draws her two, which train out and shoot (the girders stood on their
  // turntables halfway along, as the Brooklyn's), and their Kingfishers.
  removeFaces: [
    // The game's flag on her mainmast, a thin cloth (node 2).
    { node: 2 },
    // Her aerials from mast to mast, twelve flat strips sagging five metres in
    // thirty (too far for the wire finder to take them for wires): drawn
    // flat they read as a band across the sky, and they go.
    { node: 14, x: [-3.9, 3.9], y: [28.0, 33.6], z: [-21.95, 7.75] },
    // And the aerial frame between her funnels, flat bars the same.
    { node: 14, x: [-2.6, 1.0], y: [17.5, 24.6], z: [-14.3, 3.4] },
    { node: 67 },
    // Her two boats slung outboard abreast her fore funnel (owner's asking,
    // 18 Dec 2026): hulls, thwarts, covers and fittings (nodes 9, 15, 27,
    // 12), and the davits' falls, struts, chocks and boarding ladders (node 14).
    { x: [10.85, 13.5], y: [8.2, 10.6], z: [-8.0, 0.4] }, { x: [-13.5, -10.85], y: [8.2, 10.6], z: [-8.0, 0.4] },
    { node: 14, x: [10.0, 13.5], y: [5.8, 10.8], z: [-10.6, 2.6] }, { node: 14, x: [-13.5, -10.0], y: [5.8, 10.8], z: [-10.6, 2.6] },
    // And the davits (node 37).
    { node: 37, x: [10.3, 13.5], y: [5.2, 11.0], z: [-8.2, 1.6] }, { node: 37, x: [-13.5, -10.3], y: [5.2, 11.0], z: [-8.2, 1.6] },
    { node: 12, x: [10.8, 13.5], y: [8.2, 10.6], z: [-8.0, 0.4] }, { node: 12, x: [-13.5, -10.8], y: [8.2, 10.6], z: [-8.0, 0.4] },
    { node: 58, x: [4.5, 7.7], y: [7.6, 9.5], z: [-88.7, -66.7] },
    { node: 59, x: [-7.7, -4.5], y: [7.6, 9.5], z: [-88.7, -66.7] },
    { node: 7, x: [4.5, 7.7], y: [7.6, 9.5], z: [-88.7, -66.7] },
    { node: 7, x: [-7.7, -4.5], y: [7.6, 9.5], z: [-88.7, -66.7] },
  ],
  // Each 5-inch trains about the middle of the ring the model draws under it
  // (No.56's matched to No.51's, a hand ahead of its gunhouse's middle).
  pivots: {
    // Each 8-inch about its ring (the ring survey: No.1's and No.3's stand
    // 1.18 m from their gunhouses' middles toward their barrels; No.2's,
    // which the survey could not read for No.1's roof, the same).
    main: [[0, 58.44], [0, 45.33], [0, -55.86]],
    sec: [[0, 31.38], [7.015, 18.79], [-7.015, 18.79], [7.575, -28.7], [-7.555, -28.69], [0, -42.14]],
    // and each quad Bofors about its base ring's.
    quad: [[0, 74.99], [1.47, -99.67], [7.085, -37.435], [-7.085, -37.435], [7.565, -17.085], [-7.565, -17.085],
      [6.685, -5.125], [-6.685, -5.125], [7.335, 7.26], [-7.335, 7.26], [5.91, 38.68], [-5.91, 38.68]],
  },
  kinds: {
    // No.1 on her forecastle and No.2 superfiring over it; No.3 on her
    // quarterdeck facing astern. Nothing of No.1's (its roof hood) goes with
    // No.2, and the deck fittings under No.1's and No.3's barrels stay hers.
    main: { boxes: [
      { x: [-4.8, 4.8], y: [3.9, 11.5], z: [51.9, 69.3], not: [{ x: [-4.8, 4.8], y: [3.9, 7.9], z: [62.6, 70] }] },
      { x: [-4.8, 4.8], y: [4.1, 14.2], z: [38.7, 56.2], not: [{ x: [-4.8, 4.8], y: [3.9, 10.9], z: [49.6, 57] }] },
      { x: [-4.8, 4.8], y: [3.9, 11.6], z: [-66.7, -49.2], not: [{ x: [-4.8, 4.8], y: [3.9, 8.2], z: [-67, -60.0] }] },
    ], gun: { guns: 3, minLen: 4, tris: 6000, error: 0.004, rests: [0, 0, PI] } },
    // Her six 5-inch/38 twins: No.51 superfiring over No.2, a pair abreast
    // her bridge, a pair abreast her after superstructure, No.56 over No.3.
    sec: { boxes: [
      // (The Oerlikons either side of No.51's barrels are theirs.)
      { x: [-2.9, 2.9], y: [7.4, 14.2], z: [28.2, 36.5],
        not: [{ x: [0.4, 3.4], y: [8.3, 10.4], z: [35.4, 37.4] }, { x: [-3.4, -0.4], y: [8.3, 10.4], z: [35.4, 37.4] }] },
      { x: [4.1, 9.9], y: [6.1, 12.9], z: [15.6, 23.9] },
      { x: [-9.9, -4.1], y: [6.1, 12.9], z: [15.6, 23.9] },
      { x: [4.6, 10.5], y: [6.0, 12.9], z: [-33.7, -25.4] },
      { x: [-10.5, -4.6], y: [6.0, 12.9], z: [-33.7, -25.4] },
      { x: [-2.9, 2.9], y: [6.1, 12.9], z: [-47.1, -38.9] },
    ], gun: { guns: 2, minLen: 1.0, tris: 2500, error: 0.004, rests: [0, 0, 0, PI, PI, PI],
      // Each face at its gunhouse's front (a fitting on the deck before
      // No.51 was read for it); her barrels and their chases, long and thin.
      faces: [2.0, 2.0, 2.0, 2.0, 2.0, 2.0],
      test: (p) => p.pz1 - p.pz0 > 1.5 && p.px1 - p.px0 < 0.35 && p.py1 - p.py0 < 0.4 } },
    // Her twelve quadruple Bofors, which train whole (their tubs stay hers).
    quad: { boxes: QUADS.map(([x, z, y]) => at(x, z, y - 0.25, y + 2.9, 2.2)), gun: { whole: true, tris: 1400, error: 0.006 } },
    // Her twenty-four Oerlikons.
    oer: { boxes: OERS.map(([x, z, y]) => at(x, z, y - 0.2, y + 2.0, 1.4)), gun: { whole: true, tris: 600, error: 0.01, shared: true } },
  },
});
