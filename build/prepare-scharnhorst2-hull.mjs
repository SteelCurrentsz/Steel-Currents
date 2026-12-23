// DONOTREDO: the Scharnhorst is remade (Dec 2026 remake pass): her own model in
// the Satsuma's colours and look, the model's game traces and strays taken
// off, and checked (no holes, no misshapes, nothing extra; every mounting
// trains about its own seat). Leave her model and this file as they are.
//
// KMS Scharnhorst off the owner's model of her by KojfDiscord, under Creative
// Commons Attribution 4.0, credited on the game's Credits screen -- through
// build/kriss-hull.mjs.
//
//   node build/prepare-scharnhorst2-hull.mjs
import { prepare } from './kriss-hull.mjs';
import { SATSUMA_PAINTS, inSatsuma, kmPaint, BOOT } from './kriss-paints.mjs';

const paint = inSatsuma((f) => (f.up && !f.kind && f.cy > 2 && f.cy < 10 && f.ny > 0.97 ? 'wood' : kmPaint(f)));
const OUT = 'client/js/render/scharnhorst2Hull.data.js';
/** A box about (x, z), half-breadth hx, from z0 to z1 and y0 to y1. */
const bx = (x, hx, z0, z1, y0, y1, nodes) => ({ x: [x - hx, x + hx], y: [y0, y1], z: [z0, z1], nodes, hullToo: true });
const pair = (x, ...r) => [bx(-x, ...r), bx(x, ...r)];
const MAIN = [84, 85, 86, 66, 29, 124];
const SEC = [19, 22];
const SEC1 = [24, 25, 94];
const DP = [116, 117, 118, 119, 120, 121, 122, 123];
const A37 = [60, 61, 90, 91, 92, 93];
const A20 = [26, 27, 28, 43, 81, 88];
const A4 = [52, 54, 55, 56, 57];
const TUBES = [70, 71, 64, 76];

