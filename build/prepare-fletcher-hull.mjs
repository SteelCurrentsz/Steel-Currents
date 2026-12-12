// DONOTREDO: the Fletcher is remade (Dec 2026 remake pass): her own model in the
// Satsuma's colours and look, the model's game traces and strays taken off,
// and checked (no holes, no misshapes, nothing extra; every mounting trains
// about its own seat). Leave her model and this file as they are.
//
// USS Fletcher off the owner's model of her -- "USS Fletcher"
// by KojfDiscord (https://skfb.ly/pxJuz), under Creative Commons Attribution
// 4.0, credited on the game's Credits screen -- through build/kriss-hull.mjs:
// her hull, her bridge, her funnels and her deckhouses as one mesh painted in
// the Satsuma's colours, and her five 5"/38s, her two banks of tubes and her light guns
// cut free of her, each as the model drew it.
//
//   node build/prepare-fletcher-hull.mjs
import { prepare } from './kriss-hull.mjs';
import { SATSUMA_PAINTS, inSatsuma, BOOT } from './kriss-paints.mjs';

await prepare({
  // Each turns on the middle of its ring in her hull (the ring survey, build/turn-audit.html):
  // seated at the middle of its foot, a gunhouse that overhangs swung off its ring.
  pivots: {main: [[0.0, 38.46], null, null, [0.0, -31.74], [0.0, -39.61]]},
  name: 'Fletcher', script: 'build/prepare-fletcher-hull.mjs',
  src: 'assets/models/uss_fletcher_war_thunder-maximum-compressed.glb',
  out: 'client/js/render/fletcherHull.data.js',
  credit: '"USS Fletcher" by KojfDiscord (https://skfb.ly/pxJuz), CC BY 4.0',
  // 114.8 m over all, 5.4 m draught to the bottom of her sonar dome, which
  // is the lowest of her model.
  loa: 114.8, draught: 5.4, bow: '+z', groupDepth: 2,
  // In the Satsuma's colours (inSatsuma), her own scheme's decks planked.
  paints: SATSUMA_PAINTS,
  paint: inSatsuma((f) => {
    if (f.kind === 'screw') return 'dark';
    if (f.cy < -0.02) return 'bottom';
    if (f.shell && f.cy < BOOT) return 'boot';
    if (f.kind) return 'grey';
    if (f.up && f.cy > 2) return 'deck';
    return 'grey';
  }),
  paintLines: [0, BOOT], deckPaints: ['wood'], underPaint: 'grey',
  deckFallback: 4.1,
  // Her model is drawn with a deck inside her: her weather deck is read off
  // from over her, not along her sections.
  deckFromAbove: true,
  // The flag the model flies off a staff on her after funnel: a flat sheet
  // that wanted its picture, grey in her paint.
  removeFaces: [{ node: 3, x: [0, 0.4], y: [8.2, 11.1], z: [-10.6, -7.3] }],
  // Thinned no further than a hundred and fifty thousand faces: fewer, and
  // her small fittings came out crumpled.
  decimate: true, hullTris: 150000, mountTris: 8000, hullError: 0.004, amax: 2.0,
  floaters: {},
  wireTubes: {},
  innards: {},
  // Her light guns are cut free of her as the model draws them; her depth
  // charge racks and K-guns stay on her as it draws them.
  kinds: {
    // Her five 5"/38s in their Mk 30 base-ring mounts: 51 and 52 forward,
    // 53 on her after deckhouse facing forward, 54 superfiring over 55 aft.
    main: { boxes: [
      { x: [-2.2, 2.2], y: [3.4, 8.6], z: [34.8, 44] },
      { x: [-2.2, 2.2], y: [6, 11.1], z: [27, 37] },
      { x: [-2.2, 2.2], y: [4, 9.6], z: [-22.4, -15.8], hullToo: true },
      { x: [-2.2, 2.2], y: [5.4, 10.1], z: [-41, -29] },
      { x: [-2.3, 2.3], y: [2.5, 7.2], z: [-46, -36.3], hullToo: true },
    ], gun: { guns: 1, minLen: 1.5, tris: 1400, barrelTris: 200, rests: [0, 0, 0, Math.PI, Math.PI],
      // Each about the middle of its gunhouse, over its base ring.
      pivots: [[0.14, 37.65], [0, 30.1], [0, -19.3], [0, -31.4], [0, -39.4]] } },
    // Her twin Bofors on its tub on her after deckhouse.
    bofors: { boxes: [
      { x: [-1.4, 1.4], y: [9.05, 11.6], z: [-26.8, -24.4] },
    ], gun: { whole: true, tris: 4000, error: 0.01 } },
    // Her six Oerlikons: a pair on her bridge wings, two pairs abreast her
    // after deckhouse.
    oer: { boxes: [
      { x: [3.3, 4.0], y: [6.6, 8.2], z: [24.3, 25.8] }, { x: [-4.0, -3.3], y: [6.6, 8.2], z: [24.3, 25.8] },
      { x: [3.8, 5.2], y: [2.7, 4.2], z: [-14.45, -13.5] }, { x: [-5.2, -3.8], y: [2.7, 4.2], z: [-14.45, -13.5] },
      { x: [3.8, 5.2], y: [2.7, 4.2], z: [-17.2, -16.3] }, { x: [-5.2, -3.8], y: [2.7, 4.2], z: [-17.2, -16.3] },
    ], gun: { whole: true, tris: 2000, error: 0.01, rests: [0, 0, Math.PI / 2, -Math.PI / 2, Math.PI / 2, -Math.PI / 2] } },
    // Her two screws, under her quarter.
    screw: { boxes: [
      { x: [0.8, 4.0], y: [-5.6, -1.9], z: [-52.4, -49.8] },
      { x: [-4.0, -0.8], y: [-5.6, -1.9], z: [-52.4, -49.8] },
    ], min: 20, hullToo: true },
    // Her two quintuple banks of 21-inch tubes on her centreline.
    tubes: { boxes: [
      { x: [-2.2, 2.2], y: [3.6, 7.1], z: [-15.2, -6.4] },
      { x: [-2.2, 2.2], y: [3.6, 7.1], z: [-1.4, 7.4] },
    ], gun: { tubes: 5, tris: 1400, rest: 'axis' } },
  },
});
