// KMS Hood off the owner's model of her by KojfDiscord, under Creative
// Commons Attribution 4.0, credited on the game's Credits screen -- through
// build/kriss-hull.mjs.
//
//   node build/prepare-hood2-hull.mjs
import { prepare } from './kriss-hull.mjs';
import { SATSUMA_PAINTS, inSatsuma, renownPaint, BOOT } from './kriss-paints.mjs';

const paint = inSatsuma(renownPaint);
const OUT = 'client/js/render/hood2Hull.data.js';
await prepare({
  name: 'Hood', script: 'build/prepare-hood2-hull.mjs',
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
  kinds: {},
});

