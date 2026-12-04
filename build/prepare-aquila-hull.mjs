// Aquila off the owner's model of her -- "Aquila (World of Warships)" by
// KojfDiscord
// (https://sketchfab.com/3d-models/aquila-world-of-warships-60c17de24241480984abc30d62e83c0e),
// under Creative Commons Attribution 4.0, credited on the game's Credits
// screen -- through build/kriss-hull.mjs.
//
//   npm i --no-save meshoptimizer@0.22 sharp     (see build/sculpt-source.mjs)
//   node build/prepare-aquila-hull.mjs
import { prepare } from './kriss-hull.mjs';
import { MN_PAINTS, mnPaint, BOOT } from './kriss-paints.mjs';

const PI = Math.PI;

await prepare({
  name: 'Aquila', script: 'build/prepare-aquila-hull.mjs',
  src: 'assets/models/aquila_world_of_warships-balanced-compressed.glb',
  out: 'client/js/render/aquilaHull.data.js',
  credit: '"Aquila (World of Warships)" by KojfDiscord (https://sketchfab.com/3d-models/aquila-world-of-warships-60c17de24241480984abc30d62e83c0e), CC BY 4.0',
  // 231.5 m over all, 7.3 m draught.
  loa: 231.5, draught: 7.3, bow: '+z', groupDepth: 2,
  paints: MN_PAINTS, paint: mnPaint, paintLines: [0, BOOT],
  deckFallback: 9, decimate: true, hullTris: 60000, hullError: 0.004, amax: 2.0,
  // The model stands 1.2 m to port of her centreline.
  shiftX: 1.2, rigging: { y: 22 },
  // The flag at her masthead, and the sheet of flat decals the model's
  // markings and her flag were drawn on.
  drop: ['Object_13', 'Object_26'],
  ...(process.env.NOCV ? {} : { carrier: { minY: 13, island: { x0: -22, x1: -7.0, z0: -33, z1: 38, face: -8.5 } } }),
  // The model draws each mounting as a piece to itself.
  kinds: {
    // Her eight 135 mm/45 singles in sponsons, four a side, either end of
    // her island.
    main: { auto: { regions: [{ y: [11, 17] }], nodes: [79, 80, 81, 82, 83, 84, 85, 86], byNode: true, gap: 1.0, size: [2, 8], minFaces: 2000 },
      gun: { whole: true, tris: 900, error: 0.01 } },
    // Her twelve 65 mm/64 high-angle singles, six a side.
    dp: { auto: { regions: [{ y: [8, 16] }], nodes: [94, 95, 96, 97, 98, 99, 100, 101, 102, 103, 104, 105], byNode: true, gap: 1.0, size: [2, 6], minFaces: 2000 },
      gun: { whole: true, tris: 700, error: 0.01 } },
    // Her twenty-two sextuple 20 mm Breda.
    aa6: { auto: { regions: [{ y: [9, 24] }], nodes: [46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67], byNode: true, gap: 1.0, size: [1, 5], minFaces: 2000 },
      gun: { whole: true, tris: 600, error: 0.015 } },
  },
});
