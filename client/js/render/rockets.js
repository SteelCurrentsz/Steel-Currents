// The M-13: the rocket a Katyusha carries, and what it looks like going.
//
// A rocket is not a shell. It is a thin steel tube a metre and a half long
// with a warhead screwed on the front, a nozzle at the back and four big
// stabiliser fins round the nozzle, and it does not leave a muzzle at eight
// hundred metres a second: it slides up a rail, gathering speed, for a fifth
// of a second, and then flies under its own motor for half a second more,
// a tongue of flame at its tail and a thin cord of smoke behind it. Then
// the motor is out and it coasts the rest of the way like anything else. That
// half-second of fire is what a Katyusha ripple looks like from anywhere: a
// sheaf of bright streaks going up off a lorry into a cloud of its own smoke.
//
// Three things live here. The rocket itself, built at its real size out of
// lathed profiles and plates with thickness. The rockets in flight on the
// battlefield, as one instanced batch with their flames and the trails they
// lay. And the launcher going through a ripple in the gun park -- wind-up,
// sixteen rockets off the rails, and the crew loading it again.
//
// Metres throughout, and the rocket points down +Z.

import * as THREE from '../../../vendor/three.module.js';
import { sendUsed } from './sent.js';
import { noseAlong } from './ordnance.js';
import { MOTORS } from '../../../shared/rockets.js';
import { RocketFire } from './rocketfire.js';

/** The M-13 as built: 132 mm across, 1.41 m long, fins 300 mm tip to tip. */
export const M13 = {
  length: 1.41,
  radius: 0.066,
  fin: 0.15,
  finLen: 0.2,
  // How long the motor burns, in seconds, and how hard it pushes, m/s².
  burn: 0.7,
  thrust: 500,
};

export const ROCKET_MAT = {
  body: new THREE.MeshLambertMaterial({ color: 0x5d6650 }),
  head: new THREE.MeshLambertMaterial({ color: 0x80837c }),
  band: new THREE.MeshLambertMaterial({ color: 0x8a2f24 }),
  fuze: new THREE.MeshLambertMaterial({ color: 0x8f7638 }),
  dark: new THREE.MeshLambertMaterial({ color: 0x1a1b1c }),
  fin: new THREE.MeshLambertMaterial({ color: 0x525a45 }),
};

// ------------------------------------------------------------- the round --

// The profile, tail to nose, as [z along the rocket, radius]. The motor and the
// warhead are separate lathes because they are separate pieces of steel and
// were painted differently; each closes on its own axis at both ends, so
// neither is an open tube showing its own inside.
const MOTOR = [
  [-0.705, 0], [-0.705, 0.047], [-0.69, 0.058], [-0.67, 0.064], [-0.64, 0.066],
  [0.2, 0.066], [0.2, 0],
];
const WARHEAD = [
  [0.2, 0], [0.2, 0.069], [0.235, 0.069], [0.235, 0.066], [0.36, 0.066],
  [0.43, 0.062], [0.5, 0.054], [0.56, 0.044], [0.61, 0.032], [0.645, 0.022],
  [0.645, 0],
];

function lathe(profile, seg = 16) {
  const pts = profile.map(([z, r]) => new THREE.Vector2(r, z));
  const geo = new THREE.LatheGeometry(pts, seg);
  // Lathed round Y; the rocket flies down Z.
  geo.rotateX(Math.PI / 2);
  return geo;
}

/** A plate standing out from the rocket's axis at `angle` round it. */
function finGeometry(angle, r0, r1, len, z, t = 0.006) {
  const geo = new THREE.BoxGeometry(t, r1 - r0, len);
  geo.translate(0, (r0 + r1) / 2, z);
  geo.rotateZ(angle);
  return geo;
}

/**
 * The pieces of one rocket as [geometry, material] pairs, in the rocket's own
 * frame. `studs` is the side the guide studs are on: -1 under it, for a
 * rocket that sits on top of its rail; +1 over it, for one hung beneath.
 */
