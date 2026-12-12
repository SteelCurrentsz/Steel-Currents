// DONOTREDO: the Nagato is remade (Dec 2026 remake pass): her own model in the
// Satsuma's colours and look, the model's game traces and strays taken off,
// and checked (no holes, no misshapes, nothing extra; every mounting trains
// about its own seat). Leave her model and this file as they are.
//
// IJN Nagato off the owner's model of her -- "IJN Nagato (War Thunder)
// Spearhead" by KojfDiscord (https://sketchfab.com/3d-models/ijn-nagato-war-thunder-spearhead-72d62280a7da4e8c88f1d34431eb379e), under Creative Commons
// Attribution 4.0, credited on the game's Credits screen -- through
// build/kriss-hull.mjs: her hull, her pagoda, her single trunked funnel, her
// mainmast, her catapult and her boats as one painted mesh, and every gun of
// hers the model draws cut free of her, as she was armed in 1944 after her
// rebuilding: her four twin 41 cm, her eighteen 14 cm in their casemates --
// fourteen on her main deck, two pairs of them abaft her funnel, and three a
// side a deck higher under her pagoda -- her four twin 12.7 cm in their
// shields and her twenty-six 25 mm mountings.
//
//   npm i --no-save meshoptimizer@0.22 sharp     (see build/sculpt-source.mjs)
//   node build/prepare-nagato-hull.mjs
import { prepare } from './kriss-hull.mjs';
import { SATSUMA_PAINTS, inSatsuma, ijnBBPaint, BOOT } from './kriss-paints.mjs';

// (Round, half a metre through at least: the strips laid along them are no
// barrels, and read as barrels they lifted the bores' line off the barrels.)
const BARREL = (p) => p.pz1 - p.pz0 > 4 && p.px1 - p.px0 < 1.6 && p.py1 - p.py0 < 1.6 && p.px1 - p.px0 > 0.5 && p.py1 - p.py0 > 0.5;
const H = Math.PI / 2;
// The model's pieces that draw each kind of gun: a box takes only these.
// (101: the strips along the tops of the after turrets' barrels, left in
// her hull, level, as the barrels rose.)
const MAIN = [16, 17, 18, 101, 106];
const SEC = [15, 28, 80, 87, 88, 89];
const HA = [90, 91, 92];
const AA = [33, 34, 35, 36, 37, 38, 39, 40, 41, 99, 104];
/** A box round a mounting standing at (x, z), `r` metres each way, from y0 to y1. */
const at = (x, z, y0, y1, r = 1.3) => ({ x: [x - r, x + r], y: [y0, y1], z: [z - r, z + r] });
/** A casemate: its shield and its gun, run fore and aft over z0..z1 in her side at x. */
const cas = (x, z0, z1, y0, y1) => ({ x: [x - 1.4, x + 1.4], y: [y0 - 0.4, y1 + 0.4], z: [z0 - 0.3, z1 + 0.3] });
const side = (x) => Math.sign(x);

// Her 14 cm, port and starboard: the main-deck casemates, the two pairs abaft
// her funnel, and the three a side a deck higher under her pagoda.
const CASEMATES = [];
for (const s of [1, -1]) {
  for (const [x, z0, z1] of [[11.7, 30.84, 37.69], [12.1, 22.71, 29.53], [12.38, 14.67, 21.52], [12.6, 6.56, 13.41]]) CASEMATES.push(cas(s * x, z0, z1, 3.2, 5.84));
  CASEMATES.push(cas(s * 11.97, -19.9, -12.83, 3.2, 5.84), cas(s * 11.97, -26.84, -19.95, 3.2, 5.84));
  for (const [x, z0, z1] of [[8.58, 27.29, 34.19], [9.16, 18.53, 25.38], [9.7, 10.33, 17.18]]) CASEMATES.push(cas(s * x, z0, z1, 6.22, 8.87));
}
const CAS_RESTS = CASEMATES.map((b) => {
  const x = (b.x[0] + b.x[1]) / 2, z = (b.z[0] + b.z[1]) / 2;
  return side(x) * (z < 0 ? 2.68 : 0.52);
});

// Her 25 mm: where the model stands each mounting, [x, z, y0, y1].
const LIGHT = [
  [1.5, 46.57, 13.6, 15.1], [-1.5, 46.57, 13.6, 15.1],
  [6.58, 38.11, 9.1, 10.6], [-6.58, 36.91, 9.1, 10.6],
  [3.81, 35.91, 20.8, 22.3], [-3.78, 35.91, 20.8, 22.3],
  [4.94, 33.36, 13.6, 15.1], [-4.91, 33.36, 13.6, 15.1],
  [4.59, 31.11, 27.4, 28.9], [-4.6, 31.11, 27.4, 28.9],
  [4.94, 27.71, 21.3, 22.8], [-4.94, 27.75, 21.3, 22.8],
  [0, 22.46, 15.0, 16.5],
  [12.35, -0.25, 6.2, 7.7], [-12.35, -0.21, 6.2, 7.7],
  [5.06, -0.71, 14.9, 16.4], [-5.01, -0.69, 14.9, 16.4],
  [3.2, -3.06, 17.4, 18.9], [-3.2, -3.04, 17.4, 18.9],
  [12.14, -11.61, 6.1, 7.6], [-12.14, -11.57, 6.1, 7.6],
  [1.5, -46.76, 11.3, 12.8], [-1.5, -46.76, 11.3, 12.8],
  [2.25, -94.0, 4.5, 6.0], [-2.29, -94.0, 4.5, 6.0],
  [0, -101.11, 4.7, 6.2],
];

