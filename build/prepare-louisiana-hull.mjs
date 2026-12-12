// DONOTREDO: the Louisiana is remade (Dec 2026 remake pass): her own model in the
// Satsuma's colours and look, the model's game traces and strays taken off,
// and checked (no holes, no misshapes, nothing extra; every mounting trains
// about its own seat). Leave her model and this file as they are.
//
// USS Louisiana off the owner's model of her -- "US Battleship Louisiana" by
// 全斗焕 (https://skfb.ly/o6Ant), under Creative Commons Attribution 4.0,
// credited on the game's Credits screen -- through build/kriss-hull.mjs: her
// hull, her superstructure, her funnels and her masts as one mesh in the
// Satsuma's colours, and every mounting of hers that trains cut free of her,
// each as the model drew it: her four twin 16-inch turrets, her ten 5-inch/54
// twins, her eighteen enclosed 3-inch/50 twins (her 76 mm) and her forty
// 20 mm Oerlikons; and her four screws.
//
// A World of Warships export: its pieces are named for what they are, and
// each kind of gun is found by its pieces' names. None of the model's own
// pictures is used: they were the game's.
//
//   npm i --no-save meshoptimizer@0.22 sharp     (see build/sculpt-source.mjs)
//   node build/prepare-louisiana-hull.mjs
import { prepare } from './kriss-hull.mjs';
import { SATSUMA_PAINTS, inSatsuma, usnCruiserPaint, BOOT } from './kriss-paints.mjs';

// The model's pieces that draw her turrets: the gunhouses, their 16-inch
// barrels, and the life rafts, net baskets and periscopes on them, which
// train with them.
const TURRET = [15, 16, 17, 19, 20];
const turret = (z0, z1) => ({ x: [-8, 8], y: [5, 16], z: [z0, z1], nodes: TURRET });
const named = (names, size, gun, extra = {}) => ({ auto: { regions: [{}], names, size, minFaces: 100, gap: 0.3, ...extra }, gun });

await prepare({
  // Each turns on the middle of its ring in her hull (the ring survey, build/turn-audit.html):
  // seated at the middle of its foot, a gunhouse that overhangs aft swung off its ring.
  pivots: {sec: [[-15.18, 30.76], [15.19, 30.76], [-10.41, 16.97], [10.44, 16.96], [-15.32, 3.17], [15.31, 3.17], [-10.16, -11.02], [10.16, -11.02], [-15.3, -24.2], [15.3, -24.2]]},
  name: 'Louisiana', script: 'build/prepare-louisiana-hull.mjs',
  src: 'assets/models/us_battleship_louisiana-maximum-compressed.glb',
  out: 'client/js/render/louisianaHull.data.js',
  credit: '"US Battleship Louisiana" by 全斗焕 (https://skfb.ly/o6Ant), CC BY 4.0',
  // The blast bags go up with the barrels (kriss-hull `bagsUp`).
  bagsUp: true, // every gun kind
  // The model brought up to 281 m over all, 10.9 m deep.
  loa: 281, draught: 10.9, bow: '+z', groupDepth: 2,
  paints: SATSUMA_PAINTS, deckPaints: ['wood'], paint: inSatsuma(usnCruiserPaint), paintLines: [0, BOOT],
  // Thinned no further than a hundred and fifty thousand faces (fewer, and
  // her small fittings came out crumpled), her mountings no further than 8000.
  deckFallback: 6, decimate: true, hullTris: 150000, mountTris: 8000, hullError: 0.004, amax: 2.0,
  // Whatever hangs clear of her goes.
  floaters: {},
  rigging: { y: 14 },
  // The gratings and nets drawn as single see-through sheets, which would
  // come out solid plates.
  drop: [/_alpha|floater_net_basket_grid/i],
  kinds: {
    // A and B forward, B superfiring; X superfiring over Y aft. A's and Y's
    // boxes first, so that what stands on their roofs is theirs and not the
    // superfiring turret's whose barrels lie over it.
    main: { boxes: [turret(63, 96), turret(41, 75), turret(-96, -59), turret(-70, -37)],
      // Each trains about the middle of its barbette's ring, not of its
      // gunhouse and the skirt hung off the back of it.
      gun: { guns: 2, minLen: 2, tris: 4500, error: 0.004, test: (p) => p.pz1 - p.pz0 > 5 && p.px1 - p.px0 < 2,
        pivots: [[-0.001, 73.487], [-0.001, 52.835], [-0.001, -69.997], [-0.001, -48.059]] } },
    sec: named('ags145_5in54', [3, 11], { guns: 2, minLen: 1.0, tris: 1400, error: 0.006 }),
    // The 3-inch twins are drawn in several pieces of the model each.
    dp: named('Chikugo-class_material|Material #476|3in50_twin_mark_33', [2, 7], { guns: 2, minLen: 0.8, tris: 1200, error: 0.006 }, { minFaces: 300 }),
    aa: named('20mm_oerlikon', [0.8, 3], { whole: true, tris: 600, error: 0.01 }, { gap: 0.2 }),
    screw: { auto: { regions: [{}], names: 'propeller', size: [2, 8], gap: 0.3 } },
  },
});