function rocketPieces(studs = -1) {
  const R = M13.radius;
  const out = [];
  out.push([lathe(MOTOR), ROCKET_MAT.body]);
  out.push([lathe(WARHEAD), ROCKET_MAT.head]);
  // The fuze, screwed into the nose.
  const fz = new THREE.CylinderGeometry(0.012, 0.021, 0.06, 10);
  fz.rotateX(Math.PI / 2);
  fz.translate(0, 0, 0.675);
  out.push([fz, ROCKET_MAT.fuze]);
  // A painted band round the warhead, which is how the crews told a
  // fragmentation round from anything else in the dark.
  const band = new THREE.CylinderGeometry(R + 0.002, R + 0.002, 0.04, 16);
  band.rotateX(Math.PI / 2);
  band.translate(0, 0, 0.3);
  out.push([band, ROCKET_MAT.band]);
  // The nozzle, dark with the soot of the motor's last firing on the range.
  const nz = new THREE.CylinderGeometry(0.036, 0.042, 0.04, 12);
  nz.rotateX(Math.PI / 2);
  nz.translate(0, 0, -0.715);
  out.push([nz, ROCKET_MAT.dark]);
  // Four fins round the nozzle, set as an X so the rails' studs and the
  // rockets on the next rail are both clear of them.
  for (let i = 0; i < 4; i++) {
    const a = Math.PI / 4 + (i * Math.PI) / 2;
    out.push([finGeometry(a, R - 0.004, M13.fin, M13.finLen, -0.705 + M13.finLen / 2), ROCKET_MAT.fin]);
    // The stiffening lip along the tip of each fin.
    out.push([finGeometry(a, M13.fin - 0.012, M13.fin, M13.finLen, -0.705 + M13.finLen / 2, 0.014),
      ROCKET_MAT.fin]);
  }
  // The ring that ties the fins together at their roots.
  const ring = new THREE.CylinderGeometry(R + 0.006, R + 0.006, 0.05, 16);
  ring.rotateX(Math.PI / 2);
  ring.translate(0, 0, -0.68);
  out.push([ring, ROCKET_MAT.fin]);
  // The two guide studs that ride the rail, fore and aft.
  if (studs) {
    for (const z of [-0.35, 0.12]) {
      const st = new THREE.BoxGeometry(0.03, 0.026, 0.05);
      st.translate(0, studs * (R + 0.011), z);
      out.push([st, ROCKET_MAT.dark]);
    }
  }
  return out;
}

/** One rocket, as a group of meshes pointing down +Z. */
export function buildRocket(studs = -1) {
  const g = new THREE.Group();
  for (const [geo, mat] of rocketPieces(studs)) g.add(new THREE.Mesh(geo, mat));
  return g;
}

/**
 * The whole rocket as a single geometry with a colour on every vertex, for an
 * instanced batch: one draw for every rocket in the air.
 */
export function rocketGeometry(pieces = rocketPieces(0)) {
  const pos = [];
  const nor = [];
  const col = [];
  for (const [g0, mat] of pieces) {
    const g = g0.index ? g0.toNonIndexed() : g0;
    g.computeVertexNormals();
    const p = g.attributes.position;
    const n = g.attributes.normal;
    const c = mat.color;
    for (let i = 0; i < p.count; i++) {
      pos.push(p.getX(i), p.getY(i), p.getZ(i));
      nor.push(n.getX(i), n.getY(i), n.getZ(i));
      col.push(c.r, c.g, c.b);
    }
  }
  const geo = new THREE.BufferGeometry();
  geo.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3));
  geo.setAttribute('normal', new THREE.Float32BufferAttribute(nor, 3));
  geo.setAttribute('color', new THREE.Float32BufferAttribute(col, 3));
  return geo;
}

// ------------------------------------------- the other rockets and bombs --
//
// Every one at its real size, pointing down +Z with its middle on the origin,
// built the M-13's way: lathed bodies closed at both ends, plates with
// thickness for fins, a colour per piece.

const paint = (hex) => ({ color: new THREE.Color(hex) });
const tube = (r0, r1, len, z, seg = 14) => {
  const g = new THREE.CylinderGeometry(r1, r0, len, seg);
  g.rotateX(Math.PI / 2);
  g.translate(0, 0, z);
  return g;
};
/** A ring of plate round the axis (a shroud tail), open at both ends, with thickness. */
const shroud = (r, len, z, t = 0.004, seg = 20) => {
  const pts = [[-len / 2, r - t], [-len / 2, r], [len / 2, r], [len / 2, r - t], [-len / 2, r - t]]
    .map(([zz, rr]) => new THREE.Vector2(rr, zz));
  const g = new THREE.LatheGeometry(pts, seg);
  g.rotateX(Math.PI / 2);
  g.translate(0, 0, z);
  return g;
};

