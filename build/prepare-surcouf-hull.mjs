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
import { BOOT } from './kriss-paints.mjs';

// The Marine nationale's grey over a black boot, and the casing a darker grey.
const PAINTS = { light: 0x8a9096, hull: 0x7a8187, deck: 0x5c6267, dark: 0x3a3f44, boot: 0x17191b, bottom: 0x6e2e26 };
const paint = (f) => {
  if (f.kind === 'screw') return 'dark';
  if (f.kind) return 'light';
  if (f.cy < -0.02) return 'bottom';
  if (f.cy < BOOT) return 'boot';
  if (f.up && f.cy < 3.2) return 'deck';
  return f.cy < 2.0 ? 'hull' : 'light';
};

await prepare({
  name: 'Surcouf', script: 'build/prepare-surcouf-hull.mjs',
  src: 'assets/models/french_submarine_cruiser_surcouf-high-quality-compressed.glb',
  out: 'client/js/render/surcoufHull.data.js',
  credit: '"French Submarine Cruiser Surcouf" by martyn169 (https://skfb.ly/osU9D), CC BY 4.0',
  // 110 m over all, 7.25 m draught surfaced.
  loa: 110, draught: 7.25, bow: '+x', groupDepth: 2,
  paints: PAINTS, paint, paintLines: [0, BOOT, 2.0], deckPaints: ['deck'],
  deckFallback: 2.6, sideIn: 0.4, cutAll: true, hullTris: 40000,
  // Her turret, drawn by the model as one with the forward end of her tower
  // -- the whole fairing forward of her bridge -- so that it cannot be cut
  // free to train: taken off her, and surcouf.js stands the mounting that
  // trains in its place, against the face of her bridge.
  removeFaces: [{ x: [-3.2, 3.2], y: [2.95, 7.2], z: [3.6, 19.5] },
    // And her two twin 13.2 mm on the roof of her hangar, which the model
    // draws as one with it: surcouf.js stands mountings there that train.
    { x: [-0.9, 0.9], y: [5.05, 6.7], z: [-10.6, -5.6] }],
  kinds: {
  },
});
