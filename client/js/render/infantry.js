// The soldiers ashore, drawn: the men themselves, the dead, the blood.
//
// Modelled for this game (build/people/): a rifleman of 1944, a man and a woman
// of the town, and the M1 rifle. There can be hundreds of them, so a man is not
// a scene graph of his own: he is one skin on fifteen bones, and all the men
// drawn at one fineness are one draw call (people.js). The pose is worked out
// from what the simulation says he is doing: walking, running, sprinting,
// crouched, in the air, with his rifle up at his shoulder or carried across
// him, reloading. His arms reach for the rifle wherever it is (two-bone
// reach, elbows down and out), so whatever his body is doing his hands are on
// his weapon, and his feet lie flat on the ground when they are on it.
//
// The dead stay where they fell, for as long as there is room for them. A man
// hit bleeds from where the round went in; a man killed bleeds into the
// ground under him; a man caught by a shell or under a tank's tracks comes
// apart, and what was inside him goes across the ground with the blood.
//
// Local frame, as everywhere else: +Z forward, +Y up.

import * as THREE from '../../../vendor/three.module.js';
import { Crowd, Rifles, loadPeople, peopleReady, personData, JOINTS } from './people.js';
import { footing as bareFooting } from '../../../shared/infantry.js';
import { worksFloor } from '../../../shared/works.js';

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
  return g + (f.rise || 0);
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
// What comes away with each piece that is thrown.
const SCRAP = {
  head: ['head'],
  uarmL: ['uarmL', 'farmL', 'handL'], uarmR: ['uarmR', 'farmR', 'handR'],
  thighL: ['thighL', 'shinL', 'footL'], thighR: ['thighR', 'shinR', 'footR'],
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
const WHITE = new THREE.Color(1, 1, 1);
const TINT = [WHITE, new THREE.Color(0.80, 0.93, 1.28)];
const DEAD_TINT = [new THREE.Color(0.8, 0.76, 0.72), new THREE.Color(0.66, 0.72, 0.92)];
const PALE = new THREE.Color(0.82, 0.8, 0.8);
const DYE = [new THREE.Color(), new THREE.Color(), new THREE.Color()];
/** A civilian's colours: `col` is { coat, legs, skin }; the skins are given against the lightest of them. */
function dyes(col, k = 1) {
  DYE[0].copy(col.coat).multiplyScalar(k);
  DYE[1].copy(col.legs).multiplyScalar(k);
  DYE[2].setRGB((col.skin.r / 1.05) * k, (col.skin.g / 0.86) * k, (col.skin.b / 0.72) * k);
  return DYE;
}

// ---------------------------------------------------------------------------
// Blood
// ---------------------------------------------------------------------------

/** Drops of blood in the air and on the ground; the guts and the pieces of men; the pools. */
class Gore {
  constructor(scene) {
    this.scene = scene;
    // Drops: flying, and then splashed flat where they land.
    const drop = new THREE.IcosahedronGeometry(1, 0);
    this.drops = new THREE.InstancedMesh(drop, new THREE.MeshLambertMaterial({ color: 0x7a0808, emissive: 0x1a0000 }), 3200);
    this.drops.instanceMatrix.setUsage(THREE.DynamicDrawUsage);
    this.drops.frustumCulled = false;
    this.drops.count = 0;
    scene.add(this.drops);
    this.dropList = [];
    // Guts and lumps: wet, glistening, pink and dark red.
    const lump = new THREE.CapsuleGeometry(0.5, 1, 3, 6);
    this.lumps = new THREE.InstancedMesh(lump, new THREE.MeshPhongMaterial({ shininess: 80, specular: 0x553333 }), 600);
    this.lumps.instanceMatrix.setUsage(THREE.DynamicDrawUsage);
    this.lumps.frustumCulled = false;
    this.lumps.count = 0;
    this.lumps.setColorAt(0, new THREE.Color(1, 1, 1));
    scene.add(this.lumps);
    this.lumpList = [];
    // Pools: flat, dark, spreading.
    const disc = new THREE.CircleGeometry(1, 14).rotateX(-Math.PI / 2);
    this.pools = new THREE.InstancedMesh(disc, new THREE.MeshLambertMaterial({
      color: 0x3a0303, transparent: true, opacity: 0.88, depthWrite: false,
      polygonOffset: true, polygonOffsetFactor: -2, polygonOffsetUnits: -2,
    }), 500);
    this.pools.instanceMatrix.setUsage(THREE.DynamicDrawUsage);
    this.pools.frustumCulled = false;
    this.pools.count = 0;
    this.pools.renderOrder = 2;
    scene.add(this.pools);
    this.poolList = [];
    // A mist of it in the air where a round went through.
    const N = 900;
    const g = new THREE.BufferGeometry();
    g.setAttribute('position', new THREE.BufferAttribute(new Float32Array(N * 3), 3));
    g.setAttribute('alpha', new THREE.BufferAttribute(new Float32Array(N), 1));
    g.setAttribute('size', new THREE.BufferAttribute(new Float32Array(N), 1));
    g.setAttribute('tint', new THREE.BufferAttribute(new Float32Array(N * 3), 3));
    this.mist = new THREE.Points(g, new THREE.ShaderMaterial({
      transparent: true, depthWrite: false,
      vertexShader: `attribute float alpha; attribute float size; attribute vec3 tint; varying float vA; varying vec3 vT;
        void main() { vA = alpha; vT = tint; vec4 mv = modelViewMatrix * vec4(position, 1.0);
          gl_PointSize = size * 300.0 / max(1.0, -mv.z); gl_Position = projectionMatrix * mv; }`,
      fragmentShader: `varying float vA; varying vec3 vT;
        void main() { vec2 p = gl_PointCoord - 0.5; float r = dot(p, p); if (r > 0.25) discard;
          gl_FragColor = vec4(vT, vA * (1.0 - r * 4.0)); }`,
    }));
    this.mist.frustumCulled = false;
    scene.add(this.mist);
    this.mistList = [];
    this.mistNext = 0;
    this.mistN = N;
  }

  /** A spurt of drops from a point, along a direction, `n` of them, `speed` m/s. */
  spurt(x, y, z, dx, dy, dz, n = 14, speed = 4, size = 0.022, world = null) {
    for (let k = 0; k < n; k++) {
      if (this.dropList.length >= 3000) this.dropList.shift();
      const sp = speed * (0.4 + Math.random());
      this.dropList.push({
        x, y, z,
        vx: dx * sp + (Math.random() - 0.5) * speed * 0.8,
        vy: dy * sp + Math.random() * speed * 0.5,
        vz: dz * sp + (Math.random() - 0.5) * speed * 0.8,
        s: size * (0.5 + Math.random()), t: 0, landed: false, life: 80 + Math.random() * 60, world,
      });
    }
  }

  /** A puff of red mist. */
  puff(x, y, z, n = 6, size = 0.5, tint = [0.42, 0.02, 0.02]) {
    for (let k = 0; k < n; k++) {
      this.mistList[this.mistNext] = {
        x: x + (Math.random() - 0.5) * 0.3, y: y + (Math.random() - 0.5) * 0.3, z: z + (Math.random() - 0.5) * 0.3,
        vx: (Math.random() - 0.5) * 1.5, vy: Math.random() * 0.6, vz: (Math.random() - 0.5) * 1.5,
        t: 0, life: 0.6 + Math.random() * 0.8, s: size * (0.6 + Math.random() * 0.8), tint,
      };
      this.mistNext = (this.mistNext + 1) % this.mistN;
    }
  }

  /** Guts, or lumps of what was a man, thrown out from a point. */
  spill(x, y, z, dx, dz, n = 8, speed = 5, world = null) {
    for (let k = 0; k < n; k++) {
      if (this.lumpList.length >= 580) this.lumpList.shift();
      const gut = Math.random() < 0.6;
      this.lumpList.push({
        x, y, z,
        vx: dx * speed * Math.random() + (Math.random() - 0.5) * speed,
        vy: 1.5 + Math.random() * speed * 0.7,
        vz: dz * speed * Math.random() + (Math.random() - 0.5) * speed,
        rx: Math.random() * 6, ry: Math.random() * 6, rz: Math.random() * 6,
        sx: (Math.random() - 0.5) * 12, sy: (Math.random() - 0.5) * 12,
        // A length of gut is long and thin; a lump is a lump.
        r: gut ? 0.03 + Math.random() * 0.025 : 0.05 + Math.random() * 0.06,
        len: gut ? 0.25 + Math.random() * 0.45 : 0.02 + Math.random() * 0.08,
        col: gut ? new THREE.Color().setRGB(0.62 + Math.random() * 0.15, 0.24 + Math.random() * 0.1, 0.24) : new THREE.Color().setRGB(0.38, 0.03, 0.03),
        landed: false, t: 0, world,
      });
    }
  }

  /** A pool of blood spreading on the ground to `r` metres over `secs`. */
  pool(x, z, y, r = 0.9, secs = 18) {
    if (this.poolList.length >= 480) this.poolList.shift();
    this.poolList.push({ x, y: y + 0.03, z, r, secs, t: 0, a: Math.random() * 6, sq: 0.7 + Math.random() * 0.5 });
  }

  update(dt) {
    // Drops.
    let n = 0;
    const m = _m;
    for (let i = this.dropList.length - 1; i >= 0; i--) {
      const p = this.dropList[i];
      p.t += dt;
      if (p.t > p.life) { this.dropList.splice(i, 1); continue; }
      if (!p.landed) {
        p.vy -= 9.8 * dt;
        p.x += p.vx * dt; p.y += p.vy * dt; p.z += p.vz * dt;
        const g = p.world ? footing(p.world, p.x, p.z) : 0;
        const floor = Math.max(g, 0.02);
        if (p.y <= floor) { p.y = floor + 0.015; p.landed = true; p.s *= 1.5; }
      }
    }
    for (const p of this.dropList) {
      if (n >= 3200) break;
      const fade = p.t > p.life - 10 ? (p.life - p.t) / 10 : 1;
      if (p.landed) m.compose(_v.set(p.x, p.y, p.z), _q.identity(), _c.set(p.s * fade, p.s * 0.05, p.s * fade));
      else m.compose(_v.set(p.x, p.y, p.z), _q.identity(), _c.set(p.s, p.s * 1.6, p.s));
      this.drops.setMatrixAt(n++, m);
    }
    this.drops.count = n;
    this.drops.instanceMatrix.needsUpdate = true;
    // Guts.
    n = 0;
    for (const p of this.lumpList) {
      p.t += dt;
      if (!p.landed) {
        p.vy -= 9.8 * dt;
        p.x += p.vx * dt; p.y += p.vy * dt; p.z += p.vz * dt;
        p.rx += p.sx * dt; p.ry += p.sy * dt;
        const g = p.world ? footing(p.world, p.x, p.z) : 0;
        const floor = Math.max(g, 0) + p.r * 0.8;
        if (p.y <= floor) {
          p.y = floor;
          // A bounce, and then it lies there, flat along the ground.
          if (Math.abs(p.vy) > 2.5) { p.vy *= -0.25; p.vx *= 0.4; p.vz *= 0.4; } else { p.landed = true; p.rx = Math.PI / 2; }
        }
      }
      _e.set(p.rx, p.ry, p.rz);
      _q.setFromEuler(_e);
      m.compose(_v.set(p.x, p.y, p.z), _q, _c.set(p.r * 2, p.len + p.r * 2, p.r * 2));
      this.lumps.setMatrixAt(n, m);
      this.lumps.setColorAt(n, p.col);
      n++;
    }
    this.lumps.count = n;
    this.lumps.instanceMatrix.needsUpdate = true;
    if (this.lumps.instanceColor) this.lumps.instanceColor.needsUpdate = true;
    // Pools.
    n = 0;
    for (const p of this.poolList) {
      p.t += dt;
      const k = Math.min(1, p.t / p.secs);
      const r = p.r * Math.sqrt(0.05 + 0.95 * k);
      _q.setFromAxisAngle(Y, p.a);
      m.compose(_v.set(p.x, p.y, p.z), _q, _c.set(r, 1, r * p.sq));
      this.pools.setMatrixAt(n++, m);
    }
    this.pools.count = n;
    this.pools.instanceMatrix.needsUpdate = true;
    // Mist.
    const pos = this.mist.geometry.attributes.position;
    const al = this.mist.geometry.attributes.alpha;
    const sz = this.mist.geometry.attributes.size;
    const ti = this.mist.geometry.attributes.tint;
    for (let i = 0; i < this.mistN; i++) {
      const p = this.mistList[i];
      if (!p) { al.array[i] = 0; continue; }
      p.t += dt;
      if (p.t > p.life) { this.mistList[i] = null; al.array[i] = 0; continue; }
      p.x += p.vx * dt; p.y += p.vy * dt; p.z += p.vz * dt;
      pos.setXYZ(i, p.x, p.y, p.z);
      al.array[i] = 0.7 * (1 - p.t / p.life);
      sz.array[i] = p.s * (1 + p.t * 1.5);
      ti.setXYZ(i, p.tint[0], p.tint[1], p.tint[2]);
    }
    pos.needsUpdate = true; al.needsUpdate = true; sz.needsUpdate = true; ti.needsUpdate = true;
  }

  dispose() {
    for (const o of [this.drops, this.lumps, this.pools, this.mist]) {
      this.scene.remove(o);
      o.geometry.dispose();
      o.material.dispose();
    }
  }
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
  /**
   * `civil` draws them as townspeople rather than soldiers: no rifle, bare
   * heads, arms swinging as they walk or thrown up as they run, and each in
   * the colours his own entry carries (`col`: coat, trousers, skin).
   */
  constructor(scene, world, { civil = false, room = ROOM } = {}) {
    this.scene = scene;
    this.world = world;
    this.civil = civil;
    this.room = room;
    this.crowds = null;
    this.who = civil ? ['man', 'woman'] : ['soldier'];
    loadPeople(civil ? this.who : [...this.who, 'garand']).then(() => this.muster(), (e) => console.warn('the men could not be fetched:', e.message));
    this.gore = new Gore(scene);
    this.rounds = new Rounds(scene);
    // Each man's own animation state, by his id.
    this.anim = new Map();
    this.dead = [];
    this.pieces = [];
    this.huts = new Map();
    this.hide = 0;
    this.time = 0;
  }

  /**
   * His model is in: the crowds he is drawn in. Asked for again every so often
   * by sync() until it is, if it could not be fetched.
   */
  muster() {
    if (this.crowds || this.gone || !peopleReady(this.who) || (!this.civil && !peopleReady(['garand']))) return;
    this.rest = this.who.map(restOf);
    this.crowds = this.who.map((w) => new Crowd(this.scene, w, this.room, { shadow: !this.civil }));
    this.rifles = this.civil ? null : new Rifles(this.scene, this.room);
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
    const drop = air > 0 ? lerp(-low, 0.1, air) : -low;
    // His body: leaning into a run, over his rifle crouched, and turned at
    // the waist toward where he is looking.
    const lean = lerp(lerp(0.04, lerp(0.16, 0.32, a.sprint), run), 0.28, crouch * (1 - aim * 0.5)) - aim * 0.04;
    const twist = clamp(a.twist, -0.9, 0.9);
    // Shooting he stands half sideways to it, his left shoulder toward the enemy.
    const blade = this.civil ? 0 : -0.55 * aim;
    const torsoQ = TORSO_Q.setFromEuler(_e.set(lean, twist + blade, 0, 'YXZ'));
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
    if (aim > 0 && !this.civil) HEAD_Q.slerp(_q2.setFromEuler(_e.set(0.2 - a.pitch, twist - 0.06, 0.2, 'YXZ')), aim);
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
    const armed = !this.civil && !a.dropped;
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
      } else if (this.civil && !a.splay) {
        // Unarmed: his arms swing against his legs as he walks, and in a
        // panic they are up round his head as he runs.
        const sw = Math.sin(a.phase + (k ? 0 : Math.PI)) * lerp(0.35, 0.8, run) * a.moving;
        const L = (R.L1 + R.L2) * lerp(0.975, 0.8, run);
        const hang = V[11].set(side * 0.09, -L * Math.cos(sw), L * Math.sin(sw) + 0.05);
        const up = V[13].set(side * 0.16, 0.3 + 0.05 * Math.sin(a.phase * 2 + k), 0.12);
        target = hang.lerp(up, a.panic || 0).applyQuaternion(torsoQ).add(S);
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

  /** What was torn off him, as a man all of whose other bones have gone: drawn in to where it parted. */
  scrap(p, rest) {
    const whole = SCRAP[p.part], root = rest.at[B[whole[0]]];
    _m.compose(_v.set(p.x, p.y, p.z), p.q, _s1).multiply(_m2.makeTranslation(-root.x, -root.y, -root.z));
    _v.copy(root).applyMatrix4(_m);
    for (let i = 0; i < BONE.length; i++) {
      if (whole.includes(JOINTS[i])) BONE[i].copy(_m);
      else BONE[i].makeScale(0, 0, 0).setPosition(_v);
    }
  }

  /** Put him in the crowd as posed, `d` metres off. Answers his fineness, or -1. */
  draw(which, d, armed, coat, legs, skin) {
    const crowd = this.crowds[which], set = crowd.cut(d);
    if (!set) return -1;
    crowd.put(set, BONE, coat, legs, skin);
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
    const cam = camera.position;
    if (!this.crowds) this.muster();
    const ready = !!this.crowds;
    if (ready) { for (const c of this.crowds) c.begin(); this.rifles?.begin(); }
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
      a.panic = (a.panic || 0) + (((f & 256) ? 1 : 0) - (a.panic || 0)) * k;
      if (!ready || (d > 25 && !inView(p.x, p.y + 0.9, p.z))) continue;
      const which = this.civil ? p.i % 2 : 0;
      const armed = this.pose(p, a, this.rest[which]);
      if (p.col) this.draw(which, d, false, ...dyes(p.col));
      else this.draw(which, d, armed, TINT[p.tm === team ? 0 : 1], WHITE, WHITE);
    }
    for (const id of this.anim.keys()) if (!seen.has(id) && !this.dead.some((c) => c.id === id)) this.anim.delete(id);
    // The dead, where they fell.
    for (const c of this.dead) {
      c.t += dt;
      const a = c.a;
      // Over he goes, quicker as he goes.
      const fall = Math.min(1, (c.t / 0.75) ** 2);
      a.crouch = 0; a.run = 0; a.air = 0; a.moving = 0; a.aim = 0; a.reload = 0; a.splay = fall > 0.5;
      a.kneel = c.c ? 1 - fall : 0;
      a.twist = 0; a.pitch = 0.2;
      _q.setFromAxisAngle(Y, c.h);
      _q2.setFromAxisAngle(_c.set(1, 0, 0), -Math.PI / 2 * fall * c.way);
      _q.multiply(_q2);
      const y = lerp(c.y, c.g + 0.12, fall);
      a.matrix.compose(_v.set(c.x, y, c.z), _q, _s1);
      const d = Math.hypot(c.x - cam.x, c.y - cam.y, c.z - cam.z);
      if (d > FAR_OUT) continue;
      if (!ready || (d > 25 && !inView(c.x, c.g + 0.5, c.z))) continue;
      const which = this.civil ? c.id % 2 : 0;
      this.pose(c, a, this.rest[which]);
      const fine = c.col ? this.draw(which, d, false, ...dyes(c.col, 0.8)) : this.draw(which, d, false, DEAD_TINT[c.tm === team ? 0 : 1], PALE, PALE);
      // His rifle, on the ground beside him.
      if (a.dropped && this.rifles && fine >= 0) {
        _q.setFromAxisAngle(Y, c.h + 1.2);
        _q2.setFromAxisAngle(_c.set(0, 0, 1), Math.PI / 2);
        _q.multiply(_q2);
        this.rifles.put(fine, _m.compose(_v.set(c.x + Math.sin(c.h + 1.6) * 0.8, c.g + 0.04, c.z + Math.cos(c.h + 1.6) * 0.8), _q, _s1));
      }
    }
    // Pieces of men, thrown.
    for (let i = this.pieces.length - 1; i >= 0; i--) {
      const p = this.pieces[i];
      p.t += dt;
      if (!p.still) {
        p.vy -= 9.8 * dt;
        p.x += p.vx * dt; p.y += p.vy * dt; p.z += p.vz * dt;
        _q.setFromEuler(_e.set(p.sx * dt, p.sy * dt, 0));
        p.q.multiply(_q);
        const g = footing(this.world, p.x, p.z);
        if (p.y < g + 0.08) {
          p.y = g + 0.08;
          if (Math.abs(p.vy) > 3) { p.vy *= -0.3; p.vx *= 0.5; p.vz *= 0.5; } else p.still = true;
          // Where it lands, it bleeds.
          if (!p.bled) { p.bled = true; this.gore.pool(p.x, p.z, g, 0.35 + Math.random() * 0.3, 6); }
        }
      }
      const d = Math.hypot(p.x - cam.x, p.z - cam.z);
      if (ready && d < 225 && (d < 10 || inView(p.x, p.y, p.z))) {
        const which = this.civil ? p.id % 2 : 0;
        this.scrap(p, this.rest[which]);
        if (p.col) this.draw(which, d, false, ...dyes(p.col, 0.8));
        else this.draw(which, d, false, DEAD_TINT[p.tm === team ? 0 : 1], PALE, PALE);
      }
      if (p.t > 240) this.pieces.splice(i, 1);
    }
    if (ready) { for (const c of this.crowds) c.end(); this.rifles?.end(); }
    this.gore.update(dt);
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
    if (ev.k === 2) {
      // Dirt kicked up.
      this.gore.puff(ev.tx, ev.ty + 0.1, ev.tz, 3, 0.35, [0.36, 0.31, 0.24]);
    }
  }

  /** A man hit and still standing: blood out of the wound, the way the round was going. */
  wound(ev) {
    const n = 10 + Math.round(Math.min(30, ev.n || 30) * 0.5);
    this.gore.spurt(ev.x, ev.y, ev.z, ev.dx || 0, (ev.dy || 0) + 0.15, ev.dz || 0, n, 3.5, 0.022, this.world);
    // And back out of the way it came in, less of it.
    this.gore.spurt(ev.x, ev.y, ev.z, -(ev.dx || 0) * 0.4, 0.2, -(ev.dz || 0) * 0.4, Math.round(n / 3), 1.6, 0.018, this.world);
    this.gore.puff(ev.x, ev.y, ev.z, 5, 0.45);
    // And it runs down him onto the ground where he stands.
    this.gore.pool(ev.x, ev.z, footing(this.world, ev.x, ev.z), 0.18 + Math.random() * 0.12, 3);
  }

  /**
   * A man killed: he goes over, he bleeds out where he lies, and if it was
   * a shell or a tank that did it, he comes apart.
   */
  kill(ev, team) {
    const was = this.anim.get(ev.i);
    const g = footing(this.world, ev.x, ev.z);
    const dx = ev.dx || 0, dz = ev.dz || 0;
    const hl = Math.hypot(dx, dz) || 1;
    // Turned to face where it came from, so he goes over backward away from it.
    const face = Math.hypot(dx, dz) > 0.05 ? Math.atan2(-dx, -dz) : ev.h;
    const a = was ? { ...was, matrix: new THREE.Matrix4() } : {
      phase: 0, crouch: ev.c, kneel: 0, run: 0, sprint: 0, air: 0, aim: 0, reload: 0, moving: 0, twist: 0, pitch: 0, matrix: new THREE.Matrix4(),
    };
    a.dropped = true;
    const corpse = { id: ev.i, x: ev.x, y: ev.y, z: ev.z, g, h: face, tm: ev.tm, t: 0, c: ev.c, a, way: 1, col: ev.col };
    // Blood: a great deal of it, out of where he was hit, and a pool under him.
    this.gore.spurt(ev.hx ?? ev.x, ev.hy ?? ev.y + 1.2, ev.hz ?? ev.z, dx / hl, 0.4, dz / hl, 34, 4.5, 0.025, this.world);
    this.gore.puff(ev.hx ?? ev.x, ev.hy ?? ev.y + 1.2, ev.hz ?? ev.z, 9, 0.6);
    const lie = { x: ev.x - Math.sin(face) * 0.9, z: ev.z - Math.cos(face) * 0.9 };
    this.gore.pool(lie.x, lie.z, footing(this.world, lie.x, lie.z), 0.9 + Math.random() * 0.5, 22);
    // A head shot: what was in it goes with the round.
    if (ev.p === 0) {
      this.gore.spurt(ev.hx, ev.hy, ev.hz, dx / hl, 0.3, dz / hl, 26, 6, 0.028, this.world);
      this.gore.spill(ev.hx, ev.hy, ev.hz, dx / hl, dz / hl, 3, 3, this.world);
    }
    if (ev.g) {
      // Taken apart: his head and a limb or two thrown, his guts across the
      // ground, and the ground round him red.
      a.noHead = true;
      a.noArm = Math.random() < 0.6 ? (Math.random() < 0.5 ? 'L' : 'R') : null;
      a.noLeg = Math.random() < 0.5 ? (Math.random() < 0.5 ? 'L' : 'R') : null;
      const throwPiece = (part, y) => {
        this.pieces.push({
          part, id: ev.i, tm: ev.tm, col: ev.col, x: ev.x, y: ev.y + y, z: ev.z,
          vx: (dx / hl) * 5 + (Math.random() - 0.5) * 8, vy: 3 + Math.random() * 6, vz: (dz / hl) * 5 + (Math.random() - 0.5) * 8,
          sx: (Math.random() - 0.5) * 14, sy: (Math.random() - 0.5) * 14,
          q: new THREE.Quaternion().setFromEuler(_e.set(Math.random() * 6, Math.random() * 6, 0)), t: 0,
        });
        if (this.pieces.length > 160) this.pieces.shift();
      };
      throwPiece('head', 1.5);
      if (a.noArm) throwPiece(`uarm${a.noArm}`, 1.3);
      if (a.noLeg) throwPiece(`thigh${a.noLeg}`, 0.7);
      this.gore.spurt(ev.x, ev.y + 1.0, ev.z, dx / hl, 0.6, dz / hl, 120, 7, 0.03, this.world);
      this.gore.spill(ev.x, ev.y + 0.9, ev.z, dx / hl, dz / hl, 16, 6, this.world);
      this.gore.puff(ev.x, ev.y + 1, ev.z, 24, 1.1);
      for (let k = 0; k < 4; k++) {
        const r = 1 + Math.random() * 3;
        const ang = Math.random() * Math.PI * 2;
        const x = ev.x + Math.sin(ang) * r, z = ev.z + Math.cos(ang) * r;
        this.gore.pool(x, z, footing(this.world, x, z), 0.5 + Math.random() * 0.8, 8);
      }
    } else {
      // Shot, his guts come out of him where he lies, a while after he goes down.
      if (ev.p === 1 && Math.random() < 0.55) {
        setTimeout(() => this.gore.spill(lie.x, g + 0.25, lie.z, dx / hl, dz / hl, 4 + Math.round(Math.random() * 4), 1.5, this.world), 650);
      }
    }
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
    for (const c of this.crowds || []) c.dispose();
    this.rifles?.dispose();
    for (const h of this.huts.values()) this.scene.remove(h);
    this.gore.dispose();
    this.rounds.dispose();
  }
}
