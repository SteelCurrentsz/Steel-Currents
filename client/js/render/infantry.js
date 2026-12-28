// The soldiers ashore, drawn: the men themselves, the dead, the blood.
//
// Modelled for this game (build/people/): a rifleman of 1944
// and the M1 rifle. There can be hundreds of them, so a man is not
// a scene graph of his own: he is one skin on fifteen bones, and all the men
// drawn at one fineness are one draw call (people.js). The pose is worked out
// from what the simulation says he is doing: walking, running, sprinting,
// crouched, in the air, with his rifle up at his shoulder or carried across
// him, reloading. His arms reach for the rifle wherever it is (two-bone
// reach, elbows down and out), so whatever his body is doing his hands are on
// his weapon, and his feet lie flat on the ground when they are on it.
//
// The dead stay where they fell, for as long as there is room for them. A man
// hit bleeds from where the round went in, and is seen to be holed there; a man
// killed goes down as his own weight takes him (ragdoll.js) and bleeds into the
// ground under him, and up the wall behind him; a man caught by a shell or under a
// tank's tracks comes apart at his joints, every piece falling its own way.
//
// Local frame, as everywhere else: +Z forward, +Y up.

import * as THREE from '../../../vendor/three.module.js';
import { skinNear, pointsOf, Crowd, Rifles, loadPeople, peopleReady, personData, JOINTS } from './people.js';
import { Stains, Spray, Spilled, Mist, Thrown, POOLS, SPLATS, SPOTS, CAST, bloodClock, mark, soakOn } from './gore.js';
import { Doll, PARTS } from './ragdoll.js';
import { townThrown } from './townskin.js';
import { footing as bareFooting } from '../../../shared/infantry.js';
import { buildingsAround, ruinOf, standingHeight, worksFloor } from '../../../shared/works.js';

/**
 * What a man, a body or a drop of blood comes to rest on: the ground, and in
 * a town the kerb, the lawn or the paving laid on it, or the heap a building
 * left -- which stand a little above the ground they are laid on, so blood
 * that stopped at the ground was under them and out of sight.
 */
export function footing(world, x, z) {
  const g = bareFooting(world, x, z);
  if (!world?.works) return g;
  const f = worksFloor(world, x, z);
  // A town's own ground is drawn 4 cm over the land it is laid on (works.js).
  return g + (f.rise || 0) + (f.laid ? 0.04 : 0);
}

/** How many men can be on the field at once, and how far off he is drawn. */
const ROOM = 1800;
const FAR_OUT = 2200;
const MAX_DEAD = 260;

const v3 = (a) => new THREE.Vector3(a[0], a[1], a[2]);
const lerp = (a, b, t) => a + (b - a) * t;
const clamp = (v, lo, hi) => Math.min(hi, Math.max(lo, v));

const B = Object.fromEntries(JOINTS.map((n, i) => [n, i]));
const SIDES = ['L', 'R'];
/** The bone a bone hangs on. */
const HUNG = (i) => [-1, 0, 1, 1, 1, 3, 4, 5, 6, 0, 0, 9, 10, 11, 12][i];

/**
 * How one of them stands as he was modelled, off his own joints: where each is,
 * the way each limb points, and the way his palms look.
 */
export function restOf(who) {
  const J = personData(who).joints;
  const rest = { who };
  for (const sd of SIDES) {
    const s = sd === 'L' ? 'l' : 'r';
    const S = v3(J[`upperarm_${s}`]), E = v3(J[`lowerarm_${s}`]), H = v3(J[`hand_${s}`]);
    const Hp = v3(J[`thigh_${s}`]), K = v3(J[`calf_${s}`]), A = v3(J[`foot_${s}`]);
    const mid = v3(J[`middle_01_${s}`]).add(v3(J[`ring_01_${s}`])).multiplyScalar(0.5);
    const along = mid.clone().sub(H).normalize();
    // Across the knuckles toward the thumb, and out of the palm.
    const across = v3(J[`index_01_${s}`]).sub(v3(J[`pinky_01_${s}`]));
    across.addScaledVector(along, -across.dot(along)).normalize();
    const palm = new THREE.Vector3().crossVectors(across, along).multiplyScalar(sd === 'L' ? -1 : 1);
    const third = new THREE.Vector3().crossVectors(along, across);
    rest[sd] = {
      S, E, H, Hp, K, A,
      up: E.clone().sub(S).normalize(), fore: H.clone().sub(E).normalize(),
      L1: E.distanceTo(S), L2: H.distanceTo(E),
      thigh: K.clone().sub(Hp), shin: A.clone().sub(K), palm,
      reach: mid.distanceTo(H),
      hand: new THREE.Quaternion().setFromRotationMatrix(new THREE.Matrix4().makeBasis(along, across, third)).invert(),
    };
  }
  rest.waist = v3(J.spine_01);
  rest.neck = v3(J.neck_01).lerp(v3(J.head), 0.35);
  rest.pelvis = v3(J.pelvis);
  // What he is hung on when nothing holds him up.
  const limbs = Object.fromEntries(SIDES.map((sd) => {
    const r = rest[sd];
    return [sd, { S: r.S, E: r.E, H: r.H, T: r.H.clone().addScaledVector(v3(J[`middle_01_${sd === 'L' ? 'l' : 'r'}`]).sub(r.H).normalize(), 0.13), P: r.Hp, K: r.K, A: r.A, O: new THREE.Vector3(r.A.x, 0.03, r.A.z + 0.15) }];
  }));
  rest.doll = { W: rest.waist, N: rest.neck, C: v3(J.head).add(new THREE.Vector3(0, 0.09, 0.02)), ...limbs };
  // Where the butt of his rifle goes when it is up: the pocket of his right shoulder.
  rest.pocket = new THREE.Vector3(-0.125, rest.R.S.y + 0.045, rest.R.S.z + 0.115);
  rest.at = [rest.pelvis, rest.waist, rest.neck, rest.L.S, rest.R.S, rest.L.E, rest.R.E, rest.L.H, rest.R.H, rest.L.Hp, rest.R.Hp, rest.L.K, rest.R.K, rest.L.A, rest.R.A];
  return rest;
}

// Scratch, reused every frame.
const _m = new THREE.Matrix4();
const _m2 = new THREE.Matrix4();
const _q = new THREE.Quaternion();
const _q2 = new THREE.Quaternion();
const _e = new THREE.Euler();
const _v = new THREE.Vector3();
const _a = new THREE.Vector3();
const _b = new THREE.Vector3();
const _c = new THREE.Vector3();
const _s1 = new THREE.Vector3(1, 1, 1);
const _zero = new THREE.Vector3(0, 0, 0);
const Y = new THREE.Vector3(0, 1, 0);
const X = new THREE.Vector3(1, 0, 0);
// The pose's own scratch: a few hundred men a frame, and nothing allocated
// for any of them.
const LEG_TH = [0, 0];
const LEG_BEND = [0, 0];
const KNEE = [new THREE.Vector3(), new THREE.Vector3()];
const BONE = JOINTS.map(() => new THREE.Matrix4());
const RIFLE = new THREE.Matrix4();
const HAND_Q = new THREE.Quaternion();
const PELVIS_Q = new THREE.Quaternion();
const V = Array.from({ length: 18 }, () => new THREE.Vector3());
const TORSO_Q = new THREE.Quaternion();
const HEAD_Q = new THREE.Quaternion();
const RIFLE_Q = new THREE.Quaternion();
const ARM_Q = new THREE.Quaternion();
const _none = new THREE.Vector3(0, 0, 0);
// How the rifle is held: the point his palm is on, the way his knuckles lie from his
// wrist, and the way his thumb's side looks, in the rifle's frame (+Z the muzzle, +Y up).
const grip = (at, along, across) => ({ at: v3(at), along: v3(along).normalize(), across: v3(across).normalize() });
export const GRIP = {
  stock: grip([-0.031, -0.02, 0.272], [0.22, -0.46, 0.86], [0.1, 0.86, 0.5]),
  fore: grip([-0.004, -0.012, 0.545], [-0.62, 0.12, 0.78], [0.74, 0.06, 0.62]),
  load: grip([0.0, 0.135, 0.44], [-0.5, -0.55, 0.45], [0.5, 0.1, 0.8]),
};
const _fr = new THREE.Frustum(), _ball = new THREE.Sphere(new THREE.Vector3(), 1.6);
/** Whether a man standing about a point is in the picture. */
function sight(camera) {
  if (!camera.isCamera) return () => true;
  camera.updateMatrixWorld();
  _fr.setFromProjectionMatrix(_m.multiplyMatrices(camera.projectionMatrix, camera.matrixWorldInverse.copy(camera.matrixWorld).invert()));
  return (x, y, z) => { _ball.center.set(x, y, z); return _fr.intersectsSphere(_ball); };
}
/** How far `from` must be turned about `axis` to look the way `to` does. */
const _t1 = new THREE.Vector3(), _t2 = new THREE.Vector3();
export function twistOf(from, to, axis) {
  _t1.copy(from).addScaledVector(axis, -from.dot(axis)).normalize();
  _t2.copy(to).addScaledVector(axis, -to.dot(axis)).normalize();
  return Math.atan2(_a.crossVectors(_t1, _t2).dot(axis), _t1.dot(_t2));
}
const WAIST_AT = new THREE.Vector3();

