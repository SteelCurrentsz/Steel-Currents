// Guided missiles in flight: the BGM-109 Tomahawk, the RGM-84 Harpoon, the
// Standards an Aegis ship puts up (SM-2MR, SM-2ER, SM-3), the RUM-139 ASROC,
// the Sovremenny's P-270 Moskit and 9M38 Uragan, and the Slava's P-1000
// Vulcan, S-300F and OSA-M.
//
// A missile is drawn at its own size, which is small -- a Tomahawk is six and
// a quarter metres long and half a metre across -- and does what launch.js
// says it is doing: stands on its booster's flame and leaves a thick white
// column behind it while that burns; hangs in the air with nothing coming out
// of it at all when it has been thrown out of its tube and not yet lit; drops
// its burnt booster; brings its wings out; and after that leaves what its
// engine leaves, which for a turbine is nothing.
//
// One small group of meshes a missile, built from lathed profiles and plates,
// and the smoke in a pool of its own (trails.js). Metres throughout; the
// missile points down +Z.

import * as THREE from '../../../vendor/three.module.js';
import { CODE_MISSILE } from '../../../shared/sim.js';
import { burning, launchOfKind, dropOfKind } from '../../../shared/launch.js';
import { SmokeTrails } from './trails.js';

const MAT = {
  tomahawk: new THREE.MeshLambertMaterial({ color: 0xb9bdc2 }),
  harpoon: new THREE.MeshLambertMaterial({ color: 0xd9dbdc }),
  standard: new THREE.MeshLambertMaterial({ color: 0xeceeef }),
  asroc: new THREE.MeshLambertMaterial({ color: 0x9da39a }),
  moskit: new THREE.MeshLambertMaterial({ color: 0xa7ada3 }),
  uragan: new THREE.MeshLambertMaterial({ color: 0xc9cdc4 }),
  vulcan: new THREE.MeshLambertMaterial({ color: 0x9fa69b }),
  fort: new THREE.MeshLambertMaterial({ color: 0xd6d9d2 }),
  osa: new THREE.MeshLambertMaterial({ color: 0xc3c8bd }),
  nose: new THREE.MeshLambertMaterial({ color: 0x3a3d40 }),
  band: new THREE.MeshLambertMaterial({ color: 0xb08a2e }),
  fin: new THREE.MeshLambertMaterial({ color: 0x8e9297 }),
  flame: new THREE.MeshBasicMaterial({
    color: 0xffb35a, transparent: true, opacity: 0.85, depthWrite: false, blending: THREE.AdditiveBlending,
  }),
  core: new THREE.MeshBasicMaterial({
    color: 0xfff1c8, transparent: true, opacity: 0.95, depthWrite: false, blending: THREE.AdditiveBlending,
  }),
};