await prepare({
  name: 'Scharnhorst', script: 'build/prepare-scharnhorst2-hull.mjs',
  src: 'assets/models/ScharnhorstMaxCompress-glb',
  out: OUT,
  credit: 'Scharnhorst by KojfDiscord, CC BY 4.0',
  loa: 234.9, draught: 9.1, bow: '+z', groupDepth: 2,
  bagsUp: true,
  paints: SATSUMA_PAINTS, deckPaints: ['wood'], paint, paintLines: [0, BOOT],
  deckFallback: 8, decimate: true, hullTris: 150000, mountTris: 8000, hullError: 0.004, amax: 2.0,
  weldHalves: true,
  // Her rigging as the model draws it (beams a hand to half a metre across)
  // comes off here; her stays are strung again as thin round wires by
  // build/rig-ship.mjs (the owner's asking, 23 Dec 2026), in her hull data.
  noWires: {},
  // Her stays and shrouds are rods a hand across, some standing near upright.
  rigging: { faces: 64, across: 0.35, skin: 0.7, upright: true, flatBelow: 60 },
  innards: {},
  floaters: {},
  // The game's flag at her stern (node 2), and the Arado the model sits on
  // her catapult (nodes 4, 12, 14, 16, 18): she flies none here.
  removeFaces: [{ node: 2 }, { node: 4 }, { node: 12 }, { node: 14 }, { node: 16 }, { node: 18 },
    // The aerial cage round her foremast, over her forward tower: rods drawn
    // as long narrow faces (13 Dec 2026, no rigging on her).
    { x: [-11, 11], y: [12.4, 27.5], z: [5.5, 19.5], minLen: 1.5, thin: 0.5 }],
  // Her turrets turn on their barbettes (build/turn-audit.html: the ring and
  // the gunhouse's own round wall agree), forward of the middle of their feet.
  pivots: {
    main: [[0, 61.94], [0, 45.24], [0, -64.93]],
    sec: [[-8.65, 18.21], [8.65, 18.21], [-7.79, -34.89], [7.79, -34.89]],
  },
  kinds: {
    main: { boxes: [
      bx(0, 5.7, 53.4, 76.0, 5.4, 9.5, MAIN),
      { ...bx(0, 5.7, 36.7, 51.0, 9.0, 14.6, MAIN), also: [bx(0, 3.9, 47.8, 59.3, 9.9, 11.7, [86])] },
      { ...bx(0, 5.7, -70.8, -56.5, 5.4, 11.0, MAIN), also: [bx(0, 3.9, -78.9, -67.5, 6.3, 8.2, [86])] },
    ], gun: { guns: 3, minLen: 2, tris: 3600, barrelTris: 500, rests: [0, 0, Math.PI] } },
    sec: { boxes: [
      ...pair(8.65, 2.8, 13.9, 25.6, 5.5, 9.3, SEC), ...pair(7.8, 2.8, -42.2, -30.6, 5.5, 9.4, SEC),
    ], gun: { guns: 2, minLen: 0.8, tris: 2400, barrelTris: 300, rests: [0, 0, Math.PI, Math.PI] } },
    sec1: { boxes: [
      ...pair(12.6, 1.8, -1.4, 9.0, 4.9, 8.0, SEC1), ...pair(12.55, 1.8, -14.0, -3.6, 4.9, 8.0, SEC1),
    ], gun: { guns: 1, minLen: 0.8, tris: 1800, barrelTris: 200 } },
    dp: { boxes: [
      ...pair(9.2, 1.8, 5.4, 13.2, 7.1, 10.0, DP), ...pair(12.37, 1.8, -4.6, 2.9, 7.1, 10.0, DP),
      ...pair(9.12, 1.8, -17.3, -9.7, 7.1, 10.0, DP), bx(0, 1.8, -57.6, -50.1, 7.1, 9.8, DP),
    // Three are drawn level but were read raised 60 deg off their ammunition rails.
    ], gun: { guns: 2, minLen: 0.6, tris: 1800, barrelTris: 200, per: { 2: { pitch: 0 }, 4: { pitch: 0 }, 6: { pitch: 0 } } } },
    aa37: { boxes: [
      ...pair(8.7, 2.8, 14.9, 20.2, 8.7, 11.2, A37), bx(0, 2.8, -12.9, -7.6, 17.6, 20.2, A37),
      ...pair(5.85, 2.8, -30.6, -25.6, 10.1, 12.6, A37), bx(-0.8, 2.6, 39.6, 44.6, 13.2, 15.7, A37),
    ], gun: { whole: true, tris: 1500, error: 0.01 } },
    aa1: { boxes: [
      ...pair(6.4, 1.4, 37.3, 41.3, 7.0, 9.0, A20), ...pair(3.55, 1.4, 12.2, 16.2, 24.9, 27.0, A20),
      ...pair(3.4, 1.4, -9.5, -5.5, 17.2, 19.2, A20), ...pair(9.8, 1.4, -51.4, -47.4, 4.7, 6.8, A20),
      ...pair(7.6, 1.4, -73.3, -69.3, 4.8, 6.8, A20),
    ], gun: { whole: true, tris: 600, error: 0.01 } },
    aa4: { boxes: [
      ...pair(7.85, 1.3, 33.4, 37.0, 4.8, 7.0, A4), ...pair(4.3, 1.3, 15.2, 18.7, 14.4, 16.6, A4),
      ...pair(2.5, 1.1, -41.55, -38.3, 9.3, 11.4, A4), ...pair(4.75, 1.1, -44.9, -41.65, 7.1, 9.2, A4),
    ], gun: { whole: true, tris: 1200, error: 0.01 } },
    tubes: { boxes: [
      ...pair(12.25, 1.8, -24.2, -15.0, 4.8, 7.2, TUBES),
    ], gun: { tubes: 3, tris: 1500, rest: 'axis' } },
  },
});
