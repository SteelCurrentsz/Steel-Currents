// donotredo: the Satsuma is finished and checked (no holes, no misshapes,
// nothing extra). Leave her model and this file as they are when the ships
// are redone before release.
//
// IJN Satsuma (the class `satsuma2`): the Shikishima (the class `satsuma`, see
// build/prepare-satsuma-hull.mjs) lengthened aft for a second twin 51 cm
// turret there -- eight guns in four twins, where the Shikishima has six in
// three -- and a little broader. Off the same model, "Yamato" by vvmilleriii
// (https://skfb.ly/pzJ8Q), under Creative Commons Attribution 4.0.
//
//                Satsuma    Shikishima
//   over all     308.2 m    283 m
//   beam          44.0 m     41.9 m
//   draught       11.4 m     11.2 m
//
// Her fore part is the Shikishima's to her length: her stem, No.1 and No.2,
// her 15.5 cm and her superstructure stand where the Shikishima's do from her
// bow. She is lengthened 25.2 m abaft her after 15.5 cm, so that her
// superstructure stands further forward in her, and No.2 is drawn again there
// as her No.4, superfiring aft over No.3 as No.2 does over No.1; her after
// 15.5 cm raised 3.1 m on a taller barbette to fire over No.4, as the
// Shikishima's fires over her No.3, and No.4 as far abaft it as hers is (16 m).
// See build/satsuma-reshape.mjs.
//
// Cut through build/kriss-hull.mjs by the Yamato's own description
// (build/yamato-config.mjs), every place in it moved to hers, and drawn as
// the model draws itself (satsuma2Skin.data.js; its pictures are the
// Yamato's own, yamatoSkin.data.js, not written twice).
//
//   node build/prepare-satsuma2-hull.mjs
import { readFileSync, writeFileSync } from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { prepare } from './kriss-hull.mjs';
import { yamatoConfig } from './yamato-config.mjs';
import { satsumaReshape } from './satsuma-reshape.mjs';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const Y = yamatoConfig();

// ---- her size ------------------------------------------------------------------
/** The Shikishima's length against the Yamato's: her fore part is drawn so. */
const KZ = 283 / 263;
/** Her breadth and her depth against the Yamato's. */
const KX = 44.0 / 38.9, KY = 11.4 / 10.4;
/** How far she is lengthened, and where: just forward of No.3's barbette. */
const INSERT = 25.2, CUT = -55.6, SLAB = 1.05;
/** Her after 15.5 cm: where it stands (her metres, forward of the cut), and how far it is raised. */
const SEC2 = { x: 0, z: -51.648 }, RAISE = 3.1;

/** A length along the Yamato, in the Satsuma's metres, abaft the cut moved aft and all centred again. */
const Z = (z) => { const s = z * KZ; return (s < CUT ? s - INSERT : s) + INSERT / 2; };
const ax = { x: (v) => v * KX, y: (v) => v * KY, z: Z };
/** A box in the Yamato's metres, in hers. */
const box = (b) => Object.fromEntries(Object.entries(b).map(([k, v]) => [k, Array.isArray(v) && ax[k] ? v.map(ax[k]) : v]));

// ---- her turrets -----------------------------------------------------------
// No.2's seat as the Shikishima has it, and her No.4's: abaft her
// superstructure, as far forward of No.3 as No.2 is of No.1, and as high
// over it. (Seats as the Shikishima's cut finds them.)
const NO1 = { z: 59.440 / (305 / 283), y: 8.505 };
const NO2 = { z: 33.294 / (305 / 283), y: 11.683 };
const NO3 = { z: -71.889 / (305 / 283) - INSERT, y: 10.741 };
const NO4 = { z: NO3.z + (NO1.z - NO2.z), y: NO3.y + (NO2.y - NO1.y) };

const kinds = Object.fromEntries(Object.entries(Y.kinds).map(([k, spec]) => {
  const s = { ...spec };
  if (s.boxes) s.boxes = s.boxes.map(box);
  if (s.auto) s.auto = { ...s.auto, regions: s.auto.regions.map(box), size: s.auto.size.map((n) => n * (KX + KZ) / 2) };
  if (s.gun) {
    const g = { ...s.gun };
    if (g.minLen) g.minLen *= KZ;
    if (g.ahead) g.ahead *= KZ;
    // Her barrels are the Yamato's drawn to her size: their test, in the Yamato's metres.
    if (g.test) { const t = g.test; g.test = (p) => t({ ...p, px0: p.px0 / KX, px1: p.px1 / KX, py0: p.py0 / KY, py1: p.py1 / KY, pz0: p.pz0 / KZ, pz1: p.pz1 / KZ, face: p.face / KZ }); }
    s.gun = g;
  }
  return [k, s];
}));
// Her after 15.5 cm stays where it is when she is lengthened (`fixed`),
// though its barrels reach aft over the cut: its box only centred again.
// and raised.
// Her 15.5 cm drawn bigger than the Yamato's: their bags' rims run further back.
kinds.sec = { ...kinds.sec, gun: { ...kinds.sec.gun, bagBack: 1.5, ahead: 0.88 }, boxes: [kinds.sec.boxes[0], { ...box(Y.kinds.sec.boxes[1]), y: Y.kinds.sec.boxes[1].y.map((v) => v * KY + RAISE), z: Y.kinds.sec.boxes[1].z.map((v) => v * KZ + INSERT / 2) }] };
// And her No.4, No.2's box turned end for end onto her No.4's seat: cut after
// No.3, under it.
{
  const b2 = kinds.main.boxes[1];
  const c = INSERT / 2;
  const z2 = NO2.z + c, z4 = NO4.z + c, dy = NO4.y - NO2.y;
  const no4 = { x: b2.x.map((v) => -v).reverse(), y: b2.y.map((v) => v + dy), z: b2.z.map((v) => z4 - (v - z2)).reverse() };
  kinds.main = { ...kinds.main, boxes: [...kinds.main.boxes, no4], gun: { ...kinds.main.gun, rests: [0, 0, Math.PI, Math.PI] } };
}

