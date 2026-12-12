// DONOTREDO: the Leviathan is remade (Dec 2026 remake pass): her own model in
// the Satsuma's colours and look, the model's game traces and strays taken
// off, and checked. Leave this script as it is.
//
// The owner's model of the British super heavy cruiser Leviathan, cut by
// kriss-hull (build/kriss-hull.mjs) in the Satsuma's paints: her hull, every
// fitting on her, and every gun of hers that trains -- her four 8 in
// quadruple turrets, her six 6 in dual-purpose twins and her eight 76 mm
// singles -- cut free of her, each as the model drew it, barrels on cradles
// that elevate; her two banks of tubes and her four screws.
//
//   node build/prepare-leviathan-hull.mjs
//
// Reads assets/models/british_super_heavy_cruiser_leviathan-maximum-
// compressed.glb: "British Super Heavy Cruiser Leviathan" by 全斗焕, under
// Creative Commons Attribution 4.0 -- credited on the game's Credits screen.
// A World of Warships export of the whole ship, its pieces named as the
// game's; its bow along +Z. Brought up to 210 m over all, floated at 7.3 m.
//
// Writes client/js/render/leviathanHull.data.js, which is committed.
import { prepare } from './kriss-hull.mjs';
import { SATSUMA_PAINTS, inSatsuma, rnPaint, BOOT } from './kriss-paints.mjs';
import { SHIP_CLASSES } from '../shared/ships.js';

const PI = Math.PI;
const CLS = SHIP_CLASSES.leviathan;
/** Bow first, starboard (-X) first: the order kriss-hull finds a kind's mountings in. */
const order = (mounts) => [...mounts].sort((a, b) => (Math.abs(b.z - a.z) > 1 ? b.z - a.z : a.x - b.x));
const rests = (mounts) => order(mounts).map((m) => m.rest ?? m.angle);
const auto = (names, size, gap, gun, more) => ({ auto: { regions: [{}], names, size, minFaces: 20, gap, ...more }, gun });

await prepare({
  // Each turns on the middle of its ring in her hull (the ring survey, build/turn-audit.html):
  // seated at the middle of its foot, a gunhouse that overhangs aft swung off its ring.
  pivots: {main: [[0.0, 63.3], [0.0, 50.34], [0.0, -47.17], [0.0, -59.95]], dp: [[-7.47, 29.67], [7.47, 29.67], [-7.12, 23.01], [7.12, 23.01], [-9.82, -5.95], [9.82, -5.95], [-9.81, -13.61], [9.82, -13.61]]},
  name: 'Leviathan', script: 'build/prepare-leviathan-hull.mjs',
  src: 'assets/models/british_super_heavy_cruiser_leviathan-maximum-compressed.glb',
  out: 'client/js/render/leviathanHull.data.js',
  credit: '"British Super Heavy Cruiser Leviathan" by 全斗焕, CC BY 4.0',
  loa: 210, draught: 7.3, bow: '+z',
  paints: SATSUMA_PAINTS, deckPaints: ['wood'],
  paint: inSatsuma((f) => (f.up && !f.kind && f.cy > 2 && f.cy < 14 && f.ny > 0.97 ? 'wood' : rnPaint(f))),
  paintLines: [0, BOOT],
  deckFallback: 6, decimate: true, hullTris: 150000, mountTris: 8000, hullError: 0.004, amax: 2.0,
  weldHalves: true, bagsUp: true,
  // The grilles, nets and radar mattresses the model drew as flat sheets with
  // a see-through picture over them: drawn solid they are black slabs.
  drop: [/grid_\d+_alpha|net_alpha/],
  // What the model draws a hand clear of her foremast's top: her radar.
  floaters: { keep: [{ x: [-2.5, 2.5], y: [37, 40], z: [23, 28] }] }, wireTubes: {}, innards: {}, wireCards: true,
  rigging: { y: 14 },
  kinds: {
    // A on her forecastle, B superfiring over it, X superfiring over Y aft.
    main: auto('^bgm134_9_2in', [8, 30], 1.0, { guns: 4, minLen: 5, tris: 8000, barrelTris: 2000, error: 0.004,
      rests: [0, 0, PI, PI], pivots: CLS.turrets.map((t) => [t.x, t.z]) }, { byNode: true }),
    // Her six 6 in twins.
    sec: auto('^bgm130_127mm', [4, 16], 0.5, { guns: 2, minLen: 2, tris: 4000, barrelTris: 800, error: 0.004,
      rests: rests(CLS.secondary.mounts), pivots: order(CLS.secondary.mounts).map((m) => [m.x, m.z]) }, { byNode: true }),
    // Her eight 76 mm singles.
    dp: auto('^bga140_3in', [1.5, 8], 0.3, { guns: 1, minLen: 1.2, tris: 2400, barrelTris: 300, error: 0.003,
      rests: rests(CLS.aa.guns[0].mounts), pivots: order(CLS.aa.guns[0].mounts).map((m) => [m.x, m.z]) }, { byNode: true }),
    // Her two quadruple banks of tubes, one a side abaft her after funnel.
    tubes: auto('^bgt05[01]_21in', [3, 12], 0.3, { tubes: 4, tris: 2400, rest: 'axis' }, { byNode: true }),
    // Her four screws.
    screw: auto('^cm0(01|32)_', [1, 8], 0.3),
  },
});
