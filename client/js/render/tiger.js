// HMS Tiger, drawn from the owner's models of her.
//
// Two hundred and fourteen metres of the last of Fisher's "splendid cats":
// eight 13.5-inch in four twin turrets -- A and B forward, Q abaft her
// third funnel, X aft -- twelve 6-inch in a battery
// in her side, two 3-inch high-angle guns and four submerged 21-inch tubes,
// on a hull that made twenty-nine knots. She fought at the Dogger Bank and at
// Jutland with Beatty's battlecruisers.
//
// Her hull, her bridge and conning tower, her funnels, her masts and her
// boats are the owner's model of her (see tigerHull.js and
// build/prepare-tiger-hull.mjs). What is built here is everything that moves
// or fires:
//
//   * her four turrets, the owner's 13.5-inch twin on its barbette, its
//     barrels on a cradle that elevates;
//   * her twelve 6-inch, each in its port in her side: its barrel swings in a
//     ball in her plating, training and laying as the gun is aimed;
//   * her two 3-inch, the owner's model of the gun on its pedestal;
//   * her four submerged 21-inch tubes, two a side, forward and aft;
//   * her four screws, which turn, and her rudder;
//
// and, inside her, her armour and her interior, fitted to her own lines.
//
// Local frame, as everywhere else: +Z is the bow, +Y is up, starboard is -X,
// y = 0 is the waterline.

import * as THREE from '../../../vendor/three.module.js';
import { arm } from './mounts.js';
import { mergeStatic, mergeMoving } from './merge.js';
import { dressShip } from './textures.js';
import { buildInterior, bySection } from './interior.js';
import { SHIP_CLASSES } from '../../../shared/ships.js';
import { lightMounts } from '../../../shared/sim.js';
import { box, cyl, strip, sheet } from './shipkit.js';
import { fitTubes } from './tubes.js';
import { bowTube } from './rnguns.js';
import {
  buildTigerHull, tigerSurfaceY, tigerSeatY, MOUNT_SEATS, SCULPT_LINES, tigerMaterials, gunPiece,
} from './tigerHull.js';
import { TIGER_SCREWS } from './tigerHull.data.js';

const CLS = SHIP_CLASSES.tiger;
export const LOA = CLS.hull.length;      // 214.6 m
export const BEAM = CLS.hull.beam;       // 27.6 m
export const DRAFT = CLS.hull.draft;     // 9.9 m

const P = {
  armour: 0x4a5158,
  steel: 0x6f757b,
  steelDark: 0x5a6168,
  gunDark: 0x2c3035,
  brass: 0x8a7340,
  // Her barbettes, in her own grey.
  grey: 0x6c737a,
};

const MATS = {};
function mat(color) {
  if (!MATS[color]) MATS[color] = new THREE.MeshLambertMaterial({ color });
  return MATS[color];
}
const M = new Proxy({}, { get: (_, k) => mat(P[k]) });

// ------------------------------------------------------------- her lines --
//
// Off the model, a metre at a time along her (see the build script): her
// keel, the deck over her insides, and how far out her side is at every half
// metre of height. They are what her interior is fitted under and what the
// fleet's checks feel her plating over.

const L = SCULPT_LINES;
const along = (z) => Math.max(0, Math.min(L.nz - 1.0001, (z - L.z0) / L.dz));
const lerp = (arr, f) => {
  const i = Math.floor(f);
  const u = f - i;
  return arr[i] * (1 - u) + arr[Math.min(arr.length - 1, i + 1)] * u;
};
/** Her station at fraction t of her length, bow +1, as a z. */
export const zAt = (t) => (t * LOA) / 2;
/** The bottom of her keel at station t. */
export function keelY(t) {
  const f = along(zAt(t));
  const i = Math.floor(f);
  // Beyond her ends there is no keel; the nearest station that has one.
  const a = L.keel[i] > 50 ? L.keel[Math.min(L.nz - 1, i + 1)] : L.keel[i];
  const b = L.keel[Math.min(L.nz - 1, i + 1)] > 50 ? a : L.keel[Math.min(L.nz - 1, i + 1)];
  const u = f - i;
  return a * (1 - u) + b * u;
}
/**
 * The deck over her insides at station t: the lowest deck anywhere across
 * her there with open air over it.
 */
