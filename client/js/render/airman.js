// The men aboard: pilots, gunners, bomb aimers, navigators -- every airman
// in the game, modelled for it (build/people/airman.py): leather helmet and
// goggles, sheepskin jacket, life vest and parachute harness.
//
// He is one skin hung on a skeleton -- hips, spine, neck, shoulders, elbows,
// hips, knees -- each part of him moving with the joint it turns about, so a
// pose is a set of angles and anything between two poses is a blend of them.
// He breathes, looks about him, works his controls or lays his guns; hit, he
// bleeds; killed, he slumps where he sat; and caught by a shell burst close
// enough, he comes apart.
//
// What comes off him -- the blood in the air, a limb or his head thrown
// clear, the pool spreading under him -- is kept by a Gore, one to a scene,
// which moves it each frame and clears it away.
//
// Local frame, as everywhere else: +Z forward, +Y up. His origin is at his
// hips (seated, prone) or between his feet (standing): see POSE_ROOT.

import * as THREE from '../../../vendor/three.module.js';
import { loadPeople, peopleReady, personData, personPaint } from './people.js';

const v3 = (a) => new THREE.Vector3(a[0], a[1], a[2]);

/**
 * His joints, standing at attention with his arms at his sides: metres, his feet
 * on nothing's floor at y 0, his middle line x 0. They are off the skin's own
 * (peopleAirman.data.js; a test holds the two together), which was modelled
 * with his arms held out from him: `lie()` below brings it to this.
 */
export const J = {
  waist: [0, 1.0431, -0.0139],
  neck: [0, 1.6136, 0.0275],
  crown: [0, 1.8288, 0.0477],
  shoulderL: [0.2111, 1.4683, 0.0222],
  elbowL: [0.2111, 1.2133, 0.0222],
  handL: [0.2111, 0.9467, 0.0222],
  hipL: [0.1115, 1.0031, -0.0039],
  kneeL: [0.1115, 0.5643, -0.0039],
  ankleL: [0.1115, 0.1139, -0.0039],
  shoulderR: [-0.2111, 1.4683, 0.0222],
  elbowR: [-0.2111, 1.2133, 0.0222],
  handR: [-0.2111, 0.9467, 0.0222],
  hipR: [-0.1115, 1.0031, -0.0039],
  kneeR: [-0.1115, 0.5643, -0.0039],
  ankleR: [-0.1115, 0.1139, -0.0039],
};

/** How much smaller than the model the men aboard are drawn: 1.68 m in a flying helmet. */
const FIT = 0.92;

let SKIN = null;
/**
 * The skin once it is in: its cuts, its paint, and for each of its fifteen
 * bones the turn that takes it from how he was modelled to how he stands here.
 */
