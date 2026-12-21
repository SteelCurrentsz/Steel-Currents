// DONOTREDO: the Revenge is remade (Dec 2026 remake pass): her own model in the
// Satsuma's colours and look, the model's game traces and strays taken off,
// and checked (no holes, no misshapes, nothing extra; every mounting trains
// about its own seat). Leave her model and this file as they are.
//
// HMS Revenge off the owner's model of her -- "HMS Revenge 1915" by martyn169
// (https://skfb.ly/oTGEQ), under Creative Commons Attribution 4.0, credited on
// the game's Credits screen -- through build/kriss-hull.mjs: her hull, her
// bridge, her single funnel, her tripod and her boats as one mesh, and every
// mounting of hers that trains cut free of her, each as the model drew it:
// her four twin 15-inch turrets, A and B forward and X and Y aft; her 6-inch
// in their casemates along her sides and abreast her funnel; and her screws.
//
//   npm i --no-save meshoptimizer@0.22 sharp     (see build/sculpt-source.mjs)
//   node build/prepare-revenge-hull.mjs
import { prepare } from './kriss-hull.mjs';
import { loftBottom } from './loft-bottom.mjs';
import { SATSUMA_PAINTS, inSatsuma, warspitePaint, BOOT } from './kriss-paints.mjs';

/** A 6-inch casemate gun whose shield stands at (x, z0), its barrel reaching forward.
 *  Only the gun, its shield and sight (y 5.27-6.67): the casemate's cell round
 *  it (deck to deckhead, 4.59-7.06) stays her hull, and so do the sloped
 *  cheeks of her embrasure (2.3-2.5 m across, the gun 1.33). Taken in, they
 *  trained with the gun, swinging slabs out through her side and leaving her
 *  embrasures open. */
const cas = (x, z0) => ({ x: x > 0 ? [x - 1.0, x + 0.6] : [x - 0.6, x + 1.0], y: [5.15, 6.8], z: [z0 - 0.3, z0 + 7.4], slack: 0.1, hullToo: true });