/** A rotation turning +Z to `dir`, keeping +Y as near up as it can. */
function aimQuat(dir, out) {
  _m2.lookAt(_zero, dir, Y);
  // lookAt points -Z at the target; the rifle points +Z.
  out.setFromRotationMatrix(_m2);
  _q2.setFromAxisAngle(Y, Math.PI);
  return out.multiply(_q2);
}

/**
 * Where his elbow goes, reaching from shoulder `S` to put his hand at `H`
 * with an upper arm of `L1` and a forearm of `L2`: bent away from `pole`.
 */
export function reach(S, H, L1, L2, pole, out) {
  _a.subVectors(H, S);
  let d = _a.length();
  d = clamp(d, Math.abs(L1 - L2) + 1e-3, L1 + L2 - 1e-3);
  _a.normalize();
  const along = (L1 * L1 - L2 * L2 + d * d) / (2 * d);
  const r = Math.sqrt(Math.max(0, L1 * L1 - along * along));
  _b.copy(pole).addScaledVector(_a, -pole.dot(_a)).normalize();
  out.copy(S).addScaledVector(_a, along).addScaledVector(_b, r);
  // And his hand, as far along as he can actually reach.
  return d;
}

/** A turn that lays a man's hand with its fingers along `along`, its thumb's side toward `across`. */
const _x = new THREE.Vector3(), _y = new THREE.Vector3(), _z = new THREE.Vector3();
export function handQuat(R, along, across, out) {
  // Leaves the way his knuckles lie in _x: see `knuckles`.
  _x.copy(along).normalize();
  _y.copy(across).addScaledVector(_x, -across.dot(_x)).normalize();
  _z.crossVectors(_x, _y);
  return out.setFromRotationMatrix(_m2.makeBasis(_x, _y, _z)).multiply(R.hand);
}

// Whose man he is, told by his cloth: ours in his own olive drab, the enemy's
// toward a cold field grey, so the two can be told apart at a glance.
const TINT = [new THREE.Color(1, 1, 1), new THREE.Color(0.80, 0.93, 1.28)];
const DEAD_TINT = [new THREE.Color(0.8, 0.76, 0.72), new THREE.Color(0.66, 0.72, 0.92)];

// ---------------------------------------------------------------------------
// Blood
// ---------------------------------------------------------------------------

const LEVEL = new THREE.Vector3(0, 1, 0);
const _n1 = new THREE.Vector3();
const _q3 = new THREE.Quaternion();
const BLOOD = [0.085, 0.0045, 0.004];
// What a man taken apart leaves about him, and what a torn belly does (gore.js has the shapes).
const _q4 = new THREE.Quaternion();
/** How far along (dx, dy, dz) from a point the wall of house `b` is, or 0. */
function intoHouse(world, b, x, y, z, dx, dy, dz) {
  const s = Math.sin(b.rot), k = Math.cos(b.rot), ax = x - b.x, az = z - b.z;
  const at = [k * ax - s * az, s * ax + k * az], way = [k * dx - s * dz, s * dx + k * dz], half = [b.w / 2, b.d / 2];
  let lo = 0, hi = 1e9;
  for (let i = 0; i < 2; i++) {
    if (Math.abs(way[i]) < 1e-6) { if (Math.abs(at[i]) > half[i]) return 0; continue; }
    const p = (-half[i] - at[i]) / way[i], q = (half[i] - at[i]) / way[i];
    lo = Math.max(lo, Math.min(p, q)); hi = Math.min(hi, Math.max(p, q));
  }
  if (lo >= hi || lo <= 0) return 0;
  const h = y + dy * lo - footing(world, x, z);
  return h > 0 && h < standingHeight(b, ruinOf(world, b.id)) ? lo : 0;
}
/** Point `k` of `p` kept `r` out of the houses `near`. */
function outOfHouses(world, near, p, k, r) {
  let hit = false;
  for (const { b } of near) {
    const s = Math.sin(b.rot), c = Math.cos(b.rot), dx = p[k] - b.x, dz = p[k + 2] - b.z, u = c * dx - s * dz, v = s * dx + c * dz;
    const gu = b.w / 2 + r - Math.abs(u), gv = b.d / 2 + r - Math.abs(v);
    if (gu <= 0 || gv <= 0 || ruinOf(world, b.id)?.c) continue;
    const U = gu < gv ? u + Math.sign(u) * gu : u, V = gu < gv ? v : v + Math.sign(v) * gv;
    p[k] = b.x + c * U + s * V; p[k + 2] = b.z - s * U + c * V;
    hit = true;
  }
  return hit;
}
// How thick each length of him is, for what strikes him; which of them the simulation's
// part of him may mean; and how broad he is where each comes away, in arms' breadths.
const THICK = [0.14, 0.145, 0.10, 0.055, 0.055, 0.045, 0.045, 0.035, 0.035, 0.085, 0.085, 0.062, 0.062, 0.05, 0.05];
const MEANT = [[2], [0, 1, 3, 4, 5, 6], [0, 1, 5, 6, 7, 8, 9, 10], [9, 10, 11, 12, 13, 14]];
const BROAD = [0, 2.3, 1.15, 1.05, 1.05, 0.85, 0.85, 0.62, 0.62, 1.55, 1.55, 1.15, 1.15, 0.85, 0.85];
const _inv = new THREE.Matrix4(), _p0 = new THREE.Vector3(), _p1 = new THREE.Vector3(), _way = new THREE.Vector3(), _hit = new THREE.Vector3();
const APART = ['coil', 'gut', 'gut', 'gut', 'liver', 'ribs', 'ribs', 'meat', 'meat', 'meat', 'meat', 'meat', 'meat', 'meat'];
const any = (a) => a[Math.floor(Math.random() * a.length)];

/** Blood in the air and on the ground, and what comes out of men: where it all is. What it looks like is gore.js. */
class Gore {
  constructor(scene, world) {
    this.world = world;
    this.stains = new Stains(scene);
    this.air = new Spray(scene);
    this.env = {
      g: [0, -9.8, 0], floor: (x, y, z) => footing(this.world, x, z), slope: (x, z) => this.slope(x, z, 0.15),
      land: (x, y, z, vx, vz) => {
        this.splash(x, z, 0.22 + Math.random() * 0.2, vx, vz);
        if (Math.random() < 0.6) this.pool(x, z, y, 0.10 + Math.random() * 0.12, 9);
      },
    };
    this.spilled = new Spilled(scene, this.env);
    this.offal = this.spilled.offal;
    this.mist = new Mist(scene);
    this.dropList = [];
  }

  /** Which way the ground faces there. A kerb or a wall's foot is not a slope. */
  slope(x, z, r) {
    const w = this.world;
    _n1.set(footing(w, x - r, z) - footing(w, x + r, z), 2 * r, footing(w, x, z - r) - footing(w, x, z + r)).normalize();
    return _n1.y > 0.72 ? _n1 : _n1.copy(LEVEL);
  }

  /** A splash where something wet struck the ground, going (vx, vz) when it did. */
  splash(x, z, size, vx = 0, vz = 0) {
    const sp = Math.hypot(vx, vz), low = sp > 2.2 && Math.random() < 0.75;
    this.stains.lay(x, footing(this.world, x, z), z, this.slope(x, z, 0.15), size * (low ? 1.7 : 1), size * (low ? 0.75 : 1),
      low ? Math.atan2(-vz, vx) : Math.random() * 6.283, any(low ? CAST : size < 0.2 ? SPOTS : SPLATS), 0.88 + Math.random() * 0.12);
  }