/** Each missile as built, [length, radius, wing span, wing chord, fin span, where its wings are]. */
export const MISSILE_SHAPES = {
  t: { name: 'Tomahawk', len: 6.25, r: 0.26, span: 2.67, chord: 0.42, fin: 0.42, wingZ: 0.2, body: MAT.tomahawk },
  h: { name: 'Harpoon', len: 4.63, r: 0.17, span: 0.91, chord: 0.5, fin: 0.36, wingZ: 0.1, body: MAT.harpoon },
  // The Standards: long, slim and white, four long low strakes along the
  // body and four tail fins.
  s: { name: 'SM-2MR', len: 4.72, r: 0.17, span: 0.62, chord: 1.6, fin: 0.36, wingZ: -0.2, body: MAT.standard },
  e: { name: 'SM-2ER', len: 6.55, r: 0.17, span: 0.62, chord: 1.6, fin: 0.5, wingZ: 0.4, body: MAT.standard },
  b: { name: 'SM-3', len: 6.55, r: 0.17, span: 0.6, chord: 1.4, fin: 0.5, wingZ: 0.6, body: MAT.standard },
  // ASROC: a rocket motor with a torpedo in front of it, a fat blunt body.
  a: { name: 'ASROC', len: 4.9, r: 0.18, span: 0.7, chord: 0.3, fin: 0.42, wingZ: -0.6, body: MAT.asroc },
  // The Moskit: nearly ten metres of ramjet, fat and long, four short
  // cropped wings well aft and four fins behind them.
  n: { name: 'Moskit', len: 9.75, r: 0.38, span: 2.1, chord: 0.9, fin: 0.5, wingZ: -1.6, body: MAT.moskit },
  // The 9M38 Uragan: long low strakes along its body and four tail fins.
  g: { name: 'Uragan', len: 5.55, r: 0.2, span: 0.86, chord: 1.4, fin: 0.42, wingZ: -0.4, body: MAT.uragan },
  // The P-1000 Vulcan: nearly twelve metres of it, fat, with a pair of
  // swept wings that unfold off the tube and four fins at the tail.
  v: { name: 'Vulcan', len: 11.7, r: 0.44, span: 2.6, chord: 1.3, fin: 0.6, wingZ: -1.2, body: MAT.vulcan },
  // The S-300F: a long slim round with four small fins at its tail.
  f: { name: 'S-300F', len: 7.25, r: 0.26, span: 0.5, chord: 0.5, fin: 0.55, wingZ: -2.9, body: MAT.fort },
  // The OSA-M: short and slim, its four wings well forward.
  m: { name: 'OSA-M', len: 3.16, r: 0.105, span: 0.65, chord: 0.45, fin: 0.3, wingZ: 0.9, body: MAT.osa },
  // The Nimitz's: the Sea Sparrow, slim and white with its wings amidships;
  // the RAM, smaller still, finned at the tail; and the two her aircraft fire
  // at ships -- the Harpoon without its booster, and the Penguin.
  r: { name: 'Sea Sparrow', len: 3.66, r: 0.1, span: 0.8, chord: 0.5, fin: 0.42, wingZ: 0.4, body: MAT.standard },
  x: { name: 'RAM', len: 2.79, r: 0.064, span: 0.3, chord: 0.2, fin: 0.22, wingZ: -1.1, body: MAT.standard },
  q: { name: 'AGM-84', len: 3.84, r: 0.17, span: 0.91, chord: 0.5, fin: 0.36, wingZ: 0.1, body: MAT.harpoon },
  p: { name: 'Penguin', len: 3.0, r: 0.14, span: 1.0, chord: 0.4, fin: 0.3, wingZ: 0.0, body: MAT.harpoon },
  // And what a Hornet's pilot locks on and fires: the Sidewinder, slim with
  // its canards right forward; the AMRAAM, longer, its wings amidships; and
  // the Maverick, short and fat, with long low wings along it.
  w: { name: 'Sidewinder', len: 2.85, r: 0.064, span: 0.64, chord: 0.3, fin: 0.3, wingZ: 1.0, body: MAT.standard },
  u: { name: 'AMRAAM', len: 3.65, r: 0.089, span: 0.53, chord: 0.4, fin: 0.3, wingZ: 0.1, body: MAT.standard },
  k: { name: 'Maverick', len: 2.49, r: 0.15, span: 0.72, chord: 1.0, fin: 0.22, wingZ: -0.3, body: MAT.harpoon },
  // The B-52H's: the AGM-86B air-launched cruise missile, with a W80-1 in
  // its nose. A long, blunt, white body, a pair of swept wings folded out of
  // its belly once it is away, and a tail.
  l: { name: 'AGM-86B ALCM', len: 6.32, r: 0.31, span: 3.66, chord: 0.55, fin: 0.5, wingZ: 0.3, body: MAT.harpoon },
  // The Charles de Gaulle's: her Aster 15, slim and white with long strakes
  // along it; her Mistral, small enough to carry; and her Rafales' and her
  // Caimans' -- the Meteor with its ramjet's intakes amidships, the two
  // MICAs with long low wings, the SCALP-EG flat and wide, the Hammer short
  // with its tail kit, the Exocet with its four cropped wings, and the Sea
  // Venom.
  B: { name: 'Aster 15', len: 4.2, r: 0.09, span: 0.6, chord: 1.4, fin: 0.3, wingZ: -0.4, body: MAT.standard },
  C: { name: 'Mistral', len: 1.86, r: 0.045, span: 0.2, chord: 0.15, fin: 0.14, wingZ: 0.6, body: MAT.standard },
  d: { name: 'Meteor', len: 3.65, r: 0.089, span: 0.4, chord: 0.6, fin: 0.28, wingZ: -0.3, body: MAT.standard },
  i: { name: 'MICA IR', len: 3.1, r: 0.08, span: 0.45, chord: 1.2, fin: 0.26, wingZ: -0.2, body: MAT.standard },
  j: { name: 'MICA EM', len: 3.1, r: 0.08, span: 0.45, chord: 1.2, fin: 0.26, wingZ: -0.2, body: MAT.standard },
  o: { name: 'SCALP-EG', len: 5.1, r: 0.3, span: 2.84, chord: 0.5, fin: 0.4, wingZ: 0.3, body: MAT.tomahawk },
  A: { name: 'AASM Hammer', len: 3.1, r: 0.16, span: 0.7, chord: 0.5, fin: 0.3, wingZ: -0.8, body: MAT.harpoon },
  y: { name: 'Exocet', len: 4.69, r: 0.175, span: 1.1, chord: 0.6, fin: 0.36, wingZ: -0.6, body: MAT.harpoon },
  // The Admiral Kuznetsov's: her Granit, ten metres of it with a ring
  // intake in its nose; her Kinzhal, short and slim off its drum; and her
  // aircraft's -- the R-27s with their butterfly wings, the R-77 with its
  // lattice tail, the R-73 with canards in its nose, the R-60M and the
  // Igla-V, small; the Kh-31s and the Kh-35U, the Kh-29L and the Kh-38, and
  // the Vikhr and the Ataka, thin tubes with flick-out fins.
  Q: { name: 'P-700 Granit', len: 10, r: 0.43, span: 2.6, chord: 1.0, fin: 0.6, wingZ: -2.0, body: MAT.vulcan },
  R: { name: 'Kinzhal', len: 2.9, r: 0.1, span: 0.4, chord: 0.3, fin: 0.3, wingZ: 0.8, body: MAT.osa },
  D: { name: 'R-27ER', len: 4.78, r: 0.13, span: 0.8, chord: 0.5, fin: 0.4, wingZ: 0.6, body: MAT.standard },
  E: { name: 'R-27ET', len: 4.5, r: 0.13, span: 0.8, chord: 0.5, fin: 0.4, wingZ: 0.6, body: MAT.standard },
  F: { name: 'R-73', len: 2.9, r: 0.085, span: 0.51, chord: 0.3, fin: 0.3, wingZ: 1.1, body: MAT.standard },
  G: { name: 'R-77', len: 3.6, r: 0.1, span: 0.4, chord: 0.8, fin: 0.35, wingZ: 0.0, body: MAT.standard },
  H: { name: 'R-60M', len: 2.09, r: 0.06, span: 0.39, chord: 0.2, fin: 0.2, wingZ: 0.7, body: MAT.standard },
  I: { name: 'Igla-V', len: 1.57, r: 0.036, span: 0.15, chord: 0.1, fin: 0.12, wingZ: 0.5, body: MAT.standard },
  J: { name: 'Kh-31A', len: 4.7, r: 0.18, span: 0.9, chord: 0.5, fin: 0.4, wingZ: 0.4, body: MAT.harpoon },
  K: { name: 'Kh-35U', len: 3.85, r: 0.21, span: 1.3, chord: 0.45, fin: 0.4, wingZ: 0.1, body: MAT.harpoon },
  L: { name: 'Kh-31P', len: 4.7, r: 0.18, span: 0.9, chord: 0.5, fin: 0.4, wingZ: 0.4, body: MAT.harpoon },
  M: { name: 'Kh-29L', len: 3.9, r: 0.2, span: 1.1, chord: 0.4, fin: 0.3, wingZ: 1.2, body: MAT.harpoon },
  N: { name: 'Vikhr', len: 2.75, r: 0.065, span: 0.4, chord: 0.15, fin: 0.2, wingZ: -0.9, body: MAT.harpoon },
  O: { name: 'Ataka', len: 1.83, r: 0.065, span: 0.3, chord: 0.12, fin: 0.18, wingZ: -0.6, body: MAT.harpoon },
  P: { name: 'Kh-38', len: 4.2, r: 0.16, span: 1.1, chord: 0.4, fin: 0.36, wingZ: 0.2, body: MAT.harpoon },
  z: { name: 'Sea Venom', len: 2.5, r: 0.1, span: 0.7, chord: 0.3, fin: 0.24, wingZ: -0.2, body: MAT.harpoon },
};
/** A missile code the client has no shape for is drawn as a Harpoon. */
const shapeOf = (k) => (MISSILE_SHAPES[k] ? k : 'h');

