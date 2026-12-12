// Graf Zeppelin off "German Graf Zeppelin Aircraft Carrier" by Mixmamo.studio
// (https://skfb.ly/pBIKp), under Creative Commons Attribution 4.0, credited
// on the game's Credits screen -- through build/kriss-hull.mjs, in the
// Satsuma's colours and look.
//
//   npm i --no-save meshoptimizer@0.22 sharp     (see build/sculpt-source.mjs)
//   node build/prepare-grafzeppelin2-hull.mjs
import { prepare } from './kriss-hull.mjs';
import { SATSUMA_PAINTS, inSatsuma, mnPaint, BOOT } from './kriss-paints.mjs';

await prepare({
  name: 'Graf Zeppelin', script: 'build/prepare-grafzeppelin2-hull.mjs',
  src: 'assets/models/german_graf_zeppelin_aircraft_carrier-balanced-compressed.glb',
  out: 'client/js/render/grafzeppelin2Hull.data.js',
  credit: '"German Graf Zeppelin Aircraft Carrier" by Mixmamo.studio (https://skfb.ly/pBIKp), CC BY 4.0',
  // 262.5 m over all, 8.5 m draught.
  loa: 262.5, draught: 8.5, bow: '+z', groupDepth: 2,
  paints: SATSUMA_PAINTS, deckPaints: ['wood'], paint: inSatsuma(mnPaint, { deck: () => false }), paintLines: [0, BOOT],
  deckFallback: 9, decimate: true, hullTris: 150000, mountTris: 8000, hullError: 0.004, amax: 2.0,
  // The model stands 2.68 m to port of her centreline.
  shiftX: 2.68,
  // The aircraft parked on her deck (nodes from 979 on): carrier.js ranges
  // her own.
  drop: [/^(G-__\d|Object_(9[89]\d|1\d{3})$)/],
  ...(process.env.NOCV ? {} : { carrier: { minY: 12, island: { x0: -17, x1: -7.6, z0: 3, z1: 42, face: -8.6 } } }),
  floaters: {},
  wireTubes: {},
  innards: {},
  kinds: {},
});