function skin() {
  if (SKIN) return SKIN;
  if (!peopleReady(['airman'])) return null;
  const d = personData('airman');
  const at = (n) => v3(d.joints[n]);
  const lay = (from, to, down, home) => new THREE.Matrix4().makeTranslation(home.x, home.y, home.z)
    .multiply(new THREE.Matrix4().makeRotationFromQuaternion(new THREE.Quaternion().setFromUnitVectors(to.clone().sub(from).normalize(), down)))
    .multiply(new THREE.Matrix4().makeTranslation(-from.x, -from.y, -from.z));
  const off = new THREE.Matrix4().makeTranslation(0, 0, 0);
  const m = { pelvis: off, torso: off, head: off };
  for (const [s, k] of [['l', 'L'], ['r', 'R']]) {
    const down = new THREE.Vector3(0, -1, 0);
    const S = at(`upperarm_${s}`), E = at(`lowerarm_${s}`), H = at(`hand_${s}`), T = at(`thigh_${s}`), C = at(`calf_${s}`), F = at(`foot_${s}`);
    m[`uarm${k}`] = lay(S, E, down, v3(J[`shoulder${k}`]));
    // His forearm hangs with the palm to his thigh, the hand going on straight from it.
    const fore = lay(E, H, down, v3(J[`elbow${k}`]));
    const palm = new THREE.Vector3().crossVectors(at(`index_01_${s}`).sub(at(`pinky_01_${s}`)), at(`middle_01_${s}`).sub(H)).multiplyScalar(k === 'L' ? -1 : 1).transformDirection(fore);
    const a = Math.atan2(palm.x, palm.z), want = k === 'L' ? -1.15 : 1.15;
    const e = J[`elbow${k}`];
    m[`farm${k}`] = new THREE.Matrix4().makeTranslation(e[0], e[1], e[2]).multiply(new THREE.Matrix4().makeRotationY(want - a)).multiply(new THREE.Matrix4().makeTranslation(-e[0], -e[1], -e[2])).multiply(fore);
    m[`hand${k}`] = m[`farm${k}`];
    m[`thigh${k}`] = lay(T, C, down, v3(J[`hip${k}`]));
    const shin = lay(C, F, down, v3(J[`knee${k}`]));
    m[`shin${k}`] = shin;
    // His boot flat, under where his shin has brought his ankle.
    const f = F.clone().applyMatrix4(shin);
    m[`foot${k}`] = new THREE.Matrix4().makeTranslation(f.x - F.x, f.y - F.y, f.z - F.z);
  }
  const mat = personPaint('airman', { lift: 1.45 });
  SKIN = { cuts: d.cuts, bones: d.bones, lay: d.bones.map((n) => m[n]), mat };
  return SKIN;
}
// Which joint of his moves each of the skin's bones.
const DRIVES = {
  torso: 'spine', head: 'neck', uarmL: 'shoulderL', farmL: 'elbowL', handL: 'elbowL', uarmR: 'shoulderR', farmR: 'elbowR', handR: 'elbowR',
  thighL: 'hipL', shinL: 'kneeL', footL: 'kneeL', thighR: 'hipR', shinR: 'kneeR', footR: 'kneeR',
};
const ROUND = new THREE.Sphere(new THREE.Vector3(0, 0, 0), 1.5);
const _p = new THREE.Vector3(), _w = new THREE.Vector3();

/** The skin on these joints: `node(name)` gives what each bone rides, null for one that has gone. */
function dress(node, gone, cut = 0) {
  const S = skin();
  const mesh = new THREE.SkinnedMesh(S.cuts[cut], S.mat);
  const homes = S.bones.map((n) => v3(J[DRIVES[n]] || J.waist));
  const inverse = S.lay.map((m, i) => new THREE.Matrix4().makeTranslation(-homes[i].x, -homes[i].y, -homes[i].z).multiply(m));
  const skeleton = new THREE.Skeleton(S.bones.map((n) => node(n) || gone), inverse);
  mesh.bind(skeleton, new THREE.Matrix4());
  mesh.boundingSphere = ROUND;
  mesh.castShadow = true;
  mesh.userData.keepUv = true;
  // The finer or coarser of him by how big he is in the picture, from the next frame on.
  if (!cut) {
    mesh.onBeforeRender = (r, sc, cam) => {
      if (!cam.isPerspectiveCamera) return;
      const d = _p.setFromMatrixPosition(cam.matrixWorld).distanceTo(_w.setFromMatrixPosition(mesh.matrixWorld)) / cam.projectionMatrix.elements[5];
      mesh.geometry = S.cuts[d < 1.6 ? 0 : d < 7 ? 1 : 2];
    };
  }
  return mesh;
}

let MAT = null;
function materials() {
  if (MAT) return MAT;
  MAT = {
    // Blood: wet, dark, and darker as it dries.
    blood: new THREE.MeshPhongMaterial({ color: 0x4a0606, specular: 0x401010, shininess: 60 }),
    // Where it has soaked into his suit: darker and duller than what is wet.
    stain: new THREE.MeshLambertMaterial({ color: 0x2e0505 }),
    pool: new THREE.MeshPhongMaterial({
      color: 0x4a0707, specular: 0x3a0a0a, shininess: 80,
      transparent: true, opacity: 0.92, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -2,
    }),
    // What a limb shows where it came away: flesh, and the bone in it.
    flesh: new THREE.MeshLambertMaterial({ color: 0x7a1414 }),
    bone: new THREE.MeshLambertMaterial({ color: 0xd8cfb8 }),
  };
  for (const m of Object.values(MAT)) m.userData.painted = true;
  return MAT;
}

