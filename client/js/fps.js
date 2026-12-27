// A soldier in hand, played as a shooter: his rifle in front of you, the
// mouse captured and turning his head directly, the right button bringing the
// rifle up to the eye, the left firing it; a kick that throws the muzzle up
// and comes most of the way back down; his stride in the view; a mark on the
// crosshair when a round goes home.
//
// Everything that moves the rifle is a spring, not an ease: the rifle is a
// weight in his hands, so it lags a turn of his head and overshoots coming
// back, it dips as he comes down off a jump and swings as he runs, and a
// round going off shoves it back into his shoulder and lets it settle. That
// is most of the difference between a rifle that feels held and one that
// feels glued to the screen.
//
// What is drawn here is only the view: the simulation still has him, and the
// rounds and the hits are the battle's (see troops.js and shared/infantry.js).

import * as THREE from '../../vendor/three.module.js';
import { loadPeople, personData, personPaint } from './render/people.js';
import { GRIP, handQuat, reach, restOf, twistOf } from './render/infantry.js';

const lerp = (a, b, t) => a + (b - a) * t;
const smooth = (a, b, x) => { const t = Math.max(0, Math.min(1, (x - a) / (b - a))); return t * t * (3 - 2 * t); };
const damp = (a, b, rate, dt) => lerp(a, b, 1 - Math.exp(-rate * dt));
const clampAbs = (v, m) => Math.max(-m, Math.min(m, v));

// Where the rifle is held, in the camera's frame (-z ahead, +x right, +y up),
// and turned how: from the hip, up at the eye, carried at the run, down and
// over for a fresh clip, and lowered while he is stood still.
const POSES = {
  hip: { x: 0.14, y: -0.13, z: -0.33, rx: 0.025, ry: 0.06, rz: 0.035 },
  ads: { x: 0, y: 0, z: -0.115, rx: 0, ry: 0, rz: 0 },
  run: { x: 0.11, y: -0.18, z: -0.29, rx: -0.38, ry: 0.85, rz: 0.32 },
  reload: { x: 0.07, y: -0.23, z: -0.31, rx: 0.42, ry: 0.28, rz: 0.62 },
};

/**
 * A damped spring on one number: `k` how stiff, `c` how damped. Pushed by
 * `kick`, pulled toward `to`. Critically damped is c = 2 * sqrt(k); a little
 * under that and it overshoots once, which is what a rifle brought back on
 * target does.
 */
class Spring {
  constructor(k = 120, c = 16) { this.k = k; this.c = c; this.x = 0; this.v = 0; }
  kick(v) { this.v += v; }
  step(to, dt) {
    // Sub-stepped, so a long frame does not throw it off into the distance.
    const n = Math.max(1, Math.ceil(dt / 0.008));
    const h = dt / n;
    for (let i = 0; i < n; i++) {
      const a = -this.k * (this.x - to) - this.c * this.v;
      this.v += a * h;
      this.x += this.v * h;
    }
    return this.x;
  }
}

// Where the rifle's rear aperture stands in its own model (butt plate at the
// origin, muzzle up +Z, sights up +Y): the origin here, so the line of sight is -z.
const SIGHT = { y: 0.111, z: 0.347 }, MUZZLE = -0.76;

/** Eight rounds in their clip, as he brings it up to the open action. */
function buildClip() {
  const g = new THREE.Group();
  const mat = (color, shininess, specular) => new THREE.MeshPhongMaterial({ color, shininess, specular });
  const brass = mat(0xb08a42, 70, 0x8a7440), copper = mat(0x8e5434, 60, 0x7a4a34), steel = mat(0x34363a, 40, 0x50545a);
  const L = (pts) => new THREE.LatheGeometry(pts.map(([r, z]) => new THREE.Vector2(r, z)), 14).rotateX(-Math.PI / 2);
  const cas = L([[0, 0], [0.006, 0], [0.006, 0.0012], [0.0052, 0.002], [0.006, 0.0032], [0.0056, 0.049], [0.0043, 0.054], [0.0043, 0.0632]]);
  const ball = L([[0.0039, 0.0632], [0.0039, 0.068], [0.0033, 0.075], [0.0018, 0.082], [0, 0.0848]]);
  for (let i = 0; i < 8; i++) {
    const x = i % 2 ? 0.0058 : -0.0058, y = -(i >> 1) * 0.0118 - (i % 2) * 0.0059;
    for (const [geo, m] of [[cas, brass], [ball, copper]]) { const r = new THREE.Mesh(geo, m); r.position.set(x, y, 0.03); g.add(r); }
  }
  for (const s of [-1, 1]) { const b = new THREE.Mesh(new THREE.BoxGeometry(0.0012, 0.04, 0.034), steel); b.position.set(s * 0.0128, -0.0215, 0.013); g.add(b); }
  const back = new THREE.Mesh(new THREE.BoxGeometry(0.0256, 0.04, 0.0012), steel); back.position.set(0, -0.0215, 0.031); g.add(back);
  g.position.y = 0.02;
  const held = new THREE.Group(); held.add(g);
  return held;
}

