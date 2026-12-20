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
import { FLUSH, along } from '../client/js/render/hyugaLines.js';

const PI = Math.PI;
/** From a to b out to starboard (s 1) or to port (s -1). */
const span = (s, a, b) => (s > 0 ? [a, b] : [-b, -a]);
/** Her flight deck, over her quarter abaft her mainmast, planked; the model draws it wound either way up. */
const FLIGHT = { z: -28.5, y0: 10.9, y1: 12.0 };
/** Her weather decks are planked up to here: the pagoda's and the funnel's platforms over them are steel. */
const PLANKED = 9.9;
function paint(f) {
  if (f.kind || !f.up) return satsumaPaint(f);
  // The top of her hull under the side hyuga.js carries up flush to her
  // forecastle deck (FLUSH), forward of the break: the ledge's planking and
  // the flats rounding over into it, all under that side or at its foot,
  // where a planked edge would show as a line along it.
  if (f.hull && f.cy < 5.4 && f.cz > 11.5 && f.cz < 74.5) return satsumaPaint({ ...f, up: false });
  // And forward of it, the knuckle where her hull meets the model's wall
  // flaring out over it, up to her bow.
  if (f.hull && f.cy < 7.0 && f.cz >= 72 && f.cz < 100) return satsumaPaint({ ...f, up: false });
  if (f.cz < FLIGHT.z && f.cy > FLIGHT.y0 && f.cy < FLIGHT.y1 && Math.abs(f.ny) > 0.95) return 'wood';
  // Her forecastle and her upper deck, whichever piece of the model draws
  // them: flat and low.
  if (f.cy > 4.5 && f.cy < PLANKED && Math.abs(f.ny) > 0.97) return 'wood';
  const k = satsumaPaint(f);
  return k === 'wood' && f.cy > PLANKED ? 'grey' : k;
}

/** The faces of the lip along the model's forecastle wall (see removeFaces). */
function lipBoxes() {
  // Windows sixteen metres long a metre apart, so that every face of it, some
  // metres long, lies wholly in one; upright faces down to the ledge (the
  // model draws its wall and lip as one, from the ledge up: all of it inside
  // the side carried up, forward of where the slant meets it), flat ones only
  // over the deck.
  const out = [];
  for (let z = 11.7; z < FLUSH.z1; z += 1) {
    const zs = []; for (let q = z; q <= Math.min(z + 16, FLUSH.z1); q += 0.5) zs.push(q);
    const x0 = Math.min(...zs.map((q) => along(FLUSH.inner, q))) + 0.05, x1 = Math.max(...zs.map((q) => along(FLUSH.side, q)));
    const y0 = Math.min(...zs.map((q) => along(FLUSH.deck, q))), y1 = Math.max(...zs.map((q) => along(FLUSH.deck, q)));
    const zz = [z, zs[zs.length - 1]];
    for (const s of [1, -1]) {
      out.push({ x: span(s, x0, x1), y: [4.5, y1 + 0.25], z: zz, upright: true });
      out.push({ x: span(s, x0, x1), y: [y0 - 0.1, y1 + 0.25], z: zz, minY: y1 + 0.03, thin: 0.3 });
    }
  }
  return out;
}

// Her 25 mm: triples on the sponsons along her flight deck and about her
// bridge, her funnel and her mainmast, and singles on her flight deck.
/** Her rocket launchers' bases, [x, z]: starboard forward to aft, then port. */
const ROCKETS = [[9.59, -93.66], [9.255, -97.10], [8.91, -100.45], [-9.59, -93.66], [-9.255, -97.10], [-8.91, -100.45]];
const AA = [140, 142, 144, 146, 148, 150, 152, 156, 158, 160, 162, 164, 166, 168, 170, 172, 174, 176];

await prepare({
  // Each turns on the middle of its ring in her hull (the ring survey, build/turn-audit.html):
  // seated at the middle of its foot, a gunhouse that overhangs aft swung off its ring.
  pivots: {main: [[0, 62.14], null, null, null], ha: [[-6.19, 40.93], [6.19, 40.93], null, null, null, null, null, null], aa: [null, null, null, null, null, [-3.37, 26.88], [3.39, 27.09], null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null]},
  name: 'Hyuga', script: 'build/prepare-hyuga-hull.mjs',
  src: 'assets/models/HyugaBattleCarrier.glb',
  out: 'client/js/render/hyugaHull.data.js',
  credit: '"Ise-class battleship" by kriss50 (https://skfb.ly/ptM6K), CC BY 4.0',
  // The blast bags and the sleeves round the bores go up with the barrels
  // (kriss-hull `bagsUp`).
  bagsUp: true, // every gun kind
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
    // The rail the model runs along the wall of her forecastle, from the
    // break to her bow, in from her side: hyuga.js carries her side up flush
    // to her forecastle deck and runs her rail along its new edge.
    ...[1, -1].flatMap((s) => [
      { node: 236, x: span(s, 12.85, 13.95), y: [7.15, 8.32], z: [8.5, 20.0], thin: 0.12 },
      { node: 238, x: span(s, 8.15, 13.0), y: [7.15, 8.5], z: [27.3, 67.1], thin: 0.12 },
      { node: 236, x: span(s, 7.9, 8.2), y: [7.15, 8.65], z: [67.1, 74.6], thin: 0.12 },
    ]),
    // And the lip the model draws along the top of that wall, a hand or two
    // over her forecastle deck: under the deck carried out over the ledge it
    // would stand as a line along it. Its faces, upright and over the deck,
    // in a band from just inboard of the wall out to her side, two metres at
    // a time.
    ...lipBoxes(),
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
    // Her six 12 cm 28-tube anti-aircraft rocket launchers, three a side on
    // the sponsons abreast her flight deck's after end: each a box of tubes
    // on trunnions between two side frames, on a training base. The box
    // elevates (`elevate`); the base and frames train.
    rocket: { boxes: ROCKETS.map(([x, z]) => ({ x: [x - 1.0 * Math.sign(x) - 0.2, x + 1.25 * Math.sign(x) + 0.2].sort((a, b) => a - b),
      y: [8.25, 10.6], z: [z - 1.55, z + 1.55], nodes: [180, 182] })),
    gun: { elevate: { lift: { x: [-0.5, 0.5], y: [0.2, 2.4], z: [-1.2, 1.2] }, minRun: 300, pitch: 0.75 },
      tris: 1600, barrelTris: 1400, pivots: ROCKETS, rests: ROCKETS.map(([x]) => Math.sign(x) * PI / 2) } },
    screw: { boxes: [
      { x: [0.8, 5.0], y: [-8.6, -4.4], z: [-84.6, -81.7] },
      { x: [-5.0, -0.8], y: [-8.6, -4.4], z: [-84.6, -81.7] },
      { x: [5.0, 9.4], y: [-7.8, -3.7], z: [-75.6, -72.6] },
      { x: [-9.4, -5.0], y: [-7.8, -3.7], z: [-75.6, -72.6] },
    ], min: 20, hullToo: true, nodes: [86] },
  },
});