function lathe(profile, seg = 14) {
  const geo = new THREE.LatheGeometry(profile.map(([z, r]) => new THREE.Vector2(r, z)), seg);
  geo.rotateX(Math.PI / 2);
  return geo;
}

/** A plate standing off the body at `angle` round it: a wing or a fin. */
function plate(angle, r0, span, chord, z, t = 0.03) {
  const geo = new THREE.BoxGeometry(t, span, chord);
  geo.translate(0, r0 + span / 2, z);
  geo.rotateZ(angle);
  return geo;
}

/**
 * The boosters that come off: [length, radius, its own fins' span], in the
 * tail of the length each shape is given above. What is left is the missile.
 */
const BOOSTERS = {
  t: [0.69, 0.255, 0], h: [0.79, 0.17, 0.32], e: [1.72, 0.265, 0], b: [1.72, 0.265, 0],
  B: [1.6, 0.18, 0.3], v: [1.1, 0.42, 0], Q: [1.1, 0.42, 0],
};

const GEO = new Map();
function geometryOf(k) {
  k = shapeOf(k);
  if (GEO.has(k)) return GEO.get(k);
  const S = MISSILE_SHAPES[k];
  const L = S.len, R = S.r;
  const B = BOOSTERS[k];
  // Where the missile itself ends: at its booster's fore end, if it has one.
  const aft = -L / 2 + (B ? B[0] : 0);
  const body = lathe([
    [aft, 0], [aft, R * 0.82], [aft + 0.12, R], [L / 2 - R * 3.2, R], [L / 2 - R * 1.6, R * 0.82],
    [L / 2 - R * 0.5, R * 0.42], [L / 2, 0],
  ]);
  const nose = lathe([[L / 2 - R * 1.65, 0], [L / 2 - R * 1.65, R * 0.84], [L / 2 - R * 0.5, R * 0.43], [L / 2, 0]]);
  const band = lathe([[L / 2 - R * 4.2, 0], [L / 2 - R * 4.2, R * 1.02], [L / 2 - R * 3.6, R * 1.02], [L / 2 - R * 3.6, 0]]);
  // Its wings: a Tomahawk's pair, out flat either side; a Harpoon's four,
  // cruciform. Its tail fins: four, in an X.
  const swing = k === 't' || k === 'l' || k === 'o';
  const wings = swing
    ? [plate(Math.PI / 2, R * 0.6, S.span / 2, S.chord, 0, 0.04), plate(-Math.PI / 2, R * 0.6, S.span / 2, S.chord, 0, 0.04)]
    : [0, 1, 2, 3].map((i) => plate(Math.PI / 4 + (i * Math.PI) / 2, R * 0.8, S.span / 2 - R, S.chord, S.wingZ));
  const fins = [0, 1, 2, 3].map((i) => plate(Math.PI / 4 + (i * Math.PI) / 2, R * 0.7, S.fin, 0.34, aft + 0.3));
  let booster = null;
  if (B) {
    const [bl, br, bf] = B;
    booster = {
      body: lathe([[-L / 2, 0], [-L / 2, br * 0.7], [-L / 2 + 0.08, br], [aft - 0.1, br], [aft + 0.02, R * 0.98], [aft + 0.02, 0]]),
      fins: bf ? [0, 1, 2, 3].map((i) => plate(Math.PI / 4 + (i * Math.PI) / 2, br * 0.8, bf, Math.min(0.5, bl * 0.4), -L / 2 + Math.min(0.5, bl * 0.4) / 2 + 0.05)) : [],
    };
    for (const g of [booster.body, ...booster.fins]) g.translate(0, 0, -(-L / 2 + bl / 2));
  }
  // The flame out of its tail: a bright core inside a longer glow, both
  // pointing aft; scaled each frame with how hard the motor is burning.
  const flame = new THREE.ConeGeometry(1, 1, 10, 1, true);
  flame.rotateX(-Math.PI / 2);
  flame.translate(0, 0, -0.5);
  const core = new THREE.ConeGeometry(0.62, 1, 8, 1, true);
  core.rotateX(-Math.PI / 2);
  core.translate(0, 0, -0.5);
  const out = { body, nose, band, wings, fins, flame, core, booster, swing, aft };
  GEO.set(k, out);
  return out;
}

