// DONOTREDO: the Ryujo is remade (Dec 2026 remake pass): her own model in the
// Satsuma's colours and look, the model's game traces and strays taken off,
// and checked (no holes, no misshapes, nothing extra; every mounting trains
// about its own seat). Leave her model and this file as they are.
//
// IJN Ryujo off the owner's model of her -- "CVL IJN Ryujo" by
// KojfDiscord
// (https://sketchfab.com/3d-models/cvl-ijn-ryujo-war-thunder-93004dd46cc5453f85966d0b03e1b782),
// under Creative Commons Attribution 4.0, credited on the game's Credits
// screen -- through build/kriss-hull.mjs.
//
//   npm i --no-save meshoptimizer@0.22 sharp     (see build/sculpt-source.mjs)
//   node build/prepare-ryujo-hull.mjs
import { prepare } from './kriss-hull.mjs';
import { borrowGuns } from './borrow-guns.mjs';
import { SATSUMA_PAINTS, inSatsuma, ijnPaint, BOOT } from './kriss-paints.mjs';

const PI = Math.PI;

await prepare({
  name: 'Ryujo', script: 'build/prepare-ryujo-hull.mjs',
  src: 'assets/models/cvl_ijn_ryujo_war_thunder-balanced-compressed.glb',
  out: 'client/js/render/ryujoHull.data.js',
  credit: '"CVL IJN Ryujo" by KojfDiscord (https://sketchfab.com/3d-models/cvl-ijn-ryujo-war-thunder-93004dd46cc5453f85966d0b03e1b782), CC BY 4.0',
  // 180.0 m over all, 7.1 m draught.
  loa: 180.0, draught: 7.1, bow: '+z', groupDepth: 2,
  // Her flight deck is carrier.js's own; the decks left of the model are
  // steel, in the Satsuma's grey.
  paints: SATSUMA_PAINTS, deckPaints: ['wood'], paint: inSatsuma(ijnPaint, { deck: () => false }), paintLines: [0, BOOT],
  // Thinned no further than a hundred and fifty thousand faces (fewer, and
  // her small fittings came out crumpled), her mountings no further than 8000.
  deckFallback: 9, decimate: true, hullTris: 150000, mountTris: 8000, hullError: 0.004, amax: 2.0,
  rigging: { y: 6 },
  // Her wireless masts, which the model draws hinged down level out to
  // either side with their aerials strung between them, are rigging.
  // Flush-decked: her bridge is under the fore end of her flight deck.
  // Her flight deck over the after half of her forward lift and abaft it is
  // the model's plate a foot over the rest, so it was read as hardly any deck
  // at all (a metre each side at z 32): there it runs as wide as abaft it.
  carrier: { minY: 13.5, tol: 0.4, half: 12.6, island: { x0: 900, x1: 901, z0: 900, z1: 901, face: 900 },
    outline: (z, side) => (z >= 25.5 && z <= 37.5 ? (side === 'port' ? 12.13 : 10.71) : 0) },
  floaters: {},
  wireTubes: {},
  innards: {},
  // Two flat plates of the model's, a hand under her flight deck abaft her
  // forward lift, which stood through its camber at her deck edges as grey
  // triangles across her planking; and the model's own deck plate a foot
  // over carrier.js's at the after end of that lift, grey over her planks.
  removeFaces: [{ x: [-13.5, 14.8], y: [13.85, 13.95], z: [27.5, 37], facing: 'y' },
    { node: 5, x: [-14, 15], y: [14.2, 14.35], z: [-90, 90], facing: 'y' }],
  kinds: {
    // Her four twin 12.7 cm/40 Type 89, two a side in sponsons under the
    // edges of her flight deck, the model's own.
    dp: { boxes: [
      { x: [-17.4, -11.9], y: [11.95, 14.9], z: [8.1, 12.1], nodes: [6], hullToo: true },
      { x: [-17.4, -11.9], y: [11.95, 14.9], z: [22.4, 25.7], nodes: [6], hullToo: true },
      { x: [12.6, 18.6], y: [11.95, 14.9], z: [1.1, 4.0], nodes: [6], hullToo: true },
      { x: [12.6, 18.6], y: [11.95, 14.9], z: [21.3, 25.4], nodes: [6], hullToo: true },
    // Each set 0.6 m into her sponson's floor, so the borrowed gunhouse's
    // roof stays under the edge of her flight deck over it.
    ], gun: { whole: true, tris: 500, error: 0.01, rests: [-PI / 2, -PI / 2, PI / 2, PI / 2], sinks: [0.6, 0.6, 0.6, 0.6] } },
    // Her six 25 mm Type 96 triples in the sponsons along her quarters.
    aa3: { boxes: [
      ...[[-13.9, -11.2, -10.4, -8.4, 11.7, 13.7], [-14.0, -11.2, -53.7, -51.7, 11.4, 13.4], [-14.0, -11.2, -67.4, -65.4, 11.4, 13.4],
        [12.4, 15.2, -16.5, -14.4, 11.3, 12.5], [12.3, 15.1, -57.6, -55.5, 11.4, 13.4], [11.2, 15.0, -67.4, -65.4, 11.4, 13.4]]
        .map(([x0, x1, z0, z1, y0, y1]) => ({ x: [x0, x1], y: [y0, y1], z: [z0, z1], nodes: [6], hullToo: true })),
    ], gun: { whole: true, tris: 240, error: 0.02, rests: [-PI / 2, -PI / 2, -PI / 2, PI / 2, PI / 2, PI / 2] } },
    // And her six twin 13.2 mm Type 93 machine guns: a pair forward under
    // the fore end of her flight deck, and two pairs right aft.
    mg: { boxes: [
      ...[[-11.3, -8.9, 55.5, 57.5], [8.9, 11.8, 55.5, 57.5], [-12.9, -10.6, -72.3, -70.3], [10.6, 14.6, -72.3, -70.3],
        [-12.9, -10.6, -77.5, -75.5], [10.6, 14.6, -77.5, -75.5]]
        .map(([x0, x1, z0, z1]) => ({ x: [x0, x1], y: [11.95, 13.85], z: [z0, z1], nodes: [4, 6], hullToo: true })),
    ], gun: { whole: true, tris: 160, error: 0.02, rests: [-PI / 2, PI / 2, -PI / 2, PI / 2, -PI / 2, PI / 2] } },
  },
});

// The model's 12.7 cm twins and 25 mm triples are rough blocks: they are the
// Mogami's Type 89 twin (low enough to stand under her deck edge) and the
// Suzuya's triple, in the Satsuma's paints, stowed as the model stood them.
await borrowGuns('client/js/render/ryujoHull.data.js', { dp: ['mogami', 'sec'], aa3: ['suzuya', 'aa3'] }, { paint: [[0x25, 0x27, 0x2c], [0x13, 0x14, 0x17]], retrain: false });
