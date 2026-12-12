// DONOTREDO: the Matsu is remade (Dec 2026 remake pass) off this script, in
// the Satsuma's colours and look, and checked. Leave it as it is.
//
// IJN Matsu as she was in 1944, off KojfDiscord's "IJN Matsu" (CC BY 4.0,
// credited on the Credits screen), through build/kriss-hull.mjs: her hull, her
// bridge, her two funnels, her masts and her deckhouses as one mesh, and
// every mounting of hers that trains cut free of her, each as the model drew
// it: her two 12.7 cm Type 89 twins (the shielded one on her forecastle, the
// open one aft), her quadruple bank of 61 cm tubes between her funnels, her
// four 25 mm triples and her thirteen 25 mm singles. The game's flag on her
// mainmast gaff is taken off her; her aerials and stays are drawn as wires.
import { prepare } from './kriss-hull.mjs';
import { SATSUMA_PAINTS, inSatsuma, ijnPaint, BOOT } from './kriss-paints.mjs';

const PI = Math.PI;
/** A box round a mounting standing at (x, z), `r` metres each way, from y0 to y1. */
const at = (x, z, y0, y1, r) => ({ x: [x - r, x + r], y: [y0, y1], z: [z - r, z + r] });
// Her 25 mm singles, [x, z, foot]: abreast No.1, abreast her bridge and her
// fore funnel, abreast her tubes, on the platform before her after funnel,
// abreast her mainmast and on her quarterdeck.
const SINGLES = [
  ...[[2.12, 29.2, 4.44], [3.1, 20.2, 4.42], [3.26, 14.1, 3.29], [3.73, -1.8, 3.28], [3.7, -19.4, 3.27]]
    .flatMap(([x, z, y]) => [[-x, z, y], [x, z, y]]),
  [-0.11, -12.45, 4.93], [-2.7, -39.55, 3.27], [1.0, -44.0, 3.27],
];
// Her 25 mm triples, [x, z, foot]: before her bridge, either side of the
// platform over her tubes, and on her after deckhouse.
const TRIPLES = [[0, 24.97, 7.25], [-2.47, -3.76, 4.8], [2.47, -3.76, 4.8], [0, -21.66, 5.45]];

await prepare({
  name: 'Matsu', script: 'build/prepare-matsu-hull.mjs',
  src: 'assets/models/Matsu-balanced-compressed.glb',
  out: 'client/js/render/matsuHull.data.js',
  credit: '"IJN Matsu (War Thunder)" by KojfDiscord, CC BY 4.0',
  // 100 m over all, 3.3 m draught.
  loa: 100, draught: 3.3, bow: '+z', groupDepth: 2,
  bagsUp: true,
  paints: SATSUMA_PAINTS, deckPaints: ['wood'], paint: inSatsuma(ijnPaint), paintLines: [0, BOOT],
  deckFallback: 4.4, decimate: true, hullTris: 150000, mountTris: 8000, hullError: 0.004, amax: 2.0,
  weldHalves: true,
  wireTubes: {},
  innards: {},
  floaters: {},
  // The game's flag on her mainmast gaff.
  removeFaces: [{ node: 3 },
    // Two thin braces each side, from her deck beside her tubes up to her
    // forward funnel's platform, standing where the bank trains abeam.
    { node: 15, x: [1.6, 3.3], y: [2.4, 5.2], z: [4.8, 7.7] },
    { node: 15, x: [-3.3, -1.6], y: [2.4, 5.2], z: [4.8, 7.7] }],
  rigging: { faces: 400, across: 1.5, skin: 0.6 },
  kinds: {
    // Her 12.7 cm/40 Type 89: a single in its shield on her forecastle,
    // trained ahead (`main1`), and a twin open on her quarterdeck, trained
    // astern (`main`).
    main1: { boxes: [{ x: [-2.2, 2.2], y: [4.4, 8.6], z: [30.5, 38.2] }],
      gun: { guns: 1, minLen: 1.5, tris: 2600, barrelTris: 300, faces: [0.9], rests: [0],
        // The barrel is the one long thin piece: the shield's face reads far out.
        test: (p) => p.px1 - p.px0 < 0.5 && p.py1 - p.py0 < 0.5 && p.pz1 - p.pz0 > 2.5 } },
    main: { boxes: [{ x: [-2.4, 2.4], y: [2.7, 6.2], z: [-37.0, -29.8] }],
      gun: { guns: 2, minLen: 1.5, tris: 2600, barrelTris: 400, rests: [PI], faces: [1.03],
        // Its pedestal reaches down through her deck and its deck plate
        // runs wide, so the face read off its breadth is wrong: seated on
        // its ring, the barrels and the recuperators over them taken by shape.
        pivots: [[-0.016, -32.239]],
        test: (p) => p.px1 - p.px0 < 0.5 && p.pz1 - p.pz0 > 3 && p.py1 - p.py0 < 0.5 } },
    // Her quadruple bank of 61 cm tubes on her centreline between her funnels.
    // Its shield's front over the mouths runs to 7.26.
    tubes: { boxes: [{ x: [-2.5, 2.5], y: [2.9, 5.4], z: [-3.0, 7.4] }],
      gun: { tubes: 4, tris: 1800, rest: 'axis', pivots: [[0, 1.752]] } },
    aa3: { boxes: TRIPLES.map(([x, z, y]) => at(x, z, y - 0.3, y + 1.9, 1.6)),
      gun: { whole: true, tris: 900, error: 0.03 } },
    aa1: { boxes: SINGLES.map(([x, z, y]) => at(x, z, y - 0.1, y + 1.9, 1.45)),
      gun: { whole: true, tris: 500, error: 0.03, shared: true } },
  },
});