/** A missile's body, wings, fins and booster, with nothing burning: what one hanging under a wing is too. */
export function buildMissile(k, { flame: lit = true } = {}) {
  k = shapeOf(k);
  const S = MISSILE_SHAPES[k];
  const G = geometryOf(k);
  const g = new THREE.Group();
  g.add(new THREE.Mesh(G.body, S.body));
  g.add(new THREE.Mesh(G.nose, MAT.nose));
  g.add(new THREE.Mesh(G.band, MAT.band));
  // Its wings on their hinges, or in one frame that draws in to its body.
  const wings = new THREE.Group(), fins = new THREE.Group();
  for (const w of G.wings) wings.add(new THREE.Mesh(w, MAT.fin));
  if (G.swing) wings.position.z = S.wingZ;
  for (const f of G.fins) fins.add(new THREE.Mesh(f, MAT.fin));
  g.add(wings, fins);
  let booster = null;
  if (G.booster) {
    booster = new THREE.Group();
    booster.add(new THREE.Mesh(G.booster.body, S.body));
    for (const f of G.booster.fins) booster.add(new THREE.Mesh(f, MAT.fin));
    booster.position.z = -S.len / 2 + BOOSTERS[k][0] / 2;
    g.add(booster);
  }
  g.userData = { k, wings, fins, booster, swing: G.swing };
  if (lit) {
    const flame = new THREE.Mesh(G.flame, MAT.flame);
    const core = new THREE.Mesh(G.core, MAT.core);
    flame.renderOrder = core.renderOrder = 3;
    g.add(flame, core);
    g.userData.flame = flame;
    g.userData.core = core;
  }
  return g;
}

