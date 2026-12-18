// DONOTREDO: the Agincourt is remade (Dec 2026 remake pass): her own model in the
// Satsuma's colours and look, the model's game traces and strays taken off,
// and checked (no holes, no misshapes, nothing extra; every mounting trains
// about its own seat). Leave her model and this file as they are.
//
// HMS Agincourt off the owner's model of her -- "HMS Agincourt (1913)" by
// kriss50 (https://skfb.ly/ptuBZ), under Creative Commons Attribution 4.0,
// credited on the game's Credits screen -- through build/kriss-hull.mjs: her
// hull, her two tripods, her funnels, her flying deck and every fitting on
// her as one mesh in the Satsuma's colours, and every mounting of hers that
// trains -- her seven twin 12-inch turrets and her ten 3-inch -- cut free of
// her, each as the model drew it; and her four screws.
//
// The model draws no 6-inch: her battery's guns are not hers here.
//
//   npm i --no-save meshoptimizer@0.22 sharp     (see build/sculpt-source.mjs)
//   node build/prepare-agincourt-hull.mjs
import { prepare } from './kriss-hull.mjs';
import { SATSUMA_PAINTS, inSatsuma, onWeatherDeck, rnPaint, BOOT } from './kriss-paints.mjs';
import { SHIP_CLASSES } from '../shared/ships.js';
import { agincourtReshape } from './agincourt-reshape.mjs';

const PI = Math.PI;
const CLS = SHIP_CLASSES.agincourt;
/** Bow first, starboard (-X) first: the order kriss-hull finds a kind's mountings in. */
const order = (mounts) => [...mounts].sort((a, b) => (Math.abs(b.z - a.z) > 1 ? b.z - a.z : a.x - b.x));
const rests = (mounts) => order(mounts).map((m) => m.rest ?? m.angle);
// The model's pieces: every gunhouse, barrel, hood and chase of her turrets
// in three; her 3-inch, each its pedestal, its shield and its barrel in many
// small pieces.
const MAIN = [55, 57, 59];
const AA3 = [45, 47, 49, 51, 53, 73];
const T = CLS.turrets;
// Her weather decks: her upper deck (7.25-7.6 m) from her stem to its break
// abaft Wednesday, slanting across her, and her quarterdeck (5.0 m) abaft
// it. One station can hold both, so either is planked; the casemates' floors
// in her side forward, at her quarterdeck's height, stay grey.
const onDeck = (f) => onWeatherDeck(f) || (f.cy > 7.15 && f.cy < 7.75) || (f.cz < -14 && f.cy > 4.85 && f.cy < 5.35);

