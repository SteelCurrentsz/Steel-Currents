// DONOTREDO: the County is remade (Dec 2026 remake pass): her own model in the
// Satsuma's colours and look, the model's strays taken off, and checked (no
// holes, no misshapes, nothing extra; every mounting trains about its own
// seat). Leave her model and this file as they are.
//
// Cut the owner's model of the British heavy cruiser Sussex -- a County of the
// London group -- for the game (see build/kriss-hull.mjs): her hull, her
// bridge, her three funnels, her masts and every fitting on her as one mesh in
// the Satsuma's paints; and every mounting of hers that trains -- her four
// twin 8 in turrets, her four twin 4 in HA, her four octuple pom-poms, her two
// quadruple 0.5 in machine guns, her single Oerlikons and her two quadruple
// banks of 21 in tubes -- cut free of her, each as the model drew it; and her
// four screws.
//
//   node build/prepare-county-hull.mjs
//
// Reads assets/models/hms_sussex-maximum-compressed.glb: "HMS Sussex" by
// kriss50 (https://skfb.ly/ptKSI), under Creative Commons Attribution 4.0 --
// credited on the game's Credits screen. Her A, B and X turrets are one node
// of the model and Y another, their sighting hoods, roof rails and
// rangefinder ports three more; every 4 in twin and both banks of tubes a node
// of its own; her pom-poms, machine guns and Oerlikons two to a node.
// Writes client/js/render/countyHull.data.js, which is committed.
import { prepare } from './kriss-hull.mjs';
import { SATSUMA_PAINTS, inSatsuma, rnPaint, BOOT } from './kriss-paints.mjs';
import { SHIP_CLASSES } from '../shared/ships.js';

const CLS = SHIP_CLASSES.county;
const ALL = [{ x: [-15, 15], y: [-8, 45], z: [-100, 100] }];
/** Rests, bow first and starboard (-X) first, as kriss-hull orders a kind's mountings. */
const order = (mounts) => [...mounts].sort((a, b) => (Math.abs(b.z - a.z) > 1 ? b.z - a.z : a.x - b.x));
const rests = (mounts) => order(mounts).map((m) => m.rest ?? m.angle);
const gun = (piece) => CLS.aa.guns.find((g) => g.piece === piece).mounts;
// Her turrets' gunhouses, barrels, sighting hoods, roof rails and rangefinder ports.
const MAIN = [90, 92, 94, 96, 114];

await prepare({
  // Each turns on the middle of its ring in her hull (the ring survey, build/turn-audit.html):
  // seated at the middle of its foot, a gunhouse that overhangs swung off its ring.
  pivots: {main: [null, [0.0, 50.98], null, [0.0, -65.15]]},
  name: 'County', script: 'build/prepare-county-hull.mjs',
  src: 'assets/models/hms_sussex-maximum-compressed.glb',
  out: 'client/js/render/countyHull.data.js',
  credit: '"HMS Sussex" by kriss50 (https://skfb.ly/ptKSI), CC BY 4.0',
  // 192.9 m over all, floated at her deep draught of 6.2 m.
  // The blast bags go up with the barrels (kriss-hull `bagsUp`).
  bagsUp: true, // every gun kind
  loa: 192.9, draught: 6.2, bow: '+z',
  // The model stands 0.15 m to port of her centreline.
  shiftX: -0.15,
  // Her hull's six pieces (her screws, all four in one piece reaching as
  // far aft and as deep, are not).
  hull: [156, 158, 160, 162, 167, 169],
  paints: SATSUMA_PAINTS, deckPaints: ['wood'],
  paint: inSatsuma((f) => (f.up && !f.kind && f.cy > 2 && f.cy < 14 && f.ny > 0.97 ? 'wood' : rnPaint(f))),
  paintLines: [0, BOOT],
  deckFallback: 7, decimate: true, hullTris: 150000, mountTris: 8000, hullError: 0.004, amax: 2.0,
  // Her big plates cut small where they lie (kriss-hull's weldHalves).
  weldHalves: true,
  floaters: {}, wireTubes: {}, innards: {},
  kinds: {
    // Her four twin 8 in: A on her forecastle and B superfiring over it, X
    // superfiring over Y aft. (A piece is taken only if it lies wholly in one
    // box, and the first it lies in takes it: A's and Y's boxes end under the
    // barrels of the turret over each.)
    main: { boxes: [
      { x: [-6, 6], y: [8, 12.2], z: [56, 77], nodes: MAIN },
      { x: [-6, 6], y: [11.6, 15.5], z: [40, 62], nodes: MAIN },
      { x: [-6, 6], y: [11.6, 15.5], z: [-62, -40], nodes: MAIN },
      { x: [-6, 6], y: [8, 12.2], z: [-77, -56], nodes: MAIN },
    ], gun: { guns: 2, minLen: 2, tris: 4000, barrelTris: 1000, rests: rests(CLS.turrets),
      // Each barrel one long narrow part out of the gunhouse's face.
      test: (q) => q.px1 - q.px0 < 0.8 && q.pz1 - q.pz0 > 3.5 && q.py1 - q.py0 < 0.8,
      // The canvas blast bags are drawn as one piece with the gunhouse, out
      // ahead of its face to where the barrels begin (2.9 m on): they go up
      // with the barrels, or the barrels lift clear of them.
      bagR: 1.0,
      pivots: order(CLS.turrets).map((t) => [t.x, t.z]) } },
    // Her four twin 4 in Mk XIX HA, two a side abreast her funnels.
    sec: { auto: { nodes: [98, 100, 102, 104], byNode: true, regions: ALL, size: [0, 10], minFaces: 20 },
      gun: { guns: 2, minLen: 1.2, tris: 1600, barrelTris: 400, rests: rests(CLS.secondary.mounts) } },
    // Her four octuple pom-poms, two to a node: abreast her fore funnel and
    // abreast her mainmast.
    pompom: { auto: { nodes: [72, 74], regions: ALL, size: [0, 8], minFaces: 20, gap: 0.3 },
      gun: { whole: true, tris: 2500, rests: rests(gun('pompom')) } },
    // Her two quadruple 0.5 in Vickers on the wings of her bridge.
    mg: { auto: { nodes: [78], regions: ALL, size: [0, 5], minFaces: 10, gap: 0.3 },
      gun: { whole: true, tris: 800, rests: rests(gun('mg')) } },
    // Her two single Oerlikons abaft her mainmast.
    oer: { auto: { nodes: [82], regions: ALL, size: [0, 4], minFaces: 10, gap: 0.3 },
      gun: { whole: true, tris: 500, rests: rests(gun('oer')) } },
    // Her two quadruple banks of 21 in tubes, stowed with their muzzles astern.
    tubes: { auto: { nodes: [108, 110], byNode: true, regions: ALL, size: [0, 12], minFaces: 20 },
      gun: { tubes: 4, tris: 1500, rest: 'axis' } },
    // Her four screws.
    screw: { auto: { nodes: [173], regions: ALL, size: [0, 5], minFaces: 20, gap: 0.5 } },
  },
});
