// DONOTREDO: the Yukikaze is remade (Dec 2026 remake pass): her own model in
// the Satsuma's colours and look, the model's game traces and strays taken
// off, and checked (no holes, no misshapes, nothing extra; every mounting
// trains about its own seat). Leave her model and this file as they are.
//
// IJN Yukikaze off KojfDiscord's "IJN Yukikaze (War Thunder) Leviathans"
// (CC BY 4.0, credited on the Credits screen), through build/kriss-hull.mjs.
import { prepare } from './kriss-hull.mjs';
import { SATSUMA_PAINTS, inSatsuma, ijnPaint, BOOT } from './kriss-paints.mjs';

const PI = Math.PI;
const at = (x, z, y0, y1, r) => ({ x: [x - r, x + r], y: [y0, y1], z: [z - r, z + r] });
// Her 25 mm triples, [x, z, foot]: in the tub before her bridge, on either
// wing of the platform abaft her fore bank, on the searchlight platform abaft
// her mainmast and on her after deckhouse where No.2 stood.
const TRIPLES = [[0, 31.47, 7.61], [-2.83, 0.33, 7.1], [2.83, 0.33, 7.1], [-1.55, -24.07, 7.17], [0, -28.5, 5.77]];
// Her 25 mm singles, [x, z, foot]: three a side along her forecastle, a pair
// abreast her after bank, two pairs abreast her after deckhouse and a pair on
// her quarterdeck.
const SINGLES = [[3.9, 32.8, 6.0], [3.98, 28.8, 6.0], [3.98, 25.35, 6.0], [4.25, -16.8, 3.9],
  [3.95, -27.0, 3.9], [3.8, -30.8, 3.9], [2.9, -50.5, 3.9]].flatMap(([x, z, y]) => [[-x, z, y], [x, z, y]]);

await prepare({
  name: 'Yukikaze', script: 'build/prepare-yukikaze2-hull.mjs',
  src: 'assets/models/Yukikaze-balanced-compressed.glb',
  out: 'client/js/render/yukikaze2Hull.data.js',
  credit: '"IJN Yukikaze (War Thunder) Leviathans" by KojfDiscord, CC BY 4.0',
  loa: 118.5, draught: 3.76, bow: '+z', groupDepth: 2,
  bagsUp: true,
  paints: SATSUMA_PAINTS, deckPaints: ['wood'], paint: inSatsuma(ijnPaint), paintLines: [0, BOOT],
  deckFallback: 5.0, decimate: true, hullTris: 150000, mountTris: 8000, hullError: 0.004, amax: 2.0,
  weldHalves: true,
  wireTubes: {},
  innards: {},
  floaters: {},
  // The game's flag on her ensign staff.
  removeFaces: [{ node: 10 }],
  // Her twins turn on the rings under their gunhouses (the ring survey,
  // found the whole way round), not on their feet's middles: No.1's foot
  // runs aft over her deck, No.3's out to starboard.
  // The triple before her bridge turns on its pedestal, forward of its
  // foot's middle (its seat ring runs aft under its layer).
  pivots: { main: [[0, 41.89], [0, -36.57]], aa3: [[0, 31.47], null, null, null, null] },
  kinds: {
    // Her 12.7 cm/50 Type 3 twins: No.1 on her forecastle and No.3 on her
    // quarterdeck (No.2's place given over to a 25 mm triple in 1944).
    // Her anchor cable and capstans run on her forecastle under No.1's muzzles.
    main: { boxes: [{ x: [-2.8, 2.8], y: [5.5, 10.2], z: [37.6, 47.4], not: [{ y: [5.5, 6.7], z: [44.5, 48] }] },
      { x: [-2.8, 2.8], y: [3.4, 8.1], z: [-42.1, -32.4] }],
      gun: { guns: 2, minLen: 1.5, tris: 2600, barrelTris: 400, rests: [0, PI], faces: [2.4, 2.41],
        // Her barrels, root to muzzle: the long thin runs at her trunnions'
        // height (No.3's face reads off the hoods on her gunhouse's roof).
        test: (p) => p.px1 - p.px0 < 0.5 && p.py1 - p.py0 < 0.5 && p.py0 > 1.0 && p.pz1 - p.pz0 > 2.0 } },
    // Her two quadruple banks of 61 cm tubes on her centreline, the one
    // between her funnels and the one abaft them.
    tubes: { boxes: [{ x: [-2.6, 2.6], y: [4.4, 7.45], z: [0.2, 10.0] }, { x: [-2.6, 2.6], y: [3.4, 6.45], z: [-17.2, -7.3] }],
      gun: { tubes: 4, tris: 1800, rest: 'axis' } },
    // From just under each foot: the platforms' frames under them are hers.
    aa3: { boxes: TRIPLES.map(([x, z, y]) => at(x, z, y - 0.12, y + 1.9, 1.6)),
      gun: { whole: true, tris: 900, error: 0.03 } },
    aa1: { boxes: SINGLES.map(([x, z, y]) => at(x, z, y - 0.1, y + 1.9, 1.4)),
      gun: { whole: true, tris: 500, error: 0.03, shared: true } },
  },
});
