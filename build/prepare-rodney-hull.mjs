// DONOTREDO: the Rodney is remade (Dec 2026 remake pass): her own model in
// the Satsuma's colours and look, the model's game traces and strays taken
// off, and checked. Leave this script as it is.
//
// HMS Rodney off KojfDiscord's "HMS Nelson (War Thunder) Tusk Force" (CC BY
// 4.0, credited on the game's Credits screen): the Nelson and the Rodney are
// sisters, and the model is the class as she was in 1944-45 -- nine 16-inch in
// three triples forward of her tower, twelve 6-inch in six twin turrets round
// her after superstructure, six 4.7-inch HA, five four-barrelled pom-poms
// (one on B's roof) and fifty-nine Oerlikons (six in tubs on X's roof).
// Through build/kriss-hull.mjs; the game's flag off her mainmast, and her
// skeleton's bulkheads (`innards`) that stood out through her plating.
//
//   node build/prepare-rodney-hull.mjs
import { prepare } from './kriss-hull.mjs';
import { SATSUMA_PAINTS, inSatsuma, renownPaint, BOOT } from './kriss-paints.mjs';

const paint = inSatsuma((f) => (f.up && !f.kind && f.cy > 2 && f.cy < 10 && f.ny > 0.97 ? 'wood' : renownPaint(f)));
const OUT = 'client/js/render/rodneyHull.data.js';
/** A box about (x, z), half-breadth hx, from z0 to z1 and y0 to y1. */
const bx = (x, hx, z0, z1, y0, y1, nodes) => ({ x: [x - hx, x + hx], y: [y0, y1], z: [z0, z1], nodes, hullToo: true });
const pair = (x, ...r) => [bx(-x, ...r), bx(x, ...r)];
const MAIN = [17, 29, 92, 96, 97, 98];
const SEC = [36, 44, 74, 75];
const HA = [45, 46, 47, 48, 49, 50, 51];
const OER = [83, 84, 85, 86, 87, 88, 89, 94, 95];
// Every Oerlikon's pedestal: [x, z, y of its body's foot].
const OERLIKONS = [
  [-2.405, -0.99, 13.23], [2.405, -0.99, 13.23], [-1.435, 2.535, 13.23], [1.435, 2.535, 13.23],
  [-3.695, -5.395, 13.23], [3.61, -5.395, 13.23],
  ...[[5.575, 58.24], [4.52, 60.99], [3.47, 63.6], [2.41, 66.3]].flatMap(([x, z]) => [[-x, z, 9.78], [x, z, 9.78]]),
  ...[[7.765, 18.42, 9.5],
    [11.64, -33.445, 9.31], [11.64, -36.405, 9.31], [11.6, -39.375, 9.31],
    [1.995, -21.425, 26.82], [5.29, -29.035, 26.82],
    [4.2, -32.925, 19.93], [5.26, -31.135, 19.93], [6.12, -29.04, 19.93],
    [5.09, -35.965, 14.47], [5.09, -38.59, 14.47],
    [9.16, -37.145, 12.17], [9.16, -39.585, 12.17],
    [6.365, -57.36, 12.18], [6.365, -59.77, 12.18], [5.53, -62.68, 12.18], [5.53, -65.095, 12.18], [5.53, -67.505, 12.18],
    [4.13, -79.6, 12.17], [2.435, -69.855, 22.61], [2.425, -72.825, 20.46], [4.09, -91.2, 9.71],
  ].flatMap(([x, z, y]) => [[-x, z, y], [x, z, y]]),
  [0, -84.81, 13.38],
];
await prepare({
  name: 'Rodney', script: 'build/prepare-rodney-hull.mjs',
  src: 'assets/models/Nelson-balanced-compressed.glb',
  out: OUT,
  credit: 'Rodney by KojfDiscord, CC BY 4.0',
  loa: 216.4, draught: 8.6, bow: '+z', groupDepth: 2, shiftX: -0.77,
  bagsUp: true,
  paints: SATSUMA_PAINTS, deckPaints: ['wood'], paint, paintLines: [0, BOOT],
  deckFallback: 8, decimate: true, hullTris: 150000, mountTris: 8000, hullError: 0.004, amax: 2.0,
  weldHalves: true,
  wireTubes: {},
  // Her aerials (tower to mainmast) and her mainmast's backstays are drawn
  // as bars half a metre through: wires, every one. Nothing whose middle is
  // under 19.5 m is taken for one (her guns' barrels are as thick).
  rigging: { faces: 64, across: 0.55, skin: 2.1, not: [{ x: [-30, 30], y: [-20, 19.5], z: [-120, 120] }] },
  innards: {},
  floaters: {},
  // The game's flag at her mainmast head.
  removeFaces: [{ node: 10 }],
  // Every mounting turns on the ring the model draws under it (node 59's
  // rings for the 16-inch and 6-inch; the gun's own pedestal for the rest),
  // not the middle of its foot: a gunhouse overhangs its ring aft.
  pivots: {
    main: [[0, 42.19], [0, 23.03], [0, -0.345]],
    sec: [[-11.40, -62.895], [11.40, -62.895], [-12.265, -53.915], [12.265, -53.915], [-9.945, -72.275], [9.945, -72.275]],
    ha: [[-7.54, -46.06], [7.54, -46.055], [-7.545, -30.175], [7.54, -30.135], [-3.08, -86.685], [3.08, -86.685]],
    oer: OERLIKONS.map(([x, z]) => [x, z]),
  },
  kinds: {
    // A, B superfiring and X, all forward of her tower. B's barrels run out
    // over A's roof, so A's box stops under them; the six Oerlikon tubs on
    // X's roof go round with X (their guns are `oer`).
    main: { boxes: [
      bx(0, 6.8, 33.0, 60.0, 7.5, 12.25, MAIN),
      bx(0, 6.8, 14.4, 40.0, 9.0, 17.6, MAIN),
      { ...bx(0, 6.8, -10.0, 17.0, 7.5, 13.0, MAIN), also: [bx(0, 5.5, -8.0, 5.0, 11.5, 14.8, [57, 58])] },
    ], gun: { guns: 3, minLen: 3, tris: 4000, barrelTris: 600, rests: [0, 0, 0] } },
    // Six twin 6-inch round her after superstructure, three a side: the
    // middle pair superfiring, its barrels out over the forward pair's
    // roof (hence its `also`), the after pair facing aft. Rafts on their
    // roofs go round with them.
    sec: { boxes: [
      ...pair(11.40, 3.0, -67.5, -59.5, 10.7, 13.6, SEC).map((b) => ({ ...b, also: [{ ...b, z: [-61.6, -55.9], y: [11.7, 12.45], nodes: [74, 75] }] })),
      ...pair(12.265, 3.0, -59.0, -47.0, 9.2, 12.0, SEC),
      ...pair(9.945, 3.05, -79.2, -67.6, 8.4, 11.6, SEC),
    ], gun: { guns: 2, minLen: 1.5, tris: 3000, barrelTris: 400, rests: [0, 0, 0, 0, Math.PI, Math.PI] } },
    // Six 4.7-inch HA singles: four abreast her tower, two aft.
    ha: { boxes: [
      bx(-8.5, 3.15, -48.3, -43.8, 10.8, 14.5, HA), bx(7.54, 2.0, -48.3, -43.8, 10.8, 14.5, HA),
      ...pair(7.54, 2.0, -32.4, -27.9, 10.8, 14.5, HA),
      ...pair(3.08, 2.0, -88.9, -84.4, 8.4, 12.0, HA),
    ], gun: { guns: 1, minLen: 1.5, tris: 3000, barrelTris: 300 } },
    // Five four-barrelled pom-poms: one on B's roof (it goes round with
    // B), and one in each tub abreast her funnel and her mainmast.
    pom: { boxes: [
      bx(0, 2.6, 17.8, 22.6, 14.7, 17.6, [76, 78]),
      ...pair(3.6, 1.8, -44.8, -39.6, 15.3, 18.2, [76, 77, 78, 79]),
      ...pair(4.34, 1.8, -78.3, -73.0, 13.9, 16.8, [77, 79]),
    ], gun: { whole: true, tris: 3000 } },
    // Her fifty-nine Oerlikons, as the model has her in 1944-45: each its
    // pedestal, body, cradle and shield (the tubs stay hers; the six on X's
    // roof are X's). One drawing, copied.
    oer: { boxes: OERLIKONS.map(([x, z, y]) => bx(x, 0.9, z - 0.9, z + 0.9, y - 0.75, y + 0.9, OER)),
      gun: { whole: true, tris: 700, shared: true } },
  },
});

