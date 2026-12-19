// DONOTREDO: the Oregon is remade (Dec 2026 remake pass): her own model in the
// Satsuma's colours and look, the model's game traces and strays taken off,
// and checked (no holes, no misshapes, nothing extra; every mounting trains
// about its own seat). Leave her model and this file as they are.
//
// USS Oregon off the owner's model of her -- "US Super Battleship Oregon" by
// 全斗焕 (https://skfb.ly/oHGQC), under Creative Commons Attribution 4.0,
// credited on the game's Credits screen -- through build/kriss-hull.mjs: her
// hull, her superstructure, her funnels and her masts as one mesh in the
// Satsuma's colours, and every mounting of hers that trains cut free of her,
// each as the model drew it: her five twin 18-inch turrets, her eight
// 5-inch/54 twins, her ten 40 mm Bofors quadruples and her 20 mm Oerlikons,
// twins and singles; and her four screws.
//
// A Sketchfab export with every piece named for what it is (HP_AGM_ a main
// turret, HP_AGS_ a 5-inch twin, HP_AGA_ an AA mounting); each kind of gun is
// found by its pieces' names. None of the model's own pictures is used.
//
//   npm i --no-save meshoptimizer@0.22 sharp     (see build/sculpt-source.mjs)
//   node build/prepare-oregon-hull.mjs
import { prepare } from './kriss-hull.mjs';
import { loftBottom } from './loft-bottom.mjs';
import { SATSUMA_PAINTS, inSatsuma, usnCruiserPaint, BOOT } from './kriss-paints.mjs';

const named = (names, size, gun, extra = {}) => ({ auto: { regions: [{}], names, size, minFaces: 100, gap: 0.3, ...extra }, gun });

await prepare({
  name: 'Oregon', script: 'build/prepare-oregon-hull.mjs',
  src: 'assets/models/us_super_battleship_oregon-maximum-compressed.glb',
  out: 'client/js/render/oregonHull.data.js',
  credit: '"US Super Battleship Oregon" by 全斗焕 (https://skfb.ly/oHGQC), CC BY 4.0',
  // The blast bags and the sleeves round the bores go up with the barrels
  // (kriss-hull `bagsUp`).
  bagsUp: true, // every gun kind
  // The model brought up to 300 m over all, 10.5 m deep.
  loa: 300, draught: 10.5, bow: '+z', groupDepth: 2,
  paints: SATSUMA_PAINTS, deckPaints: ['wood'], paint: inSatsuma(usnCruiserPaint), paintLines: [0, BOOT],
  // Thinned no further than a hundred and fifty thousand faces (fewer, and
  // her small fittings came out crumpled), her mountings no further than 8000.
  deckFallback: 6, decimate: true, hullTris: 150000, mountTris: 8000, hullError: 0.004, amax: 2.0,
  // Whatever hangs clear of her goes.
  floaters: {},
  rigging: { y: 14 },
  // Her bottom (Dec 2026, the owner's iPad shots of the Tillman's, drawn by
  // the same hand). The model draws her hull in four sections, stern, two
  // amidships (both named MidFront) and bow, whose bottoms do not meet under
  // her waterline: her stern section stops at z -69.5 on a step across her
  // tunnels (her stern's twin skegs ±5 m out and the tunnels between them
  // and her keel), her two midbody sections step 0.8 m in breadth at z 1.7
  // and stand 0.7 m wider to port than to starboard, and the bow's sides
  // step in again at z 67. Under her waterline, from abaft the skegs' forward
  // ends to her stem, she is plated again in one skin lofted through her own
  // sections (build/loft-bottom.mjs), both sides alike, the steps faired out
  // over 9 stations; at z -92 the skin is her stern as the model draws it
  // there, tunnels and all, and goes over to the lofted skin by z -74
  // (`aftBlend`); her fine entry keeps its own lines over the last 12 m.
  reshape: (model) => loftBottom(model, { hull: /^HP_(Bow|MidFront|MidBack|Stern)_/, aft: -92, aftBlend: 18, fair: 9, fineBow: 12 }),
  // Her plates are cut along her paint lines where their edges lie, and the
  // faces over her underwater body split where it is cut every 2 m (as the
  // Aki's), so no hairline is left along them. (Her hull under water is
  // thinned as before: pinned, as the Aki's is, it took the faces her masts'
  // lattices and poles were drawn in.)
  weldHalves: true,
  stationSeal: true,
  kinds: {
    // Her five twin 18-inch turrets, each a piece of the model to itself.
    // Each trains about the middle of its barbette's ring, not of its
    // gunhouse and the skirt hung off the back of it.
    main: named('^HP_AGM_', [10, 40], { guns: 2, minLen: 2, tris: 4500, error: 0.004, test: (p) => p.pz1 - p.pz0 > 5 && p.px1 - p.px0 < 2,
      pivots: [[0.032, 80.045], [0.032, 58.491], [0.032, -39.575], [0.032, -68.398], [0.032, -85.482]] }, { byNode: true }),
    sec: named('^HP_AGS_', [3, 12], { guns: 2, minLen: 1.0, tris: 1400, error: 0.006 }, { byNode: true }),
    // Her Bofors quadruples, drawn in pairs, one either side, in one piece;
    // they train whole, their barrels cocked up as the model draws them.
    aa40: named('^HP_AGA_(1(\\.\\d+)?|2)_', [2, 7], { whole: true, tris: 1200, error: 0.006 }, { gap: 0.6, minFaces: 400 }),
    // Her Oerlikon twins behind their shields, and her singles.
    aa20t: named('^HP_AGA_([6-9]|1[0-3]|1[89]|2[0145])(\\.\\d+)?_', [1, 3.5], { whole: true, tris: 600, error: 0.01 }, { minFaces: 300 }),
    aa20s: named('^HP_AGA_(2[2367]|4[2-9])(\\.\\d+)?_', [0.8, 3], { whole: true, tris: 600, error: 0.01 }, { gap: 0.05, minFaces: 200 }),
    screw: { auto: { regions: [{}], names: 'Propeller', size: [2, 8], gap: 0.3 } },
  },
});
