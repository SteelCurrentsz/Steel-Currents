// DONOTREDO: the Mutsu is remade (Dec 2026 remake pass): her own model in the
// Satsuma's colours and look, the model's game traces and strays taken off,
// and checked (no holes, no misshapes, nothing extra; every mounting trains
// about its own seat). Leave her model and this file as they are.
//
// IJN Mutsu off the owner's model of her -- "Japanese Battleship Mutsu" by
// kriss50 (https://skfb.ly/ptQvY), under Creative Commons Attribution 4.0,
// credited on the game's Credits screen -- through build/kriss-hull.mjs: her
// hull, her tripod and its pagoda of a bridge, her two funnels (the fore one
// trunked back), her mainmast and her boats as one painted mesh in the
// Satsuma's colours, and every gun of hers the model draws cut free of her,
// as she was in the early 1930s before her rebuilding: her four twin 41 cm,
// her twenty 14 cm in their casemates, her four twin 12.7 cm and her two twin
// 40 mm; and her four screws.
//
//   npm i --no-save meshoptimizer@0.22 sharp     (see build/sculpt-source.mjs)
//   node build/prepare-mutsu-hull.mjs
import { prepare } from './kriss-hull.mjs';
import { loftBottom } from './loft-bottom.mjs';
import { SATSUMA_PAINTS, inSatsuma, ijnBBPaint, BOOT } from './kriss-paints.mjs';
import { SHIP_CLASSES } from '../shared/ships.js';

const CLS = SHIP_CLASSES.mutsu;
const ALL = [{ x: [-20, 20], y: [-12, 40], z: [-112, 112] }];
/** Rests, bow first and starboard (-X) first, as kriss-hull orders a kind's mountings. */
const order = (mounts) => [...mounts].sort((a, b) => (Math.abs(b.z - a.z) > 1 ? b.z - a.z : a.x - b.x));
const rests = (mounts) => order(mounts).map((m) => m.rest ?? m.angle);
const CAS = CLS.secondary.mounts;
const HA = CLS.aa.guns.find((g) => g.piece === 'sec').mounts;
const AA2 = CLS.aa.guns.find((g) => g.piece === 'aa2').mounts;

await prepare({
  // Each turns on the middle of its ring in her hull (the ring survey, build/turn-audit.html):
  // seated at the middle of its foot, a gunhouse that overhangs aft swung off its ring.
  pivots: {main: [[0.0, 57.58], [0.0, 43.52], [0.0, -53.63], [0.0, -68.32]]},
  name: 'Mutsu', script: 'build/prepare-mutsu-hull.mjs',
  src: 'assets/models/japanese_battleship_mutsu-maximum-compressed.glb',
  out: 'client/js/render/mutsuHull.data.js',
  credit: '"Japanese Battleship Mutsu" by kriss50 (https://skfb.ly/ptQvY), CC BY 4.0',
  // The blast bags and the sleeves round the bores go up with the barrels
  // (kriss-hull `bagsUp`).
  bagsUp: true, // every gun kind
  // 215.8 m over all as she was completed, 9.1 m deep.
  loa: 215.8, draught: 9.1, bow: '+z',
  paints: SATSUMA_PAINTS, deckPaints: ['wood'], paint: inSatsuma((f) => (f.up && f.cy > 4.5 && !f.kind ? 'wood' : ijnBBPaint(f))), paintLines: [0, BOOT],
  // Thinned no further than a hundred and fifty thousand faces (fewer, and
  // her small fittings came out crumpled), her mountings no further than 8000.
  deckRuns: [{ z: [-49, 46], y: 6.5 }],
  deckFallback: 7.0, decimate: true, hullTris: 150000, mountTris: 8000, hullError: 0.004, amax: 2.0,
  // Her hull is drawn in sections (nodes 228-236) whose bottoms don't meet:
  // light showed through the cracks between them along her bilges. Under
  // water she is plated again in one skin lofted through them
  // (build/loft-bottom.mjs), from forward of her skegs.
  reshape: (model) => loftBottom(model, { hull: [228, 230, 232, 234, 236], aft: -90 }),
  floaters: {},
  wireTubes: {},
  innards: {},
  kinds: {
    // Her four twin 41 cm/45 3rd Year Type, each its gunhouse and barrels a
    // piece of the model: No.1 on her forecastle and No.2 superfiring over
    // it, No.3 superfiring over No.4 aft.
    main: { auto: { nodes: [144, 138, 140, 142], byNode: true, regions: ALL, size: [0, 30], minFaces: 20 },
      // Each barrel and its breech one part, fourteen metres out of the gunhouse.
      gun: { guns: 2, minLen: 2, tris: 5000, barrelTris: 1200, rests: [0, 0, Math.PI, Math.PI],
        test: (p) => p.pz1 - p.pz0 > 8 && p.px1 - p.px0 < 2.2 && p.py1 - p.py0 < 2.5 } },
    // Her four twin 12.7 cm Type 89, two a side abreast her fore funnel and
    // her mainmast, each its shield and its barrels.
    sec: { auto: { nodes: [146, 148, 150, 152], byNode: true, regions: ALL, size: [0, 12], minFaces: 20 },
      gun: { guns: 2, minLen: 1.5, tris: 1600, barrelTris: 400, rests: rests(HA) } },
    // Her two twin 40 mm, on platforms either side of her fore funnel.
    aa2: { auto: { nodes: [132, 134], byNode: true, regions: ALL, size: [0, 6], minFaces: 20 },
      gun: { whole: true, tris: 700, error: 0.03, rests: rests(AA2) } },
    // Her twenty 14 cm/50 3rd Year Type, ten a side: seven in her hull's side
    // on her main deck and three a deck higher forward, all drawn in two
    // pieces of the model; each gun the parts of them in its casemate.
    cas: { nodes: [154, 156], boxes: order(CAS).map((m) => ({ x: m.x > 0 ? [m.x - 1.8, m.x + 7] : [m.x - 7, m.x + 1.8], y: [m.my - 1.6, m.my + 1.4], z: [m.z - 2.2, m.z + 2.2] })),
      gun: { whole: true, tris: 900, error: 0.01, rests: rests(CAS) } },
    // Her four screws.
    screw: { auto: { nodes: [100], regions: ALL, size: [0, 6], minFaces: 20, gap: 0.05 } },
  },
});
