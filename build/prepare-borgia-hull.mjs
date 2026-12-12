// DONOTREDO: the Borgia is remade (Dec 2026 remake pass): her own model in the
// Satsuma's colours and look, the model's game traces and strays taken off,
// and checked (no holes, no misshapes, nothing extra; every mounting trains
// about its own seat). Leave her model and this file as they are.
//
// RN Cesare Borgia off the owner's model of her -- "Italian Light Cruiser
// Cesare Borgia(Plan B) -T10" by 全斗焕 (https://skfb.ly/prA87), under Creative
// Commons Attribution 4.0, credited on the game's Credits screen -- through
// build/kriss-hull.mjs: her hull, her superstructure, her funnels, her masts,
// her rigging and every fitting on her as one mesh in the Satsuma's colours,
// and every mounting of hers that trains -- her four triple 152 mm turrets,
// her twenty 75 mm dual-purpose guns (twelve in round shields, eight in
// open-backed ones), her fourteen 37 mm Breda twins and her two quadruple
// banks of 533 mm tubes -- cut free of her, each as the model drew it; and
// her four screws.
//
// The model is a World of Warships export: it names its pieces for what they
// are, and the nets and grilles it drew as flat sheets with a see-through
// picture over them come off by name. None of its pictures are used.
//
//   npm i --no-save meshoptimizer@0.22 sharp     (see build/sculpt-source.mjs)
//   node build/prepare-borgia-hull.mjs
import { prepare } from './kriss-hull.mjs';
import { SATSUMA_PAINTS, inSatsuma, rmPaint, BOOT } from './kriss-paints.mjs';
import { SHIP_CLASSES } from '../shared/ships.js';

const PI = Math.PI;
const CLS = SHIP_CLASSES.borgia;
/** Bow first, starboard (-X) first: the order kriss-hull finds a kind's mountings in. */
const order = (mounts) => [...mounts].sort((a, b) => (Math.abs(b.z - a.z) > 1 ? b.z - a.z : a.x - b.x));
const rests = (mounts) => order(mounts).map((m) => m.rest ?? m.angle);
// The model's pieces: her turrets (gunhouses, barrels and sights as one
// piece) and the rangefinders on their roofs, her 75 mm in round shields and
// in open-backed ones, her Bredas and her tubes.
const MAIN = [9, 10];
const DP = [29];
const DP2 = [28];
const AA = [26, 27];
const TUBES = [30];

await prepare({
  // Each turns on the middle of its ring in her hull (the ring survey, build/turn-audit.html):
  // seated at the middle of its foot, a gunhouse that overhangs aft swung off its ring.
  pivots: {main: [[0.0, 51.77], [0.0, 37.63], [0.0, -45.21], [0.0, -57.87]]},
  name: 'Borgia', script: 'build/prepare-borgia-hull.mjs',
  src: 'assets/models/italian_light_cruiser_cesare_borgiaplan_b_t10-maximum-compressed.glb',
  out: 'client/js/render/borgiaHull.data.js',
  credit: '"Italian Light Cruiser Cesare Borgia(Plan B) -T10" by 全斗焕 (https://skfb.ly/prA87), CC BY 4.0',
  // The blast bags and the sleeves round the bores go up with the barrels
  // (kriss-hull `bagsUp`).
  bagsUp: true, // every gun kind
  // 229 m over all: the length at which the boats the model carries are their
  // own sizes; floated at her 6.6 m.
  loa: 229, draught: 6.6, bow: '+z',
  paints: SATSUMA_PAINTS, deckPaints: ['wood'],
  paint: inSatsuma((f) => (f.up && !f.kind && f.cy > 2 && f.cy < 12 && f.ny > 0.97 ? 'deck' : rmPaint(f))),
  paintLines: [0, BOOT],
  deckFallback: 6, decimate: true, hullTris: 150000, mountTris: 8000, hullError: 0.004, amax: 2.0,
  // The nets and grilles the model drew as flat sheets with a see-through
  // picture over them, which drawn solid are black slabs.
  drop: [/net_alpha|grid_\d+_alpha/],
  floaters: {}, wireTubes: {}, innards: {}, wireCards: true,
  rigging: { y: 8 },
  kinds: {
    // Her four triple turrets: A and B forward, B superfiring; X superfiring
    // over Y aft. Each takes its gunhouse, its barrels and the rangefinder on
    // its roof. (A piece is taken only if it lies wholly in one box, and the
    // first box it lies in takes it: each low turret's box ends under the
    // barrels of the one over it.)
    main: { boxes: [
      { x: [-6, 6], y: [3, 11.8], z: [43, 64], nodes: MAIN },
      { x: [-6, 6], y: [3, 16], z: [27, 50], nodes: MAIN },
      { x: [-6, 6], y: [8.9, 16], z: [-55, -30], nodes: MAIN },
      { x: [-6, 6], y: [3, 9.5], z: [-70, -49], nodes: MAIN },
    ], gun: { guns: 3, minLen: 2, tris: 5000, barrelTris: 1500, rests: [0, 0, PI, PI] } },
    // Her twelve 75 mm in their round shields, six a side abreast her bridge
    // and her funnels.
    sec: { auto: { nodes: DP, regions: [{}], size: [0, 9], minFaces: 100, gap: 0.3 },
      gun: { guns: 1, minLen: 1.0, tris: 2400, barrelTris: 400,
        rests: rests(CLS.secondary.mounts.filter((m) => !m.piece)) } },
    // And her eight on pedestals in open-backed shields.
    dp2: { auto: { nodes: DP2, regions: [{}], size: [0, 9], minFaces: 100, gap: 0.3 },
      gun: { guns: 1, minLen: 0.8, tris: 2400, barrelTris: 400,
        rests: rests(CLS.secondary.mounts.filter((m) => m.piece === 'dp2')),
        // The model stows them cocked up: what elevates is the barrel and the
        // cradle round it, its bore read off what stands out past the shield.
        test: (q) => q.px1 - q.px0 < 0.7 && q.pz1 > 1.2 && q.py1 > 1.9 && q.py1 - q.py0 > 1.0, face: 0.3 } },
    // Her fourteen 37 mm Breda twins.
    aa: { auto: { nodes: AA, regions: [{}], size: [0, 6], minFaces: 100, gap: 0.3 },
      gun: { whole: true, tris: 1500, error: 0.01, rests: rests(CLS.aa.guns[0].mounts) } },
    // Her two quadruple banks of 533 mm tubes, one a side abreast her mainmast.
    tubes: { auto: { nodes: TUBES, regions: [{}], size: [0, 12], minFaces: 100, gap: 0.6 },
      gun: { tubes: 4, tris: 1500, rest: 'axis' } },
    // Her four screws.
    screw: { auto: { names: 'propeller', regions: [{}], size: [0, 8], minFaces: 20, gap: 0.3 } },
  },
});
