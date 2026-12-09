// DONOTREDO: the Wasp is remade (Dec 2026 remake pass): her own model in the
// Satsuma's colours and look, the model's game traces and strays taken off,
// and checked (no holes, no misshapes, nothing extra; every mounting trains
// about its own seat). Leave her model and this file as they are.
//
// USS Wasp (CV-7) off the owner's model of her -- "CV-7 USS Wasp (War
// Thunder)" by KojfDiscord
// (https://sketchfab.com/3d-models/cv-7-uss-wasp-war-thunder-ac6b5efada80485ea8d109e485051545),
// under Creative Commons Attribution 4.0, credited on the game's Credits
// screen -- through build/kriss-hull.mjs.
//
//   npm i --no-save meshoptimizer@0.22 sharp     (see build/sculpt-source.mjs)
//   node build/prepare-wasp-hull.mjs
import { prepare } from './kriss-hull.mjs';
import { SATSUMA_PAINTS, inSatsuma, usnPaint, BOOT } from './kriss-paints.mjs';

const PI = Math.PI;
/** A 5"/25 single at a corner of her flight deck, its pedestal at (x, z). */
const five = (x, z) => ({ x: x > 0 ? [12.4, 18.8] : [-18.8, -12.4], y: [14.8, 17.6], z: [z - 1.6, z + 1.6], nodes: [4, 5] });
const FIVE_Z = [74.7, 66.2, -86.4, -95.2];

await prepare({
  name: 'Wasp', script: 'build/prepare-wasp-hull.mjs',
  src: 'assets/models/cv-7_uss_wasp_war_thunder-balanced-compressed.glb',
  out: 'client/js/render/waspHull.data.js',
  credit: '"CV-7 USS Wasp (War Thunder)" by KojfDiscord (https://sketchfab.com/3d-models/cv-7-uss-wasp-war-thunder-ac6b5efada80485ea8d109e485051545), CC BY 4.0',
  // 225.9 m over all (741 ft 3 in), 6.1 m draught.
  loa: 225.9, draught: 6.1, bow: '+z', groupDepth: 2,
  // Her flight deck is carrier.js's own; the decks left of the model (her
  // hangar deck, her forecastle) are steel, in the Satsuma's grey.
  paints: SATSUMA_PAINTS, deckPaints: ['wood'], paint: inSatsuma(usnPaint, { deck: () => false }), paintLines: [0, BOOT],
  // Thinned no further than a hundred and fifty thousand faces (fewer, and
  // her small fittings came out crumpled), her mountings no further than 8000.
  deckFallback: 9, decimate: true, hullTris: 150000, mountTris: 8000, hullError: 0.004, amax: 2.0,
  // Whatever hangs clear of her goes.
  floaters: {},
  rigging: { y: 20 },
  // Her island to starboard, its guns' platforms at either end of it.
  carrier: { minY: 12, island: { x0: -22, x1: -8.0, z0: -29, z1: 35, face: -8.6 } },
  kinds: {
    // Her eight 5"/25 singles, two at each corner of her flight deck.
    dp: { boxes: FIVE_Z.flatMap((z) => [five(-15, z), five(15, z)]),
      gun: { whole: true, tris: 600, error: 0.01 } },
    // Her four quadruple 1.1-inch, a pair in tubs at either end of her
    // island, one over the other.
    aa4: { boxes: [
      { x: [-14.2, -11.4], y: [20.95, 23.0], z: [26.3, 29.9], nodes: [5] },
      { x: [-16.2, -13.4], y: [18.75, 20.8], z: [29.9, 33.6], nodes: [5] },
      { x: [-14.2, -11.4], y: [20.95, 23.0], z: [-24.4, -20.7], nodes: [5] },
      { x: [-16.6, -13.4], y: [18.75, 20.8], z: [-27.6, -23.7], nodes: [5] },
    ], gun: { whole: true, tris: 500, error: 0.01, rests: [0, 0, PI, PI] } },
    // Her Oerlikons in her galleries along both sides.
    aa1: { auto: { regions: [{ y: [17, 20] }], gap: 0.3, size: [1.8, 2.6], minFaces: 60 },
      gun: { whole: true, tris: 260, error: 0.03 } },
  },
});
