// DONOTREDO: the G3 is remade (Dec 2026 remake pass): her own model in the
// Satsuma's colours and look, the model's game traces and strays taken off,
// and checked (no holes, no misshapes, nothing extra; every mounting trains
// about its own seat). Leave her model and this file as they are.
//
// G3, the battlecruiser the Admiralty ordered in 1921 and cancelled under the
// Washington Treaty, cut from the owner's model of her -- "G3
// Class Battlecruiser" by HMS Maid Nelson
// (https://sketchfab.com/3d-models/g3-class-battlecruiser-17b7b66f0b804956b55a564ddee4d409).
// Used with the owner's permission (the model is CC BY-NC-ND 4.0). She is cut
// from the model's own pieces by build/kriss-hull.mjs, as any ship is: her
// hull, her upperworks and every mounting, each where the model has it.
//
// Her mountings, as the model has her refitted: three triple 16-inch, A and B
// forward and X abaft her tower, B and X each with an eight-barrelled pom-pom
// on her roof; eight twin 6-inch, four a side; four 4.7-inch high-angle guns;
// sixteen more pom-poms and her Oerlikons.
//
//   npm i --no-save meshoptimizer@0.22 sharp     (see build/sculpt-source.mjs)
//   node build/prepare-g3-hull.mjs
import { prepare } from './kriss-hull.mjs';
import { SATSUMA_PAINTS, inSatsuma, warspitePaint, BOOT } from './kriss-paints.mjs';

const PI = Math.PI;

const BASE = {
  name: 'G3', script: 'build/prepare-g3-hull.mjs',
  src: 'assets/models/g3_class_battlecruiser-balanced-compressed.glb',
  // 260.9 m over all (856 ft), 9.9 m draught, as designed.
  loa: 260.9, draught: 9.9, bow: '+z', groupDepth: 2,
  // In the Satsuma's paints (see build/kriss-paints.mjs): her weather deck
  // planked, her roofs grey. Her decks are wound either way up in places.
  paints: SATSUMA_PAINTS, deckPaints: ['wood'], paint: inSatsuma(warspitePaint), paintLines: [0, BOOT],
  deckFallback: 7, decimate: true, hullTris: 150000, mountTris: 8000, hullError: 0.004, amax: 2.0,
  // The nets and grilles the model draws as flat sheets under a see-through
  // picture, which drawn solid are black slabs.
  drop: [/net_alpha|grid_\d+_alpha/i],
  // The blast bags and sleeves round her bores go up with her barrels.
  bagsUp: true,
  // Her deck read off her shelter deck and X's barbette over these stations:
  // it is level with the rest of her upper deck.
  deckRuns: [{ z: [-29, 11], y: 6.66 }],
  weldHalves: true,
  // Her after director and the platform it stands on, raised on pillars
  // over her quarterdeck: the model stands them a hand clear of each other.
  floaters: { keep: [{ x: [-5.3, 5.3], y: [9, 20], z: [-90.6, -80.2] }] },
  wireTubes: {}, innards: {},
};

// Every mounting of hers, cut from the model where it stands: each kind
// found by the name the model gives its pieces.
await prepare({
  ...BASE,
  out: 'client/js/render/g3Hull.data.js',
  credit: '"G3 Class Battlecruiser" by HMS Maid Nelson (https://sketchfab.com/3d-models/g3-class-battlecruiser-17b7b66f0b804956b55a564ddee4d409), used with the owner\'s permission',
  rigging: { y: 16 },
  kinds: {
    main: { boxes: [
      { x: [-7, 7], y: [7, 11], z: [59, 85], nodes: [6], hullToo: true },
      { x: [-7, 7], y: [9.5, 16.5], z: [40, 65.5], nodes: [16, 13, 14], hullToo: true },
      { x: [-7, 7], y: [7, 14], z: [-9.5, 16.5], nodes: [38, 35, 36], hullToo: true },
    ], gun: { guns: 3, minLen: 4, tris: 8000, barrelTris: 1500, error: 0.003, rests: [0, 0, PI],
      // Each turns about the middle of its barbette's ring in the model (its
      // plates' bounds: A z 61.4-73.3, B 42.6-54.5, X 1.8-13.6).
      pivots: [[0, 67.35], [0, 48.55], [0, 7.7]] } },
    sec: { auto: { regions: [{}], names: 'bgs068', byNode: true, gap: 0.3, size: [3, 12], minFaces: 300 },
      gun: { guns: 2, minLen: 2, tris: 4000, barrelTris: 600, error: 0.004,
        // The rings they turn on, measured off her hull: their gunhouses
        // overhang aft, so the middle of a gunhouse's foot is 0.76 m off it.
        pivots: [[-11.63, 41.43], [11.63, 41.43], [-9.28, 32.91], [9.28, 32.91],
          [-8.9, -82.43], [8.9, -82.43], [8.8, -93.93], [-8.8, -93.93]] } },
    dp: { auto: { regions: [{}], names: 'bgs064', gap: 0.2, size: [1, 8], minFaces: 300 },
      // No bag-rim rule: it took the top of her shield up with the barrels.
      gun: { guns: 1, minLen: 1.5, tris: 2400, barrelTris: 400, error: 0.005, bagRims: false } },
    pom: { auto: { regions: [{}], names: 'bga008', gap: 0.2, size: [2, 6], minFaces: 300 },
      gun: { whole: true, tris: 2400, error: 0.006 } },
    aa1: { auto: { regions: [{}], names: 'bga007|bga020', gap: 0.2, size: [0.5, 3], minFaces: 150 },
      gun: { whole: true, tris: 800, error: 0.01 } },
  },
});