await prepare({
  name: 'Nagato', script: 'build/prepare-nagato-hull.mjs',
  src: 'assets/models/ijn_nagato_war_thunder_spearhead-maximum-compressed.glb',
  out: 'client/js/render/nagatoHull.data.js',
  credit: '"IJN Nagato" by KojfDiscord (https://sketchfab.com/3d-models/ijn-nagato-war-thunder-spearhead-72d62280a7da4e8c88f1d34431eb379e), CC BY 4.0',
  // The blast bags and the sleeves round the bores go up with the barrels
  // (kriss-hull `bagsUp`).
  bagsUp: true, // every gun kind
  // 224.94 m over all after her rebuilding of 1934-36, 9.49 m deep.
  loa: 224.94, draught: 9.49, bow: '+z',
  hull: [4, 47, 60, 85],
  paints: SATSUMA_PAINTS, deckPaints: ['wood'], paint: inSatsuma((f) => (f.up && f.cy > 2 && !f.kind ? 'wood' : ijnBBPaint(f))), paintLines: [0, BOOT],
  // Thinned no further than a hundred and fifty thousand faces (fewer, and
  // her small fittings came out crumpled), her mountings no further than 8000.
  deckFallback: 8.0, decimate: true, hullTris: 150000, mountTris: 8000, hullError: 0.004, amax: 2.0,
  // The flag the model flies goes (a flat sheet of 388 faces).
  removeFaces: [{ node: 11, x: [-0.2, 0.2], y: [12.8, 15.4], z: [-112.7, -108.9] }],
  floaters: {},
  wireTubes: {},
  // Her shell's node (47) carries her compartments' walls too, plates of a
  // few faces between her decks that slant out through her bow: they go.
  innards: { runs: [47], small: 8, below: 7 },
  rigging: { faces: 400 },
  wireCards: true,
  // Her railings, nets, aerials and ensign, which the model draws as cut-out
  // cards: kept with their pictures.
  cards: { nodes: [11, 25, 31, 93, 97, 107, 108, 109] },
  kinds: {
    // Her four twin 12.7 cm/40 Type 89, two a side: abreast her pagoda, and
    // abreast her mainmast a deck lower.
    ha: { nodes: HA, boxes: [
      { x: [5.8, 10.7], y: [11.0, 14.7], z: [21.1, 27.7] },
      { x: [-10.6, -5.8], y: [11.0, 14.7], z: [21.1, 27.7] },
      { x: [3.3, 9.8], y: [8.2, 11.9], z: [-18.9, -14.1] },
      { x: [-9.8, -3.3], y: [8.2, 11.9], z: [-18.9, -14.1] },
    ], gun: { whole: true, tris: 1600, error: 0.02, rests: [H, -H, H, -H] } },
    // Her twenty-six 25 mm Type 96: a pair on the roof of No.2 and of No.3,
    // the rest about her pagoda, her funnel, her mainmast and her quarterdeck.
    aa: { nodes: AA, boxes: LIGHT.map(([x, z, y0, y1]) => at(x, z, y0, y1)),
      gun: { whole: true, tris: 700, error: 0.03, rests: LIGHT.map(([x]) => (Math.abs(x) < 0.5 ? 0 : side(x) * H)) } },
    // Her eighteen 14 cm/50 3rd Year Type in their casemates, nine a side.
    sec: { nodes: SEC, boxes: CASEMATES, gun: { whole: true, tris: 900, error: 0.01, rests: CAS_RESTS } },
    // Her four twin 41 cm/45 3rd Year Type: No.1 on her forecastle and No.2
    // superfiring over it, and No.3 superfiring over No.4 aft. The lower of
    // each pair is taken first, so the upper keeps only what stands over it.
    main: { nodes: MAIN, boxes: [
      { x: [-7, 7], y: [6.8, 10.9], z: [54.0, 80.0] },
      { x: [-7, 7], y: [9.6, 16.0], z: [40.0, 66.0] },
      { x: [-7, 7], y: [4.8, 8.8], z: [-81.0, -55.0] },
      { x: [-7, 7], y: [8.0, 12.5], z: [-70.0, -40.0] },
    // Each trains about the middle of its barbette, measured off the model:
    // the foot of the gunhouse the model draws is up at its face, and a turret
    // turned about that swung its back across her deck.
    ], gun: { guns: 2, minLen: 5, tris: 5000, barrelTris: 1200, rests: [0, 0, Math.PI, Math.PI], test: BARREL,
      pivots: [[0, 62.7], [0, 48.3], [0, -62.9], [0, -50.3]],
      // Her four gunhouses are one drawing: each's face is No.1's. Read for
      // themselves, the superfiring pair's came out 1.5 and 3.3 m back, and
      // the sloped plates of their fronts went up with the guns as bags.
      faces: [4.79, 4.79, 4.78, 4.78] } },
  },
});
