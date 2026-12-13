// DONOTREDO: the Bismarck and the Tirpitz are remade (Dec 2026 remake pass):
// their own model in the Satsuma's colours and look, the War Thunder flag and
// the model's Arado taken off, and checked. Leave this script as it is.
//
// KMS Bismarck off the owner's model of her -- "Bismarck (War Thunder)
// Leviathans" by KojfDiscord (https://sketchfab.com/3d-models/bismarck-war-thunder-leviathans-8b83a0b3b8104718be3b6c1d6f952b54),
// under Creative Commons Attribution 4.0, credited on the game's Credits
// screen -- through build/kriss-hull.mjs.
//
//   node build/prepare-bismarck-hull.mjs
import { prepare } from './kriss-hull.mjs';
import { plantGuns } from './borrow-guns.mjs';
import { SATSUMA_PAINTS, inSatsuma, kmPaint, BOOT } from './kriss-paints.mjs';

/** Her paint: the Satsuma's colours, her weather deck planked (onWeatherDeck). */
const paint = inSatsuma((f) => (f.up && !f.kind && f.cy > 2 && f.cy < 10 && f.ny > 0.97 ? 'wood' : kmPaint(f)));

const OUT = 'client/js/render/bismarck2Hull.data.js';
const MAIN = [21, 22, 23, 78];
const S = [70, 71, 72, 28];
const A20 = [35, 36, 37, 89, 90];
/** A box about (x, z), half-sizes hx, hz, from y0 to y1. */
const at = (x, z, hx, hz, y0, y1, nodes) => ({ x: [x - hx, x + hx], y: [y0, y1], z: [z - hz, z + hz], nodes, hullToo: true });

