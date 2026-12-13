// DONOTREDO: the Fuso is remade (Dec 2026 remake pass) off this script, in
// the Satsuma's colours and look, and checked. Leave it as it is.
//
// IJN Fuso as she was in 1944, off KojfDiscord's "IJN Fuso" (CC BY 4.0,
// credited on the Credits screen). The game's flag at her stern and the
// model's catapult girder are taken off her (her catapult is seaplaneFits.js's,
// on the turntable the model's stood on); her aerials are drawn as wires.
import { prepare } from './kriss-hull.mjs';
import { SATSUMA_PAINTS, inSatsuma, ijnBBPaint, BOOT } from './kriss-paints.mjs';

const paint = inSatsuma((f) => (f.up && f.cy > 2 && !f.kind ? 'wood' : ijnBBPaint(f)));
const H = Math.PI / 2;
const MAIN = [23, 24, 25, 26, 27, 28, 29, 30, 63];
const SEC = [40, 51, 52, 57, 58];
const HA = [18, 19, 20, 21];
const AA = [34, 35, 36, 37, 65, 66, 82, 96, 97, 98];
const bx = (x0, x1, y0, y1, z0, z1, nodes) => ({ x: [x0, x1], y: [y0, y1], z: [z0, z1], nodes });
/** A box round a mounting standing at (x, z), `r` metres each way, from y0 to y1. */
const at = (x, z, y0, y1, r) => ({ x: [x - r, x + r], y: [y0, y1], z: [z - r, z + r] });
// Her fourteen 15.2 cm in casemates, seven a side: [x, z] of each gun, the
// after two a side stowed pointing aft.
const CAS = [[10.635, 44.56], [11.74, 31.16], [12.04, 17.87], [12.25, 4.66], [12.4, -9.65], [12.26, -21.94], [10.24, -30.7]];
const CASEMATES = CAS.flatMap(([x, z]) => [-1, 1].map((s) => {
  const aft = z < -15;
  // Stowed aft, their barrels reach 5.5 m abaft them.
  return { x: s > 0 ? [x - 1.8, 18.3] : [-18.3, -x + 1.8], y: [3.9, 6.6], z: [z - (aft ? 6.0 : 1.7), z + 1.7] };
}));
// Her 25 mm: [x, z, foot, triple?]; on No.2, No.3, No.4 and No.5's roofs too.
const LIGHT = [
  ...[[2.0, 42.98, 13.27], [2.0, 8.15, 9.88], [1.94, -19.7, 12.17], [2.0, 22.25, 23.38], [3.4, -1.44, 8.64], [7.6, -40.2, 5.93]]
    .flatMap(([x, z, y]) => [[-x, z, y, 0], [x, z, y, 0]]),
  [-10.69, 17.98, 5.92, 0], [10.85, 17.91, 5.92, 0], [-10.86, 11.6, 5.92, 0], [11.96, 11.29, 5.92, 0],
  ...[[10.74, 4.95, 5.84], [8.15, -13.1, 8.24], [1.97, -48.0, 10.35], [1.85, 36.6, 15.09]]
    .flatMap(([x, z, y]) => [[-x, z, y, 1], [x, z, y, 1]]),
];
export const FUSO_LIGHT = LIGHT;

await prepare({
  name: 'Fuso', script: 'build/prepare-fuso-hull.mjs',
  src: 'assets/models/Fuso-balanced-compressed.glb',
  out: 'client/js/render/fusoHull.data.js',
  credit: '"IJN Fuso (War Thunder)" by KojfDiscord, CC BY 4.0',
  loa: 212.75, draught: 9.7, bow: '+z', groupDepth: 2,
  bagsUp: true,
  paints: SATSUMA_PAINTS, deckPaints: ['wood'], paint, paintLines: [0, BOOT],
  deckFallback: 8, decimate: true, hullTris: 150000, mountTris: 8000, hullError: 0.004, amax: 2.0,
  weldHalves: true,
  wireTubes: {},
  innards: {},
  floaters: {},
  // The game's flag at her stern.
  removeFaces: [{ node: 8 },
    // The catapult girder on her starboard quarter, its pedestal and its
    // car: seaplaneFits.js draws one that trains, on the same turntable.
    { node: 54, x: [-9.2, -2.5], y: [3.2, 5.4], z: [-91, -71] }],
  // Her turrets turn on the barbettes the ring survey found under them, 3.6 m
  // abaft the middle of each gunhouse's foot (which its long face pulls
  // forward); in box order, No.6 before No.5.
  pivots: { main: [[0, 58.31], [0, 45.23], [0, 10.08], [0, -21.68], [0, -63.52], [0, -50.16]] },
  kinds: {
    // Six twin 35.6 cm: No.1 and No.2 superfiring forward, No.3 abaft her
    // pagoda facing forward, No.4 abaft her funnel facing aft, No.5 over No.6
    // right aft. No.6 is boxed before No.5, whose box would take her house.
    main: { nodes: MAIN, boxes: [
      bx(-5.2, 5.2, 4.0, 11.1, 51.0, 73.0), bx(-5.2, 5.2, 7.3, 14.5, 38.0, 60.0),
      bx(-5.2, 5.2, 3.8, 11.2, 2.5, 25.0), bx(-5.2, 5.2, 6.0, 13.2, -37.0, -14.0),
      bx(-5.2, 5.2, 1.3, 8.6, -78.0, -56.0), bx(-5.2, 5.2, 4.5, 11.7, -65.0, -43.0),
    ], gun: { guns: 2, minLen: 4, tris: 4500, barrelTris: 800, rests: [0, 0, 0, Math.PI, Math.PI, Math.PI] } },
    sec: { nodes: SEC, boxes: CASEMATES, gun: { whole: true, tris: 1200, error: 0.01 } },
    // Four twin 12.7 cm Type 89: abreast her mainmast and abreast her
    // pagoda. The model draws the pagoda's pair with their barrels raised
    // straight up, so all four are the mainmast pair's drawing (`shared`),
    // whose barrels lie level and are cut free to elevate.
    ha: { nodes: HA, boxes: [
      { ...at(-3.59, -42.7, 15.6, 19.8, 2.4), x: [-7.6, -1.2] }, { ...at(3.59, -42.75, 15.6, 19.8, 2.4), x: [1.2, 7.6] },
      // Abreast her pagoda, stowed pointing outboard: their barrels reach 9.1 m out.
      { ...at(-5.3, 28.4, 8.2, 12.4, 2.4), x: [-9.6, -2.9] }, { ...at(5.3, 28.4, 8.2, 12.4, 2.4), x: [2.9, 9.6] },
    ], gun: { guns: 2, minLen: 2.5, tris: 2500, barrelTris: 400, error: 0.02, shared: true, rests: [-H, H, -H, H] } },
    aa: { nodes: AA, boxes: LIGHT.map(([x, z, y, t]) => at(x, z, y - 0.4, y + 1.7, t ? 1.5 : 1.3)),
      gun: { whole: true, tris: 900, error: 0.03 } },
  },
});