/** Its wings and tail out by `w` and `f`, nought folded away and one out. */
export function unfold(g, w, f) {
  const u = g.userData;
  if (u.swing) {
    // Swung out of its belly from lying along it.
    u.wings.children[0].rotation.y = (1 - w) * 1.5;
    u.wings.children[1].rotation.y = -(1 - w) * 1.5;
    u.wings.visible = w > 0;
  } else {
    const s = 0.02 + 0.98 * w;
    u.wings.scale.set(s, s, 1);
    u.wings.visible = w > 0;
  }
  const s = 0.02 + 0.98 * f;
  u.fins.scale.set(s, s, 1);
  u.fins.visible = f > 0;
}

/** Off a rail or an arm, nothing of it is folded; out of a tube, everything is. */
const OFF_RAIL = new Set(['uragan', 'essm']);
const ease = (t, a, d) => { const u = Math.max(0, Math.min(1, (t - a) / d)); return u * u * (3 - 2 * u); };
/** A puff with no fire in it at all (see trails.js). */
const NO_FIRE = -1;
/** Nor has this, and it is brown: the gas that throws a round out of its tube (see trails.js). */
const BROWN = -2;
const rnd = (a) => (Math.random() - 0.5) * a;

export class Missiles {
  constructor(scene) {
    this.scene = scene;
    this.trails = new SmokeTrails(scene, 9000, { maxPx: 900 });
    this.live = new Map();
    this.falling = [];
    this.spare = {};
    for (const k of Object.keys(MISSILE_SHAPES)) this.spare[k] = [];
    /** Set by the scene: the light of a motor near the deck, `(x, y, z, size)`. */
    this.glow = null;
    /** Set by the game: a motor has lit in the air, `(x, y, z, kind)`. */
    this.onLight = null;
  }

  /** Put a missile group into the scene, from the spares if there is one. */
  take(k) {
    k = shapeOf(k);
    const g = this.spare[k].pop() || buildMissile(k);
    g.visible = true;
    if (g.userData.booster) g.userData.booster.visible = true;
    this.scene.add(g);
    return g;
  }

