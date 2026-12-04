// G3, the battlecruiser the Admiralty ordered in 1921 and cancelled under the
// Washington Treaty, traced off the owner's reference model of her -- "G3
// Class Battlecruiser" by HMS Maid Nelson
// (https://sketchfab.com/3d-models/g3-class-battlecruiser-17b7b66f0b804956b55a564ddee4d409).
// That model's licence (CC BY-NC-ND 4.0) does not let the game carry it, so
// none of it is carried: she is measured off it and built afresh (see
// build/trace-ship.mjs) -- her lines, the plan of her upperworks, and where her
// mountings stand -- and cut by build/kriss-hull.mjs as any ship is.
//
// Her mountings, as the model has her refitted: three triple 16-inch, A and B
// forward and X abaft her tower, B and X each with an eight-barrelled pom-pom
// on her roof; eight twin 6-inch, four a side; four 4.7-inch high-angle guns;
// sixteen more pom-poms and her Oerlikons.
//
//   npm i --no-save meshoptimizer@0.22 sharp     (see build/sculpt-source.mjs)
//   SEATS=1 node build/prepare-g3-hull.mjs        measure her seats off the model (build/traced/g3-seats.json)
//   node build/prepare-g3-hull.mjs                trace her and cut her
import { readFileSync, writeFileSync, mkdirSync } from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { prepare, ROOT } from './kriss-hull.mjs';
import { RENOWN_PAINTS, renownPaint, BOOT } from './kriss-paints.mjs';
import { traced, seatsOf, MOUNTS } from './trace-ship.mjs';

const PI = Math.PI;
const SEATS = path.join(ROOT, 'build/traced/g3-seats.json');

const BASE = {
  name: 'G3', script: 'build/prepare-g3-hull.mjs',
  src: 'assets/models/g3_class_battlecruiser-balanced-compressed.glb',
  // 260.9 m over all (856 ft), 9.9 m draught, as designed.
  loa: 260.9, draught: 9.9, bow: '+z', groupDepth: 2,
  paints: RENOWN_PAINTS, paint: renownPaint, paintLines: [0, BOOT],
  deckFallback: 7, decimate: true, hullTris: 60000, hullError: 0.004, amax: 2.0,
};

if (process.env.SEATS) {
  // Where every mounting of hers stands, measured off the model: each kind
  // found by the name the model gives its pieces.
  const out = path.join(os.tmpdir(), 'g3-seats.data.js');
  await prepare({
    ...BASE, out, credit: 'seats', rigging: { y: 16 },
    kinds: {
      main: { boxes: [
        { x: [-7, 7], y: [7, 11], z: [59, 85], nodes: [6], hullToo: true },
        { x: [-7, 7], y: [9.5, 16.5], z: [40, 65.5], nodes: [16, 13, 14], hullToo: true },
        { x: [-7, 7], y: [7, 14], z: [-9.5, 16.5], nodes: [38, 35, 36], hullToo: true },
      ], gun: { whole: true, tris: 4000, error: 0.004, rests: [0, 0, PI] } },
      sec: { auto: { regions: [{}], names: 'bgs068', byNode: true, gap: 0.3, size: [3, 12], minFaces: 300 },
        gun: { whole: true, tris: 1600, error: 0.008 } },
      dp: { auto: { regions: [{}], names: 'bgs064', gap: 0.2, size: [1, 8], minFaces: 300 },
        gun: { whole: true, tris: 900, error: 0.01 } },
      pom: { auto: { regions: [{}], names: 'bga008', gap: 0.2, size: [2, 6], minFaces: 300 },
        gun: { whole: true, tris: 1400, error: 0.01 } },
      aa1: { auto: { regions: [{}], names: 'bga007|bga020', gap: 0.2, size: [0.5, 3], minFaces: 150 },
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
const build = {
  // B and X carry a pom-pom on the roof, which trains with the turret.
  main: (s, i) => {
    const t = MOUNTS.triple({ cal: 16 });
    if (i > 0) t.add(MOUNTS.multiple({ rows: 2, cols: 4 }).placed(0, 3.8, -2.4, 0));
    return t;
  },
  sec: () => MOUNTS.twin({ len: 7.6 }),
  dp: () => MOUNTS.singleHA({ len: 4.8 }),
  pom: () => MOUNTS.multiple({ rows: 2, cols: 4 }),
  aa1: () => MOUNTS.single({ len: 2.2 }),
};
/** A kind cut from her own pieces, each mounting a piece to itself. */
const kind = (k, tris, size = [0.3, 40]) => ({
  auto: { regions: [{}], names: `^gun_${k}_`, byNode: true, gap: 0.2, size, minFaces: 10 },
  gun: { whole: true, tris, error: 0.01, rests: seats[k].map((s) => s.rest) },
});

await prepare({
  ...BASE,
  out: 'client/js/render/g3Hull.data.js',
  credit: 'traced (not copied) off "G3 Class Battlecruiser" by HMS Maid Nelson (https://sketchfab.com/3d-models/g3-class-battlecruiser-17b7b66f0b804956b55a564ddee4d409): her lines, her plan and her seats measured, every face built afresh',
  reshape: traced({
    seats, build,
    // Her guns and directors, which are built afresh, and her rigging.
    skip: /bg[ams]\d|bd0\d|wire|signal_lamp|_net_|transparent/i,
    masts: { min: 6, r: 0.5 },
  }),
  kinds: {
    main: kind('main', 3000),
    sec: kind('sec', 1200),
    dp: kind('dp', 600),
    pom: kind('pom', 900),
    aa1: kind('aa1', 200),
  },
});
