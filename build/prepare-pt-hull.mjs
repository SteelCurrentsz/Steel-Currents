// An Elco 80-foot PT boat, traced off the owner's reference model of one --
// "Elco 80ft PT" by ThomasBeerens
// (https://sketchfab.com/3d-models/elco-80ft-pt-e759cb35865c480f8db77c91020e8f6c).
// That model's licence (CC BY-NC 4.0) does not let the game carry it, so none
// of it is carried: she is measured off it and built afresh (see
// build/trace-ship.mjs) -- her lines, the plan of her cabin and cockpit, and
// where her guns stand -- and cut by build/kriss-hull.mjs as any ship is.
//
// Her guns, as the model arms her: the 20 mm Oerlikon on her stern and her two
// twin .50-calibre Brownings in their tubs either side of her cockpit. Her four
// Mark 18 tubes, two a side and angled out, are built with her hull: they do
// not train.
//
//   npm i --no-save meshoptimizer@0.22 sharp     (see build/sculpt-source.mjs)
//   SEATS=1 node build/prepare-pt-hull.mjs        measure her seats off the model (build/traced/pt-seats.json)
//   node build/prepare-pt-hull.mjs                trace her and cut her
import { readFileSync, writeFileSync, mkdirSync } from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { prepare, ROOT } from './kriss-hull.mjs';
import { USN_PAINTS, usnPaint, BOOT } from './kriss-paints.mjs';
import { traced, seatsOf, MOUNTS, Soup } from './trace-ship.mjs';

const PI = Math.PI;
const SEATS = path.join(ROOT, 'build/traced/pt-seats.json');

/**
 * Her four Mark 18 tubes, [across, along, up, angle]: the forward pair abreast
 * her cockpit, the after pair abreast her engine room, each splayed out at its
 * muzzle. Port is +x.
 */
export const PT_TUBES = [
  [2.55, -0.5, 2.0, 0.11], [-2.55, -0.5, 2.0, -0.11],
  [1.85, -8.7, 1.7, 0.18], [-1.85, -8.7, 1.7, -0.18],
];

const BASE = {
  name: 'PT', script: 'build/prepare-pt-hull.mjs',
  src: 'assets/models/elco_80ft_pt-balanced-compressed.glb',
  // 24.4 m over all (80 ft 3 in), 1.6 m draught.
  loa: 24.46, draught: 1.6, bow: '+x', groupDepth: 2,
  paints: USN_PAINTS, paint: (f) => (f.up && !f.kind && f.cy > 1.2 ? 'deck' : usnPaint(f)), paintLines: [0, BOOT],
  deckFallback: 2.0, decimate: true, hullTris: 30000, hullError: 0.003, sideIn: 0.2,
};

if (process.env.SEATS) {
  const out = path.join(os.tmpdir(), 'pt-seats.data.js');
  await prepare({
    ...BASE, out, credit: 'seats',
    kinds: {
      // The 20 mm on her stern, trained astern.
      main: { boxes: [{ x: [-1, 1], y: [1, 4], z: [-12, -8], nodes: [4, 6] }],
        gun: { whole: true, tris: 900, error: 0.01, rests: [PI] } },
      // Her twin .50s, the starboard tub forward of the port one.
      aa2: { boxes: [
        { x: [-2, 0], y: [2, 4.5], z: [-0.5, 2.5], nodes: [10, 8] },
        { x: [0, 2], y: [2, 4.5], z: [-7, -4], nodes: [14, 12] },
      ], gun: { whole: true, tris: 600, error: 0.01 } },
    },
  });
  mkdirSync(path.dirname(SEATS), { recursive: true });
  const seats = await seatsOf(out);
  seats.main[0].rest = PI;
  // The model draws her .50s without their tubs: each tub stands on her deck.
  for (const s of seats.aa2) s.y = 2.05;
  writeFileSync(SEATS, JSON.stringify(seats, null, 1) + '\n');
  console.log(`seats written to ${path.relative(ROOT, SEATS)}`);
  process.exit(0);
}

const seats = JSON.parse(readFileSync(SEATS, 'utf8'));
const build = {
  main: () => MOUNTS.single({ len: 2.2, h: 1.25, shield: 1.1 }),
  aa2: () => MOUNTS.tub({ r: 0.8, h: 0.95 }),
};
const kind = (k, tris) => ({
  auto: { regions: [{}], names: `^gun_${k}_`, byNode: true, gap: 0.2, size: [0.2, 10], minFaces: 10 },
  gun: { whole: true, tris, error: 0.01, rests: seats[k].map((s) => s.rest) },
});

await prepare({
  ...BASE,
  out: 'client/js/render/ptHull.data.js',
  credit: 'traced (not copied) off "Elco 80ft PT" by ThomasBeerens (https://sketchfab.com/3d-models/elco-80ft-pt-e759cb35865c480f8db77c91020e8f6c): her lines, her plan and her seats measured, every face built afresh',
  reshape: traced({
    seats, build,
    // Her guns, her torpedoes and their racks, which are built afresh.
    skipNodes: [4, 6, 8, 10, 12, 14, 40, 42, 44, 46, 48, 50, 52, 54, 56],
    hullBelow: 0.8, keelHalf: 0.12, upperStep: 0.25, open: 1,
    masts: { min: 1.6, r: 0.08 },
    // Her four tubes and their cradles, on her deck.
    extra: (add) => {
      const tubes = new Soup();
      for (const [x, z, y, a] of PT_TUBES) {
        const t = new Soup();
        t.barrel(0, 0, -3.45, 6.9, 0.33, 0.33, 14);                       // the tube
        t.barrel(0, 0, 3.3, 0.25, 0.38, 0.38, 14);                        // its muzzle ring
        t.boxAt(0, -0.55, -2.2, 0.7, 0.3, 0.4).boxAt(0, -0.55, 1.6, 0.7, 0.3, 0.4);  // its cradles
        tubes.add(t.placed(x, y, z, a));
      }
      add('traced_tubes', tubes);
    },
  }),
  kinds: {
    main: kind('main', 300),
    aa2: kind('aa2', 300),
  },
});
