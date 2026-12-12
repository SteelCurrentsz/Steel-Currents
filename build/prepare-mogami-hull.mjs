// DONOTREDO: the Mogami is remade (Dec 2026 remake pass): her own model in the
// Satsuma's colours and look, the model's game traces and strays taken off,
// and checked (no holes, no misshapes, nothing extra; every mounting trains
// about its own seat). Leave her model and this file as they are.
//
// IJN Mogami off the owner's model -- "Japanese Light Cruiser 9-大井（Ooi）" by
// 全斗焕 (https://skfb.ly/owptR), under Creative Commons Attribution 4.0,
// credited on the game's Credits screen -- through build/kriss-hull.mjs: her
// hull, her bridge, her funnel, her masts, her rigging and every fitting on
// her as one mesh in the Satsuma's colours, and every mounting of hers that
// trains -- her five twin 203 mm turrets, her four twin 100 mm, her 40 mm
// twins and her 25 mm -- cut free of her, each as the model drew it; and her
// four screws. (Her four quadruple banks of 610 mm tubes stay with her hull,
// as the model stows them.)
//
// The model is a World of Warships export (the Ibuki's hull, the Atago's
// turrets): it names its pieces for what they are, and the nets and grilles
// it drew as flat sheets with a see-through picture over them come off by
// name. None of its pictures are used.
//
//   npm i --no-save meshoptimizer@0.22 sharp     (see build/sculpt-source.mjs)
//   node build/prepare-mogami-hull.mjs
import { prepare } from './kriss-hull.mjs';
import { SATSUMA_PAINTS, inSatsuma, ijnPaint, BOOT } from './kriss-paints.mjs';
import { SHIP_CLASSES } from '../shared/ships.js';

const PI = Math.PI;
const CLS = SHIP_CLASSES.mogami;
/** Bow first, starboard (-X) first: the order kriss-hull finds a kind's mountings in. */
const order = (mounts) => [...mounts].sort((a, b) => (Math.abs(b.z - a.z) > 1 ? b.z - a.z : a.x - b.x));
const rests = (mounts) => order(mounts).map((m) => m.rest ?? m.angle);
const gun = (cal) => CLS.aa.guns.find((g) => g.caliber === cal).mounts;
// The model's pieces: her turrets' gunhouses and their barrels (drawn as
// another ship's, one piece for all of them), her 100 mm, 40 mm and 25 mm.
const MAIN = [8, 9];
const HA = [23];
const AA40 = [7];
const AA25 = [22];
// The tripod stays for her aerials on the roofs of Nos. 3 and 4, which train
// with them.
const STAY3 = { x: [-1.6, 1.6], y: [10.3, 16.1], z: [40.8, 43.5], hullToo: true };
const STAY4 = { x: [-1.6, 1.6], y: [10.7, 20.8], z: [-51.5, -48.6], hullToo: true };

await prepare({
  // Each turns on the middle of its ring in her hull (the ring survey, build/turn-audit.html):
  // seated at the middle of its foot, a gunhouse that overhangs aft swung off its ring.
  pivots: {main: [[0.0, 65.78], null, null, null, null]},
  name: 'Mogami', script: 'build/prepare-mogami-hull.mjs',
  src: 'assets/models/japanese_light_cruiser_9-ooi-maximum-compressed.glb',
  out: 'client/js/render/mogamiHull.data.js',
  credit: '"Japanese Light Cruiser 9-大井（Ooi）" by 全斗焕 (https://skfb.ly/owptR), CC BY 4.0',
  // Her own 200.6 m over all, floated at her six metres.
  loa: 200.6, draught: 6.0, bow: '+z',
  paints: SATSUMA_PAINTS, deckPaints: ['wood'],
  paint: inSatsuma((f) => (f.up && !f.kind && f.cy > 2 && f.cy < 12 && f.ny > 0.97 ? 'deck' : ijnPaint({ ...f, up: false }))),
  paintLines: [0, BOOT],
  deckFallback: 6, decimate: true, hullTris: 150000, mountTris: 8000, hullError: 0.004, amax: 2.0,
  // The nets and grilles the model drew as flat sheets with a see-through
  // picture over them, which drawn solid are black slabs.
  drop: [/net_alpha|grid_\d+_alpha/],
  floaters: {}, wireTubes: {}, innards: {}, wireCards: true,
  rigging: { y: 8 },
  kinds: {
    // Her five twin 203 mm turrets: Nos. 1 and 2 forward and No.3
    // superfiring over them, No.4 superfiring over No.5 aft. Each takes its
    // gunhouse and its barrels, and none of the barrels of the turret
    // superfiring over it; Nos. 3 and 4 their tripods.
    main: { boxes: [
      { x: [-4.5, 4.5], y: [3, 9.0], z: [60.3, 78], nodes: MAIN },
      // (A piece is taken only if it lies wholly in one box: each turret's
      // in one, split where the turret over it begins.)
      { x: [-4.5, 4.5], y: [3, 8.44], z: [44.6, 60.3], nodes: MAIN },
      { x: [-4.5, 4.5], y: [8.44, 14], z: [33, 54], nodes: MAIN, also: [STAY3] },
      { x: [-4.5, 4.5], y: [8.8, 14], z: [-62, -42], nodes: MAIN, also: [STAY4] },
      { x: [-4.5, 4.5], y: [3, 8.8], z: [-72, -46], nodes: MAIN },
    ], gun: { guns: 2, minLen: 2, tris: 5000, barrelTris: 1200, rests: [0, 0, 0, PI, PI] } },
    // Her four twin 100 mm/65 Type 98, two a side abreast her funnel.
    sec: { auto: { nodes: HA, regions: [{}], size: [0, 8], minFaces: 100, gap: 0.3 },
      gun: { guns: 2, minLen: 1.0, tris: 2400, barrelTris: 400, rests: rests(CLS.secondary.mounts),
        // Its barrels: long, slim and level.
        // All four are stowed with their barrels level, one either side of
        // the middle.
        test: (q) => q.pz1 - q.pz0 > 1.5 && q.py1 - q.py0 < 0.6 && q.px1 - q.px0 < 0.6, cuts: [0], pitch: 0 } },
    // Her ten twin 40 mm and her twenty-eight single 25 mm Type 96.
    aa40: { auto: { nodes: AA40, regions: [{}], size: [0, 6], minFaces: 100, gap: 0.3 },
      gun: { whole: true, tris: 1500, error: 0.01, rests: rests(gun(40)) } },
    aa: { auto: { nodes: AA25, regions: [{}], size: [0, 3], minFaces: 40, gap: 0.3 },
      gun: { whole: true, tris: 500, error: 0.01, rests: rests(gun(25)) } },
    // Her four screws.
    screw: { auto: { names: 'propeller', regions: [{}], size: [0, 8], minFaces: 20, gap: 0.3 } },
  },
});
