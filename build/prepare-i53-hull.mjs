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
  if (f.up && f.cy < 5.8) return 'deck';
  return f.cy < 5.0 ? 'hull' : 'light';
};

await prepare({
  name: 'I-53', script: 'build/prepare-i53-hull.mjs',
  src: 'assets/models/I-53Submarine-maximum-compressed.glb',
  out: 'client/js/render/i53Hull.data.js',
  credit: 'the owner\'s I-53 model (assets/models/I-53Submarine-maximum-compressed.glb)',
  // 108.7 m over all; floated so her casing stands as high over the sea as a
  // fleet boat's does, her keel 7 m down.
  loa: 108.7, draught: 7.0, bow: '+x', groupDepth: 2,
  paints: PAINTS, paint, paintLines: [0, BOOT, 5.0], deckPaints: ['deck'],
  deckFallback: 5.2, sideIn: 0.4, cutAll: true, hullTris: 30000,
  // The model's own Kaiten and their cradles, abaft her tower and forward of it.
  removeFaces: [
    { x: [-3.4, 3.4], y: [Number(process.env.KY || 5.55), 9.0], z: [-30.0, -0.4] },
    { x: [-3.4, 3.4], y: [Number(process.env.KY || 5.55), 9.0], z: [17.6, 37.6] },
  ],
  kinds: {},
});