/**
 * A Soviet ASW rocket bomb (the RBU-6000's RGB-60): 212 mm across and 1.83 m
 * long, a blunt rounded nose with the fuze in it, a warhead and a motor of
 * the one diameter, and a ring tail with four vanes inside it round the
 * nozzle. Painted dark grey-green with a red band.
 */
function rbuPieces() {
  const R = 0.106, out = [];
  const BODY = [
    [-0.80, 0], [-0.80, 0.088], [-0.78, 0.098], [-0.74, R], [0.66, R],
    [0.74, 0.100], [0.80, 0.085], [0.85, 0.062], [0.88, 0.035], [0.895, 0],
  ];
  out.push([lathe(BODY, 18), paint(0x4b5246)]);
  out.push([tube(0.03, 0.03, 0.05, 0.905, 10), paint(0x8f7638)]);
  out.push([tube(R + 0.003, R + 0.003, 0.05, 0.46, 18), paint(0x8a2f24)]);
  // The motor's join, a hair proud.
  out.push([tube(R + 0.004, R + 0.004, 0.03, 0.05, 18), paint(0x3c4238)]);
  // Nozzle and ring tail.
  out.push([tube(0.05, 0.06, 0.07, -0.835, 12), paint(0x1a1b1c)]);
  out.push([shroud(R + 0.002, 0.2, -0.82), paint(0x3c4238)]);
  for (let i = 0; i < 4; i++) {
    out.push([finGeometry((i * Math.PI) / 2, 0.06, R, 0.2, -0.82, 0.005), paint(0x3c4238)]);
  }
  return out;
}

/**
 * The Hyuga's 12 cm anti-aircraft rocket: spun, not finned. A short fat
 * steel body with a pointed nose and its time fuze, and a base plate with a
 * ring of canted nozzles that turn it as it goes. About 0.9 m long.
 */
function aa12Pieces() {
  const R = 0.06, out = [];
  const BODY = [
    [-0.42, 0], [-0.42, 0.052], [-0.41, 0.058], [-0.40, R], [0.18, R],
    [0.24, 0.058], [0.30, 0.052], [0.35, 0.042], [0.39, 0.030], [0.42, 0.016], [0.43, 0],
  ];
  out.push([lathe(BODY, 18), paint(0x50544d)]);
  // The warhead's front, painted the incendiary's colour.
  out.push([tube(R + 0.002, R + 0.002, 0.03, 0.12, 18), paint(0x9a3a2a)]);
  out.push([tube(0.008, 0.016, 0.035, 0.445, 10), paint(0x8f7638)]);
  // Six canted nozzles round the base.
  for (let i = 0; i < 6; i++) {
    const a = (i * Math.PI) / 3;
    const n = tube(0.011, 0.014, 0.04, 0, 8);
    n.rotateY(0.25);
    n.translate(Math.cos(a) * 0.036, Math.sin(a) * 0.036, -0.435);
    out.push([n, paint(0x1a1b1c)]);
  }
  return out;
}

/**
 * The 7-inch UP: a 3-inch rocket motor with four fins, carrying a 7-inch
 * canister on its nose that held the mine, its parachute and four hundred
 * feet of wire. About 1.5 m long all told.
 */
function upPieces() {
  const out = [];
  const HEAD = [
    [0.18, 0], [0.18, 0.06], [0.20, 0.084], [0.22, 0.089], [0.70, 0.089],
    [0.73, 0.086], [0.75, 0.078], [0.755, 0],
  ];
  out.push([lathe(HEAD, 18), paint(0x6a6e66)]);
  // The canister's lid and its clamp band.
  out.push([tube(0.091, 0.091, 0.025, 0.66, 18), paint(0x4e524b)]);
  out.push([tube(0.091, 0.091, 0.02, 0.32, 18), paint(0x4e524b)]);
  const MOTOR = [[-0.75, 0], [-0.75, 0.034], [-0.73, 0.041], [0.19, 0.041], [0.19, 0]];
  out.push([lathe(MOTOR, 14), paint(0x575c52)]);
  out.push([tube(0.022, 0.028, 0.03, -0.765, 10), paint(0x1a1b1c)]);
  for (let i = 0; i < 4; i++) {
    const a = Math.PI / 4 + (i * Math.PI) / 2;
    out.push([finGeometry(a, 0.038, 0.12, 0.2, -0.64, 0.004), paint(0x4e524b)]);
  }
  return out;
}

