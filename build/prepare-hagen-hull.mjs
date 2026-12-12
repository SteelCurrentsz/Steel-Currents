// DONOTREDO: the Hagen is remade (Dec 2026 remake pass): her own model in the
// Satsuma's colours and look, the model's strays and markings taken off, and
// checked (no holes, no misshapes, nothing extra; every mounting trains about
// its own seat). Leave her model and this file as they are.
//
// The O-class battlecruiser Hagen off the owner's model of her -- "The Third
// Reich Navy large cruiser HAGEN" by 全斗焕 (https://skfb.ly/oHuvB), under
// Creative Commons Attribution 4.0, credited on the game's Credits screen --
// through build/kriss-hull.mjs: her hull, her tower, her funnel, her masts,
// her rigging and every fitting on her as one mesh in the Satsuma's colours,
// and every gun of hers cut free of her as the model drew it: her three 30.5
// cm triples, her seven 12.8 cm twins, her six 5.5 cm twins, her eighteen 3
// cm twins and her four 2 cm quadruples; her two quadruple banks of tubes;
// and her three screws.
//
// The model is drawn two-thirds of her size and is brought up to her designed
// 256.4 m over all, floated on its own waterline (her keel 8.2 m under it).
// It names its pieces for what they are, and the emblem on her stern and the
// see-through grilles and nets it drew as flat sheets come off by name. It is drawn in four hull sections whose bottoms do not meet
// under water: she is plated again there in one skin (build/loft-bottom.mjs).
//
//   npm i --no-save meshoptimizer@0.22 sharp     (see build/sculpt-source.mjs)
//   node build/prepare-hagen-hull.mjs
import { prepare } from './kriss-hull.mjs';
import { loftBottom } from './loft-bottom.mjs';
import { SATSUMA_PAINTS, inSatsuma, kmPaint, BOOT } from './kriss-paints.mjs';

const OUT = 'client/js/render/hagenHull.data.js';

const auto = (names, size, gap, gun, more) => ({ auto: { regions: [{}], names, size, minFaces: 20, gap, byNode: true, ...more }, gun });
const PI = Math.PI;

await prepare({
  // Each turns on the middle of its ring in her hull (the ring survey, build/turn-audit.html):
  // seated at the middle of its foot, a gunhouse that overhangs aft swung off its ring.
  pivots: {main: [[0.0, 58.4], [0.0, 40.26], [0.0, -71.02]]},
  name: 'Hagen', script: 'build/prepare-hagen-hull.mjs',
  src: 'assets/models/O-ClassBattlecruiserHagen-maximum-compressed.glb',
  out: OUT,
  credit: '"The Third Reich Navy large cruiser HAGEN" by 全斗焕, CC BY 4.0',
  // The blast bags go up with the barrels (kriss-hull `bagsUp`).
  bagsUp: true, // every gun kind
  loa: 256.4, draught: 8.2, bow: '+z',
  paints: SATSUMA_PAINTS, deckPaints: ['wood'], paint: inSatsuma((f) => (f.up && !f.kind && f.cy > 2 && f.cy < 12 && f.ny > 0.97 ? 'wood' : kmPaint(f))), paintLines: [0, BOOT],
  deckFallback: 5, decimate: true, hullTris: 150000, mountTris: 8000, hullError: 0.004, amax: 2.0,
  // The eagle and wreath on her stern, which name another ship; and the
  // grilles, nets and radar mattress the model drew as flat sheets with a
  // see-through picture over them, which drawn solid are black slabs.
  drop: [/monogramm/, /grid_\d+_alpha|net_alpha/],
  reshape: (model) => loftBottom(model, { hull: /^GSC022_Siegfried_1945_(bow|midfront|midback|stern)_gsc022_siegfried_1945_272_/, aft: -90 }),
  // Her weather deck where the reading found none (under the overhang of her
  // superstructure, between her turrets) or took a hatch for it.
  deckRuns: [{ z: [4.5, 20.5], y: 6.35 }, { z: [-6.5, -2.5], y: 6.1 }, { z: [-13.5, -11.5], y: 6.0 },
    { z: [-27.5, -25.5], y: 6.0 }, { z: [-37.5, -32.5], y: 5.95 }, { z: [-66.5, -50.5], y: 6.05 }],
  floaters: {},
  rigging: { y: 16 },
  kinds: {
    // Anton on her forecastle, Bruno superfiring over him with a rangefinder
    // across his back, and Caesar on her quarterdeck facing aft.
    main: auto('^ggm0(79|80)_305mm', [8, 30], 1.0, { guns: 3, minLen: 6, tris: 8000, error: 0.004, rests: [0, 0, PI],
      pivots: [[0, 57.357], [0.004, 39.215], [-0.004, -69.976]] }),
    // Her seven 12.8 cm twin turrets.
    sec: auto('^HP_GGM_', [4, 14], 0.5, { guns: 2, minLen: 2, tris: 4000, error: 0.004, shared: true }),
    // Her six 5.5 cm Gerät 58 twins in their shields.
    dp: auto('^gga044_55mm', [3, 8], 0.4, { guns: 2, minLen: 1.2, tris: 3000, error: 0.004, shared: true }),
    // Her eighteen 3 cm Flak 38 twins.
    aa: auto('^gga108_30mm', [1.5, 5], 0.3, { guns: 2, minLen: 0.6, tris: 2000, error: 0.003, shared: true,
      // Each stowed trained out on her bow or quarter.
      // Its barrels stowed raised forty-five degrees, one either side of
      // its cradle: what is narrow, out to one side and climbs as it runs.
      test: (q) => q.px1 - q.px0 < 0.35 && Math.abs(q.px0 + q.px1) / 2 > 0.2 && q.py1 - q.py0 > 0.8
        && q.pz1 - q.pz0 > 0.45 && q.pz1 > 0.8, cuts: [0], face: 0,
      rests: [-0.785, 0.785, -0.785, 0.785, -0.785, 0.785, -0.785, 0.785, -0.785, 0.785, -0.785, 0.785, -0.785, 0.785, -2.356, 2.356, -2.356, 2.356] }),
    // Her four 2 cm Flakvierling: two open mountings up her tower, and two
    // behind their shields on her quarterdeck.
    quad: auto('^gga008_20mm', [1.5, 5], 0.3, { guns: 2, minLen: 0.3, tris: 2000, error: 0.003, shared: true }),
    quadA: auto('^gga042_20mm', [1.5, 5], 0.3, { guns: 2, minLen: 0.3, tris: 2400, error: 0.003, shared: true,
      // Stowed trained out on either beam, a little abaft it, its four barrels
      // raised forty-five degrees in two pairs over its shield.
      test: (q) => q.px1 - q.px0 < 0.15 && q.py1 - q.py0 > 0.5 && q.pz1 - q.pz0 > 0.5 && q.pz1 > 1.0, cuts: [-0.05], face: 0.4, pitch: Math.PI / 4,
      rests: [-3.037, 3.037] }),
    // Her two quadruple banks of tubes, one a side amidships.
    tubes: auto('^ggt014_533mm', [3, 12], 0.3, { tubes: 4, tris: 2400, rest: 'axis' }),
    // Her three screws.
    screw: auto('propeller', [1, 7], 0.3),
  },
});