  /**
   * The missiles this frame, interpolated, in world coordinates: { i, x, y,
   * z, h, p, k, a, u, ar, ag } (see protocol.js). Each one is put where it is
   * and pointed the way it points, burning what it is burning, and its smoke
   * laid from where it was last frame to where it is now.
   */
  update(list, dt) {
    const seen = new Set();
    for (const m of list) {
      seen.add(m.i);
      let e = this.live.get(m.i);
      if (!e) {
        e = { g: this.take(m.k), last: null, k: shapeOf(m.k), lay: 0, fire: -1, glow: 0, kind: CODE_MISSILE[m.k] || 'harpoon' };
        this.live.set(m.i, e);
      }
      const g = e.g;
      // Aboard: in its box or its canister, out of sight.
      g.visible = !m.a;
      if (m.a) { e.last = null; continue; }
      const ag = m.ag ?? 99;
      const air = !!m.ar;
      const P = air ? dropOfKind(e.kind) : launchOfKind(e.kind);
      const S = MISSILE_SHAPES[e.k], G = geometryOf(e.k);
      const cp = Math.cos(m.p || 0), dx = Math.sin(m.h) * cp, dy = Math.sin(m.p || 0), dz = Math.cos(m.h) * cp;
      const vx = e.pos && dt > 0 ? (m.x - e.pos.x) / dt : 0, vy = e.pos && dt > 0 ? (m.y - e.pos.y) / dt : 0, vz = e.pos && dt > 0 ? (m.z - e.pos.z) / dt : 0;
      e.pos = { x: m.x, y: m.y, z: m.z };
      g.position.set(m.x, m.y, m.z);
      g.rotation.set(-(m.p || 0), m.h || 0, 0, 'YXZ');

      // Its wings and its tail, folded while it was in its tube.
      const folded = air ? !!P.tube || !!P.wings : !OFF_RAIL.has(e.kind);
      const wingsAt = P.wings ?? 0.08;
      unfold(g, folded ? (m.u ? 0 : ease(ag, wingsAt, 0.4)) : 1, folded && (!air || P.tube) ? (m.u ? 0 : ease(ag, P.sep && e.k === 't' ? wingsAt : 0.06, 0.25)) : 1);

      // In its tube a hot one is burning already; a cold one is not.
      const fire = m.u ? (P.eject ? 0 : 1) : burning(e.kind, air, ag);
      const spent = P.sep && ag > (P.light || 0) + P.burn;
      const bo = g.userData.booster;
      // An aeroplane's Harpoon and its like never had one.
      if (bo) {
        if (bo.visible && spent && e.fire === 1) this.shed(e, m, vx, vy, vz);
        bo.visible = !spent && !air;
      }
      const tailZ = bo && bo.visible ? -S.len / 2 : G.aft;
      const { flame, core } = g.userData;
      flame.visible = core.visible = fire === 1 || fire === 2;
      if (flame.visible) {
        const flick = 0.85 + Math.random() * 0.3;
        // How long a flame it stands on: as wide as its motor, longer the
        // harder it pushes.
        const push = fire === 1 ? P.push : P.sustain || 30;
        const w = S.r * (fire === 1 ? 1.35 : 0.8);
        const len = S.r * (fire === 1 ? 14 + Math.min(18, push * 0.09) : 9) * flick;
        flame.position.z = core.position.z = tailZ;
        flame.scale.set(w, w, len);
        core.scale.set(w, w, len * 0.55);
      }
      if (fire && fire < 3 && e.fire === 0) {
        // Lit in the air: a crack, a ball of fire under it and a ring of smoke.
        this.lit(m.x + dx * tailZ, m.y + dy * tailZ, m.z + dz * tailZ, dx, dy, dz, S.r);
        this.onLight?.(m.x, m.y, m.z, e.kind);
      }
      if (fire === 1 && !air && ag < 2.2 && this.glow) {
        e.glow -= dt;
        if (e.glow <= 0) { e.glow = 0.07; this.glow(m.x + dx * (tailZ - 2), m.y + dy * (tailZ - 2), m.z + dz * (tailZ - 2), 120 + S.r * 500); }
      }
      e.fire = fire;

      // Its smoke. A solid motor's is thick and white and hangs about; a
      // sustainer's or a ramjet's thin; a turbine leaves none, and nor does
      // a missile coasting or one that has not lit.
      const tail = { x: m.x + dx * (tailZ - 1), y: m.y + dy * (tailZ - 1), z: m.z + dz * (tailZ - 1) };
      if (fire !== 1 && fire !== 2) { e.last = null; e.lay = 0; continue; }
      if (e.last) {
        const ax = tail.x - e.last.x, ay = tail.y - e.last.y, az = tail.z - e.last.z;
        const run = Math.hypot(ax, ay, az);
        const boost = fire === 1;
        const big = 0.55 + S.r * 3.2;
        const gap = boost ? 1.4 * big : 5;
        const n = Math.min(boost ? 12 : 5, Math.floor((run + e.lay) / gap));
        // Going fast, further apart and so bigger, or the column comes in beads.
        const far = n ? Math.max(1, (run + e.lay) / n / gap) : 1;
        // What comes out of it goes back the way it came before it stops.
        const back = boost ? (m.u || ag < 1 ? 16 : 7) : 2;
        for (let i = 1; i <= n; i++) {
          const u = i / n;
          this.trails.puff(e.last.x + ax * u, e.last.y + ay * u, e.last.z + az * u,
            -dx * back + rnd(1.4), -dy * back + rnd(1), -dz * back + rnd(1.4), boost ? {
              life: (air ? 5 : 9) + Math.random() * 5, size: (1.1 + Math.random() * 0.5) * big * Math.min(4, far), grow: 2.6 * big, burn: NO_FIRE, tone: 1.3,
            } : {
              life: 3 + Math.random() * 2, size: (0.7 + Math.random() * 0.3) * Math.min(3, far), grow: 1.1, burn: NO_FIRE, tone: 1.1,
            });
        }
        e.lay = n ? 0 : e.lay + run;
        // Low over her deck or the sea, it blows flat and rolls out.
        if (boost && !air && ag < 1.1 && n) this.wash(m, S, e.y0);
      } else e.y0 = tail.y;
      e.last = tail;
    }
    for (const [i, e] of this.live) {
      if (seen.has(i)) continue;
      this.scene.remove(e.g);
      this.spare[e.k].push(e.g);
      this.live.delete(i);
    }
    this.drop(dt);
    this.trails.update(dt);
  }

