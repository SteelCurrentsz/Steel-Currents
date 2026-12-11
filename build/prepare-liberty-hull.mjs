// DONOTREDO: the Liberty is remade (Dec 2026 remake pass): her own model in the
// Satsuma's colours and look, the model's strays taken off, and checked (no
// holes, no misshapes, nothing extra; every mounting trains about its own
// seat). Leave her model and this file as they are.
//
// A Liberty ship off the owner's model of one -- "Liberty ship" by AlanTinka
// (https://skfb.ly/oIxAL), under Creative Commons Attribution 4.0, credited
// on the game's Credits screen -- through build/kriss-hull.mjs: her hull, her
// house, her masts, her booms and every fitting on her as one mesh in the
// Satsuma's colours (a wartime grey; her decks steel, as a merchantman's
// were), and every gun of hers cut free of her as the model drew it: her
// 4-inch on her forecastle platform and on her poop, and the seats of the six
// Oerlikons in her tubs, where the owner's own Oerlikon (the King George V's)
// stands in place of the model's (two more stand on her forecastle platform:
// see shared/ships.js); and her screw.
//
// The model is one piece in one material: her guns are the runs of faces
// standing wholly in their boxes.
//
//   npm i --no-save meshoptimizer@0.22 sharp     (see build/sculpt-source.mjs)
//   node build/prepare-liberty-hull.mjs
import { prepare } from './kriss-hull.mjs';
import { SATSUMA_PAINTS, inSatsuma, usnCruiserPaint, BOOT } from './kriss-paints.mjs';
import { borrowGuns } from './borrow-guns.mjs';

const OUT = 'client/js/render/libertyHull.data.js';

const box = (x, y, z) => ({ x, y, z, hullToo: true });

await prepare({
  name: 'Liberty', script: 'build/prepare-liberty-hull.mjs',
  src: 'assets/models/liberty_ship-maximum-compressed.glb',
  out: OUT,
  credit: '"Liberty ship" by AlanTinka (https://skfb.ly/oIxAL), CC BY 4.0',
  // 134.57 m over all, 8.46 m deep.
  loa: 134.57, draught: 8.46, bow: '+z', groupDepth: 2,
  paints: SATSUMA_PAINTS, deckPaints: ['wood'], paint: inSatsuma(usnCruiserPaint, { deck: () => false }), paintLines: [0, BOOT],
  // Thinned no further than a hundred and fifty thousand faces (fewer, and
  // her small fittings came out crumpled), her mountings no further than 8000.
  deckFallback: 5, decimate: true, hullTris: 150000, mountTris: 8000, hullError: 0.004, amax: 2.0,
  // Whatever hangs clear of her goes.
  floaters: {},
  rigging: { y: 14 },
  // The ensign hanging off her mainmast gaff (drawn as a crumpled sheet).
  removeFaces: [{ node: 4, x: [-0.9, 0.7], y: [18.6, 22.4], z: [-41.8, -35.5] }],
  kinds: {
    // Her 4-inch/50, on her forecastle platform looking forward and on her
    // poop looking aft.
    main: { boxes: [
      box([-1.1, 1.2], [8.4, 10.5], [56, 62.3]),
      box([-1.3, 1.3], [5.5, 7.5], [-67.5, -61]),
    ], gun: { guns: 1, minLen: 1.5, tris: 3000, error: 0.004, rests: [0, Math.PI] } },
    // Her six Oerlikons: four in the tubs at the corners of her flying
    // bridge, two in the tubs on the fore end of her poop deckhouse.
    oer: { boxes: [
      box([3.6, 6.0], [10.5, 13], [-7.2, -5.2]),
      box([-5.7, -3.9], [10.5, 13], [-7.2, -5.2]),
      box([3.6, 5.2], [10.5, 13], [4.6, 6.2]),
      box([-5.1, -3.5], [10.5, 13], [4.6, 6.2]),
      box([1.9, 3.5], [5.5, 8], [-56.2, -54.6]),
      box([-3.5, -1.9], [5.5, 8], [-56.2, -54.6]),
    ], gun: { whole: true, tris: 1500, error: 0.003 } },
    // Her one screw, which turns.
    screw: { boxes: [{ x: [-2.4, 2.4], y: [-6.6, -1.9], z: [-63.0, -60.5] }], min: 20, hullToo: true },
  },
});

// Her Oerlikons, the owner's model of one (the King George V's), in the
// Satsuma's grey and its dark (SATSUMA_GEAR as her palette stores them).
await borrowGuns(OUT, { oer: ['kgv', 'oerlikon'] }, { paint: [[0x25, 0x27, 0x2c], [0x13, 0x14, 0x17]] });
