// DONOTREDO: the North Carolina is remade (Dec 2026 remake pass): her own model in the
// Satsuma's colours and look, the model's game traces and strays taken off,
// and checked (no holes, no misshapes, nothing extra; every mounting trains
// about its own seat). Leave her model and this file as they are.
//
// USS North Carolina off the owner's model of her -- "USS North Carolina (War
// Thunder) Heavy Cavalry" by KojfDiscord (https://skfb.ly/pKNuG), under
// Creative Commons Attribution 4.0, credited on the game's Credits screen --
// through build/kriss-hull.mjs: her hull, her superstructure, her funnels,
// her tower, her masts, her catapults and her Kingfishers as one mesh in the
// Satsuma's colours, and every mounting of hers that trains cut free of her,
// each as the model drew it: her three 16-inch triples and her ten 5-inch/38
// twins; and her four screws.
//
// The model carries her as she was completed in 1941, with four quadruple
// 1.1-inch for her light battery, and flies the game's flag: both are taken
// off her. She is armed as she was in 1945: quadruple Bofors where the
// 1.1-inch stood and on the decks they were added to, and single Oerlikons
// along her deck edges, each the Alaska's (build/borrow-guns.mjs); her twin
// Oerlikons are built (render/usnguns.js).
//
//   npm i --no-save meshoptimizer@0.22 sharp     (see build/sculpt-source.mjs)
//   node build/prepare-northcarolina-hull.mjs
import { prepare } from './kriss-hull.mjs';
import { SATSUMA_PAINTS, inSatsuma, usnCruiserPaint, BOOT } from './kriss-paints.mjs';
import { plantGuns } from './borrow-guns.mjs';
import { SHIP_CLASSES } from '../shared/ships.js';

const OUT = 'client/js/render/northcarolinaHull.data.js';
// A turret: whatever of the pieces her turrets are drawn in stands wholly in
// its box -- gunhouse, barrels, muzzles, roof, hoods, rails, ladders, blast
// bags -- and none of her deck and upperworks round it.
const TURRET = [4, 6, 9, 12, 15, 16, 35, 36, 38, 73, 105];
const turret = (y, z) => ({ x: [-7.2, 7.2], y, z, hullToo: true });

