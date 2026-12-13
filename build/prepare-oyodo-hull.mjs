// DONOTREDO: the Ōyodo is remade (Dec 2026 remake pass): her own model in the
// Satsuma's colours and look, the model's game traces and strays taken off,
// and checked (no holes, no misshapes, nothing extra; every mounting trains
// about its own seat). Leave her model and this file as they are.
//
// IJN Ōyodo off the owner's model of her -- "IJN Oyodo"
// by KojfDiscord (https://skfb.ly/pEsIT), under Creative Commons
// Attribution 4.0, credited on the game's Credits screen -- through
// build/kriss-hull.mjs: her hull, her bridge, her trunked funnel, her masts,
// her great hangar and catapult aft as one mesh, and every mounting of hers
// that trains cut free of her, each as the model drew it: her two triple
// 15.5 cm/60 forward, and her four twin 10 cm/65 Type 98 high-angle guns, two
// a side amidships.
//
//   npm i --no-save meshoptimizer@0.22 sharp     (see build/sculpt-source.mjs)
//   node build/prepare-oyodo-hull.mjs
import { prepare } from './kriss-hull.mjs';
import { SATSUMA_PAINTS, inSatsuma, ijnPaint, BOOT } from './kriss-paints.mjs';

const box = (x0, x1, y0, y1, z0, z1) => ({ x: [x0, x1], y: [y0, y1], z: [z0, z1], hullToo: true });
const pair = (x0, x1, y0, y1, z0, z1) => [box(x0, x1, y0, y1, z0, z1), box(-x1, -x0, y0, y1, z0, z1)];

await prepare({
  // Each turns on the middle of its ring in her hull (the ring survey, build/turn-audit.html):
  // seated at the middle of its foot, a gunhouse that overhangs aft swung off its ring.
  pivots: {sec: [null, null, [5.92, -5.57], [-5.92, -5.57]], main: [[-0.005, 54.321], [0.0, 43.98]]},
  name: 'Oyodo', script: 'build/prepare-oyodo-hull.mjs',
  src: 'assets/models/ijn_oyodo_war_thunder_line_of_contact-maximum-compressed.glb',
  out: 'client/js/render/oyodoHull.data.js',
  credit: '"IJN Oyodo" by KojfDiscord (https://skfb.ly/pEsIT), CC BY 4.0',
  // 192.1 m over all, 5.95 m draught.
  loa: 192.1, draught: 5.95, bow: '+z', groupDepth: 2,
  // The model stands her 1.7 m to starboard of its own middle.
  shiftX: -1.7,
  paints: SATSUMA_PAINTS, deckPaints: ['wood'], paintLines: [0, BOOT],
  paint: inSatsuma((f) => (f.up && !f.kind && f.cy > 2 && f.cy < 12 && f.ny > 0.97 ? 'deck' : ijnPaint({ ...f, up: false }))),
  deckFallback: 6, decimate: true, hullTris: 150000, mountTris: 8000, hullError: 0.004, amax: 2.0,
  floaters: {},
  // No rigging at all (the owner's asking, 13 Dec 2026): every stay, shroud and
  // aerial off her, and what they carried; masts and yards stay.
  // Her mainmast abaft her funnel is a frame of rods drawn like her stays: it stays.
  noWires: { keep: [{ x: [-6.5, 6.5], y: [9, 30], z: [-41, -28] }] },
  innards: {},
  rigging: { faces: 64, across: 0.35, skin: 1.3, upright: true, flatBelow: 60, sag: 0.07, y: 8 },
  // The flag the model flies: a flat sheet that wanted its picture, grey
  // in her paint.
  removeFaces: [{ node: 11, x: [-0.1, 0.1], y: [22.3, 24.4], z: [-36.6, -33.8] },
    // A flat plate lying at her truck's height over her quarterdeck, fast to
    // nothing: drawn in the sky.
    { node: 20, x: [-3, 15.5], y: [35.8, 36.2], z: [-51.5, -47] }],
  // Thinned no further than a hundred and fifty thousand faces: fewer, and
  // her small fittings came out crumpled.
  kinds: {
    // Her two triple 15.5 cm/60 3rd Year Type, No.1 on her forecastle and
    // No.2 superfiring over it, both trained ahead.
    main: { boxes: [
      // No.1's: the cable reels and bollards on her forecastle under its
      // barrels are hers, not the turret's (they swung round with it).
      { ...box(-4.6, 4.6, 5.6, 8.8, 48.5, 64.0), not: [{ ...box(-4.6, 4.6, 5.0, 6.45, 57.5, 64.0), nodes: [20, 49, 63, 88, 89] }, { ...box(-4.8, 4.8, 5.0, 6.8, 48.0, 64.0), nodes: [15, 19, 29] }] },
      box(-4.6, 4.6, 7.2, 11.6, 36.2, 55.0),
    ], gun: { guns: 3, minLen: 4, barrelTris: 900, bagsUp: true, bagR: 0.9, bagReach: 1.5, test: (q) => q.px1 - q.px0 > 0.5 && q.px1 - q.px0 < 0.62 && q.py1 - q.py0 > 0.45 && q.py1 - q.py0 < 0.6 && q.pz1 - q.pz0 > 5 && q.pz1 - q.pz0 < 5.4, faceFromRoot: -4.0, pitch: 0, tris: 2400, error: 0.005,
      // No.2's barrels are drawn in pieces, a gap before their chases, and its
      // cut read her rangefinder's ears as barrels (it stood trained aft): it
      // is drawn as No.1, the same turret.
      rests: [0, 0], drawAs: { 1: 0 } } },
    // Her four twin 10 cm/65 Type 98 high-angle guns, two a side.
    sec: { boxes: [...pair(2.4, 10.4, 5.2, 10.0, 11.1, 17.5), ...pair(2.4, 10.4, 5.2, 10.0, -8.7, -2.3)],
      gun: { whole: true, tris: 1400, error: 0.01 } },
  },
});