/** The M1 as it is modelled (build/people/garand.py), its operating rod apart, and his two arms. */
function buildRifle() {
  const g = new THREE.Group();
  const clip = buildClip();
  clip.visible = false;
  g.add(clip);
  const oprod = new THREE.Group();
  g.add(oprod);
  // The flash at the muzzle, lit for a frame or two a round: a star of
  // flame and a cone of it out along the bore.
  const flashMat = new THREE.MeshBasicMaterial({
    color: 0xffc866, transparent: true, opacity: 0, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide,
  });
  const flash = new THREE.Group();
  for (let k = 0; k < 3; k++) {
    const p = new THREE.Mesh(new THREE.PlaneGeometry(0.13, 0.13), flashMat);
    p.rotation.z = (k * Math.PI) / 3;
    flash.add(p);
  }
  for (let k = 0; k < 2; k++) {
    const p = new THREE.Mesh(new THREE.PlaneGeometry(0.06, 0.24), flashMat);
    p.rotation.set(Math.PI / 2, 0, k * Math.PI / 2);
    p.position.z = -0.1;
    flash.add(p);
  }
  flash.position.set(0, -0.033, MUZZLE);
  g.add(flash);
  const show = (o) => o.traverse((m) => { if (m.isMesh) { m.frustumCulled = false; m.renderOrder = 10; } });
  show(g);
  const R = { group: g, flash, flashMat, clip, oprod, arms: null, done: false };
  loadPeople(['garand', 'arms']).then(() => {
    if (R.done) return;
    const paint = personPaint('garand', { metal: true });
    const whole = personData('garand').cuts[0], p = whole.attributes.position, ix = whole.index;
    // What runs back with a round: the rod's handle and the strap along the right side.
    const rod = [], rest = [];
    for (let i = 0; i < ix.count; i += 3) {
      const t = [ix.getX(i), ix.getX(i + 1), ix.getX(i + 2)];
      (t.every((v) => p.getX(v) < -0.0225 && p.getZ(v) > 0.446 && p.getZ(v) < 0.6 && p.getY(v) > 0.052) ? rod : rest).push(...t);
    }
    for (const [list, to] of [[rest, g], [rod, oprod]]) {
      const geo = new THREE.BufferGeometry();
      Object.assign(geo.attributes, whole.attributes);
      geo.setIndex(list);
      const m = new THREE.Mesh(geo, paint);
      m.rotation.y = Math.PI;
      m.position.set(0, -SIGHT.y, SIGHT.z);
      to.add(m);
    }
    R.arms = buildArms();
    show(g); show(R.arms.mesh);
    R.onArms?.(R.arms.mesh);
  }, (e) => console.warn('the rifle could not be fetched:', e.message));
  return R;
}

// Where his shoulders are from his eye, looking where he looks (+x right, -z ahead).
const SHOULDER = { L: new THREE.Vector3(-0.19, -0.2, 0.03), R: new THREE.Vector3(0.19, -0.21, 0.1) };
/**
 * His own two arms: one skin on three bones each, which reach from his
 * shoulders for wherever the rifle is. `pose(rifle, load)`: the rifle's place in
 * the camera's frame, and how far his left hand has gone from the fore-end to the clip.
 */
