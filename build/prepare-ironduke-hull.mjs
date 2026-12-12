// DONOTREDO: the Iron Duke is remade (Dec 2026 remake pass): her own model in the
// Satsuma's colours and look, the model's game traces and strays taken off,
// and checked (no holes, no misshapes, nothing extra; every mounting trains
// about its own seat). Leave her model and this file as they are.
//
// HMS Iron Duke, Jellicoe's flagship at Jutland, off the owner's model of
// her -- "HMS Iron Duke" by KojfDiscord
// (https://sketchfab.com/3d-models/hms-iron-duke-war-thunder-bf758ab2aab041d5aa83e0ca367b944f),
// under Creative Commons Attribution 4.0, credited on the game's Credits
// screen -- through build/kriss-hull.mjs.
//
//   npm i --no-save meshoptimizer@0.22 sharp     (see build/sculpt-source.mjs)
//   node build/prepare-ironduke-hull.mjs
import { prepare } from './kriss-hull.mjs';
import { SATSUMA_PAINTS, inSatsuma, renownPaint, BOOT } from './kriss-paints.mjs';

const PI = Math.PI;
/** A 6-inch casemate on her side at z, its gun's port y0..y0+1.4 high. */
const casemate = (side, z, y0) => ({ x: side > 0 ? [8.5, 13.6] : [-13.6, -8.5],
  y: [y0 - 0.15, y0 + 1.25], z: [z - 1.2, z + 1.2], nodes: [75, 79, 89] });
const SIX = [[16.2, 7.4], [19.1, 5.1], [27.5, 5.1], [35.1, 5.1], [42.3, 5.1], [50.3, 5.1]];

await prepare({
  name: 'Iron Duke', script: 'build/prepare-ironduke-hull.mjs',
  src: 'assets/models/hms_iron_duke_war_thunder-balanced-compressed.glb',
  out: 'client/js/render/irondukeHull.data.js',
  credit: '"HMS Iron Duke" by KojfDiscord (https://sketchfab.com/3d-models/hms-iron-duke-war-thunder-bf758ab2aab041d5aa83e0ca367b944f), CC BY 4.0',
  // 189.8 m over all (622 ft 9 in), 9.0 m draught.
  loa: 189.8, draught: 9.0, bow: '+z', groupDepth: 2,
  paints: SATSUMA_PAINTS, deckPaints: ['wood'], paint: inSatsuma(renownPaint), paintLines: [0, BOOT],
  // Thinned no further than a hundred and fifty thousand faces (fewer, and
  // her small fittings came out crumpled), her mountings no further than 8000.
  deckFallback: 8, decimate: true, hullTris: 150000, mountTris: 8000, hullError: 0.004, amax: 2.0,
  wireTubes: {},
  innards: {},
  rigging: { y: 14, faces: 80 },
  floaters: {},
  // Her stern flag.
  drop: ['Object_13'],
  kinds: {
    // Her five twin 13.5-inch turrets, A and B forward, Q amidships facing
    // aft, X and Y aft; each cut whole with its barrels.
    main: { boxes: [
      { x: [-5.6, 5.6], y: [5.9, 10.5], z: [41, 62.5], nodes: [51, 52, 53, 54, 60, 85] },
      { x: [-5.6, 5.6], y: [9.0, 14], z: [28, 49], nodes: [51, 52, 53, 54, 60, 85] },
      { x: [-5.6, 5.6], y: [4.2, 8.8], z: [-29, -7.9], nodes: [51, 52, 53, 54, 60, 85] },
      { x: [-5.6, 5.6], y: [6.6, 11.2], z: [-60, -38.8], nodes: [51, 52, 53, 54, 60, 85],
        // not the sights on Y's roof, under X's barrels
        not: [{ x: [-3, 2.5], y: [7.5, 8.75], z: [-56.5, -52.5] }] },
      { x: [-5.6, 5.6], y: [3.7, 8.2], z: [-73.5, -52.4], nodes: [51, 52, 53, 54, 60, 85] },
    ], gun: { guns: 2, minLen: 3, barrelTris: 900, bagsUp: true, bagR: 0.9, test: (q) => q.px1 - q.px0 < 0.81 && q.py1 - q.py0 < 0.81 && q.pz1 - q.pz0 > 6.0, faceFromRoot: 2.66, tris: 3200, error: 0.005, rests: [0, 0, PI, PI, PI],
      // X's foot is read off the sights of Y under her barrels; set it as
      // Y's is, 1.45 m aft of the middle of its gunhouse.
      pivots: [null, null, null, [0, -45.95], null] } },
    // Her twelve 6-inch guns in casemates, six a side.
    sec: { boxes: [
      ...SIX.map(([z, y]) => casemate(1, z, y)),
      ...SIX.map(([z, y]) => casemate(-1, z, y)),
    ], gun: { whole: true, tris: 500, error: 0.01,
      rests: [...SIX.map(() => PI / 2), ...SIX.map(() => -PI / 2)] } },
    // Her two 3-inch anti-aircraft guns on her after superstructure.
    aa: { boxes: [
      { x: [1, 4.2], y: [10.5, 13.5], z: [-33.6, -30.3], nodes: [80, 81] },
      { x: [-4.2, -1], y: [10.5, 13.5], z: [-33.6, -30.3], nodes: [80, 82] },
    ], gun: { whole: true, tris: 500, error: 0.01, rests: [PI / 2, -PI / 2] } },
  },
});
