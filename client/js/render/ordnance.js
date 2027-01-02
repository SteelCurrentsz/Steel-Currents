// What comes out of the guns, and what it looks like on the way.
//
// A shell used to be a yellow ball three metres across, the same ball whether
// it came out of a sixteen-inch rifle or a twenty-millimetre Oerlikon. This is
// the shell instead: a body, an ogive, a boat-tail and a driving band, drawn
// nose-first along the line it is actually travelling and sized off the bore
// that fired it. A sixteen-inch round is six times the length of a Bofors
// round, which is what the eye needs to tell a main-battery salvo from the
// light battery hosing at an aeroplane.
//
// Scale is a compromise and it is worth being honest about it. A real 16"
// shell is 406 mm across and a metre and a half long; at eight thousand yards
// that is a fraction of a pixel, and a game in which you cannot see the salvo
// you fired is not a game. So the drawn shell is exaggerated -- but it is
// exaggerated *proportionally*, so the relationship between a 16" round, a 5"
// round and a 20 mm round on screen is the relationship they really have.

import * as THREE from '../../../vendor/three.module.js';
import { sendUsed } from './sent.js';
import { SHELL_PROFILE } from './shellModel.data.js';
import { roundBatch, roundGeometry, roundOf, roundJoined, paintOf, cutBySight } from './ordnanceKit.js';

/**
 * Turn `q` so that +z lies along (dx, dy, dz), level as a gun or an aeroplane is:
 * round by its bearing and then up by its elevation, with no roll in it. The
 * shortest turn from +z, which was used before, rolls a round about its own
 * length by an amount that depends on its bearing, and for one going the
 * other way (-z) has no answer: it flicked from one roll to another.
 */
export function noseAlong(q, dx, dy, dz) {
  const flat = Math.hypot(dx, dz);
  if (flat + Math.abs(dy) < 1e-9) return q.identity();
  const a = flat > 1e-9 ? Math.atan2(dx, dz) / 2 : 0, b = -Math.atan2(dy, flat) / 2;
  const sa = Math.sin(a), ca = Math.cos(a), sb = Math.sin(b), cb = Math.cos(b);
  return q.set(ca * sb, sa * cb, -sa * sb, ca * cb);
}

/** How long a shell of this bore is drawn, in metres. */
export function shellLength(caliber) {
  return 1.1 + caliber * 0.019;
}

/**
 * The stripe painted round a shell to say what it is, by kind -- the kind the
 * simulation fires it as (`spec.type` in shared/sim.js). Add a kind here and
 * every round of it is drawn with its own colour; anything not listed is
 * drawn with `other`.
 */
export const SHELL_STRIPES = {
  ap: 0xb3261e,    // armour-piercing: red
  he: 0xe0b52a,    // high explosive: yellow
  sap: 0x2f6fb8,   // semi-armour-piercing / common: blue
  cpc: 0x2f6fb8,
  aa: 0x3f8f3a,    // anti-aircraft, time-fuzed: green
  star: 0xe8e8e8,  // star shell: white
  other: 0x8a8f96,
};

/** A stripe colour for a kind of shell, as a three.js colour. */
const _stripe = new Map();
export function stripeColour(kind) {
  const k = kind && SHELL_STRIPES[kind] !== undefined ? kind : kind ? 'other' : 'ap';
  if (!_stripe.has(k)) _stripe.set(k, new THREE.Color(SHELL_STRIPES[k]));
  return _stripe.get(k);
}

/** The radius of the shell at `z` along it, off the owner's model's profile. */
function radiusAt(z) {
  const P = SHELL_PROFILE;
  for (let k = 0; k < P.length - 1; k++) {
    const [z0, r0] = P[k], [z1, r1] = P[k + 1];
    if (z <= z0 && z >= z1 && z0 !== z1) return r0 + ((r1 - r0) * (z0 - z)) / (z0 - z1);
  }
  return 0.11;
}

/** Turned on a lathe: rings of `N` round each [z, r] of a profile, nose first along +Z. */
function lathe(profile, N) {
  const pos = [];
  const idx = [];
  for (const [z, r] of profile) {
    for (let i = 0; i < N; i++) {
      const a = (i / N) * Math.PI * 2;
      pos.push(Math.cos(a) * r, Math.sin(a) * r, z);
    }
  }
  for (let k = 0; k < profile.length - 1; k++) {
    for (let i = 0; i < N; i++) {
      const j = (i + 1) % N;
      const a = k * N + i;
      const b = k * N + j;
      const c = (k + 1) * N + i;
      const d = (k + 1) * N + j;
      idx.push(a, c, d, a, d, b);
    }
  }
  const geo = new THREE.BufferGeometry();
  geo.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3));
  geo.setIndex(idx);
  geo.computeVertexNormals();
  return geo;
}

