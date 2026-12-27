// Steel Currents: Naval Battles. This model was made for the game and is the game's own.
//
// A landing craft put together from what build/prepare-landing-craft.mjs cuts of
// her: her hull and all that is fast on it, her ramp on its hinge and the two
// wires it is lowered on, and her guns where she has any. The Higgins boat
// (higgins.js) and the Landing Craft Mechanized (lcm.js) are each one of these.
//
// Local frame, as everywhere else: +Z is the bow, +Y is up. She is laid with her
// waterline a metre up, where the sea meets every hull in the game (FLOAT_Y in
// breakers.js).

import * as THREE from '../../../vendor/three.module.js';
import { arm } from './mounts.js';
import { mergeStatic, mergeMoving } from './merge.js';
import { bySection } from './interior.js';
import { dressShip, finish } from './textures.js';
import { satsumaMaps } from './satsumaLook.js';
import { SHIP_CLASSES } from '../../../shared/ships.js';
import { decodeSlices, heldWhileBuilding, decodePiece, surfaceOf } from './sculpt.js';

/** Where the sea meets her, in her own frame. */
export const LIFT = 1.0;

// ------------------------------------------------------------ her paint --

/** Her look: the Satsuma's plating at full strength, in her own colours. */
const LOOK = { look: 'satsuma', weathered: true, lift: false };

let mats = null;
/**
 * Her materials: her paint a colour a point, drawn from both sides (her
 * plates are thin).
 */
export function craftMaterials() {
  if (mats) return mats;
  // Her plating in the Satsuma's look at full strength (satsumaLook.js).
  const SL = LOOK.look === 'satsuma' ? satsumaMaps({ weathered: LOOK.weathered }) : null;
  const plate = SL && SL.steel;
  mats = {
    hull: new THREE.MeshPhongMaterial({
      vertexColors: true, specular: 0x3a4148, shininess: 30, side: THREE.DoubleSide,
      ...(plate ? { map: plate, specularMap: plate } : {}),
    }),
    gun: new THREE.MeshPhongMaterial({
      vertexColors: true, specular: 0x30363c, shininess: 30, side: THREE.DoubleSide,
    }),
    cable: new THREE.MeshLambertMaterial({ color: 0x2a2d30 }),
  };
  // Her paint is her own: dressShip leaves a painted material alone.
  for (const m of Object.values(mats)) m.userData.painted = true;
  finish(mats.hull);
  return mats;
}

/**
 * One craft. `D` is what was cut of her; `wire` where her ramp's wires run: across at her bow's head and at
 * their eyes on the ramp, how far short of its lip those are, and how thick; `fall` and `wind` how long the
 * ramp takes down and up again.
 */
