// DONOTREDO: the Hood is remade (Dec 2026 remake pass) off KojfDiscord's
// model in the Satsuma's colours and look, and checked. Leave her as she is.
//
// HMS Hood off the owner's model of her by KojfDiscord, under Creative
// Commons Attribution 4.0, credited on the game's Credits screen -- through
// build/kriss-hull.mjs.
//
//   node build/prepare-hood-hull.mjs
import { prepare } from './kriss-hull.mjs';
import { SATSUMA_PAINTS, inSatsuma, renownPaint, BOOT } from './kriss-paints.mjs';

const paint = inSatsuma(renownPaint);
const OUT = 'client/js/render/hoodHull.data.js';
/** A box about (x, z), half-breadth hx, from z0 to z1 and y0 to y1. */
const bx = (x, hx, z0, z1, y0, y1, nodes) => ({ x: [x - hx, x + hx], y: [y0, y1], z: [z0, z1], nodes, hullToo: true });
const pair = (x, ...r) => [bx(-x, ...r), bx(x, ...r)];
// Her 15-inch gunhouses (43), their sleeves (44), blast bags (29), the
// collars round her barrels at the gunhouse faces (69) and barrels (89); the
// UP launcher on B's roof (30, 90, 91, 98) trains with B.
const MAIN = [43, 44, 29, 69, 89];
// Her seven twin 4-inch Mk XIX: shields, guns and their deck rings.
const SEC = [22, 23, 49, 50, 51, 52, 53, 54, 55, 56, 78, 80, 81, 82];
// Her three eight-barrelled pom-poms.
const POM = [25, 61, 65, 83, 84, 85, 86, 87, 88];
await prepare({
  name: 'Hood', script: 'build/prepare-hood-hull.mjs',
  src: 'assets/models/HmsHood-balanced-compressed.glb',
  out: OUT,
  credit: 'Hood by KojfDiscord, CC BY 4.0',
  loa: 262.3, draught: 9.0, bow: '+z', groupDepth: 2,
  bagsUp: true,
  paints: SATSUMA_PAINTS, deckPaints: ['wood'], paint, paintLines: [0, BOOT],
  deckFallback: 8, decimate: true, hullTris: 150000, mountTris: 8000, hullError: 0.004, amax: 2.0,
  weldHalves: true,
  wireTubes: {},
  innards: {},
  floaters: {},
  // Her mainmast's topgallant is a pole too thin to draw and two flat
  // yards on it, which stood in the sky with nothing under them.
  removeFaces: [{ node: 6 }, { x: [-0.6, 0.6], y: [43.1, 48.5], z: [-31.6, -29.1] }],
  // X turns on her barbette, half a metre abaft the middle of her foot.
  pivots: { main: [null, null, [0, -73.14], null] },
  kinds: {
    main: { boxes: [
      bx(0, 5.6, 68.4, 90.2, 5.3, 12.6, MAIN),
      { ...bx(0, 5.6, 53.9, 75.6, 8.3, 15.6, MAIN), also: [bx(0, 3.3, 54.2, 58.5, 14.2, 19.3, [30, 90, 91, 98])] },
      { ...bx(0, 5.6, -80.9, -65.8, 5.2, 12.5, MAIN), also: [bx(0, 2.4, -87.3, -79.0, 9.0, 10.6, [89])] },
      bx(0, 5.6, -102.4, -80.8, 2.0, 9.5, MAIN),
    ], gun: { guns: 2, minLen: 2, tris: 3600, barrelTris: 500, rests: [0, 0, Math.PI, Math.PI] } },
    sec: { boxes: [
      ...pair(11.84, 2.3, -6.3, 1.4, 10.05, 12.8, SEC), ...pair(10.47, 2.3, -30.0, -22.2, 10.05, 12.8, SEC),
      ...pair(9.15, 2.3, -47.5, -39.7, 10.05, 12.8, SEC), bx(0, 2.3, -64.3, -56.6, 10.05, 12.9, SEC),
    ], gun: { guns: 2, minLen: 0.8, tris: 2400, barrelTris: 300, rests: [0, 0, Math.PI, Math.PI, Math.PI, Math.PI, Math.PI],
      // One pattern, the twin Mk XIX: each drawn as the first (the model
      // has some of them with their barrels raised, which read badly).
      shared: true } },
    pompom: { boxes: [
      ...pair(12.43, 2.6, 11.6, 16.6, 10.2, 12.9, POM), bx(-1.8, 2.6, -53.4, -48.4, 13.3, 16.4, POM),
    ], gun: { whole: true, tris: 2500, error: 0.01 } },
  },
});