export function deckOver(t) {
  return lerp(L.deck, along(zAt(t)));
}
/** How far out from her centreline her side is, at station t and height y. */
export function shellAt(t, y) {
  const f = along(zAt(t));
  const g = Math.max(0, Math.min(L.ny - 1.0001, (y - L.y0) / L.dy));
  const i = Math.floor(f);
  const j = Math.floor(g);
  const u = f - i;
  const v = g - j;
  const at = (a, b) => L.half[Math.min(L.nz - 1, a) * L.ny + Math.min(L.ny - 1, b)];
  return (at(i, j) * (1 - u) + at(i + 1, j) * u) * (1 - v)
    + (at(i, j + 1) * (1 - u) + at(i + 1, j + 1) * u) * v;
}
/** Her lines, for the interior and the tests. */
export const LINES = { loa: LOA, sheer: deckOver, keelY, shellAt, zAt };
/** How far her inner bottom stands over her keel, which her insides stand on. */
const INNER_BOTTOM = 0.15;
/** Where her deck is at (0, z): her own surface on the centreline. */
export const deckAt = (z) => tigerSurfaceY(0, z);

// ---------------------------------------------------------------- guns ----

/**
 * A mounting off the owner's model of it (see gunPiece): what trains stands
 * at `y`, faces `rest`, and carries its barrels on a cradle about their
 * trunnions.
 */
function sculpted(g, kind, x, y, z, rest, trainRate, name) {
  const piece = gunPiece(kind);
  const m = new THREE.Group();
  m.position.set(x, y, z);
  m.rotation.y = rest;
  m.userData.rest = 0;
  m.userData.dynamic = true;
  m.userData.mounting = true;
  m.userData.trainRate = trainRate;
  if (name) m.userData.name = name;
  // Drawn from both sides: a shield is a sheet seen from behind as often as
  // in front.
  m.add(new THREE.Mesh(piece.house, tigerMaterials().sheet));
  const cradle = new THREE.Group();
  cradle.position.set(...piece.trunnion);
  cradle.rotation.x = -piece.pitch;
  if (piece.guns) cradle.add(new THREE.Mesh(piece.guns, tigerMaterials().sheet));
  m.add(cradle);
  arm(m, cradle, piece.muzzles);
  g.add(m);
  return m;
}

/**
 * The seat the build measured for a mounting of hers, by where it is: of
 * `list` (MOUNT_SEATS.turrets, .casemates or .aa), the one at (x, z).
 */
function seatOf(list, spec, what) {
  let best = null, bd = Infinity;
  for (const s of list) {
    const d = Math.hypot(s.x - spec.x, s.z - spec.z);
    if (d < bd) { bd = d; best = s; }
  }
  if (!best || bd > 0.6) throw new Error(`the tiger has a ${what} at ${spec.x}, ${spec.z} her model does not`);
  return best;
}

const stowed = (m) => (m.rest === undefined ? m.angle : m.rest);

function mainBattery(g, cls = CLS) {
  const turrets = cls.turrets.map((t) => {
    const s = seatOf(MOUNT_SEATS.turrets, t, 'turret');
    return sculpted(g, 'main', s.x, s.seat, s.z, t.angle, cls.gun.traverse, t.name);
  });
  g.userData.turrets = turrets;
  return turrets;
}

/**
 * Her barbettes: the armoured trunk each turret turns on, standing up out of
 * her deck to its gunhouse. The build cut the model's turrets off at her
 * deck and seated each a metre over it; this is the metre between.
 */
function barbettes(g) {
  for (const s of MOUNT_SEATS.turrets) {
    const foot = s.deck - 0.4;
    cyl(g, M.grey, s.r, s.r, s.seat - foot, s.x, (s.seat + foot) / 2, s.z, 48);
    // And the ring the gunhouse turns on, a hand proud of it.
    cyl(g, M.steelDark, s.r + 0.08, s.r + 0.08, 0.12, s.x, s.seat - 0.06, s.z, 48);
  }
}

function mountings(g, cls = CLS) {
  // Her 6-inch, each in its port: the gun's ball sits in her side, and the
  // barrel trains and lays through the port as the simulation aims it.
  const sec = cls.secondary.mounts.map((spec) => {
    const s = seatOf(MOUNT_SEATS.casemates, spec, '6-inch casemate');
    const piece = gunPiece('cas');
    return sculpted(g, 'cas', s.x, s.y - piece.trunnion[1], s.z, stowed(spec), cls.secondary.traverse);
  });
  // The light battery, laid by the scene: each carries its own arc and stops
  // off her datasheet (see ShipView.layMounts).
  const aa = [];
  const lights = lightMounts(cls);
  for (const gun of cls.aa.guns) {
    for (const spec of gun.mounts) {
      const s = seatOf(MOUNT_SEATS.aa, spec, `${gun.caliber} mm`);
      const a = sculpted(g, gun.piece, s.x, s.y, s.z, stowed(spec), 0.9);
      a.userData.sector = { angle: spec.angle, arc: spec.arc, stow: stowed(spec) };
      a.userData.stops = gun.elev || null;
      // And how high its barrels have to be to clear her, bearing by bearing.
      a.userData.lift = spec.lift || null;
      aa.push(a);
    }
  }
  if (aa.length !== lights.length) throw new Error('the tiger built a light battery her datasheet does not list');
  // Her submerged tubes, and the doors they fire through. Built into her:
  // each stays on its own line whatever gyro angle its fish is set to.
  const torp = cls.torpedoes.mounts.map((spec) => {
    const t = bowTube(g, M, spec.x, spec.my, spec.z, spec.angle, tubeLength(spec) - 1.5);
    t.userData.rest = 0;
    t.userData.laid = false;
    return t;
  });
  g.userData.secMounts = sec;
  g.userData.aaMounts = aa;
  g.userData.torpMounts = torp;
  return { sec, aa, torp };
}