/**
 * One shell, off the owner's model (build/prepare-shell.mjs): its ogive,
 * bourrelet, body, driving band and base, turned on a lathe.
 *
 * Pointing down +Z, one metre long and as wide as the model is for that
 * length, so an instance is scaled to its own bore and rotated onto its own
 * line of flight.
 */
/** How wide the model is for its length: a round of bore `b` is this many times narrower than one unit. */
export const SHELL_DIAMETER = 2 * Math.max(...SHELL_PROFILE.map((p) => p[1]));

export function shellGeometry() {
  return lathe(SHELL_PROFILE, 12);
}

/**
 * The band of paint round a shell, just abaft the ogive where it was painted:
 * a ring standing a hair proud of the steel so it is never lost in it.
 */
export function stripeGeometry() {
  const z0 = 0.2, z1 = 0.1;
  const ring = [];
  for (let k = 0; k <= 4; k++) {
    const z = z0 + ((z1 - z0) * k) / 4;
    ring.push([z, radiusAt(z) * 1.04 + 0.002]);
  }
  return lathe(ring, 12);
}

/** Whose shells a navy's are drawn as: those with none of their own had a neighbour's. */
const MAKERS = { usa: 'us', gbr: 'gb', ger: 'de', jpn: 'jp', fra: 'fr', ita: 'it', sov: 'su', chn: 'su', ned: 'gb', arg: 'gb' };
/** The model a round is: by navy, piercing or high explosive; null for one with no model (anti-aircraft). */
export function shellRound(kind, nation) {
  if (kind === 'aa' || kind === 'other') return null;
  return `${MAKERS[nation] || 'us'}_${kind === 'he' || kind === 'star' ? 'he' : 'ap'}`;
}

/**
 * The shells in the air: an instanced batch for each kind of round.
 *
 * Each is laid along the way it is going (see shellflight.js), so a shell on the
 * way up is nose-up and one coming down is nose-down, and a salvo arriving
 * looks like a salvo arriving rather than a handful of beads.
 */
export class Shells {
  constructor(scene, max = 500) {
    this.scene = scene;
    this.max = max;
    this.kinds = new Map();
    this.dummy = new THREE.Object3D();
  }

  /** The batch a round of this kind is drawn in: its body, and the stripe round it in the colour of what it is. */
  batch(id) {
    let b = this.kinds.get(id);
    if (b) return b;
    if (id) b = { body: roundBatch(id, 'body', 'shell', this.max), stripe: roundBatch(id, 'stripe', 'shell', this.max), n: 0 };
    else {
      // An anti-aircraft round: a lathed body with no picture on it.
      const plain = (geo, mat) => {
        const m = new THREE.InstancedMesh(geo, mat, this.max);
        m.instanceMatrix.setUsage(THREE.DynamicDrawUsage);
        m.frustumCulled = false;
        m.count = 0;
        m.visible = false;
        return m;
      };
      b = { body: plain(shellGeometry(), new THREE.MeshLambertMaterial({ color: 0x565d66, emissive: 0x241d16 })),
        stripe: plain(stripeGeometry(), new THREE.MeshLambertMaterial({ color: 0xffffff, emissive: 0x111111 })), n: 0 };
    }
    b.stripe.instanceColor = new THREE.InstancedBufferAttribute(new Float32Array(this.max * 3), 3);
    b.stripe.instanceColor.setUsage(THREE.DynamicDrawUsage);
    this.scene.add(b.body, b.stripe);
    this.kinds.set(id, b);
    return b;
  }

