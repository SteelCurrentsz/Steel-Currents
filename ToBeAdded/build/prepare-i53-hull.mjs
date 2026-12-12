// IJN I-53 off the owner's model of her (assets/models/I-53Submarine-
// maximum-compressed.glb), credited on the game's Credits screen, through
// build/kriss-hull.mjs: her pressure hull, her casing, her conning tower and
// her periscope standards as one painted mesh. She is the Type C3 boat as she
// was refitted in 1945 to carry Kaiten: her deck gun gone, and six of the
// manned torpedoes on their cradles on her casing, three abaft her tower and
// three forward of it.
//
// The model draws its Kaiten welded on to her deck. They are taken off her
// here (`removeFaces`), and the game's own six -- off the owner's Kaiten
// model, see build/prepare-kaiten.mjs and render/kaiten.js -- are stood on
// their cradles by i53.js, so that each one is gone from her deck the moment
// it is let go. Her six 53 cm bow tubes are in her hull.
//
//   npm i --no-save meshoptimizer@0.22 sharp     (see build/sculpt-source.mjs)
//   node build/prepare-i53-hull.mjs
import { prepare } from './kriss-hull.mjs';
import { BOOT } from './kriss-paints.mjs';

// The Imperial Navy's boats were black, their casings a little lighter.
const PAINTS = { light: 0x34373a, hull: 0x232527, deck: 0x3e4043, dark: 0x1a1c1e, boot: 0x141618, bottom: 0x2a2b2a };
const paint = (f) => {
  if (f.kind) return 'light';
  if (f.cy < -0.02) return 'bottom';
  if (f.cy < BOOT) return 'boot';
  if (f.up && f.cy < 4.4) return 'deck';
  return f.cy < 3.75 ? 'hull' : 'light';
};

await prepare({
  name: 'I-53', script: 'build/prepare-i53-hull.mjs',
  src: 'assets/models/I-53Submarine-maximum-compressed.glb',
  out: 'client/js/render/i53Hull.data.js',
  credit: 'the owner\'s I-53 model (assets/models/I-53Submarine-maximum-compressed.glb)',
  // 108.7 m over all, 9.3 m in the beam and 5.1 m deep. The model is drawn
  // fatter than she was -- 11.8 m across and as much too tall for her length
  // -- so she is brought to her own beam and depth (`squash`), and floated at
  // 7 m before it, which puts her keel 5.25 m down.
  loa: 108.7, draught: 7.0, bow: '+x', groupDepth: 2, squash: [0.79, 0.75],
  paints: PAINTS, paint, paintLines: [0, BOOT, 3.75], deckPaints: ['deck'],
  deckFallback: 3.9, sideIn: 0.4, cutAll: true, hullTris: 30000,
  // The model's own Kaiten and their cradles, abaft her tower and forward of it.
  removeFaces: [
    { x: [-2.7, 2.7], y: [4.16, 6.8], z: [-30.0, -0.4] },
    { x: [-2.7, 2.7], y: [4.16, 6.8], z: [17.6, 37.6] },
  ],
  kinds: {},
});
