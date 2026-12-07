// USS Montana (BB-67), off the Iowa's model -- "USS Missouri (World of
// Warships)" by KojfDiscord (https://skfb.ly/ptpCu), under Creative Commons
// Attribution 4.0, the model the Iowa is drawn from (build/iowa-config.mjs;
// credited in docs/CREDITS.html) -- made over to the Montana class's size:
//
//                Montana    Iowa
//   over all     280.8 m    270.4 m    (921 ft 3 in, 887 ft 3 in)
//   beam          36.9 m     33.0 m    (121 ft 2 in, 108 ft 2 in)
//   draught       11 m       11 m
//
// Broadened about her centreline and lengthened amidships aft, through her
// after superstructure abaft her mainmast's step and again forward of
// Turret III, by build/montana-reshape.mjs (her sizes and her cuts are
// shared/montanaLines.js, which her datasheet reads too). Her two cuts are
// where the model was measured, station by station, to have nothing running
// across but her plating, her decks, her rails and her wires -- and, at the
// first, her mainmast's tripod, which is kept whole forward of it.
//
// Her hull only, for now: she carries the Iowa's battery where the Iowa's
// model stands it, moved with her, until her own is drawn.
//
// In a dazzle of her own in the Tillman's colours (iowa-camo.mjs `dazzle`).
//
//   node build/prepare-montana-hull.mjs
import { prepare } from './kriss-hull.mjs';
import { iowaConfig } from './iowa-config.mjs';
import { dazzle, IOWA_PAINTS } from './iowa-camo.mjs';
import { montanaReshape } from './montana-reshape.mjs';
import { BROAD, LOA, montanaZ } from '../shared/montanaLines.js';
import { SHIP_CLASSES } from '../shared/ships.js';

const I = iowaConfig();
const IOWA = SHIP_CLASSES.iowa;

// ---- her mountings' seats, on the Iowa -----------------------------------------
const pieces = (name) => IOWA.aa.guns.filter((g) => g.piece === name).flatMap((g) => g.mounts);
const SEATS = {
  // Her barbettes kept round, and the deck about them.
  main: IOWA.turrets.map((t) => ({ x: t.x, z: t.z, r: [6.9, 9.5] })),
  sec: IOWA.secondary.mounts.map((s) => ({ x: s.x, z: s.z, r: [2.7, 4.0] })),
  aa4: pieces('aa4').map((s) => ({ x: s.x, z: s.z, r: [2.9, 4.2] })),
  aa1: pieces('aa1').map((s) => ({ x: s.x, z: s.z, r: [1.0, 1.7] })),
};
const range = (a, b) => [...Array(b - a + 1)].map((_, i) => a + i);
const mid = (b, ax) => (b[ax][0] + b[ax][1]) / 2;

// ---- where she is drawn out --------------------------------------------------
const reshape = montanaReshape({
  seats: Object.values(SEATS).flat(),
  // Her turrets and her screws, found by boxes: each moved whole.
  rigid: [
    ...I.kinds.main.boxes.map((box, i) => ({ box, x: 0, z: I.kinds.main.gun.pivots[i][1] })),
    ...I.kinds.screw.boxes.map((box) => ({ box, x: mid(box, 'x'), z: mid(box, 'z') })),
  ],
  // Her 5"/38s, her Bofors and her Oerlikons, the model's own pieces each.
  mounts: [
    { nodes: range(113, 117), seats: SEATS.sec },
    { nodes: range(94, 100), seats: SEATS.aa4 },
    { nodes: range(77, 80), seats: SEATS.aa1 },
  ],
  // Her mainmast, a tripod standing across the first cut on her after
  // deckhouse's roof: kept whole forward of it.
  keep: [{ box: { x: [-7, 7], y: [14, 60], z: [-43.5, -28.5] }, z: -35 }],
});

// ---- her own dazzle ------------------------------------------------------------
// Along her own length (her metres, ±140 m), a band layout of her own, each
// side its own; the Iowa's colours round in another order.
const CAMO = dazzle({
  starboard: [[-126, 1.2], [-104, -0.6], [-79, 0.8], [-60, -1.2], [-33, 0.5], [-9, -0.8],
    [12, 1.3], [38, -0.6], [58, 0.9], [83, -1.1], [108, 0.6], [128, -0.9]],
  port: [[-130, -0.6], [-109, 1.2], [-86, -0.9], [-61, 0.6], [-41, -0.8], [-14, 1.1],
    [9, -0.6], [33, 0.8], [55, -1.2], [80, 0.7], [104, -0.8], [124, 1.0]],
  split: [11.0, -0.015],
  pattern: ['light', 'dark', 'mid', 'light', 'mid', 'dark'],
});

// ---- her description: the Iowa's, moved to her ---------------------------------
const along = (b, dz) => ({ ...b, z: b.z.map((v) => v + dz), ...(b.not ? { not: b.not.map((n) => ({ ...n, z: n.z.map((v) => v + dz) })) } : {}) });
const pivots = I.kinds.main.gun.pivots.map(([x, z]) => [x, +montanaZ(z).toFixed(3)]);
const kinds = {
  ...I.kinds,
  main: {
    ...I.kinds.main,
    boxes: I.kinds.main.boxes.map((b, i) => along(b, montanaZ(I.kinds.main.gun.pivots[i][1]) - I.kinds.main.gun.pivots[i][1])),
    gun: { ...I.kinds.main.gun, pivots },
  },
  screw: {
    ...I.kinds.screw,
    boxes: I.kinds.screw.boxes.map((b) => {
      const dx = (BROAD - 1) * mid(b, 'x');
      return { ...along(b, montanaZ(mid(b, 'z')) - mid(b, 'z')), x: b.x.map((v) => v + dx) };
    }),
  },
};

await prepare({
  ...I,
  name: 'Montana', script: 'build/prepare-montana-hull.mjs',
  out: 'client/js/render/montanaHull.data.js',
  reshape,
  paints: IOWA_PAINTS, paint: CAMO.paint, cutPlanes: CAMO.planes,
  kinds,
});
console.log(`montana: ${LOA} m over all, turrets at ${pivots.map(([, z]) => z).join(', ')}`);