  /**
   * Place shell `n`, counting up from nought each frame. `dx/dy/dz` is the line she
   * is flying, not a velocity in any unit; `nation` whose gun fired it.
   */
  set(n, x, y, z, dx, dy, dz, caliber, kind = 'ap', nation = null) {
    if (n === 0) for (const b of this.kinds.values()) b.n = 0;
    if (n >= this.max) return n;
    const b = this.batch(shellRound(kind, nation));
    const len = shellLength(caliber);
    const d = this.dummy;
    d.position.set(x, y, z);
    noseAlong(d.quaternion, dx, dy, dz);
    // The model's own proportions, a shade fuller so a round far off still
    // reads as a round.
    d.scale.set(len * 1.1, len * 1.1, len);
    d.updateMatrix();
    b.body.setMatrixAt(b.n, d.matrix);
    b.stripe.setMatrixAt(b.n, d.matrix);
    b.stripe.setColorAt(b.n, stripeColour(kind));
    b.n++;
    return n + 1;
  }

  /** `from` shells are in the air this frame and no more: what is not is not drawn. */
  hideFrom(from) {
    for (const b of this.kinds.values()) {
      if (!from) b.n = 0;
      for (const m of [b.body, b.stripe]) { m.count = b.n; m.visible = b.n > 0; }
    }
  }

  flush() {
    for (const b of this.kinds.values()) {
      if (b.n) for (const at of [b.body.instanceMatrix, b.stripe.instanceMatrix, b.stripe.instanceColor]) sendUsed(at, b.n);
    }
  }

  dispose() {
    for (const b of this.kinds.values()) for (const m of [b.body, b.stripe]) { this.scene.remove(m); m.dispose(); }
    this.kinds.clear();
  }
}

// ---------------------------------------------------------------- the flak --

/**
 * Anti-aircraft fire: the tracer going up and the burst at the top of it.
 *
 * The simulation does not fly individual anti-aircraft rounds -- a Cleveland
 * has fifty barrels and puts several hundred rounds a minute into the sky, and
 * none of them are worth a wire message. What it sends is "this ship is firing
 * that many barrels at that squadron", and this turns it into what that looks
 * like: a stream of tracer out of each barrel, as close or as ragged as that
 * gun shoots, most of it going by her -- because most of it does miss, and the
 * misses are what an air attack actually looks like from the cockpit.
 */
/**
 * A tracer's glow: two crossed ribbons running back from the round along the
 * line it came, bright at the round and nothing at the tail. Drawn added onto
 * whatever is behind it, so it is light and not a solid thing.
 *
 * Built from z = -1 (the tail) to z = 0 (the round), one wide.
 */
function streakGeometry() {
  const pos = [];
  const col = [];
  const idx = [];
  const hot = [1.0, 0.62, 0.22];
  for (const [ax, ay] of [[1, 0], [0, 1]]) {
    const b = pos.length / 3;
    for (const z of [0, -1]) {
      // Narrowing to a point at the tail, as the trace burns out behind it.
      const w = z === 0 ? 0.5 : 0.08;
      for (const sg of [-1, 1]) {
        pos.push(ax * w * sg, ay * w * sg, z);
        const k = z === 0 ? 1 : 0;
        col.push(hot[0] * k, hot[1] * k, hot[2] * k);
      }
    }
    idx.push(b, b + 1, b + 3, b, b + 3, b + 2);
  }
  const geo = new THREE.BufferGeometry();
  geo.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3));
  geo.setAttribute('color', new THREE.Float32BufferAttribute(col, 3));
  geo.setIndex(idx);
  return geo;
}

/** How long a light round is, in metres: a 20 mm round is nine centimetres of it. */
function roundLength(caliber) {
  return caliber < 75 ? caliber * 0.0045 : shellLength(caliber) * 0.35;
}

/**
 * The fire of the light battery and the heavy AA, and of aircraft guns.
 *
 * These used to be the same shell the main battery fires, scaled down -- a
 * yellow egg a metre and a half long and half a metre through for a twenty
 * millimetre round, so the light battery hosed the sky with eggs. A round of
 * that size is a bullet: it is nine centimetres long, and what anyone ever saw
 * of it was its tracer -- a hot point with a thin line of light behind it.
 *
 * So that is what is drawn: the round at its own size, and the trace behind
 * it. Both are only made bigger when they are far enough off that their own
 * size would be under a pixel -- and then only to a pixel, so a stream of fire
 * a mile off is a stream of fine lines and not a stream of rods.
 */
