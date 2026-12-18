// DONOTREDO: the Admiral Scheer is remade (Dec 2026 remake pass): her own model
// in the Satsuma's colours and look, the model's strays taken off, and checked
// (no holes, no misshapes, nothing extra; every mounting trains about its own
// seat). Leave her model and this file as they are.
//
// The Panzerschiff Admiral Scheer off the owner's model of her -- "The Third
// Reich Navy large cruiser ADM. SCHEER" by 全斗焕, under Creative Commons
// Attribution 4.0, credited on the game's Credits screen -- through build/kriss-hull.mjs: her
// hull, her tower, her funnel, her masts and every fitting on her as one mesh
// in the Satsuma's colours, and every gun of hers cut free of her as the model
// drew it: her two 28 cm triples, her eight 15 cm singles, her three 10.5 cm
// twins, her eight 3.7 cm twins (four of them on her turrets' roofs, which go
// round with them), her sixteen 2 cm quadruples, her six 2 cm singles and her
// two 4 cm singles; her two quadruple banks of tubes; and her two screws. The
// model's catapult is left off her: the game's own stands on its turntable
// where it stood (seaplaneFits.js).
//
// The model names its pieces for what they are (HP_GGM_ a main turret, HP_GGS_
// a 15 cm or a 10.5 cm, HP_GGA_ an AA mounting, HP_GGT_ a bank of tubes), but
// not uniquely, and her mountings are taken by the model's pieces themselves.
// It is drawn in four hull sections whose bottoms do not meet under water:
// she is plated again there in one skin (build/loft-bottom.mjs).
//
//   npm i --no-save meshoptimizer@0.22 sharp     (see build/sculpt-source.mjs)
//   node build/prepare-scheer-hull.mjs
import { prepare } from './kriss-hull.mjs';
import { loftBottom } from './loft-bottom.mjs';
import { SATSUMA_PAINTS, inSatsuma, kmPaint, BOOT } from './kriss-paints.mjs';

const OUT = 'client/js/render/scheerHull.data.js';

const auto = (nodes, size, gap, gun, more) => ({ auto: { regions: [{}], nodes, size, minFaces: 20, gap, byNode: true, ...more }, gun });
const PI = Math.PI;