function buildArms() {
  const d = personData('arms'), rest = restOf('arms');
  const mesh = new THREE.SkinnedMesh(d.cuts[0], personPaint('arms'));
  const none = new THREE.Bone();
  none.scale.setScalar(1e-5);
  const bones = {}, seats = [];
  const list = d.bones.map((n) => {
    const s = n.slice(-1), k = n.slice(0, -1), at = { uarm: 'S', farm: 'E', hand: 'H' }[k];
    seats.push(at ? rest[s][at] : new THREE.Vector3());
    if (!at) return none;
    return (bones[n] = new THREE.Bone());
  });
  mesh.add(none, ...Object.values(bones));
  mesh.bind(new THREE.Skeleton(list, seats.map((v) => new THREE.Matrix4().makeTranslation(-v.x, -v.y, -v.z))), new THREE.Matrix4());
  const v = Array.from({ length: 8 }, () => new THREE.Vector3());
  const hand = new THREE.Quaternion(), hand2 = new THREE.Quaternion(), fore = new THREE.Quaternion(), q = new THREE.Quaternion();
  const world = (p, rifle, out) => out.set(-p.x, p.y - SIGHT.y, SIGHT.z - p.z).applyMatrix4(rifle.matrix);
  const turn = (p, rifle, out) => out.set(-p.x, p.y, -p.z).applyQuaternion(rifle.quaternion);
  const lay = (R, G, rifle, at, h) => {
    handQuat(R, turn(G.along, rifle, v[0]), turn(G.across, rifle, v[1]), h);
    return world(G.at, rifle, at).addScaledVector(v[0].normalize(), -R.reach);
  };
  return {
    mesh,
    pose(rifle, load, clip) {
      rifle.updateMatrix();
      for (const s of ['L', 'R']) {
        const R = rest[s], sg = s === 'L' ? -1 : 1, S = SHOULDER[s];
        const at = lay(R, s === 'R' ? GRIP.stock : GRIP.fore, rifle, v[2], hand);
        if (s === 'L' && load > 0.001) {
          // Down to his belt for a clip, up over the action, and it goes in.
          const over = lay(R, GRIP.load, rifle, v[3], hand2);
          at.lerp(over, load);
          at.y -= Math.sin(Math.min(1, load) * Math.PI) * 0.1;
          hand.slerp(hand2, load);
        }
        const E = v[4];
        // An arm that cannot quite get there comes forward at the shoulder.
        const sh = v[5].copy(S), far = v[6].subVectors(at, S).length() - (R.L1 + R.L2) * 0.985;
        if (far > 0) sh.addScaledVector(v[6].normalize(), far);
        reach(sh, at, R.L1, R.L2, v[7].set(sg * 0.75, -1, 0.15), E);
        const u = v[6].subVectors(E, sh).normalize();
        bones[`uarm${s}`].position.copy(sh);
        bones[`uarm${s}`].quaternion.setFromUnitVectors(R.up, u);
        const f = v[7].subVectors(at, E).normalize();
        fore.setFromUnitVectors(R.fore, f);
        const t = twistOf(v[0].copy(R.palm).applyQuaternion(fore), v[1].copy(R.palm).applyQuaternion(hand), f);
        bones[`farm${s}`].position.copy(E);
        bones[`farm${s}`].quaternion.copy(q.setFromAxisAngle(f, t * 0.55)).multiply(fore);
        bones[`hand${s}`].position.copy(at);
        bones[`hand${s}`].quaternion.copy(hand);
      }
      // The clip rides over the action with his hand and is thumbed down into it.
      if (clip.visible) clip.position.set(0, 0.055 - 0.05 * load, -0.075).add(v[0].set(-0.1, -0.12, 0.05).multiplyScalar(1 - Math.min(1, load)));
    },
  };
}

/** A soft round puff, drawn once, for the smoke off the muzzle. */
let puffTex = null;
function puffTexture() {
  if (puffTex) return puffTex;
  const c = document.createElement('canvas');
  c.width = c.height = 64;
  const x = c.getContext('2d');
  const gr = x.createRadialGradient(32, 32, 2, 32, 32, 31);
  gr.addColorStop(0, 'rgba(255,255,255,0.9)');
  gr.addColorStop(0.5, 'rgba(255,255,255,0.35)');
  gr.addColorStop(1, 'rgba(255,255,255,0)');
  x.fillStyle = gr;
  x.fillRect(0, 0, 64, 64);
  puffTex = new THREE.CanvasTexture(c);
  return puffTex;
}

