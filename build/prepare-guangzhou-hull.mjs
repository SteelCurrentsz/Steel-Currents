// DONOTREDO: the Guangzhou is remade (Dec 2026 remake pass): her own model in
// the Satsuma's colours and look, the model's strays taken off, and checked (no
// holes, no misshapes, nothing extra; every mounting trains about its own
// seat). Leave her model and this file as they are.
//
// The PLA Navy destroyer Guangzhou off the owner's model of her -- "Chinese
// PLANavy Guangzhou Ship（中国人民解放军海军广州舰）" by 全斗焕
// (https://skfb.ly/oFMxF), under Creative Commons Attribution 4.0, credited on
// the game's Credits screen -- through build/kriss-hull.mjs: her hull, her
// superstructure, her masts and every fitting on her as one mesh in the
// Satsuma's colours (steel decks, as a ship of her day has), and every
// mounting of hers cut free of her as the model drew it: her two twin AK-130s,
// her two PJ-26 76 mm singles, her four AK-630s, her four RBU-1200s and her
// six torpedo tubes, three a side; and her two screws. The model names its
// pieces for what they are, and each mounting is found by its pieces.
//
//   npm i --no-save meshoptimizer@0.22 sharp     (see build/sculpt-source.mjs)
//   node build/prepare-guangzhou-hull.mjs
import { prepare } from './kriss-hull.mjs';
import { SATSUMA_PAINTS, inSatsuma, usnCruiserPaint, BOOT } from './kriss-paints.mjs';

const OUT = 'client/js/render/guangzhouHull.data.js';
const auto = (nodes, size, gap, gun, more = {}) => ({ auto: { regions: [{}], nodes, size, minFaces: 20, gap, ...more }, gun });

await prepare({
  // Each turns on the middle of its ring in her hull (the ring survey, build/turn-audit.html):
  // seated at the middle of its foot, a gunhouse that overhangs aft swung off its ring.
  pivots: {ciws: [null, null, [4.34, -5.99], [-4.39, -5.97]]},
  name: 'Guangzhou', script: 'build/prepare-guangzhou-hull.mjs',
  src: 'assets/models/PLAGuangzhou-maximum-compressed.glb',
  out: OUT,
  credit: '"Chinese PLANavy Guangzhou Ship" by 全斗焕 (https://skfb.ly/oFMxF), CC BY 4.0',
  // The blast bags and the sleeves round the bores go up with the barrels
  // (kriss-hull `bagsUp`).
  bagsUp: true, // every gun kind
  // 154 m over all, floated on the line the model paints her bottom up to,
  // 6.38 m over her keel.
  loa: 154, draught: +(process.env.DRAUGHT || 6.38), bow: '+z',
  paints: SATSUMA_PAINTS, deckPaints: ['wood'], paint: inSatsuma(usnCruiserPaint, { deck: () => false }), paintLines: [0, BOOT],
  deckFallback: 5, decimate: true, hullTris: 150000, mountTris: 8000, hullError: 0.004, amax: 2.0,
  floaters: {}, innards: {}, wireTubes: {}, clearSheets: true,
  rigging: { y: 14 },
  kinds: {
    // Her two twin AK-130s, one on her forecastle and one on her quarterdeck,
    // each drawn whole in one piece with its fittings in another.
    main: auto([494, 496, 499, 502], [3, 15], 0.3, { guns: 2, minLen: 3, tris: 6000, error: 0.004, face: 1.2,
      rests: [0, Math.PI], pivots: [[-0.134, 47.568], [-0.134, -48.032]],
      // Each barrel is drawn as a tube and again in three thin lengths along
      // it: both elevate.
      test: (q) => q.px1 - q.px0 < 0.8 && q.pz0 > 0.5 && q.pz1 - q.pz0 > 1.5 && q.py1 - q.py0 < 0.7 }),
    // Her two PJ-26 76 mm singles, superfiring over each: gunhouse, ring,
    // barrel and sleeve.
    dp: auto([225, 226, 228, 516, 517, 519, 220, 221, 223, 511, 512, 514], [2, 9], 0.5, { guns: 1, minLen: 1.5, tris: 3000, error: 0.004, face: 1.0,
      rests: [0, Math.PI], pivots: [[0.108, 34.47], [0.108, -34.566]],
      // The barrel, its sleeve and its muzzle brake: every narrow length on
      // the bore's line, back into the gunhouse as far as the sleeve runs.
      test: (q) => q.px1 - q.px0 < 0.45 && q.py0 > 1.4 && q.py1 < 2.1 && q.pz0 > -0.3 && q.pz1 > 2.4 }),
    // Her four AK-630s, two a side abreast her funnels: turret and gun.
    ciws: auto([247, 272, 293, 314, 250, 251, 268, 269, 289, 290, 310, 311], [1, 4], 0.5, { guns: 1, minLen: 0.8, tris: 2000, error: 0.003,
      shared: true, whole: true, rests: [1.5666, -1.5666, 1.5666, -1.5666], pivots: [[4.175, 7.817], [-4.304, 7.817], [4.713, -6.024], [-4.927, -6.024]] }),
    // Her four RBU-1200s, two on her forecastle and two on her quarterdeck:
    // a turntable on its ring and the five-tubed launcher on it.
    rbu: auto([446, 447, 462, 463, 473, 474, 477, 478, 456, 459, 487, 490, 440, 443, 450, 453, 467, 470, 481, 484], [1, 4], 0.5,
      { guns: 1, minLen: 0.8, tris: 3000, error: 0.003, shared: true, whole: true, rests: [-2.8544, -2.8711, -2.8544, -2.8711] }),
    // Her six torpedo tubes, three a side amidships, each a piece of its own.
    tubes: auto([528, 531, 534, 538, 541, 544], [3, 12], 0.3, { tubes: 1, tris: 1200, rest: 'axis' }, { byNode: true }),
    // Her two screws.
    screw: auto([113, 115], [1, 6], 0.3),
  },
});
