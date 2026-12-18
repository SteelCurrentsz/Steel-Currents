// DONOTREDO: the Wichita is remade (Dec 2026 remake pass): her own model in the
// Satsuma's colours and look, the model's game traces and strays taken off,
// and checked (no holes, no misshapes, nothing extra; every mounting trains
// about its own seat). Leave her model and this file as they are.
//
// USS Wichita off the owner's model of her -- "USS Wichita" by Jimphf
// (https://skfb.ly/pGVpu), under Creative Commons Attribution 4.0, credited
// on the game's Credits screen -- through build/kriss-hull.mjs: her hull, her
// bridge, her two funnels, her masts, her catapults and crane as one mesh,
// and every mounting of hers that trains cut free of her, each as the model
// drew it: her three triple 8-inch/55 turrets, two forward and one aft; and
// her eight single 5-inch/38, four a side on her main deck.
//
//   npm i --no-save meshoptimizer@0.22 sharp     (see build/sculpt-source.mjs)
//   node build/prepare-wichita-hull.mjs
import { prepare } from './kriss-hull.mjs';
import { SATSUMA_PAINTS, inSatsuma, usnCruiserPaint, BOOT } from './kriss-paints.mjs';

const five = (x, z, y = [5.4, 10.0]) => ({ x: x > 0 ? [x - 3.2, x + 3.0] : [x - 3.0, x + 3.2], y, z: [z - 3.6, z + 3.6], hullToo: true });

await prepare({
  // Each turns on the middle of its ring in her hull (the ring survey, build/turn-audit.html):
  // seated at the middle of its foot, a gunhouse that overhangs swung off its ring.
  pivots: { sec: [null, null, null, null, null, null, null, [0.0, -40.93]], main: [[0, 51.09], [0, 38.97], [0.04, -54.56]] },
  name: 'Wichita', script: 'build/prepare-wichita-hull.mjs',
  src: 'assets/models/uss_wichita_wows-maximum-compressed.glb',
  out: 'client/js/render/wichitaHull.data.js',
  credit: '"USS Wichita" by Jimphf (https://skfb.ly/pGVpu), CC BY 4.0',
  // 185.4 m over all (608 ft 4 in), 7.2 m deep.
  loa: 185.4, draught: 7.2, bow: '+z', groupDepth: 2,
  paints: SATSUMA_PAINTS, deckPaints: ['wood'], paint: inSatsuma(usnCruiserPaint), paintLines: [0, BOOT],
  // Thinned no further than a hundred and fifty thousand faces (fewer, and
  // her small fittings came out crumpled), her mountings no further than 8000.
  deckFallback: 6, decimate: true, hullTris: 150000, mountTris: 8000, hullError: 0.004, amax: 2.0,
  rigging: { y: 14 },
  // Two bars hung clear of her masts in the model (nothing within half a metre).
  wireTubes: {},
  innards: {},
  floaters: {},
  // Every face cut along her paint lines (her transom's boot topping came out
  // in grey teeth) and her plates' edges welded where they lie (a hairline
  // crack ran down her port quarter).
  cutAll: true, weldHalves: true,
  kinds: {
    // Her three triple 8-inch/55 Mk 12: No.1 on her forecastle and No.2
    // superfiring over it, trained ahead, and No.3 aft, trained astern.
    main: { boxes: [
      { x: [-5.2, 5.2], y: [6.8, 10.4], z: [40.0, 64.0] },
      { x: [-5.2, 5.2], y: [8.6, 12.8], z: [29.0, 55.0] },
      { x: [-5.2, 5.2], y: [6.6, 10.6], z: [-64.0, -46.0] },
    ], hullToo: true, gun: { guns: 3, minLen: 4, tris: 3000, barrelTris: 900, error: 0.005, rests: [0, 0, Math.PI],
      // Faces as No.2's reads, 2.2 m behind each barrel's root: No.1's and
      // No.3's were read behind their barrels.
      faces: [2.2, 5.34, -0.37],
      test: (q) => q.px1 - q.px0 < 0.6 && q.py1 - q.py0 < 0.6 && q.pz1 - q.pz0 > 4,
      // The sleeves before the face go up with the barrels, and the canvas
      // hoods over them whole (they stand 1.5 m over the bore); nothing out
      // under the muzzles.
      bagsUp: true, bagR: 0.9, hoodR: [0.61, 1.6], bagReach: 3 } },
    // Her eight single 5-inch/38: four open Mk 30s on her main deck amidships,
    // two a side; a pair abreast her bridge; and one on her centreline over
    // No.2 and one over No.3.
    sec: { boxes: [
      { x: [-2.2, 2.2], y: [9.2, 14.2], z: [21.0, 31.5], hullToo: true },
      { x: [4.6, 9.4], y: [7.5, 11.6], z: [13.0, 21.0], hullToo: true },
      { x: [-9.4, -4.6], y: [7.5, 11.6], z: [13.0, 21.0], hullToo: true },
      five(7.2, -10.4), five(-7.2, -10.4), five(7.2, -23.1), five(-7.2, -23.1),
      { x: [-2.2, 2.2], y: [8.3, 12.5], z: [-46.0, -36.0], hullToo: true },
    ], gun: { whole: true, tris: 1400, error: 0.01 } },
    // Her quadruple 40 mm Bofors on her main deck abreast No.2.
    aa4: { boxes: [
      { x: [3.0, 8.2], y: [5.6, 9.6], z: [27.0, 35.8], hullToo: true },
      { x: [-8.2, -3.0], y: [5.6, 9.6], z: [27.0, 35.8], hullToo: true },
    ], gun: { whole: true, tris: 1200, error: 0.01 } },
  },
});
