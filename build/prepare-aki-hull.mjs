// DONOTREDO: the Aki is remade (Dec 2026 remake pass): her own model in the
// Satsuma's colours and look, the model's game traces and strays taken off,
// and checked (no holes, no misshapes, nothing extra; every mounting trains
// about its own seat). Leave her model and this file as they are.
//
// IJN Aki off the owner's model of her -- "Japan Hybrid Warship Dewa(近江)"
// by 全斗焕 (https://skfb.ly/psZAH), under Creative Commons Attribution 4.0,
// credited on the game's Credits screen; the owner sails her as the Aki --
// through build/kriss-hull.mjs: her hull, her pagoda, her funnel, her flight
// deck and the aircraft parked on it as one mesh, and every mounting of hers
// that trains cut free of her, each as the model drew it. The model names its
// pieces for what they are (HP_JGM her main battery, HP_JGS her secondaries,
// HP_JGA her light guns), so each kind is found by its name: her two triple
// 46 cm forward; her triple 15.5 cm, six twin 12.7 cm and four twin 10 cm
// about her bridge and funnel; and her triple and twin 25 mm.
//
//   npm i --no-save meshoptimizer@0.22 sharp     (see build/sculpt-source.mjs)
//   node build/prepare-aki-hull.mjs
import { prepare } from './kriss-hull.mjs';
import { SATSUMA_PAINTS, inSatsuma, ijnPaint, BOOT } from './kriss-paints.mjs';

const num = (re) => (name) => (name.match(re) || [null, name])[1];
const named = (names, size, gun, extra = {}) => ({ auto: { regions: [{ z: [-100, 140] }], names, size, minFaces: 100, gap: 0.3, ...extra }, gun });

await prepare({
  // Each turns on the middle of its ring in her hull (the ring survey, build/turn-audit.html):
  // seated at the middle of its foot, a gunhouse that overhangs aft swung off its ring.
  pivots: {main: [[0.0, 55.65], [0.0, 33.95]]},
  name: 'Aki', script: 'build/prepare-aki-hull.mjs',
  src: 'assets/models/japan_hybrid_warship_dewa-maximum-compressed.glb',
  out: 'client/js/render/akiHull.data.js',
  credit: '"Japan Hybrid Warship Dewa(近江)" by 全斗焕 (https://skfb.ly/psZAH), CC BY 4.0',
  loa: 263, draught: 10.5, bow: '+z', groupDepth: 2,
  paints: SATSUMA_PAINTS, deckPaints: ['wood'], paint: inSatsuma(ijnPaint), paintLines: [0, BOOT],
  // Thinned no further than a hundred and fifty thousand faces (fewer, and
  // her small fittings came out crumpled), her mountings no further than 8000.
  wireTubes: {},
  innards: {},
  floaters: {},
  // Her model is lopsided under her waterline (Dec 2026, the owner's iPad
  // shot of her bottom): its bulge under her forward turrets stands half a
  // metre further out to starboard than to port (z 3..38), and the one under
  // her flight deck's fore end further out to port (z -62..-44). Her lines
  // are read off the wider side, so her belt and insides stood out through
  // the narrower one as pale patches along her bilge. The wider side is
  // copied across in each, so she is the same ship both sides. Everywhere
  // else she is true about x = -0.032 (her port side 6.4 cm wider her whole
  // length), so the copies are mirrored about that: about x = 0 they stood
  // 6 cm off her own plating where each box ends, an open slit.
  mirrorBox: [
    { x: [0.5, 26], y: [-11.5, 0.3], z: [2, 40], cx: -0.032 },
    { x: [-26, -0.5], y: [-11.5, 0.3], z: [-63, -43], cx: -0.032 },
  ],
  // Her hull under her waterline, and her belt's sloped strakes over it, are
  // not thinned: thinned, her two sides came out as much as 0.7 m apart (the
  // Revenge's lesson) and her strakes folded into dark slivers.
  pinUnder: true, pinBelow: 4.5,
  // Her plates cut along her paint lines where their edges lie, so the faces
  // either side of her boot topping meet: cut on one side only, they left a
  // hairline crack along it that the eye (and a ray) got in by.
  weldHalves: true,
  // And the faces over her underwater body split where it is cut every 2 m,
  // so the cut leaves no slit where they meet (a hairline under her boot
  // topping's upper edge).
  stationSeal: true,
  // Her model is built in sections whose bottoms stand at different depths:
  // her keel is at -10.50 aft of z -60.14, -10.11 from there to z 38.9 and
  // -9.01 forward of it, and the steps between were never drawn, open slots
  // across her bottom that the light came through. Each is walled, in its
  // own plane, from one section's outline to the other's; z 1.77 is a joint
  // whose sections differ only along her bilge.
  stepSeal: [-60.14, 1.77, 38.9].map((z) => ({ z, c: [-0.032, -3] })),
  deckFallback: 6, decimate: true, hullTris: 150000, mountTris: 8000, hullError: 0.004, amax: 2.0,
  rigging: { y: 16 },
  kinds: {
    // Her two triple turrets, the second firing over the first.
    main: named('^HP_JGM_1\\.', [10, 35], { whole: true, tris: 5000, error: 0.004 }, { byNode: true }),
    // Her secondaries, each mounting drawn in a piece or two named alike: the
    // triple 15.5 cm before her bridge; her six twin 12.7 cm in her waist; and
    // her four twin 10 cm on the deck over them.
    sec: named('^HP_JGS_1_', [3, 15], { whole: true, tris: 2000, error: 0.008 }),
    ha127: named('^HP_JGS_(2|3|6|7|10|11)_', [3, 12], { whole: true, tris: 1600, error: 0.008 }, { group: num(/^HP_JGS_(\d+)_/) }),
    ha100: named('^HP_JGS_(4|5|8|9)_', [3, 12], { whole: true, tris: 1800, error: 0.008 }, { group: num(/^HP_JGS_(\d+)_/) }),
    // Her triple 25 mm -- two of them on the roof of her second turret,
    // which train for themselves -- and her twin 25 mm.
    aa3: named('^HP_JGA_[1-6]_|^HP_JGM_2_', [1.5, 3], { whole: true, tris: 800, error: 0.01 }, { byNode: true, minFaces: 2000 }),
    aa2: named('^HP_JGA_', [2, 5], { whole: true, tris: 500, error: 0.01 }, { group: num(/^HP_JGA_(\d+)_/), minFaces: 400 }),
  },
});
