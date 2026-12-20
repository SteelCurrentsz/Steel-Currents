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
// The shelter deck UPs' pivots (the rings' middles, 0.115 m inboard of
// the middle of their pedestal plates, as B's), and the rings' feet.
const UP_SIDE = [[10.655, 22.635], [-10.655, 22.68], [12.855, -15.495], [-12.79, -15.45]];
const UP_FOOT = () => 10.27;
const bx = (x, hx, z0, z1, y0, y1, nodes) => ({ x: [x - hx, x + hx], y: [y0, y1], z: [z0, z1], nodes, hullToo: true });
const pair = (x, ...r) => [bx(-x, ...r), bx(x, ...r)];
// Her 15-inch gunhouses (43), their sleeves (44), blast bags (29), the
// collars round her barrels at the gunhouse faces (69) and barrels (89); the
// UP launcher's platform and ready-use lockers on B's roof (98) train with
// B; the launcher itself (30, 90, 91) is `up`, trained and elevated on its
// own as it rides B round.
const MAIN = [43, 44, 29, 69, 89];
// What each gunhouse carries that is drawn apart from it: the lamps on its
// after corners (92) and the fittings on its face and corners (122). B's
// ladder up her face is 98; every turret's muzzles are 114 (B's and X's out
// over A's and Y's roofs). Left in her hull they stood where the turret had
// been: A's and Y's stayed level ahead of their turrets when they trained or
// raised their guns, a second pair of barrels hanging in the air (18 Dec 2026).
const TRIM = [92, 122];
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
  // No rigging at all (the owner's asking, 13 Dec 2026): every stay, shroud and
  // aerial off her, and what they carried; masts and yards stay.
  noWires: {},
  // Not her gunhouses: the rails of B's ladder up her face were taken for
  // wires and left standing in her hull when she trained.
  rigging: { faces: 64, across: 0.35, skin: 1.3, upright: true, flatBelow: 60, sag: 0.07, not: [
    { x: [-6, 6], y: [5, 16], z: [68, 91] }, { x: [-6, 6], y: [8, 17], z: [53, 76] },
    { x: [-6, 6], y: [5, 13], z: [-88, -65] }, { x: [-6, 6], y: [2, 10], z: [-103, -80] },
  ] },
  innards: {},
  floaters: {},
  // Her mainmast's topgallant is a pole too thin to draw and two flat
  // yards on it, which stood in the sky with nothing under them.
  removeFaces: [{ node: 6 }, { x: [-0.6, 0.6], y: [43.1, 48.5], z: [-31.6, -29.1] },
    // The aerial spreader standing between her funnels, a V of rods on her
    // centreline: her aerials are off her (13 Dec 2026), so it carried nothing.
    { x: [-0.3, 0.3], y: [23.5, 33.5], z: [7.0, 19.0] }],
  // X turns on her barbette, half a metre abaft the middle of her foot.
  pivots: { main: [null, null, [0, -73.14], null] },
  kinds: {
    main: { boxes: [
      { ...bx(0, 5.6, 68.4, 90.2, 5.3, 12.6, MAIN), also: [bx(0, 5.0, 70.5, 80.0, 9.4, 12.3, TRIM), bx(0, 1.8, 86.0, 89.9, 9.3, 10.3, [114])] },
      { ...bx(0, 5.6, 53.9, 75.6, 8.3, 15.6, MAIN), also: [bx(0, 3.3, 54.2, 58.5, 14.2, 19.3, [98]),
        bx(0, 5.0, 55.5, 66.0, 11.5, 15.3, [...TRIM, 98]), bx(0, 1.8, 71.5, 75.3, 12.3, 13.3, [114])] },
      { ...bx(0, 5.6, -80.9, -65.8, 5.2, 12.5, MAIN), also: [bx(0, 2.4, -87.3, -79.0, 9.0, 10.6, [89]),
        bx(0, 5.0, -77.5, -68.0, 9.4, 12.3, TRIM), bx(0, 1.8, -87.2, -83.3, 9.3, 10.2, [114])] },
      { ...bx(0, 5.6, -102.4, -80.8, 2.0, 9.5, MAIN), also: [bx(0, 5.0, -92.0, -83.0, 6.4, 9.3, TRIM), bx(0, 1.8, -102.1, -98.3, 6.3, 7.3, [114])] },
    ], gun: { guns: 2, minLen: 2, tris: 3600, barrelTris: 500, rests: [0, 0, Math.PI, Math.PI] } },
    sec: { boxes: [
      ...pair(11.84, 2.3, -6.3, 1.4, 10.05, 12.8, SEC), ...pair(10.47, 2.3, -30.0, -22.2, 10.05, 12.8, SEC),
      ...pair(9.15, 2.3, -47.5, -39.7, 10.05, 12.8, SEC), bx(0, 2.3, -64.3, -56.6, 10.05, 12.9, SEC),
    ], gun: { guns: 2, minLen: 0.8, tris: 2400, barrelTris: 300, rests: [0, 0, Math.PI, Math.PI, Math.PI, Math.PI, Math.PI],
      // One pattern, the twin Mk XIX: each drawn as the first (the model
      // has some of them with their barrels raised, which read badly).
      shared: true } },
    // Her UP mounting on B's roof: a box of twenty 7-inch projectors on
    // trunnions between two side frames, on a training base. The box
    // elevates (`elevate`); the frames and base train.
    // Her five 20-barrel UP projectors, all the model's own (nodes 30, 90,
    // 91): one on B's roof, a pair on the shelter deck abreast the fore
    // funnel and a pair abaft the after funnel, those four stowed pointing
    // outboard. Each box runs 1.6 m behind its ring's middle to 1.95 m out
    // along her tubes, 1.5 m either side.
    up: { boxes: [{ ...bx(0.045, 1.5, 54.8, 58.3, 15.5, 19.4, [30, 90, 91]) },
      ...UP_SIDE.map(([x, z]) => ({ x: [x - 1.6 * Math.sign(x), x + 1.95 * Math.sign(x)].sort((a, b) => a - b),
        y: [UP_FOOT(z) - 0.53, UP_FOOT(z) + 3.37], z: [z - 1.5, z + 1.5], nodes: [30, 90, 91], hullToo: true }))],
      gun: { elevate: { lift: { x: [-0.6, 0.6], y: [0.65, 4.5] }, whole: true, pitch: 0.79 },
        tris: 1600, barrelTris: 2400, pivots: [[0.045, 56.23], ...UP_SIDE],
        rests: [0, ...UP_SIDE.map(([x]) => Math.sign(x) * Math.PI / 2)] } },
    pompom: { boxes: [
      ...pair(12.43, 2.6, 11.6, 16.6, 10.2, 12.9, POM), bx(-1.8, 2.6, -53.4, -48.4, 13.3, 16.4, POM),
    ], gun: { whole: true, tris: 2500, error: 0.01 } },
  },
});

