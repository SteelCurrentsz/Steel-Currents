// DONOTREDO: the King George V is remade (Dec 2026): the Lion's model, her
// successor's, in the Satsuma's colours and look, with the King George V's
// own armament. Leave her model and this file as they are.
//
// HMS King George V off the owner's model of HMS Lion -- "HMS Lion (War
// Thunder) Sky Odyssey" by KojfDiscord (https://skfb.ly/pOtYP), under
// Creative Commons Attribution 4.0, credited on the game's Credits screen --
// at the owner's asking: the Lion was the King George V drawn out, and her
// model, brought to the King George V's length, is her hull, bridge, funnels,
// masts and boats. What she carries is the King George V's: her 5.25-inch
// twins (the model's own, the same eight), the four octuple pom-poms abreast
// her bridge and fore funnel (the after pair is taken off), and her 14-inch
// turrets -- the quadruple A and Y and the twin B -- which are the game's own
// (kgvGuns.js), stood by kgv.js on the barbettes the model's 16-inch left.
//
//   node build/prepare-kgv2-hull.mjs
import { prepare } from './kriss-hull.mjs';
import { borrowGuns } from './borrow-guns.mjs';
import { SATSUMA_PAINTS, inSatsuma, rnPaint, BOOT } from './kriss-paints.mjs';

// The Lion's metres (her boxes and seats were read at 242.3 m) to hers.
const K = 227.1 / 242.3;
const sc = (b) => ({ ...b, ...Object.fromEntries(['x', 'y', 'z'].filter((k) => b[k]).map((k) => [k, b[k].map((v) => v * K)])) });
const TURRETS = [92, 93, 94, 122];
const SEC = [74, 110, 111, 112, 113, 114, 115, 116, 117, 118];
const POM = [23, 26, 27, 28, 29, 31, 90];
/** A twin 5.25-inch gunhouse about (x, z), its deck at y. */
const sec = (x, z, y) => sc({ x: [x - 3.0, x + 3.0], y: [y - 0.3, y + 3.0], z: [z - 3.0, z + 3.0], nodes: SEC, hullToo: true });
/** An eight-barrelled pom-pom about (x, z), its deck at y. */
const pom = (x, z, y) => sc({ x: [x - 2.6, x + 2.6], y: [y - 0.3, y + 3.0], z: [z - 2.1, z + 2.1], nodes: POM, hullToo: true });

