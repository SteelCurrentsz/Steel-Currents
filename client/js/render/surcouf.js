// FS Surcouf, drawn from the owner's model of her.
//
// The croiseur sous-marin: a hundred and ten metres of submarine, a
// pressure-tight twin turret of eight-inch guns forward of her tower, a
// hangar abaft it with a Besson MB.411 in it, and tubes for fourteen
// torpedoes. Her hull, her casing, her tower and her hangar are the model --
// "French Submarine Cruiser Surcouf" by martyn169 (https://skfb.ly/osU9D),
// under Creative Commons Attribution 4.0 -- cut by
// build/prepare-surcouf-hull.mjs (see build/kriss-hull.mjs), and put together
// by krissShip.js with her armour and her insides.
//
// The model draws her turret as one with her tower, and nothing that works,
// so what works is built here and stood on her:
//
//   the turret    two 203 mm in the Modele 1929 mounting, against the face of
//                 her bridge where the model's own was, training and laying;
//   the light guns  the twin 37 mm on the after end of her hangar and the two
//                 twin 13.2 mm Hotchkiss on its roof;
//   the tubes     four 55 cm in the bow inside the pressure hull, and abaft
//                 the tower two trainable external mounts on the casing, each
//                 a 55 cm tube with a pair of 40 cm alongside;
//   the derrick   on her after casing, and the Besson on her trolley abaft
//                 it, which it picks up and puts in the water.
//
// Everything is metres and y = 0 is the surfaced waterline.

import * as THREE from '../../../vendor/three.module.js';
import * as D from './surcoufHull.data.js';
import { krissShip } from './krissShip.js';
import { SHIP_CLASSES } from '../../../shared/ships.js';
import { box, cyl, tubeZ, loftRings } from './shipkit.js';
import { arm } from './mounts.js';
import { besson } from './planekit.js';

const CLS = SHIP_CLASSES.surcouf;

const P = {
  light: 0x939aa2,         // topsides, tower, turret
  hull: 0x6b727a,          // her sides down to the boot topping
  hullDark: 0x474e56,      // the pressure hull, seen only in a cutaway
  boot: 0x16181c,          // the boot topping at the surfaced waterline
  antifoul: 0x7d3128,      // red oxide, which is what she actually wore
  plank: 0x8b8272,         // the casing decking: salt-bleached wood
  plankDark: 0x736b5d,     // the gratings and the king plank
  deckSteel: 0x4d535a,
  steel: 0x848c94,
  steelDark: 0x4f565e,
  bright: 0x9ea6ae,
  gun: 0x7a828a,
  gunDark: 0x3a4046,
  canvas: 0x7b7b70,
  glass: 0x222e38,
  cave: 0x0d1015,
  brass: 0x8a7340,
  mark: 0xd6dade,
  // The tricolour on her after bridge rail, which is how you tell her from a
  // grey submarine at a distance in every photograph there is of her.
  flagBlue: 0x24417c,
  flagWhite: 0xd8dce0,
  flagRed: 0xa8302c,
};

const MATS = {};
function mat(color) {
  if (!MATS[color]) MATS[color] = new THREE.MeshLambertMaterial({ color });
  return MATS[color];
}
const M = new Proxy({}, { get: (_, k) => mat(P[k]) });