/**
 * How far from its breech a submerged tube runs before it reaches her side:
 * along its own bearing, to where her plating is at the height of the tube.
 */
function tubeLength(m) {
  const dx = Math.sin(m.angle), dz = Math.cos(m.angle);
  for (let s = 0.5; s < 40; s += 0.05) {
    const x = m.x + dx * s, z = m.z + dz * s;
    if (Math.abs(x) >= shellAt((2 * z) / LOA, m.my) - 0.05 || Math.abs(z) > LOA / 2) return s;
  }
  return 6;
}

// ------------------------------------------------------------ her armour --

/**
 * Her armour, as structure inside the ship: none of it to be seen while her
 * plating is whole, all of it when a shell has opened her up.
 *
 *   the belt          nine inches over her machinery and magazines, from her
 *                     forward barbette to her after one, from her main deck
 *                     down under her waterline
 *   the armour deck   at the top of it
 *   the bulkheads     that close it at both ends
 *   the barbettes     of her turrets, down to the armour deck
 */
const CITADEL = [-92, 84];
const ARMOUR_DECK = 2.0;
const BELT_FOOT = -2.9;
const BARBETTE_R = 4.3;

function armour(g, cls = CLS) {
  const inside = (o) => { o.userData.inside = true; return o; };
  const at = (z, y, in_) => Math.max(0.4, shellAt((2 * z) / LOA, y) - in_);
  const N = 96;
  const [z0, z1] = CITADEL;
  const belt = strip();
  for (let i = 0; i < N; i++) {
    const za = z0 + ((z1 - z0) * i) / N;
    const zb = z0 + ((z1 - z0) * (i + 1)) / N;
    for (const sgn of [-1, 1]) {
      belt.quad([sgn * at(za, ARMOUR_DECK, 0.6), ARMOUR_DECK, za], [sgn * at(za, BELT_FOOT, 0.6), BELT_FOOT, za],
        [sgn * at(zb, BELT_FOOT, 0.6), BELT_FOOT, zb], [sgn * at(zb, ARMOUR_DECK, 0.6), ARMOUR_DECK, zb],
        [-sgn, 0, 0]);
    }
  }
  inside(belt.mesh(g, M.armour));
  for (const up of [true, false]) {
    inside(sheet(g, M.armour, z0, z1, (z) => at(z, ARMOUR_DECK, 0.6), () => ARMOUR_DECK + (up ? 0.1 : -0.1), 72, up));
  }
  for (const z of [z0, z1]) {
    const bh = strip();
    const ys = [];
    for (let y = BELT_FOOT; y < ARMOUR_DECK; y += 1.0) ys.push(y);
    ys.push(ARMOUR_DECK);
    for (let i = 0; i < ys.length - 1; i++) {
      const wa = at(z, ys[i], 0.9), wb = at(z, ys[i + 1], 0.9);
      for (const face of [1, -1]) {
        bh.quad([-wa, ys[i], z], [wa, ys[i], z], [wb, ys[i + 1], z], [-wb, ys[i + 1], z], [0, 0, face]);
      }
    }
    inside(bh.mesh(g, M.armour));
  }
  for (const t of cls.turrets) {
    const top = tigerSeatY(t.x, t.z, 2) - 0.3;
    inside(cyl(g, M.armour, BARBETTE_R, BARBETTE_R, top - ARMOUR_DECK, t.x, (top + ARMOUR_DECK) / 2, t.z, 32));
  }
}

// ------------------------------------------------------- screws, rudder --