/**
 * A Hedgehog bomb: a 7-inch body with a rounded nose and its contact fuze,
 * drawn in to a long tail tube (the spigot fitted up inside it) with a box
 * of ring tail on the end. Sixty-five pounds, 1.18 m long.
 */
function hhPieces() {
  const out = [];
  const BODY = [
    [-0.05, 0], [-0.05, 0.035], [0.02, 0.07], [0.08, 0.087], [0.10, 0.089],
    [0.40, 0.089], [0.45, 0.084], [0.49, 0.072], [0.52, 0.052], [0.54, 0.026], [0.545, 0],
  ];
  out.push([lathe(BODY, 18), paint(0x3d4536)]);
  out.push([tube(0.091, 0.091, 0.03, 0.28, 18), paint(0x8a2f24)]);
  out.push([tube(0.014, 0.022, 0.04, 0.56, 10), paint(0x8f7638)]);
  // The tail tube and its ring.
  out.push([tube(0.035, 0.035, 0.6, -0.33, 12), paint(0x353b30)]);
  out.push([shroud(0.088, 0.16, -0.555, 0.004, 16), paint(0x353b30)]);
  for (let i = 0; i < 4; i++) {
    out.push([finGeometry((i * Math.PI) / 2 + Math.PI / 4, 0.034, 0.086, 0.16, -0.555, 0.004), paint(0x353b30)]);
  }
  return out;
}

/**
 * A 3-inch RP-3 with its 60 lb head: a long thin motor tube with four square
 * fins at the tail of it, and a blunt six-inch shell screwed on the front.
 */
function rp3Pieces() {
  const out = [];
  out.push([lathe([[-0.93, 0], [-0.93, 0.036], [-0.92, 0.0415], [0.42, 0.0415], [0.42, 0]], 14), paint(0x4f5548)]);
  out.push([lathe([[0.38, 0], [0.38, 0.05], [0.42, 0.074], [0.45, 0.076], [0.72, 0.076], [0.80, 0.068], [0.87, 0.05], [0.915, 0.026], [0.93, 0]], 18), paint(0x5d6650)]);
  out.push([tube(0.0775, 0.0775, 0.03, 0.66, 18), paint(0x8a2f24)]);
  out.push([tube(0.02, 0.026, 0.02, -0.935, 10), paint(0x1a1b1c)]);
  for (let i = 0; i < 4; i++) out.push([finGeometry(Math.PI / 4 + (i * Math.PI) / 2, 0.038, 0.16, 0.2, -0.79, 0.004), paint(0x454b3f)]);
  return out;
}

/** A 70 mm rocket out of a pod: slim, its fins sprung out round the nozzle. */
function hydPieces() {
  const out = [];
  out.push([lathe([[-0.70, 0], [-0.70, 0.030], [-0.68, 0.035], [0.40, 0.035], [0.40, 0]], 12), paint(0xb9bab4)]);
  out.push([lathe([[0.40, 0], [0.40, 0.035], [0.58, 0.034], [0.66, 0.024], [0.70, 0]], 12), paint(0x4f5548)]);
  for (let i = 0; i < 4; i++) out.push([finGeometry((i * Math.PI) / 2, 0.03, 0.09, 0.08, -0.64, 0.003), paint(0x8b8d88)]);
  return out;
}

/**
 * What each kind of round off the wire is drawn as, and how: its pieces, its
 * real length, how long its motor burns, and its fire, all in metres as they
 * are: `jet` how long and how thick the flame is, `smoke` how thick the smoke
 * is laid, how it spreads with the root of its age, how long it stands, how
 * dense and how pale it is. A spun rocket turns about its axis as it goes.
 */