await prepare({
  // Each turns on the middle of its ring in her hull (the ring survey, build/turn-audit.html):
  // seated at the middle of its foot, a gunhouse that overhangs aft swung off its ring.
  pivots: { main: [[0.0, 52.56 * K], [0.0, 34.88 * K], [0.0, -62.77 * K]] },
  name: 'King George V', script: 'build/prepare-kgv2-hull.mjs',
  src: 'assets/models/hms_lion_war_thunder_sky_odyssey-maximum-compressed.glb',
  out: 'client/js/render/kgv2Hull.data.js',
  credit: '"HMS Lion" by KojfDiscord (https://skfb.ly/pOtYP), CC BY 4.0',
  // Brought to the King George V's 227.1 m over all, floated on the model's
  // own waterline (the Lion's 9.4 m, scaled).
  loa: 227.1, draught: 9.4 * K, bow: '+z', groupDepth: 2,
  // B is a twin, ten metres across, on the Lion's barbette for a triple
  // (5.85 m round), which stood out round his gunhouse's sides: the barbette
  // is drawn in to the twin's, 4.9 m, wall and roof, about his pivot.
  reshape: (model) => {
    const { P } = model, cz = 34.88 * K, f = 4.9 / 5.85;
    // Point by point, so the faces of her deck round its foot close in with
    // it and none is torn: its wall (5.3-6.3 m out, from her deck up) and its
    // roof (over 9.6 m, inside 6.3 m).
    let n = 0;
    for (let i = 0; i < P.length; i += 3) {
      const r = Math.hypot(P[i], P[i + 2] - cz), y = P[i + 1];
      if (!((r > 5.3 && r < 6.3 && y > 6.0 && y < 10.6) || (r < 6.3 && y >= 9.6 && y < 10.6))) continue;
      P[i] *= f; P[i + 2] = cz + (P[i + 2] - cz) * f; n++;
      // Its rim and roof go up 0.2 m: the twin's gunhouse (the sculpt's)
      // stands on a foot at 10.2 m, and the Lion's rim at 10.05 left a strip
      // of daylight between them all the way round.
      if (y >= 9.6) P[i + 1] += 0.2;
    }
    console.log(`B's barbette drawn in: ${n} points`);
  },

  paints: SATSUMA_PAINTS, deckPaints: ['wood'], paint: inSatsuma(rnPaint), paintLines: [0, BOOT],
  // Thinned no further than a hundred and fifty thousand faces (fewer, and
  // her small fittings came out crumpled), her mountings no further than 8000.
  deckFallback: 9, decimate: true, hullTris: 150000, mountTris: 8000, hullError: 0.004, amax: 2.0,
  floaters: {},
  wireTubes: {},
  // Her skeleton's bulkheads are drawn in with her shell (nodes 25, 98) and
  // come out through her plating at her bow; her topside (63) is her side.
  innards: { runs: [25, 98] },
  hull: [25, 69, 98, 63],
  // The model's Walrus on her catapult (nodes 9 and 13) and its car (62):
  // the game's own stand on her girder (seaplaneFits.js) and fly off it.
  removeFaces: [...[9, 13].map((node) => ({ node, x: [-7, 5], y: [7.9, 13], z: [-18, -3.5] })),
    { node: 62, x: [-3.3, 0], y: [6.97, 8.8], z: [-11.6, -10.0] },
    // The Lion's director over X's roof, left standing in her hull, where the
    // King George V's Y would train into it.
    { node: 39, x: [2.3, 7.7], y: [8.9, 15.2], z: [-56.0, -52.3] },
    // And the game's stock flag on her ensign staff.
    { node: 3, x: [-0.5, 0.5], y: [11.5, 14.5], z: [-114, -110] }],
  remove: [pom(3.0, -50.3, 14.49), pom(-2.9, -50.3, 14.49),
    // At the owner's asking, the boats at her sides abreast her after funnel,
    // with their chocks and covers (the stack on her centreline stays).
    { x: [3.4, 8.9], y: [10.9, 13.2], z: [-44.6, -23.5], wires: true },
    { x: [-8.9, -3.4], y: [10.9, 13.2], z: [-44.6, -23.5], wires: true }],
  cutAll: true,
  rigging: { y: 18 },
  kinds: {
    // Her three triple 16-inch Mk IV: A on her forecastle and B superfiring
    // over it, trained ahead, and X aft, trained astern. A is taken first, so
    // B keeps only what stands over A's roof.
    main: { boxes: [
      sc({ x: [-7, 7], y: [7.0, 11.2], z: [40, 72], nodes: TURRETS, hullToo: true }),
      // (And B's muzzles, drawn in a piece of their own: left out, they
      // stayed level as his barrels rose.)
      sc({ x: [-7, 7], y: [10.3, 16.0], z: [24, 54], nodes: [...TURRETS, 70], hullToo: true }),
      sc({ x: [-7, 7], y: [7.0, 11.5], z: [-82, -50], nodes: TURRETS, hullToo: true }),
    ], gun: { guns: 3, minLen: 2, tris: 4000, barrelTris: 600, rests: [0, 0, Math.PI] } },
    // Her eight twin 5.25-inch Mk I, four a side: the forward and after
    // pairs on her upper deck, the middle two pairs a deck higher.
    sec: { boxes: [
      sec(12.55, 9.81, 7.6), sec(-12.52, 9.81, 7.6), sec(12.77, 0.17, 10.25), sec(-12.76, 0.17, 10.25),
      sec(12.62, -24.1, 10.25), sec(-12.65, -24.1, 10.25), sec(11.83, -37.1, 7.6), sec(-11.85, -37.1, 7.6),
    // The model draws their gunhouses with no barrels out of their ports,
    // so each is cut whole.
    ], gun: { whole: true, tris: 1800, error: 0.008 } },
    // Her four eight-barrelled 2-pounders: a pair abreast her bridge and a
    // pair abreast her fore funnel. (The Lion's after pair is taken off.)
    pom: { boxes: [
      pom(7.4, 7.6, 13.68), pom(-7.4, 7.6, 13.68), pom(7.4, -0.3, 15.84), pom(-7.4, -0.3, 15.84),
    ], gun: { whole: true, tris: 2000, error: 0.01 } },
    // Her four screws (drawn in her hull, node 69), the wing pair forward of
    // the inner: cut free so they turn.
    screw: { boxes: [
      { x: [6.3, 10.7], y: [-7.3, -2.9], z: [-85.9, -83.2], nodes: [69] },
      { x: [-10.7, -6.3], y: [-7.3, -2.9], z: [-85.9, -83.2], nodes: [69] },
      { x: [2.6, 6.9], y: [-8.1, -3.8], z: [-95.4, -92.7], nodes: [69] },
      { x: [-6.9, -2.6], y: [-8.1, -3.8], z: [-95.4, -92.7], nodes: [69] },
    ], min: 20, hullToo: true },
  },
});

