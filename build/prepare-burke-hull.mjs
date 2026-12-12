// DONOTREDO: the Arleigh Burke is remade (Dec 2026 remake pass): her own model
// in the Satsuma's colours and look, the model's strays taken off, and checked
// (no holes, no misshapes, nothing extra; every mounting trains about its own
// seat). Leave her model and this file as they are.
//
// USS Arleigh Burke (DDG-51) off the owner's model of her -- "1:1 Low poly US
// NAVY DDG-51 USS Arleigh Burke." by Yi Tsung Lee (https://skfb.ly/o7TNV),
// under Creative Commons Attribution 4.0, credited on the game's Credits
// screen -- through build/kriss-hull.mjs: her hull, her superstructure, her
// masts and every fitting on her as one mesh in the Satsuma's colours (steel
// decks: she is a ship of the missile age), and every mounting of hers cut
// free of her as the model drew it: her 5-inch/54 Mk 45, her two 25 mm Mk 38s
// and her two Mk 32 triple tubes; and her two screws. Her two Phalanx are the
// owner's own model of one (render/phalanx.js), on the seats the model's
// stood on.
//
// The model is drawn at her own size, 153.8 m over all, and paints her bottom
// red up to its origin: that is her waterline, 9.4 m over the foot of her
// sonar dome. Her rails are sheets in a texture clear between the bars, and
// are taken off (`clearSheets`): painted solid they were grey walls.
//
//   npm i --no-save meshoptimizer@0.22 sharp     (see build/sculpt-source.mjs)
//   node build/prepare-burke-hull.mjs
import { prepare } from './kriss-hull.mjs';
import { SATSUMA_PAINTS, inSatsuma, usnCruiserPaint, BOOT } from './kriss-paints.mjs';

const OUT = 'client/js/render/burkeHull.data.js';

await prepare({
  name: 'Arleigh Burke', script: 'build/prepare-burke-hull.mjs',
  src: 'assets/models/arleighbruke.glb',
  out: OUT,
  credit: '"1:1 Low poly US NAVY DDG-51 USS Arleigh Burke." by Yi Tsung Lee (https://skfb.ly/o7TNV), CC BY 4.0',
  // The blast bags go up with the barrels (kriss-hull `bagsUp`).
  bagsUp: true, // every gun kind
  loa: 153.8, draught: 9.405, bow: '+z',
  paints: SATSUMA_PAINTS, deckPaints: ['wood'], paint: inSatsuma(usnCruiserPaint, { deck: () => false }), paintLines: [0, BOOT],
  deckFallback: 5, decimate: true, hullTris: 150000, mountTris: 8000, hullError: 0.004, amax: 2.0,
  clearSheets: true,
  // The model's two Phalanx: the owner's own stand in their place.
  removeFaces: [{ node: 4 }],
  floaters: {},
  rigging: { y: 14 },
  kinds: {
    // Her Mk 45 on her forecastle: its faceted gunhouse, its ring, its
    // mantlet and its barrel, all in her one piece.
    main: { boxes: [{ x: [-1.9, 1.9], y: [7.6, 12.3], z: [43.4, 54.5], hullToo: true, nodes: [6] }],
      gun: { guns: 1, minLen: 3, tris: 8000, error: 0.003, rests: [0],
        // Her barrel, drawn a little elevated: the one long narrow run out past the gunhouse.
        // And the sight beside it, out ahead of the gunhouse.
        test: (p) => (p.px1 - p.px0 < 0.7 && p.pz1 > p.face + 4) || (p.pz0 > p.face + 0.5 && p.px1 - p.px0 < 0.5 && p.py0 > 2) } },
    // Her two Mk 38s, one either side amidships, in a piece of their own.
    // No bag rules on the Mk 38: its base disc tilted with the barrel. Its
    // receiver and the ammunition box beside it go up in the yoke.
    mk38: { auto: { regions: [{}], nodes: [8], size: [1, 6], minFaces: 20, gap: 0.5 }, gun: { guns: 1, minLen: 1.0, tris: 3000, error: 0.003, bagsUp: false,
      cradle: [{ x: [-0.3, 0.3], y: [-0.3, 0.3], z: [-1.2, 3.5] }, { x: [-1.1, -0.5], y: [-0.9, 0.9], z: [-1.2, 1.5] }] } },
    // Her two Mk 32 triples, one a side abreast her after launcher.
    tubes: { boxes: [
      { x: [7.4, 9.6], y: [6, 8.3], z: [-46.9, -42.4], hullToo: true, nodes: [6] },
      { x: [-9.6, -7.4], y: [6, 8.3], z: [-46.9, -42.4], hullToo: true, nodes: [6] },
    ], gun: { tubes: 3, tris: 2400, rest: 'axis' } },
    // Her two screws.
    screw: { boxes: [
      { x: [0, 6.3], y: [-9.4, -2.8], z: [-67.3, -65.1], hullToo: true, nodes: [6] },
      { x: [-6.3, 0], y: [-9.4, -2.8], z: [-67.3, -65.1], hullToo: true, nodes: [6] },
    ] },
  },
});
