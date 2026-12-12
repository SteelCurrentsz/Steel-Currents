// DONOTREDO: the Morosini is remade (Dec 2026 remake pass): her own model in the
// Satsuma's colours and look, the model's game traces and strays taken off,
// and checked (no holes, no misshapes, nothing extra; every mounting trains
// about its own seat). Leave her model and this file as they are.
//
// RN Francesco Morosini off the owner's model of her -- "Italian Battleship
// Francesco Morosini" by 全斗焕 (https://skfb.ly/osPxN), under Creative
// Commons Attribution 4.0, credited on the game's Credits screen -- through
// build/kriss-hull.mjs: her hull, her superstructure, her funnels, her masts,
// her rigging and every fitting on her as one mesh in the Satsuma's colours,
// and every mounting of hers that trains -- her four 457 mm twins, her eight
// 135 mm twins, her sixteen 90 mm twins and her 37 mm Breda twins -- cut free
// of her, each as the model drew it; and her four screws.
//
// The model is a World of Warships export (the Cristoforo Colombo's hull,
// with guns off other ships of that game): it draws every gun of a kind as
// one piece, and some guns out of several (the 135 mm twins' gunhouses,
// barrels, mantlets and cupolas each a piece of its own), so each mounting
// is found as a cluster of the pieces' parts where it stands. The grille it
// drew as a flat sheet with a see-through picture over it comes off by name.
// None of its pictures are used.
//
//   npm i --no-save meshoptimizer@0.22 sharp     (see build/sculpt-source.mjs)
//   node build/prepare-morosini-hull.mjs
import { prepare } from './kriss-hull.mjs';
import { SATSUMA_PAINTS, inSatsuma, rmPaint, BOOT } from './kriss-paints.mjs';
import { SHIP_CLASSES } from '../shared/ships.js';

const PI = Math.PI;
const CLS = SHIP_CLASSES.morosini;
/** Bow first, starboard (-X) first: the order kriss-hull finds a kind's mountings in. */
const order = (mounts) => [...mounts].sort((a, b) => (Math.abs(b.z - a.z) > 1 ? b.z - a.z : a.x - b.x));
const rests = (mounts) => order(mounts).map((m) => m.rest ?? m.angle);
// The model's pieces: her turrets and the rangefinders on their roofs; her
// 135 mm twins' gunhouses, barrels, mantlets, cupolas and aerials; her 90 mm
// twins and what was hung on them; her Bredas.
const MAIN = [23, 53];
const SEC = [13, 14, 15, 16, 17, 18, 19, 20, 21, 22];
const DP = [10, 11, 12];
const AA = [38];

await prepare({
  // Each turns on the middle of its ring in her hull (the ring survey, build/turn-audit.html):
  // seated at the middle of its foot, a gunhouse that overhangs aft swung off its ring.
  pivots: {main: [[0.0, 55.03], [0.0, 38.96], [0.0, -34.46], [0.0, -57.92]], dp: [null, null, [-9.77, 15.07], [9.77, 15.07], null, null, null, null, null, null, [-10.48, -11.96], [10.48, -11.96], [-9.75, -16.48], [9.75, -16.48], [-8.97, -20.96], [8.97, -20.96]]},
  name: 'Morosini', script: 'build/prepare-morosini-hull.mjs',
  src: 'assets/models/RNMorosini-maximum-compressed.glb',
  out: 'client/js/render/morosiniHull.data.js',
  credit: '"Italian Battleship Francesco Morosini" by 全斗焕 (https://skfb.ly/osPxN), CC BY 4.0',
  // The blast bags and the sleeves round the bores go up with the barrels
  // (kriss-hull `bagsUp`).
  bagsUp: true, // every gun kind
  // The Caracciolos' 212 m over all; floated at her 7.9 m.
  loa: 212, draught: 7.9, bow: '+z',
  paints: SATSUMA_PAINTS, deckPaints: ['wood'],
  paint: inSatsuma((f) => (f.up && !f.kind && f.cy > 2 && f.cy < 12 && f.ny > 0.97 ? 'deck' : rmPaint(f))),
  paintLines: [0, BOOT],
  deckFallback: 4, decimate: true, hullTris: 150000, mountTris: 8000, hullError: 0.004, amax: 2.0,
  drop: [/net_alpha|grid_\d+_alpha/],
  floaters: {}, wireTubes: {}, innards: {}, wireCards: true,
  rigging: { y: 8 },
  kinds: {
    // Her four twin turrets: A and B forward, B superfiring; X superfiring
    // over Y aft. (A piece is taken only if it lies wholly in one box, and the
    // first box it lies in takes it: each low turret's box ends under the
    // barrels of the one over it.)
    main: { boxes: [
      { x: [-8, 8], y: [2, 9.25], z: [48.6, 75], nodes: MAIN },
      { x: [-8, 8], y: [2, 16], z: [28, 60], nodes: MAIN },
      { x: [-8, 8], y: [2, 16], z: [-51.2, -24], nodes: MAIN },
      { x: [-8, 8], y: [2, 9.25], z: [-80, -48.6], nodes: MAIN },
    ], gun: { guns: 2, minLen: 3, tris: 5000, barrelTris: 1500, rests: [0, 0, PI, PI] } },
    // Her eight 135 mm twins, four a side.
    sec: { auto: { nodes: SEC, regions: [{}], size: [0, 20], minFaces: 200, gap: 0.6, each: 2720 },
      gun: { guns: 2, minLen: 1.5, tris: 3000, barrelTris: 600, rests: rests(CLS.secondary.mounts) } },
    // Her sixteen 90 mm twins, eight a side down her upper deck.
    dp: { auto: { nodes: DP, regions: [{}], size: [0, 9], minFaces: 200, gap: 0.6 },
      gun: { guns: 2, minLen: 1.0, tris: 2400, barrelTris: 400, rests: rests(CLS.aa.guns[0].mounts) } },
    // Her six 37 mm Breda twins on her forecastle and her quarterdeck.
    aa: { auto: { nodes: AA, regions: [{}], size: [0, 6], minFaces: 100, gap: 0.3 },
      gun: { whole: true, tris: 1500, error: 0.01, rests: rests(CLS.aa.guns[1].mounts) } },
    // Her four screws.
    screw: { auto: { names: 'propeller', regions: [{}], size: [0, 8], minFaces: 20, gap: 0.3 } },
  },
});