  /** A spurt of drops from a point, along a direction, `n` of them, `speed` m/s. */
  spurt(x, y, z, dx, dy, dz, n = 14, speed = 4, size = 0.012) {
    for (let k = 0; k < n; k++) {
      if (this.dropList.length >= 1200) this.dropList.shift();
      // Most of it close to the way the round went, and fine; a few drops heavy.
      const sp = speed * (0.25 + Math.random() * 1.1), wide = speed * (0.12 + Math.random() * 0.42), big = Math.random();
      this.dropList.push({
        x, y, z,
        vx: dx * sp + (Math.random() - 0.5) * wide * 1.6,
        vy: dy * sp + (Math.random() - 0.25) * wide,
        vz: dz * sp + (Math.random() - 0.5) * wide * 1.6,
        s: size * (0.35 + big * big * 1.1),
      });
    }
  }

  /** A puff of blood gone to mist, or of the dirt a round throws up. */
  puff(x, y, z, n = 6, size = 0.5, tint = BLOOD, dx = 0, dz = 0) { this.mist.puff(x, y, z, n, size, tint, dx, dz); }

  /** What was inside him thrown out from a point: `what` by name. */
  spill(x, y, z, dx, dz, what, speed = 5) { this.spilled.spill(x, y, z, dx, dz, what, speed); }

  /**
   * Blood driven the way (dx, dy, dz) from a point: on to the front of a house, if one stands
   * within a few metres that way. Answers how far off it is, or 0.
   */
  wall(x, y, z, dx, dy, dz, far = 3.2, wide = 0.42) {
    if (!this.world?.works?.cities?.length) return 0;
    let best = far;
    for (const { b } of buildingsAround(this.world, x, z, far)) {
      const t = intoHouse(this.world, b, x, y, z, dx, dy, dz);
      if (t > 0 && t < best) best = t;
    }
    if (best >= far) return 0;
    townThrown.add(_v.set(x, y, z), _a.set(dx, dy, dz), wide, best + 1.2);
    return best;
  }

  /** A pool of blood spreading on the ground to `r` metres over `secs`, begun `wait` seconds from now. */
  pool(x, z, y, r = 0.9, secs = 18, wait = 0) {
    const n = this.slope(x, z, Math.max(0.2, r * 0.6)), down = Math.hypot(n.x, n.z);
    // On a slope it runs down.
    this.stains.lay(x + n.x * r, y - (n.x * n.x + n.z * n.z) * r, z + n.z * r, n, r * (1.15 + down * 1.6), r * (1.15 - down * 0.5) * (0.75 + Math.random() * 0.4),
      down > 0.06 ? Math.atan2(-n.z, n.x) : Math.random() * 6.283, any(POOLS), 0.90, secs, wait);
  }

  update(dt, cam) {
    bloodClock(dt);
    // Drops.
    const drops = this.dropList;
    let n = 0;
    this.air.begin();
    for (let i = 0; i < drops.length; i++) {
      const p = drops[i];
      p.vy -= 9.8 * dt;
      p.x += p.vx * dt; p.y += p.vy * dt; p.z += p.vz * dt;
      if (p.y <= footing(this.world, p.x, p.z)) {
        // Half of them mark it; the least of them are lost in the grass.
        if (p.s > 0.006 && Math.random() < 0.6) this.splash(p.x, p.z, 0.05 + p.s * 8, p.vx, p.vz);
        continue;
      }
      this.air.put(p.x, p.y, p.z, p.vx, p.vy, p.vz, p.s);
      drops[n++] = p;
    }
    drops.length = n;
    this.air.end();
    // What came out of them.
    this.spilled.update(dt, cam);
    this.offal.end();
    this.stains.update();
    this.mist.update(dt);
  }

  dispose() { for (const o of [this.stains, this.air, this.spilled, this.mist]) o.dispose(); townThrown.clear(); }
}

// ---------------------------------------------------------------------------
// Tracer, flash and the round going in
// ---------------------------------------------------------------------------

class Rounds {
  constructor(scene) {
    this.scene = scene;
    const N = 400;
    const g = new THREE.BufferGeometry();
    g.setAttribute('position', new THREE.BufferAttribute(new Float32Array(N * 6), 3));
    g.setAttribute('color', new THREE.BufferAttribute(new Float32Array(N * 6), 3));
    this.lines = new THREE.LineSegments(g, new THREE.LineBasicMaterial({
      vertexColors: true, transparent: true, blending: THREE.AdditiveBlending, depthWrite: false,
    }));
    this.lines.frustumCulled = false;
    scene.add(this.lines);
    this.list = [];
    this.N = N;
  }

  fire(x, y, z, tx, ty, tz, mg) {
    if (this.list.length >= this.N) this.list.shift();
    const L = Math.hypot(tx - x, ty - y, tz - z) || 1;
    this.list.push({ x, y, z, dx: (tx - x) / L, dy: (ty - y) / L, dz: (tz - z) / L, L, t: 0, mg, flash: 0.06 });
  }

  update(dt) {
    const pos = this.lines.geometry.attributes.position;
    const col = this.lines.geometry.attributes.color;
    let n = 0;
    for (let i = this.list.length - 1; i >= 0; i--) {
      const r = this.list[i];
      r.t += dt;
      // 850 metres a second: the streak goes down the line and is gone.
      const head = Math.min(r.L, r.t * 850);
      const tail = Math.max(0, head - (r.mg ? 14 : 7));
      if (tail >= r.L) { this.list.splice(i, 1); continue; }
      pos.setXYZ(n * 2, r.x + r.dx * tail, r.y + r.dy * tail, r.z + r.dz * tail);
      pos.setXYZ(n * 2 + 1, r.x + r.dx * head, r.y + r.dy * head, r.z + r.dz * head);
      const k = r.mg ? 1 : 0.45;
      col.setXYZ(n * 2, 0, 0, 0);
      col.setXYZ(n * 2 + 1, 1.0 * k, 0.75 * k, 0.4 * k);
      n++;
    }
    this.lines.geometry.setDrawRange(0, n * 2);
    pos.needsUpdate = true;
    col.needsUpdate = true;
  }

  dispose() {
    this.scene.remove(this.lines);
    this.lines.geometry.dispose();
    this.lines.material.dispose();
  }
}

// ---------------------------------------------------------------------------
// The barracks
// ---------------------------------------------------------------------------

/** A Quonset hut: corrugated half-cylinder, end walls, a door, olive drab. */
function buildHut(team) {
  const g = new THREE.Group();
  const iron = new THREE.MeshLambertMaterial({ color: team === 0 ? 0x7d8456 : 0x6f7266, side: THREE.DoubleSide });
  const wall = new THREE.MeshLambertMaterial({ color: 0x6b6450 });
  const R = 4.3, L = 16;
  const shell = new THREE.CylinderGeometry(R, R, L, 18, 1, true, -Math.PI / 2, Math.PI);
  // Its axis along the hut, and the half of it that is the roof up.
  shell.rotateX(-Math.PI / 2);
  // Corrugations, in the shading.
  const p = shell.attributes.position;
  for (let i = 0; i < p.count; i++) {
    const a = Math.atan2(p.getX(i), p.getY(i));
    const k = 1 + 0.012 * Math.sin(a * 60);
    p.setX(i, p.getX(i) * k); p.setY(i, p.getY(i) * k);
  }
  shell.computeVertexNormals();
  const roof = new THREE.Mesh(shell, iron);
  roof.castShadow = true;
  roof.receiveShadow = true;
  g.add(roof);
  for (const s of [-1, 1]) {
    const end = new THREE.Mesh(new THREE.CircleGeometry(R, 18, 0, Math.PI).rotateZ(-Math.PI / 2).rotateZ(Math.PI / 2), wall);
    end.position.z = (s * L) / 2;
    if (s < 0) end.rotation.y = Math.PI;
    g.add(end);
  }
  const door = new THREE.Mesh(new THREE.BoxGeometry(1.6, 2.3, 0.2), new THREE.MeshLambertMaterial({ color: 0x3a3226 }));
  door.position.set(0, 1.15, L / 2 + 0.05);
  g.add(door);
  // The hut faces its men down its long axis; the frame turns it.
  g.userData.ruin = () => {
    roof.scale.set(1, 0.35, 1);
    iron.color.set(0x2a2723);
    wall.color.set(0x2a2622);
  };
  return g;
}

