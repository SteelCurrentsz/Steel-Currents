// The men aboard: pilots, gunners, bomb aimers, navigators -- every airman
// in the game, modelled for it (build/people/airman.py): leather helmet and
// goggles, sheepskin jacket, life vest and parachute harness.
//
// He is one skin hung on a skeleton -- hips, spine, neck, shoulders, elbows,
// hips, knees -- each part of him moving with the joint it turns about, so a
// pose is a set of angles and anything between two poses is a blend of them.
// He breathes, looks about him, works his controls or lays his guns; hit, he
// is jolted by it and shows the hole where it went in; killed, he hangs loose in his
// straps, swaying as she banks, or goes down on her floor (ragdoll.js); and caught
// by a shell burst close enough, he comes apart at his joints.
//
// What comes off him -- the blood in the air and up her sides, what was inside him,
// the pool spreading under him -- is kept by a Gore, one to a scene,
// which moves it each frame and clears it away.
//
// Local frame, as everywhere else: +Z forward, +Y up. His origin is at his
// hips (seated, prone) or between his feet (standing): see POSE_ROOT.

import * as THREE from '../../../vendor/three.module.js';
import { bloodClock, bloodMark, CAST, DENT, fleshPiece, mark, NOISE, POOLS, SOAK, soakOn, Spilled, Spray, SPOTS, Stains, Thrown, WET, WOUNDS } from './gore.js';
import { loadPeople, peopleReady, personData, personPaint, pointsOf, skinNear } from './people.js';
import { Doll, PARTS } from './ragdoll.js';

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

/** His own copy of the aircrew's paint, with his wounds in it. They all share one program. */
function bloodied(mat, wounds) {
  const m = new THREE.MeshPhongMaterial().copy(mat);
  m.userData = { ...mat.userData };
  const HAS = `uniform vec4 uWound[${WOUNDS}]; varying vec3 vBody;\n#define WOUND(i) uWound[i]\n`;
  m.onBeforeCompile = (s, r) => {
    mat.onBeforeCompile(s, r);
    s.uniforms.uWound = wounds;
    s.vertexShader = `${HAS}${s.vertexShader}`.replace('#include <begin_vertex>', `vec3 laid = position;\n${DENT}\n  vec3 transformed = laid;\n  vBody = position;`);
    s.fragmentShader = `${HAS}float soaked = 0.0;\n${NOISE}\n${s.fragmentShader}`
      .replace('#include <map_fragment>', `#include <map_fragment>\n${SOAK}`).replace('#include <normal_fragment_begin>', WET);
  };
  m.customProgramCacheKey = () => `${mat.customProgramCacheKey()}-bloodied`;
  return m;
}

/** What he is hung on when nothing holds him up, standing at attention, `S` times his size. */
const hung = {};
function restOf(S) {
  return (hung[S] ||= (() => {
    const at = (n, x = 0, y = 0, z = 0) => v3(J[n]).add(new THREE.Vector3(x, y, z)).multiplyScalar(S);
    const side = (k) => ({ S: at(`shoulder${k}`), E: at(`elbow${k}`), H: at(`hand${k}`), T: at(`hand${k}`, 0, -0.13), P: at(`hip${k}`), K: at(`knee${k}`), A: at(`ankle${k}`), O: at(`ankle${k}`, 0, -0.084, 0.15) });
    return { W: at('waist'), N: at('neck'), C: at('neck', 0, 0.10, 0.01), L: side('L'), R: side('R') };
  })());
}
/** What of a man comes away at each joint, as the ragdoll names it. */
const TAKES = { neck: 'head', shoulderL: 'uarmL', shoulderR: 'uarmR', elbowL: 'farmL', elbowR: 'farmR', hipL: 'thighL', hipR: 'thighR', kneeL: 'shinL', kneeR: 'shinR' };
const BROAD = { torso: 2.3, head: 1.15, uarm: 1.08, farm: 0.9, hand: 0.65, thigh: 1.45, shin: 1.08, foot: 0.85 };
const broad = (part) => BROAD[part.replace(/[LR]$/, '')];
/** How thick each length of him is, for what goes through him. */
const THICK = { neck: 0.10, spine: 0.15, shoulderL: 0.06, shoulderR: 0.06, elbowL: 0.05, elbowR: 0.05, hipL: 0.085, hipR: 0.085, kneeL: 0.065, kneeR: 0.065 };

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
const _p = new THREE.Vector3(), _w = new THREE.Vector3(), _w2 = new THREE.Vector3();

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

