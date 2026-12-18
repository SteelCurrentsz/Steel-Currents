// DONOTREDO: the Hornet is remade (Dec 2026 remake pass): her own model in the
// Satsuma's colours and look, the model's game traces and strays taken off,
// and checked (no holes, no misshapes, nothing extra; every mounting trains
// about its own seat). Leave her model and this file as they are.
//
// USS Hornet (CV-8) off the owner's model of her -- "U.S. Navy Aircraft
// Carrier USS Hornet(CV-8)" by 全斗焕, under Creative Commons Attribution 4.0,
// credited on the game's Credits screen -- through build/kriss-hull.mjs: her
// hull, her island, her galleries and her sponsons as one mesh in the
// Satsuma's colours; her flight deck taken up and its outline kept, for
// hornet.js to lay her runway over with her three lifts cut through it; and
// her guns and screws cut free of her, each as the model drew it: her eight
// 5"/38 singles in the sponsons at the corners of her flight deck, her 40 mm
// twins and quads and her Oerlikons along her galleries.
//
// The model ranges the B-25s of the Doolittle raid on her flight deck aft:
// they come off her here (build/b25-source.mjs makes the aeroplane out of one
// of them, and hornet.js ranges its own). Its see-through nets and grids come
// off too, and a model's skeleton, stray wires and floating bits as on every
// remade ship.
//
//   npm i --no-save meshoptimizer@0.22 sharp     (see build/sculpt-source.mjs)
//   node build/prepare-hornet-hull.mjs
import { prepare } from './kriss-hull.mjs';
import { SATSUMA_PAINTS, inSatsuma, usnPaint, BOOT } from './kriss-paints.mjs';

/** Every mounting of a kind the model draws as one piece for them all, found by where it stands. */
const auto = (names, size, gap, gun, more) => ({ auto: { regions: [{}], names, size, minFaces: 20, gap, ...more }, gun });

const BOFORS = (q) => q.px1 - q.px0 < 0.3 && q.py1 - q.py0 > 1.0 && q.pz1 - q.pz0 > 1.5;

await prepare({
  name: 'Hornet', script: 'build/prepare-hornet-hull.mjs',
  src: 'assets/models/u.s._navy_aircraft_carrier_uss_hornetcv-8-maximum-compressed.glb',
  out: 'client/js/render/hornetHull.data.js',
  credit: '"U.S. Navy Aircraft Carrier USS Hornet(CV-8)" by 全斗焕, CC BY 4.0',
  // 251.4 m over all; the model floats her 8.7 m deep, her waterline at y = 0.
  loa: 251.4, draught: 8.7, bow: '+z', groupDepth: 2,
  // The B-25s on her deck, and the see-through nets and grids.
  drop: [/B-25J|Material #10105|_alpha_/],
  // Her flight deck is hornet.js's own; the decks left of the model are
  // steel, in the Satsuma's grey.
  paints: SATSUMA_PAINTS, deckPaints: ['wood'], paint: inSatsuma(usnPaint, { deck: () => false }), paintLines: [0, BOOT],
  deckFallback: 12,
  decimate: true, hullTris: 150000, mountTris: 8000, hullError: 0.0008, amax: 2.0,
  // Her quad aft of her island and the platform at its after end stand
  // on what was her flight deck under her island, taken up with it.
  floaters: { keep: [{ x: [-16, -11.5], y: [15, 19], z: [43, 48.5] }, { x: [-13.5, -10.5], y: [15, 18.6], z: [-20, -17] }] },
  innards: {}, wireTubes: {},
  // Her shell welded where two plates meet on points of their own: rays got
  // in through hairline cracks along her bottom and flare (18 Dec 2026).
  weldHalves: true, cutAll: true,
  // Her bottom plating (node 46) and her side (45) meet along y -1.9 on
  // points of their own, a slit up to 0.15 m wide in places (18 Dec 2026).
  seams: { y: [-3, 1] },
  rigging: { y: 20 },
  // The model's middle is 1.23 m off her hull's.
  shiftX: 1.23,
  // Her island to starboard, at her deck edge.
  carrier: { minY: 12, island: { x0: -23, x1: -7.2, z0: -29, z1: 53, face: -8.8 } },
  kinds: {
    // Her eight 5"/38 singles, two to a sponson at the corners of her flight deck.
    dp: auto('ags022_5in38_mk24', [3, 9], 0.3, { guns: 1, minLen: 2.5, tris: 1400, barrelTris: 200 }),
    // Her 40 mm twins and quads, and her Oerlikons.
    // Their barrels stand raised: the long thin parts that climb.
    aa: auto('aga002_40mm_bofors_mk1', [2, 7], 0.4, { guns: 2, minLen: 0.5, tris: 1000, error: 0.02, test: BOFORS }),
    aa2: auto('aga056_40mm_bofors', [2, 7], 0.4, { guns: 4, minLen: 0.5, tris: 1400, error: 0.02, test: BOFORS }),
    lt: auto('aga003_20mm_oerlikon', [0.4, 3.2], 0.3, { whole: true, tris: 300, error: 0.05 }),
    // Her four screws.
    screw: auto('cm001_propeller', [1, 7], 0.3),
  },
});