export const ROCKET_KINDS = {
  m13: { pieces: () => rocketPieces(0), len: M13.length, burn: M13.burn, jet: [3.3, 0.16], smoke: { r0: 0.15, grow: 0.42, life: 6, dense: 2.6, tone: 0.72 } },
  rp3: { pieces: rp3Pieces, len: 1.88, burn: MOTORS.rp3.burn, jet: [2.4, 0.11], smoke: { r0: 0.10, grow: 0.30, life: 4, dense: 1.9, tone: 0.72 } },
  hyd: { pieces: hydPieces, len: 1.40, burn: 1.1, jet: [1.8, 0.08], smoke: { r0: 0.07, grow: 0.24, life: 3, dense: 1.7, tone: 0.8 } },
  rbu: { pieces: rbuPieces, len: 1.83, burn: 0.7, jet: [2.6, 0.16], smoke: { r0: 0.14, grow: 0.38, life: 4.5, dense: 2.2, tone: 0.75 } },
  aa12: { pieces: aa12Pieces, len: 0.92, burn: MOTORS.aa12.burn, jet: [1.5, 0.085], smoke: { r0: 0.08, grow: 0.27, life: 3.5, dense: 1.9, tone: 0.8 }, spin: 60 },
  up: { pieces: upPieces, len: 1.52, burn: MOTORS.up.burn, jet: [1.7, 0.085], smoke: { r0: 0.08, grow: 0.26, life: 3.5, dense: 1.7, tone: 0.62 } },
  hh: { pieces: hhPieces, len: 1.18, burn: 0 },
};
/** The kind a round off the wire is: `rk` (1, 'rp3', 'hyd', 'rbu', 'aa12', 'up') or a Hedgehog's bomb. */
export const rocketKind = (rk, hh) => (hh ? 'hh' : ROCKET_KINDS[rk] ? rk : 'm13');

/** A depth bomb's model for the water (see depthcharge.js): the Hedgehog's or an RBU's. */
export function asWeaponGeometry(kind) {
  return rocketGeometry((kind === 'rbu' ? rbuPieces : hhPieces)());
}

// ---------------------------------------------------- rockets in the air --

/**
 * How many times its own size a rocket is drawn at a distance, metres: as it
 * is near to, and out where it would be a speck, up to three times.
 */
export const rocketScale = (d) => Math.min(3, Math.max(1, d / 350));

/**
 * The rockets in flight over the battlefield, each with its motor's flame and
 * the trail it lays while that burns (rocketfire.js). The motor out, it leaves
 * nothing: it is a piece of steel going through the air.
 *
 * How long each has been flying comes off the wire, so one a client only
 * starts to see half-way along its flight is drawn without a flame, which is
 * what a rocket half-way along its flight looks like.
 */
export class Rockets {
  constructor(scene, max = 240) {
    this.max = max;
    this.time = 0;
    this.fire = new RocketFire(scene, { jets: max });
    this.mat = new THREE.MeshLambertMaterial({ vertexColors: true, emissive: 0x15140f });
    // One batch a kind.
    this.kinds = {};
    for (const [k, K] of Object.entries(ROCKET_KINDS)) {
      const mesh = new THREE.InstancedMesh(rocketGeometry(K.pieces()), this.mat, max);
      mesh.instanceMatrix.setUsage(THREE.DynamicDrawUsage);
      mesh.frustumCulled = false;
      mesh.count = 0;
      mesh.visible = false;
      scene.add(mesh);
      this.kinds[k] = { K, mesh, n: 0 };
    }
    this.mesh = this.kinds.m13.mesh;
    this.seen = new Map();
    this.origins = [];
    this.dummy = new THREE.Object3D();
    this.dir = new THREE.Vector3();
    this.fwd = new THREE.Vector3(0, 0, 1);
    this.roll = new THREE.Quaternion();
    this.eye = null;
    this.live = new Set();
  }

  /** One has just been fired from here, as it is drawn: the next new rocket near it is that one. */
  origin(x, y, z) {
    this.origins.push({ x, y, z, t: this.time });
    if (this.origins.length > 192) this.origins.shift();
  }

  /** Call once a frame before the rockets are set, with the camera. */
  begin(dt, camera = null) {
    this.time += dt;
    this.eye = camera ? camera.position : null;
    this.live.clear();
    this.fire.begin(dt);
    while (this.origins.length && this.time - this.origins[0].t > 0.6) this.origins.shift();
    for (const k in this.kinds) this.kinds[k].n = 0;
  }

