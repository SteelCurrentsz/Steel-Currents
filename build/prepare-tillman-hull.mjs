// DONOTREDO: the Tillman is remade (Dec 2026 remake pass): her own model in the
// Satsuma's colours and look, the model's strays taken off, and checked (no
// holes, no misshapes, nothing extra; every mounting trains about its own
// seat). Leave her model and this file as they are.
//
// USS Tillman Modernized off the owner's model of the super battleship Rhode
// Island -- "US Super Battleship Rhodeisland" by 全斗焕 (https://skfb.ly/oHGQz),
// under Creative Commons Attribution 4.0, credited on the game's Credits
// screen -- through build/kriss-hull.mjs: her hull, her superstructure, her
// funnels, her masts and every fitting on her as one mesh in the Satsuma's
// colours, and every gun of hers cut free of her as the model drew it: her four
// 24-inch quadruple turrets, her ten 5-inch/54 twins, her twenty-one 40 mm
// Bofors quadruples, her twenty twin and twenty single Oerlikons; and her four
// screws. The model's two catapults are left off her: the game's own stand on
// her quarterdeck where they stood (seaplaneFits.js).
//
// Her pieces are named for what they are (HP_AGM_ a main turret, HP_AGS_ a
// 5-inch twin, HP_AGA_ an AA mounting, HP_AC_ a catapult), and her mountings
// are found by those names.
//
//   npm i --no-save meshoptimizer@0.22 sharp     (see build/sculpt-source.mjs)
//   node build/prepare-tillman-hull.mjs
import { prepare } from './kriss-hull.mjs';
import { loftBottom } from './loft-bottom.mjs';
import { SATSUMA_PAINTS, inSatsuma, usnCruiserPaint, BOOT } from './kriss-paints.mjs';

const OUT = 'client/js/render/tillmanHull.data.js';

const auto = (names, size, gap, gun, more) => ({ auto: { regions: [{}], names, size, minFaces: 20, gap, ...more }, gun });

await prepare({
  // Each turns on the middle of its own round base (the ring survey, build/turn-audit.html).
  pivots: { main: [[0, 77.59], [0, 55.55], [0, -50.92], [0, -74.28]] },
  name: 'Tillman', script: 'build/prepare-tillman-hull.mjs',
  src: 'assets/models/us_super_battleship_rhodeisland-maximum-compressed.glb',
  out: OUT,
  credit: '"US Super Battleship Rhodeisland" by 全斗焕 (https://skfb.ly/oHGQz), CC BY 4.0',
  // The blast bags go up with the barrels (kriss-hull `bagsUp`).
  bagsUp: true, // every gun kind
  // 300 m over all, floated twelve metres deep.
  loa: 300, draught: 12.1, bow: '+z',
  paints: SATSUMA_PAINTS, deckPaints: ['wood'], paint: inSatsuma(usnCruiserPaint), paintLines: [0, BOOT],
  // Thinned no further than a hundred and fifty thousand faces (fewer, and
  // her small fittings came out crumpled), her mountings no further than 8000.
  deckFallback: 5, decimate: true, hullTris: 150000, mountTris: 8000, hullError: 0.004, amax: 2.0,
  // The model's catapults, which the game's own stand in place of.
  drop: [/^HP_AC_/],
  // Whatever hangs clear of her goes.
  floaters: {},
  rigging: { y: 16 },
  // The model draws her hull in four sections, bow, two amidships and stern,
  // whose bottoms do not meet under her waterline: a step and a crack at
  // each join. Under water, forward of her skegs, she is plated again in one
  // skin lofted through them (build/loft-bottom.mjs).
  //
  // Her stern is a tunnel stern: twin skegs ±5 m out to her keel's depth,
  // and between them and her centreline keel tunnels up to 4 m deep, fairing
  // out over her quarter forward to z -74 (where her stern section meets the
  // after midbody). Started among them (at z -99.5, as at first), the skin
  // filled the tunnels and left their roofs open to her insides: a slot
  // across her bottom (the owner's shot of it). Now the skin starts abaft
  // that join, at z -82, read across as her stern stands there (`aftBlend`):
  // tunnels, skegs and both her sides as the model draws them, going over to
  // the lofted skin, both sides alike, by z -66. Forward, her two midbody
  // sections' sides (which step 0.4 m at z -1.7, and stand up to 0.6 m wider
  // one side than the other) and the bow's are faired over 9 stations; her
  // fine entry keeps its own lines over the last 12 m (`fineBow`).
  reshape: (model) => loftBottom(model, { hull: /^HP_(Bow|MidFront|MidBack|Stern)_/, aft: -92, aftBlend: 18, fair: 9, fineBow: 12 }),
  // Her plates are cut along her paint lines where their edges lie, and the
  // faces over her underwater body split where it is cut every 2 m (as the
  // Aki's), so no hairline is left along them. (Her hull under water is
  // thinned as before: pinned, as the Aki's is, it took the faces her masts'
  // lattices and poles were drawn in.)
  weldHalves: true,
  stationSeal: true,
  kinds: {
    // A on her forecastle, B superfiring over it; X superfiring over Y aft:
    // a piece of the model each (B's barrels reach out over A's roof).
    main: auto('^HP_AGM_', [10, 40], 1.0, { guns: 4, minLen: 4, tris: 8000, error: 0.004,
      rests: [0, 0, Math.PI, Math.PI], pivots: [[0, 76.834], [0, 54.79], [0, -50.161], [0, -73.544]] }, { byNode: true }),
    // Her ten 5-inch/54 twins, five a side.
    sec: auto('^HP_AGS_', [4, 14], 0.6, { guns: 2, minLen: 1.5, tris: 3000, error: 0.004, shared: true }),
    // Her 40 mm Bofors quadruples, the model drawing most of them in pairs,
    // one either side of her, in one piece. Each pair of barrels is drawn as
    // one run, and is cut as one gun (a muzzle between the two). The two on
    // her forecastle are drawn finer than the rest, but are the same gun:
    // every one is drawn as one of the plain ones, and her 5-inch and her
    // Oerlikons likewise each as one drawing of their kind.
    aa40: auto('^HP_AGA_(1(\\.\\d+)?|2)_', [2, 7], 0.6, { guns: 2, minLen: 1.0, tris: 6000, error: 0.002, template: 2, shared: true }),
    // Her Oerlikons: twins behind their shields along her decks, and singles
    // on her superstructure's galleries.
    // The twins' shields throw off the way a mounting is reckoned to face
    // from its own shape: each faces where the model points its barrels,
    // out over her bow on her forecastle, abeam by her bridge and out over
    // her quarters aft (in the order the build finds them, bow first).
    aa20t: auto('^HP_AGA_([6-9]|1\\d|2[0145]|5[4-9])_', [0.8, 4], 0.3, { whole: true, tris: 800, error: 0.004, shared: true,
      rests: [-1, 1, -1, 1, -1, 1, -1, 1, Math.PI / 2, -Math.PI / 2, Math.PI / 2, -Math.PI / 2, Math.PI / 2, -Math.PI / 2,
        -2.1, 2.1, -2.1, 2.1, -2.1, 2.1] }),
    aa20s: auto('^HP_AGA_(2[236789]|[34]\\d|5[0-3])_', [0.8, 4], 0.3, { whole: true, tris: 600, error: 0.004, shared: true }),
    // Her four screws.
    screw: auto('Propeller', [1, 9], 0.3),
  },
});
