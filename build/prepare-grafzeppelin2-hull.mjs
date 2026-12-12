// DONOTREDO: the Graf Zeppelin is remade (Dec 2026 remake pass): her own model in
// the Satsuma's colours and look, the model's parked aircraft taken off, and
// checked (no holes, no misshapes, nothing extra; every mounting trains about
// its own seat). Leave her model and this file as they are.
//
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
  ...(process.env.NOCV ? {} : { carrier: { minY: 12, island: { x0: -17, x1: -7.6, z0: 3, z1: 42, face: -8.6 },
    // Level from her bow to 94 m abaft amidships, then rounded down to her
    // stern, as the model draws it.
    profile: [[-126, 13.81], [-122, 14.2], [-118, 14.53], [-114, 14.84], [-110, 15.08], [-106, 15.17], [-100, 15.21], [-96, 15.24], [-94, 15.33], [112.5, 15.33]], tol: 0.12 } }),
  floaters: {},
  wireTubes: {},
  innards: {},
  kinds: {
    // Her sixteen 15 cm SK C/28 in eight twin casemates, two a side forward
    // under the end of her flight deck and two a side aft: the model draws
    // each pair of barrels as a piece to itself; the casemate is her hull's.
    main: { auto: { regions: [{ y: [7, 11] }], nodes: [76, 100, 68, 130, 282, 358, 312, 392], byNode: true, gap: 1.0, size: [3, 9], minFaces: 300 },
      gun: { whole: true, tris: 900, error: 0.01 } },
    // Her six 10.5 cm SK C/33 twins on the starboard edge of her flight deck,
    // three forward of her island and three abaft it.
    dp: { auto: { regions: [{ y: [14, 21] }], nodes: [86, 110, 502, 426, 456, 474], byNode: true, gap: 1.0, size: [2, 9], minFaces: 2000 },
      gun: { whole: true, tris: 2400, error: 0.01 } },
    // Her eleven 3.7 cm SK C/30 twins.
    aa37: { auto: { regions: [{ y: [10, 22] }], nodes: [122, 676, 670, 668, 466, 322, 280, 204, 188, 180, 178], byNode: true, gap: 1.0, size: [1, 5], minFaces: 2000 },
      gun: { whole: true, tris: 1600, error: 0.01 } },
    // Her seven 2 cm Flakvierling.
    aa20: { auto: { regions: [{ y: [6, 18] }], nodes: [148, 58, 672, 454, 458, 316, 330], byNode: true, gap: 1.0, size: [1, 5], minFaces: 1500 },
      gun: { whole: true, tris: 1400, error: 0.01 } },
  },
});