const SHIP = krissShip({
  id: 'surcouf', data: D,
  paints: { steel: P.steel, steelDark: P.steelDark, gun: P.gun, gunDark: P.gunDark },
  // Her pressure hull, the only part of her that is watertight: everything
  // outside it free-flooding casing and tanks.
  armour: { citadel: [-34, 30], deck: 0.8, foot: -4.6, inset: 0.8, barbette: 0 },
  // Her keel is a bar under her round pressure hull: her insides start over
  // the hull, not the bar.
  floor: 1.2,
  own: { turrets: (g) => mainTurret(g, casingY(CLS.turrets[0].z) + 0.62), mountings, after },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const surcoufSurfaceY = SHIP.surfaceY;
export const surcoufParts = SHIP.parts;
export const DRAFT = CLS.hull.draft;

/** Her casing deck, on her centreline, which is what everything aft stands on. */
export function casingY(z) { return deckAt(z, 0); }

/** Where the face of her bridge is, that the model's turret stood against. */
export const BRIDGE_FACE_Z = 4.4;

const A = new THREE.Vector3();
const B = new THREE.Vector3();
const UP = new THREE.Vector3(0, 1, 0);
function wire(g, m, a, b, r = 0.024, seg = 5) {
  A.set(a[0], a[1], a[2]);
  B.set(b[0], b[1], b[2]);
  const len = A.distanceTo(B);
  if (len < 1e-4) return null;
  const o = cyl(g, m, r, r, len, (a[0] + b[0]) / 2, (a[1] + b[1]) / 2,
    (a[2] + b[2]) / 2, seg);
  o.quaternion.setFromUnitVectors(UP, B.sub(A).normalize());
  return o;
}

// ------------------------------------------------------------ the turret --

/**
 * Two 203 mm/50 Mle 1924 in the Modele 1929 mounting, forward of the tower.
 *
 * A cruiser's guns on a submarine, in a mounting built to be shut and dived
 * with: watertight all round, the two guns two metres sixty apart on one
 * cradle because they are not separately sleeved, muzzle tampions that are
 * worked from inside, and the five-metre rangefinder let into the back of the
 * roof lying fore-and-aft rather than athwartships -- because athwartships it
 * would be two arms sticking out into the water at eighteen knots.
 *
 * Minus five to plus thirty, and ninety degrees of train either side. Two and
 * a half minutes from the order to surface to the first round.
 */
function mainTurret(g, ringY) {
  const Z = CLS.turrets[0].z;
  const t = new THREE.Group();
  // On the roller path, not on the deck. Everything below this turns with
  // nothing: see turretWell.
  t.position.set(0, ringY, Z);
  t.userData.dynamic = true;

  // The turntable, and the skirt that hangs off it over the barbette.
  //
  // A gunhouse is longer fore and aft than the ring it turns on, so it
  // overhangs the barbette at both ends, and the overhang is plated down to
  // within a hand's breadth of the roller path. Without that plating there is
  // a finger of daylight all round the foot of the turret, which is exactly
  // what she had: a gunhouse balanced on a drum with air under its ends.
  loftRings(t, M.light, [
    [2.24, 2.78, -0.60, -0.50],
    [2.28, 2.82, -0.60, -0.16],
    [2.26, 2.80, -0.60, 0.06],
  ], { n: 24, px: 0.66, pz: 0.70, cap: false, floor: true });

  // The gunhouse. Rounded everywhere, because it has to be pushed through the
  // water at eighteen knots and then dived: a cruiser's slab-sided turret
  // would be a sea anchor and a pressure trap both.
  loftRings(t, M.light, [
    [2.20, 2.74, -0.60, 0.00],
    [2.34, 2.90, -0.55, 0.40],
    [2.32, 2.88, -0.50, 1.60],
    [2.18, 2.74, -0.46, 2.32],
    [1.96, 2.48, -0.44, 2.60],
  ], { n: 24, px: 0.66, pz: 0.70 });
  // The face: a flat plate the guns come through, sloped back a little. A
  // mounting that is round all over has nowhere for the guns to come out of,
  // and what you get is two barrels growing out of a pebble.
  const face = box(t, M.light, 3.60, 2.30, 0.28, 0, 1.30, 2.26);
  face.rotation.x = -0.10;
  box(t, M.steel, 3.72, 0.16, 0.34, 0, 2.46, 2.16);
  box(t, M.steel, 0.20, 2.30, 0.36, 1.78, 1.30, 2.20);
  box(t, M.steel, 0.20, 2.30, 0.36, -1.78, 1.30, 2.20);

  // The five-metre rangefinder, lying fore-and-aft in the roof with a hood at
  // each end: the thing that lets her shoot at twelve thousand metres instead
  // of at what a periscope can see.
  box(t, M.steel, 0.62, 0.40, 4.90, 0, 2.76, -1.10);
  for (const dz of [1.70, -3.90]) {
    const hood = cyl(t, M.gunDark, 0.26, 0.26, 0.34, 0, 2.76, dz, 12);
    hood.rotation.x = Math.PI / 2;
  }
  // The trainer's and layer's sighting hoods either side of the face.
  for (const sgn of [-1, 1]) {
    loftRings(t, M.steel, [
      [0.34, 0.40, 0.70, 2.10],
      [0.36, 0.42, 0.70, 2.46],
      [0.26, 0.32, 0.70, 2.62],
    ], { n: 12, px: 0.6, pz: 0.6 });
    box(t, M.glass, 0.12, 0.14, 0.34, sgn * 1.62, 2.34, 1.00);
  }
  // The access hatch in the roof and the ready-use lockers on the quarters.
  cyl(t, M.steelDark, 0.44, 0.44, 0.10, 0.90, 2.70, -2.40, 14);
  for (const sgn of [-1, 1]) box(t, M.steel, 0.30, 0.52, 0.80, sgn * 1.92, 0.60, -2.70);

  // The cradle, which elevates. Both guns on it, because they are not
  // separately sleeved: she lays them together or not at all.
  //
  // Fifty calibres of gun: ten metres and a sixth of bore. About three of that
  // is breech and slide behind the trunnions, so seven and a half stands out
  // ahead of them -- which is `reach` on her datasheet, and which is measured
  // off this and not guessed. She is a long, thin, unmistakable barrel, and
  // the reason she looks wrong on a submarine is that she is not out of scale:
  // the submarine is.
  const cradle = new THREE.Group();
  cradle.position.set(0, 1.22, 0.10);
  t.add(cradle);
  const muzzles = [];
  for (const x of [-1.30, 1.30]) {
    // The trunnion block, the slide, and the recoil cylinders over the barrel.
    box(cradle, M.gunDark, 0.72, 0.72, 1.60, x, 0, -0.50);
    cyl(cradle, M.steel, 0.30, 0.34, 1.20, x, 0.05, 0.62, 12).rotation.x = Math.PI / 2;
    for (const dy of [0.30, -0.26]) {
      tubeZ(cradle, M.gunDark, 0.085, 1.50, x, dy, 0.80, 8);
    }
    tubeZ(cradle, M.gun, 0.155, 5.00, x, 0.02, 3.10, 14);
    tubeZ(cradle, M.gun, 0.125, 1.90, x, 0.02, 6.55, 14);
    // The muzzle and its tampion, which is worked from inside the turret and
    // is what lets her dive with the guns loaded.
    cyl(cradle, M.gunDark, 0.145, 0.145, 0.34, x, 0.02, 7.38, 14)
      .rotation.x = Math.PI / 2;
    cyl(cradle, M.steelDark, 0.11, 0.11, 0.08, x, 0.02, 7.56, 12)
      .rotation.x = Math.PI / 2;
    muzzles.push([x, 0.02, 7.56]);
    // The blast bag where the gun comes through the face, which is what keeps
    // the sea out of a gunhouse that has to be dived with.
    cyl(cradle, M.canvas, 0.50, 0.36, 0.90, x, 0.02, 2.30, 12)
      .rotation.x = Math.PI / 2;
  }
  arm(t, cradle, muzzles);
  g.add(t);
  return [t];
}

// ------------------------------------------------------------- the derrick --

function derrick(g) {
  const cz = -25.6;
  const cb = casingY(cz);
  const piv = cb + 0.92;
  // The heel and the king post it tops against.
  cyl(g, M.steelDark, 0.34, 0.42, 0.90, 0, cb + 0.45, cz, 12);
  cyl(g, M.steel, 0.20, 0.24, 3.40, 0, cb + 2.60, cz - 0.55, 10);
  // The two stays that hold the king post up, from its head down to the
  // casing on either quarter. They are wires and they lie along the line
  // between their ends, which is the only way a stay ever looks right.
  for (const sgn of [-1, 1]) {
    wire(g, M.gunDark, [0, cb + 4.15, cz - 0.55],
      [sgn * 2.00, casingY(cz - 4.2) + 0.10, cz - 4.2], 0.032);
  }

  // The boom, in a group of its own because it works: topped on its heel and
  // trained round on the king post. Stowed it lies aft over the aeroplane,
  // which is where a derrick is left when there is one on deck to lift.
  const boom = new THREE.Group();
  boom.position.set(0, piv, cz);
  boom.rotation.set(DERRICK.LEAN_STOW, DERRICK.SW_STOW, 0);
  boom.userData.dynamic = true;
  g.add(boom);
  cyl(boom, M.steel, 0.15, 0.21, DERRICK.L, 0, DERRICK.L / 2, 0, 10);
  // The head fitting and the sheave the runner reeves through.
  cyl(boom, M.gunDark, 0.10, 0.10, 0.34, 0, DERRICK.L + 0.08, 0, 8);
  cyl(boom, M.gunDark, 0.14, 0.14, 0.07, 0, DERRICK.L - 0.12, 0, 10)
    .rotation.z = Math.PI / 2;

  // The fall: the runner, the block and the hook. In the ship's frame and not
  // the boom's, because a fall hangs straight down whatever the boom is doing,
  // and its length is what the winch is paying out.
  const fall = new THREE.Group();
  fall.userData.dynamic = true;
  g.add(fall);
  // Thick enough to be a wire rather than a rumour: a runner drawn at its real
  // diameter is under a pixel wide at any distance you would look at the boat
  // from, and an aeroplane hanging on nothing looks like an aeroplane flying.
  const w2 = cyl(fall, M.gunDark, 0.050, 0.050, 1.0, 0, -0.5, 0, 6);
  const block = box(fall, M.steelDark, 0.26, 0.42, 0.20, 0, -1.14, 0);
  const hook = new THREE.Mesh(new THREE.TorusGeometry(0.19, 0.045, 6, 12), M.steelDark);
  hook.position.set(0, -1.46, 0);
  hook.rotation.y = Math.PI / 2;
  fall.add(hook);

  return { boom, fall, wire: w2, block, hook, piv, cz };
}

/**
 * The Besson on her trolley, abaft the hangar with her wings spread.
 *
 * She is on deck rather than in the tube because a submarine with her
 * aeroplane struck below looks exactly like a submarine, and because this is
 * the state every photograph and every model of the Surcouf is in: the whole
 * point of her, sitting on the casing where it can be seen.
 *
 * The trolley and the aeroplane are separate groups and both of them move: the
 * trolley runs forward along the rails to under the derrick, and the aeroplane
 * comes off it on the hook. Welded to the casing, as she was, the whole
 * evolution can only be a squadron appearing in the sky while the model of her
 * sits bolted to the deck.
 */
function deckPlane(g) {
  const z = -33.2;
  const deck = casingY(z);
  const cradle = new THREE.Group();
  cradle.position.set(0, deck, z);
  cradle.userData.dynamic = true;
  g.add(cradle);
  // The trolley: a frame on four flanged wheels running on the rails.
  box(cradle, M.steelDark, 2.10, 0.22, 3.60, 0, 0.22, 0);
  for (const sx of [-0.82, 0.82]) {
    for (const sz of [-1.40, 1.40]) {
      cyl(cradle, M.gunDark, 0.19, 0.19, 0.12, sx, 0.11, sz, 10)
        .rotation.z = Math.PI / 2;
    }
  }
  // The chocks her float sits in.
  for (const sz of [-1.10, 1.10]) box(cradle, M.plankDark, 1.10, 0.30, 0.40, 0, 0.48, sz);

  // And the aeroplane, in a group of her own in the ship's frame so she can be
  // taken off the chocks and put in the sea. She is built with the float keel
  // near zero, so the group sits on top of them.
  const plane = new THREE.Group();
  plane.position.set(0, deck + 0.52, z);
  plane.rotation.y = Math.PI;
  plane.userData.dynamic = true;
  g.add(plane);
  const p = besson(plane, 0, 0, 0.10, 0, { spin: true });
  return { cradle, plane, prop: p.userData.prop, stowZ: z, deckY: deck + 0.52 };
}

// ------------------------------------------------------------ the derrick --

/**
 * The derrick, and the evolution it works.
 *
 * She is the only thing afloat in this fleet that does not fly her aeroplane
 * off a deck or off a catapult. The Besson is wheeled forward along the rails
 * until she is under the boom, hooked on, hoisted off her trolley, swung out
 * over the port side, lowered into the sea, slipped, and then she takes off
 * from the water like any other float plane. Four minutes alongside a depot
 * ship. Twenty at sea -- and for the whole of that the boat is on the surface
 * with a hole open in her, which is the reason the whole arrangement was a bad
 * idea and the reason she is interesting.
 *
 * The numbers are fractions of `run`, which is her own launch time, so the
 * moment she unsticks is the moment the simulation puts her flight on the plot
 * however long that is set to.
 */
const DERRICK = {
  L: 8.40,             // the boom
  HANG: 2.35,          // and how far under the hook she rides
  LEAN_STOW: 0.30,     // topped up over her trolley
  LEAN_HOOK: 0.42,     // lowered a little to plumb her
  LEAN_OUT: 1.08,      // and right down to swing her over the side
  SW_STOW: Math.PI,    // trained aft
  SW_OUT: 4.53,        // and round on to the port beam
  WATER: 0.10,         // where her float sits when she is in the sea
  TRAVEL: 0.12,        // wheeled forward to under the boom
  HOIST: 0.26,         // hooked on and lifted off her chocks
  SWING: 0.52,         // swung out over the side
  LOWER: 0.70,         // and lowered into the water
  SLIP: 0.76,          // the hook comes off and the boom goes home
  RUN: 1.00,           // and she runs and unsticks
};

/** Where the boom head is, for a given topping angle and swing. */
function boomHead(lean, sw, piv, cz) {
  return [
    Math.sin(sw) * Math.sin(lean) * DERRICK.L,
    piv + Math.cos(lean) * DERRICK.L,
    cz + Math.cos(sw) * Math.sin(lean) * DERRICK.L,
  ];
}

const ease = (u) => { const c = Math.min(1, Math.max(0, u)); return c * c * (3 - 2 * c); };
const span = (u, a, b) => Math.min(1, Math.max(0, (u - a) / (b - a)));
const mix = (a, b, k) => a + (b - a) * k;

/**
 * Work the derrick.
 *
 * Everything is positioned in the ship's own frame from the clock, rather than
 * parented to the boom: a fall hangs straight down whatever the boom is doing,
 * and a boom that is both topped and trained is two rotations that a parented
 * hook would have to undo again.
 */
function stepDerrick(deck, t) {
  const D = DERRICK;
  const u = deck.launchAt === null ? -1 : (t - deck.launchAt) / deck.run;
  const piv = deck.piv;
  const cz = deck.cz;

  // Where the boom is, and where her trolley is under it.
  let lean = D.LEAN_STOW;
  let sw = D.SW_STOW;
  let cradleZ = deck.stowZ;
  if (u >= 0 && u < D.TRAVEL) {
    const k = ease(span(u, 0, D.TRAVEL));
    lean = mix(D.LEAN_STOW, D.LEAN_HOOK, k);
    cradleZ = mix(deck.stowZ, deck.hookZ, k);
  } else if (u >= D.TRAVEL) {
    cradleZ = deck.hookZ;
    if (u < D.HOIST) lean = D.LEAN_HOOK;
    else if (u < D.SWING) {
      const k = ease(span(u, D.HOIST, D.SWING));
      lean = mix(D.LEAN_HOOK, D.LEAN_OUT, k);
      sw = mix(D.SW_STOW, D.SW_OUT, k);
    } else if (u < D.SLIP) { lean = D.LEAN_OUT; sw = D.SW_OUT; }
    else {
      // The hook is off her and the boom is coming home.
      const k = ease(span(u, D.SLIP, 1));
      lean = mix(D.LEAN_OUT, D.LEAN_STOW, k);
      sw = mix(D.SW_OUT, D.SW_STOW, k);
      cradleZ = mix(deck.hookZ, deck.stowZ, k);
    }
  }
  deck.boom.rotation.set(lean, sw, 0);
  deck.cradle.position.z = cradleZ;

  const head = boomHead(lean, sw, piv, cz);
  deck.fall.position.set(head[0], head[1], head[2]);

  // Where she is, and how much fall there is between her and the hook.
  const out = boomHead(D.LEAN_OUT, D.SW_OUT, piv, cz);
  let px = 0;
  let py = deck.deckY;
  let pz = cradleZ;
  let pry = Math.PI;
  let pitch = 0;
  let fallLen = 1.20;
  let turning = 0;
  if (u < 0 || u < D.TRAVEL) {
    // On her chocks with the hook hanging over her.
    fallLen = Math.max(0.6, head[1] - deck.deckY - 1.20);
  } else if (u < D.HOIST) {
    // Hooked on and coming up off the trolley.
    const k = ease(span(u, D.TRAVEL, D.HOIST));
    py = mix(deck.deckY, head[1] - D.HANG, k);
    fallLen = head[1] - py - 0.62;
    pry = mix(Math.PI, deck.runHeading + Math.PI * 2, k * 0.35);
    turning = 6;
  } else if (u < D.SWING) {
    // Swung out over the side, turning on the fall as she goes.
    const k = ease(span(u, D.HOIST, D.SWING));
    px = head[0]; pz = head[2]; py = head[1] - D.HANG;
    fallLen = D.HANG - 0.62;
    pry = mix(Math.PI, deck.runHeading + Math.PI * 2, 0.35 + k * 0.65);
    turning = 8;
  } else if (u < D.LOWER) {
    // Lowered away into the sea.
    const k = ease(span(u, D.SWING, D.LOWER));
    px = out[0]; pz = out[2];
    py = mix(out[1] - D.HANG, D.WATER, k);
    fallLen = out[1] - py - 0.62;
    pry = deck.runHeading;
    turning = 10 + 20 * k;
  } else if (u < D.SLIP) {
    // In the water on her own bottom, the hook coming off her.
    px = out[0]; pz = out[2]; py = D.WATER;
    fallLen = mix(out[1] - D.WATER - 0.62, 1.6, ease(span(u, D.LOWER, D.SLIP)));
    pry = deck.runHeading;
    turning = 34;
  } else {
    // The run: she opens up, the float unsticks and she climbs away. Squared
    // rather than eased, because an aeroplane on the step is accelerating the
    // whole way and the last second of the run is the fast one.
    const k = span(u, D.SLIP, 1);
    const a = k * k;
    px = mix(out[0], deck.end[0], a);
    pz = mix(out[2], deck.end[2], a);
    py = mix(D.WATER, deck.end[1], Math.max(0, (k - 0.55) / 0.45) ** 2);
    pry = deck.runHeading;
    pitch = -0.30 * Math.max(0, (k - 0.55) / 0.45);
    fallLen = mix(1.6, 1.20, k);
    turning = 40;
  }

  deck.wire.scale.y = Math.max(0.05, fallLen);
  deck.wire.position.y = -fallLen / 2;
  deck.block.position.y = -fallLen - 0.14;
  deck.hook.position.y = -fallLen - 0.46;

  if (u >= 1) {
    // Away. Latched here and not only on the frame the run ends, because a
    // frame can step clean over it -- see the catapult, which learned this the
    // hard way.
    if (!deck.gone) {
      deck.model.position.set(deck.end[0], deck.end[1], deck.end[2]);
      deck.model.rotation.set(-0.30, deck.runHeading, 0);
      deck.model.updateMatrixWorld(true);
      deck.endMatrix = deck.model.matrixWorld.clone();
      deck.gone = true;
    }
    deck.airborne = true;
    deck.model.visible = false;
    return;
  }
  deck.model.visible = true;
  deck.model.position.set(px, py, pz);
  deck.model.rotation.set(pitch, pry, 0);
  if (deck.prop) deck.prop.rotation.z += turning * 0.05;
}

/**
 * Wire her derrick up: what a launch is, and what comes after one.
 *
 * Same contract the catapult ships work to, so the scene does not have to know
 * that this one puts her aeroplane in the water instead of throwing it off a
 * girder: it says when the order was given and she plays the rest herself.
 */
function fitDerrick(g, parts) {
  const piv = parts.piv;
  const cz = parts.cz;
  const deck = {
    ...parts,
    live: null, launchAt: null, airborne: false, gone: false,
    flightId: 0, pending: [], endMatrix: null,
    piv, cz,
    hookZ: boomHead(DERRICK.LEAN_HOOK, DERRICK.SW_STOW, piv, cz)[2],
    rig: DERRICK,
  };
  // Two names for the aeroplane on purpose. The scene hands the model about by
  // `deckPlane`, and the approach spins the airscrew through `deck.plane.prop`
  // -- which is the shape the catapult ships publish. `model` is the group this
  // evolution positions.
  deck.model = deck.plane;
  deck.plane = { group: deck.model, prop: deck.prop };
  g.userData.deck = deck;
  g.userData.deckPlane = deck.model;
  g.userData.landingSpot = [0, deck.deckY, deck.stowZ];
  g.userData.step = (t) => stepDerrick(deck, t);
  g.userData.launch = (t) => {
    deck.launchAt = t;
    deck.airborne = false;
    deck.gone = false;
    deck.endMatrix = null;
    deck.model.visible = true;
  };
  // Craned aboard again and bolted down on her trolley. There is nowhere else
  // for her to go: a submarine's hangar takes her in pieces and that is a
  // day's work alongside, not something done between strikes.
  g.userData.recover = () => {
    deck.launchAt = null;
    deck.airborne = false;
    deck.gone = false;
    deck.endMatrix = null;
    deck.model.visible = true;
    stepDerrick(deck, 0);
  };
  g.userData.stow = g.userData.recover;
  return deck;
}

// --------------------------------------------------------- the light guns --

/**
 * The mountings themselves: a pedestal cap, a cradle and the barrels.
 *
 * Nothing structural goes in here. Everything below `arm` is inside a group
 * that trains, and whatever is put in it trains too.
 */
function flak(g) {
  const out = [];
  for (const gun of CLS.aa.guns) {
    const heavy = gun.caliber >= 30;
    for (const m of gun.mounts) {
      const node = new THREE.Group();
      node.position.set(m.x, gunSeat(m, heavy), m.z);
      node.userData.dynamic = true;
      // The training mass, the shield and the shoulder rests.
      cyl(node, M.gun, heavy ? 0.46 : 0.32, heavy ? 0.46 : 0.32, 0.16, 0, 0.08, 0, 14);
      box(node, M.gun, heavy ? 0.76 : 0.50, 0.38, heavy ? 0.86 : 0.56, 0, 0.36, 0);
      if (heavy) box(node, M.steel, 1.05, 0.60, 0.09, 0, 0.64, 0.46);
      // The layer's and trainer's seats, out on their brackets either side.
      for (const sgn of [-1, 1]) {
        cyl(node, M.steelDark, heavy ? 0.16 : 0.13, heavy ? 0.16 : 0.13, 0.05,
          sgn * (heavy ? 0.52 : 0.38), 0.40, -0.22, 10);
        cyl(node, M.gunDark, 0.035, 0.035, 0.30,
          sgn * (heavy ? 0.52 : 0.38), 0.24, -0.22, 6);
      }
      const cradle = new THREE.Group();
      cradle.position.set(0, 0.56, 0);
      cradle.rotation.x = -0.30;
      node.add(cradle);
      // The trunnion the cradle swings on, drawn across the mounting.
      cyl(node, M.gunDark, 0.07, 0.07, heavy ? 0.94 : 0.66, 0, 0.56, 0, 10)
        .rotation.z = Math.PI / 2;
      const muzzles = [];
      const barrels = m.guns || 1;
      for (let i = 0; i < barrels; i++) {
        const x = (i - (barrels - 1) / 2) * (heavy ? 0.36 : 0.24);
        tubeZ(cradle, M.gunDark, heavy ? 0.058 : 0.034,
          heavy ? 2.20 : 1.34, x, 0, heavy ? 1.10 : 0.67, 8);
        // The flash hider on a 37 mm and the cooling jacket on a Hotchkiss.
        if (heavy) cyl(cradle, M.gunDark, 0.09, 0.07, 0.26, x, 0, 2.28, 8)
          .rotation.x = Math.PI / 2;
        else cyl(cradle, M.steel, 0.058, 0.058, 0.60, x, 0, 0.60, 8)
          .rotation.x = Math.PI / 2;
        // The magazine standing up out of the breech, which is what a Hotchkiss
        // and a 37 mm Mle 1925 both feed from.
        box(cradle, M.gunDark, 0.10, heavy ? 0.36 : 0.30, 0.13, x, heavy ? 0.26 : 0.22, 0.08);
        // The spent-case chute under it.
        box(cradle, M.steelDark, 0.12, 0.16, 0.22, x, -0.16, 0.02);
        muzzles.push([x, 0, heavy ? 2.34 : 1.36]);
      }
      // The breech block and the recoil cylinder behind the barrels.
      box(cradle, M.gun, heavy ? 0.50 : 0.34, 0.26, 0.42, 0, 0.02, -0.26);
      arm(node, cradle, muzzles);
      g.add(node);
      out.push(node);
    }
  }
  return out;
}

// -------------------------------------------------------------- the tubes --

/**
 * Her tubes: four in the bow, and two trainable triples in the casing aft.
 *
 * The bow four are inside the pressure hull and show as nothing but their
 * caps. The two aft are external mounts standing on the casing -- a 55 cm
 * tube with a 40 cm either side of it, on a ring that trains -- and they are
 * the reason she can put a torpedo on a bearing without putting the boat on
 * one. Nothing else afloat in 1940 can do it.
 */
function tubes(g) {
  const mounts = [];
  // Shaped the way the boat's dive step wants to read them: the bow doors and
  // the stern doors kept apart, each one with the hand it swings on, because
  // opening a cap is a rotation about the hinge and the hinge is on the
  // outboard side of the tube.
  const caps = { bow: [], stern: [] };
  for (const m of CLS.torpedoes.mounts) {
    const node = new THREE.Group();
    node.position.set(m.x, m.my - 0.30, m.z);
    node.userData.dynamic = true;
    if (Math.abs(m.z) > 30) {
      // In the bow: four doors in the stem, hinged outboard so each swings
      // clear of its own tube mouth, and the dark of the tube behind it.
      for (let i = 0; i < 4; i++) {
        const side = i % 2 ? 1 : -1;
        const x = side * 0.66;
        const y = i < 2 ? 0.60 : -0.58;
        cyl(node, M.cave, 0.28, 0.28, 0.44, x, y, 0.76, 12).rotation.x = Math.PI / 2;
        const hinge = new THREE.Group();
        hinge.position.set(x + side * 0.32, y, 1.02);
        hinge.userData.dynamic = true;
        const leaf = cyl(hinge, M.steelDark, 0.32, 0.32, 0.12, -side * 0.32, 0, 0, 12);
        leaf.rotation.x = Math.PI / 2;
        box(hinge, M.steel, 0.09, 0.12, 0.12, -side * 0.05, 0, 0.05);
        node.add(hinge);
        caps.bow.push({ node: hinge, hand: side });
      }
      // The muzzles this mount fires from, the four doors in her stem, so
      // each fish leaves its own tube and not the middle of her.
      arm(node, node, [[-0.66, 0.60, 1.02], [0.66, 0.60, 1.02], [-0.66, -0.58, 1.02], [0.66, -0.58, 1.02]]);
    } else {
      // A trainable external triple: the 55 cm on the centreline of the mount
      // with a 40 cm either side, all three on a ring that turns.
      cyl(node, M.steelDark, 0.90, 0.98, 0.42, 0, -0.10, 0, 16);
      const ring = new THREE.Group();
      ring.position.set(0, 0.28, 0);
      node.add(ring);
      // The cradle the three tubes are slung in.
      box(ring, M.steel, 2.10, 0.28, 3.20, 0, -0.22, -0.30);
      const bores = [];
      for (const [x, r] of [[0, 0.325], [-0.72, 0.245], [0.72, 0.245]]) {
        tubeZ(ring, M.steelDark, r, 6.00, x, 0, -0.20, 14);
        // The bow cap on the end of each, and the dark inside it.
        cyl(ring, M.gunDark, r * 1.10, r * 1.10, 0.16, x, 0, 2.78, 14)
          .rotation.x = Math.PI / 2;
        cyl(ring, M.cave, r * 0.82, r * 0.82, 0.10, x, 0, 2.84, 12)
          .rotation.x = Math.PI / 2;
        // The strongback along the top of the tube, which is what a deck
        // mounting has instead of a hull round it.
        box(ring, M.steel, r * 0.6, 0.10, 5.20, x, r + 0.06, -0.20);
        bores.push([x, 0, 2.90]);
      }
      // The training gear and the sight the torpedo officer lays it with.
      box(ring, M.steelDark, 0.42, 0.44, 0.52, 0.92, 0.18, -2.50);
      cyl(ring, M.gunDark, 0.06, 0.06, 0.50, 0.92, 0.62, -2.50, 6);
      arm(node, ring, bores);
    }
    g.add(node);
    mounts.push(node);
  }
  return { mounts, caps };
}

// ----------------------------------------------------------------- build --

/** The deck a light gun's pedestal stands on, and the pedestal's height. */
function gunSeat(m, heavy) {
  return SHIP.seatY(m.x, m.z, 0.5) + (heavy ? 0.42 : 0.32);
}

/** The pedestals: structure, and not part of what trains. */
function pedestals(g) {
  for (const gun of CLS.aa.guns) {
    const heavy = gun.caliber >= 30;
    for (const m of gun.mounts) {
      const y0 = SHIP.seatY(m.x, m.z, 0.5);
      const h = heavy ? 0.42 : 0.32;
      cyl(g, M.steelDark, heavy ? 0.34 : 0.24, heavy ? 0.44 : 0.32, h, m.x, y0 + h / 2, m.z, 12);
    }
  }
}

/**
 * The face of her bridge where the model's fairing was cut away for the
 * turret: plated across, as the after face of a gunhouse's well is.
 */
function bridgeFace(g) {
  const z = BRIDGE_FACE_Z;
  const y0 = casingY(z + 1) + 0.02;
  box(g, M.light, 4.7, 3.7, 0.12, 0, y0 + 1.85, z);
}

function mountings(g) {
  pedestals(g);
  bridgeFace(g);
  const aa = flak(g);
  const { mounts: torp, caps } = tubes(g);
  return { sec: [], aa, torp, caps };
}

/** Her derrick and her Besson, and the evolution that puts the one over the side with the other. */
function after(g) {
  const crane = derrick(g);
  const air = deckPlane(g);
  const Pl = CLS.planes;
  const bearing = (Pl.runBearing || 0) * (Pl.runSide ?? 1);
  fitDerrick(g, {
    ...crane, ...air,
    run: Pl.deckRun,
    runHeading: bearing,
    end: [Math.sin(bearing) * Pl.runOut, Pl.runHeight, Math.cos(bearing) * Pl.runOut],
  });
  g.userData.step(0);
}

export function buildSurcouf() {
  const built = SHIP.build();
  // Her trolley and her Besson on it, which the scene finds by these names.
  built.deckPlane = built.group.userData.deckPlane;
  return built;
}
