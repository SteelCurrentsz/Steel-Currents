// IJN Ise off the owner's model of her sister -- "Japanese Battleship Hyuga"
// by kriss50 (https://skfb.ly/ptuAM), under Creative Commons Attribution 4.0,
// credited on the game's Credits screen; the two were alike in 1941 --
// through build/kriss-hull.mjs: her hull, her pagoda, her funnel and her
// mainmast as one painted mesh, and her six twin 35.6 cm turrets, sixteen
// 14 cm, four twin 12.7 cm, ten twin 25 mm and four screws cut free of her.
//
// Painted in the Satsuma's colours (SATSUMA_PAINTS) and drawn in her look
// (satsumaLook.js), as her sister the battlecarrier Hyuga is. The model's
// mainmast yard and its lifts, drawn as flat sheets -- the yard ten metres across and three
// centimetres thick that reads as a paddle from most angles, is taken off
// her; ise.js gives her a round spar and lifts in their place.
//
// Her description, which build/prepare-ise-hull.mjs cuts her by, and
// build/prepare-owari-hull.mjs cuts the Owari by.
import { SATSUMA_PAINTS, satsumaPaint, BOOT } from './kriss-paints.mjs';
import { CASEMATES, along, edgeAt } from '../client/js/render/iseLines.js';

// The round of her gunwale along her battery, under the side ise.js carries
// up to her forecastle deck there (see CASEMATES): plating, and not the
// planking a face looking up is given, or it reads as a ledge along her.
// Abaft where the slant her forecastle deck ends on meets her side, her
// gunwale is the open deck's, as the model paints it.
const gunwale = (f) => f.hull && f.cy > 3.2 && f.cy < 5.45 && f.cz > CASEMATES.z0 && f.cz < CASEMATES.z1
  && along(CASEMATES.side, f.cz) - edgeAt(f.cz) < 0.3 && Math.abs(f.cx) > along(CASEMATES.side, f.cz) - 0.6;