// The skeleton: each joint, the joint it hangs from, and how far and how
// thick that length of him is. The pelvis is the root; the spine carries his torso and, through
// it, his neck and his arms.
const BONES = [
  { name: 'spine', parent: null, at: J.waist, to: J.neck, r: 0.15 },
  { name: 'neck', parent: 'spine', at: J.neck, to: J.crown, r: 0.1 },
  { name: 'shoulderL', parent: 'spine', at: J.shoulderL, to: J.elbowL, r: 0.065 },
  { name: 'elbowL', parent: 'shoulderL', at: J.elbowL, to: J.handL, r: 0.055 },
  { name: 'shoulderR', parent: 'spine', at: J.shoulderR, to: J.elbowR, r: 0.065 },
  { name: 'elbowR', parent: 'shoulderR', at: J.elbowR, to: J.handR, r: 0.055 },
  { name: 'hipL', parent: null, at: J.hipL, to: J.kneeL, r: 0.085 },
  { name: 'kneeL', parent: 'hipL', at: J.kneeL, to: J.ankleL, r: 0.065 },
  { name: 'hipR', parent: null, at: J.hipR, to: J.kneeR, r: 0.085 },
  { name: 'kneeR', parent: 'hipR', at: J.kneeR, to: J.ankleR, r: 0.065 },
];
// What comes away whole when he is blown apart, and what it takes with it.
const SEVERABLE = ['neck', 'shoulderL', 'shoulderR', 'elbowL', 'elbowR', 'kneeL', 'kneeR', 'hipL', 'hipR'];

/**
 * The poses, as angles at each joint [x, y, z] in radians, from a man
 * standing at attention. A positive x at the spine or the neck bows him
 * forward; a negative x at a shoulder or a hip swings that limb forward,
 * and a negative x at an elbow bends it, a positive one at a knee.
 */
