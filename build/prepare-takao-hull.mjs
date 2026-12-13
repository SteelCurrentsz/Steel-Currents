// DONOTREDO: the Takao is remade (Dec 2026 remake pass): her own model in the
// Satsuma's colours and look, the model's game traces and strays taken off,
// and checked (no holes, no misshapes, nothing extra; every mounting trains
// about its own seat). Leave her model and this file as they are.
//
// IJN Takao and her sister Maya, off the owner's model of the Atago -- her
// sister Takao to the rivet: "Japanese Cruiser Atago" by kriss50
// (https://skfb.ly/ptQuP), under Creative Commons Attribution 4.0. Her hull,
// her castle of a bridge, her funnels, masts and catapults and every fitting
// on her are cut as one painted mesh, and every mounting of hers that trains
// -- her five twin 20.3 cm turrets, her four twin 12.7 cm, her twelve triple
// and thirty single 25 mm and her four quadruple tubes -- cut free of her,
// each as the model drew it, in the Satsuma's colours (see build/kriss-hull.mjs).
//
//   node build/prepare-takao-hull.mjs
//
// Writes client/js/render/takaoHull.data.js, which is committed. The Maya is
// the Takao with No.3 landed and more guns put on her (render/takao.js): she
// is drawn off the same data.
import { prepare } from './kriss-hull.mjs';
import { SATSUMA_PAINTS, inSatsuma, ijnPaint, BOOT } from './kriss-paints.mjs';
import { SHIP_CLASSES } from '../shared/ships.js';

const CLS = SHIP_CLASSES.takao;
const ALL = [{ x: [-14, 14], y: [-10, 45], z: [-106, 106] }];
/** Bow first, starboard (-X) first: the order kriss-hull finds a kind's mountings in. */
const order = (mounts) => [...mounts].sort((a, b) => (Math.abs(b.z - a.z) > 1 ? b.z - a.z : a.x - b.x));
const rests = (mounts) => order(mounts).map((m) => m.rest ?? m.angle);
const AA = CLS.aa.guns.flatMap((g) => g.mounts);

await prepare({
  // Each turns on the middle of its ring in her hull (the ring survey, build/turn-audit.html):
  // seated at the middle of its foot, a gunhouse that overhangs aft swung off its ring.
  pivots: {main: [[0.0, 60.2], [0.0, 51.77], [0.0, 43.3], [0.0, -49.36], [0.0, -57.93]]},
  name: 'Takao', script: 'build/prepare-takao-hull.mjs',
  src: 'assets/models/TakaonMaya-maximum-compressed.glb', out: 'client/js/render/takaoHull.data.js',
  credit: '"Japanese Cruiser Atago" by kriss50 (https://skfb.ly/ptQuP), CC BY 4.0',
  // 203.76 m over all, 6.3 m deep.
  // The blast bags go up with the barrels (kriss-hull `bagsUp`).
  bagsUp: true, // every gun kind
  loa: 203.76, draught: 6.3, bow: '+x',
  paints: SATSUMA_PAINTS, deckPaints: ['wood'], paintLines: [0, BOOT],
  paint: inSatsuma((f) => (f.up && !f.kind && f.cy > 2 && f.cy < 12.5 && f.ny > 0.97 ? 'deck' : ijnPaint({ ...f, up: false }))),
  // Thinned no further than a hundred and fifty thousand faces (fewer, and
  // her small fittings came out crumpled), her mountings no further than 8000.
  deckFallback: 6.0, decimate: true, hullTris: 150000, mountTris: 8000, hullError: 0.004, amax: 2.0,
  floaters: {}, wireTubes: {}, innards: {},
  // At the owner's asking: the model leaves passages open right through her
  // bridge, port to starboard, and sky showed through them. Closed on her
  // centreline.
  // Also: a slot through her at her funnel's front; a seam a hand deep along
  // both sides between her hull's top edge and the plating over it, where
  // her tubes lie; and her port side under her bridge, which the model
  // leaves open (her starboard side stands at 6.24 m there).
  plates: [
    { x: 0, y: [19.3, 21.0], z: [25.6, 26.9] }, { x: 0, y: [15.3, 17.8], z: [26.2, 27.8] },
    { x: 0, y: [6.9, 10.15], z: [5.5, 6.5] },
    { x: 9.28, y: [6.88, 7.14], z: [9.8, 19.2] }, { x: -9.28, y: [6.88, 7.14], z: [9.8, 19.2] },
    { x: 6.24, y: [4.7, 7.1], z: [26.3, 32.2], like: [-6.24, 6, 29] },
  ],
  // Her rigging a card of its own: a line a layer's eye looks past.
  wireCards: true,
  // Her stays come down to her quarterdeck, under the rigging pass's 6 m.
  rigging: { y: 5 },
  kinds: {
    // Her five turrets, each its gunhouse and its barrels: No.1 low on her
    // forecastle, No.2 superfiring over it, No.3 at the foot of her bridge
    // facing aft; No.4 superfiring over No.5 aft.
    main: { auto: { sets: [[957, 959], [951, 953, 955], [961, 963], [965, 967], [969, 971]], regions: ALL, size: [0, 30], minFaces: 20 },
      gun: { guns: 2, minLen: 2, tris: 5000, barrelTris: 1200, rests: [0, 0, Math.PI, Math.PI, Math.PI],
        // On her barbettes' centres: her gunhouses overhang them.
        pivots: [[0, 59.86], [0, 51.41], [0, 43.94], [0, -49], [0, -57.57]] } },
    // Her four 12.7 cm Type 89 twins on her shelter deck, each its shield and
    // its barrels, stowed on the beam.
    sec: { auto: { sets: [[1105, 1107], [1117, 1119], [1109, 1111], [1113, 1115]], regions: ALL, size: [0, 12], minFaces: 20 },
      gun: { guns: 2, minLen: 1.5, tris: 1600, barrelTris: 400 } },
    // Her twelve 25 mm triples, each on its own training base, and her thirty
    // singles, the guns off their pedestals (the pedestals stay with her).
    aa3: { auto: { sets: [[169, 171], [173, 175], [177, 179], [181, 183], [185, 187], [189, 191],
      [193, 195], [197, 199], [293, 315], [201, 203], [249, 271], [205, 227]], regions: ALL, size: [0, 6], minFaces: 20 },
      gun: { whole: true, tris: 700, error: 0.03, rests: rests(AA.filter((m) => m.guns === 3)) } },
    aa1: { auto: { sets: [359, 545, 403, 447, 491, 501, 505, 509, 569, 513, 517, 521, 525, 529, 537, 533,
      541, 573, 549, 553, 557, 561, 565, 577, 581, 585, 589, 593, 601, 597].map((n) => [n]), regions: ALL, size: [0, 4], minFaces: 8 },
      gun: { whole: true, tris: 300, error: 0.01, rests: rests(AA.filter((m) => m.guns === 1)) } },
    // Her four quadruple Type 92 tubes on her upper deck, two a side, inside
    // the openings in her side.
    tubes: { auto: { sets: [[1247], [1253], [1249], [1251]], regions: ALL, size: [0, 12], minFaces: 20 },
      // On their turntables' centres, as her arcs were surveyed about.
      gun: { tubes: 4, tris: 1500, rest: 'axis', mouth: 'fore', pivots: [[-6.96, 14.2], [6.96, 14.2], [-6.96, -2.3], [6.96, -2.3]] } },
    // Her four screws.
    screw: { auto: { sets: [[1005], [1011], [1007], [1009]], regions: ALL, size: [0, 6], minFaces: 20 } },
  },
});