await prepare({
  name: 'Bismarck', script: 'build/prepare-bismarck-hull.mjs',
  src: 'assets/models/Bismarck-balanced-compressed.glb',
  out: OUT,
  credit: '"Bismarck (War Thunder) Leviathans" by KojfDiscord, CC BY 4.0',
  loa: 251, draught: 9.3, bow: '+z', groupDepth: 2,
  // The blast bags and the sleeves round the bores go up with the barrels.
  bagsUp: true,
  paints: SATSUMA_PAINTS, deckPaints: ['wood'], paint, paintLines: [0, BOOT],
  // Thinned no further than a hundred and fifty thousand faces (fewer, and
  // her small fittings came out crumpled), her mountings no further than 8000.
  deckFallback: 8, decimate: true, hullTris: 150000, mountTris: 8000, hullError: 0.004, amax: 2.0,
  weldHalves: true,
  // No rigging at all (the owner's asking, 13 Dec 2026): every stay, shroud and
  // aerial off her, and what they carried; masts and yards stay.
  noWires: {},
  rigging: { faces: 64, across: 0.35, skin: 1.3, upright: true, flatBelow: 60, sag: 0.07 },
  innards: {},
  // A pair of fittings on her bridge front stands a hand clear of it.
  floaters: { keep: [{ x: [-4.6, 4.6], y: [18.4, 20.4], z: [8.8, 10.2] }] },
  // The game's flag at her mainmast (node 15, a flat cloth), and the Arado
  // the model sits on her catapult (nodes 6, 9, 11, 13, 18): the game puts
  // its own on the girder, which is thrown off (seaplaneFits.js).
  removeFaces: [{ node: 15 }, { node: 6 }, { node: 9 }, { node: 11 }, { node: 13 }, { node: 18 }],
  // Her turrets turn on their barbettes (build/turn-audit.html: the ring and
  // the gunhouse's own round wall agree), which lie forward of the middle of
  // the gunhouses' feet, these overhanging aft.
  pivots: {
    main: [[0, 71.73], [0, 53.56], [0, -57.06], [0, -75.23]],
    sec: [[-9.8, 30.63], [9.8, 30.63], [-14.15, 10.23], [14.15, 10.23], [-13.85, -23.66], [13.85, -23.66]],
  },
  kinds: {
    main: { boxes: [
      { x: [-5.7, 5.7], y: [7.3, 13.3], z: [62.4, 90.0], nodes: MAIN },
      { x: [-5.7, 5.7], y: [10.7, 16.7], z: [44.3, 61.6], nodes: MAIN,
        also: [{ x: [-2.7, 2.7], y: [11.7, 13.3], z: [60.5, 71.6], nodes: [23, 28] }] },
      { x: [-5.7, 5.7], y: [11.2, 17.2], z: [-64.3, -47.8], nodes: MAIN,
        also: [{ x: [-2.7, 2.7], y: [12.2, 14.0], z: [-75.1, -63.0], nodes: [23, 28] }] },
      { x: [-5.7, 5.7], y: [8.0, 14.0], z: [-83.2, -66.0], nodes: MAIN,
        also: [{ x: [-2.7, 2.7], y: [9.0, 10.8], z: [-93.4, -82.0], nodes: [23, 28] }] },
    ], gun: { guns: 2, minLen: 2, tris: 3600, barrelTris: 500, rests: [0, 0, Math.PI, Math.PI] } },
    sec: { boxes: [
      at(-9.8, 32.3, 2.6, 6.0, 7.4, 11.0, S), at(9.8, 32.3, 2.6, 6.0, 7.4, 11.0, S),
      at(-14.15, 11.9, 3.7, 6.0, 7.0, 11.0, S), at(14.15, 11.9, 3.7, 6.0, 7.0, 11.0, S),
      at(-13.85, -25.6, 2.6, 6.6, 8.0, 11.6, S), at(13.85, -25.6, 2.6, 6.6, 8.0, 11.6, S),
    ], gun: { guns: 2, minLen: 0.8, tris: 2400, barrelTris: 300 } },
    dp: { boxes: [
      at(-10.55, 19.7, 1.6, 4.4, 9.4, 12.2, [79, 80, 81, 82, 87]), at(10.55, 19.7, 1.6, 4.4, 9.4, 12.2, [79, 80, 81, 82, 87]),
      at(-12.45, 1.9, 1.6, 4.4, 9.4, 12.2, [79, 80, 83]), at(12.45, 1.9, 1.6, 4.4, 9.4, 12.2, [79, 80, 83]),
      at(-11.15, -15.2, 1.6, 4.4, 9.4, 12.2, [79, 80, 84, 85]), at(11.15, -15.2, 1.6, 4.4, 9.4, 12.2, [79, 80, 84, 85]),
      at(-9.85, -31.3, 1.6, 4.4, 9.4, 12.2, [79, 80, 86, 87]), at(9.85, -31.3, 1.6, 4.4, 9.4, 12.2, [79, 80, 86, 87]),
    ], gun: { guns: 2, minLen: 0.6, tris: 1800, barrelTris: 200, rests: [0, 0, 0, 0, Math.PI, Math.PI, Math.PI, Math.PI] } },
    aa37: { boxes: [
      at(-5.5, 43.9, 1.2, 1.8, 8.8, 10.8, [91, 74]), at(5.55, 43.9, 1.2, 1.8, 8.8, 10.8, [91, 74]),
      at(-2.25, 20.8, 1.2, 1.8, 19.1, 21.1, [92, 74]), at(2.35, 20.8, 1.2, 1.8, 19.1, 21.1, [92, 74]),
      at(-6.75, -35.4, 1.2, 1.8, 12.2, 14.2, [93, 74]), at(6.65, -35.4, 1.2, 1.8, 12.2, 14.2, [93, 74]),
      at(-6.55, -47.5, 1.2, 1.8, 9.5, 11.5, [94, 74]), at(6.4, -47.5, 1.2, 1.8, 9.5, 11.5, [94, 74]),
    ], gun: { whole: true, tris: 1500, error: 0.01 } },
    aa1: { boxes: [
      at(9.35, 45.2, 0.9, 1.1, 6.4, 8.6, A20), at(-9.3, 45.2, 0.9, 1.1, 6.4, 8.6, A20),
      at(-4.85, 24.3, 0.9, 1.1, 16.3, 18.5, A20), at(4.95, 24.3, 0.9, 1.1, 16.3, 18.5, A20),
      at(-4.95, -2.7, 1.1, 0.9, 18.9, 21.1, A20), at(4.95, -2.8, 1.1, 0.9, 18.9, 21.1, A20),
      at(-2.7, -40.2, 0.9, 1.2, 14.4, 16.6, A20), at(2.65, -40.2, 0.9, 1.2, 14.4, 16.6, A20),
      at(-6.25, -41.2, 0.9, 1.2, 12.1, 14.3, A20), at(6.0, -41.2, 0.9, 1.2, 12.1, 14.3, A20),
      at(-10.4, -64.7, 0.9, 1.1, 7.2, 9.4, A20), at(10.7, -64.7, 0.9, 1.1, 7.2, 9.4, A20),
    ], gun: { whole: true, tris: 600, error: 0.01 } },
    screw: { boxes: [
      { x: [3.9, 8.3], y: [-7.8, -3.2], z: [-101.0, -96.8], nodes: [76] },
      { x: [-8.3, -3.9], y: [-7.8, -3.2], z: [-101.0, -96.8], nodes: [76] },
      { x: [-2.3, 2.3], y: [-8.0, -3.6], z: [-107.8, -103.6], nodes: [76] },
    ], min: 20, hullToo: true },
  },
});

// The Tirpitz is drawn off the same model, with the two banks of four
// 53.3 cm tubes she was given in 1942 on her upper deck either side, abaft
// her catapult and forward of her after 15 cm turrets: the Hagen's
// quadruple banks (the same tubes), in the Satsuma's grey. The Bismarck's datasheet
// has no tubes, so she shows none.
await plantGuns(OUT, {
  tubes: { from: ['hagen', 'tubes'], r: 0.9, at: [[-14.6, -14.6, 0], [14.6, -14.6, 0]] },
}, { paint: [[0x25, 0x27, 0x2c], [0x13, 0x14, 0x17]] });