export const POSES = {
  standing: {},
  // At the controls: thighs forward, shins down, hands out to the wheel.
  pilot: {
    spine: [-0.08, 0, 0], neck: [0.06, 0, 0],
    shoulderL: [-0.55, 0, 0.12], elbowL: [-1.0, 0, 0], shoulderR: [-0.55, 0, -0.12], elbowR: [-1.0, 0, 0],
    hipL: [-1.52, 0, 0.06], kneeL: [1.45, 0, 0], hipR: [-1.52, 0, -0.06], kneeR: [1.45, 0, 0],
  },
  // Seated at a table: the navigator, the wireless operator.
  seated: {
    spine: [0.12, 0, 0], neck: [0.25, 0, 0],
    shoulderL: [-0.35, 0, 0.1], elbowL: [-1.35, 0, 0], shoulderR: [-0.35, 0, -0.1], elbowR: [-1.35, 0, 0],
    hipL: [-1.5, 0, 0.08], kneeL: [1.5, 0, 0], hipR: [-1.5, 0, -0.08], kneeR: [1.5, 0, 0],
  },
  // At his guns: arms up and out to the spade grips, his eye to the sight.
  gunner: {
    spine: [0.05, 0, 0], neck: [0.0, 0, 0],
    shoulderL: [-1.3, 0, 0.18], elbowL: [-0.35, 0, 0], shoulderR: [-1.3, 0, -0.18], elbowR: [-0.35, 0, 0],
    hipL: [-1.45, 0, 0.12], kneeL: [1.4, 0, 0], hipR: [-1.45, 0, -0.12], kneeR: [1.4, 0, 0],
  },
  // Standing to a gun at her waist: feet apart, both hands on the grips before his belt.
  waist: {
    spine: [0.24, 0, 0], neck: [-0.10, 0, 0],
    shoulderL: [-0.70, 0, 0.16], elbowL: [-0.85, 0, 0], shoulderR: [-0.70, 0, -0.16], elbowR: [-0.85, 0, 0],
    hipL: [-0.42, 0, 0.14], kneeL: [0.62, 0, 0], hipR: [-0.12, 0, -0.14], kneeR: [0.40, 0, 0],
  },
  // Kneeling at his guns, where there is no room to sit: the Fortress's
  // tail gunner, on his knees on a bicycle seat.
  kneeling: {
    spine: [0.2, 0, 0], neck: [-0.15, 0, 0],
    shoulderL: [-1.25, 0, 0.18], elbowL: [-0.4, 0, 0], shoulderR: [-1.25, 0, -0.18], elbowR: [-0.4, 0, 0],
    hipL: [-0.3, 0, 0.1], kneeL: [1.6, 0, 0], hipR: [-0.3, 0, -0.1], kneeR: [1.6, 0, 0],
  },
  // The bomb aimer, flat on his front over the sight, head up.
  prone: {
    neck: [-0.95, 0, 0],
    shoulderL: [-2.5, 0, 0.25], elbowL: [-1.2, 0, 0], shoulderR: [-2.5, 0, -0.25], elbowR: [-1.2, 0, 0],
    hipL: [0, 0, 0.06], kneeL: [0.15, 0, 0], hipR: [0, 0, -0.06], kneeR: [0.15, 0, 0],
  },
  // Hit, and alive: bent over, one hand pressed to the wound.
  wounded: {
    spine: [0.42, 0, 0.08], neck: [0.5, 0.25, 0],
    shoulderL: [-0.4, 0, 0.1], elbowL: [-0.6, 0, 0], shoulderR: [-0.75, 0, 0.55], elbowR: [-2.0, 0, 0],
    hipL: [-1.5, 0, 0.1], kneeL: [1.5, 0, 0], hipR: [-1.5, 0, -0.1], kneeR: [1.5, 0, 0],
  },
  // Dead where he sat: slumped forward and over, his arms hanging.
  dead: {
    spine: [0.75, 0, 0.22], neck: [0.85, 0.35, 0.3],
    shoulderL: [0.05, 0, 0.12], elbowL: [-0.25, 0, 0], shoulderR: [0.1, 0, -0.08], elbowR: [-0.15, 0, 0],
    hipL: [-1.5, 0, 0.14], kneeL: [1.35, 0, 0], hipR: [-1.5, 0, -0.04], kneeR: [1.55, 0, 0],
  },
};
// Where his origin is, for each pose: at his hips when he sits or lies, and
// between his feet when he stands. The offset puts the pelvis there.
const SEATED_POSES = new Set(['pilot', 'seated', 'gunner', 'kneeling', 'wounded', 'dead', 'prone']);
// Prone: laid on his front, the whole of him turned about his hips.
const ROOT_TURN = { prone: [Math.PI / 2, 0, 0] };

/**
 * One man. `pose` is what he is doing (see POSES); `scale` makes him
 * smaller where the turret he sits in is smaller than a man; `seed` makes
 * no two of him fidget in step.
 *
 * `userData.update(dt)` moves him; `userData.hit(at, power, gore)` hurts
 * him, `at` a point in the world, `power` from a splinter (under 1) to a
 * shell bursting at his elbow (3 and over); `userData.alive` says whether
 * he still is.
 */