await prepare({
  // Each turns on the middle of its ring in her hull (the ring survey, build/turn-audit.html):
  // seated at the middle of its foot, a gunhouse that overhangs aft swung off its ring.
  pivots: {main: [[0.0, 33.49], [0.0, 53.75], [0.0, -57.89]]},
  name: 'North Carolina', script: 'build/prepare-northcarolina-hull.mjs',
  src: 'assets/models/uss_north_carolina_war_thunder_heavy_cavalry-maximum-compressed.glb',
  out: OUT,
  credit: '"USS North Carolina (War Thunder) Heavy Cavalry" by KojfDiscord (https://skfb.ly/pKNuG), CC BY 4.0',
  // The blast bags and the sleeves round the bores go up with the barrels
  // (kriss-hull `bagsUp`).
  bagsUp: true, // every gun kind
  // 222.1 m over all, 10 m deep.
  loa: 222.1, draught: 10.0, bow: '+z', groupDepth: 2,
  paints: SATSUMA_PAINTS, deckPaints: ['wood'], paint: inSatsuma(usnCruiserPaint), paintLines: [0, BOOT],
  // Thinned no further than a hundred and fifty thousand faces (fewer, and
  // her small fittings came out crumpled), her mountings no further than 8000.
  deckFallback: 5, decimate: true, hullTris: 150000, mountTris: 8000, hullError: 0.004, amax: 2.0,
  // Her 1.1-inch quadruples of 1941 (pieces 60 to 62), which she landed;
  // and the model's decal sheet (65: draft marks down her stem and stern,
  // letters, small plates), which without its picture draws as bare strips,
  // one hanging down before her forefoot.
  drop: [/^Object_6[0125]$/],
  // The game's flag, a flat cloth at her mainmast's head.
  removeFaces: [{ node: 2, x: [-0.5, 0], y: [39, 42], z: [-32.5, -29] }],
  // Her stays, shrouds and aerials, which the model draws as broad flat
  // strips (piece 4, which draws her rails and ladders too): every run of it
  // of a strip or two that climbs a metre or more and reaches a metre or
  // more across, over her upper deck; but not the legs of her mainmast's
  // tripod, drawn as strips too.
  remove: [{ x: [-20, 20], y: [10, 45], z: [-112, 112], nodes: [4], maxFaces: 8, minRise: 1.0, minSpan: 1.0,
    not: [{ x: [-4.5, 4.5], y: [10, 45], z: [-29.7, -27.0] }] }],
  // Whatever hangs clear of her goes, but for her mainmast's topmast, which
  // stood in the model on the stays' feet.
  floaters: { keep: [{ x: [-0.6, 0.6], y: [36, 42], z: [-29.6, -28.4] }] },
  rigging: { y: 14 },
  kinds: {
    // No.1 on her forecastle and No.2 superfiring over it, No.3 on her
    // quarterdeck facing astern. No.2's box first, its barrels running out
    // over No.1's roof (everything wholly above 9.4 m there, clear of No.1's
    // rails and hoods), and then No.1's. Each trains about the middle of its
    // barbette's ring, not of its gunhouse.
    main: { boxes: [
      { ...turret([8.5, 12.8], [23.0, 43.0]), also: [{ x: [-3.9, 3.9], y: [9.4, 10.8], z: [38.0, 50.5], hullToo: true, slack: 0 }] },
      turret([6.0, 10.6], [43.0, 71.0]),
      turret([5.8, 11.0], [-75.0, -47.0]),
    ], nodes: TURRET, gun: { guns: 3, minLen: 4, tris: 6000, error: 0.004, pivots: [[0, 32.293], [0, 52.802], [0, -56.716]],
      // Her barrels, and whatever of each gun pokes out through the
      // gunhouse's face (under 1.2 m out of it, from as far as 7 m behind it):
      // the canvas blast bag round it and the slide it runs in, which
      // elevate with it.
      test: (p) => p.px1 - p.px0 < 1.7 && (
        (p.pz1 - p.pz0 > 0.8 && p.py1 - p.py0 < 1.2 && p.pz1 - p.pz0 > (p.py1 - p.py0) * 1.5 && (p.pz1 > p.face + 4 || p.pz0 > p.face - 0.05))
        || (p.pz1 > p.face && p.pz1 < p.face + 1.2 && p.pz0 > p.face - 7 && p.py1 - p.py0 < 3)) } },
    // Her ten 5-inch/38 twins, five a side, and their roofs.
    sec: { auto: { regions: [{}], nodes: [24, 25, 26, 27, 55], size: [3, 8], minFaces: 60, gap: 0.05 },
      // The model draws all ten alike: each is drawn as the second, whose
      // barrels lie level and true (turned about their pivots, some of the
      // others' read a few degrees off). Her barrels' chases, long, thin and
      // level: not the hoist under a mount, a post down through her deck.
      gun: { guns: 2, minLen: 1.0, tris: 2500, error: 0.004, template: 1, shared: true,
        test: (p) => p.pz1 - p.pz0 > 2.5 && p.px1 - p.px0 < 0.5 && p.py1 - p.py0 < 0.5 } },
    // Her four screws: the wing pair forward and the inner pair aft of them.
    screw: { boxes: [
      { x: [6.2, 11.9], y: [-10.7, -5.0], z: [-81.3, -78.7] },
      { x: [-11.9, -6.2], y: [-10.7, -5.0], z: [-81.3, -78.7] },
      { x: [0.5, 6.7], y: [-10.2, -4.0], z: [-91.0, -88.2] },
      { x: [-6.7, -0.5], y: [-10.2, -4.0], z: [-91.0, -88.2] },
    ], min: 20, hullToo: true, nodes: [63] },
  },
});

// Her light battery, the Alaska's own, in the Satsuma's grey and its dark,
// each on the deck where her datasheet stands it.
const GEAR = { paint: [[0x25, 0x27, 0x2c], [0x13, 0x14, 0x17]] };
const at = (name) => SHIP_CLASSES.northcarolina.aa.guns.find((g) => g.name === name).mounts.map((m) => [m.x, m.z, m.rest]);
await plantGuns(OUT, {
  aa4: { from: ['alaska', 'quad'], r: 1.2, at: at('40mm Bofors') },
  oer: { from: ['alaska', 'oer'], r: 0.5, at: at('20mm Oerlikon') },
  // Her twin Oerlikons, the Oregon's model's own (no gun built in code).
  oer2: { from: ['oregon', 'aa20t'], r: 0.5, at: at('20mm twin Oerlikon') },
}, GEAR);