export class Flak {
  constructor(scene, max = 1200) {
    this.max = max;
    this.rounds = [];
    this.time = 0;
    this.mat = new THREE.MeshBasicMaterial({ color: 0xfff0c4 });
    this.mesh = new THREE.InstancedMesh(shellGeometry(), this.mat, max);
    this.mesh.instanceMatrix.setUsage(THREE.DynamicDrawUsage);
    this.mesh.frustumCulled = false;
    scene.add(this.mesh);
    this.trace = new THREE.InstancedMesh(streakGeometry(), new THREE.MeshBasicMaterial({
      vertexColors: true, transparent: true, depthWrite: false,
      blending: THREE.AdditiveBlending, side: THREE.DoubleSide,
    }), max);
    this.trace.instanceMatrix.setUsage(THREE.DynamicDrawUsage);
    this.trace.frustumCulled = false;
    this.trace.renderOrder = 8;
    scene.add(this.trace);
    this.dummy = new THREE.Object3D();
    this.at = new THREE.Vector3();
    this.park(0);
  }

  /** Nothing beyond `from` is in the air. See Shells.hideFrom. */
  park(from) {
    for (const m of [this.mesh, this.trace]) {
      m.count = from;
      m.visible = from > 0;
      if (from > 0) sendUsed(m.instanceMatrix, from);
    }
  }

  /**
   * Rounds out of the barrels of one mounting, at `to`.
   *
   * `mouth(i, out)` is where the end of barrel `i` is at that moment. It is asked
   * when the round goes, so one that goes a tenth of a second on leaves the
   * barrel where the barrel then is. Each round goes out at the gun's own
   * speed, all of them the same, and flies on until its trace burns out: a miss
   * goes past her, it does not stop where she was.
   *
   * `gun` is the gun's own figures (dispersionOf in shared/dispersion.js): `m` the
   * cone its rounds go in, `aim` how far its laying wanders, `v` its speed.
   * `wander` keeps where the laying has got to, from one burst to the next: the
   * whole stream goes over the sky together, as a man or a director swings it,
   * and the rounds in it lie as close to each other as that gun puts them.
   *
   * `o`: `cal`, `barrels`, `each` rounds a barrel, `gap` seconds between
   * them, `way` the target's velocity (where it will be is worked out here), `vel`
   * the gun's own (an aeroplane's), `drop` its rounds fall, `reach` how far they
   * go, `burst` they go off when they get there, `first` they are
   * drawn whatever else is in the air, `effects`.
   */
  salvo(mouth, to, gun, o, wander = null) {
    const { cal = 20, barrels = 1, each = 1, gap = 0.1, way = null, vel = null, drop = 0, effects = null } = o;
    // Where it is now: a round that goes later leads her from here.
    const tx = to.x, ty = to.y, tz = to.z;
    const w = wander || { a: gauss(), b: gauss() };
    if (wander) {
      w.a = w.a === undefined ? gauss() : w.a * 0.8 + gauss() * 0.6;
      w.b = w.b === undefined ? gauss() : w.b * 0.8 + gauss() * 0.6;
    }
    // Room is kept for an aeroplane's guns and a Phalanx when a whole fleet is firing.
    const most = drop && !o.first ? this.max * 0.8 : this.max;
    const lay = (gun.aim || 0) * 0.001, cone = (gun.m || 0) * 0.001, v = gun.v || 830;
    for (let b = 0; b < barrels; b++) {
      // Barrels side by side do not all go on the same instant.
      const phase = barrels > 1 && each > 1 ? (gap * b) / barrels : 0;
      for (let k = 0; k < each; k++) {
        if (this.rounds.length >= most) return;
        const r = {
          x: 0, y: 0, z: 0, vx: 0, vy: 0, vz: 0, g: drop ? 9.81 : 0, t: 0, life: 1, wait: phase + k * gap,
          caliber: cal, burst: !!o.burst, effects, go: null,
        };
        const a = w.a * lay + gauss() * cone, c = w.b * lay + gauss() * cone, late = r.wait;
        r.go = () => {
          const p = mouth(b, this.at);
          if (!p) return false;
          r.x = p.x; r.y = p.y; r.z = p.z;
          let dx = tx - p.x, dy = ty - p.y, dz = tz - p.z;
          let span = Math.hypot(dx, dy, dz);
          if (span < 0.5) return false;
          const along = vel ? (dx * vel.x + dy * vel.y + dz * vel.z) / span : 0;
          const speed = Math.max(200, v + along);
          if (way) {
            const T = late + span / speed;
            dx += way.x * T; dy += way.y * T; dz += way.z * T;
            span = Math.hypot(dx, dy, dz) || 1;
          }
          const T = span / speed;
          if (r.g) dy += (r.g * T * T) / 2;
          const L = Math.hypot(dx, dy, dz), flat = Math.max(1e-6, Math.hypot(dx, dz));
          dx /= L; dy /= L; dz /= L;
          // Across, and up and down.
          const sx = (dz * L) / flat, sz = (-dx * L) / flat;
          const ux = dy * sz, uy = dz * sx - dx * sz, uz = -dy * sx;
          const ex = dx + sx * a + ux * c, ey = dy + uy * c, ez = dz + sz * a + uz * c;
          const n = speed / Math.hypot(ex, ey, ez);
          r.vx = ex * n; r.vy = ey * n; r.vz = ez * n;
          r.life = r.burst ? T : (o.reach || span * 1.25) / speed;
          return true;
        };
        this.rounds.push(r);
      }
    }
  }