export function airman(opts = {}) {
  const M = materials();
  // (Heavy bombers' turrets were built for small men, and their crews picked for it.)
  const S = (opts.scale || 1) * FIT;
  const root = new THREE.Group();
  root.userData.airman = true;
  const body = new THREE.Group();
  body.scale.setScalar(S);
  root.add(body);
  // The pelvis, put where the pose wants his origin.
  const pelvis = new THREE.Group();
  body.add(pelvis);
  const bones = {};
  for (const b of BONES) {
    const node = new THREE.Group();
    node.position.copy(v3(b.at).sub(v3(b.parent ? BONES.find((q) => q.name === b.parent).at : J.waist)));
    (b.parent ? bones[b.parent].node : pelvis).add(node);
    // The length of him that hangs from it, for what strikes him.
    bones[b.name] = { node, along: v3(b.to).sub(v3(b.at)), r: b.r, now: [0, 0, 0], want: [0, 0, 0] };
  }
  // His skin, as soon as it is in.
  const wear = () => {
    if (root.userData.skin || !skin()) return;
    const mesh = dress((n) => (st.gone.has(DRIVES[n]) ? null : DRIVES[n] ? bones[DRIVES[n]].node : pelvis), pelvis);
    root.userData.skin = mesh;
    body.add(mesh);
  };

  let pose = opts.pose || 'standing';
  const rand = mulberry((opts.seed ?? Math.floor(Math.random() * 1e9)) >>> 0);
  const st = {
    alive: true, hurt: 0, t: rand() * 10, blend: 1,
    look: [0, 0], lookWant: [0, 0], lookNext: 0,
    bleeds: [], pool: null, poolGrow: 0, gone: new Set(),
  };

  const setPose = (name, snap = false) => {
    pose = name;
    const P = POSES[name] || {};
    for (const [k, b] of Object.entries(bones)) {
      const a = P[k] || [0, 0, 0];
      b.want = a.slice();
      if (snap) b.now = a.slice();
    }
    // The origin: seated and lying at his hips, standing between his feet.
    pelvis.position.set(0, SEATED_POSES.has(name) ? 0 : J.waist[1], 0);
    pelvis.position.z = -J.waist[2];
    const rt = ROOT_TURN[name] || [0, 0, 0];
    body.rotation.set(rt[0], rt[1], rt[2]);
    if (snap) apply();
  };
  const apply = () => {
    for (const b of Object.values(bones)) b.node.rotation.set(b.now[0], b.now[1], b.now[2]);
  };

  /** One frame of him: the pose eased toward, and whatever he does in it. */
  const update = (dt) => {
    st.t += dt;
    const t = st.t;
    // Toward the pose: quickly when he is thrown, slowly as he slumps.
    const rate = st.alive ? 4 : 2.2;
    const k = 1 - Math.exp(-rate * dt);
    for (const b of Object.values(bones)) for (let c = 0; c < 3; c++) b.now[c] += (b.want[c] - b.now[c]) * k;
    if (st.alive) {
      // Breathing, faster and shallower when he is hit.
      const br = st.hurt ? 3.4 : 1.5;
      bones.spine.node.rotation.set(bones.spine.now[0] + Math.sin(t * br) * (st.hurt ? 0.03 : 0.012), bones.spine.now[1], bones.spine.now[2]);
      // Where he is looking: a man in a bomber over a target does not stop
      // looking about him. A new place every few seconds, turned to briskly.
      st.lookNext -= dt;
      if (st.lookNext <= 0) {
        st.lookNext = 1.2 + rand() * 3.5;
        const wide = pose === 'pilot' || pose === 'prone' ? 0.35 : 0.8;
        st.lookWant = [(rand() - 0.5) * 0.4, (rand() - 0.5) * 2 * wide];
        if (st.hurt) st.lookWant = [0.5 + rand() * 0.3, (rand() - 0.5) * 0.4];
      }
      for (let c = 0; c < 2; c++) st.look[c] += (st.lookWant[c] - st.look[c]) * (1 - Math.exp(-3 * dt));
      const n = bones.neck;
      n.node.rotation.set(n.now[0] + st.look[0], n.now[1] + st.look[1], n.now[2]);
      // His hands at work: a pilot's on the wheel, a gunner's on his grips.
      for (const sd of ['L', 'R']) {
        const e = bones[`elbow${sd}`];
        const w = pose === 'pilot' ? Math.sin(t * 0.9 + (sd === 'L' ? 0 : 0.4)) * 0.06
          : pose === 'gunner' || pose === 'kneeling' ? Math.sin(t * 2.3) * 0.04 : 0;
        e.node.rotation.set(e.now[0] + w, e.now[1], e.now[2]);
        const s = bones[`shoulder${sd}`];
        s.node.rotation.set(s.now[0], s.now[1], s.now[2]);
      }
      for (const name of ['hipL', 'hipR', 'kneeL', 'kneeR']) {
        const b = bones[name];
        b.node.rotation.set(b.now[0], b.now[1], b.now[2]);
      }
    } else {
      apply();
    }
    // The wounds bleed: a drop now and then, and the pool under him spreads.
    for (const w of st.bleeds) {
      w.next -= dt;
      if (w.next <= 0 && w.gore && w.life > 0) {
        w.next = st.alive ? 0.5 + rand() * 0.8 : 0.15 + rand() * 0.3;
        w.mark.updateMatrixWorld(true);
        const at = new THREE.Vector3().setFromMatrixPosition(w.mark.matrixWorld);
        w.gore.spray(at, new THREE.Vector3(0, -0.4, 0), w.spurt ? 10 : 2, w.spurt ? 2.6 : 0.5);
      }
      w.life -= dt;
    }
    if (st.pool) {
      st.poolGrow = Math.min(1, st.poolGrow + dt / (st.alive ? 30 : 6));
      // No more than will fit on a seat pan or a turret floor.
      const r = (0.08 + st.poolGrow * (st.alive ? 0.1 : 0.2)) * S;
      st.pool.scale.set(r, 1, r * 1.25);
    }
  };

  /** The point on the line down a length of him nearest `at` (in that joint's own frame). */
  const near = (b, at) => {
    b.node.updateMatrixWorld(true);
    const p = b.node.worldToLocal(at.clone());
    const k = Math.max(0.1, Math.min(0.9, p.dot(b.along) / b.along.lengthSq()));
    return { p, on: b.along.clone().multiplyScalar(k) };
  };

  /** A splat of blood on the piece of him nearest `at`, stuck to it. */
  const splat = (b, at, size) => {
    // Pulled in to his surface there, on the side the hit came from.
    const { p: local, on } = near(b, at);
    const dir = local.sub(on).addScaledVector(b.along, 0);
    if (dir.lengthSq() < 1e-6) dir.set(0, 0, 1);
    dir.normalize();
    const p = on.addScaledVector(dir, b.r);
    // A stain rather than a lump: a few flat, dark, wet patches run together
    // round where it went in, lying on the cloth.
    const s = new THREE.Group();
    s.position.copy(p);
    s.lookAt(p.clone().add(dir));
    s.rotateX(Math.PI / 2);
    const n = 3 + Math.floor(rand() * 3);
    for (let i = 0; i < n; i++) {
      const d = new THREE.Mesh(blob(), i ? M.stain : M.blood);
      const r = size * (i ? 0.45 + rand() * 0.4 : 0.6);
      d.position.set((rand() - 0.5) * size * 1.4, 0, (rand() - 0.5) * size * 1.4 - (i ? size * 0.5 : 0));
      d.scale.set(r, r * 0.12, r * (1 + rand() * 0.8));
      s.add(d);
    }
    b.node.add(s);
    return s;
  };

  /** The piece of him nearest a point in the world. */
  const nearest = (at) => {
    let best = null, bd = Infinity;
    for (const [name, b] of Object.entries(bones)) {
      if (st.gone.has(name)) continue;
      const { p, on } = near(b, at);
      const d = p.distanceTo(on) - b.r;
      if (d < bd) { bd = d; best = name; }
    }
    return best;
  };

  /** A piece of him taken off, with all it carries, and thrown clear. */
  const sever = (name, at, gore) => {
    const b = bones[name];
    if (!b || st.gone.has(name)) return;
    const before = new Set(st.gone);
    const mark = (n) => { st.gone.add(n); for (const q of BONES) if (q.parent === n) mark(q.name); };
    mark(name);
    // The stump: what is left where it came away, on the piece it came off.
    const parent = b.node.parent;
    const stump = new THREE.Group();
    stump.position.copy(b.node.position);
    const flesh = new THREE.Mesh(blob(), M.flesh);
    flesh.scale.set(0.07, 0.05, 0.07);
    stump.add(flesh);
    const bone = new THREE.Mesh(blob(), M.bone);
    bone.scale.set(0.022, 0.05, 0.022);
    bone.position.y = -0.02;
    stump.add(bone);
    parent.add(stump);
    // And the piece, out into the world with its own torn end.
    b.node.updateMatrixWorld(true);
    const end = new THREE.Mesh(blob(), M.flesh);
    end.scale.set(0.065, 0.045, 0.065);
    b.node.add(end);
    // His skin where that was is drawn in to the stump, and what came away has a
    // skin of its own, the rest of it drawn in the same way.
    const mesh = root.userData.skin;
    if (mesh) {
      const none = new THREE.Group();
      none.scale.setScalar(1e-5);
      stump.add(none);
      const off = (n) => DRIVES[n] && st.gone.has(DRIVES[n]) && !before.has(DRIVES[n]);
      SKIN.bones.forEach((n, i) => { if (off(n)) mesh.skeleton.bones[i] = none; });
      const gone = new THREE.Group();
      gone.scale.setScalar(1e-5);
      b.node.add(gone);
      b.node.add(dress((n) => (off(n) ? bones[DRIVES[n]].node : null), gone, 1));
    }
    st.bleeds.push({ mark: stump, gore, next: 0, life: 9, spurt: true });
    if (gore) gore.throw(b.node, at);
  };

  /**
   * Hurt. `power` under 1 wounds him; 1 and over kills him; 3 and over takes
   * whatever it hit off him. Blood goes where it went in, and he bleeds into
   * what he is sitting on.
   */
  const hit = (at, power = 1, gore = null) => {
    root.updateMatrixWorld(true);
    const name = nearest(at);
    if (!name) return;
    const b = bones[name];
    const size = 0.04 + Math.min(1, power) * 0.04;
    const mark = splat(b, at, size);
    if (gore) {
      // What goes into the air: away from the burst, more of it the harder.
      const out = new THREE.Vector3().copy(b.along).multiplyScalar(0.5).applyMatrix4(b.node.matrixWorld).sub(at).normalize();
      mark.updateMatrixWorld(true);
      const from = new THREE.Vector3().setFromMatrixPosition(mark.matrixWorld);
      gore.spray(from, out.multiplyScalar(2.5 + power * 2), Math.round(14 + power * 22), 1 + power);
    }
    st.bleeds.push({ mark, gore, next: 0.1, life: st.alive ? 25 : 12, spurt: false });
    if (power >= 3 && name !== 'spine') sever(SEVERABLE.includes(name) ? name : 'neck', at, gore);
    else if (power >= 3) sever(rand() < 0.5 ? 'neck' : (rand() < 0.5 ? 'shoulderL' : 'shoulderR'), at, gore);
    if (power >= 1 || st.hurt >= 1) {
      if (st.alive) {
        st.alive = false;
        // A prone man stays down; anyone else slumps where he is.
        setPose(pose === 'prone' ? 'prone' : 'dead');
        if (pose === 'prone') for (const b2 of Object.values(bones)) b2.want = [0, 0, 0];
      }
    } else {
      st.hurt += power;
      if (pose !== 'prone') setPose('wounded');
    }
    // The pool under him: on whatever he is sitting or lying on.
    if (!st.pool) {
      st.pool = new THREE.Mesh(disc(), M.pool);
      st.pool.position.set(0.02 * S, SEATED_POSES.has(pose) ? (pose === 'prone' ? -0.14 : -0.06) * S : 0.01, 0.05 * S);
      st.pool.scale.setScalar(0.08 * S);
      st.pool.renderOrder = 1;
      root.add(st.pool);
    }
  };

  setPose(pose, true);
  if (skin()) wear();
  else if (typeof document !== 'undefined') loadPeople(['airman']).then(wear, (e) => console.warn('the airmen could not be fetched:', e.message));
  root.userData.update = update;
  root.userData.hit = hit;
  root.userData.setPose = (name) => { if (st.alive) setPose(name); };
  root.userData.bones = bones;
  // What he was made as, so another can be put in his place.
  root.userData.spec = { pose: opts.pose || 'standing', scale: opts.scale || 1, seed: (opts.seed || 0) + 7919 };
  Object.defineProperty(root.userData, 'wounded', { get: () => st.hurt > 0, enumerable: true });
  Object.defineProperty(root.userData, 'alive', { get: () => st.alive, enumerable: true });
  Object.defineProperty(root.userData, 'pose', { get: () => pose, enumerable: true });
  return root;
}

