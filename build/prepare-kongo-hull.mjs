// IJN Kongo as she was in 1942, off the owner's model of her -- "IJN Kongo"
// by oiopu (https://skfb.ly/o88Sz),
// under Creative Commons Attribution 4.0 -- through build/kriss-hull.mjs:
// her hull, her pagoda, her funnels and her mainmast as one painted mesh, and
// her four twin 35.6 cm turrets, fourteen 15.2 cm casemate guns, four twin
// 12.7 cm, six twin 25 mm, her 13.2 mm machine guns and her four screws cut
// free of her, every one the model's own.
//
// The model comes in her four sections -- bow, forward and after middle body,
// stern -- with the strips that join them whole (the `patch` pieces), and
// with the broken ends drawn for her when she breaks in two (the `crack`
// pieces and their torn insides): those are taken off her, so she is drawn
// whole. Her signal flags, flat cards that wanted their picture, go too.
//
// She is painted in the Satsuma's colours (SATSUMA_PAINTS) and drawn in her
// look (satsumaLook.js) -- the Satsuma's weathered plating and her teak --
// as the Ise and the Hyuga are; the model's own pictures are not used.
//
// Her catapult, between No.3 and No.4, is the model's girder and cradles
// taken off her here and one that trains drawn in their place (see
// seaplaneFits.js).
//
//   npm i --no-save meshoptimizer@0.22 sharp     (see build/sculpt-source.mjs)
//   node build/prepare-kongo-hull.mjs
import { readFileSync } from 'node:fs';
import path from 'node:path';
import { prepare, ROOT } from './kriss-hull.mjs';
import { SATSUMA_PAINTS, satsumaPaint, BOOT } from './kriss-paints.mjs';

const SRC = 'assets/models/ijn_kongo-balanced-compressed.glb';
const PI = Math.PI;

/** The model's nodes by name. */
const NAMES = (() => {
  const b = readFileSync(path.join(ROOT, SRC));
  const j = JSON.parse(b.subarray(20, 20 + b.readUInt32LE(12)).toString('utf8'));
  return j.nodes.map((n) => n.name || '');
})();
/**
 * The meshes of hers that are not drawn when she is whole: her broken ends,
 * and her flags; and her catapult's girder and its two cradles, which
 * seaplaneFits.js draws afresh, on a turntable that trains.
 */
const DROP = NAMES.filter((n) => /_crack_|Razlom|^flag_mesh|^CatapultShape_|^Cradle[12]Shape_/.test(n) && /_0$/.test(n));

// Her weather decks, planked as the Satsuma's are: her forecastle deck and,
// a deck lower, her quarterdeck, flat and low. The decks of her pagoda, her
// shelter deck and her platforms over them are steel.
const PLANKED = 8.9;
// The model draws some of her deck wound upside down (her quarterdeck's), so
// a flat face that low is planked whichever way it was wound.
function paint(f) {
  if (f.kind) return satsumaPaint(f);
  if (f.cy > 3.8 && f.cy < PLANKED && Math.abs(f.ny) > 0.97) return 'wood';
  const k = satsumaPaint(f);
  return k === 'wood' ? 'grey' : k;
}

await prepare({
  name: 'Kongo', script: 'build/prepare-kongo-hull.mjs',
  src: SRC,
  out: 'client/js/render/kongoHull.data.js',
  credit: '"IJN Kongo" by oiopu (https://skfb.ly/o88Sz), CC BY 4.0',
  // The blast bags and the sleeves round the bores go up with the barrels
  // (kriss-hull `bagsUp`).
  bagsUp: true, // every gun kind
  // 222.05 m over all as rebuilt, floated at 9.7 m: her length her hull's,
  // stem to stern, not her ensign staff's.
  loa: 222.05, draught: 9.7, bow: '+z', endsBelow: 16,
  paints: SATSUMA_PAINTS, paint, paintLines: [0, BOOT], deckPaints: ['wood'],
  deckFallback: 7.5, amax: 2.0,
  // Her model as drawn, every face of it.
  decimate: false,
  drop: DROP,
  kinds: {
    // Her four twin 35.6 cm: No.1 and No.2 forward, No.2 superfiring; No.3
    // abaft her mainmast and No.4 on her quarterdeck, both facing aft. Each
    // is a piece of the model to itself, gunhouse and barrels.
    main: { boxes: [
      { x: [-6, 6], y: [7.0, 11.0], z: [54, 76], nodes: [242] },
      { x: [-6, 6], y: [10.0, 13.7], z: [41.3, 63.3], nodes: [246] },
      { x: [-6, 6], y: [8.2, 11.9], z: [-39, -17], nodes: [481] },
      { x: [-6, 6], y: [5.3, 9.3], z: [-80.6, -58.6], nodes: [678] },
    ], gun: { guns: 2, minLen: 4, tris: 4000, barrelTris: 900, rests: [0, 0, PI, PI],
      test: (p) => p.pz1 - p.pz0 > 8 && p.px1 - p.px0 < 1.4 && p.py1 - p.py0 < 2.0 && Math.abs(p.px0 + p.px1) / 2 < 2 } },
    // Her fourteen 15.2 cm/50, seven a side in casemates in her side under
    // her forecastle deck, from abreast No.2 to abreast No.3.
    sec: { auto: { regions: [{}], nodes: [250, 254, 258, 262, 274, 278, 485, 489, 501, 505, 509, 513, 517, 521], byNode: true, size: [1.5, 8], minFaces: 100, gap: 0.02 },
      gun: { whole: true, tris: 600, error: 0.01 } },
    // Her four twin 12.7 cm Type 89, abreast her pagoda and abreast her
    // second funnel.
    ha: { auto: { regions: [{}], nodes: [266, 270, 493, 497], byNode: true, size: [2, 8], minFaces: 2000, gap: 0.02 },
      gun: { whole: true, tris: 1600, error: 0.01 } },
    // Her six twin 25 mm Type 96, about her pagoda and her funnels.
    aa2: { auto: { regions: [{}], nodes: [226, 230, 234, 238, 473, 477], byNode: true, size: [1, 3.5], minFaces: 1000, gap: 0.02 },
      gun: { whole: true, tris: 700, error: 0.02 } },
    // Her 13.2 mm Type 93: two twins on her compass bridge and two abreast
    // her pagoda's foot, and two quadruples on her pagoda.
    mg: { auto: { regions: [{}], nodes: [202, 206, 210, 214, 218, 222], byNode: true, size: [0.5, 3], minFaces: 500, gap: 0.02 },
      // The two singles on her pagoda are drawn trained forward and in, sixty
      // degrees off her bow: stowed as they are drawn.
      gun: { whole: true, tris: 500, error: 0.02, rests: [undefined, undefined, undefined, undefined, -PI / 3, PI / 3] } },
    // Her four screws.
    screw: { boxes: [
      { x: [4.4, 8.7], y: [-8, -3.7], z: [-80.6, -77.4] },
      { x: [-9.4, -5.0], y: [-8, -3.7], z: [-80.6, -77.4] },
      { x: [0.9, 5.3], y: [-9.2, -4.8], z: [-88.2, -85.1] },
      { x: [-5.9, -1.5], y: [-9.2, -4.8], z: [-88.2, -85.1] },
    ], min: 20, hullToo: true, nodes: [708, 724, 728, 756] },
  },
});
