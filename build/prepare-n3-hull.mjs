// N3, the 18-inch battleship the Admiralty drew in 1921 alongside the G3 and
// never ordered once the Washington Treaty was signed, traced off the owner's
// reference model of her as she might have been refitted -- "N3 Class
// Battleship Refit" by HMS Maid Nelson
// (https://sketchfab.com/3d-models/n3-class-battleship-refit-0935b26c922e4d8ab49d22b9cd0fdffd).
// That model's licence (CC BY-NC-ND 4.0) does not let the game carry it, so
// none of it is carried: she is measured off it and built afresh (see
// build/trace-ship.mjs) -- her lines, the plan of her upperworks, and where her
// mountings stand -- and cut by build/kriss-hull.mjs as any ship is.
//
// Her mountings, as the model has her refitted: three triple 18-inch, A and B
// forward and X abaft her tower, B and X each with a twin STAAG Bofors on her
// roof; six twin 5.25-inch; eight sextuple Bofors, two twin Bofors and four
// more STAAGs; twelve single Bofors and her Oerlikons.
//
//   npm i --no-save meshoptimizer@0.22 sharp     (see build/sculpt-source.mjs)
//   SEATS=1 node build/prepare-n3-hull.mjs        measure her seats off the model (build/traced/n3-seats.json)
//   node build/prepare-n3-hull.mjs                trace her and cut her
import { readFileSync, writeFileSync, mkdirSync } from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { prepare, ROOT } from './kriss-hull.mjs';
import { RENOWN_PAINTS, renownPaint, BOOT } from './kriss-paints.mjs';
import { traced, seatsOf, MOUNTS } from './trace-ship.mjs';

const PI = Math.PI;
const SEATS = path.join(ROOT, 'build/traced/n3-seats.json');

const BASE = {
  name: 'N3', script: 'build/prepare-n3-hull.mjs',
  src: 'assets/models/n3_class_battleship_refit-balanced-compressed.glb',
  // 249.9 m over all (820 ft), 10.1 m draught, as designed.
  loa: 249.9, draught: 10.1, bow: '+z', groupDepth: 2,
  paints: RENOWN_PAINTS, paint: renownPaint, paintLines: [0, BOOT],
  deckFallback: 7, decimate: true, hullTris: 60000, hullError: 0.004, amax: 2.0,
};

if (process.env.SEATS) {
  // Where every mounting of hers stands, measured off the model: each kind
  // found by the name the model gives its pieces.
  const out = path.join(os.tmpdir(), 'n3-seats.data.js');
  await prepare({
    ...BASE, out, credit: 'seats', rigging: { y: 16 },
    kinds: {
      main: { boxes: [
        { x: [-7, 7], y: [7, 12], z: [46, 75], nodes: [61, 57, 59, 63], hullToo: true },
        { x: [-7, 7], y: [10, 18], z: [28, 57], nodes: [34, 28, 30, 36, 44, 45], hullToo: true },
        { x: [-7, 7], y: [7, 15], z: [-29.5, -0.5], nodes: [13, 7, 9, 15, 23, 24], hullToo: true },
      ], gun: { whole: true, tris: 4500, error: 0.004, rests: [0, 0, PI] } },
      sec: { auto: { regions: [{}], names: 'bgs065', byNode: true, gap: 0.3, size: [3, 12], minFaces: 300 },
        gun: { whole: true, tris: 1600, error: 0.008 } },
      aa6: { auto: { regions: [{}], names: 'bga033_40mm_bofors_mk_vi9', byNode: true, gap: 0.2, size: [2, 7], minFaces: 1000 },
        gun: { whole: true, tris: 1200, error: 0.01 } },
      aa2: { auto: { regions: [{}], names: 'bga033_40mm_bofors_mk_vi(4)?_bga', byNode: true, gap: 0.2, size: [2, 7], minFaces: 1000 },
        gun: { whole: true, tris: 1000, error: 0.01 } },
      staag: { auto: { regions: [{}], names: 'bga036_staag_markv_[13]_bga', byNode: true, gap: 0.2, size: [2, 7], minFaces: 1000 },
        gun: { whole: true, tris: 1200, error: 0.01 } },
      aa1: { auto: { regions: [{}], names: 'bga061', gap: 0.2, size: [1, 4], minFaces: 500 },
        gun: { whole: true, tris: 500, error: 0.02 } },
      oer: { auto: { regions: [{}], names: 'bga007', gap: 0.2, size: [0.5, 3], minFaces: 150 },
        gun: { whole: true, tris: 260, error: 0.05 } },
    },
  });
  mkdirSync(path.dirname(SEATS), { recursive: true });
  const seats = await seatsOf(out);
  // The main battery's rests are known, not measured: A and B ahead, X astern.
  seats.main.forEach((s, i) => { s.rest = [0, 0, PI][i]; });
  writeFileSync(SEATS, JSON.stringify(seats, null, 1) + '\n');
  console.log(`seats written to ${path.relative(ROOT, SEATS)}`);
  process.exit(0);
}