  /** The same from one point, a few rounds out of guns that are not drawn. */
  fire(x, y, z, tx, ty, tz, gun, cal, rounds, effects, drop = true) {
    this.salvo((i, out) => out.set(x, y, z), { x: tx, y: ty, z: tz }, gun, { cal, each: rounds, gap: 0.09, effects, drop });
  }

  /**
   * `camera` is what the rounds are kept a pixel wide for. Without one they
   * are drawn at their own size, which from any distance is nothing.
   */
  update(dt, camera = null) {
    this.time += dt;
    const d = this.dummy;
    const eye = camera ? camera.position : null;
    // A pixel, in metres per metre of distance, on the camera as it is now.
    const px = camera && camera.isPerspectiveCamera
      ? (2 * Math.tan((camera.fov * Math.PI) / 360)) / 900 : 0;
    let n = 0;
    const list = this.rounds;
    for (let i = list.length - 1; i >= 0; i--) {
      const r = list[i];
      let first = false, done = false;
      if (r.go) {
        r.wait -= dt;
        if (r.wait > 0) continue;
        done = !r.go();
        r.go = null;
        r.t = Math.min(dt, -r.wait);
        first = true;
      } else r.t += dt;
      const t = r.t;
      let x = 0, y = 0, z = 0;
      if (!done) {
        const u = Math.min(t, r.life);
        x = r.x + r.vx * u; y = r.y + r.vy * u - (r.g * u * u) / 2; z = r.z + r.vz * u;
        if (t >= r.life) {
          // At the top of its flight: a heavy round bursts, and that black puff
          // hanging in the air is the miss.
          if (r.burst && r.effects) r.effects.flakBurst(x, y, z, r.caliber);
          done = true;
        } else if (y < -0.5) done = true;
      }
      if (done) {
        const last = list.pop();
        if (last !== r) list[i] = last;
        continue;
      }
      if (n >= this.max) continue;
      const vy = r.vy - r.g * t;
      // Its own size, or a pixel across if that is bigger.
      const far = eye ? Math.hypot(x - eye.x, y - eye.y, z - eye.z) : 0;
      const wide = Math.max(r.caliber / 1000, far * px);
      d.position.set(x, y, z);
      noseAlong(d.quaternion, r.vx, vy, r.vz);
      d.scale.set(wide / SHELL_DIAMETER, wide / SHELL_DIAMETER, Math.max(roundLength(r.caliber), wide * 2));
      d.updateMatrix();
      this.mesh.setMatrixAt(n, d.matrix);
      // And the trace behind it: what the eye keeps of a round going at
      // eight hundred metres a second, a few hundredths of a second of it --
      // never longer than the way it has come from the muzzle, and in the
      // first frame it is seen the whole of that, so it is seen to come out.
      const speed = Math.hypot(r.vx, vy, r.vz);
      const tail = Math.min(speed * t, first ? 60 : Math.min(speed * 0.018, 22));
      d.scale.set(wide * 1.6, wide * 1.6, Math.max(tail, 0.01));
      d.updateMatrix();
      this.trace.setMatrixAt(n, d.matrix);
      n++;
    }
    this.park(n);
  }
}

/** One draw off a bell curve, no further out than two and a half. For the picture only. */
function gauss() {
  const u = Math.sqrt(-2 * Math.log(1 - Math.random())) * Math.cos(Math.random() * Math.PI * 2);
  return Math.max(-2.5, Math.min(2.5, u));
}

// ---------------------------------------------------------------- the bombs --