/** The Ise's description, for build/kriss-hull.mjs (the Owari is cut from it too, see build/prepare-owari-hull.mjs). */
export const iseConfig = () => ({
  name: 'Ise', script: 'build/prepare-ise-hull.mjs',
  src: 'assets/models/japanese_battleship_hyuga-maximum-compressed.glb',
  out: 'client/js/render/iseHull.data.js',
  credit: '"Japanese Battleship Hyūga" by kriss50 (https://skfb.ly/ptuAM), CC BY 4.0',
  // The blast bags and the sleeves round the bores go up with the barrels
  // (kriss-hull `bagsUp`).
  bagsUp: true,
  loa: 215.8, draught: 9.2, bow: '+z',
  paints: SATSUMA_PAINTS, paint: (f) => (gunwale(f) ? 'grey' : satsumaPaint(f)), paintLines: [0, BOOT], deckPaints: ['wood'],
  deckFallback: 8, amax: 2.0,
  // Her model as drawn, every face of it: thinned, her platforms, rails and
  // ladders came apart into slivers.
  decimate: false,
  // Her mainmast yard: a flat sheet (see above), and not the mast it crosses;
  // and its two lifts, up from its ends to the mast, flat straps likewise.
  removeFaces: [
    { x: [-5.2, 5.2], y: [38.9, 39.9], z: [-41.16, -41.07] },
    { x: [0.04, 3.3], y: [39.7, 42.0], z: [-41.45, -41.1] },
    { x: [-3.3, -0.04], y: [39.7, 42.0], z: [-41.45, -41.1] },
    // Flat ribbons the model hangs down her sides from abreast her bridge
    // to her quarter, tens of metres long and slanting across her plating:
    // they read as broken poles through her.
    { node: 245, x: [-15, 15], y: [4.9, 6.3], z: [-76, -29], minLen: 6 },
    { node: 247, x: [-16, 16], y: [4.9, 6.3], z: [-32, 15], minLen: 6 },
    // And across her upper deck and her forecastle.
    { node: 247, x: [-16, 16], y: [6.3, 11], z: [-32, 110], minLen: 6 },
    // The waterway bar along her forecastle deck's edge over her battery,
    // which ise.js carries out to her side (see CASEMATES there): left on
    // it, it would lie across her planking there as a grey ribbon. Its sides
    // and the deck's edge under it, and its top.
    ...[-1, 1].flatMap((s) => [
      { node: 235, x: s < 0 ? [-14.2, -9.4] : [9.4, 14.2], y: [6.88, 7.3], z: [-6, 56], upright: true },
      { node: 235, x: s < 0 ? [-14.2, -9.4] : [9.4, 14.2], y: [7.04, 7.3], z: [-6, 56], thin: 0.25 },
      { node: 235, x: s < 0 ? [-9.4, -7.9] : [7.9, 9.4], y: [6.95, 7.4], z: [48, 69.4], upright: true },
      { node: 235, x: s < 0 ? [-9.4, -7.9] : [7.9, 9.4], y: [7.1, 7.45], z: [48, 69.4], thin: 0.25 },
      // And the plate the model draws as her side from abreast No.2 to her
      // bow, and the lip on it, four long faces: abreast No.2 it stood in the
      // battery and stood up out of the deck over it; ise.js draws it forward
      // of the battery (CASEMATES.fore).
      { x: s < 0 ? [-8.45, -7.9] : [7.9, 8.45], y: [4.7, 7.5], z: [55.7, 77.5], minLen: 15 },
      // And the lip along her forecastle deck's slanting edge abaft her
      // battery, which ise.js closes under (CASEMATES.well): a sliver that
      // read as a dark line across her planking.
      { node: 235, x: s < 0 ? [-11.1, -4.5] : [4.5, 11.1], y: [6.95, 7.1], z: [-10.5, 4], upright: true },
      { node: 235, x: s < 0 ? [-11.1, -4.5] : [4.5, 11.1], y: [6.95, 7.1], z: [-10.5, 4], thin: 0.12 },
    ]),
  ],
  // The rail the model runs along her forecastle deck's edge, from abaft her
  // funnel to forward of No.2: ise.js carries that deck out to her side over
  // her battery, and the rail out with it (see CASEMATES there), so the
  // model's would stand in the middle of it. Its stanchions and its courses,
  // and not the bitts and ladders beside them; and the scraps of plating
  // along that edge.
  remove: [-1, 1].flatMap((s) => [
    { x: s < 0 ? [-13.9, -6.9] : [6.9, 13.9], y: [6.9, 8.4], z: [-6.5, 56.2], nodes: [247], minSize: 0.9, slack: 0.05, wires: true },
    { x: s < 0 ? [-8.45, -7.85] : [7.85, 8.45], y: [7.1, 8.4], z: [55.5, 70.47], nodes: [247], minSize: 0.9, slack: 0.05, wires: true },
    { x: s < 0 ? [-14, -9] : [9, 14], y: [6.9, 7.2], z: [-6, 56], nodes: [235], hullToo: true, slack: 0.05 },
    // The ladder down off her forecastle deck's slanting edge abaft her
    // battery, and the broken rail along it, which ise.js draws whole
    // (CASEMATES.well).
    { x: s < 0 ? [-8.4, -4.7] : [4.7, 8.4], y: [4.6, 8.1], z: [-10.1, -5.9], nodes: [247], slack: 0.05, wires: true },
    { x: s < 0 ? [-8.4, -6.2] : [6.2, 8.4], y: [4.6, 7.0], z: [-9.0, -5.9], nodes: [241], slack: 0.05 },
  ]),
  kinds: {
    // Her sixteen 14 cm/50, eight a side, in the battery under her upper deck
    // from abaft her funnel to No.2's barbette: each a round shield on its
    // pedestal and its barrel, the model's own, and every one of them drawn
    // trained along her side -- the after two of a side aft, the rest forward.
    // They are all the one piece of the model (its node 131), so each is cut
    // by a box round it, port side aft to forward and then starboard; each
    // trains about the middle of its shield.
    sec: { boxes: [
      { x: [9.8, 12.5], y: [5.4, 7.1], z: [-1.5, 6.1] },
      { x: [11.3, 13.9], y: [5.4, 7.1], z: [3.8, 11.3] },
      { x: [11.2, 14.9], y: [5.4, 7.1], z: [17.9, 25.1] },
      { x: [11, 13.9], y: [5.4, 7.1], z: [25.2, 32.6] },
      { x: [10.6, 13.5], y: [5.4, 7.1], z: [32.9, 40.3] },
      { x: [10, 12.9], y: [5.4, 7.1], z: [39.9, 47.3] },
      { x: [9, 11.7], y: [5.4, 7.1], z: [47.75, 55.3] },
      { x: [7.3, 9.95], y: [5.4, 7.1], z: [53.5, 61.1] },
      { x: [-12.5, -9.8], y: [5.4, 7.1], z: [-1.5, 6.1] },
      { x: [-13.9, -11.3], y: [5.4, 7.1], z: [3.8, 11.3] },
      { x: [-14.9, -11.2], y: [5.4, 7.1], z: [17.9, 25.1] },
      { x: [-13.9, -11], y: [5.4, 7.1], z: [25.2, 32.6] },
      { x: [-13.5, -10.6], y: [5.4, 7.1], z: [32.9, 40.3] },
      { x: [-12.9, -10], y: [5.4, 7.1], z: [39.9, 47.3] },
      { x: [-11.7, -9], y: [5.4, 7.1], z: [47.75, 55.3] },
      { x: [-9.95, -7.3], y: [5.4, 7.1], z: [53.5, 61.1] },
    ], nodes: [131], min: 100, gun: { whole: true, tris: 360, error: 0.02,
      pivots: [[11.18, 4.8], [12.6, 10.02], [12.54, 19.2], [12.37, 26.48], [11.99, 34.21], [11.38, 41.16], [10.37, 49.02], [8.72, 54.8], [-11.18, 4.8], [-12.6, 10.02], [-12.54, 19.2], [-12.37, 26.48], [-11.99, 34.21], [-11.38, 41.16], [-10.37, 49.02], [-8.72, 54.8]],
      rests: [3.062, 3.055, 0.263, 0.159, 0.157, 0.157, 0.037, 0, -3.062, -3.055, -0.263, -0.159, -0.157, -0.157, -0.037, -0] } },
    // Her four twin 12.7 cm high-angle guns, two a side abreast her bridge.
    ha: { auto: { regions: [{}], nodes: [123, 125, 127, 129], size: [2, 7], minFaces: 2000, gap: 0.02 }, gun: { whole: true, tris: 900, error: 0.02 } },
    // Her ten twin 25 mm, about her bridge and her funnel and on her mainmast.
    aa2: { auto: { regions: [{}], nodes: [151, 153, 155, 157, 159, 161, 163, 165, 167, 169], size: [1, 3.5], minFaces: 2000, gap: 0.02 }, gun: { whole: true, tris: 500, error: 0.03 } },
    // Her four screws, the inner pair aft of the outer.
    screw: { boxes: [
      { x: [0.6, 5.2], y: [-8.8, -4.6], z: [-86.2, -83.1] },
      { x: [-5.2, -0.6], y: [-8.8, -4.6], z: [-86.2, -83.1] },
      { x: [4.9, 9.4], y: [-8.0, -3.9], z: [-77.1, -74.1] },
      { x: [-9.4, -4.9], y: [-8.0, -3.9], z: [-77.1, -74.1] },
    ], min: 20, hullToo: true, nodes: [115] },
    // And her six twin 35.6 cm turrets: two forward, No.2 superfiring; two
    // amidships between her funnel and her mainmast, both facing aft, No.3
    // superfiring over No.4; and two aft, No.5 superfiring. The lower of each
    // pair is cut first, so the barrels of the one over it go with their own.
    main: { boxes: [
      { x: [-5, 5], y: [8.4, 11.9], z: [53.3, 75.2], hullToo: true, slack: 0.05 },
      { x: [-5, 5], y: [11.5, 15.2], z: [40.5, 62.0], hullToo: true, slack: 0.05 },
      { x: [-5, 5], y: [6.35, 9.85], z: [-37.3, -15.4], hullToo: true, slack: 0.05 },
      { x: [-5, 5], y: [9.45, 12.8], z: [-25.0, -2.9], hullToo: true, slack: 0.05 },
      { x: [-5, 5], y: [6.35, 9.85], z: [-80.5, -58.7], hullToo: true, slack: 0.05 },
      { x: [-5, 5], y: [8.95, 12.6], z: [-69.5, -46.2], hullToo: true, slack: 0.05 },
    ], gun: { guns: 2, minLen: 4, tris: 3000, barrelTris: 800, rests: [0, 0, Math.PI, Math.PI, Math.PI, Math.PI],
      // No.2 and No.4 on the middle of their rings in her hull (the ring
      // survey, build/turn-audit.html); at the old ring centres they swung a
      // metre off them when trained.
      pivots: [[0, 59.42], [0, 47.76], [0, -21.5], [0, -10.16], [0, -64.8], [0, -52.3]],
      test: (p) => p.pz1 - p.pz0 > 4 && p.px1 - p.px0 < 1.4 && p.py1 - p.py0 < 1.4 && Math.abs(p.px0 + p.px1) / 2 < 2,
      faces: [4.4, null, 4.4, null, null, null],
      // Bags begin at the face: the fittings on her deck under the lower
      // turrets' muzzles went up with the guns (`bagReach`).
      bagReach: 2.5 } },
  },
});
