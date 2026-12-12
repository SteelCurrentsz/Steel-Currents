// DONOTREDO: the Brooklyn is remade (Dec 2026 remake pass): her own model in the
// Satsuma's colours and look, the model's game traces and strays taken off,
// and checked (no holes, no misshapes, nothing extra; every mounting trains
// about its own seat). Leave her model and this file as they are.
//
// USS Brooklyn off the owner's model of her -- "USS Brooklyn" by kriss50
// (https://skfb.ly/ptOVJ), under Creative Commons Attribution 4.0, credited
// on the game's Credits screen -- through build/kriss-hull.mjs: her hull, her
// bridge, her two funnels, her masts, her hangar and her crane as one mesh in
// the Satsuma's colours, and every mounting of hers that trains cut free of
// her, each as the model drew it: her five triple 6 in turrets, her four
// quadruple 40 mm Bofors and twelve of her Oerlikons; and her four screws.
//
// The model draws her length along X, her bow to +X. Two things it draws are
// not hers and are left off her: the four enclosed twin 5"/38s of her
// rebuilt sisters (the Brooklyn kept her eight open 5"/25s to the end; hers
// are the Indianapolis's, planted on the decks the twins stood on), and her
// catapult girders, which seaplaneFits.js draws so that they train and throw
// her Kingfishers off.
//
//   npm i --no-save meshoptimizer@0.22 sharp     (see build/sculpt-source.mjs)
//   node build/prepare-brooklyn-hull.mjs
import { prepare } from './kriss-hull.mjs';
import { SATSUMA_PAINTS, inSatsuma, usnCruiserPaint, BOOT } from './kriss-paints.mjs';
import { plantGuns } from './borrow-guns.mjs';
import { SHIP_CLASSES } from '../shared/ships.js';

const OUT = 'client/js/render/brooklynHull.data.js';
// Every mounting is pieces of the model of its own: a turret its gunhouse,
// its barrels and the life rafts lashed to it; a Bofors quad its mount and
// its guns; an Oerlikon its pedestal and its gun.
const ALL = { x: [-12, 12], y: [-10, 40], z: [-100, 100], hullToo: true };
const pieces = (nodes) => ({ ...ALL, nodes });
const auto = (nodes, size, gun) => ({ auto: { regions: [{}], nodes, size, minFaces: 20, gap: 0.3 }, gun });
const NOT_HERS = [645, 647, 649, 651, 653, 655, 657, 659, 75, 77];

await prepare({
  // Each turns on the middle of its ring in her hull (the ring survey, build/turn-audit.html):
  // seated at the middle of its foot, a gunhouse that overhangs aft swung off its ring.
  pivots: {main: [[0.0, 57.86], [0.0, 45.71], [0.0, 33.65], [0.0, -44.68], [0.0, -55.0]], quad: [[-6.73, 2.43], [6.73, 2.44], [-2.42, -31.96], [2.43, -31.96]]},
  name: 'Brooklyn', script: 'build/prepare-brooklyn-hull.mjs',
  src: 'assets/models/uss_brooklyn-maximum-compressed.glb',
  out: OUT,
  credit: '"USS Brooklyn" by kriss50 (https://skfb.ly/ptOVJ), CC BY 4.0',
  // The blast bags go up with the barrels (kriss-hull `bagsUp`).
  bagsUp: true, // every gun kind
  // 185.4 m over all, 6.9 m deep.
  loa: 185.4, draught: 6.9, bow: '+x', groupDepth: 2,
  paints: SATSUMA_PAINTS, deckPaints: ['wood'], paint: inSatsuma(usnCruiserPaint), paintLines: [0, BOOT],
  // Thinned no further than a hundred and fifty thousand faces (fewer, and
  // her small fittings came out crumpled), her mountings no further than 8000.
  deckFallback: 5, decimate: true, hullTris: 150000, mountTris: 8000, hullError: 0.004, amax: 2.0,
  drop: [new RegExp(`^Object_(${NOT_HERS.join('|')})$`)],
  // Whatever hangs clear of her goes.
  floaters: {},
  rigging: { y: 14 },
  kinds: {
    // No.1 on her forecastle, No.2 superfiring over it, No.3 down on her
    // main deck abaft it facing astern; No.4 superfiring over No.5 aft.
    main: { boxes: [
      pieces([271, 273, 275, 279, 283, 287]),
      pieces([291, 293, 295, 299, 303, 307]),
      pieces([311, 313, 315, 319, 323, 327]),
      pieces([359, 361, 363, 367, 371, 375, 379]),
      pieces([331, 333, 335, 339, 343, 347, 351, 355]),
    ], gun: { guns: 3, minLen: 2, tris: 4500, error: 0.004 } },
    // Her four quadruple Bofors and twelve Oerlikons, which train whole.
    quad: auto([15, 17, 19, 21, 23, 25, 27, 29], [2, 7], { whole: true, tris: 1400, error: 0.006 }),
    oer: auto([51, 53, 67, 69, 59, 61, 63, 65, 55, 57, 43, 45, 47, 49, 39, 41, 35, 37, 71, 73, 11, 13, 31, 33], [0.6, 3], { whole: true, tris: 600, error: 0.01 }),
    screw: auto([397, 399, 401, 403], [1, 8], null),
  },
});

// Her eight single 5"/25s: the Indianapolis's, off her own model, on the
// seats her datasheet gives them.
const GEAR = { paint: [[0x25, 0x27, 0x2c], [0x13, 0x14, 0x17]] };
const sec = SHIP_CLASSES.brooklyn.secondary.mounts.map((m) => [m.x, m.z, m.rest]);
await plantGuns(OUT, { sec: { from: ['indianapolis', 'sec'], r: 1.6, at: sec } }, GEAR);

// Her height map reads a pit half a metre by one in the platform of her
// port after 5"/25, where her plating is whole (a look straight down shows
// it): filled at the platform's height, so the gun and her men stand on it.
{
  const { readFileSync, writeFileSync } = await import('node:fs');
  const src = readFileSync(OUT, 'utf8');
  const m = src.match(/^export const SURFACE = (.*);$/m);
  const S = JSON.parse(m[1]);
  const b = Buffer.from(S.b64, 'base64');
  const at = (i, j) => (j * S.nx + i) * 2;
  const box = { x: [-5.9, -5.1], z: [-20.9, -19.6] };
  let filled = 0;
  for (let j = 0; j < S.nz; j++) {
    const z = S.z0 + j * S.step;
    if (z < box.z[0] || z > box.z[1]) continue;
    for (let i = 0; i < S.nx; i++) {
      const x = S.x0 + i * S.step;
      if (x < box.x[0] || x > box.x[1]) continue;
      if (b.readInt16LE(at(i, j)) < 870) { b.writeInt16LE(873, at(i, j)); filled++; }
    }
  }
  S.b64 = b.toString('base64');
  writeFileSync(OUT, src.replace(m[0], `export const SURFACE = ${JSON.stringify(S)};`));
  console.log(`surface: ${filled} cells of the pit under her port after 5"/25 filled`);
}