// ---------------------------------------------------------------------------
// The men
// ---------------------------------------------------------------------------

export class InfantryView {
  constructor(scene, world) {
    this.scene = scene;
    this.world = world;
    this.crowd = null;
    loadPeople(['soldier', 'garand']).then(() => this.muster(), (e) => console.warn('the men could not be fetched:', e.message));
    this.gore = new Gore(scene, world);
    this.rounds = new Rounds(scene);
    // Each man's own animation state, by his id.
    this.anim = new Map();
    this.dead = [];
    this.huts = new Map();
    this.hide = 0;
    this.time = 0;
  }

  /**
   * His model is in: the crowd he is drawn in. Asked for again every so often
   * by sync() until it is, if it could not be fetched.
   */
  muster() {
    if (this.crowd || this.gone || !peopleReady(['soldier', 'garand'])) return;
    this.rest = restOf('soldier');
    this.crowd = new Crowd(this.scene, 'soldier', ROOM);
    this.rifles = new Rifles(this.scene, ROOM);
    // His skin, and which bone each point of it is on, for where he is hit.
    const D = new Doll(this.rest.doll), P = (n) => D.home[D.at[n]];
    this.body = { ...pointsOf('soldier'), lie: D.ends.map(([a, b], i) => (i ? [P(a), P(b)] : [P('W'), P('PL').clone().add(P('PR')).multiplyScalar(0.5)])) };
  }

  /**
   * One man's pose, as the matrices of his fifteen bones (BONE) and his rifle
   * (RIFLE; answers whether he has one). `p` is what the simulation says of him;
   * `a` is his animation state.
   */
  pose(p, a, rest) {
    const crouch = a.crouch, run = a.run, air = a.air, aim = a.aim;
    // His legs: a stride whose length and lift go with his pace.
    const amp = lerp(lerp(0.42, 0.85, run), 0.32, crouch) * a.moving;
    const base = lerp(0, 0.75, crouch * (1 - a.kneel));
    const kb0 = lerp(0.08, 1.05, crouch * (1 - a.kneel));
    const kbA = lerp(0.55, 1.25, run) * a.moving;
    for (let k = 0; k < 2; k++) {
      const sd = SIDES[k];
      const ph = a.phase + (k ? Math.PI : 0);
      let th = -amp * Math.sin(ph) - base;
      let bend = kb0 + kbA * Math.max(0, Math.cos(ph));
      // Hit in that leg he keeps his weight off it.
      if (a.limp === sd) { th *= 0.5; bend = bend * 0.5 + 0.22; }
      // Down on one knee to shoot: the right knee on the ground, the left up.
      if (a.kneel > 0) {
        th = lerp(th, sd === 'R' ? -0.15 : -1.3, a.kneel);
        bend = lerp(bend, sd === 'R' ? 2.05 : 1.45, a.kneel);
      }
      if (air > 0) {
        th = lerp(th, sd === 'L' ? -0.75 : -0.25, air);
        bend = lerp(bend, sd === 'L' ? 1.2 : 0.7, air);
      }
      LEG_TH[k] = th;
      LEG_BEND[k] = bend;
    }
    // How low his hips go to keep his lowest foot -- or his knee, kneeling --
    // on the ground.
    let low = Infinity;
    for (let k = 0; k < 2; k++) {
      const R = rest[SIDES[k]];
      _q.setFromAxisAngle(X, LEG_TH[k]);
      KNEE[k].copy(R.thigh).applyQuaternion(_q).add(R.Hp);
      _q2.setFromAxisAngle(X, LEG_TH[k] + LEG_BEND[k]);
      _b.copy(R.shin).applyQuaternion(_q2).add(KNEE[k]);
      low = Math.min(low, _b.y - R.A.y, KNEE[k].y - 0.075);
    }
    const drop = (air > 0 ? lerp(-low, 0.1, air) : -low) - (a.limp ? 0.07 * a.moving * Math.max(0, Math.sin(a.phase + (a.limp === 'R' ? Math.PI : 0))) : 0);
    // His body: leaning into a run, over his rifle crouched, and turned at
    // the waist toward where he is looking.
    const lean = lerp(lerp(0.04, lerp(0.16, 0.32, a.sprint), run), 0.28, crouch * (1 - aim * 0.5)) - aim * 0.04;
    const twist = clamp(a.twist, -0.9, 0.9);
    // Shooting he stands half sideways to it, his left shoulder toward the enemy.
    const blade = -0.55 * aim;
    // And jolted by what has just struck him.
    const J = a.jolt;
    const torsoQ = TORSO_Q.setFromEuler(J ? _e.set(lean + J[0], twist + blade + J[1], J[2] + (a.limp ? (a.limp === 'L' ? -0.07 : 0.07) * a.moving : 0), 'YXZ') : _e.set(lean, twist + blade, 0, 'YXZ'));
    const waist = WAIST_AT.copy(rest.waist);
    waist.y += drop + (a.moving > 0.1 ? Math.abs(Math.sin(a.phase)) * 0.03 * run : 0);
    // A point on his body, carried with his waist as it leans and turns.
    const T = (pt, out) => out.copy(pt).sub(rest.waist).applyQuaternion(torsoQ).add(waist);
    // A bone turned by `q` about its joint, that joint now at `pos`; or gone, and
    // all that hung on it drawn in to there.
    const put = (bone, pos, q, gone) => {
      const i = B[bone], m = BONE[i], at = rest.at[i];
      m.compose(pos, q, gone ? _none : _s1);
      if (!gone) {
        const e = m.elements;
        e[12] -= e[0] * at.x + e[4] * at.y + e[8] * at.z;
        e[13] -= e[1] * at.x + e[5] * at.y + e[9] * at.z;
        e[14] -= e[2] * at.x + e[6] * at.y + e[10] * at.z;
      }
      m.premultiply(a.matrix);
    };
    put('torso', waist, torsoQ);
    // His hips go a third of the way with his body, about his waist.
    PELVIS_Q.setFromEuler(_e.set(lean * 0.35, twist * 0.2 + blade * 0.35, 0, 'YXZ'));
    put('pelvis', _v.copy(rest.pelvis).sub(rest.waist).applyQuaternion(PELVIS_Q).add(waist), PELVIS_Q);
    // His head follows his eyes up and down, a little.
    HEAD_Q.copy(torsoQ).multiply(_q2.setFromAxisAngle(X, clamp(-a.pitch * 0.6 - lean * 0.6, -0.6, 0.5)));
    // Aiming, it comes round to the sights and down onto the stock.
    if (aim > 0) HEAD_Q.slerp(_q2.setFromEuler(_e.set(0.2 - a.pitch, twist - 0.06, 0.2, 'YXZ')), aim);
    put('head', T(rest.neck, V[0]), HEAD_Q, a.noHead);
    // The legs.
    for (let k = 0; k < 2; k++) {
      const sd = SIDES[k], off = a.noLeg === sd;
      const hip = V[1].copy(rest[sd].Hp);
      hip.y += drop;
      put(`thigh${sd}`, hip, _q2.setFromAxisAngle(X, LEG_TH[k]), off);
      const knee = off ? hip : V[2].copy(KNEE[k]).setY(KNEE[k].y + drop);
      const leg = LEG_TH[k] + LEG_BEND[k];
      put(`shin${sd}`, knee, _q2.setFromAxisAngle(X, leg), off);
      const ankle = off ? hip : V[16].copy(rest[sd].shin).applyQuaternion(_q2).add(knee);
      // His foot: flat when it is on the ground, trailing after his shin as it comes up.
      const lift = off ? 0 : clamp((ankle.y - rest[sd].A.y) / 0.16, 0, 1);
      const foot = Math.max(-0.35, leg * lerp(lift * 0.8, 1, a.splay ? 1 : 0)) - 0.25 * a.moving * (1 - lift) * Math.max(0, -LEG_TH[k] - base) + 0.3 * air;
      put(`foot${sd}`, ankle, _q2.setFromAxisAngle(X, foot), off);
    }
    // The rifle: up at his right shoulder along his line of sight when he is
    // aiming, carried across his chest otherwise.
    const pitch = a.pitch;
    const aimDir = V[3].set(Math.sin(twist) * Math.cos(pitch), Math.sin(pitch), Math.cos(twist) * Math.cos(pitch));
    const pocket = T(rest.pocket, V[4]);
    const portDir = V[5].set(0.42, lerp(0.62, 0.5, a.reload), 0.66).normalize().applyQuaternion(torsoQ);
    const portButt = T(V[6].set(-0.17, lerp(0.98, 1.05, a.reload), 0.24), V[6]);
    const dir = portDir.lerp(aimDir, aim).normalize();
    const butt = portButt.lerp(pocket, aim);
    // Its middle line at the butt is a hand's breadth under his shoulder's pocket.
    const armed = !a.dropped;
    aimQuat(dir, RIFLE_Q);
    if (armed) RIFLE.compose(butt, RIFLE_Q, _s1).premultiply(a.matrix);
    // And his arms, reaching for it.
    for (let k = 0; k < 2; k++) {
      const sd = k ? 'L' : 'R';
      const side = k ? 1 : -1;
      const R = rest[sd];
      const off = a.noArm === sd;
      const S = T(R.S, V[9]);
      const pole = V[10].set(side * 0.7, -1, -0.35).applyQuaternion(torsoQ);
      const hold = armed && !a.splay;
      let target = V[7];
      if (hold) {
        // Where his wrist goes, and how his hand lies, in the rifle's own frame.
        const g = k ? (a.reload > 0.5 ? GRIP.load : GRIP.fore) : GRIP.stock;
        target.copy(g.at).applyQuaternion(RIFLE_Q).add(butt);
        handQuat(R, V[14].copy(g.along).applyQuaternion(RIFLE_Q), V[15].copy(g.across).applyQuaternion(RIFLE_Q), HAND_Q);
        target.addScaledVector(_x, -R.reach);
      } else target = V[11].set(side * 0.42, -0.18, 0.12).applyQuaternion(torsoQ).add(S);
      const E = V[12];
      reach(S, target, R.L1, R.L2, pole, E);
      _a.subVectors(E, S).normalize();
      put(`uarm${sd}`, S, ARM_Q.setFromUnitVectors(R.up, _a), off);
      _b.subVectors(target, E).normalize();
      const wrist = V[17].copy(E).addScaledVector(_b, R.L2);
      ARM_Q.setFromUnitVectors(R.fore, _b);
      // Unarmed his palms look in at his thighs; armed they lie as they hold.
      if (!hold) {
        V[14].copy(R.palm).applyQuaternion(ARM_Q);
        V[15].set(-side, 0, -0.25).applyQuaternion(torsoQ);
        HAND_Q.setFromAxisAngle(_b, twistOf(V[14], V[15], _b) * 0.85).multiply(ARM_Q);
      }
      // His forearm turns half of what his hand turns about it.
      V[14].copy(R.palm).applyQuaternion(ARM_Q);
      V[15].copy(R.palm).applyQuaternion(HAND_Q);
      _q2.setFromAxisAngle(_b, twistOf(V[14], V[15], _b) * 0.5);
      put(`farm${sd}`, off ? S : E, ARM_Q.premultiply(_q2), off);
      put(`hand${sd}`, off ? S : wrist, HAND_Q, off);
    }
    return armed;
  }

