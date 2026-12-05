// IJN Hyuga as the battlecarrier she was rebuilt into in 1943, off the
// owner's model -- "Ise-class battleship" by kriss50
// (https://skfb.ly/ptM6K), under Creative Commons Attribution 4.0, credited
// on the game's Credits screen -- through build/kriss-hull.mjs: her hull, her
// pagoda, her funnel, her mainmast and her flight deck as one painted mesh,
// and her four twin 35.6 cm turrets, eight twin 12.7 cm, her 25 mm and four
// screws cut free of her.
//
// She is painted in the Satsuma's colours (SATSUMA_PAINTS) and drawn in her
// look (satsumaLook.js): the model comes untextured.
//
// What is taken off her: the rail the model runs from her flight deck down
// through her upper deck to her funnel; her mainmast yard's raked arms, drawn as flat straps
// (hyuga.js draws them round), and the model's nets (its alpha-textured material,
// which drawn without its picture is a solid sheet: the one stretched right
// across her flight deck at its edges' height, and the splinter mattresses
// about her bridge).
//
//   npm i --no-save meshoptimizer@0.22 sharp     (see build/sculpt-source.mjs)
//   node build/prepare-hyuga-hull.mjs
import { prepare } from './kriss-hull.mjs';
import { SATSUMA_PAINTS, satsumaPaint } from './kriss-paints.mjs';

const PI = Math.PI;
/** Her flight deck, over her quarter abaft her mainmast, planked; the model draws it wound either way up. */
const FLIGHT = { z: -28.5, y0: 10.9, y1: 12.0 };
/** Her weather decks are planked up to here: the pagoda's and the funnel's platforms over them are steel. */
const PLANKED = 9.9;
function paint(f) {
  if (f.kind || !f.up) return satsumaPaint(f);
  if (f.cz < FLIGHT.z && f.cy > FLIGHT.y0 && f.cy < FLIGHT.y1 && Math.abs(f.ny) > 0.95) return 'wood';
  // Her forecastle and her upper deck, whichever piece of the model draws
  // them: flat and low.
  if (f.cy > 4.5 && f.cy < PLANKED && Math.abs(f.ny) > 0.97) return 'wood';
  const k = satsumaPaint(f);
  return k === 'wood' && f.cy > PLANKED ? 'grey' : k;
}

// Her 25 mm: triples on the sponsons along her flight deck and about her
// bridge, her funnel and her mainmast, and singles on her flight deck.
const AA = [140, 142, 144, 146, 148, 150, 152, 156, 158, 160, 162, 164, 166, 168, 170, 172, 174, 176];

await prepare({
  name: 'Hyuga', script: 'build/prepare-hyuga-hull.mjs',
  src: 'assets/models/HyugaBattleCarrier.glb',
  out: 'client/js/render/hyugaHull.data.js',
  credit: '"Ise-class battleship" by kriss50 (https://skfb.ly/ptM6K), CC BY 4.0',
  // 219.62 m over all as rebuilt, floated at 9.0 m.
  loa: 219.6, draught: 9.0, bow: '+z',
  paints: SATSUMA_PAINTS, paint, paintLines: [0, 0.6], deckPaints: ['wood'],
  deckFallback: 8, amax: 2.0,
  // Her model as drawn, every face of it: thinned, her platforms, rails and
  // ladders came apart into slivers.
  decimate: false,
  // Her hull plating, which the model draws in four sections: the one
  // abreast her pagoda (258) as well as the long ones either side of it.
  hull: [254, 256, 258, 260],
  // The nets (material 0): solid sheets without their picture.
  drop: ['Object_4', 'Object_6', 'Object_8', 'Object_82', 'Object_84'],
  // Her mainmast yard's two raked arms, drawn as flat straps that read as
  // paddles from most angles: hyuga.js draws them round.
  removeFaces: [
    // A rail the model runs from the fore end of her flight deck straight
    // down through her upper deck, abreast No.3 and No.4, to the foot of her
    // funnel: a pole through her superstructure, each side -- its faces run
    // tens of metres from the one end to the other. Its feet at the funnel
    // go with it; her flight deck's own short fittings are kept.
    { node: 206, x: [-10, 10], y: [7, 12.3], z: [-110, 18], minLen: 6 },
    { node: 206, x: [-10, 10], y: [7, 8.2], z: [15, 18] },
    // Flat ribbons the model hangs down her sides abreast No.3 and No.4,
    // slanting across her plating (the Ise's, too).
    { node: 236, x: [-16, 16], y: [5.3, 6.0], z: [-29, 15], minLen: 10 },
    { x: [0.05, 3.6], y: [39.8, 42.3], z: [-42.7, -42.55] },
    { x: [-3.6, -0.05], y: [39.8, 42.3], z: [-42.7, -42.55] },
  ],
  kinds: {
    // Her four twin 35.6 cm: No.1 and No.2 forward, No.2 superfiring; No.3
    // and No.4 amidships abaft her funnel, both facing aft, No.3 superfiring
    // over No.4. The lower of each pair is cut first, so the barrels of the
    // one over it go with their own. Each turns about the middle of the ring
    // it stands on; the light guns on their roofs turn with them, and are cut
    // with them before her light guns are.
    main: { boxes: [
      { x: [-5, 5], y: [8.4, 12.1], z: [55.0, 77.0], nodes: [184, 178] },
      { x: [-5, 5], y: [11.5, 16.7], z: [42.6, 64.5], nodes: [184, 178, 154] },
      { x: [-5, 5], y: [6.6, 9.68], z: [-35.6, -13.9], nodes: [186, 178] },
      { x: [-5, 5], y: [9.4, 14.0], z: [-23.0, -1.4], nodes: [186, 178, 158, 168] },
    ], gun: { guns: 2, minLen: 4, tris: 3200, barrelTris: 900, rests: [0, 0, PI, PI],
      pivots: [[0, 62.37], [0, 49.78], [0, -21.08], [0, -8.55]],
      test: (p) => p.pz1 - p.pz0 > 4 && p.px1 - p.px0 < 1.4 && p.py1 - p.py0 < 1.4 && Math.abs(p.px0 + p.px1) / 2 < 2 } },
    // Her eight twin 12.7 cm Type 89, four a side: abreast her pagoda on two
    // levels, abreast her funnel and abaft it.
    ha: { auto: { regions: [{}], nodes: [118, 120, 122, 124, 126, 128, 130, 132], size: [2, 7], minFaces: 2000, gap: 0.02 }, gun: { whole: true, tris: 1400, error: 0.01 } },
    aa: { auto: { regions: [{}], nodes: AA, size: [0.6, 3.2], minFaces: 120, gap: 0.08 }, gun: { whole: true, tris: 700, error: 0.02 } },
    // Her four screws.
    screw: { boxes: [
      { x: [0.8, 5.0], y: [-8.6, -4.4], z: [-84.6, -81.7] },
      { x: [-5.0, -0.8], y: [-8.6, -4.4], z: [-84.6, -81.7] },
      { x: [5.0, 9.4], y: [-7.8, -3.7], z: [-75.6, -72.6] },
      { x: [-9.4, -5.0], y: [-7.8, -3.7], z: [-75.6, -72.6] },
    ], min: 20, hullToo: true, nodes: [86] },
  },
});