// Her 14-inch are the game's own (the owner's sculpts of them, kept in
// build/kgv-sculpt-guns.json), each in the Satsuma's gear paints, stood on
// the Lion's barbettes: A and Y quadruple, B twin, each mounting its own
// piece (`each`). Her reach and the height of her trunnions are theirs.
{
  const { readFileSync, writeFileSync } = await import('node:fs');
  const { repaint } = await import('./borrow-guns.mjs');
  const OUT = new URL('../client/js/render/kgv2Hull.data.js', import.meta.url);
  const SCULPT = JSON.parse(readFileSync(new URL('./kgv-sculpt-guns.json', import.meta.url), 'utf8'));
  const GEAR = [[0x25, 0x27, 0x2c], [0x13, 0x14, 0x17]];
  let src = readFileSync(OUT, 'utf8');
  const line = (name) => JSON.parse(src.match(new RegExp(`^export const ${name} = (.*);$`, 'm'))[1]);
  const GUNS = line('GUNS'), MOUNTS = line('MOUNTS');
  const piece = (k) => ({ pitch: 0, ...repaint(SCULPT[k], GEAR) });
  const each = ['mainA', 'mainB', 'mainY'].map(piece);
  GUNS.main = { ...each[0], each };
  // B stays on the foot his gunhouse was checked on (10.163 m): his
  // barbette's rim, lifted 0.2 m under it (the reshape), would otherwise
  // seat him that much higher and open the gap again.
  MOUNTS.main[1].y = 10.163;
  MOUNTS.main.forEach((m, i) => {
    const p = each[i];
    m.reach = +Math.max(...p.muzzles.map((q) => Math.hypot(q[0], q[2]))).toFixed(2);
    m.my = +(m.y + p.trunnion[1]).toFixed(2);
  });
  // Her Bofors and Oerlikons stand where her datasheet puts them (`copy`
  // in her class), each the sculpt's.
  GUNS.bofors = piece('bofors'); GUNS.oer = piece('oerlikon');
  MOUNTS.bofors = []; MOUNTS.oer = [];
  console.log('main: the King George V\'s own 14-inch,', MOUNTS.main.map((m) => `(${m.x}, ${m.z}) y ${m.y} reach ${m.reach} my ${m.my}`).join(' '));
  src = src.replace(/^export const GUNS = .*;$/m, () => `export const GUNS = ${JSON.stringify(GUNS)};`)
    .replace(/^export const MOUNTS = .*;$/m, () => `export const MOUNTS = ${JSON.stringify(MOUNTS)};`);
  writeFileSync(OUT, src);
}

// The model draws her twin 5.25-inch with no barrels out of their ports: the
// Dido's own drawing of the same gun (a twin 5.25-inch Mk I, barrels and all)
// stands in, in the Satsuma's grey (build/borrow-guns.mjs), at the owner's
// asking.
await borrowGuns('client/js/render/kgv2Hull.data.js', { sec: ['dido', 'main'] }, { paint: [[0x25, 0x27, 0x2c], [0x13, 0x14, 0x17]], retrain: false });