  /** The ragged end where a limb came away: at `at` on what `m` carries, facing `way`, `k` times an arm's breadth. */
  torn(m, at, way, k, d) {
    _m2.compose(at, _q3.setFromUnitVectors(LEVEL, way), k > 2 ? _c.set(k * 0.92, 0.9, k * 0.68) : _c.setScalar(k)).premultiply(m);
    this.gore.offal.put('stump', _m2, d);
  }

  /** A man hit and still going: it soaks through his clothes, and he leaves a trail of it. */
  bleed(a, p, dt) {
    soakOn(a.wounds, dt, 10);
    if (a.jolt) {
      // It rocks him, and he comes back up from it.
      let live = 0;
      for (let c = 0; c < 3; c++) { a.jv[c] += (-130 * a.jolt[c] - 13 * a.jv[c]) * Math.min(dt, 0.03); a.jolt[c] += a.jv[c] * Math.min(dt, 0.03); live += Math.abs(a.jolt[c]) + Math.abs(a.jv[c]); }
      if (live < 0.002 && !a.limp) a.jolt = null;
    }
    a.drip = (a.drip ?? 0.4) - dt * (0.5 + a.moving);
    if (a.drip > 0 || a.loses <= 0) return;
    a.drip = 0.35 + Math.random() * 0.5;
    a.loses--;
    this.gore.splash(p.x + (Math.random() - 0.5) * 0.3, p.z + (Math.random() - 0.5) * 0.3, 0.05 + Math.random() * 0.07);
  }

  /**
   * Where on him, posed as `M` has his bones, a round going (dx, dy, dz) through (x, y, z) struck:
   * `{ bone, in, out }`, in and out as he was modelled, each on his own skin. `part` as the simulation has it.
   */
  struck(M, part, x, y, z, dx, dy, dz) {
    const D = this.body, d = _way.set(dx, dy, dz);
    if (d.lengthSq() < 1e-4) d.set(0, 0, 1);
    d.normalize();
    const meant = MEANT[part] || MEANT[1];
    let bone = meant[0], best = Infinity;
    _hit.copy(D.lie[bone][0]).applyMatrix4(M[bone]);
    for (const i of meant) {
      const [a, b] = D.lie[i];
      _p0.copy(a).applyMatrix4(M[i]); _p1.copy(b).applyMatrix4(M[i]).sub(_p0);
      // The nearest the round's line comes to that length of him.
      _a.set(x, y, z).sub(_p0);
      const bb = _p1.dot(_p1), bd = _p1.dot(d), ab = _a.dot(_p1), ad = _a.dot(d), den = bb - bd * bd;
      const t = clamp(den > 1e-6 ? (ab - ad * bd) / den : 0.5, 0, 1);
      _b.copy(_p0).addScaledVector(_p1, t);
      _c.set(x, y, z).addScaledVector(d, _b.x * d.x + _b.y * d.y + _b.z * d.z - x * d.x - y * d.y - z * d.z).sub(_b);
      const off = Math.max(0, _c.length() - THICK[i]);
      if (off < best) { best = off; bone = i; _hit.copy(_b).add(_c.clampLength(0, THICK[i] * 0.8)); }
    }
    _inv.copy(M[bone]).invert();
    const side = (s) => skinNear(this.body, bone, _v.copy(_hit).addScaledVector(d, s * THICK[bone]).applyMatrix4(_inv), new THREE.Vector3());
    return { bone, in: side(-1), out: side(1) };
  }