export class SoldierFeel {
  constructor(scene) {
    this.scene = scene;
    const r = buildRifle();
    this.root = new THREE.Group();
    this.rifle = r.group;
    this.flash = r.flash;
    this.flashMat = r.flashMat;
    this.clip = r.clip;
    this.oprod = r.oprod;
    this.held = r;
    r.onArms = (mesh) => this.root.add(mesh);
    this.root.add(this.rifle);
    this.root.visible = false;
    scene.add(this.root);
    // The smoke off the muzzle, in the world: a few puffs reused.
    this.puffs = [];
    for (let i = 0; i < 10; i++) {
      const m = new THREE.SpriteMaterial({ map: puffTexture(), color: 0xc9c4ba, transparent: true, opacity: 0, depthWrite: false });
      const s = new THREE.Sprite(m);
      s.visible = false;
      s.renderOrder = 9;
      scene.add(s);
      this.puffs.push({ s, life: 0, max: 1, v: new THREE.Vector3() });
    }
    this.puffAt = 0;
    this.ads = 0;         // 0 at the hip, 1 at the eye
    this.run = 0;         // carried at the run
    this.reload = 0;      // down for a clip
    this.phase = 0;       // his stride
    this.stride = 0;      // how much of it is in the view
    this.flashT = 0;
    this.wasAir = false;
    this.spread = 0;      // the crosshair, opened out
    this.fovPunch = 0;
    this.lastStep = 0;
    this.heat = 0;        // how hot the barrel is, for the smoke off it
    this.oprodT = 0;
    // The springs: the rifle's place and turn in his hands, and the camera's
    // own jolt and roll.
    this.sp = {
      x: new Spring(140, 15), y: new Spring(140, 15), z: new Spring(260, 22),
      rx: new Spring(200, 18), ry: new Spring(160, 16), rz: new Spring(120, 13),
      camP: new Spring(180, 20), camR: new Spring(90, 12), camY: new Spring(220, 22),
    };
    this.lastLook = { x: 0, y: 0 };
    this.strafe = 0;
    this.onStep = null;
    this.onLand = null;
  }

  /** A round away: the rifle back into his shoulder, the muzzle up, the flash, the smoke. */
  fired(cam) {
    // Spring kicks are velocities: a kick of v peaks at about v / 25 for
    // these stiffnesses, in metres or radians.
    const hip = 1 - this.ads;
    this.sp.z.kick(1.2 + 0.8 * hip);
    this.sp.rx.kick(1.4 + 1.4 * hip);
    this.sp.ry.kick((Math.random() - 0.5) * 1.5);
    this.sp.rz.kick((Math.random() - 0.5) * 1.8);
    this.sp.y.kick(0.12);
    this.sp.camP.kick(0.3);
    this.sp.camR.kick((Math.random() - 0.5) * 0.3);
    this.flashT = 0.045;
    this.flash.rotation.z = Math.random() * Math.PI;
    this.spread = Math.min(1, this.spread + 0.5);
    this.fovPunch = 2.2;
    this.oprodT = 0.09;
    this.heat = Math.min(1, this.heat + 0.18);
    if (cam) this.smoke(cam, 2 + Math.round(this.heat * 2), 0.6);
  }

  /** Hurt: the view thrown, the rifle knocked off line. */
  flinch(k = 1) {
    this.sp.camP.kick((Math.random() < 0.5 ? -1 : 1) * 1.2 * k);
    this.sp.camR.kick((Math.random() - 0.5) * 2 * k);
    this.sp.rx.kick(-1.5 * k);
    this.sp.ry.kick((Math.random() - 0.5) * 2.5 * k);
  }

  /** A burst close by: the whole view shoved and the rifle jolted. */
  jolt(k = 1) {
    this.sp.camR.kick((Math.random() - 0.5) * 3 * k);
    this.sp.camP.kick((Math.random() - 0.5) * 2 * k);
    this.sp.y.kick(-0.7 * k);
    this.sp.rz.kick((Math.random() - 0.5) * 2.5 * k);
  }