// The skeleton: each joint, the joint it hangs from, and how far and how
// thick that length of him is. The pelvis is the root; the spine carries his torso and, through
// it, his neck and his arms.
const UP = new THREE.Vector3(0, 1, 0);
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
  // Hit on his feet, and still on them: bent over, holding on to it.
  hurt: {
    spine: [0.62, 0, 0.1], neck: [0.35, 0.25, 0],
    shoulderL: [-0.5, 0, 0.1], elbowL: [-0.7, 0, 0], shoulderR: [-0.6, 0, 0.45], elbowR: [-1.8, 0, 0],
    hipL: [-0.55, 0, 0.12], kneeL: [0.85, 0, 0], hipR: [-0.35, 0, -0.12], kneeR: [0.75, 0, 0],
  },
  // Killed on his feet: his knees went, and he is folded up over them on the floor.
  fallen: {
    spine: [0.85, 0, 0.24], neck: [0.6, 0.4, 0.3],
    shoulderL: [-0.35, 0, 0.2], elbowL: [-0.5, 0, 0], shoulderR: [-0.2, 0, -0.25], elbowR: [-0.35, 0, 0],
    hipL: [-1.38, 0, 0.2], kneeL: [2.55, 0, 0], hipR: [-1.32, 0, -0.16], kneeR: [2.5, 0, 0],
  },
};
// Where his origin is, for each pose: at his hips when he sits or lies, and
// between his feet when he stands. The offset puts the pelvis there.
const SEATED_POSES = new Set(['pilot', 'seated', 'gunner', 'kneeling', 'wounded', 'dead', 'prone']);
// How high his hips come in the poses that let them down.
const HIPS = { fallen: 0.25, hurt: J.waist[1] - 0.09 };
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
    const mesh = dress((n) => (DRIVES[n] ? bones[DRIVES[n]].node : pelvis), pelvis);
    root.userData.skin = mesh;
    body.add(mesh);
    if (st.wounds.length) bloody();
    if (st.doll) loose();
  };

  let pose = opts.pose || 'standing';
  const rand = mulberry((opts.seed ?? Math.floor(Math.random() * 1e9)) >>> 0);
  const st = {
    alive: true, hurt: 0, t: rand() * 10, blend: 1,
    look: [0, 0], lookWant: [0, 0], lookNext: 0,
    bleeds: [], pool: null, poolGrow: 0, wounds: [], jolt: [0, 0, 0], jv: [0, 0, 0], doll: null, bodies: null,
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
    st.hips = SEATED_POSES.has(name) ? 0 : HIPS[name] ?? J.waist[1];
    pelvis.position.set(0, snap || !st.hips ? st.hips : pelvis.position.y, 0);
    pelvis.position.z = -J.waist[2];
    const rt = ROOT_TURN[name] || [0, 0, 0];
    body.rotation.set(rt[0], rt[1], rt[2]);
    if (snap) apply();
  };
  const apply = () => {
    for (const b of Object.values(bones)) b.node.rotation.set(b.now[0], b.now[1], b.now[2]);
  };

  /** What carries bone `n` of him, and where that turns, standing. */
  const nodeOf = (n) => (DRIVES[n] ? bones[DRIVES[n]].node : pelvis);
  const homeOf = (n) => v3(J[DRIVES[n]] || J.waist);

  /** His wounds put into his paint. */
  const bloody = () => {
    const mesh = root.userData.skin;
    if (!mesh) return;
    if (!st.paint) {
      st.seen = { value: Array.from({ length: WOUNDS }, () => new THREE.Vector4(0, 0, 0, 0)) };
      st.paint = bloodied(SKIN.mat, st.seen);
      mesh.material = st.paint;
    }
    st.wounds.forEach((w, i) => st.seen.value[i].copy(w));
  };

  /**
   * Which bone of him `at` is nearest, and where on his skin that is: `{ part, in, out, world }`, in and
   * out as he was modelled (out: the far side of him from there), `world` the place itself.
   */
  const struck = (at) => {
    const joint = nearest(at), part = { spine: 'torso', ...TAKES }[joint];
    const { p, on } = near(bones[joint], at), way = p.clone().sub(on);
    if (way.lengthSq() < 1e-6) way.set(0, 0, 1);
    way.normalize().multiplyScalar(THICK[joint]);
    const found = { joint, part, in: null, out: null, world: bones[joint].node.localToWorld(on.clone().add(way)) };
    if (skin()) {
      const i = SKIN.bones.indexOf(part), home = homeOf(part), back = _im.copy(SKIN.lay[i]).invert(), pts = pointsOf('airman');
      found.in = skinNear(pts, i, on.clone().add(way).add(home).applyMatrix4(back), new THREE.Vector3());
      found.out = skinNear(pts, i, on.clone().sub(way).add(home).applyMatrix4(back), new THREE.Vector3());
    }
    return found;
  };

  /** Where a place on bone `part` of him, as he was modelled, is in the world now. */
  const where = (part, at, out) => {
    out.copy(at);
    if (!skin()) return out.setFromMatrixPosition(nodeOf(part).matrixWorld);
    const i = SKIN.bones.indexOf(part), k = PARTS.indexOf(part), b = st.bodies?.find((q) => q.piece.bones.includes(k));
    out.applyMatrix4(SKIN.lay[i]);
    if (b) return out.multiplyScalar(S).applyMatrix4(b.m[k]).applyMatrix4(st.frame.matrixWorld);
    return out.sub(homeOf(part)).applyMatrix4(nodeOf(part).matrixWorld);
  };

  // ------------------------------------------------------ dead: nothing holds him up

  /**
   * Let go. A man in a seat, or at his guns, stays in it by his straps, and the rest of him hangs;
   * a man on his feet goes down. `cuts` what comes away, (from) where what did it was.
   */
  const letGo = (gore, cuts, from, power) => {
    const F = st.frame = gore.scene, D = st.doll = new Doll(restOf(S));
    D.nil = 1e-5;
    F.updateWorldMatrix(true, false);
    root.updateMatrixWorld(true);
    const inF = new THREE.Matrix4().copy(F.matrixWorld).invert(), m = new THREE.Matrix4();
    const of = (i) => { const n = PARTS[i], h = homeOf(n); return m.copy(inF).multiply(nodeOf(n).matrixWorld).multiply(_im.makeTranslation(-h.x, -h.y, -h.z)).multiply(_im2.makeScale(1 / S, 1 / S, 1 / S)); };
    D.stand(of, _a.set(0, 0, 0));
    st.sat = SEATED_POSES.has(pose) && pose !== 'prone' ? ['G', 'PL', 'PR', 'KL', 'KR'] : null;
    if (st.sat) {
      // Each place of him that is held, in his seat's own frame.
      const back = inF.clone().multiply(pelvis.matrixWorld).invert();
      st.pinned = st.sat.map((n) => { const a = D.at[n]; return [a, D.get(a, new THREE.Vector3()).applyMatrix4(back)]; });
    }
    // What is under him: her floor, or if he is below that or she has none, what he was on.
    let low = Infinity, hx = D.p[0], hz = D.p[2];
    for (const i of D.live) low = Math.min(low, D.p[i * 3 + 1] - D.r[i]);
    const hip = D.p[1], his = gore.floor(hx, hz), hers = his !== null && his < hip - 0.12;
    const round = gore.walk ? 9 : st.sat ? 0 : 0.8;
    st.env = {
      g: gore.g, pins: st.sat ? {} : null,
      floor: (x, y, z) => {
        if (hers) { const f = gore.floor(x, z); return f === null ? low : f; }
        return Math.hypot(x - hx, z - hz) < round ? low : -1e9;
      },
      side: hers ? gore.env.side : gore.walk ? (p, k, r) => {
        // In a turret under her, or out in her tail: its own walls are round him.
        const x = p[k] - hx, z = p[k + 2] - hz, d = Math.hypot(x, z), most = 0.62 - r;
        if (d <= most) return false;
        p[k] = hx + x / d * most; p[k + 2] = hz + z / d * most;
        return true;
      } : null,
    };
    if (st.sat) {
      // The back of his seat, and what he sat at, before him.
      const side = st.env.side, seat = new THREE.Matrix4(), seatIn = new THREE.Matrix4(), q = new THREE.Vector3(), top = new Set(['N', 'C', 'SL', 'SR', 'W'].map((n) => D.at[n]));
      st.seat = () => { seat.copy(_im.copy(F.matrixWorld).invert()).multiply(pelvis.matrixWorld); seatIn.copy(seat).invert(); };
      st.env.side = (p, k, r, o) => {
        if (!top.has(k / 3) || D.cuts.has(1)) return side ? side(p, k, r, o) : false;
        q.set(p[k], p[k + 1], p[k + 2]).applyMatrix4(seatIn);
        const z = Math.max(-0.16, Math.min(0.62, q.z));
        if (z === q.z) return false;
        q.z = z; q.applyMatrix4(seat);
        p[k] = q.x; p[k + 1] = q.y; p[k + 2] = q.z;
        return true;
      };
    }
    const at = F.worldToLocal(_c.copy(from)), out = _b.set(D.p[3 * D.at.N] - at.x, 0, D.p[3 * D.at.N + 2] - at.z);
    if (out.lengthSq() < 1e-4) out.set(1, 0, 0);
    out.normalize();
    for (const c of cuts) D.cut(c);
    if (cuts.length) D.burst(at.x, at.y, at.z, gore.walk ? 3.2 : 5, 2);
    else D.strike(at.x, at.y, at.z, out.x * (1 + power), 0.5, out.z * (1 + power), 1.0);
    D.lax = 1.8 + rand() * 4;
    if (!st.sat && pose !== 'prone') D.topple(out.x + (rand() - 0.5) * 1.4, out.z + (rand() - 0.5) * 1.4, 0.9 + rand(), (rand() - 0.5) * 4);
    for (const c of cuts) if (c !== 'torso') D.fling(c, out.x * 1.6 + (rand() - 0.5) * 3, 1 + rand() * 1.8, out.z * 1.6 + (rand() - 0.5) * 3, 12);
    D.touch = (i, v) => { if (gore.stains && v > 1.6 && rand() < (cuts.length ? 0.8 : 0.25)) gore.mark(D.p[i * 3], D.p[i * 3 + 1] - D.r[i], D.p[i * 3 + 2], 0.07 + rand() * 0.1, _a.set(D.v[i * 3], 0, D.v[i * 3 + 2])); };
    st.lieGore = gore;
    loose();
    gore.keep(root, dropped);
    lies(0);
  };

  /** Each piece of him with a skin of its own, on bones that go where the ragdoll has them. */
  const loose = () => {
    const mesh = root.userData.skin, D = st.doll;
    if (st.bodies) for (const b of st.bodies) b.group.removeFromParent();
    st.bodies = D.pieces.map((piece) => {
      const m = PARTS.map(() => new THREE.Matrix4()), group = new THREE.Group();
      st.frame.add(group);
      const nodes = PARTS.map(() => { const n = new THREE.Group(); n.matrixAutoUpdate = false; group.add(n); return n; });
      const b = { piece, m, nodes, group, skin: null };
      if (mesh) {
        // The most of him keeps the skin he had.
        const own = piece.bones.includes(0) ? mesh : dress(() => null, nodes[0], 1);
        own.skeleton = new THREE.Skeleton(SKIN.bones.map((n) => nodes[PARTS.indexOf(n)]), SKIN.lay.map((q) => q.clone()));
        own.frustumCulled = false;
        if (own !== mesh) { if (st.paint) own.material = st.paint; group.add(own); }
        b.skin = own;
      }
      for (const i of piece.cuts) {
        const a = D.at[D.ends[i][0]], e = D.at[D.ends[i][1]], own = piece.bones.includes(i), end = fleshPiece('stump');
        const way = D.home[e].clone().sub(D.home[a]).normalize();
        const w = broad(PARTS[i]);
        if (i === 1) end.scale.set(w * 0.92, 0.9, w * 0.68); else end.scale.setScalar(w);
        end.quaternion.setFromUnitVectors(UP, own ? way.negate() : way);
        end.position.copy(D.home[a]).multiplyScalar(1 / S);
        nodes[own ? i : HUNG[i]].add(end);
      }
      return b;
    });
  };

  /** A frame of him dead. */
  const lies = (dt) => {
    const D = st.doll, gore = st.lieGore;
    if (st.sat) {
      st.seat();
      let moved = 0;
      _im2.copy(_im.copy(st.frame.matrixWorld).invert()).multiply(pelvis.matrixWorld);
      for (const [a, p] of st.pinned) {
        _a.copy(p).applyMatrix4(_im2);
        const was = st.env.pins[a];
        if (was) moved = Math.max(moved, Math.abs(was[0] - _a.x) + Math.abs(was[1] - _a.y) + Math.abs(was[2] - _a.z));
        st.env.pins[a] = [_a.x, _a.y, _a.z];
      }
      if (moved > 0.002) D.wake();
    }
    // She has banked, or been shaken: what is loose in her shifts.
    if (!st.down) st.down = gore.g.slice();
    if (Math.abs(st.down[0] - gore.g[0]) + Math.abs(st.down[1] - gore.g[1]) + Math.abs(st.down[2] - gore.g[2]) > 0.9) { st.down = gore.g.slice(); D.wake(); }
    if (dt && !D.step(dt, st.env)) return;
    D.lie();
    for (const b of st.bodies) {
      D.pose(b.piece, b.m);
      for (let i = 0; i < PARTS.length; i++) { b.nodes[i].matrix.copy(b.m[i]).multiply(_im.makeScale(S, S, S)); b.nodes[i].matrixWorldNeedsUpdate = true; }
      // Gone out of her and away below.
      const k = D.start(b.piece.bones[0]) * 3;
      if (D.p[k + 1] < D.p[1] - 40 || (D.age > 8 && D.p[k + 1] < D.p[1] - 8)) b.group.visible = false;
    }
  };
  /** Taken off her, and what was his with him. */
  const dropped = () => { if (st.bodies) for (const b of st.bodies) b.group.removeFromParent(); };

  /** One frame of him: the pose eased toward, and whatever he does in it. */
  const update = (dt) => {
    st.t += dt;
    const t = st.t;
    if (st.wounds.length) { soakOn(st.wounds, dt, st.alive ? 9 : 6); bloody(); }
    runs(dt);
    if (st.doll) { lies(Math.min(dt, 0.05)); return; }
    // Jolted by what struck him, and coming up from it.
    for (let c = 0; c < 3; c++) { st.jv[c] += (-120 * st.jolt[c] - 12 * st.jv[c]) * Math.min(dt, 0.03); st.jolt[c] += st.jv[c] * Math.min(dt, 0.03); }
    const [jx, jy, jz] = st.jolt;
    // Toward the pose: quickly when he is thrown, slowly as he slumps.
    const rate = st.alive ? 4 : 2.2;
    const k = 1 - Math.exp(-rate * dt);
    for (const b of Object.values(bones)) for (let c = 0; c < 3; c++) b.now[c] += (b.want[c] - b.now[c]) * k;
    pelvis.position.y += (st.hips - pelvis.position.y) * k;
    if (st.alive) {
      // Breathing, faster and shallower when he is hit.
      const br = st.hurt ? 3.4 : 1.5;
      bones.spine.node.rotation.set(bones.spine.now[0] + Math.sin(t * br) * (st.hurt ? 0.03 : 0.012) + jx, bones.spine.now[1] + jy, bones.spine.now[2] + jz);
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
      n.node.rotation.set(n.now[0] + st.look[0] - jx * 0.8, n.now[1] + st.look[1], n.now[2] - jz * 0.8);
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
  };

  /** His wounds bleed: a drop now and then, and by the beat where something is gone; and the pool under him spreads. */
  const runs = (dt) => {
    let n = 0;
    for (const w of st.bleeds) {
      w.life -= dt;
      if (w.life <= 0) continue;
      st.bleeds[n++] = w;
      w.next -= dt;
      if (w.next > 0 || !w.gore) continue;
      const beat = w.spurt ? Math.max(0, Math.sin(st.t * 9)) * Math.min(1, w.life / 4) : 0;
      w.next = w.spurt ? 0.03 : st.alive ? 0.5 + rand() * 0.8 : 0.15 + rand() * 0.3;
      if (w.spurt && beat < 0.3) continue;
      where(w.part, w.at, _p);
      if (w.way) w.gore.spray(_p, where(w.part, _w.copy(w.at).addScaledVector(w.way, 0.1), _w2).sub(_p).normalize().multiplyScalar(2.4 * beat), 3, 0.7);
      else w.gore.spray(_p, _w.set(0, -0.4, 0), 2, 0.5);
    }
    st.bleeds.length = n;
    if (st.pool) {
      st.poolGrow = Math.min(1, st.poolGrow + dt / (st.alive ? 30 : 6));
      // No more than will fit on a seat pan or a turret floor.
      const r = (0.08 + st.poolGrow * (st.alive ? 0.1 : 0.2)) * S;
      st.pool.scale.set(r * 1.15, 1, r * 1.4);
    }
    if (st.doll && !st.pooled && (st.doll.asleep || st.doll.age > 1.8) && st.lieGore.stains) {
      // Down on her floor it comes out from under him, and from under each piece.
      st.pooled = true;
      for (const b of st.bodies) {
        const D = st.doll, a = D.start(b.piece.bones[0]) * 3, y = st.env.floor(D.p[a], D.p[a + 1], D.p[a + 2]);
        if (y > -1e8 && D.p[a + 1] - y < 0.35) st.lieGore.stains.lay(D.p[a], y, D.p[a + 2], UP, 0.2 + rand() * 0.2, 0.2 + rand() * 0.16, rand() * 6.283, POOLS[Math.floor(rand() * 3)], 0.9, 16);
      }
    }
  };

  /** The point on the line down a length of him nearest `at` (in that joint's own frame). */
  const near = (b, at) => {
    b.node.updateMatrixWorld(true);
    const p = b.node.worldToLocal(at.clone());
    const k = Math.max(0.1, Math.min(0.9, p.dot(b.along) / b.along.lengthSq()));
    return { p, on: b.along.clone().multiplyScalar(k) };
  };

  /** The piece of him nearest a point in the world. */
  const nearest = (at) => {
    let best = null, bd = Infinity;
    for (const [name, b] of Object.entries(bones)) {
      const { p, on } = near(b, at);
      const d = p.distanceTo(on) - b.r;
      if (d < bd) { bd = d; best = name; }
    }
    return best;
  };

  /**
   * Hurt. `power` under 1 wounds him; 1 and over kills him; 3 and over takes
   * whatever it hit off him, and maybe more. The wound shows where it went in, blood goes
   * the way it was going, and he bleeds into what he is sitting on.
   */
  const hit = (at, power = 1, gore = null) => {
    root.updateMatrixWorld(true);
    const big = Math.min(1, power / 3);
    if (st.doll) {
      // He is past hurting, but it still shoves him about.
      const p = st.frame.worldToLocal(_c.copy(at)), D = st.doll;
      D.strike(p.x, p.y, p.z, Math.sign(D.p[0] - p.x) * (1 + big * 2), 0.8, Math.sign(D.p[2] - p.z) * (1 + big * 2), 1.2);
      gore?.spray(at, _w.set(0, 0.5, 0), 12, 1.5);
      return;
    }
    const s = struck(at), way = _w2.copy(s.world).sub(at);
    if (way.lengthSq() < 1e-6) way.set(0, -1, 0);
    way.normalize();
    if (s.in) {
      mark(st.wounds, s.in, 0.012 + 0.034 * big, 0.08 + 0.16 * big);
      if (power >= 1) mark(st.wounds, s.out, 0.020 + 0.03 * big, 0.14 + 0.18 * big);
      // Splinters come in more than one.
      if (power >= 1.4) for (let k = 0; k < 2; k++) {
        const n = struck(_a.copy(s.world).add(_c.set((rand() - 0.5) * 0.5, (rand() - 0.5) * 0.6, (rand() - 0.5) * 0.5)));
        mark(st.wounds, n.in, 0.009 + rand() * 0.012, 0.06 + rand() * 0.07);
      }
      bloody();
    }
    if (gore) {
      // What goes into the air: through him and out, more of it the harder; and on to what is behind him.
      gore.spray(s.world, _w.copy(way).multiplyScalar(2.5 + power * 2), Math.round(14 + power * 22), 1 + power);
      gore.splatter(s.world, way, power);
    }
    st.bleeds.push({ part: s.part, at: s.in || new THREE.Vector3(), way: null, gore, next: 0.1, life: st.alive ? 25 : 12, spurt: false });
    if (power >= 1 || st.hurt >= 1) {
      st.alive = false;
      const cuts = [];
      if (power >= 3) {
        const any = ['neck', 'shoulderL', 'shoulderR', 'elbowL', 'elbowR', 'kneeL', 'kneeR'];
        cuts.push(TAKES[s.joint] || TAKES[any[Math.floor(rand() * 3)]]);
        if (rand() < 0.35) cuts[0] = cuts[0].replace('farm', 'hand').replace('shin', 'foot');
        // The harder it was the more of him goes.
        for (const n of any) if (rand() < (power - 3) * 0.22) cuts.push(TAKES[n]);
        if (rand() < (power - 3.4) * 0.3) cuts.push('torso');
      }
      if (gore) {
        letGo(gore, [...new Set(cuts)], at, power);
        const D = st.doll;
        for (const i of D.cuts) {
          const a = D.home[D.at[D.ends[i][0]]], w = D.home[D.at[D.ends[i][1]]].clone().sub(a).normalize(), up = PARTS[HUNG[i]];
          // In him as he was modelled, both ends of the cut.
          const back = (part, q, turn) => (skin() ? q.applyMatrix4(turn ? _im.copy(SKIN.lay[SKIN.bones.indexOf(part)]).invert().setPosition(0, 0, 0) : _im.copy(SKIN.lay[SKIN.bones.indexOf(part)]).invert()) : q);
          st.bleeds.push({ part: up, at: back(up, a.clone().divideScalar(S)), way: back(up, w.clone(), true), gore, next: 0, life: 9, spurt: true });
          st.bleeds.push({ part: PARTS[i], at: back(PARTS[i], a.clone().divideScalar(S)), way: back(PARTS[i], w.clone().negate(), true), gore, next: 0, life: 2.5, spurt: true });
        }
        if (power >= 3) gore.burst(s.world, way, D.cuts.has(1) || rand() < 0.5 ? ['gut', 'gut', 'liver', 'ribs', 'meat', 'meat', 'meat'] : ['meat', 'meat', 'meat', 'ribs']);
        else if (power > 2 && s.part === 'torso') gore.burst(s.world, way, ['gut', 'meat']);
      } else {
        // A prone man stays down; anyone else slumps where he is.
        setPose(pose === 'prone' ? 'prone' : SEATED_POSES.has(pose) ? 'dead' : 'fallen');
        if (pose === 'prone') for (const b2 of Object.values(bones)) b2.want = [0, 0, 0];
      }
    } else {
      st.hurt += power;
      // It throws him the way it was going.
      _w.copy(way).transformDirection(_im.copy(body.matrixWorld).invert());
      st.jv[0] += _w.z * (3 + power * 4); st.jv[2] -= _w.x * (3 + power * 4); st.jv[1] += (rand() - 0.5) * 5;
      if (pose !== 'prone') setPose(SEATED_POSES.has(pose) ? 'wounded' : 'hurt');
    }
    // The pool under him: on whatever he is sitting or lying on.
    if (!st.pool && (!st.doll || st.sat || pose === 'prone')) {
      st.pool = bloodMark(POOLS[Math.floor(rand() * 3)], 0.95);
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
  Object.defineProperty(root.userData, 'doll', { get: () => st.doll, enumerable: true });
  // What he was made as, so another can be put in his place.
  root.userData.spec = { pose: opts.pose || 'standing', scale: opts.scale || 1, seed: (opts.seed || 0) + 7919 };
  Object.defineProperty(root.userData, 'wounded', { get: () => st.hurt > 0, enumerable: true });
  Object.defineProperty(root.userData, 'alive', { get: () => st.alive, enumerable: true });
  Object.defineProperty(root.userData, 'pose', { get: () => pose, enumerable: true });
  return root;
}

function mulberry(a) {
  return () => {
    a |= 0; a = (a + 0x6d2b79f5) | 0;
    let t = Math.imul(a ^ (a >>> 15), 1 | a);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

const _a = new THREE.Vector3();
const _b = new THREE.Vector3();
const _im = new THREE.Matrix4(), _im2 = new THREE.Matrix4();
const HUNG = [-1, 0, 1, 1, 1, 3, 4, 5, 6, 0, 0, 9, 10, 11, 12];
const _c = new THREE.Vector3();
const _r = new THREE.Quaternion();

/** The blood on whatever is round the men aboard: one aeroplane is walked about in at a time. */
export const aboardThrown = new Thrown();

/**
 * What comes off the men aboard, in one scene: blood in the air, falling, up her sides, and
 * what was inside them (what any of it looks like is gore.js).
 * `update(dt)` each frame; `clear()` when the aeroplane is changed.
 * Given the aeroplane he is walking about in and her `walk`, it all rides with her,
 * marks her floor and lies on it; else it falls away under her.
 */
export class Gore {
  constructor(scene, walk = null) {
    this.scene = scene;
    this.walk = null;
    this.max = 900;
    this.air = new Spray(scene, this.max);
    this.stains = null;
    this.live = [];
    this.men = [];
    this.thrown = null;
    /** Which way is down in her, and how hard. */
    this.g = [0, -9.8, 0];
    this.t = 0;
    this.env = {
      g: this.g, slope: () => UP,
      floor: (x, y, z) => this.floor(x, z) ?? -1e9,
      // Her sides and her ends: what is in her stays in her.
      side: (p, k, r) => {
        const W = this.walk;
        if (!W) return false;
        const z = p[k + 2];
        if (z < W.z0 - 0.4 || z > W.z1 + 0.4 || p[k + 1] < W.floorAt(z) - 0.4) return false;
        let hit = false;
        if (z < W.z0 + r || z > W.z1 - r) { p[k + 2] = Math.min(W.z1 - r, Math.max(W.z0 + r, z)); hit = true; }
        const half = Math.max(0.12, W.half(p[k + 2]) + 0.12 - r), x = p[k];
        if (Math.abs(x) > half && Math.abs(x) < half + 0.5) { p[k] = Math.sign(x) * half; hit = true; }
        return hit;
      },
      land: (x, y, z, vx, vz) => {
        if (!this.stains) return;
        this.mark(x, y, z, 0.12 + Math.random() * 0.1, _a.set(vx, 0, vz));
        if (Math.random() < 0.5) this.stains.lay(x, y, z, UP, 0.12, 0.10, Math.random() * 6.283, POOLS[Math.floor(Math.random() * 3)], 0.9, 9);
      },
    };
    this.spilled = new Spilled(scene, this.env, 60);
    if (walk) this.aboard(walk);
  }

  /** He is aboard her, her `walk` given, or (null) he is not. `plane` when what this is hung in is not her. */
  aboard(walk, plane = this.scene) {
    this.walk = walk;
    if (!walk) return;
    this.stains ||= new Stains(this.scene, 320);
    this.show(plane);
  }

  /** Blood can lie on whatever of `plane`'s inside there is. */
  show(plane) {
    this.thrown = aboardThrown;
    if (aboardThrown.frame !== this.scene) { aboardThrown.clear(); aboardThrown.frame = this.scene; }
    plane.traverse((o) => { if (o.isMesh && o.userData.inside && !Array.isArray(o.material)) aboardThrown.paint(o.material); });
  }

  /** What to do with a man's pieces when this is cleared. */
  keep(man, drop) { this.men.push({ man, drop }); }

  /** Her floor's height there, or null where there is none. */
  floor(x, z) {
    const W = this.walk;
    return W && z > W.z0 && z < W.z1 && Math.abs(x) < W.half(z) + 0.15 ? W.floorAt(z) : null;
  }

  into(v, out) { return out.copy(v).applyQuaternion(this.scene.getWorldQuaternion(_r).invert()); }

  /** `n` drops of blood from `at`, thrown along `v` and scattered by `spread`, metres a second. */
  spray(at, v, n = 10, spread = 1) {
    this.scene.worldToLocal(_a.copy(at));
    this.shed(_a, this.into(v, _c), n, spread);
  }

  /** What went through him is on whatever is behind him, and for a bad one on what is round him. */
  splatter(at, way, power) {
    if (!this.thrown) return;
    this.scene.worldToLocal(_a.copy(at));
    this.into(way, _c).normalize();
    this.thrown.add(_a, _c, 0.30 + 0.09 * Math.min(4, power), 1.1 + Math.min(4, power) * 0.45);
    if (power < 1) return;
    // Up the nearest side of her, whichever way it was going.
    this.thrown.add(_a, _b.set((_a.x >= 0 ? 1 : -1) * (0.8 + Math.random() * 0.4), 0.15 + Math.random() * 0.5, _c.z * 0.5 + (Math.random() - 0.5)), 0.42, 1.8);
    if (power < 3) return;
    for (let k = 0; k < 4; k++) this.thrown.add(_a, _b.set(Math.sin(k * 1.571 + 0.6), (Math.random() - 0.25) * 1.2, Math.cos(k * 1.571 + 0.6)), 0.55, 2.4);
  }

  /** What was inside him let out: at a point in the world, the way it was going. */
  burst(at, way, what) {
    this.scene.worldToLocal(_a.copy(at));
    this.into(way, _c);
    this.spilled.spill(_a.x, _a.y, _a.z, _c.x, _c.z, what, this.walk ? 1.7 : 4);
  }

  shed(at, v, n, spread) {
    for (let i = 0; i < n && this.live.length < this.max; i++) {
      const big = Math.random();
      this.live.push({
        p: at.clone(),
        v: new THREE.Vector3(v.x + (Math.random() - 0.5) * spread, v.y + (Math.random() - 0.3) * spread, v.z + (Math.random() - 0.5) * spread),
        r: 0.0035 + big * big * 0.0095,
        t: 0, life: 1 + Math.random() * 1.2,
      });
    }
  }

  update(dt) {
    const L = this.live, G = this.g;
    bloodClock(dt);
    this.t += dt;
    // In a turn flown true down is still to her floor; it is what she is not flying true by
    // that shifts what is loose in her.
    this.scene.updateWorldMatrix(true, false);
    this.into(_a.set(0, -9.8, 0), _c);
    G[0] = _c.x * 0.6; G[1] = Math.min(-5, _c.y); G[2] = _c.z * 0.6;
    this.thrown?.update();
    let n = 0;
    this.air.begin();
    for (let i = 0; i < L.length; i++) {
      const d = L[i];
      d.t += dt;
      if (d.t > d.life) continue;
      const was = d.p.y;
      d.v.x += G[0] * dt; d.v.y += G[1] * dt; d.v.z += G[2] * dt;
      d.v.multiplyScalar(Math.exp(-1.4 * dt));
      d.p.addScaledVector(d.v, dt);
      const y = this.floor(d.p.x, d.p.z);
      if (y !== null && was >= y && d.p.y < y) { this.mark(d.p.x, y, d.p.z, 0.03 + d.r * 7, d.v); continue; }
      // Against her side it is on her side (`splatter`), and no longer in the air.
      if (this.walk && y === null && d.p.z > this.walk.z0 && d.p.z < this.walk.z1) continue;
      this.air.put(d.p.x, d.p.y, d.p.z, d.v.x, d.v.y, d.v.z, d.r);
      L[n++] = d;
    }
    L.length = n;
    this.air.end();
    this.spilled.offal.begin();
    this.spilled.update(dt, null);
    this.spilled.offal.end();
    if (this.stains) this.stains.update();
  }

  /** Where a drop fell on her floor. */
  mark(x, y, z, size, v) {
    const low = Math.hypot(v.x, v.z) > 2;
    this.stains.lay(x, y, z, UP, size * (low ? 1.7 : 1), size * (low ? 0.8 : 1), low ? Math.atan2(-v.z, v.x) : Math.random() * 6.283,
      low ? CAST[Math.random() < 0.5 ? 0 : 1] : SPOTS[Math.floor(Math.random() * 4)], 0.92);
  }

  clear() {
    this.live.length = 0;
    for (const m of this.men) m.drop();
    this.men.length = 0;
    this.air.begin(); this.air.end();
    this.spilled.clear();
    this.stains?.clear();
    this.thrown?.clear();
  }

  dispose() { this.clear(); this.air.dispose(); this.spilled.dispose(); this.stains?.dispose(); if (this.thrown) this.thrown.frame = null; }
}