// Gravity, and how hard the air holds a bomb back.
//
// A thousand-pound bomb has a terminal velocity somewhere around three hundred
// metres a second, and `BOMB_DRAG` is the number that produces it: the
// retardation is k.v.v, so at terminal velocity k.v.v = g and k = g / vT^2.
// At the two hundred and fifty knots she is let go at, that is about a sixth
// of gravity -- small enough to be worth having and far too big to ignore over
// a fall of a quarter of a mile.
const G = 9.81;
const BOMB_DRAG = G / (300 * 300);

/**
 * Fly one bomb from a release to wherever the air and gravity take it.
 *
 * `step` is fixed, so the answer is the same on every machine.
 */
export function bombStep(b, dt) {
  const sp = Math.hypot(b.vx, b.vy, b.vz);
  const k = BOMB_DRAG * sp;
  b.vx -= b.vx * k * dt;
  b.vy -= (b.vy * k + G) * dt;
  b.vz -= b.vz * k * dt;
  b.x += b.vx * dt;
  b.y += b.vy * dt;
  b.z += b.vz * dt;
}

/**
 * What angle to let go at so the bomb arrives where it is meant to.
 *
 * This is the bombsight. The aeroplane is going at a known speed, the target
 * is a known distance away and a known distance below, and there is exactly
 * one dive angle that puts the two together -- so it is found by shooting the
 * problem and bisecting on the answer, drag and all, rather than by pretending
 * a bomb travels in a straight line to wherever it was aimed.
 *
 * Returns the elevation in radians (negative is nose-down), and how long she
 * is in the air for.
 */
export function bombAim(range, drop, speed) {
  const fly = (theta) => {
    const b = { x: 0, y: 0, z: 0, vx: 0, vy: Math.sin(theta) * speed, vz: Math.cos(theta) * speed };
    for (let t = 0; t < 60; t += 1 / 30) {
      bombStep(b, 1 / 30);
      if (b.z >= range) return { over: b.y + drop, t };
      if (b.y < -drop - 4000) break;
    }
    return { over: b.y + drop, t: 60 };
  };
  // Between straight down and well above the horizontal. A shallower angle
  // always arrives higher, so the answer is monotonic and bisects cleanly.
  let lo = -1.45;
  let hi = 0.9;
  let mid = -0.4;
  let shot = fly(mid);
  for (let i = 0; i < 22; i++) {
    mid = (lo + hi) / 2;
    shot = fly(mid);
    if (shot.over > 0) hi = mid; else lo = mid;
  }
  return { theta: mid, fall: shot.t };
}

/**
 * How much bigger than she really is a bomb is drawn, `d` metres from the eye.
 *
 * She used to be drawn nine metres long everywhere -- five times her size --
 * so the bomb a Suisei had been carrying in her bay came out of the bay as
 * something longer than the aeroplane, from a point beside her rather than
 * from the rack she had been hanging on. Now she is her own size wherever
 * there is anything to compare her with, and only grows as she gets far
 * enough off that her own size would be under a pixel: a bomb watched from
 * the ship she is coming down on still reads as a bomb coming down.
 */
export function bombScale(d) {
  return Math.max(1, Math.min(4.5, d / 320));
}

/**
 * The bombs on the way down.
 *
 * A dive bomber's bomb is settled the moment she lets go of it -- there is
 * nothing for it to run on and nothing to comb -- so the simulation does not
 * fly a body for it. What it sends is where the bomb was released and where it
 * is going to arrive, and this flies the real thing between the two.
 *
 * It leaves from the rack it was on, at the speed and on the heading of the
 * aeroplane that was carrying it, nose where her nose was -- because that is
 * what a bomb does, and because anything else is a bomb that jumps from one
 * place to another the instant it is let go. Then it falls under gravity
 * against the air, weathercocking onto its own line of flight, and the little
 * the pilot's aim was out by is taken up over the fall rather than at the
 * start of it, so it arrives where the simulation said it would.
 */
export class Bombs {
  constructor(scene, max = 48) {
    this.max = max;
    this.live = [];
    // Bombs that are the simulation's own bodies -- a heavy's stick -- placed
    // each frame by whoever is reading them off the wire. See `carry`.
    this.carried = [];
    this.scene = scene;
    // A type whose own weapon is modelled drops that: the same geometry that
    // hung in her bay, rather than a generic one of a different size.
    this.shapes = new Map();
    this.dummy = new THREE.Object3D();
    this.quat = new THREE.Quaternion();
    this.aim = new THREE.Quaternion();
    this.eye = new THREE.Vector3();
  }