  /** Smoke out of the muzzle, into the world where the muzzle is now. */
  smoke(cam, n = 2, k = 1) {
    this.rifle.updateMatrixWorld(true);
    const at = new THREE.Vector3(0, -0.033, MUZZLE - 0.02).applyMatrix4(this.rifle.matrixWorld);
    const fwd = new THREE.Vector3(0, 0, -1).applyQuaternion(cam.quaternion);
    for (let i = 0; i < n; i++) {
      const p = this.puffs[this.puffAt++ % this.puffs.length];
      p.s.position.copy(at);
      p.v.copy(fwd).multiplyScalar(0.4 + Math.random() * 0.8 * k);
      p.v.x += (Math.random() - 0.5) * 0.2; p.v.z += (Math.random() - 0.5) * 0.2;
      p.v.y += 0.15 + Math.random() * 0.25;
      p.life = p.max = 0.9 + Math.random() * 0.9;
      p.s.scale.setScalar(0.06);
      p.s.visible = true;
    }
  }

  /**
   * One frame: `st` is what he is doing -- { moving, speed, sprint, crouch,
   * air, ads, reloading, look: { x, y }, strafe, lean, clip } -- and the
   * camera has already been put at his eye and pointed. Moves the camera by
   * his stride and the springs and puts the rifle in front of it. Hands back
   * what the crosshair and the field of view want: { spread, fov, ads }.
   */
  update(cam, st, dt, show) {
    this.root.visible = !!show;
    dt = Math.min(0.05, Math.max(0, dt));
    const ground = !st.air;
    // His stride: quicker and bigger at the run, hardly there crouched.
    const pace = ground ? Math.min(1, st.speed / 2.5) : 0;
    this.stride = damp(this.stride, pace * (st.sprint ? 1.5 : st.crouch ? 0.5 : 1) * (1 - 0.7 * this.ads), 10, dt);
    const was = this.phase;
    this.phase += dt * (st.sprint ? 13 : st.crouch ? 7.5 : 9.5) * (pace > 0.05 ? 1 : 0);
    // A footfall every half turn of the stride.
    if (Math.floor(this.phase / Math.PI) !== Math.floor(was / Math.PI) && pace > 0.15 && this.onStep) {
      this.onStep(st.sprint ? 1.3 : st.crouch ? 0.45 : 0.85);
    }
    if (this.wasAir && ground) {
      this.sp.y.kick(-0.8);
      this.sp.camY.kick(-2);
      this.sp.rx.kick(-1.2);
      if (this.onLand) this.onLand();
    }
    this.wasAir = !ground;
    this.ads = damp(this.ads, st.ads && !st.sprint && !st.reloading ? 1 : 0, 15, dt);
    this.run = damp(this.run, st.sprint && pace > 0.3 && !st.reloading ? 1 : 0, 9, dt);
    this.reload = damp(this.reload, st.reloading ? 1 : 0, 8, dt);
    this.fovPunch = damp(this.fovPunch, 0, 12, dt);
    this.strafe = damp(this.strafe, st.strafe || 0, 8, dt);
    this.heat = Math.max(0, this.heat - dt * 0.12);
    // The rifle lags the turn of his head: the look this frame shoves the
    // springs the other way, and they bring it back after.
    const k = 1 - 0.8 * this.ads;
    const lx = clampAbs(st.look.x, 0.08), ly = clampAbs(st.look.y, 0.08);
    this.sp.ry.kick(-lx * 3.2 * k);
    this.sp.x.kick(-lx * 0.56 * k);
    this.sp.rx.kick(ly * 2.7 * k);
    this.sp.y.kick(ly * 0.5 * k);
    // His eye goes up and down with his step.
    const bobY = Math.abs(Math.sin(this.phase)) * 0.045 * this.stride;
    const bobX = Math.cos(this.phase) * 0.025 * this.stride;
    const camJ = this.sp.camY.step(0, dt);
    const camP = this.sp.camP.step(0, dt);
    const camR = this.sp.camR.step(0, dt);
    if (show) {
      const right = new THREE.Vector3(1, 0, 0).applyQuaternion(cam.quaternion);
      cam.position.addScaledVector(right, bobX * 0.6);
      cam.position.y += bobY - 0.022 * this.stride + camJ;
      // The jolts and kicks turn his head a touch, and strafing leans him into it.
      cam.rotateX(camP);
      cam.rotateZ(camR - this.strafe * 0.018 * (1 - this.ads * 0.6) + Math.sin(this.phase) * 0.004 * this.stride);
      cam.updateMatrixWorld(true);
    }
    // The pose: hip or eye, then the run and the reload over it.
    const a = POSES.hip, b = POSES.ads;
    const pose = {};
    for (const key of Object.keys(a)) pose[key] = lerp(a[key], b[key], this.ads);
    for (const [w, p] of [[this.run, POSES.run], [this.reload, POSES.reload]]) {
      for (const key of Object.keys(pose)) pose[key] = lerp(pose[key], p[key], w);
    }
    const idle = performance.now() / 1000;
    // Breathing, slower and smaller at the eye; held, hardly at all.
    const hold = st.hold ? 0.25 : 1;
    const breathe = Math.sin(idle * 1.4) * 0.003 * (1 - this.ads * 0.6) * hold;
    const swing = 1 - this.ads * 0.85;
    const sx = clampAbs(this.sp.x.step(0, dt), 0.05);
    const sy = clampAbs(this.sp.y.step(0, dt), 0.06);
    const sz = clampAbs(this.sp.z.step(0, dt), 0.1);
    const srx = clampAbs(this.sp.rx.step(0, dt), 0.35);
    const sry = clampAbs(this.sp.ry.step(0, dt), 0.3);
    const srz = clampAbs(this.sp.rz.step(0, dt), 0.3);
    this.root.position.copy(cam.position);
    this.root.quaternion.copy(cam.quaternion);
    this.rifle.position.set(
      pose.x + sx + Math.cos(this.phase) * 0.014 * this.stride * swing - this.strafe * 0.012 * swing,
      pose.y + sy - Math.abs(Math.sin(this.phase)) * 0.016 * this.stride * swing + breathe - camJ * 0.5,
      pose.z + sz,
    );
    this.rifle.rotation.set(
      pose.rx + srx + Math.sin(idle * 0.9) * 0.004 * (1 - this.ads) * hold,
      pose.ry + sry,
      pose.rz + srz + Math.cos(this.phase) * 0.035 * this.stride * swing + this.strafe * 0.09 * swing,
      'YXZ',
    );
    // A fresh clip comes up in his left hand while he loads.
    this.clip.visible = !!st.reloading && this.reload > 0.35;
    this.held.arms?.pose(this.rifle, smooth(0.3, 0.95, this.reload), this.clip);
    // The operating rod comes back with the round and slams forward again.
    this.oprodT = Math.max(0, this.oprodT - dt);
    this.oprod.position.z = this.oprodT > 0 ? 0.06 * Math.sin((this.oprodT / 0.09) * Math.PI) : 0;
    this.flashT = Math.max(0, this.flashT - dt);
    this.flashMat.opacity = this.flashT > 0 ? 0.95 : 0;
    this.flash.scale.setScalar(this.flashT > 0 ? 0.8 + Math.random() * 0.7 : 1);
    // A hot barrel smokes on for a while after.
    if (show && this.heat > 0.25 && Math.random() < this.heat * dt * 6) this.smoke(cam, 1, 0.1);
    for (const p of this.puffs) {
      if (!p.s.visible) continue;
      p.life -= dt;
      if (p.life <= 0) { p.s.visible = false; continue; }
      const f = 1 - p.life / p.max;
      p.v.multiplyScalar(Math.exp(-2.2 * dt));
      p.v.y += 0.15 * dt;
      p.s.position.addScaledVector(p.v, dt);
      p.s.scale.setScalar(0.06 + f * 0.55);
      p.s.material.opacity = 0.3 * (1 - f) * Math.min(1, f * 8 + 0.2);
    }
    // The crosshair opens out with his speed, in the air and when he fires,
    // and closes up crouched; at the eye it is the rifle's own sights.
    const want = (st.air ? 0.8 : 0) + pace * (st.sprint ? 0.9 : 0.45) + (st.crouch ? -0.1 : 0.05);
    this.spread = damp(this.spread, Math.max(0, want), 6, dt);
    const fov = lerp(lerp(72, 46, this.ads), 80, this.run * (1 - this.ads)) + this.fovPunch;
    return { spread: this.spread, fov, ads: this.ads };
  }

  dispose() {
    this.held.done = true;
    this.scene.remove(this.root);
    this.root.traverse((o) => {
      if (!o.isMesh) return;
      // His arms' shape is kept for the next time.
      if (o.isSkinnedMesh) o.skeleton.dispose(); else o.geometry.dispose();
      o.material.dispose();
    });
    for (const p of this.puffs) { this.scene.remove(p.s); p.s.material.dispose(); }
  }
}