  /** The dead man `c` let go of: his own weight has him from here. */
  fell(c) {
    const ev = c.ev, a = c.a, R = this.rest, wide = c.hot;
    a.dropped = false;
    _q.setFromAxisAngle(Y, a.h ?? ev.h ?? 0);
    a.matrix.compose(_v.set(ev.x, ev.y, ev.z), _q, _s1);
    this.pose(a.last || {}, a, R);
    // His rifle goes out of his hands and lies where it comes down.
    c.gun = { p: new THREE.Vector3(), q: new THREE.Quaternion(), v: new THREE.Vector3(c.ux * 0.6 + (Math.random() - 0.5) * 1.6, (ev.g ? 2.5 : 0.2) + Math.random() * 0.7, c.uz * 0.6 + (Math.random() - 0.5) * 1.6), w: (Math.random() - 0.5) * 7, still: false };
    RIFLE.decompose(c.gun.p, c.gun.q, _b);
    a.dropped = true;
    const going = (a.last?.sp || 0) * 0.9, h = a.last?.h ?? ev.h ?? 0;
    const D = c.doll = new Doll(R.doll).stand((i) => BONE[i], _c.set(Math.sin(h) * going, 0, Math.cos(h) * going));
    c.near = this.world?.works?.cities?.length ? buildingsAround(this.world, ev.x, ev.z, 7) : [];
    c.env = { ...this.gore.env, side: c.near.length ? (p, k, r) => outOfHouses(this.world, c.near, p, k, r) : null };
    const hx = ev.hx ?? ev.x, hy = ev.hy ?? ev.y + 1.2, hz = ev.hz ?? ev.z;
    if (!ev.g) {
      const at = this.struck(BONE, ev.p, hx, hy, hz, c.ux, (ev.dy || 0), c.uz), head = at.bone === 2, core = at.bone < 2;
      mark(c.wounds, at.in, head ? 0.013 : 0.009, core ? 0.13 : 0.09);
      // Out of the other side of him it takes more with it.
      c.main = mark(c.wounds, at.out, head ? 0.046 : core ? 0.026 + Math.random() * 0.012 : 0.022, core ? 0.30 : 0.2);
      c.mainBone = at.bone;
      D.strike(hx, hy, hz, c.ux * 2.6, 0.4, c.uz * 2.6, 0.55);
      // Which way he goes over is his own: thrown back by it, pitched on his face, round and down
      // on his side, or his legs go and he drops where he stood.
      const how = Math.random(), turn = how < 0.42 ? (Math.random() - 0.5) * 0.9 : how < 0.62 ? Math.PI + (Math.random() - 0.5) * 1.1 : (Math.random() < 0.5 ? 1 : -1) * (1.1 + Math.random() * 0.9);
      const cs = Math.cos(turn), sn = Math.sin(turn);
      D.lax = 1.6 + Math.random() * 5;
      if (how < 0.9) D.topple(c.ux * cs - c.uz * sn, c.ux * sn + c.uz * cs, 1.0 + Math.random() * 1.3, (Math.random() - 0.5) * 5);
      else D.topple(sn, cs, 0.3, (Math.random() - 0.5) * 3);
      if (c.open) {
        const w = skinNear(this.body, 1, _v.set(0.02, R.waist.y + 0.05, 0.14), new THREE.Vector3());
        mark(c.wounds, w, 0.058, 0.3);
        this.guts(c, 1, w, 2);
      }
    } else {
      // Taken apart, at whichever joints it took him by.
      const cuts = [];
      if (Math.random() < 0.5) cuts.push('head');
      for (const s of SIDES) {
        if (Math.random() < 0.55) cuts.push(any(['uarm', 'farm', 'farm', 'hand']) + s);
        if (Math.random() < 0.5) cuts.push(any(['thigh', 'shin', 'shin', 'foot']) + s);
      }
      if (Math.random() < 0.28) cuts.push('torso');
      while (cuts.length < 2) { const n = any(['head', 'uarmL', 'uarmR', 'farmL', 'farmR', 'thighL', 'thighR', 'shinL', 'shinR']); if (!cuts.includes(n)) cuts.push(n); }
      for (const n of cuts) D.cut(n);
      D.burst(ev.x - c.ux * 0.9, ev.y + 0.1, ev.z - c.uz * 0.9, 9 * wide, 3.4);
      for (const n of cuts) if (n !== 'torso') D.fling(n, c.ux * 4 + (Math.random() - 0.5) * 7, 2.5 + Math.random() * 5, c.uz * 4 + (Math.random() - 0.5) * 7, 18);
      // The burst's own side of him is torn open.
      for (let k = 0; k < 3; k++) {
        const at = this.struck(BONE, 1, ev.x + (Math.random() - 0.5) * 0.3, ev.y + 0.95 + Math.random() * 0.45, ev.z + (Math.random() - 0.5) * 0.3, c.ux, 0.1, c.uz);
        mark(c.wounds, at.in, 0.03 + Math.random() * 0.045, 0.2 + Math.random() * 0.14);
      }
      const belly = skinNear(this.body, 1, _v.set(0, R.waist.y + 0.04, 0.14), new THREE.Vector3());
      this.guts(c, 1, belly, cuts.includes('torso') ? 4 : 2);
    }
    // Every cut end pumps till there is no more to come.
    c.jets = [...D.cuts].flatMap((i) => [[HUNG(i), 1], [i, -1]].map(([bone, s]) => ({ bone, at: D.home[D.at[D.ends[i][0]]], way: D.home[D.at[D.ends[i][1]]].clone().sub(D.home[D.at[D.ends[i][0]]]).normalize().multiplyScalar(s), left: (s > 0 ? 5 : 1.6) + Math.random() * 2, beat: Math.random(), hard: s > 0 ? 1 : 0.35 })));
    if (c.main) c.jets.push({ bone: c.mainBone, at: new THREE.Vector3(c.main.x, c.main.y, c.main.z), way: null, left: 4, beat: 0, hard: 0.35 });
    D.touch = (i, v) => { if (v > 2.2 && (ev.g || Math.random() < 0.3)) this.gore.splash(D.p[i * 3], D.p[i * 3 + 2], 0.1 + Math.random() * 0.14, D.v[i * 3], D.v[i * 3 + 2]); };
    c.pieces = null;
    c.t = 0;
  }

  /** Gut hanging out of him at a wound on bone `i`, `n` lengths of it. */
  guts(c, i, at, n) {
    const D = c.doll;
    for (let k = 0; k < n; k++) {
      const from = at.clone().add(_v.set((Math.random() - 0.5) * 0.07, (Math.random() - 0.5) * 0.05, -0.02));
      const hold = (out) => { if (!this.dead.includes(c)) return false; const m = c.pieces?.find((q) => q.bones.includes(i))?.m[i]; return m ? out.copy(from).applyMatrix4(m) : out.copy(from).applyMatrix4(c.first); };
      c.first = BONE[i].clone();
      hold(_p0);
      this.gore.spilled.ropes.add(_p0.x, _p0.y, _p0.z, D.v[0] + c.ux, D.v[1], D.v[2] + c.uz, 0.4 + Math.random() * 0.5, hold);
    }
  }

  /** One of the dead, a frame on. */
  lies(c, dt, d) {
    const D = c.doll, G = this.gore;
    if (D.step(dt, c.env) || !c.pieces) {
      D.lie();
      // The same pieces while nothing more has come off him.
      if (!c.pieces || c.pieces.length !== D.pieces.length) c.pieces = D.pieces.map((p) => ({ ...p, m: PARTS.map(() => new THREE.Matrix4()), root: D.start(p.bones[0]) }));
      for (const p of c.pieces) D.pose(p, p.m);
      if (c.main && D.age > 0.3 && !c.pooled) {
        // Dragged over the ground, it smears.
        this.onHim(c, c.mainBone, c.main, _hit);
        const l = c.smear;
        if (!l) c.smear = _hit.clone();
        else if (Math.hypot(_hit.x - l.x, _hit.z - l.z) > 0.16 && _hit.y - footing(this.world, _hit.x, _hit.z) < 0.16) { G.splash(_hit.x, _hit.z, 0.16, (_hit.x - l.x) * 20, (_hit.z - l.z) * 20); l.copy(_hit); }
      }
    }
    if (!c.gun.still) {
      const g = c.gun, y = footing(this.world, g.p.x, g.p.z) + 0.035;
      g.v.y -= 9.8 * dt;
      g.p.addScaledVector(g.v, dt);
      if (g.p.y > y) g.q.premultiply(_q.setFromAxisAngle(Y, g.w * dt)).premultiply(_q2.setFromAxisAngle(X, g.w * 0.4 * dt));
      else {
        // On its side, and it slides to a stop.
        g.p.y = y;
        g.v.y = 0; g.v.multiplyScalar(Math.exp(-7 * dt));
        _a.set(0, 0, 1).applyQuaternion(g.q);
        _q2.setFromAxisAngle(Y, Math.atan2(_a.x, _a.z)).multiply(_q4.setFromAxisAngle(_c.set(0, 0, 1), Math.PI / 2));
        g.q.slerp(_q2, 1 - Math.exp(-14 * dt));
        g.t = (g.t || 0) + dt;
        g.still = g.t > 1;
      }
    }
    soakOn(c.wounds, dt, 7);
    if (c.jets.length && d < 90) {
      let n = 0;
      for (const j of c.jets) {
        j.left -= dt; j.beat += dt * 1.7;
        if (j.left <= 0) continue;
        c.jets[n++] = j;
        // With each beat, weaker each time.
        const push = Math.max(0, Math.sin(j.beat * 6.283)) * Math.min(1, j.left / 3);
        if (push < 0.25 || Math.random() > dt * 45) continue;
        this.onHim(c, j.bone, j.at, _hit);
        const m = c.pieces.find((q) => q.bones.includes(j.bone))?.m[j.bone];
        if (!m) continue;
        if (j.way) _way.copy(j.way).transformDirection(m); else _way.set(0, 0.4, 0);
        G.spurt(_hit.x, _hit.y, _hit.z, _way.x, _way.y + 0.15, _way.z, j.hard > 0.5 ? 4 : 2, 2.6 * push * (0.4 + j.hard), 0.010);
      }
      c.jets.length = n;
    }
    // The pool comes from under where he is hit, once he is down, and goes on coming.
    if (!c.pooled && (D.asleep || D.age > 1.6)) {
      c.pooled = true;
      const from = c.main ? [[c.mainBone, c.main]] : [];
      for (const i of D.cuts) for (const b of [HUNG(i), i]) from.push([b, D.home[D.at[D.ends[i][0]]]]);
      from.slice(0, 7).forEach(([b, at], k) => {
        this.onHim(c, b, at, _hit);
        G.pool(_hit.x, _hit.z, footing(this.world, _hit.x, _hit.z), (k && c.main ? 0.2 : c.main ? 0.5 : 0.22) + Math.random() * 0.3, 14 + Math.random() * 24);
      });
    }
  }