// A little round blob, for blood, flesh and bone; and a flat disc for a pool.
let BLOB = null;
function blob() { return BLOB || (BLOB = new THREE.SphereGeometry(1, 8, 6)); }
let DISC = null;
function disc() {
  if (DISC) return DISC;
  DISC = new THREE.CircleGeometry(1, 18);
  DISC.rotateX(-Math.PI / 2);
  return DISC;
}

function mulberry(a) {
  return () => {
    a |= 0; a = (a + 0x6d2b79f5) | 0;
    let t = Math.imul(a ^ (a >>> 15), 1 | a);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

/**
 * What comes off the men aboard, in one scene: blood in the air, falling and
 * thinning out, and whatever was blown off them, tumbling away under her.
 * `update(dt)` each frame; `clear()` when the aeroplane is changed.
 */
export class Gore {
  constructor(scene) {
    this.scene = scene;
    this.max = 900;
    const geo = new THREE.SphereGeometry(1, 5, 4);
    this.drops = new THREE.InstancedMesh(geo, new THREE.MeshLambertMaterial({ color: 0x6a0b0b }), this.max);
    this.drops.instanceMatrix.setUsage(THREE.DynamicDrawUsage);
    this.drops.frustumCulled = false;
    this.drops.count = 0;
    scene.add(this.drops);
    this.live = [];
    this.pieces = [];
    this.m = new THREE.Matrix4();
    this.q = new THREE.Quaternion();
    this.s = new THREE.Vector3();
  }

  /** `n` drops of blood from `at`, thrown along `v` and scattered by `spread`, metres a second. */
  spray(at, v, n = 10, spread = 1) {
    for (let i = 0; i < n && this.live.length < this.max; i++) {
      this.live.push({
        p: at.clone(),
        v: v.clone().add(new THREE.Vector3((Math.random() - 0.5) * spread, (Math.random() - 0.3) * spread, (Math.random() - 0.5) * spread)),
        r: 0.008 + Math.random() * 0.02,
        t: 0, life: 0.8 + Math.random() * 1.2,
      });
    }
  }

  /** A piece of a man, taken off him and thrown clear: tumbling, falling, bleeding. */
  throw(node, from) {
    node.updateMatrixWorld(true);
    const at = new THREE.Vector3(), q = new THREE.Quaternion(), s = new THREE.Vector3();
    node.matrixWorld.decompose(at, q, s);
    node.parent.remove(node);
    node.position.copy(at);
    node.quaternion.copy(q);
    node.scale.copy(s);
    this.scene.add(node);
    const out = at.clone().sub(from).normalize();
    this.pieces.push({
      node, t: 0,
      v: out.multiplyScalar(4 + Math.random() * 4).add(new THREE.Vector3(0, 2.5, 0)),
      w: new THREE.Vector3(Math.random() - 0.5, Math.random() - 0.5, Math.random() - 0.5).multiplyScalar(14),
      next: 0,
    });
  }

  update(dt) {
    const g = 9.8;
    for (let i = this.live.length - 1; i >= 0; i--) {
      const d = this.live[i];
      d.t += dt;
      if (d.t > d.life) { this.live.splice(i, 1); continue; }
      d.v.y -= g * dt;
      d.v.multiplyScalar(Math.exp(-1.4 * dt));
      d.p.addScaledVector(d.v, dt);
    }
    for (let i = this.pieces.length - 1; i >= 0; i--) {
      const p = this.pieces[i];
      p.t += dt;
      p.v.y -= g * dt;
      p.node.position.addScaledVector(p.v, dt);
      p.node.rotation.x += p.w.x * dt;
      p.node.rotation.y += p.w.y * dt;
      p.node.rotation.z += p.w.z * dt;
      // A trail of blood off the torn end as it goes.
      p.next -= dt;
      if (p.next <= 0 && p.t < 3) { p.next = 0.05; this.spray(p.node.position, p.v.clone().multiplyScalar(0.3), 2, 0.4); }
      if (p.t > 8) { this.scene.remove(p.node); this.pieces.splice(i, 1); }
    }
    const n = Math.min(this.max, this.live.length);
    for (let i = 0; i < n; i++) {
      const d = this.live[i];
      const k = 1 - d.t / d.life;
      this.s.setScalar(d.r * (0.4 + 0.6 * k));
      this.m.compose(d.p, this.q, this.s);
      this.drops.setMatrixAt(i, this.m);
    }
    this.drops.count = n;
    this.drops.instanceMatrix.needsUpdate = true;
  }

  clear() {
    this.live.length = 0;
    for (const p of this.pieces) this.scene.remove(p.node);
    this.pieces.length = 0;
    this.drops.count = 0;
  }
}
