// DONOTREDO: the Ajax is remade (Dec 2026 remake pass): her own model in the
// Satsuma's colours and look, the model's strays taken off, and checked (no
// holes, no misshapes, nothing extra; every mounting trains about its own
// seat). Leave her model and this file as they are.
//
// Cut the owner's model of the British light cruiser Ajax for the game (see
// build/kriss-hull.mjs): her hull, her bridge, her one trunked funnel, her
// masts and every fitting on her as one mesh in the Satsuma's paints; and
// every mounting of hers that trains -- her four twin 6 in turrets, her four
// twin 4 in HA, her two quadruple pom-poms, her quadruple 0.5 in machine gun,
// her twin and single Oerlikons and her two quadruple banks of 21 in tubes --
// cut free of her, each as the model drew it; and her four screws.
//
//   node build/prepare-ajax-hull.mjs
//
// Reads assets/models/hms_ajax-maximum-compressed.glb: "HMS Ajax" by kriss50
// (https://skfb.ly/ptKuX), under Creative Commons Attribution 4.0 -- credited
// on the game's Credits screen. Every mounting of hers is a node of its own
// in the model (the Oerlikons two to a node, one either side of her).
// Writes client/js/render/ajaxHull.data.js, which is committed.
import { prepare } from './kriss-hull.mjs';
import { SATSUMA_PAINTS, inSatsuma, rnPaint, BOOT } from './kriss-paints.mjs';
import { SHIP_CLASSES } from '../shared/ships.js';

const CLS = SHIP_CLASSES.ajax;
const ALL = [{ x: [-15, 15], y: [-8, 40], z: [-90, 90] }];
/** Rests, bow first and starboard (-X) first, as kriss-hull orders a kind's mountings. */
const order = (mounts) => [...mounts].sort((a, b) => (Math.abs(b.z - a.z) > 1 ? b.z - a.z : a.x - b.x));
const rests = (mounts) => order(mounts).map((m) => m.rest ?? m.angle);
const gun = (piece) => CLS.aa.guns.find((g) => g.piece === piece)?.mounts || [];

await prepare({
  // Each turns on the middle of its ring in her hull (the ring survey, build/turn-audit.html):
  // seated at the middle of its foot, a gunhouse that overhangs aft swung off its ring.
  pivots: {main: [[0.0, 53.14], null, null, null]},
  name: 'Ajax', script: 'build/prepare-ajax-hull.mjs',
  src: 'assets/models/hms_ajax-maximum-compressed.glb',
  out: 'client/js/render/ajaxHull.data.js',
  credit: '"HMS Ajax" by kriss50 (https://skfb.ly/ptKuX), CC BY 4.0',
  // 169 m over all, floated at her deep draught of 5.8 m.
  // The blast bags go up with the barrels (kriss-hull `bagsUp`).
  bagsUp: true, // every gun kind
  loa: 169, draught: 5.8, bow: '+z',
  paints: SATSUMA_PAINTS, deckPaints: ['wood'],
  paint: inSatsuma((f) => (f.up && !f.kind && f.cy > 2 && f.cy < 12 && f.ny > 0.97 ? 'wood' : rnPaint(f))),
  paintLines: [0, BOOT],
  deckFallback: 5, decimate: true, hullTris: 150000, mountTris: 8000, hullError: 0.004, amax: 2.0,
  // Her big plates cut small where they lie (kriss-hull's weldHalves): cut by
  // their points' numbers, a seam in the model's texture low on her quarter
  // opened a hairline crack along her side.
  weldHalves: true,
  floaters: {}, wireTubes: {}, innards: {},
  kinds: {
    // Her four twin 6 in, each its gunhouse and barrels a node of the model:
    // A on her forecastle and B superfiring over it, X superfiring over Y aft.
    main: { auto: { nodes: [94, 88, 90, 92], byNode: true, regions: ALL, size: [0, 20], minFaces: 20 },
      gun: { guns: 2, minLen: 2, tris: 4000, barrelTris: 1000, rests: rests(CLS.turrets),
        pivots: order(CLS.turrets).map((t) => [t.x, t.z]) } },
    // Her four twin 4 in Mk XIX HA, two a side abreast her funnel.
    sec: { auto: { nodes: [96, 98, 100, 102], byNode: true, regions: ALL, size: [0, 10], minFaces: 20 },
      gun: { guns: 2, minLen: 1.2, tris: 1600, barrelTris: 400, rests: rests(CLS.secondary.mounts) } },
    // Her two quadruple 2-pdr pom-poms on their bandstands by her mainmast.
    pompom: { auto: { nodes: [80, 82], byNode: true, regions: ALL, size: [0, 8], minFaces: 20 },
      gun: { whole: true, tris: 1500, rests: rests(gun('pompom')) } },
    // Her quadruple 0.5 in Vickers on the front of her bridge.
    mg: { auto: { nodes: [8], byNode: true, regions: ALL, size: [0, 5], minFaces: 10 },
      gun: { whole: true, tris: 800, rests: rests(gun('mg')) } },
    // Her four twin Oerlikons and her two singles, two to a node of the
    // model, one either side of her.
    oer2: { auto: { nodes: [84, 86], regions: ALL, size: [0, 4], minFaces: 10, gap: 0.3 },
      gun: { whole: true, tris: 600, rests: rests(gun('oer2')) } },
    oer: { auto: { nodes: [74], regions: ALL, size: [0, 4], minFaces: 10, gap: 0.3 },
      gun: { whole: true, tris: 500, rests: rests(gun('oer')) } },
    // Her two quadruple banks of 21 in tubes abreast her funnel, stowed fore
    // and aft with their muzzles astern.
    tubes: { auto: { nodes: [104, 106], byNode: true, regions: ALL, size: [0, 12], minFaces: 20 },
      gun: { tubes: 4, tris: 1500, rest: 'axis' } },
    // Her four screws.
    screw: { auto: { nodes: [186], regions: ALL, size: [0, 5], minFaces: 20, gap: 0.05 } },
  },
});
