// DONOTREDO: the Sovremenny is remade (Dec 2026 remake pass): her own model in
// the Satsuma's colours and look, the model's strays taken off, and checked (no
// holes, no misshapes, nothing extra; every mounting trains about its own
// seat). Leave her model and this file as they are.
//
// The Project 956 destroyer Sovremenny off the owner's model of her --
// "Sovremenny-class destroyer" by SB-129 (https://skfb.ly/pBN6X), under
// Creative Commons Attribution 4.0, credited on the game's Credits screen --
// through build/kriss-hull.mjs: her hull, her superstructure, her masts, her
// Moskit and Uragan launchers and every fitting on her as one mesh in the
// Satsuma's colours (steel decks, as a ship of her day has), and every
// mounting of hers that trains cut free of her: her two twin AK-130s, her four
// AK-630s and her two RBU-1000s; and her two screws.
//
// The model is a Sketchfab export of the whole ship in eleven hundred small
// pieces, her hull in one and every gun out of a handful of its own: each
// mounting is what stands wholly inside its own box. It draws no torpedo
// tubes: hers fire out through her side from behind it (`port` in her
// class's torpedoes; see krissShip.js).
//
//   npm i --no-save meshoptimizer@0.22 sharp     (see build/sculpt-source.mjs)
//   node build/prepare-sovremenny-hull.mjs
import { prepare } from './kriss-hull.mjs';
import { SATSUMA_PAINTS, inSatsuma, usnCruiserPaint, BOOT } from './kriss-paints.mjs';

const OUT = 'client/js/render/sovremennyHull.data.js';
const box = ([x0, x1, y0, y1, z0, z1]) => ({ x: [x0, x1], y: [y0, y1], z: [z0, z1] });
const pair = ([x0, x1, ...rest]) => [box([x0, x1, ...rest]), box([-x1, -x0, ...rest])];

await prepare({
  name: 'Sovremenny', script: 'build/prepare-sovremenny-hull.mjs',
  src: 'assets/models/sovremenny-class_destroyer.glb',
  out: OUT,
  credit: '"Sovremenny-class destroyer" by SB-129, CC BY 4.0',
  // The blast bags and the sleeves round the bores go up with the barrels
  // (kriss-hull `bagsUp`).
  bagsUp: true, // every gun kind
  // 156.5 m over all, floated on the line the model paints her bottom up to,
  // 7.6 m over her keel.
  loa: 156.5, draught: 7.6, bow: '+z',
  paints: SATSUMA_PAINTS, deckPaints: ['wood'], paint: inSatsuma(usnCruiserPaint, { deck: () => false }), paintLines: [0, BOOT],
  deckFallback: 6, decimate: true, hullTris: 150000, mountTris: 8000, hullError: 0.004, amax: 2.0,
  floaters: {}, innards: {}, wireTubes: {},
  rigging: { y: 16 },
  kinds: {
    // Her two twin AK-130s: A on her forecastle, Y on her quarterdeck facing
    // astern. Each a gunhouse with its roof sights and two barrels, over the
    // ring it turns on, which stays with her.
    main: { boxes: [box([-3.2, 3.2, 9.6, 14.5, 44, 58]), box([-3.2, 3.2, 6.5, 11.5, -66, -52])],
      gun: { guns: 2, minLen: 3, tris: 6000, error: 0.004, face: 1.2, rests: [0, Math.PI], pivots: [[0.024, 49.17], [-0.028, -57.2]],
        test: (q) => q.px1 - q.px0 < 0.6 && q.pz1 - q.pz0 > 3 && q.py1 - q.py0 < 0.6 } },
    // Her four AK-630s: two on the sponsons either side of her forward
    // superstructure, two abreast her after funnel. Each a little turret and
    // its six barrels in one casing, over the pedestal it stands on.
    ciws: { boxes: [...pair([2.3, 5.2, 11.85, 12.8, 20.9, 23.3]), ...pair([6.2, 9.1, 10.35, 11.4, -25.6, -23.2])],
      gun: { guns: 1, minLen: 0.8, tris: 2000, error: 0.003, shared: true, whole: true, rests: [1.414, -1.71, 1.414, -1.71],
        pivots: [[3.785, 22.085], [-3.812, 22.104], [7.728, -24.415], [-7.773, -24.417]] } },
    // Her two RBU-1000s, one either side of her hangar: six 300 mm barrels in
    // two rows on a cradle, on a pedestal that trains.
    rbu: { boxes: pair([4.9, 7.3, 7.45, 9.5, -39.4, -37.2]),
      gun: { guns: 1, minLen: 0.8, tris: 3000, error: 0.003, shared: true, whole: true, rests: [0.1, 0.19],
        pivots: [[6.14, -38.365], [-6.152, -38.365]] } },
    // Her two screws.
    screw: { boxes: pair([0.5, 6, -7.5, -1.5, -67, -64]).map((b) => ({ ...b, hullToo: true })) },
  },
});
