// DONOTREDO: the Surcouf is remade (Dec 2026 remake pass): her own model in the
// Satsuma's colours and look, the model's game traces and strays taken off,
// and checked (no holes, no misshapes, nothing extra; every mounting trains
// about its own seat). Leave her model and this file as they are.
//
// FS Surcouf, drawn from the owner's model of her.
//
// The croiseur sous-marin: a hundred and ten metres of submarine, a
// twin turret of eight-inch guns forward of her tower and a hangar abaft it
// with a Besson MB.411 in it. Her hull, casing, tower, hangar, turret and
// machine guns are the model -- "French Submarine Cruiser Surcouf" by
// martyn169 (https://skfb.ly/osU9D), under Creative Commons Attribution 4.0
// -- cut by build/prepare-surcouf-hull.mjs (see build/kriss-hull.mjs): her
// turret trains on its own ring and its barrels lay, her two 13.2 mm twins
// train on the hangar roof. Her bow tubes' doors are krissShip's.
//
// Only what the model does not draw is built here: the derrick on her after
// casing and the Besson on her trolley abaft it, which it picks up and puts
// in the water.
//
// Everything is metres and y = 0 is the surfaced waterline.

import * as THREE from '../../../vendor/three.module.js';
import * as D from './surcoufHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';
import { SHIP_CLASSES } from '../../../shared/ships.js';
import { box, cyl } from './shipkit.js';
import { besson } from './planekit.js';

const CLS = SHIP_CLASSES.surcouf;

// The Satsuma's colours (satsumaLook.js), as her hull is painted in.
const P = {
  light: 0x6b6d73,         // topsides, tower, turret
  hull: 0x6b6d73,          // her sides down to the boot topping
  hullDark: 0x474e56,      // the pressure hull, seen only in a cutaway
  boot: 0x17181b,          // the boot topping at the surfaced waterline
  antifoul: 0x5c3427,      // red oxide, which is what she actually wore
  plank: 0x736c66,         // the casing decking: salt-bleached wood
  plankDark: 0x736b5d,     // the gratings and the king plank
  deckSteel: 0x4d535a,
  steel: 0x6b6d73,
  steelDark: 0x4e5055,
  bright: 0x9ea6ae,
  gun: 0x6b6d73,
  gunDark: 0x4e5055,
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
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  // Her pressure hull, the only part of her that is watertight: everything
  // outside it free-flooding casing and tanks.
  armour: { citadel: [-34, 30], deck: 0.8, foot: -4.6, inset: 0.8, barbette: 0 },
  // Her keel is a bar under her round pressure hull: her insides start over
  // the hull, not the bar.
  floor: 1.2,
  // Her turret and her machine guns are her model's own (prepare-surcouf-hull.mjs);
  // only her derrick and her Besson are drawn here.
  own: { after },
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
  // On the battle's own clock, from the moment the order was given (`given`):
  // see the game's deckClock.
  g.userData.simClock = true;
  g.userData.launch = (t, _r, _d, _k, _n, _ld, _sd, given) => {
    deck.launchAt = Number.isFinite(given) ? given : t;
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

// ------------------------------------------------- the derrick, fitted --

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