// Her four screws, on the ends of her shafts (see prepare-tiger-hull.mjs):
// her wing shafts come out of her well forward, carried on A-brackets.
function screws(g) {
  for (const s of TIGER_SCREWS) {
    if (s.wing) {
      // Its shaft, run forward into her from the hub, and the A-bracket
      // that carries it a little forward of the screw.
      const shaft = cyl(g, M.steelDark, 0.28, 0.28, 14.0, s.x, s.y + 0.5, s.z + 7.0, 12);
      shaft.rotation.x = Math.PI / 2 - 0.07;
      for (const lean of [-0.45, 0.45]) {
        const strut = box(g, M.steel, 0.25, 2.6, 0.6, s.x + Math.sin(lean) * 0.9 * Math.sign(s.x), s.y + 1.3, s.z + 2.0);
        strut.rotation.z = lean;
      }
    }
    const hub = new THREE.Group();
    hub.position.set(s.x, s.y, s.z);
    hub.userData.dynamic = true;
    hub.userData.screw = { hand: Math.sign(s.x) };
    cyl(hub, M.brass, 0.5, 0.38, 1.0, 0, 0, 0, 14).rotation.x = Math.PI / 2;
    cyl(hub, M.brass, 0.38, 0.1, 0.7, 0, 0, -0.8, 12).rotation.x = Math.PI / 2;
    for (let i = 0; i < 3; i++) {
      const a = (i / 3) * Math.PI * 2;
      const bl = box(hub, M.brass, s.r * 0.55, 0.12, s.r * 1.3,
        Math.sin(a) * s.r * 0.5, Math.cos(a) * s.r * 0.5, 0);
      bl.rotation.z = a;
      bl.rotation.x = 0.4 * Math.sign(s.x);
    }
    g.add(hub);
  }
}

/**
 * Her rudder: one balanced rudder on her centreline abaft her inner screws,
 * where her keel rises to her stern, on a stock that goes up into her.
 */
function rudder(g) {
  const z0 = -105.2, z1 = -101.8, foot = -9.4, head = -6.2;
  box(g, M.steelDark, 0.5, head - foot, z1 - z0, 0, (head + foot) / 2, (z0 + z1) / 2);
  cyl(g, M.steelDark, 0.3, 0.3, 5.0, 0, head + 2.4, z1 - 1.0, 10);
}

// ---------------------------------------------------------------- build ----

const staticOf = (cls) => [
  ['hullModel', buildTigerHull],
  ['barbettes', barbettes],
  ['armour', (g) => armour(g, cls)],
  ['screws', screws],
  ['rudder', rudder],
];

/** The Tiger, armed off her datasheet. */
export function buildTiger() {
  const cls = CLS;
  const g = new THREE.Group();
  for (const [, build] of staticOf(cls)) build(g);
  // Her insides stand on her inner bottom, a hand's breadth over her keel
  // plate.
  buildInterior(g, { loa: LOA, shellAt, keelY: (t) => keelY(t) + INNER_BOTTOM, sheer: deckOver, zAt });
  mergeStatic(g, bySection(LOA));
  const turrets = mainBattery(g, cls);
  mountings(g, cls);
  // And inside every part of her that moves, after her batteries are on her.
  mergeMoving(g);
  g.userData.classId = 'tiger';
  // Her tubes fire on the simulation's clock.
  g.userData.step = fitTubes(g, g.userData.torpMounts, cls.torpedoes);
  dressShip(g);
  return {
    group: g, turrets, length: LOA, beam: BEAM, deckY: deckOver(0),
    secMounts: g.userData.secMounts || [],
    aaMounts: g.userData.aaMounts || [],
    torpMounts: g.userData.torpMounts || [],
  };
}

/** Every piece of her and where it sits, for the tests. */
export function tigerParts() {
  const cls = CLS;
  const parts = [];
  const builders = [...staticOf(cls), ['mainBattery', (g) => mainBattery(g, cls)], ['mountings', (g) => mountings(g, cls)]];
  for (const [name, build] of builders) {
    const g = new THREE.Group();
    build(g);
    g.updateMatrixWorld(true);
    g.traverse((o) => {
      if (!o.isMesh || !o.geometry) return;
      let moving = false;
      for (let n = o; n; n = n.parent) if (n.userData && n.userData.dynamic) { moving = true; break; }
      o.geometry.computeBoundingBox();
      const lb = o.geometry.boundingBox;
      const bb = lb.clone().applyMatrix4(o.matrixWorld);
      parts.push({
        from: name,
        min: [bb.min.x, bb.min.y, bb.min.z],
        max: [bb.max.x, bb.max.y, bb.max.z],
        size: [lb.max.x - lb.min.x, lb.max.y - lb.min.y, lb.max.z - lb.min.z],
        moving,
      });
    });
  }
  return parts;
}