  /** Drop this geometry and material for a type's bombs: see `drop`'s `shape`. */
  shape(key, geo, mat) {
    if (this.shapes.has(key)) return;
    const mesh = new THREE.InstancedMesh(geo, mat, this.max);
    if (geo.userData.cuts) cutBySight(mesh);
    mesh.instanceMatrix.setUsage(THREE.DynamicDrawUsage);
    mesh.frustumCulled = false;
    mesh.count = 0;
    mesh.visible = false;
    this.scene.add(mesh);
    this.shapes.set(key, { mesh, n: 0 });
  }

  /** The batch a bomb is drawn in: a type's own shape (`shape`), else one of ordnanceKit's rounds; null if neither is in. */
  batch(shape, round) {
    if (shape && this.shapes.has(shape)) return this.shapes.get(shape);
    const id = roundOf(round) ? round : 'us500', key = `round ${id}`;
    if (!this.shapes.has(key) && roundOf(id)) this.shape(key, roundJoined(id), paintOf(id));
    return this.shapes.get(key) || null;
  }

  /**
   * One bomb away. `y` is the height she was released from, `hit` says whether
   * this one is going to find the ship or go into the water alongside.
   *
   * `rel`, when it is given, is the release itself: `p` where the bomb was on
   * her rack, `v` the aeroplane's velocity, `q` the way the bomb was lying,
   * `shape` the key of a type's own bomb or `round` the name of one, and
   * `land`, if it is something other than a bomb -- a torpedo -- what to do
   * when it reaches the sea instead of a bomb's burst or column of water;
   * `quiet` a bomb that bursts but leaves the ship to the one beside it.
   * Without it -- a bomb from an aeroplane nobody is drawing -- it is let go
   * from where the simulation says, on the line that reaches the target.
   *
   * A null `tx` lets it fall where it falls, with nothing steering it to a
   * point: the second fish of a flight goes in off its own machine.
   */
  drop(x, y, z, tx, tz, hit, effects, speed = 108, rel = null, way = null) {
    if (this.live.length >= this.max) return;
    // Where it is landing on her, if that is known (`way.on`), else about her deck.
    const spot = way && way.on ? way.on() : null;
    const y1 = spot ? spot.y : hit ? 14 : 0;
    const b = {
      x, y: Math.max(40, y), z, vx: 0, vy: 0, vz: 0, ax: 0, ay: 0, az: 0, on: (way && way.on) || null,
      x1: tx, z1: tz, y1, t: 0, fall: 0, hit, effects,
      round: (rel && rel.round) || (way && way.round) || null, shape: null, q: null, settle: 0, land: null,
    };
    if (rel) {
      b.x = rel.p.x; b.y = rel.p.y; b.z = rel.p.z;
      b.vx = rel.v.x; b.vy = rel.v.y; b.vz = rel.v.z;
      b.shape = rel.shape && this.shapes.has(rel.shape) ? rel.shape : null;
      b.q = rel.q ? rel.q.clone() : null;
      b.land = rel.land || null;
      b.quiet = !!rel.quiet;
    } else {
      const dx = tx - x;
      const dz = tz - z;
      const range = Math.hypot(dx, dz);
      // Straight down on top of her is a dive bomber's business and the aim
      // below cannot solve it; give her a little way to run.
      const aim = bombAim(Math.max(20, range), b.y - y1, speed);
      const ux = range > 1e-3 ? dx / range : 0;
      const uz = range > 1e-3 ? dz / range : 1;
      const flat = Math.cos(aim.theta) * speed;
      b.vx = ux * flat; b.vy = Math.sin(aim.theta) * speed; b.vz = uz * flat;
    }
    // Where she would come down if nothing but the air had hold of her, and
    // the steady push across that takes her to where the simulation says she
    // lands instead. Spread over the whole fall it is a few metres a second
    // squared at most: nobody watching can tell it from the wind.
    const free = { x: b.x, y: b.y, z: b.z, vx: b.vx, vy: b.vy, vz: b.vz };
    let T = 0;
    while (free.y > y1 && T < 60) { bombStep(free, 1 / 60); T += 1 / 60; }
    T = Math.max(0.4, T);
    if (tx === null || tz === null) {
      b.x1 = free.x;
      b.z1 = free.z;
    } else {
      b.ax = 2 * (tx - free.x) / (T * T);
      b.az = 2 * (tz - free.z) / (T * T);
    }
    // In the battle's own time for the fall, where it gives one near this.
    if (way && way.T > T * 0.6 && way.T < T * 1.6) {
      const f = { x: b.x, y: b.y, z: b.z, vx: b.vx, vy: b.vy, vz: b.vz };
      for (let t = 0; t < way.T; t += 1 / 60) bombStep(f, 1 / 60);
      T = way.T;
      b.ay = 2 * (y1 - f.y) / (T * T);
      if (tx !== null && tz !== null) { b.ax = 2 * (tx - f.x) / (T * T); b.az = 2 * (tz - f.z) / (T * T); }
    }
    b.fall = T;
    this.live.push(b);
  }

