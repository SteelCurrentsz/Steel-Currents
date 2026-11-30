// S-100, a Schnellboot of the S-100 class, drawn from the owner's model of her.
//
// Thirty-five metres, a hundred and seventeen tonnes, and forty-three knots
// on three Daimler-Benz diesels: the Allies called her an E-boat, and in the
// Channel and the North Sea she was the most dangerous small craft afloat.
// Her two tubes are in her forecastle, the armoured Kalottenbrücke is over her
// wheelhouse, and on the rails over her quarters are the mines she was sent
// out at night to lay across the convoy routes.
//
// Her hull, her bridge and her guns are the model -- "S-100 (War Thunder)" by
// KojfDiscord (https://skfb.ly/pvYrn), under Creative Commons Attribution 4.0
// -- cut by build/prepare-sboat-hull.mjs (see build/kriss-hull.mjs), and put
// together by krissShip.js. Built here: her three diesels in her bilge, her
// mine rails and the six mines on them, which go over her stern one by one as
// she lays them.
//
// Local frame, as everywhere else: +Z is the bow, +Y is up, y = 0 is the
// waterline.
import * as THREE from '../../../vendor/three.module.js';
import * as D from './sboatHull.data.js';
import { krissShip } from './krissShip.js';
import { box, cyl, sphere, tubeZ } from './shipkit.js';

const SHIP = krissShip({
  id: 'sboat', data: D,
  paints: { steel: 0x8b9095, steelDark: 0x50555a, gun: 0x8b9095, gunDark: 0x3a4046, mine: 0x2b2f33 },
  // Wood, all of her: the only plate aboard is the Kalottenbrücke's.
  armour: { citadel: [-8, 6], deck: 1.2, foot: -0.8, inset: 0.2, barbette: 0 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const sboatSurfaceY = SHIP.surfaceY;
export const sboatParts = SHIP.parts;

// ----------------------------------------------------------------- mines --

// Where the mines stand on her rails, in the order they go over the stern:
// the aftmost pair first, port and starboard turn about -- abaft the reload
// torpedoes the model lays on her deck. The class data's `rails` say where
// each rail ends at the transom.
const MINE_X = 1.82;
const MINE_Z = [-16.0, -13.6, -11.2];
const MINE_R = 0.42;
const RAIL_Z = [-8.4, -17.3];

/**
 * Her deck under the rails: her quarterdeck is flat across, so taken on her
 * centreline, and forward of her transom's rounding where the model's deck
 * ends short of it.
 */
function deckY(z) {
  for (let zz = z; zz < z + 3; zz += 0.1) {
    const y = deckAt(zz, 0);
    if (y > -5) return y;
  }
  return 1.6;
}

function mineRails(g, M) {
  for (const sgn of [-1, 1]) {
    for (const off of [-0.2, 0.2]) {
      const [z0, z1] = RAIL_Z;
      const n = 10;
      for (let i = 0; i < n; i++) {
        const za = z0 + ((z1 - z0) * i) / n;
        const zb = z0 + ((z1 - z0) * (i + 1)) / n;
        const zc = (za + zb) / 2;
        box(g, M.steelDark, 0.07, 0.09, Math.abs(zb - za) + 0.02, sgn * MINE_X + off, deckY(zc) + 0.05, zc);
      }
    }
    // The ramp over the transom the mines roll down.
    const r = box(g, M.steelDark, 0.5, 0.05, 0.7, sgn * MINE_X, deckY(-17.2) - 0.1, -17.35);
    r.rotation.x = -0.45;
  }
}

/** One mine on its sinker, with its horns, standing on a rail. */
function mine(M, x, z) {
  const m = new THREE.Group();
  m.position.set(x, deckY(z) + 0.1, z);
  m.userData.dynamic = true;
  box(m, M.steelDark, 0.62, 0.34, 0.62, 0, 0.17, 0);        // the sinker
  sphere(m, M.mine, MINE_R, 0, 0.34 + MINE_R, 0, 14);
  for (const [hx, hy, hz] of [[0, 1, 0], [0.7, 0.7, 0], [-0.7, 0.7, 0], [0, 0.7, 0.7], [0, 0.7, -0.7]]) {
    const h = cyl(m, M.gunDark, 0.035, 0.05, 0.16, hx * (MINE_R + 0.05), 0.34 + MINE_R + hy * (MINE_R + 0.05), hz * (MINE_R + 0.05), 6);
    h.lookAt(new THREE.Vector3(hx * 2, 0.34 + MINE_R + hy * 2, hz * 2));
    h.rotateX(Math.PI / 2);
  }
  return m;
}

// ------------------------------------------------------------- engines --

/**
 * Her three Daimler-Benz MB 501s, low in the bilge amidships: twenty-cylinder
 * diesels lying fore and aft, one on each shaft. A motor boat has no double
 * bottom to stand them on, so they sit right down in her, and they are what
 * a hole amidships opens on to.
 */
function engines(g, M) {
  const inside = new THREE.Group();
  inside.userData.inside = true;
  for (const x of [-0.75, 0, 0.75]) {
    box(inside, M.steelDark, 0.46, 0.30, 3.2, x, -0.82, -0.4);              // the sump
    tubeZ(inside, M.gunDark, 0.21, 3.0, x, -0.68, -0.4, 16);                // the crankcase
    for (const z of [-1.9, 1.1]) tubeZ(inside, M.steel, 0.27, 0.14, x, -0.68, z, 16);  // flywheel, gearbox
    for (let i = 0; i < 5; i++) box(inside, M.steel, 0.36, 0.22, 0.48, x, -0.38, -1.6 + i * 0.6);  // the heads
  }
  g.add(inside);
}

export function buildSboat() {
  let rack = null;
  const built = SHIP.build((g, ctx) => {
    engines(g, ctx.M);
    mineRails(g, ctx.M);
    rack = [];
    for (const z of MINE_Z) {
      for (const sgn of [1, -1]) {
        const m = mine(ctx.M, sgn * MINE_X, z);
        g.add(m);
        rack.push(m);
      }
    }
  });
  built.group.userData.mineRack = rack;
  // The mines still on her rails, in the order they go over the stern.
  built.mineRack = rack;
  return built;
}