  /** Where a place on bone `i` of him, as he was modelled, is now. */
  onHim(c, i, at, out) {
    const m = c.pieces?.find((q) => q.bones.includes(i))?.m[i];
    return m ? out.copy(at).applyMatrix4(m) : out.set(c.x, c.y + 0.3, c.z);
  }

  /** And drawn: each piece of him, and its torn ends. */
  drawDead(c, coat, d, cam) {
    const D = c.doll;
    for (const p of c.pieces) {
      const k = p.root * 3, far = c.pieces.length > 1 ? Math.hypot(D.p[k] - cam.x, D.p[k + 1] - cam.y, D.p[k + 2] - cam.z) : d;
      if (p.bones.length < 4 && far > 225) continue;
      const set = this.crowd.cut(far);
      if (!set) continue;
      this.crowd.put(set, p.m, coat, c.wounds);
      if (far > 120) continue;
      for (const i of p.cuts) {
        const at = D.home[D.at[D.ends[i][0]]], own = p.bones.includes(i);
        _a.copy(D.home[D.at[D.ends[i][1]]]).sub(at).normalize();
        this.torn(p.m[own ? i : HUNG(i)], at, own ? _a.negate() : _a, BROAD[i], far);
      }
    }
    const set = this.crowd.cut(d);
    if (set) this.rifles.put(set.k, _m.compose(c.gun.p, c.gun.q, _s1));
  }

  /** Put him in the crowd as posed, `d` metres off. Answers his fineness, or -1. */
  draw(d, armed, coat, wounds) {
    const set = this.crowd.cut(d);
    if (!set) return -1;
    this.crowd.put(set, BONE, coat, wounds);
    if (armed) this.rifles.put(set.k, RIFLE);
    return set.k;
  }

  /**
   * Draw the men. `list` is every soldier as the screen has him this frame
   * (interpolated): `{ i, tm, x, y, z, h, yaw, pitch, f, sp }`. `team` is the
   * viewer's side, `camera` where he is looking from, `own` the id of the man
   * the player has in hand, if any (drawn without his head, the camera being
   * in it, when `firstPerson`).
   */
  sync(list, dt, camera, team = 0, own = 0, firstPerson = false) {
    this.time += dt;
    this.gore.offal.begin();
    const cam = camera.position;
    if (!this.crowd) this.muster();
    const ready = !!this.crowd;
    if (ready) { this.crowd.begin(); this.rifles.begin(); }
    // Out of the picture he is not drawn, unless he is near enough to throw a shadow in it.
    const inView = sight(camera);
    const seen = new Set();
    for (let p of list) {
      seen.add(p.i);
      let a = this.anim.get(p.i);
      if (!a) {
        a = { phase: Math.random() * 6, crouch: 0, kneel: 0, run: 0, sprint: 0, air: 0, aim: 0, reload: 0, moving: 0, twist: 0, pitch: 0, matrix: new THREE.Matrix4(), last: p };
        this.anim.set(p.i, a);
      }
      a.last = p;
      const f = p.f || 0;
      const k = 1 - Math.exp(-dt * 9);
      // He turns, rather than snapping round to every new heading the
      // snapshots have for him: a man changing direction takes a moment.
      if (a.h === undefined) a.h = p.h;
      else {
        const dh = Math.atan2(Math.sin(p.h - a.h), Math.cos(p.h - a.h));
        a.h += dh * Math.min(1, dt * 16);
      }
      p = { ...p, h: a.h };
      a.last = p;
      const sp = Math.abs(p.sp || 0);
      a.moving += ((sp > 0.25 ? 1 : 0) - a.moving) * k;
      a.run += ((sp > 2.4 ? 1 : 0) - a.run) * k;
      a.sprint += ((f & 2 ? 1 : 0) - a.sprint) * k;
      a.crouch += ((f & 1 ? 1 : 0) - a.crouch) * k;
      // On one knee when he is down and not going anywhere.
      a.kneel += ((f & 1 && sp < 0.4 ? 1 : 0) - a.kneel) * k * 0.7;
      a.air += ((f & 4 ? 1 : 0) - a.air) * Math.min(1, dt * 14);
      const aiming = (f & 32) || ((f & 128) && !(f & 2));
      a.aim += ((aiming && !(f & 16) && !(f & 2) ? 1 : 0) - a.aim) * Math.min(1, dt * 7);
      a.reload += ((f & 16 ? 1 : 0) - a.reload) * k;
      a.phase += dt * (sp / 1.45) * Math.PI * (1 + a.run * 0.15);
      a.twist = Math.atan2(Math.sin(p.yaw - p.h), Math.cos(p.yaw - p.h));
      a.pitch = p.pitch || 0;
      a.noHead = firstPerson && p.i === own;
      // Through his own eyes his rifle and hands are drawn in front of the
      // camera (fps.js), and the rest of him is not in view.
      if (a.noHead && this.ownInHand) continue;
      const d = Math.hypot(p.x - cam.x, p.y - cam.y, p.z - cam.z);
      if (d > FAR_OUT) continue;
      _q.setFromAxisAngle(Y, p.h);
      a.matrix.compose(_v.set(p.x, p.y, p.z), _q, _s1);
      if (!ready || (d > 25 && !inView(p.x, p.y + 0.9, p.z))) continue;
      const armed = this.pose(p, a, this.rest);
      if (a.wounds) this.bleed(a, p, dt);
      this.draw(d, armed, TINT[p.tm === team ? 0 : 1], a.wounds);
    }
    for (const id of this.anim.keys()) if (!seen.has(id) && !this.dead.some((c) => c.id === id)) this.anim.delete(id);
    // The dead, as they fall and where they lie.
    let busy = 0, fresh = 0;
    this.turn = (this.turn || 0) + 1;
    for (const c of this.dead) {
      c.t += dt;
      if (!ready) continue;
      if (!c.doll) {
        // A shell among a crowd: a few of them a frame, the rest as they stood until their turn.
        if (++fresh > 5 && c.a.last) {
          _q.setFromAxisAngle(Y, c.a.h || 0);
          c.a.matrix.compose(_v.set(c.x, c.y, c.z), _q, _s1);
          this.pose(c.a.last, c.a, this.rest);
          this.draw(Math.hypot(c.x - cam.x, c.y - cam.y, c.z - cam.z), true, DEAD_TINT[c.tm === team ? 0 : 1], c.wounds);
          continue;
        }
        this.fell(c);
      }
      const at = c.doll.p, d = Math.hypot(at[0] - cam.x, at[1] - cam.y, at[2] - cam.z);
      // A great many falling at once take it in turns, the furthest first to wait.
      if (!c.doll.asleep) busy++;
      c.owed = (c.owed || 0) + dt;
      if (c.doll.asleep || busy < 40 || !c.pieces || (this.turn + c.id) % 3 === 0) { this.lies(c, Math.min(c.owed, 0.05), d); c.owed = 0; }
      if (d > FAR_OUT || (d > 25 && !inView(at[0], at[1], at[2]))) continue;
      this.drawDead(c, DEAD_TINT[c.tm === team ? 0 : 1], d, cam);
    }
    if (ready) { this.crowd.end(); this.rifles.end(); }
    this.gore.update(dt, cam);
    this.rounds.update(dt);
  }

  /** The barracks off the snapshot: `[id, team, x, z, h, alive]`. */
  barracks(list, team) {
    for (const [id, tm, x, z, h, alive] of list || []) {
      let hut = this.huts.get(id);
      if (!hut) {
        hut = buildHut(tm === team ? 0 : 1);
        hut.position.set(x, footing(this.world, x, z), z);
        hut.rotation.y = h;
        this.scene.add(hut);
        this.huts.set(id, hut);
      }
      if (!alive && !hut.userData.ruined) { hut.userData.ruined = true; hut.userData.ruin(); }
    }
  }

  // ------------------------------------------------------------- events --