export function landingCraft({ id, data: D, wire, fall = 1.4, wind = 4.0 }) {
  const CLS = SHIP_CLASSES[id], LOA = CLS.hull.length, BEAM = CLS.hull.beam, HALF = LOA / 2;


  // ------------------------------------------------------------- her lines --

  const surface = surfaceOf(D.surface);
  /** Height of her surface at (x, z), or -99 off her. */
  const surfaceY = surface.surfaceY;

  const L = D.lines;
  const clampI = (v, n) => Math.max(0, Math.min(n - 1.0001, v));
  const lerp = (arr, f) => {
    const i = Math.floor(f);
    const u = f - i;
    return arr[i] * (1 - u) + arr[Math.min(arr.length - 1, i + 1)] * u;
  };
  const alongZ = (z) => clampI((z - L.z0) / L.dz, L.nz);
  /** Her half-breadth at a station (t = -1 transom, +1 bow) and a height. */
  function shellAt(t, y) {
    const f = alongZ(t * HALF);
    const g = clampI((y - L.y0) / L.dy, L.ny);
    const i = Math.floor(f);
    const j = Math.floor(g);
    const u = f - i;
    const v = g - j;
    const at = (a, b) => L.half[Math.min(L.nz - 1, a) * L.ny + Math.min(L.ny - 1, b)];
    return (at(i, j) * (1 - u) + at(i + 1, j) * u) * (1 - v)
      + (at(i, j + 1) * (1 - u) + at(i + 1, j + 1) * u) * v;
  }
  /** Her keel, and the top of her sides, at station t. */
  const keelAt = (t) => lerp(L.keel, alongZ(t * HALF));
  const gunwaleAt = (t) => lerp(L.deck, alongZ(t * HALF));

  const slices = heldWhileBuilding(() => decodeSlices(D.hull));
  function hull(g) {
    const m = craftMaterials();
    for (const geo of slices()) g.add(new THREE.Mesh(geo, m.hull));
  }

  const pieces = new Map();
  function piece(key, b64) {
    if (!pieces.has(key)) pieces.set(key, decodePiece(b64));
    return pieces.get(key);
  }

  // ---------------------------------------------------------------- guns ----

  /** A Browning on its yoke in its gun cockpit. */
  function browning(g, spec, P, name) {
    const m = new THREE.Group();
    m.position.set(P.seat.x, P.seat.y, P.seat.z);
    m.rotation.y = P.seat.rest;
    m.userData.rest = P.seat.rest;
    m.userData.dynamic = true;
    m.userData.mounting = true;
    m.userData.trainRate = CLS.gun.traverse;
    m.userData.name = name;
    m.add(new THREE.Mesh(piece(`house${spec.id}`, P.house), craftMaterials().gun));
    const cradle = new THREE.Group();
    cradle.position.set(...P.trunnion);
    cradle.add(new THREE.Mesh(piece(`gun${spec.id}`, P.guns), craftMaterials().gun));
    m.add(cradle);
    arm(m, cradle, P.muzzles);
    g.add(m);
    return m;
  }

  function guns(g) {
    const turrets = CLS.turrets.map((t) => browning(g, t, D.guns[t.id], t.name));
    g.userData.turrets = turrets;
    g.userData.secMounts = [];
    g.userData.aaMounts = [];
    g.userData.torpMounts = [];
    return turrets;
  }

  // ---------------------------------------------------------------- ramp ----

  const R = D.ramp;
  /** How long it takes to fall, and to be wound back up on its cables. */
  const RAMP_FALL = fall, RAMP_WIND = wind;
  /** Where each cable is made fast, either side: on her bow frames, and on the ramp a hand short of its lip. */
  const { head: CABLE_X, eye: EYE_X, back: EYE_IN, girth: WIRE = 0.012 } = wire;

  /**
   * Her ramp, hinged across the foot of her bow. It is modelled down; up, it is turned about the hinge by `raise`, until it
   * lies along the forward edge of her bow frames.
   */
  function ramp(g) {
    const hinge = new THREE.Group();
    hinge.position.set(...R.hinge);
    hinge.userData.dynamic = true;
    hinge.add(new THREE.Mesh(piece('ramp', R.piece), craftMaterials().hull));
    hinge.rotation.x = R.raise;
    g.add(hinge);
    // Her two cables, from the heads of her bow frames to the lip of the ramp:
    // a unit cylinder each, stretched between the two ends as the ramp moves.
    const cables = [-1, 1].map((s) => {
      const c = new THREE.Mesh(new THREE.CylinderGeometry(WIRE, WIRE, 1, 5), craftMaterials().cable);
      c.userData.dynamic = true;
      c.userData.side = s;
      g.add(c);
      return c;
    });
    return { hinge, cables };
  }

  const _a = new THREE.Vector3();
  const _b = new THREE.Vector3();
  const _up = new THREE.Vector3(0, 1, 0);
  /** Lay the ramp to how far down it is, 0 up and 1 on the sand, and its cables to it. */
  function layRamp(r, f) {
    r.hinge.rotation.x = R.raise * (1 - f);
    // The lip, where the cables are shackled: out along the ramp from its hinge.
    const a = -R.droop - R.raise * (1 - f);       // how far above level the ramp now stands
    const ly = R.hinge[1] + Math.sin(a) * (R.reach - EYE_IN);
    const lz = R.hinge[2] + Math.cos(a) * (R.reach - EYE_IN);
    for (const c of r.cables) {
      const x = c.userData.side * CABLE_X;
      _a.set(x, R.head[1], R.head[0]);
      _b.set(c.userData.side * EYE_X, ly, lz);
      const len = _a.distanceTo(_b);
      c.visible = len > 0.08;
      if (!c.visible) continue;
      c.position.copy(_a).add(_b).multiplyScalar(0.5);
      c.scale.set(1, len, 1);
      c.quaternion.setFromUnitVectors(_up, _b.sub(_a).normalize());
    }
  }

  // ---------------------------------------------------------------- build ----

  function build() {
    const g = new THREE.Group();
    hull(g);
    // Her lines, for the sea to keep out of her: at her own sides from her keel
    // to her gunwale, her well included -- it is dry inside her.
    //
    // The sea's plan of a hull reads her breadth from two metres under the
    // waterline up (hullPlan in breakers.js), which on a ship is all hull and
    // on her is mostly the sea under her keel: so below her waterline she is
    // read at her breadth just under it, which is the outline the sea meets.
    g.userData.lines = {
      loa: LOA,
      shellAt: (t, y) => shellAt(t, Math.max(y, LIFT - 0.25)),
      keelY: keelAt, sheer: gunwaleAt, zAt: (t) => t * HALF,
    };
    // Welded a buffer per compartment, so a compartment shot out of her can
    // have its plating taken off and a shell can cut a hole in it.
    mergeStatic(g, bySection(LOA));
    const turrets = guns(g);
    const r = ramp(g);
    mergeMoving(g);
    g.userData.classId = id;
    g.userData.brand = D.brand;
    // Her paint is the shade it is meant to be: she is not lifted as a dark ship is (ships.js).
    g.userData.paintMean = 1;
    // The ramp, laid by the wire's `rp`: falling forward under its own weight
    // when she lets it go, wound back up on its cables when she comes off.
    let f = 0;
    layRamp(r, 0);
    g.userData.ramp = (down, dt) => {
      const want = down ? 1 : 0;
      const was = f;
      const rate = dt / (down ? RAMP_FALL : RAMP_WIND);
      f = want > f ? Math.min(want, f + rate * (0.4 + 1.6 * f)) : Math.max(want, f - rate);
      if (f !== was) layRamp(r, f);
      return f;
    };
    g.userData.rampNode = r.hinge;
    // Her waterline is drawn LIFT up, where the battle's sea meets her; the
    // shipyard floats a hull at y = 0 and lets her down by this much.
    g.userData.floatDown = LIFT;
    dressShip(g);
    return {
      group: g, turrets, length: LOA, beam: BEAM, deckY: surfaceY(0, 0),
      secMounts: [], aaMounts: [], torpMounts: [],
    };
  }

  return { build, surfaceY, shellAt, keelAt, gunwaleAt, LOA, BEAM };
}
