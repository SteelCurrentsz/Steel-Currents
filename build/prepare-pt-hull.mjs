// An Elco 80-foot PT boat, cut from the owner's model of one --
// "Elco 80ft PT" by ThomasBeerens
// (https://sketchfab.com/3d-models/elco-80ft-pt-e759cb35865c480f8db77c91020e8f6c).
// Used with the owner's permission (the model is CC BY-NC 4.0). She is cut
// from the model's own pieces by build/kriss-hull.mjs, as any ship is: her
// hull, her upperworks and every mounting, each where the model has it.
//
// Her guns, as the model arms her: the 20 mm Oerlikon on her stern and her two
// twin .50-calibre Brownings in their tubs either side of her cockpit. Her four
// Mark 18 tubes, two a side and angled out, are built with her hull: they do
// not train.
//
//   npm i --no-save meshoptimizer@0.22 sharp     (see build/sculpt-source.mjs)
//   node build/prepare-pt-hull.mjs
import { prepare } from './kriss-hull.mjs';
import { USN_PAINTS, usnPaint, BOOT } from './kriss-paints.mjs';

const PI = Math.PI;

const BASE = {
  name: 'PT', script: 'build/prepare-pt-hull.mjs',
  src: 'assets/models/elco_80ft_pt-balanced-compressed.glb',
  // 24.4 m over all (80 ft 3 in), 1.6 m draught.
  loa: 24.46, draught: 1.6, bow: '+x', groupDepth: 2,
  paints: USN_PAINTS, paint: (f) => (f.up && !f.kind && f.cy > 1.2 ? 'deck' : usnPaint(f)), paintLines: [0, BOOT],
  deckFallback: 2.0, decimate: true, hullTris: 30000, hullError: 0.003, sideIn: 0.2,
};

await prepare({
  ...BASE,
  out: 'client/js/render/ptHull.data.js',
  credit: '"Elco 80ft PT" by ThomasBeerens (https://sketchfab.com/3d-models/elco-80ft-pt-e759cb35865c480f8db77c91020e8f6c), used with the owner\'s permission',
  kinds: {
    // The 20 mm on her stern, trained astern.
    main: { boxes: [{ x: [-1, 1], y: [1, 4], z: [-12, -8], nodes: [4, 6] }],
      gun: { whole: true, tris: 900, error: 0.01, rests: [PI] } },
    // Her twin .50s, the starboard tub forward of the port one.
    aa2: { boxes: [
      { x: [-2, 0], y: [2, 4.5], z: [-0.5, 2.5], nodes: [10, 8] },
      { x: [0, 2], y: [2, 4.5], z: [-7, -4], nodes: [14, 12] },
    ], gun: { whole: true, tris: 600, error: 0.01 } },
  },
});