  /**
   * The bombs the simulation is flying itself, this frame: each `{x, y, z,
   * dx, dy, dz, round}`, the line it is falling along and which bomb it is. They are
   * drawn with the rest, at the same scale, so a heavy's stick is the same
   * kind of object as a dive bomber's bomb.
   */
  carry(list) { this.carried = list || []; }

  place(b, x, y, z, q) {
    if (!b || b.n >= this.max) return;
    const d = this.dummy;
    d.position.set(x, y, z);
    d.quaternion.copy(q);
    d.scale.setScalar(bombScale(this.eye.distanceTo(d.position)));
    d.updateMatrix();
    b.mesh.setMatrixAt(b.n++, d.matrix);
  }

  update(dt, camera = null) {
    if (camera) this.eye.setFromMatrixPosition(camera.matrixWorld);
    for (const sh of this.shapes.values()) sh.n = 0;
    const STEP = 1 / 120;
    for (let i = this.live.length - 1; i >= 0; i--) {
      const b = this.live[i];
      // Integrated at a fixed step so a slow frame does not fly her further
      // than a fast one.
      let left = Math.min(0.25, dt);
      while (left > 0) {
        const h = Math.min(STEP, left);
        bombStep(b, h);
        b.vx += b.ax * h;
        b.vy += b.ay * h;
        b.vz += b.az * h;
        b.t += h;
        left -= h;
      }
      // Onto the plate it is meant for, over the last of its fall: she has
      // steamed on and rolled since it was let go.
      const to = b.on && b.fall - b.t < 1 ? b.on() : null;
      if (to) {
        const w = Math.min(1, dt / Math.max(dt, b.fall - b.t));
        const mx = (to.x - b.x1) * w, my = (to.y - b.y1) * w, mz = (to.z - b.z1) * w;
        b.x += mx; b.y += my; b.z += mz;
        b.x1 += mx; b.y1 += my; b.z1 += mz;
      }
      if (b.y <= b.y1 || b.t > b.fall + 2) {
        // Arrival: a burst on her upperworks, or a column of water alongside.
        // Where the simulation said, not where the rounding left her. A
        // torpedo going in says what it does itself.
        if (b.land) b.land(b.x1, b.z1);
        else if (b.effects) {
          if (b.hit) b.effects.explosion(b.x1, b.y1, b.z1, 1.7);
          else b.effects.splash(b.x1, b.z1, 320, { kind: 'bomb' });
        }
        // And a bomb that hit went through a deck. Whoever is keeping the
        // ships knows which one and what that does to her.
        if (b.hit && !b.quiet && this.onHit) this.onHit(b.x1, b.y1, b.z1);
        this.live.splice(i, 1);
        continue;
      }
      // Nose along her own line of flight, which is what a falling bomb does:
      // she leaves lying the way she lay on the rack and weathercocks onto it
      // over the first second, and by the time she arrives she is pointing
      // straight down.
      noseAlong(this.aim, b.vx, b.vy, b.vz);
      if (b.q) {
        b.settle = Math.min(1, b.settle + dt * 1.6);
        this.quat.copy(b.q).slerp(this.aim, b.settle * b.settle);
      } else this.quat.copy(this.aim);
      this.place(this.batch(b.shape, b.round), b.x, b.y, b.z, this.quat);
    }
    for (const c of this.carried) {
      noseAlong(this.quat, c.dx, c.dy, c.dz);
      this.place(this.batch(c.shape, c.round), c.x, c.y, c.z, this.quat);
    }
    for (const sh of this.shapes.values()) {
      sh.mesh.count = sh.n;
      sh.mesh.visible = sh.n > 0;
      if (sh.n > 0) sendUsed(sh.mesh.instanceMatrix, sh.n);
    }
  }
}