// ---- what more she carries ------------------------------------------------
// (Her metres, once centred: where her cut finds each seat.)
// Four 100 mm twins in gunhouses a side where the Shikishima has three, the
// four the same distance apart from her foremost to her aftermost. The two
// between stand further out from her superstructure than the Shikishima's
// (`out`), clear of the open 100 mm in the tubs over them: each on the
// foremost's barbette, as the model draws it out from her superstructure's
// side, drawn again there (the middle one's own left as it is, under the
// two). Her cut finds a seat by the 12.7 cm on it; the two that have none
// are written into her data after it (each the foremost's, where it comes):
// the gunhouses on them are the 100 mm's own (satsuma.js). The round house
// on the platform abaft the middle one moved aft, between the two abaft it.
const HA = [
  { x: 13.09, out: 15.2, fwd: 6.21, mid: -5.67, aft: -16.10, house: { x: 13.22, z: -10.92, nodes: [64, 70, 42] } },
  { x: -12.89, out: -15.2, fwd: 6.21, mid: -5.73, aft: -16.14, house: { x: -13.03, z: -10.94, nodes: [64, 72, 42] } },
];
/** Where each of her four 100 mm a side stands along her, foremost first. */
const HUNDREDS = HA.map((h) => [0, 1, 2, 3].map((k) => +(h.fwd + (h.aft - h.fwd) * k / 3).toFixed(3)));
/** The model's piece her platform is. */
const PLATFORM = [42];
// Five 40 mm pods a side at her deck edge abreast them, as the Yamato's
// are: the model draws them there already (a sixth, abaft them, was drawn
// for a time and taken off again: it crowded the pod inboard of it).
// And eight more 25 mm triples, in pairs either side of her: three a side
// in a line on her after deck beside her after turrets, the same distance
// apart -- abaft No.3 and abreast its fore side, clear of its gunhouse as it
// trains, and abreast No.4, under its gunhouse on its tall barbette -- and
// one a side on her forecastle ahead of No.1. Each an open triple of hers on
// her deck (the one abreast her after superstructure, or for the forecastle
// pair the one abreast No.1), its foot ring with it, drawn again there.
const AA2 = [82, 84, 86, 88, 90, 92, 94, 96, 138];
const AFT_TRIPLES = { x: 12.4, z: [-84.4, -69.7, -55.0] };
const TRIPLES = [
  { x: 12.672, z: -32.733, at: AFT_TRIPLES.z.map((z) => [AFT_TRIPLES.x, 0, z]) },
  { x: -12.395, z: -32.87, at: AFT_TRIPLES.z.map((z) => [-AFT_TRIPLES.x, 0, z]) },
  { x: 10.517, z: 57.454, at: [[6.3, -0.07, 80.2]] },
  { x: -10.548, z: 57.417, at: [[-6.3, -0.07, 80.2]] },
];
// The open 25 mm triple either side of No.4 abaft her new ones, close by
// the aftermost of them, taken off: its gun and its foot ring.
const GONE_TRIPLES = [{ x: 12.20, z: -90.18 }, { x: -12.21, z: -90.40 }];
const ALSO = [
  ...HA.flatMap((h, i) => {
    const [, z1, z2] = HUNDREDS[i], s = Math.sign(h.x);
    const house = (HUNDREDS[i][2] + HUNDREDS[i][3]) / 2 - h.house.z;
    return [
      { x: h.house.x, z: h.house.z, r: 1.7, nodes: h.house.nodes, pick: (v) => Math.min(...v.map((p) => p[1])) > 12.4, to: [[0, 0, house]], move: true },
      // (what of her superstructure, its rails and its stays, would stand
      // inside their gunhouses taken off)
      ...[z1, z2].map((z) => ({
        x: h.out, z, r: 7, nodes: [148, 42], to: [], move: true,
        pick: (v, c) => c[1] > 12.75 && c[1] < 15.4 && (c[0] - h.out) * s > -3.7 && (c[0] - h.out) * s < 2.6 && Math.abs(c[2] - z) < 2.45
          && v.every((p) => p[1] > 12.3),
      })),
      { x: h.x, z: h.fwd, r: 4.4, nodes: PLATFORM, pick: (v, c) => c[1] > 9.6 && c[1] < 12.62 && v.every((p) => p[0] * s > 11.8), to: [[h.out - h.x, 0.01, z1 - h.fwd], [h.out - h.x, 0.02, z2 - h.fwd]] },
    ];
  }),
  ...GONE_TRIPLES.map((t) => ({ x: t.x, z: t.z, r: 2.6, nodes: AA2, to: [], move: true })),
  ...TRIPLES.map((t) => ({ x: t.x, z: t.z, r: 2.6, nodes: AA2, to: t.at.map(([x, dy, z]) => [x - t.x, dy, z - t.z]) })),
];