  /** A rifle or a machine gun fired: the streak down the line, and what it hit. */
  shot(ev) {
    this.rounds.fire(ev.x, ev.y, ev.z, ev.tx, ev.ty, ev.tz, !!ev.g);
    if (ev.k !== 1 && ev.tx !== undefined) {
      // Into one of the dead: he jerks to it, and shows it.
      for (const c of this.dead) {
        if (!c.pieces || Math.abs(c.doll.p[0] - ev.tx) > 1.6 || Math.abs(c.doll.p[2] - ev.tz) > 1.6) continue;
        const D = c.doll, i = D.live.find((q) => Math.hypot(D.p[q * 3] - ev.tx, D.p[q * 3 + 1] - ev.ty, D.p[q * 3 + 2] - ev.tz) < D.r[q] + 0.16);
        if (i === undefined) continue;
        const l = Math.hypot(ev.tx - ev.x, ev.ty - ev.y, ev.tz - ev.z) || 1, dx = (ev.tx - ev.x) / l, dy = (ev.ty - ev.y) / l, dz = (ev.tz - ev.z) / l;
        D.strike(ev.tx, ev.ty, ev.tz, dx * 1.6, 0.5, dz * 1.6, 0.4);
        const whole = c.pieces.find((q) => q.bones.includes(1));
        if (whole.bones.length > 9) mark(c.wounds, this.struck(whole.m, 1, ev.tx, ev.ty, ev.tz, dx, dy, dz).in, 0.010, 0.1);
        this.gore.spurt(ev.tx, ev.ty + 0.05, ev.tz, -dx * 0.4, 0.5, -dz * 0.4, 8, 2);
        return;
      }
    }
    if (ev.k === 2) {
      // Dirt kicked up.
      this.gore.puff(ev.tx, ev.ty + 0.1, ev.tz, 3, 0.35, [0.36, 0.31, 0.24]);
    }
  }

  /** A man hit and still standing: blood out of the wound, the way the round was going. */
  wound(ev) {
    const n = 10 + Math.round(Math.min(30, ev.n || 30) * 0.5), dx = ev.dx || 0, dz = ev.dz || 0;
    this.gore.spurt(ev.x, ev.y, ev.z, dx, (ev.dy || 0) + 0.12, dz, n, 5);
    // And back out of the way it came in, less of it.
    this.gore.spurt(ev.x, ev.y, ev.z, -dx * 0.4, 0.15, -dz * 0.4, Math.round(n / 3), 2.2, 0.009);
    this.gore.puff(ev.x, ev.y, ev.z, 5, 0.34, BLOOD, dx, dz);
    // It runs down him on to the ground where he stands.
    this.gore.pool(ev.x, ev.z, footing(this.world, ev.x, ev.z), 0.10 + Math.random() * 0.1, 4, 0.5);
    // And on to a wall, if there is one behind him.
    this.gore.wall(ev.x, ev.y, ev.z, dx, (ev.dy || 0) + 0.05, dz, 2.2, 0.3);
    const a = this.anim.get(ev.i);
    if (!a) return;
    a.wounds ||= [];
    a.loses = Math.min(60, (a.loses || 0) + 25);
    // Turned the way it struck him: which way is that to him?
    const h = a.h || 0, fore = dx * Math.sin(h) + dz * Math.cos(h), side = dx * Math.cos(h) - dz * Math.sin(h);
    a.jolt ||= [0, 0, 0]; a.jv ||= [0, 0, 0];
    a.jv[0] += fore * 3.4; a.jv[2] -= side * 3.4; a.jv[1] += (Math.random() - 0.5) * 4;
    if (!this.body || !a.last) return;
    _q.setFromAxisAngle(Y, h);
    a.matrix.compose(_v.set(a.last.x, a.last.y, a.last.z), _q, _s1);
    this.pose(a.last, a, this.rest);
    const at = this.struck(BONE, ev.p, ev.x, ev.y, ev.z, dx, ev.dy || 0, dz);
    mark(a.wounds, at.in, 0.009, 0.11);
    if ((ev.n || 0) > 22) mark(a.wounds, at.out, 0.016, 0.15);
    if (at.bone >= 9) a.limp = at.bone % 2 ? 'L' : 'R';
  }

  /**
   * A man killed: he goes over, he bleeds out where he lies, and if it was
   * a shell or a tank that did it, he comes apart.
   */
  kill(ev, team) {
    const was = this.anim.get(ev.i);
    const dx = ev.dx || 0, dz = ev.dz || 0;
    const hl = Math.hypot(dx, dz) || 1, ux = dx / hl, uz = dz / hl;
    const hx = ev.hx ?? ev.x, hy = ev.hy ?? ev.y + 1.2, hz = ev.hz ?? ev.z;
    const a = was ? { ...was, matrix: new THREE.Matrix4() } : {
      phase: 0, crouch: ev.c, kneel: 0, run: 0, sprint: 0, air: 0, aim: 0, reload: 0, moving: 0, twist: 0, pitch: 0, h: ev.h, matrix: new THREE.Matrix4(),
    };
    a.noHead = false;
    const G = this.gore, low = ev.p === 1 && !ev.g && Math.random() < 0.4;
    // What it does to him is worked out once he is drawn: `fell`.
    const corpse = { id: ev.i, x: ev.x, y: ev.y, z: ev.z, tm: ev.tm, t: 0, a, ev, ux, uz, wounds: a.wounds || [], open: low, hot: 0.8 + Math.random() * 0.5, doll: null };
    // Out of the far side of him, most of it, in a cone the way the round went; and a little back.
    G.spurt(hx, hy, hz, ux, 0.16, uz, 46, 6.5);
    G.spurt(hx, hy, hz, -ux * 0.5, 0.2, -uz * 0.5, 10, 2.4, 0.009);
    G.puff(hx, hy, hz, 8, 0.42, BLOOD, ux, uz);
    G.wall(hx, hy, hz, ux, (ev.dy || 0) + 0.05, uz);
    // A head shot: what was in it goes with the round.
    if (ev.p === 0) {
      G.spurt(hx, hy, hz, ux, 0.12, uz, 26, 8);
      G.spill(hx, hy, hz, ux, uz, ['meat', 'meat'], 3.5);
    }
    if (ev.g) {
      // Taken apart: what was in him across the ground, and the ground and any wall round him red.
      G.spurt(ev.x, ev.y + 1.0, ev.z, ux * 0.7, 0.5, uz * 0.7, 130, 8, 0.016);
      G.spill(ev.x, ev.y + 0.9, ev.z, ux, uz, APART, 5);
      G.puff(ev.x, ev.y + 1, ev.z, 16, 0.8, BLOOD, ux, uz);
      for (let k = 0; k < 7; k++) {
        // Further out the way the burst went, and lying longer the further.
        const r = 0.3 + Math.random() * 2.4, ang = Math.random() * Math.PI * 2, go = r * 2.2 * Math.random();
        const sx = Math.sin(ang) * r + ux * r * 0.6, sz = Math.cos(ang) * r + uz * r * 0.6;
        G.splash(ev.x + sx, ev.z + sz, 0.22 + Math.random() * Math.random() * 0.75, sx * go, sz * go);
        if (k < 5) G.wall(ev.x, ev.y + 0.9, ev.z, Math.sin(k * 1.257), 0.1 + Math.random() * 0.3, Math.cos(k * 1.257), 4.5, 0.4);
      }
      // And it throws about whoever lies near.
      for (const c of this.dead) if (c.doll && Math.hypot(c.doll.p[0] - ev.x, c.doll.p[2] - ev.z) < 4) c.doll.burst(ev.x - ux, ev.y, ev.z - uz, 5, 4.5);
    } else if (low) G.spill(ev.x, ev.y + 1.0, ev.z, ux, uz, ['meat'], 1.6);
    this.anim.delete(ev.i);
    this.dead.push(corpse);
    if (this.dead.length > MAX_DEAD) this.dead.shift();
  }

  /** A grenade into a tank or a gun pit: the flash, and the dirt. */
  grenade(ev) {
    this.gore.puff(ev.x, ev.y, ev.z, 12, 1.4, [0.25, 0.22, 0.18]);
  }

  dispose() {
    this.gone = true;
    this.crowd?.dispose();
    this.rifles?.dispose();
    for (const h of this.huts.values()) this.scene.remove(h);
    this.gore.dispose();
    this.rounds.dispose();
  }
}