const seats = JSON.parse(readFileSync(SEATS, 'utf8'));
/** Each of her mountings, built afresh (see build/trace-ship.mjs). */
const STAAG = () => MOUNTS.multiple({ rows: 1, cols: 2, gap: 0.62, len: 3.0, r: 0.07, w: 2.8, d: 2.6, h: 1.7, base: 1.4, radar: true });
const build = {
  // B and X carry a STAAG on the roof, which trains with the turret.
  main: (s, i) => {
    const t = MOUNTS.triple({ cal: 18 });
    if (i > 0) t.add(STAAG().placed(0, 0.4 + 3.4 * 18 / 16, -2.6, 0));
    return t;
  },
  sec: () => MOUNTS.twin({ len: 6.9, w: 5.0, h: 2.9, d: 6.0, r: 0.16, gap: 1.3 }),
  aa6: () => MOUNTS.multiple({ rows: 2, cols: 3, gap: 0.5, len: 3.0, r: 0.07, w: 3.6, d: 2.8, h: 1.6, base: 1.8 }),
  aa2: () => MOUNTS.multiple({ rows: 1, cols: 2, gap: 0.6, len: 3.0, r: 0.07, w: 2.8, d: 2.6, h: 1.8, base: 1.5 }),
  staag: STAAG,
  aa1: () => MOUNTS.single({ len: 2.9, r: 0.065, h: 1.4, shield: 1.6 }),
  oer: () => MOUNTS.single({ len: 2.2 }),
};
/** A kind cut from her own pieces, each mounting a piece to itself. */
const kind = (k, tris, size = [0.3, 40]) => ({
  auto: { regions: [{}], names: `^gun_${k}_`, byNode: true, gap: 0.2, size, minFaces: 10 },
  gun: { whole: true, tris, error: 0.01, rests: seats[k].map((s) => s.rest) },
});

await prepare({
  ...BASE,
  out: 'client/js/render/n3Hull.data.js',
  credit: 'traced (not copied) off "N3 Class Battleship Refit" by HMS Maid Nelson (https://sketchfab.com/3d-models/n3-class-battleship-refit-0935b26c922e4d8ab49d22b9cd0fdffd): her lines, her plan and her seats measured, every face built afresh',
  reshape: traced({
    seats, build,
    // Her guns and directors, which are built afresh, and her rigging.
    skip: /bg[ams]\d|bd0\d|wire|signal_lamp|_net_|transparent/i,
    masts: { min: 6, r: 0.5 },
  }),
  kinds: {
    main: kind('main', 3200),
    sec: kind('sec', 1200),
    aa6: kind('aa6', 900),
    aa2: kind('aa2', 600),
    staag: kind('staag', 600),
    aa1: kind('aa1', 300),
    oer: kind('oer', 200),
  },
});