const OUT_SKIN = 'client/js/render/satsuma2Skin.data.js';
await prepare({
  ...Y,
  name: 'Satsuma', script: 'build/prepare-satsuma2-hull.mjs',
  out: 'client/js/render/satsuma2Hull.data.js',
  // Drawn first at the Shikishima's length, then brought to her beam and her
  // depth about her centreline and her waterline (`squash`): the draught
  // given here is the one that, squashed, floats her at 11.4 m. Then
  // lengthened to her own (`reshape`).
  loa: 263 * KZ, draught: 11.4 * KZ / KY,
  squash: [KX / KZ, KY / KZ],
  reshape: satsumaReshape({
    cut: CUT, slab: SLAB, insert: INSERT, no2: NO2, no4: NO4,
    // Her deck about No.2, the highest of it under her barbette, and about her No.4.
    deck2: 8.45, deck4: 9.45, deckAt: 9.45,
    turret: 102, barbette: 8.9, ring: [100, 144], wire: 148, hull: [142, 144, 146],
    // Her after 15.5 cm, its turret and the barbette it stands on over its
    // deckhouse's roof (13 m to its ring at 15.1 m), drawn up.
    lift: { ...SEC2, r: 4.8, from: 13.0, top: 15.1, by: RAISE, whole: [48], nodes: [144, 46] },
    // Her after 15.5 cm, its barrels laid aft over the cut, and its
    // barbette, standing over her deck across it: left where they are.
    fixed: [
      { nodes: [46, 48] },
      { nodes: [144], x: [-11, 11], y: [9.6, 30], z: [-58, -44] },
    ], loa: 263 * KZ + INSERT,
    also: ALSO,
  }),
  // Her tower top -- its rangefinder and the radars on it -- stands a hair
  // off the tower in the model; drawn to her breadth the hair is wider than
  // the floaters' reach, and it would be taken off her as hanging in the air.
  floaters: { ...Y.floaters, keep: [{ x: [-11, 11], y: [37, 52], z: [8, 19] }] },
  paintLines: Y.paintLines.map((n) => n * KY),
  deckFallback: Y.deckFallback * KY,
  amax: Y.amax * KX * KZ,
  rigging: { ...Y.rigging, y: Y.rigging.y * KY },
  skin: { out: OUT_SKIN },
  kinds,
});

// Her two seats a side for 100 mm with no 12.7 cm of the model's on them:
// the foremost's, on her platform where each comes.
{
  const file = path.join(ROOT, 'client/js/render/satsuma2Hull.data.js');
  const src = readFileSync(file, 'utf8');
  const head = 'export const MOUNTS = ';
  const line = src.split('\n').find((l) => l.startsWith(head));
  const MOUNTS = JSON.parse(line.slice(head.length).replace(/;$/, ''));
  for (const [i, h] of HA.entries()) {
    const fwd = MOUNTS.ha.find((q) => Math.hypot(q.x - h.x, q.z - h.fwd) < 0.8);
    for (const z of HUNDREDS[i].slice(1, 3)) MOUNTS.ha.push({ ...fwd, x: h.out, z });
  }
  writeFileSync(file, src.replace(line, `${head}${JSON.stringify(MOUNTS)};`));
  console.log(`ha: ${MOUNTS.ha.length} seats, ${HUNDREDS.map((zs) => zs.join('/')).join(' and ')}`);
}

// Her pictures are the Yamato's own: taken from her module, not written again.
{
  const file = path.join(ROOT, OUT_SKIN);
  const own = readFileSync(file, 'utf8');
  const yam = readFileSync(path.join(ROOT, 'client/js/render/yamatoSkin.data.js'), 'utf8');
  const line = (s) => s.split('\n').find((l) => l.startsWith('export const IMAGES = '));
  if (line(own) !== line(yam)) throw new Error('the Satsuma\'s pictures are not the Yamato\'s');
  writeFileSync(file, own.replace(line(own), "export { IMAGES } from './yamatoSkin.data.js';"));
  console.log(`skin: pictures taken from yamatoSkin.data.js, ${(readFileSync(file).length / 1e6).toFixed(2)} MB`);
}