  /** The blast coming off the deck under one going up: out along it, all round. */
  wash(m, S, y0 = 0) {
    for (let i = 0; i < 2; i++) {
      const a = Math.random() * Math.PI * 2, s = 9 + Math.random() * 13;
      this.trails.puff(m.x + rnd(1.5), Math.max(1, y0) + Math.random() * 1.2, m.z + rnd(1.5),
        Math.cos(a) * s, 0.5 + Math.random() * 2, Math.sin(a) * s, {
          life: 6 + Math.random() * 6, size: 1.6 + S.r * 3 + Math.random(), grow: 3.4, burn: NO_FIRE, tone: 1.25,
        });
    }
  }

  /** A motor lighting clear of its tube. */
  lit(x, y, z, dx, dy, dz, r) {
    this.glow?.(x, y, z, 200 + r * 500);
    for (let i = 0; i < 18; i++) {
      const a = Math.random() * Math.PI * 2, s = 4 + Math.random() * 9;
      // Out square to the way it points, and back.
      const ux = Math.cos(a) * s, uz = Math.sin(a) * s;
      this.trails.puff(x, y, z, ux * (1 - Math.abs(dx)) - dx * s * 1.6, -dy * s * 1.6 + rnd(3), uz * (1 - Math.abs(dz)) - dz * s * 1.6, {
        life: 4 + Math.random() * 4, size: 0.8 + r * 4, grow: 2.4 + r * 4, burn: i < 5 ? 0.02 : NO_FIRE, tone: 1.25,
      });
    }
  }

  /** Its booster, burnt out, let go: it tumbles away behind and falls into the sea. */
  shed(e, m, vx, vy, vz) {
    const src = e.g.userData.booster;
    const b = src.clone();
    e.g.updateMatrixWorld(true);
    src.getWorldPosition(b.position);
    src.getWorldQuaternion(b.quaternion);
    b.visible = true;
    this.scene.add(b);
    this.falling.push({ b, v: [vx * 0.93 + rnd(4), vy * 0.93 + rnd(3), vz * 0.93 + rnd(4)], ax: new THREE.Vector3(rnd(1), rnd(0.3), rnd(1)).normalize(), w: 2 + Math.random() * 4, t: 0 });
    for (let i = 0; i < 5; i++) {
      this.trails.puff(b.position.x, b.position.y, b.position.z, vx * 0.3 + rnd(4), vy * 0.3 + rnd(4), vz * 0.3 + rnd(4), { life: 2.5, size: 0.8, grow: 1.6, burn: NO_FIRE, tone: 1 });
    }
  }

  drop(dt) {
    for (let i = this.falling.length - 1; i >= 0; i--) {
      const f = this.falling[i];
      f.t += dt;
      const sp = Math.hypot(...f.v), k = Math.exp(-0.0022 * sp * dt);
      f.v[0] *= k; f.v[2] *= k; f.v[1] = f.v[1] * k - 9.81 * dt;
      f.b.position.x += f.v[0] * dt; f.b.position.y += f.v[1] * dt; f.b.position.z += f.v[2] * dt;
      f.b.rotateOnWorldAxis(f.ax, f.w * dt);
      if (f.b.position.y > 0 && f.t < 60) continue;
      if (f.b.position.y <= 0) this.onSplash?.(f.b.position.x, f.b.position.z);
      this.scene.remove(f.b);
      this.falling.splice(i, 1);
    }
  }