  /**
   * Place one rocket. `dx/dy/dz` is the line it is flying, as for a shell;
   * `kind` one of ROCKET_KINDS (see rocketKind); `age` how long it has been
   * going, seconds. Returns the next free slot (a count of every rocket set
   * this frame).
   */
  set(n, id, x, y, z, dx, dy, dz, kind = 'm13', age = Infinity) {
    const B = this.kinds[kind] || this.kinds.m13;
    if (B.n >= this.max) return n;
    const K = B.K;
    this.live.add(id);
    let r = this.seen.get(id);
    if (!r) {
      r = { seed: Math.random() * 6.28, tied: false, ox: 0, oy: 0, oz: 0, trail: null };
      this.seen.set(id, r);
    }
    this.dir.set(dx, dy, dz);
    if (this.dir.lengthSq() > 1e-6) this.dir.normalize();
    else this.dir.set(0, 0.3, 1).normalize();
    // The launcher it left is drawn a little off where the simulation has it
    // (the ship rolls under it, and it has tubes): it leaves the tube it is
    // seen to leave, and is on its own line a third of a second later.
    if (!r.tied && age < 0.25) {
      let best = -1, bestD = 30 * 30;
      for (let i = 0; i < this.origins.length; i++) {
        const o = this.origins[i], d2 = (o.x - x) ** 2 + (o.y - y) ** 2 + (o.z - z) ** 2;
        if (d2 < bestD) { best = i; bestD = d2; }
      }
      if (best >= 0) {
        const o = this.origins.splice(best, 1)[0];
        r.tied = true; r.ox = o.x - x; r.oy = o.y - y; r.oz = o.z - z; r.t = age;
      }
    }
    if (r.tied && age < r.t + 0.35) {
      const u = (age - r.t) / 0.35, k = 1 - u * u * (3 - 2 * u);
      x += r.ox * k; y += r.oy * k; z += r.oz * k;
    }
    const D = this.dir, d = this.dummy;
    d.position.set(x, y, z);
    noseAlong(d.quaternion, D.x, D.y, D.z);
    // A spun rocket turns about its own axis as it goes.
    if (K.spin) d.quaternion.multiply(this.roll.setFromAxisAngle(this.fwd, r.seed + age * K.spin));
    const k = this.eye ? rocketScale(this.eye.distanceTo(d.position)) : 1;
    d.scale.setScalar(k);
    d.updateMatrix();
    B.mesh.setMatrixAt(B.n++, d.matrix);

    if (K.jet && age < K.burn) {
      const back = K.len * 0.5 * k;
      const tx = x - D.x * back, ty = y - D.y * back, tz = z - D.z * back;
      // Up to its full length in a twentieth of a second, and dying down over
      // the last of the grain.
      const up = Math.min(1, 0.35 + age / 0.05), down = Math.min(1, (K.burn - age) / 0.12);
      const flick = 0.9 + 0.2 * Math.random();
      this.fire.burn(tx, ty, tz, -D.x, -D.y, -D.z, K.jet[0] * k * up * (0.4 + 0.6 * down) * flick, K.jet[1] * k, 0.5 + 0.5 * down, r.seed);
      if (!r.trail) r.trail = this.fire.trail(K.smoke);
      this.fire.lay(r.trail, tx, ty, tz);
    } else if (r.trail) { this.fire.end(r.trail); r.trail = null; }
    return n + 1;
  }

  /** Nothing beyond what was set this frame is in the air. See Shells.hideFrom. */
  hideFrom() {
    for (const k in this.kinds) {
      const B = this.kinds[k];
      B.mesh.count = B.n;
      B.mesh.visible = B.n > 0;
    }
    // Forget the rockets that have come down.
    for (const [id, r] of this.seen) {
      if (this.live.has(id)) continue;
      if (r.trail) this.fire.end(r.trail);
      this.seen.delete(id);
    }
  }

  flush() {
    for (const k in this.kinds) if (this.kinds[k].n) sendUsed(this.kinds[k].mesh.instanceMatrix, this.kinds[k].n);
    this.fire.flush();
  }
}

// ---------------------------------------------- the launcher in action --

const ease = (u) => {
  const x = Math.min(1, Math.max(0, u));
  return x * x * (3 - 2 * x);
};