await prepare({
  name: 'Revenge', script: 'build/prepare-revenge-hull.mjs',
  // The owner's finer upload of the same model (Dec 2026): the same nodes,
  // drawn in more faces than the maximum-compressed copy cut before.
  src: 'assets/models/hms_revenge_1915-balanced-compressed.glb',
  out: 'client/js/render/revengeHull.data.js',
  credit: '"HMS Revenge 1915" by martyn169 (https://skfb.ly/oTGEQ), CC BY 4.0',
  // The blast bags and the sleeves round the bores go up with the barrels
  // (kriss-hull `bagsUp`).
  bagsUp: true, // every gun kind
  // 190.3 m over all (624 ft 3 in), 8.7 m deep load draught.
  loa: 190.3, draught: 8.7, bow: '-x', groupDepth: 2,
  paints: SATSUMA_PAINTS, deckPaints: ['wood'], paint: inSatsuma(warspitePaint), paintLines: [0, BOOT],
  // Thinned to an error of 0.0011 of her size (about 0.2 m), some 430k
  // faces: at 150k and 0.004 (her old model's numbers) the finer model's
  // superstructure walls by her casemates were folded into slopes and a
  // dark band, and at 0.0015 her bridge's bulwark ends came out crumpled.
  // Her mountings no further than 8000.
  deckFallback: 7, decimate: true, hullTris: 300000, mountTris: 8000, hullError: 0.0011, amax: 2.0,
  // Her side's plates met along seams only on points of their own, and the
  // strake under her boot topping stood clear of the one above it: a slit
  // the length of her midbody, her lit insides showing through it. Big
  // faces cut by where their edges lie, every side face cut on the paint
  // lines, and each open seam closed onto the piece beside it.
  weldHalves: true, cutAll: true, seams: { y: [-4, 8], gap: 0.15 },
  // Under water the model is drawn lopsided and ragged: amidships her port
  // side stood up to 1.5 m inside her starboard (z -10 to 30, y -3 to -0.5),
  // her insides showing out through it, and the facets left dark slashes
  // along her bottom; on her port quarter a strip under her boot topping was
  // missing (z -70 to -55). From forward of her outer screws (z -76) to
  // her forefoot (z 88; her fine entry follows her own sections, `fineBow`,
  // and her stem and the ram-shaped forefoot under it are her own) she is
  // plated again in one
  // skin, both sides alike, lofted through her own sections (nodes 3, 4, 13:
  // bottom, boot band, side).
  reshape: (model) => loftBottom(model, { hull: [3, 4, 13], aft: -76, fore: 88, fineBow: 14, aftBlend: 12, corners: true }),
  // Thinned, the new skin folded into lumps along her bilge: kept whole.
  pinUnder: true,
  // Her railings' tubes kept as drawn: thinned, they were folded flat into
  // grey triangles between their stanchions.
  pinFine: 0.05,
  // The rounded plates her quarterdeck has round the bollards on each
  // quarter (her boot band's piece in the model, loose of her deck): thinned,
  // they were pruned away whole and left a hole looking into her hold.
  // And the foot of her forward superstructure's sides abreast the funnel
  // (y 7.45): thinned, it stood clear of her deck, a slit into her insides.
  pinBoxes: [1, -1].flatMap((s) => [
    { x: s > 0 ? [6.9, 9.4] : [-9.4, -6.9], y: [5.1, 5.45], z: [-79.4, -75.4] },
    { x: s > 0 ? [5.5, 9.8] : [-9.8, -5.5], y: [7.3, 10.2], z: [12.5, 34] },
  ]).concat([
    // Her capstans on the forecastle: thinned, their heads came to points.
    { x: [-8, 8], y: [7.35, 8.8], z: [52, 93] },
    // Her anchor cables: each link a ring of its own, pruned away even
    // pinned, so the chains lay on her deck as a few loose links.
    { x: [-8, 8], y: [7.4, 7.75], z: [52, 93], whole: true, thin: 0.3 },
    // Her funnel's cap and the rail round it (crumpled at the lip).
    { x: [-2.6, 2.6], y: [23.6, 26.5], z: [0.8, 8.6] },
  ]),
  floaters: {},
  // Six small fittings low in her forecastle (y 3.6-4.4, inside her plating):
  // the coarser copy of the model stood them clear and \`floaters\` took them;
  // the finer one joins them up, so they go by hand.
  removeFaces: [8, 9, 22, 29].map((node) => ({ node, x: [-6.6, -3.6], y: [3.4, 4.6], z: [64.2, 74.9] })),
  wireTubes: {},
  innards: {},
  rigging: { y: 16 },
  kinds: {
    main: { boxes: [
      // (Not the little plates on her deck under A's muzzles, nor the two
      // under B's: taken in, they went up with the guns.)
      { x: [-6.5, 6.5], y: [6.0, 11.2], z: [40.0, 65.0], not: [{ x: [-2.6, 0.2], y: [6.0, 7.9], z: [61.0, 63.0] }] },
      // (Nor what stands on her deck round B's barbette under his gunhouse:
      // the ladders' rungs up its sides and the ventilators abaft it.)
      { x: [-6.5, 6.5], y: [9.4, 14.8], z: [26.0, 51.0], not: [{ x: [-2.0, 2.0], y: [11.0, 11.8], z: [44.8, 45.8] }, { x: [-7.5, 7.5], y: [8.5, 10.6], z: [25.0, 52.0] }] },
      { x: [-6.5, 6.5], y: [5.8, 10.8], z: [-72.0, -49.0] },
      { x: [-6.5, 6.5], y: [8.6, 13.8], z: [-58.0, -32.5] },
    ], hullToo: true, gun: { guns: 2, minLen: 2, tris: 3600, barrelTris: 500, rests: [0, 0, Math.PI, Math.PI],
      // Each barrel is drawn with its slide and its breech, back into the gunhouse.
      // Each turns on the middle of her barbette (the round ring under her
      // gunhouse, read off the model: A's and B's 10.07 m across, X's top
      // plate 9.4 m, Y's ring). They had turned 3.4-4 m before it, so a
      // turret trained abeam stood off her barbette.
      pivots: [[0, 49.515], [0, 34.85], [0, -55.555], [0, -40.585]],
      // Each gunhouse's face, as it was read before, from her new pivot.
      faces: [4.985, 4.447, 4.446, 4.441], cuts: [0], test: (p) => p.px1 - p.px0 < 2.0 && p.pz1 > 5 && p.py1 - p.py0 < 1.9 } },
    // Her twelve 6-inch Mk XII in casemates, six a side along her main deck
    // from abreast B turret aft past her funnel, trained ahead.
    sec: { boxes: [
      cas(12, 13.5), cas(-12, 13.5), cas(12, 5.3), cas(-12, 5.3), cas(12, -3.0), cas(-12, -3.0),
      cas(12, -11.2), cas(-12, -11.2), cas(12, -23.7), cas(-12, -23.7), cas(9.4, -34.6), cas(-9.4, -34.6),
    ], gun: { whole: true, tris: 900, error: 0.01 }, min: 10 },
    // Her four screws.
    screw: { boxes: [
      { x: [0, 7], y: [-8.6, -4], z: [-80, -70] }, { x: [-7, 0], y: [-8.6, -4], z: [-80, -70] },
      { x: [0, 7], y: [-8.6, -4], z: [-70, -58] }, { x: [-7, 0], y: [-8.6, -4], z: [-70, -58] },
    ], min: 20, hullToo: true },
  },
});
