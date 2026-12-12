// DONOTREDO: the Surcouf is remade (Dec 2026 remake pass): her own model in the
// Satsuma's colours and look, the model's game traces and strays taken off,
// and checked (no holes, no misshapes, nothing extra; every mounting trains
// about its own seat). Leave her model and this file as they are.
//
// FS Surcouf off the owner's model of her -- "French Submarine Cruiser
// Surcouf" by martyn169 (https://skfb.ly/osU9D), under Creative Commons
// Attribution 4.0, credited on the game's Credits screen -- through
// build/kriss-hull.mjs: her pressure hull, her casing, her tower and her
// hangar as one painted mesh, her screws among it.
//
// The model draws her turret as one with her tower, and no light guns, no
// external tubes and no derrick: those are built on her by surcouf.js.
//
//   npm i --no-save meshoptimizer@0.22 sharp     (see build/sculpt-source.mjs)
//   node build/prepare-surcouf-hull.mjs
import { prepare } from './kriss-hull.mjs';
import { SATSUMA_PAINTS, inSatsuma, BOOT } from './kriss-paints.mjs';

const paint = (f) => {
  if (f.kind === 'screw') return 'dark';
  if (f.kind) return 'light';
  if (f.cy < -0.02) return 'bottom';
  if (f.cy < BOOT) return 'boot';
  if (f.up && f.cy < 3.2) return 'deck';
  return f.cy < 2.0 ? 'hull' : 'light';
};

await prepare({
  // Each turns on the middle of its ring in her hull (the ring survey, build/turn-audit.html):
  // seated at the middle of its foot, a gunhouse that overhangs aft swung off its ring.
  pivots: {aa13: [[0.0, -9.65], [0.0, -5.59]]},
  name: 'Surcouf', script: 'build/prepare-surcouf-hull.mjs',
  src: 'assets/models/french_submarine_cruiser_surcouf-high-quality-compressed.glb',
  out: 'client/js/render/surcoufHull.data.js',
  credit: '"French Submarine Cruiser Surcouf" by martyn169 (https://skfb.ly/osU9D), CC BY 4.0',
  // The blast bags and the sleeves round the bores go up with the barrels
  // (kriss-hull `bagsUp`).
  bagsUp: true, // every gun kind
  // 110 m over all, 7.25 m draught surfaced.
  loa: 110, draught: 7.25, bow: '+x', groupDepth: 2,
  paints: SATSUMA_PAINTS, paint: inSatsuma(paint, { deck: () => true }), paintLines: [0, BOOT, 2.0], deckPaints: ['wood'],
  deckFallback: 2.6, sideIn: 0.4, cutAll: true,
  // Thinned no further than a hundred and fifty thousand faces (fewer, and
  // her small fittings came out crumpled), her mountings no further than 8000.
  decimate: true, hullTris: 150000, mountTris: 8000,
  wireTubes: {},
  innards: {},
  floaters: {},
  // Her own model's 203 mm gunhouse (the pill forward of her tower, with its
  // twin barrels) cut free to train on its ring, and its two 13.2 mm
  // Hotchkiss twins on the hangar roof.
  kinds: {
    main: { boxes: [{ x: [-2.6, 2.6], y: [2.7, 7.2], z: [4.0, 19.0] }], hullToo: true,
      gun: { guns: 2, minLen: 3, tris: 4000, barrelTris: 600, rests: [0], face: 4.0, pivot: [0, 8.4],
        // Her barrels are drawn as one piece with the gunhouse: every face
        // forward of its face and in line with a barrel goes up with them,
        // the rods slung under them and the tampions on their muzzles too.
        test: ({ px0, px1, py0, py1, pz0 }) => pz0 > 3.4 && py1 - py0 < 0.7 && px1 - px0 < 0.6,
        faceTest: ({ x, y, z }) => z > 4.25 && Math.abs(x) > 0.6 && Math.abs(x) < 1.7 && y > 0.4 && y < 1.6 } },
    aa13: { boxes: [{ x: [-0.6, 0.6], y: [5.0, 6.8], z: [-11.4, -8.4] }, { x: [-0.6, 0.6], y: [5.0, 6.8], z: [-7.3, -4.4] }],
      hullToo: true, gun: { whole: true, tris: 1500, error: 0.01, rests: [Math.PI, 0] } },
  },
});