// The ground under a lorry that has just put sixteen rockets over its own
// cab: dry dust, and a great deal of it.
const DUST = [0.72, 0.66, 0.55];
const ROCKET_SMOKE = [0.80, 0.79, 0.76];

const _p = new THREE.Vector3();
const _q = new THREE.Quaternion();
const _d = new THREE.Vector3();
const _back = new THREE.Vector3();
const _g = new THREE.Vector3(0, -9.81, 0);

/**
 * A Katyusha going through its drill in the gun park, on a loop.
 *
 *   travel   the rails down on their rest over the cab, loaded
 *   wind-up  the rails come up to the elevation and the shutters drop over
 *            the windscreen; then a pause while the crew get clear and the
 *            firing handle is wound
 *   ripple   sixteen rockets, half a second apart, top and bottom of each rail
 *   settle   the smoke standing round the lorry, the rails still up
 *   lower    the rails back down onto the rest, the shutters up
 *   reload   the rockets put back on the rails one at a time, from the rear
 *
 * `blasts` is the gun smoke the rest of the gun park uses, so the backblast is
 * lit by the same sun; the rockets' fire and trails are rocketfire.js's.
 */
export class LauncherShow {
  constructor(scene, blasts, launcher, groundY = 0) {
    this.scene = scene;
    this.blasts = blasts;
    this.L = launcher;
    this.groundY = groundY;
    this.fire = new RocketFire(scene, { max: 2500, jets: 16 });
    this.flying = [];
    this.flash = 0;
    this.elev = launcher.travel;
    this.shut = 0;
    this.reset();
  }

  reset() {
    this.phase = 'travel';
    this.t = 0;
    this.fired = 0;
    this.loaded = this.L.rockets.length;
    for (const r of this.L.rockets) {
      r.node.visible = true;
      r.node.position.copy(r.home);
    }
    this.L.pose(this.elev, this.shut);
  }

  dispose() {
    for (const f of this.flying) this.scene.remove(f.obj);
    this.flying.length = 0;
    this.fire.dispose();
  }

  /** Advance the drill; returns how hard the scene should be lit by it, 0..1. */
  update(dt) {
    const L = this.L;
    this.t += dt;
    const RAISE = 2.6, ARM = 0.9, GAP = 0.5, SETTLE = 3.2, LOWER = 3.0, LOAD = 0.32;
    switch (this.phase) {
      case 'travel':
        if (this.t > 1.6) this.next('raise');
        break;
      case 'raise': {
        const u = ease(this.t / RAISE);
        this.elev = L.travel + (L.fire - L.travel) * u;
        this.shut = ease(this.t / 1.1);
        if (this.t >= RAISE) this.next('arm');
        break;
      }
      case 'arm':
        if (this.t >= ARM) { this.next('ripple'); this.clock = 0; }
        break;
      case 'ripple':
        this.clock -= dt;
        while (this.clock <= 0 && this.fired < L.order.length) {
          this.launch(L.rockets[L.order[this.fired++]]);
          this.clock += GAP;
        }
        if (this.fired >= L.order.length && this.clock <= 0) this.next('settle');
        break;
      case 'settle':
        if (this.t >= SETTLE) this.next('lower');
        break;
      case 'lower': {
        const u = ease(this.t / LOWER);
        this.elev = L.fire + (L.travel - L.fire) * u;
        this.shut = 1 - ease((this.t - LOWER + 1.1) / 1.1);
        if (this.t >= LOWER) { this.next('reload'); this.loading = 0; }
        break;
      }
      case 'reload': {
        // Back on from the rear of the rails, the order they were fired in.
        const k = Math.floor(this.t / LOAD);
        for (let i = 0; i < L.order.length; i++) {
          const r = L.rockets[L.order[i]];
          if (i < k) { r.node.visible = true; r.node.position.copy(r.home); }
          else if (i === k) {
            const u = ease((this.t - k * LOAD) / LOAD);
            r.node.visible = true;
            r.node.position.copy(r.home);
            r.node.position.z -= (1 - u) * 1.1;
          }
        }
        if (k >= L.order.length) { this.fired = 0; this.next('travel'); }
        break;
      }
      default: break;
    }
    L.pose(this.elev, this.shut);
    this.fire.begin(dt);
    this.fly(dt);
    this.fire.flush();
    this.flash = Math.max(0, this.flash - dt * 3.2);
    return Math.min(1, this.flash);
  }

