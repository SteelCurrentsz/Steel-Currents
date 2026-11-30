// S-100 off the owner's model of her -- "S-100 (War Thunder)" by KojfDiscord
// (https://skfb.ly/pvYrn), under Creative Commons Attribution 4.0, credited
// on the game's Credits screen -- through build/kriss-hull.mjs: her hull, her
// forecastle with its two tubes in it, her Kalottenbrücke and her deckhouse
// as one mesh painted in the Kriegsmarine's light grey, and every gun of hers
// that trains cut free of her, each as the model drew it: the 2 cm in its tub
// in her forecastle, the twin 2 cm amidships, and her gun aft.
//
// The model is drawn a part to a piece: each gun is found by its pieces.
//
//   npm i --no-save meshoptimizer@0.22 sharp     (see build/sculpt-source.mjs)
//   node build/prepare-sboat-hull.mjs
import { prepare } from './kriss-hull.mjs';
import { KM_PAINTS, kmPaint, BOOT } from './kriss-paints.mjs';

const PI = Math.PI;

await prepare({
  name: 'S-100', script: 'build/prepare-sboat-hull.mjs',
  src: 'assets/models/s-100_war_thunder-maximum-compressed.glb',
  out: 'client/js/render/sboatHull.data.js',
  credit: '"S-100 (War Thunder)" by KojfDiscord (https://skfb.ly/pvYrn), CC BY 4.0',
  // 34.94 m over all, 1.67 m draught.
  loa: 34.94, draught: 1.67, bow: '+z', groupDepth: 2,
  paints: KM_PAINTS, paint: (f) => (f.up && !f.kind && f.cy > 1.2 ? 'deck' : kmPaint(f)), paintLines: [0, BOOT],
  deckFallback: 2.2, decimate: true, hullTris: 40000, hullError: 0.003, sideIn: 0.2,
  kinds: {
    // Her gun aft, on its bandstand, laid astern.
    main: { boxes: [{ x: [-1.2, 1.2], y: [1.5, 4], z: [-12.2, -8.4], nodes: [16, 17, 37] }],
      gun: { whole: true, tris: 1600, error: 0.01, rests: [PI] } },
    // The 2 cm in the tub in her forecastle.
    aa1: { boxes: [{ x: [-1, 1], y: [1.4, 4], z: [12, 15], nodes: [23, 9, 32] }],
      gun: { whole: true, tris: 900, error: 0.01 } },
    // The twin 2 cm on the platform amidships.
    aa2: { boxes: [{ x: [-1, 1], y: [1.6, 4], z: [-4.4, -0.6], nodes: [38, 12] }],
      gun: { whole: true, tris: 900, error: 0.01 } },
  },
});