await prepare({
  // Each turns on the middle of its ring in her hull (the ring survey, build/turn-audit.html):
  // seated at the middle of its foot, a gunhouse that overhangs aft swung off its ring.
  pivots: { main: [[0.01, 49.71], [0, -43.82]] },
  name: 'Admiral Scheer', script: 'build/prepare-scheer-hull.mjs',
  src: 'assets/models/the_third_reich_navy_large_cruiser_adm._scheer-maximum-compressed.glb',
  out: OUT,
  credit: '"The Third Reich Navy large cruiser ADM. SCHEER" by 全斗焕, CC BY 4.0',
  // The blast bags go up with the barrels (kriss-hull `bagsUp`).
  bagsUp: true, // every gun kind
  // 186 m over all, floated on the model's own waterline, where it paints her
  // grey topsides over her dark bottom.
  loa: 186, draught: 7.35, bow: '+z',
  paints: SATSUMA_PAINTS, deckPaints: ['wood'], paint: inSatsuma((f) => (f.up && !f.kind && f.cy > 2 && f.cy < 10 && f.ny > 0.97 ? 'wood' : kmPaint(f))), paintLines: [0, BOOT],
  deckFallback: 5, decimate: true, hullTris: 150000, mountTris: 8000, hullError: 0.004, amax: 2.0,
  // The model's catapult, which the game's own stands in place of.
  drop: [/^HP_GC_/],
  reshape: (model) => loftBottom(model, { hull: /^HP_(Bow|MidFront|MidBack|Stern)_/, aft: -66 }),
  floaters: {},
  rigging: { y: 14 },
  kinds: {
    // Anton forward and Bruno aft: each gunhouse with its barrels, and the
    // rangefinder across the back of its roof.
    main: auto([670, 667, 680, 683], [8, 30], 1.0, { guns: 3, minLen: 4, tris: 8000, error: 0.004, rests: [0, PI],
      pivots: [[0.064, 48.508], [0.033, -42.681]] }, { group: (n) => (/^HP_GGM_1_|002_CAC108BD/.test(n) ? 'A' : 'B') }),
    // Each mounting faces where her old build found it facing (its seats,
    // sights and platforms stand further out behind it than its muzzles do
    // ahead, which throws off reckoning it from its shape).
    // Her eight 15 cm singles in their shields, four a side.
    sec: auto([361, 364, 367, 370, 78, 84, 75, 81], [4, 12], 0.5, { guns: 1, minLen: 2, tris: 3000, error: 0.004, shared: true,
      rests: [-0.002, -0.002, -0.108, 0.104, -3.043, 3.041, 3.141, 3.140] }),
    // Her three 10.5 cm twins.
    heavy: auto([373, 376, 87], [4, 12], 0.5, { guns: 2, minLen: 1.5, tris: 3000, error: 0.004, shared: true }),
    // Her eight 3.7 cm twins: abreast her tower, on her after superstructure
    // and two on each turret's roof.
    twin: auto([661, 664, 343, 346, 63, 66, 674, 677], [1.5, 5], 0.3, { guns: 2, minLen: 0.5, tris: 2000, error: 0.003, shared: true,
      // Its barrels stowed at thirty degrees, run back through its cradle.
      test: (q) => q.px1 - q.px0 < 0.15 && Math.hypot(q.py1 - q.py0, q.pz1 - q.pz0) > 1.5, cuts: [0], face: 0,
      rests: [0.003, 0.003, -0.766, 0.805, -1.569, 1.573, -3.138, -3.138] }),
    // Her sixteen 2 cm quadruples in their tubs.
    quad: auto([715, 712, 722, 719, 729, 726, 736, 733, 699, 702, 696, 705, 693, 708, 687, 690], [1.5, 5], 0.3,
      { guns: 2, minLen: 0.3, tris: 2000, error: 0.003, shared: true,
        // Its four barrels stowed at forty-five degrees, two over two: what of
        // them stands clear over its cradle, narrow and out to either side.
        test: (q) => q.px1 - q.px0 < 0.12 && Math.abs(q.px0 + q.px1) / 2 > 0.25
          && Math.hypot(q.py1 - q.py0, q.pz1 - q.pz0) > 0.7 && Math.abs((q.py1 - q.py0) / (q.pz1 - q.pz0) - 1) < 0.35, face: 0,
        rests: [0.778, -0.793, 0.778, -0.793, 0.778, -0.793, 0.778, -0.793, 2.349, -2.364, 2.349, -2.364, 2.349, -2.364, 2.349, -2.364] }),
    // Her six 2 cm singles.
    single: auto([352, 349, 358, 355, 340, 327], [0.8, 4], 0.3, { guns: 1, minLen: 0.4, tris: 800, error: 0.003, shared: true,
      rests: [-1.712, 1.430, -0.876, 0.695, -1.712, 1.430] }),
    // Her two 4 cm singles on her quarterdeck.
    // No bag rules on the Bofors: they lifted its shield and body with the
    // barrel.
    bofors: auto([48, 51], [0.8, 4], 0.3, { guns: 1, minLen: 0.6, tris: 1000, error: 0.003, shared: true, bagsUp: false,
      rests: [3.098, 3.098] }),
    // Her two quadruple banks of tubes in their housings, stowed fore and aft,
    // their mouths aft.
    tubes: auto([37, 34], [3, 12], 0.3, { tubes: 4, tris: 2400, rest: 'axis', flipAxis: () => true }),
    // Her two screws.
    screw: auto([28, 31], [1, 7], 0.3),
  },
});