  next(phase) { this.phase = phase; this.t = 0; }

  /** Light one rocket's motor: it goes up the rail and away. */
  launch(r) {
    r.node.updateMatrixWorld(true);
    r.node.matrixWorld.decompose(_p, _q, _d);
    r.node.visible = false;
    const obj = new THREE.Group();
    const body = this.L.round ? this.L.round() : buildRocket(r.studs);
    obj.add(body);
    obj.position.copy(_p);
    obj.quaternion.copy(_q);
    this.scene.add(obj);
    const axis = new THREE.Vector3(0, 0, 1).applyQuaternion(_q);
    this.flying.push({
      obj, axis, trail: this.fire.trail(ROCKET_KINDS.m13.smoke), age: 0, rail: this.L.railAhead(r), run: 0,
      v: new THREE.Vector3(),
    });

    // The backblast: the jet's own smoke driven back off the rear of the rail,
    // and the dust it lifts off the ground behind the lorry.
    _back.copy(axis).negate();
    const tail = _p.clone().addScaledVector(axis, -M13.length / 2);
    for (let i = 0; i < 2; i++) {
      this.blasts.puff(tail.x + _back.x * i, tail.y + _back.y * i, tail.z + _back.z * i,
        _back.x * (11 + i * 5), _back.y * 6, _back.z * (11 + i * 5), 1.1 + Math.random() * 0.5, 2 + Math.random(), ROCKET_SMOKE, 0.35);
    }
    const gy = this.groundY, s = (Math.random() - 0.5) * 2;
    this.blasts.puff(tail.x + _back.x * 2.6 + s, gy + 0.4, tail.z + _back.z * 2.6 + s,
      _back.x * 5 + s * 2, 0.8 + Math.random(), _back.z * 5 + s * 2, 1.7 + Math.random(), 4 + Math.random() * 2, DUST, 0.4);
    this.flash = Math.max(this.flash, 0.55);
  }

  /** The rockets that are away: up the rail, under power, then coasting. */
  fly(dt) {
    for (let i = this.flying.length - 1; i >= 0; i--) {
      const f = this.flying[i];
      f.age += dt;
      const burning = f.age < M13.burn;
      if (burning) {
        // On the rail it can only go along the rail; once off it, gravity
        // has it too.
        const a = M13.thrust;
        f.v.addScaledVector(f.axis, a * dt);
      }
      if (f.run >= f.rail) f.v.addScaledVector(_g, dt);
      const step = f.v.length() * dt;
      f.run += step;
      f.obj.position.addScaledVector(f.v, dt);
      if (f.run >= f.rail && f.v.lengthSq() > 1) {
        _d.copy(f.v).normalize();
        f.obj.quaternion.setFromUnitVectors(new THREE.Vector3(0, 0, 1), _d);
        f.axis.copy(_d);
      }
      const back = M13.length / 2, p = f.obj.position;
      if (burning) {
        const J = ROCKET_KINDS.m13.jet, tx = p.x - f.axis.x * back, ty = p.y - f.axis.y * back, tz = p.z - f.axis.z * back;
        this.fire.burn(tx, ty, tz, -f.axis.x, -f.axis.y, -f.axis.z,
          J[0] * Math.min(1, 0.35 + f.age / 0.05) * (0.9 + 0.2 * Math.random()), J[1], Math.min(1, 0.4 + (M13.burn - f.age) / 0.12), i);
        this.fire.lay(f.trail, tx, ty, tz);
        this.flash = Math.max(this.flash, f.age < 0.3 ? 0.35 : 0.12);
      } else if (f.trail) { this.fire.end(f.trail); f.trail = null; }
      if (f.age > 6) {
        this.scene.remove(f.obj);
        this.flying.splice(i, 1);
      }
    }
    // What the ripple leaves round the lorry: it stands in its own smoke.
    if (this.phase === 'ripple' && Math.random() < dt * 2) {
      const p = this.L.root.getWorldPosition(_p);
      this.blasts.puff(p.x + (Math.random() - 0.5) * 9, this.groundY + 1.5 + Math.random() * 2,
        p.z + (Math.random() - 0.5) * 9, 0, 0.5, 0, 2 + Math.random(), 6, ROCKET_SMOKE, 0.22);
    }
  }
}