  /**
   * What comes out of a launcher as one goes, at its mouth `o` with the tube
   * running along `d` (unit, out of her). Lit in its cell, its exhaust turns
   * round under it and comes up the uptake in a sheet of flame and smoke
   * (`uptake`, where that is), or straight out of the back of a canister
   * (`len` behind its mouth). Thrown out, there is no fire: only the gas that
   * threw it, a thick dark column that follows it up and hangs over the hatch.
   */
  launch(kind, o, d, { uptake = null, len = 0 } = {}) {
    const P = launchOfKind(kind);
    if (P.eject) {
      // The cover going: a wisp of white, ahead of everything.
      for (let i = 0; i < 6; i++) {
        this.trails.puff(o.x + rnd(0.4), o.y, o.z + rnd(0.4), d.x * 12 + rnd(3), d.y * 12 + rnd(3), d.z * 12 + rnd(3), {
          life: 1.2 + Math.random(), size: 0.5 + Math.random() * 0.4, grow: 1.6, burn: NO_FIRE, tone: 1.3,
        });
      }
      // Then the charge: thick dark gas dragged up the way the round went,
      // the fastest of it close behind, and the last of it welling out of the
      // tube and hanging over the hatch.
      for (let i = 0; i < 64; i++) {
        const u = Math.random(), late = i % 3 === 0;
        const s = late ? 2 + Math.random() * 5 : (0.12 + 0.75 * u) * P.eject;
        // Rolling out as it slows, most at the head of the column.
        const w = late ? 5 : 1.5 + u * u * 6;
        this.trails.puff(o.x + rnd(0.4), o.y + rnd(0.2), o.z + rnd(0.4), d.x * s + rnd(w), d.y * s + rnd(w * 0.6), d.z * s + rnd(w), {
          delay: late ? 0.15 + Math.random() * 0.6 : Math.random() * 0.22, life: 3.5 + Math.random() * 4,
          size: 0.5 + Math.random() * 1.3, grow: 1.6 + Math.random() * 2.6, burn: BROWN, tone: 0.08 + Math.random() * 0.34,
        });
      }
      return;
    }
    if (uptake) {
      for (let i = 0; i < 46; i++) {
        const t = Math.random() ** 1.5 * 0.9;
        const s = (16 + Math.random() * 16) * (1 - t * 0.6);
        const l = rnd(uptake.len || 2.4);
        this.trails.puff(uptake.x + uptake.ax * l, uptake.y, uptake.z + uptake.az * l, rnd(3), s, rnd(3), {
          delay: t, life: 5 + Math.random() * 6, size: 0.8 + Math.random() * 0.7, grow: 3.2, burn: t < 0.12 ? 0.015 : NO_FIRE, tone: 1.25,
        });
      }
    }
    if (len) {
      const bx = o.x - d.x * len, by = o.y - d.y * len, bz = o.z - d.z * len;
      for (let i = 0; i < 34; i++) {
        const s = 8 + Math.random() * 26;
        this.trails.puff(bx, Math.max(1, by), bz, -d.x * s + rnd(6), -d.y * s * 0.25 + Math.random() * 4, -d.z * s + rnd(6), {
          delay: Math.random() * 0.4, life: 5 + Math.random() * 6, size: 1.2 + Math.random(), grow: 3.6, burn: i < 6 ? 0.015 : NO_FIRE, tone: 1.25,
        });
      }
    }
    for (let i = 0; i < 14; i++) {
      this.trails.puff(o.x + rnd(0.5), o.y, o.z + rnd(0.5), d.x * 10 + rnd(8), d.y * 8 + rnd(3), d.z * 10 + rnd(8), {
        delay: Math.random() * 0.25, life: 5 + Math.random() * 5, size: 1.2 + Math.random(), grow: 3.4, burn: i < 3 ? 0.015 : NO_FIRE, tone: 1.25,
      });
    }
  }

  dispose() {
    this.scene.remove(this.trails.points);
    this.trails.geo.dispose();
    this.trails.mat.dispose();
  }
}