await prepare({
  // Each turns on the middle of its ring in her hull (the ring survey, build/turn-audit.html):
  // seated at the middle of its foot, a gunhouse that overhangs aft swung off its ring.
  pivots: { main: [[0, 61.91], [0, 50.96], [0, 10.54], [-0.03, -5.19], [0, -47.29], [0, -58], [0, -69.21]] },
  name: 'Agincourt', script: 'build/prepare-agincourt-hull.mjs',
  src: 'assets/models/hms_agincourt_1913-maximum-compressed.glb',
  out: 'client/js/render/agincourtHull.data.js',
  credit: '"HMS Agincourt (1913)" by kriss50 (https://skfb.ly/ptuBZ), CC BY 4.0',
  // The blast bags and the sleeves round the bores go up with the barrels
  // (kriss-hull `bagsUp`).
  bagsUp: true, // every gun kind
  // 204.7 m over all, floated at her 8.2 m.
  loa: 204.7, draught: 8.2, bow: '+z',
  paints: SATSUMA_PAINTS, deckPaints: ['wood'],
  paint: inSatsuma((f) => (f.up && !f.kind && f.cy > 2 && f.cy < 12 && f.ny > 0.97 ? 'wood' : rnPaint(f)), { deck: onDeck }),
  paintLines: [0, BOOT],
  // Her upper deck amidships runs on aft from her forecastle at its height to
  // abaft Wednesday; along her side under it the model leaves her battery's
  // trench open, which read as her deck, so it is given by hand.
  deckRuns: [{ z: [-21, 24.5], y: 7.4 }],
  deckFallback: 6, decimate: true, hullTris: 150000, mountTris: 8000, hullError: 0.004, amax: 2.0,
  // Her bottom amidships plated, her port plating there made good off her
  // starboard, and the spar the model drew for her aerial taken off.
  reshape: agincourtReshape,
  floaters: {}, wireTubes: {}, innards: {},
  kinds: {
    // Her seven twin turrets, Sunday to Saturday: Sunday on her forecastle
    // and Monday superfiring over it; Tuesday and Wednesday amidships, back
    // to back; Thursday forward of her mainmast; Friday superfiring over
    // Saturday aft, both facing astern. (A piece is taken only if it lies
    // wholly in one box, and the first box it lies in takes it: each low
    // turret's box ends under the barrels of the one over it.)
    main: { boxes: [
      { x: [-6, 6], y: [2, 11.9], z: [55, 77], nodes: MAIN },
      { x: [-6, 6], y: [2, 17], z: [40, 66], nodes: MAIN },
      { x: [-6, 6], y: [2, 14], z: [1.5, 25], nodes: MAIN },
      { x: [-6, 6], y: [2, 14], z: [-19, 1.4], nodes: MAIN },
      { x: [-6, 6], y: [2, 9.5], z: [-54, -33], nodes: MAIN },
      { x: [-6, 6], y: [9.3, 15], z: [-71, -51], nodes: MAIN },
      { x: [-6, 6], y: [2, 9.6], z: [-84, -62.5], nodes: MAIN },
    ], gun: { guns: 2, minLen: 2, tris: 4000, barrelTris: 1200, rests: [0, 0, 0, PI, 0, PI, PI],
      // Each barrel the chase and the hood round its breech, out of the
      // gunhouse's face.
      test: (q) => q.px1 - q.px0 < 1.4 && q.pz1 - q.pz0 > 2.2 && q.pz0 > 2 && q.py1 - q.py0 < 2.1,
      // On her barbettes' centres, as her arcs were surveyed about.
      pivots: T.map((t) => [t.x, t.z]) } },
    // Her fourteen 6-inch, each its mounting and its barrel (node 61), from
    // the foot of its mounting to over its breech, out to its muzzle as it
    // is stowed.
    sec: { boxes: order(CLS.secondary.mounts).map((m) => {
      const r = m.rest ?? m.angle, mx = m.x + 5.6 * Math.sin(r), mz = m.z + 5.6 * Math.cos(r);
      return { x: [Math.min(m.x, mx) - 1.0, Math.max(m.x, mx) + 1.0], y: [m.my - 0.2, m.my + 1.6],
        z: [Math.min(m.z, mz) - 1.0, Math.max(m.z, mz) + 1.0], nodes: [61] };
    }), gun: { guns: 1, minLen: 2, tris: 1500, barrelTris: 400, rests: rests(CLS.secondary.mounts),
      // Her drum shield stands round the barrel's root and was taken for a
      // sleeve: it rose and tilted with the barrel. Only the barrel goes up.
      bagsUp: false,
      pivots: order(CLS.secondary.mounts).map((m) => [m.x, m.z]) } },
    // Her ten 3-inch, four abreast her fore funnel and six round her mainmast.
    aa3: { boxes: order(CLS.aa.guns[0].mounts).map((m) => {
      // Round its pedestal, out to its muzzle as it is stowed, and from its
      // foot to over its shield: the one on the platform over her after
      // pair's is a deck higher than they are.
      const r = m.rest ?? m.angle, mx = m.x + 3.2 * Math.sin(r), mz = m.z + 3.2 * Math.cos(r);
      return { x: [Math.min(m.x, mx) - 1.1, Math.max(m.x, mx) + 1.1], y: [m.my - 1.3, m.my + 1.3],
        z: [Math.min(m.z, mz) - 1.1, Math.max(m.z, mz) + 1.1], nodes: AA3 };
    }), gun: { guns: 1, minLen: 0.8, tris: 1200, barrelTris: 300, rests: rests(CLS.aa.guns[0].mounts),
      // Their shields' face plates round the barrel went up with it.
      bagsUp: false,
      // On their pedestals' centres, as her arcs were surveyed about.
      pivots: order(CLS.aa.guns[0].mounts).map((m) => [m.x, m.z]) } },
    // Her four screws.
    screw: { auto: { nodes: [111], regions: [{}], size: [0, 6], minFaces: 20, gap: 0.05 } },
  },
});
