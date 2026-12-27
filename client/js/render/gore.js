// Blood, and what is inside a man: shared by the soldiers ashore (infantry.js) and
// the crews of the bombers (airman.js). All of it is made here, none of it is film
// or anybody's model.
//
// - What lies on the ground is a picture of how deep the blood is, not of its
//   colour (`atlas`): a pool is that depth flooded to a level, so it creeps out in
//   lobes as he bleeds, is bright where it is thin and nearly black where it is
//   deep, has a rounded wet edge that takes the light, and dries brown from there.
//   Each is written to the card once and grows on the card, so hundreds cost nothing.
// - What flies is drawn out along its way, and marks the ground where it lands, long
//   ways on if it came in low.
// - Guts are tubes laid in folds, liver, torn muscle, ribs: six shapes, wet.

import * as THREE from '../../../vendor/three.module.js';
import { sendUsed } from './sent.js';

/** The clock all blood dries by, seconds. */
const NOW = { value: 0 };
export const bloodClock = (dt) => { NOW.value += dt; };

// ------------------------------------------------------------- sums for making it

const rng = (a) => () => {
  a = (a + 0x6d2b79f5) | 0;
  let t = Math.imul(a ^ (a >>> 15), 1 | a);
  t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
  return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
};
const hash = (x, y, z) => { const s = Math.sin(x * 127.1 + y * 311.7 + z * 74.7) * 43758.5453; return s - Math.floor(s); };
const ease = (t) => t * t * (3 - 2 * t);
/** Smooth noise, 0 to 1. */
function noise(x, y, z = 0) {
  const i = Math.floor(x), j = Math.floor(y), k = Math.floor(z), u = ease(x - i), v = ease(y - j), w = ease(z - k);
  const at = (c) => {
    const a = hash(i, j, c), b = hash(i + 1, j, c), d = hash(i, j + 1, c), e = hash(i + 1, j + 1, c);
    return a + (b - a) * u + (d - a) * v + (a - b - d + e) * u * v;
  };
  const p = at(k);
  return w ? p + (at(k + 1) - p) * w : p;
}

// ------------------------------------------------------------- blood on the ground

const SIDE = 192, ACROSS = 4, DOWN = 3;
/** Which cells of the picture are what. */
export const POOLS = [0, 1, 2], SPLATS = [3, 4, 5], CAST = [6, 7], SPOTS = [8, 9, 10, 11];

let ATLAS = null;
/** How deep the blood lies: three pools, three splashes, two flung out along +X and four of a few drops fallen. */
function atlas() {
  if (ATLAS) return ATLAS;
  const W = SIDE * ACROSS, px = new Uint8Array(W * SIDE * DOWN);
  for (let c = 0; c < ACROSS * DOWN; c++) {
    const h = new Float32Array(SIDE * SIDE), r = rng(c * 977 + 5);
    if (c < 3) {
      for (let j = 0; j < SIDE; j++) {
        for (let i = 0; i < SIDE; i++) {
          const x = (i + 0.5) / SIDE * 2 - 1, y = (j + 0.5) / SIDE * 2 - 1, s = c * 17.3;
          const n = (noise(x * 2.1 + s, y * 2.1 + 9) - 0.5) * 0.62 + (noise(x * 5.3 + s, y * 5.3) - 0.5) * 0.24 + (noise(x * 17 + s, y * 17) - 0.5) * 0.045;
          h[j * SIDE + i] = Math.max(0, 0.93 - Math.hypot(x, y) * 1.08 + n * Math.min(1, Math.hypot(x, y) * 2.2));
        }
      }
      // Nothing may reach the cell's edge.
      for (let j = 0; j < SIDE; j++) for (let i = 0; i < SIDE; i++) h[j * SIDE + i] *= Math.min(1, Math.min(i, j, SIDE - 1 - i, SIDE - 1 - j) / 9);
    } else {
      // Drops as they struck: each a low dome, running together where they meet.
      const drop = (x, y, a, b, turn, deep) => {
        const R = Math.max(a, b) * 1.05, cs = Math.cos(turn), sn = Math.sin(turn), P = (v) => Math.round((v * 0.5 + 0.5) * SIDE);
        for (let j = Math.max(4, P(y - R)); j <= Math.min(SIDE - 5, P(y + R)); j++) {
          for (let i = Math.max(4, P(x - R)); i <= Math.min(SIDE - 5, P(x + R)); i++) {
            const dx = (i + 0.5) / SIDE * 2 - 1 - x, dy = (j + 0.5) / SIDE * 2 - 1 - y;
            const u = (dx * cs + dy * sn) / a, v = (-dx * sn + dy * cs) / b, d = u * u + v * v;
            if (d < 1) h[j * SIDE + i] = Math.min(1, h[j * SIDE + i] + deep * (1 - d));
          }
        }
      };
      if (c >= 8) {
        // Dripped: a drop or three, round, with the little it threw up as it struck.
        for (let k = 0; k < 1 + c % 3; k++) {
          const x = (r() - 0.5) * 0.9 * (k ? 1 : 0.3), y = (r() - 0.5) * 0.9 * (k ? 1 : 0.3), z = (k ? 0.09 : 0.2) + r() * 0.12;
          for (let q = 0; q < 7; q++) drop(x + (r() - 0.5) * z * 0.5, y + (r() - 0.5) * z * 0.5, z * (0.7 + r() * 0.35), z * (0.7 + r() * 0.35), r() * 6, 0.35);
          for (let q = 0; q < 13; q++) { const a = r() * 6.283, t = z * (1.05 + r() * r() * 1.3), w = 0.008 + r() * r() * 0.03; drop(x + Math.cos(a) * t, y + Math.sin(a) * t, w * 1.5, w, a, 0.7); }
        }
      } else if (c >= 6) {
        for (let k = 0; k < 14; k++) { const t = r(); drop(-0.74 + t * 0.95, (r() - 0.5) * (0.12 + t * 0.4), (0.13 - t * 0.07) * (0.5 + r() * 0.8), (0.055 - t * 0.03) * (0.5 + r()), (r() - 0.5) * 0.5, 0.6); }
        for (let k = 0; k < 95; k++) {
          const t = Math.sqrt(r()), a = (r() - 0.5) * 0.62 * (0.4 + t), z = (0.012 + r() * r() * 0.045) * (1.25 - t * 0.6);
          drop(-0.8 + t * 1.66, Math.sin(a) * (0.2 + t * 1.1), z * (1.4 + t * 2.4), z * 0.62, a * 0.8, 0.7);
        }
      } else {
        for (let k = 0; k < 8; k++) drop((r() - 0.5) * 0.5, (r() - 0.5) * 0.5, 0.05 + r() * 0.15, 0.05 + r() * 0.12, r() * 6, 0.6);
        for (let k = 0; k < 15; k++) {
          // A finger thrown out of it, with the drop it ended in.
          const a = (c - 3) * 2 + (r() + r() + r() - 1.5) * 3.6, far = 0.12 + r() * r() * 0.62, w = 0.012 + r() * 0.022;
          for (let q = 0; q < 6; q++) { const t = 0.15 + far * q / 6; if (r() < 0.8) drop(Math.cos(a) * t, Math.sin(a) * t, 0.07, w * (1.3 - q / 7), a, 0.55); }
          drop(Math.cos(a) * (0.17 + far), Math.sin(a) * (0.17 + far), w * 2, w * 1.35, a, 0.8);
        }
        for (let k = 0; k < 90; k++) { const a = r() * 6.283, t = 0.25 + Math.sqrt(r()) * 0.66, z = 0.006 + r() * r() * 0.026; drop(Math.cos(a) * t, Math.sin(a) * t, z * (1 + t), z, a, 0.7); }
      }
    }
    const x0 = (c % ACROSS) * SIDE, y0 = Math.floor(c / ACROSS) * SIDE;
    for (let j = 0; j < SIDE; j++) for (let i = 0; i < SIDE; i++) px[(y0 + j) * W + x0 + i] = Math.round(Math.min(1, h[j * SIDE + i]) * 255);
  }
  ATLAS = new THREE.DataTexture(px, W, SIDE * DOWN, THREE.RedFormat);
  ATLAS.minFilter = THREE.LinearMipmapLinearFilter;
  ATLAS.magFilter = THREE.LinearFilter;
  ATLAS.generateMipmaps = true;
  ATLAS.unpackAlignment = 1;
  ATLAS.anisotropy = 4;
  ATLAS.needsUpdate = true;
  return ATLAS;
}

/** What the sky lays on anything wet, so it shines on the side away from the sun too. */
const SKY = `
#if NUM_HEMI_LIGHTS > 0
  { float rim = pow(1.0 - clamp(dot(normalize(normal), normalize(vViewPosition)), 0.0, 1.0), 4.0);
    totalEmissiveRadiance += hemisphereLights[0].skyColor * gloss * (0.006 + 0.085 * rim); }
#endif`;

let POOL_MAT = null;
/** Blood lying on something. `aInfo`: its cell, how high it floods, when it was laid (under 0: always wet), how long it takes to spread. */
export function bloodMaterial() {
  if (POOL_MAT) return POOL_MAT;
  const m = new THREE.MeshPhongMaterial({
    color: 0xffffff, specular: 0xffffff, shininess: 420, transparent: true, depthWrite: false,
    polygonOffset: true, polygonOffsetFactor: -2, polygonOffsetUnits: -2,
  });
  m.userData.painted = true;
  m.onBeforeCompile = (s) => {
    s.uniforms.uDeep = { value: atlas() };
    s.uniforms.uNow = NOW;
    s.vertexShader = `attribute vec4 aInfo; uniform float uNow; varying vec2 vCell; varying float vCut; varying float vDry; varying vec3 vT; varying vec3 vB;\n${s.vertexShader}`
      .replace('#include <begin_vertex>', `#include <begin_vertex>
  float cell = floor(aInfo.x + 0.5);
  vCell = (vec2(mod(cell, ${ACROSS}.0), floor(cell / ${ACROSS}.0)) + uv) / vec2(${ACROSS}.0, ${DOWN}.0);
  float age = aInfo.z < 0.0 ? 1e4 : max(0.0, uNow - aInfo.z);
  vCut = 1.0 - aInfo.y * sqrt(clamp(age / max(aInfo.w, 0.01), 0.0, 1.0));
  vDry = aInfo.z < 0.0 ? 0.0 : 1.0 - exp(-max(0.0, age - aInfo.w) / 150.0);
  mat3 lie = mat3(modelViewMatrix);
#ifdef USE_INSTANCING
  lie = lie * mat3(instanceMatrix);
#endif
  vT = normalize(lie * vec3(1.0, 0.0, 0.0)); vB = normalize(lie * vec3(0.0, 0.0, 1.0));`);
    s.fragmentShader = `uniform sampler2D uDeep; varying vec2 vCell; varying float vCut; varying float vDry; varying vec3 vT; varying vec3 vB;\n${s.fragmentShader}`
      .replace('#include <map_fragment>', `
  float deep = texture2D(uDeep, vCell).r - vCut;
  float soft = max(fwidth(deep), 0.004);
  float lies = smoothstep(0.0, soft * 1.6, deep);
  if (lies < 0.01) discard;
  float thick = 1.0 - exp(-max(deep, 0.0) * 7.0);
  // It dries from the edge in, and a dried edge is the darkest of it.
  float dry = clamp(vDry * (1.5 - thick * 0.7), 0.0, 1.0);
  vec3 wetCol = mix(vec3(0.165, 0.0055, 0.0045), vec3(0.060, 0.0016, 0.0016), thick);
  vec3 dryCol = mix(vec3(0.115, 0.020, 0.010), vec3(0.030, 0.0050, 0.0035), max(thick, 1.0 - smoothstep(0.0, 0.05, deep)));
  diffuseColor.rgb = mix(wetCol, dryCol, dry);
  diffuseColor.a = lies * mix(0.80, 0.97, thick);
  float gloss = (1.0 - dry * 0.93) * smoothstep(0.0, 0.05, deep);`)
      .replace('#include <specularmap_fragment>', 'float specularStrength = gloss * 0.045;')
      .replace('#include <normal_fragment_maps>', `
  { vec2 d = vec2(1.0 / ${SIDE * ACROSS}.0, 1.0 / ${SIDE * DOWN}.0) * 1.5;
    vec2 g = vec2(texture2D(uDeep, vCell + vec2(d.x, 0.0)).r - texture2D(uDeep, vCell - vec2(d.x, 0.0)).r,
      texture2D(uDeep, vCell + vec2(0.0, d.y)).r - texture2D(uDeep, vCell - vec2(0.0, d.y)).r);
    // Level in the middle, rounded over at its edge.
    float edge = exp(-max(deep, 0.0) * 14.0);
    normal = normalize(normal - (vT * g.x + vB * g.y) * (0.25 + 5.0 * edge)); }`)
      .replace('#include <lights_fragment_end>', `#include <lights_fragment_end>${SKY}`);
  };
  m.customProgramCacheKey = () => 'blood';
  POOL_MAT = m;
  return m;
}

/** A sheet lying flat, its picture laid the way +X and +Z go; `bow` lets its edges down, to lie round a limb. */
function sheet(info, bow = 0, cuts = 1) {
  const g = new THREE.PlaneGeometry(2, 2, cuts, cuts).rotateX(-Math.PI / 2);
  const p = g.attributes.position, uv = g.attributes.uv;
  for (let i = 0; i < p.count; i++) {
    uv.setXY(i, p.getX(i) * 0.5 + 0.5, p.getZ(i) * 0.5 + 0.5);
    if (bow) p.setY(i, -bow * p.getX(i) ** 2);
  }
  if (bow) g.computeVertexNormals();
  if (info) g.setAttribute('aInfo', new THREE.Float32BufferAttribute(Array(p.count).fill(info).flat(), 4));
  return g;
}
const SHEETS = new Map();
/** One mark of blood by itself, to be hung on something: `cell` of the picture, wet. */
export function bloodMark(cell, level = 0.9, bow = 0) {
  const k = `${cell}|${level}|${bow}`;
  if (!SHEETS.has(k)) SHEETS.set(k, sheet([cell, level, -1, 1], bow, bow ? 6 : 1));
  const m = new THREE.Mesh(SHEETS.get(k), bloodMaterial());
  m.renderOrder = 2;
  return m;
}

const _m = new THREE.Matrix4(), _p = new THREE.Vector3(), _s = new THREE.Vector3(), _q = new THREE.Quaternion(), _q2 = new THREE.Quaternion();
const _n = new THREE.Vector3(), UP = new THREE.Vector3(0, 1, 0);

/** All the blood lying on the ground of one scene: `most` marks, the oldest written over. */
export class Stains {
  constructor(scene, most = 1600) {
    this.scene = scene;
    this.most = most;
    const g = sheet(null);
    this.info = new THREE.InstancedBufferAttribute(new Float32Array(most * 4), 4);
    g.setAttribute('aInfo', this.info);
    this.mesh = new THREE.InstancedMesh(g, bloodMaterial(), most);
    this.mesh.frustumCulled = false;
    this.mesh.renderOrder = 2;
    this.mesh.count = 0;
    this.mesh.visible = false;
    this.next = 0;
    this.new = 0;
    scene.add(this.mesh);
  }

  /** A mark at (x, y, z) on ground facing `n`: `a` metres half across along bearing `yaw`, `b` the other way. */
  lay(x, y, z, n, a, b, yaw, cell, level, secs = 0.12, wait = 0) {
    const i = this.next;
    this.next = (i + 1) % this.most;
    _q.setFromUnitVectors(UP, n).multiply(_q2.setFromAxisAngle(UP, yaw));
    this.mesh.setMatrixAt(i, _m.compose(_p.set(x, y, z).addScaledVector(n, 0.012 + Math.random() * 0.006), _q, _s.set(a, 1, b)));
    this.info.setXYZW(i, cell, level, NOW.value + wait, secs);
    this.mesh.count = Math.max(this.mesh.count, i + 1);
    this.new++;
  }

  update() {
    this.mesh.visible = this.mesh.count > 0;
    if (!this.new) return;
    // Only what was laid since last time; all of it when that went round the end.
    const n = Math.min(this.new, this.most), from = this.next - n;
    for (const [at, k] of [[this.mesh.instanceMatrix, 16], [this.info, 4]]) {
      if (from >= 0) at.addUpdateRange(from * k, n * k); else { at.clearUpdateRanges(); at.addUpdateRange(0, this.most * k); }
      at.needsUpdate = true;
    }
    this.new = 0;
  }

  clear() { this.mesh.count = 0; this.next = 0; this.new = 0; this.mesh.visible = false; }

  dispose() { this.scene.remove(this.mesh); this.mesh.geometry.dispose(); this.mesh.dispose(); }
}

// ------------------------------------------------------------- blood in the air

let DROP = null;
/** Drops in the air: a ball drawn out along the way it goes, wet. Shared by the two kinds of scene. */
export class Spray {
  constructor(scene, most = 1200) {
    this.scene = scene;
    this.most = most;
    if (!DROP) {
      DROP = new THREE.MeshPhongMaterial({ color: 0x5c0706, specular: 0xffffff, shininess: 90 });
      DROP.specular.setScalar(0.12);
      DROP.userData.painted = true;
    }
    // A drop is rounded ahead and draws out to a tail behind it (+Y is the way it goes).
    const g = new THREE.SphereGeometry(1, 7, 6), p = g.attributes.position;
    for (let i = 0; i < p.count; i++) if (p.getY(i) < 0) { const k = 1 + p.getY(i) * 0.75; p.setXYZ(i, p.getX(i) * k, p.getY(i) * 1.7, p.getZ(i) * k); }
    this.mesh = new THREE.InstancedMesh(g, DROP, most);
    this.mesh.instanceMatrix.setUsage(THREE.DynamicDrawUsage);
    this.mesh.frustumCulled = false;
    this.mesh.count = 0;
    this.n = 0;
    scene.add(this.mesh);
  }

  begin() { this.n = 0; }

  put(x, y, z, vx, vy, vz, r) {
    if (this.n >= this.most) return;
    const v = Math.hypot(vx, vy, vz), long = 1 + Math.min(4.5, v * 0.42);
    if (v > 0.01) _q.setFromUnitVectors(UP, _n.set(vx / v, vy / v, vz / v)); else _q.identity();
    this.mesh.setMatrixAt(this.n++, _m.compose(_p.set(x, y, z), _q, _s.set(r / Math.sqrt(long), r * long, r / Math.sqrt(long))));
  }

  end() {
    this.mesh.count = this.n;
    this.mesh.visible = this.n > 0;
    if (this.n) sendUsed(this.mesh.instanceMatrix, this.n);
  }

  dispose() { this.scene.remove(this.mesh); this.mesh.geometry.dispose(); this.mesh.dispose(); }
}

// ------------------------------------------------------------- what was in him

const RAW = {
  gut: [0.50, 0.200, 0.150], fat: [0.62, 0.40, 0.16], liver: [0.125, 0.012, 0.010], meat: [0.150, 0.0135, 0.0105], bone: [0.47, 0.36, 0.24],
};
const VEIN = 1, FIBRE = 2, PLAIN = 0;

/** Faces gathered as they are made, with a colour a point and how its surface runs. */
class Flesh {
  constructor() { this.p = []; this.c = []; this.i = []; }

  /** A tube along `pts`, `r(t, a)` thick, shut at both ends. */
  tube(pts, around, r, col, kind) {
    const base = this.p.length / 3, n = pts.length, t = new THREE.Vector3(), u = new THREE.Vector3(0.3, 1, 0.2).normalize(), v = new THREE.Vector3();
    for (let k = 0; k < n; k++) {
      t.subVectors(pts[Math.min(n - 1, k + 1)], pts[Math.max(0, k - 1)]).normalize();
      u.addScaledVector(t, -u.dot(t)).normalize();
      v.crossVectors(t, u);
      for (let a = 0; a < around; a++) {
        const w = a / around * Math.PI * 2, R = r(k / (n - 1), w), C = Math.cos(w) * R, S = Math.sin(w) * R;
        this.p.push(pts[k].x + u.x * C + v.x * S, pts[k].y + u.y * C + v.y * S, pts[k].z + u.z * C + v.z * S);
        this.c.push(...col, kind);
      }
      if (k) for (let a = 0; a < around; a++) { const A = base + (k - 1) * around, b = (a + 1) % around; this.i.push(A + a, A + b, A + a + around, A + b, A + b + around, A + a + around); }
    }
    for (const [k, turn] of [[0, 1], [n - 1, 0]]) {
      const c = this.p.length / 3, A = base + k * around;
      this.p.push(pts[k].x, pts[k].y, pts[k].z); this.c.push(RAW.meat[0], RAW.meat[1], RAW.meat[2], PLAIN);
      for (let a = 0; a < around; a++) { const b = (a + 1) % around; if (turn) this.i.push(c, A + b, A + a); else this.i.push(c, A + a, A + b); }
    }
    return this;
  }

  /** A lump: a ball of `fine` cuts, each point put where `f` sends its direction, coloured by `col(d)`. */
  lump(fine, f, col) {
    const g = new THREE.IcosahedronGeometry(1, fine), q = g.attributes.position, seen = new Map(), base = this.p.length / 3, d = new THREE.Vector3();
    let n = 0;
    for (let i = 0; i < q.count; i++) {
      d.fromBufferAttribute(q, i).normalize();
      const k = `${d.x.toFixed(4)},${d.y.toFixed(4)},${d.z.toFixed(4)}`;
      if (!seen.has(k)) { seen.set(k, base + n++); this.p.push(...f(d)); this.c.push(...col(d)); }
      this.i.push(seen.get(k));
    }
    g.dispose();
    return this;
  }

  done() {
    const g = new THREE.BufferGeometry();
    g.setAttribute('position', new THREE.Float32BufferAttribute(this.p, 3));
    g.setAttribute('aFlesh', new THREE.Float32BufferAttribute(this.c, 4));
    g.setIndex(this.i);
    g.computeVertexNormals();
    return g;
  }
}

const P3 = (x, y, z) => new THREE.Vector3(x, y, z);
/** Gut is never one breadth: it is drawn in every few centimetres, and swells between. */
const gutR = (r, long, s) => (t, a) => r * (0.86 + 0.17 * Math.abs(Math.sin(t * long * 38 + s)) + 0.16 * (noise(t * long * 9 + s, a * 0.9) - 0.5)) * Math.min(1, 0.45 + Math.min(t, 1 - t) * 30);
const line = (pts, n) => new THREE.CatmullRomCurve3(pts, false, 'centripetal').getSpacedPoints(n);
/** Torn muscle: strands and lumps, with fat in it and blood over it. */
const torn = (s, a, b, c) => (d) => {
  const k = 0.72 + 0.42 * noise(d.x * 2.3 + s, d.y * 2.3, d.z * 2.3 + 7) + 0.22 * (noise(d.x * 7 + s, d.y * 7, d.z * 7) - 0.5);
  return [d.x * a * k, Math.max(-b * 0.45, d.y * b * k), d.z * c * k];
};
const meatCol = (s) => (d) => {
  const f = noise(d.x * 3.4 + s, d.y * 3.4, d.z * 3.4 + 3);
  return f > 0.74 ? [...RAW.fat, PLAIN] : [RAW.meat[0] * (0.7 + f * 0.6), RAW.meat[1], RAW.meat[2], FIBRE];
};

// Each lies with +Y up off the ground. `lo`: as made for further off.
const SHAPES = {
  // A heap of gut in folds, laid back and forth and over itself, with its end trailing.
  coil(lo) {
    const r = rng(41), pts = [];
    for (let L = 0; L < 2; L++) {
      const rows = L ? 4 : 6, wide = L ? 0.085 : 0.135, turn = L ? 1.15 : 0.1;
      for (let i = 0; i < rows; i++) {
        const z = (i - (rows - 1) / 2) * 0.034, half = wide * Math.sqrt(Math.max(0.2, 1 - (z / (L ? 0.1 : 0.125)) ** 2));
        for (let q = 0; q < 4; q++) {
          const x = (i % 2 ? -1 : 1) * (q / 1.5 - 1) * half + (r() - 0.5) * 0.02, w = z + (r() - 0.5) * 0.022;
          pts.push(P3(x * Math.cos(turn) - w * Math.sin(turn), 0.016 + L * 0.027 + r() * 0.007, x * Math.sin(turn) + w * Math.cos(turn)));
        }
      }
    }
    pts.push(P3(0.13, 0.03, 0.10), P3(0.20, 0.017, 0.08), P3(0.25, 0.016, 0.15), P3(0.33, 0.015, 0.13));
    const f = new Flesh().tube(line(pts, lo ? 90 : 300), lo ? 5 : 9, gutR(0.0185, 2.6, 1), RAW.gut, VEIN);
    // The fat and skin that held it together.
    return f.lump(lo ? 1 : 3, torn(3, 0.11, 0.028, 0.085), () => [...RAW.fat, VEIN]).done();
  },
  liver(lo) {
    return new Flesh().lump(lo ? 1 : 4, (d) => {
      const k = 1 + 0.22 * (noise(d.x * 1.7 + 5, d.y * 1.7, d.z * 1.7) - 0.5) - 0.34 * Math.exp(-(((d.x + 0.12) / 0.09) ** 2)) * Math.max(0, d.z);
      return [d.x * 0.115 * k, 0.012 + d.y * 0.030 * k * (1 - d.x * 0.35), d.z * 0.072 * k * (1 + d.x * 0.3)];
    }, () => [...RAW.liver, PLAIN]).done();
  },
  meat(lo) { return new Flesh().lump(lo ? 1 : 3, torn(11, 0.062, 0.034, 0.042), meatCol(2)).done(); },
  // Two ribs and what was between them.
  ribs(lo) {
    const f = new Flesh(), n = lo ? 7 : 20;
    for (const [z, a0, a1] of [[-0.021, 0.2, 1.75], [0.021, 0.45, 1.5]]) {
      f.tube(Array.from({ length: n }, (_, i) => { const a = a0 + (a1 - a0) * i / (n - 1); return P3(Math.cos(a) * 0.115 - 0.02, Math.sin(a) * 0.07 - 0.005, z + (a - 1) * 0.012); }), lo ? 4 : 7,
        (t, a) => 0.0062 * (1 + 0.35 * Math.abs(Math.sin(a))) * (0.8 + 0.4 * noise(t * 14 + z * 50, a)), RAW.bone, PLAIN);
    }
    return f.lump(lo ? 1 : 3, (d) => { const a = 0.95 + d.x * 0.55, k = 0.8 + 0.4 * noise(d.x * 5, d.y * 5, d.z * 5 + 2), R = d.y * 0.012 * k; return [Math.cos(a) * (0.115 + R) - 0.02, Math.sin(a) * (0.07 + R) - 0.005, d.z * 0.028 * k]; }, meatCol(8)).done();
  },
  // Where a limb came away: a ragged cup of flesh round the end of the bone. +Y points out of it; as wide as an arm.
  stump(lo) {
    const f = new Flesh().lump(lo ? 1 : 3, (d) => {
      const out = Math.max(0, d.y), a = Math.atan2(d.z, d.x), rag = noise(Math.cos(a) * 3 + 4, Math.sin(a) * 3 + 4, out * 2);
      const k = 0.88 + 0.28 * noise(d.x * 4 + 1, d.y * 4, d.z * 4);
      return [d.x * 0.056 * k, (d.y < 0 ? d.y * 0.03 : out * (0.012 + 0.055 * rag * Math.hypot(d.x, d.z) * 1.6)), d.z * 0.056 * k];
    }, meatCol(5));
    return f.tube([P3(0, -0.01, 0), P3(0.002, 0.018, 0.001), P3(0.003, 0.036, -0.002), P3(0.004, 0.047, -0.001)], lo ? 5 : 9, (t, a) => 0.0125 * (1 - 0.25 * t + 0.25 * t * (noise(a * 1.7, t * 5) - 0.5)), RAW.bone, PLAIN).done();
  },
};
export const VISCERA = Object.keys(SHAPES);
const MADE = new Map();
/** One of them, `lo` as made for further off. Made once and shared. */
export function viscera(name, lo = false) {
  const k = name + (lo ? 1 : 0);
  if (!MADE.has(k)) MADE.set(k, SHAPES[name](lo));
  return MADE.get(k);
}

const fleshFragment = (s) => {
  s.fragmentShader = `varying vec4 vFlesh; varying vec3 vAt; float gloss;\n${NOISE}\n${s.fragmentShader}`
    .replace('#include <map_fragment>', `
  float far = clamp(length(fwidth(vAt)) * 90.0, 0.0, 1.0);
  float a1 = bloodNoise(vAt * 34.0), a2 = mix(bloodNoise(vAt * 120.0), 0.5, far);
  vec3 raw = vFlesh.rgb * (0.78 + 0.44 * a2);
  float vein = (1.0 - smoothstep(0.0, 0.055, abs(bloodNoise(vAt * 52.0 + a1 * 1.6) - 0.5))) * (1.0 - far);
  if (vFlesh.a > 0.5 && vFlesh.a < 1.5) raw = mix(raw, vec3(0.17, 0.012, 0.022), vein * 0.75);
  if (vFlesh.a > 1.5) raw *= 0.62 + 0.76 * mix(bloodNoise(vec3(vAt.x * 28.0, vAt.y * 260.0, vAt.z * 260.0)), 0.5, far);
  float run = smoothstep(0.40, 0.66, bloodNoise(vAt * 15.0 + 7.0) + (a2 - 0.5) * 0.22);
  diffuseColor.rgb = mix(raw, vec3(0.070, 0.0028, 0.0025), run * 0.86);
  gloss = 0.55 + 0.45 * run;`)
    .replace('#include <specularmap_fragment>', 'float specularStrength = gloss * 0.085;')
    .replace('#include <normal_fragment_maps>', `
  { vec3 dx = dFdx(-vViewPosition), dy = dFdy(-vViewPosition); float h = (a2 + a1) * 0.0016 * (1.0 - far);
  float hx = dFdx(h), hy = dFdy(h); vec3 r1 = cross(dy, normal), r2 = cross(normal, dx); float det = dot(dx, r1);
  normal = normalize(abs(det) * normal - sign(det) * (hx * r1 + hy * r2)); }`)
    .replace('#include <lights_fragment_end>', `#include <lights_fragment_end>${SKY}`);
};
let FLESH = null;
/** Raw flesh, wet: veins on gut, strands in muscle, and blood run over all of it. */
export function fleshMaterial() {
  if (FLESH) return FLESH;
  const m = new THREE.MeshPhongMaterial({ color: 0xffffff, specular: 0xffffff, shininess: 70 });
  m.userData.painted = true;
  m.onBeforeCompile = (s) => {
    s.vertexShader = `attribute vec4 aFlesh; varying vec4 vFlesh; varying vec3 vAt;\n${s.vertexShader}`
      .replace('#include <begin_vertex>', `#include <begin_vertex>
  vFlesh = aFlesh; vAt = position;
#ifdef USE_INSTANCING
  vAt += fract(instanceMatrix[3].zxy * 0.37) * 3.0;
#endif`);
    fleshFragment(s);
  };
  m.customProgramCacheKey = () => 'flesh';
  FLESH = m;
  return m;
}
/** Noise in space for whatever is shaded raw or bloody. */
export const NOISE = `
float bloodHash(vec3 p) { p = fract(p * vec3(0.1031, 0.1030, 0.0973)); p += dot(p, p.yxz + 33.33); return fract((p.x + p.y) * p.z); }
float bloodNoise(vec3 p) {
  vec3 i = floor(p), f = fract(p); f = f * f * (3.0 - 2.0 * f); i += 200.0;
  return mix(mix(mix(bloodHash(i), bloodHash(i + vec3(1, 0, 0)), f.x), mix(bloodHash(i + vec3(0, 1, 0)), bloodHash(i + vec3(1, 1, 0)), f.x), f.y),
    mix(mix(bloodHash(i + vec3(0, 0, 1)), bloodHash(i + vec3(1, 0, 1)), f.x), mix(bloodHash(i + vec3(0, 1, 1)), bloodHash(i + vec3(1, 1, 1)), f.x), f.y), f.z);
}`;

/** How many wounds one man can show. Each is (x, y, z) on him as he was modelled, and `woundOf` in w. */
export const WOUNDS = 4;
/** A hole `hole` metres in radius with blood soaked `soak` metres round it, as one number. */
export const woundOf = (hole, soak) => Math.round(hole * 1000) + Math.min(0.98, Math.max(0.004, soak));
/** One more wound among his, at `at` on him as he was modelled: `hole` metres in radius, bleeding out to `to`. */
export function mark(wounds, at, hole, to) {
  // Hit there again, it is the same wound, worse.
  const was = wounds.find((q) => Math.hypot(q.x - at.x, q.y - at.y, q.z - at.z) < q.hole + hole);
  if (was) { was.hole = Math.min(0.09, Math.hypot(was.hole, hole)); was.to = Math.min(0.5, was.to + to * 0.3); return was; }
  if (wounds.length >= WOUNDS) wounds.shift();
  const w = new THREE.Vector4(at.x, at.y, at.z, 0);
  w.hole = hole; w.soak = 0.015; w.to = to;
  w.w = woundOf(hole, w.soak);
  wounds.push(w);
  return w;
}
/** His blood soaking on through his clothes. */
export function soakOn(wounds, dt, slow) { for (const w of wounds) { w.soak += (w.to - w.soak) * (1 - Math.exp(-dt / slow)); w.w = woundOf(w.hole, w.soak); } }
/**
 * Where he was hit: the hole, torn flesh in it, and blood soaking out through his clothes from
 * it, further along some threads than others. WOUND(i) is what the shader calls to read one.
 */
export const SOAK = `
  float torn = 0.0;
  for (int i = 0; i < ${WOUNDS}; i++) {
    vec4 w = WOUND(i);
    if (w.w <= 0.0) break;
    vec3 q = vBody - w.xyz;
    float spread = fract(w.w), hole = floor(w.w) * 0.001, far = length(q);
    if (far > spread * 1.6 + hole * 1.6) continue;
    float at = length(q * vec3(1.0, q.y < 0.0 ? 0.62 : 1.15, 1.0));
    float n1 = bloodNoise(q * 19.0 + 3.0 + w.xyz * 9.0) - 0.5, n2 = bloodNoise(q * 74.0) - 0.5;
    soaked = max(soaked, 1.0 - smoothstep(0.60, 0.94, at / max(spread, 0.001) + n1 * 0.62 + n2 * 0.26));
    if (hole > 0.0) torn = max(torn, 1.0 - smoothstep(0.72, 1.0, far / hole + (bloodNoise(q * (1.6 / hole) + 5.0) - 0.5) * 0.95));
  }
  diffuseColor.rgb = mix(diffuseColor.rgb, diffuseColor.rgb * vec3(0.20, 0.013, 0.010) + vec3(0.018, 0.0006, 0.0005), soaked * 0.96);
  if (torn > 0.0) {
    float f = bloodNoise(vBody * 95.0), g = bloodNoise(vBody * vec3(60.0, 330.0, 330.0));
    vec3 raw = f > 0.71 ? vec3(0.30, 0.15, 0.055) : mix(vec3(0.030, 0.0012, 0.0012), vec3(0.150, 0.0110, 0.0085), f * 0.5 + g * 0.6);
    diffuseColor.rgb = mix(diffuseColor.rgb, raw, torn);
  }`;
/** In the vertex shader: his body stove in where he is torn. `laid` is where the point is as modelled. */
export const DENT = `
  for (int i = 0; i < ${WOUNDS}; i++) {
    vec4 w = WOUND(i);
    if (w.w <= 0.0) break;
    float hole = floor(w.w) * 0.001;
    if (hole > 0.010) { float at = distance(position, w.xyz) / (hole * 1.15); laid -= normal * hole * 0.62 * exp(-at * at); }
  }`;
export const WET = 'specularStrength = mix(mix(specularStrength, 0.05, soaked), 0.30, torn);\n#include <normal_fragment_begin>';

/** One piece of a man's insides by itself, to be hung on something. */
export function fleshPiece(name, lo = false) {
  const m = new THREE.Mesh(viscera(name, lo), fleshMaterial());
  m.castShadow = true;
  return m;
}

// How many of each at most near the eye and further off, and where the one gives way to the other.
const MOST = [90, 420], NEAR = 14, GONE = 170;
/** Every piece of anybody in one scene: a batch a shape and a fineness. */
export class Offal {
  constructor(scene) {
    this.scene = scene;
    this.sets = new Map();
    for (const name of VISCERA) {
      this.sets.set(name, [false, true].map((lo, k) => {
        const mesh = new THREE.InstancedMesh(viscera(name, lo), fleshMaterial(), MOST[k]);
        mesh.instanceMatrix.setUsage(THREE.DynamicDrawUsage);
        mesh.frustumCulled = false;
        mesh.castShadow = !lo;
        mesh.receiveShadow = !lo;
        mesh.count = 0;
        mesh.visible = false;
        scene.add(mesh);
        return mesh;
      }));
    }
  }

  begin() { for (const s of this.sets.values()) { s[0].count = 0; s[1].count = 0; } }

  /** One at matrix `m`, `d` metres from the eye. */
  put(name, m, d) {
    if (d > GONE) return;
    const s = this.sets.get(name), k = d < NEAR && s[0].count < MOST[0] ? 0 : 1;
    if (s[k].count < MOST[k]) s[k].setMatrixAt(s[k].count++, m);
  }

  end() {
    for (const s of this.sets.values()) for (const mesh of s) { mesh.visible = mesh.count > 0; if (mesh.count) sendUsed(mesh.instanceMatrix, mesh.count); }
  }

  dispose() { for (const s of this.sets.values()) for (const mesh of s) { this.scene.remove(mesh); mesh.dispose(); } }
}

// ------------------------------------------------------------- guts that hang and trail

const LINKS = 12, ROPES = 72;
const ROPE_VERT = `
uniform highp sampler2D uChain; attribute vec2 aRope; varying vec4 vFlesh; varying vec3 vAt;
vec3 chainAt(int i) { return texelFetch(uChain, ivec2(clamp(i, 0, ${LINKS - 1}), gl_InstanceID), 0).xyz; }
vec3 ropeC; vec3 ropeO;
void rope() {
  vec4 how = texelFetch(uChain, ivec2(${LINKS}, gl_InstanceID), 0);
  float f = aRope.x * ${LINKS - 1}.0; int i = int(min(floor(f), ${LINKS - 2}.0)); f -= float(i);
  vec3 a = chainAt(i - 1), b = chainAt(i), c = chainAt(i + 1), d = chainAt(i + 2);
  ropeC = 0.5 * (2.0 * b + (c - a) * f + (2.0 * a - 5.0 * b + 4.0 * c - d) * f * f + (3.0 * b - a - 3.0 * c + d) * f * f * f);
  vec3 t = (c - a) + (2.0 * a - 5.0 * b + 4.0 * c - d) * 2.0 * f + (3.0 * b - a - 3.0 * c + d) * 3.0 * f * f;
  t = normalize(t + vec3(1e-5));
  vec3 u = normalize(cross(t, vec3(0.30, 0.50, 0.81))), v = cross(t, u);
  ropeO = u * cos(aRope.y) + v * sin(aRope.y);
  float s = aRope.x * how.z, r = how.x * (0.84 + 0.20 * abs(sin(s * 36.0 + how.y)) + 0.09 * sin(s * 13.0 + aRope.y + how.y * 3.0)) * min(1.0, 0.35 + min(aRope.x, 1.0 - aRope.x) * 26.0);
  ropeC += ropeO * r * (aRope.x <= 0.0 || aRope.x >= 1.0 ? 0.0 : 1.0);
  vFlesh = vec4(${RAW.gut.map((v) => v.toFixed(3)).join(', ')}, 1.0);
  vAt = vec3(cos(aRope.y) * how.x, s + how.y, sin(aRope.y) * how.x);
}`;

/** Lengths of gut: each a chain that hangs, drags and lies in whatever folds it falls in. */
export class Ropes {
  constructor(scene) {
    this.scene = scene;
    this.list = [];
    const g = new THREE.InstancedBufferGeometry(), at = [], ix = [], n = 56, m = 8;
    for (let i = 0; i <= n; i++) for (let k = 0; k <= m; k++) { at.push(i / n, k / m * Math.PI * 2); if (i && k) { const a = (i - 1) * (m + 1) + k - 1, b = a + m + 1; ix.push(a, a + 1, b, a + 1, b + 1, b); } }
    g.setAttribute('aRope', new THREE.Float32BufferAttribute(at, 2));
    g.setAttribute('position', new THREE.Float32BufferAttribute(new Float32Array(at.length / 2 * 3), 3));
    g.setAttribute('normal', new THREE.Float32BufferAttribute(new Float32Array(at.length / 2 * 3), 3));
    g.setIndex(ix);
    g.instanceCount = 0;
    this.data = new Float32Array((LINKS + 1) * ROPES * 4);
    this.chain = new THREE.DataTexture(this.data, LINKS + 1, ROPES, THREE.RGBAFormat, THREE.FloatType);
    this.chain.needsUpdate = true;
    const mat = new THREE.MeshPhongMaterial({ color: 0xffffff, specular: 0xffffff, shininess: 70, side: THREE.DoubleSide });
    mat.userData.painted = true;
    mat.onBeforeCompile = (s) => {
      fleshFragment(s);
      s.uniforms.uChain = { value: this.chain };
      s.vertexShader = `${ROPE_VERT}\n${s.vertexShader}`.replace('#include <beginnormal_vertex>', 'rope(); vec3 objectNormal = ropeO;').replace('#include <begin_vertex>', 'vec3 transformed = ropeC;');
    };
    mat.customProgramCacheKey = () => 'gut';
    this.mesh = new THREE.Mesh(g, mat);
    this.mesh.frustumCulled = false;
    this.mesh.visible = false;
    this.mesh.receiveShadow = true;
    scene.add(this.mesh);
  }

  /** One `long` metres, from (x, y, z), going (vx, vy, vz). `hold(out)` keeps its near end where it says, till it answers false. */
  add(x, y, z, vx, vy, vz, long = 0.55, hold = null) {
    if (this.list.length >= ROPES) this.list.shift();
    const l = long / (LINKS - 1), p = new Float32Array(LINKS * 3), v = new Float32Array(LINKS * 3), a = Math.random() * 6.28;
    // Coming out of him it is all in a bunch.
    for (let i = 0; i < LINKS; i++) {
      p[i * 3] = x + Math.cos(a + i * 1.7) * l * 0.45; p[i * 3 + 1] = y + Math.sin(i * 2.3) * l * 0.4; p[i * 3 + 2] = z + Math.sin(a + i * 1.7) * l * 0.45;
      const k = 0.6 + 0.6 * i / LINKS;
      v[i * 3] = vx * k + (Math.random() - 0.5) * 0.8; v[i * 3 + 1] = vy * k + (Math.random() - 0.5) * 0.6; v[i * 3 + 2] = vz * k + (Math.random() - 0.5) * 0.8;
    }
    const rope = { p, v, o: new Float32Array(LINKS * 3), f: new Float32Array(LINKS), l, r: 0.0165 + Math.random() * 0.003, long, seed: Math.random() * 6, hold, still: 0, t: 0, asleep: false };
    this.list.push(rope);
    return rope;
  }

  /** `env` as a Doll's: `g`, `floor`, `side`. */
  step(dt, env) {
    for (const c of this.list) {
      if (c.asleep && !c.hold) continue;
      const { p, v, o, f } = c, n = Math.min(3, Math.max(1, Math.ceil(dt * 60 - 0.01))), h = Math.min(dt, 0.05) / n;
      let held = c.hold ? c.hold(_p) : false;
      if (c.hold && held === false) c.hold = null;
      if (c.asleep && Math.hypot(p[0] - _p.x, p[1] - _p.y, p[2] - _p.z) < 0.004) continue;
      c.t += dt;
      for (let i = 0; i < LINKS; i++) f[i] = env.floor(p[i * 3], p[i * 3 + 1], p[i * 3 + 2]) + c.r * 0.85;
      let fast = 0;
      for (let s = 0; s < n; s++) {
        for (let i = 0; i < LINKS * 3; i++) { v[i] = (v[i] + env.g[i % 3] * h) * 0.995; o[i] = p[i]; p[i] += v[i] * h; }
        for (let t = 0; t < 4; t++) {
          if (c.hold) { p[0] = _p.x; p[1] = _p.y; p[2] = _p.z; }
          for (const gap of [1, 2]) {
            for (let i = 0; i + gap < LINKS; i++) {
              const a = i * 3, b = a + gap * 3, dx = p[b] - p[a], dy = p[b + 1] - p[a + 1], dz = p[b + 2] - p[a + 2], d = Math.sqrt(dx * dx + dy * dy + dz * dz) || 1e-6;
              // It does not stretch, and it does not kink.
              const want = gap === 1 ? c.l : Math.max(d, c.l * 1.25);
              const k = (d - want) / d * 0.5;
              p[a] += dx * k; p[a + 1] += dy * k; p[a + 2] += dz * k; p[b] -= dx * k; p[b + 1] -= dy * k; p[b + 2] -= dz * k;
            }
          }
          for (let i = 0; i < LINKS; i++) { if (p[i * 3 + 1] < f[i]) p[i * 3 + 1] = f[i]; if (env.side) env.side(p, i * 3, c.r, o); }
        }
        for (let i = 0; i < LINKS; i++) {
          const k = i * 3, down = p[k + 1] <= f[i] + 0.003, keep = down ? Math.exp(-16 * h) : 1;
          v[k] = (p[k] - o[k]) / h * keep; v[k + 1] = (p[k + 1] - o[k + 1]) / h * (down ? 0.2 : 1); v[k + 2] = (p[k + 2] - o[k + 2]) / h * keep;
          fast = Math.max(fast, Math.abs(v[k]) + Math.abs(v[k + 1]) + Math.abs(v[k + 2]));
        }
      }
      c.still = fast < 0.12 ? c.still + dt : 0;
      c.asleep = c.still > 0.4 || c.t > 14;
    }
  }

  draw() {
    const d = this.data;
    let n = 0;
    for (const c of this.list) {
      let k = n++ * (LINKS + 1) * 4;
      for (let i = 0; i < LINKS; i++, k += 4) { d[k] = c.p[i * 3]; d[k + 1] = c.p[i * 3 + 1]; d[k + 2] = c.p[i * 3 + 2]; }
      d[k] = c.r; d[k + 1] = c.seed; d[k + 2] = c.long;
    }
    this.mesh.geometry.instanceCount = n;
    this.mesh.visible = n > 0;
    // Nothing goes up to the card while they all lie still.
    const live = this.list.some((c) => !c.asleep) || n !== this.was;
    this.was = n;
    if (n && live) this.chain.needsUpdate = true;
  }

  clear() { this.list.length = 0; this.draw(); }

  dispose() { this.scene.remove(this.mesh); this.mesh.geometry.dispose(); this.mesh.material.dispose(); this.chain.dispose(); }
}

/**
 * What has come out of men, thrown, landing and lying: lumps of it and lengths of gut.
 * `env`: a Doll's, and `slope(x, z)` which way what it lands on faces, `land(x, y, z, vx, vz)` told of each that does.
 */
export class Spilled {
  constructor(scene, env, most = 260) {
    this.env = env;
    this.most = most;
    this.offal = new Offal(scene);
    this.ropes = new Ropes(scene);
    this.list = [];
  }

  /** `what` by name, 'gut' a length of it, thrown out from a point. */
  spill(x, y, z, dx, dz, what, speed = 5) {
    for (const name of what) {
      const vx = dx * speed * Math.random() + (Math.random() - 0.5) * speed, vy = 0.8 + Math.random() * speed * 0.6, vz = dz * speed * Math.random() + (Math.random() - 0.5) * speed;
      if (name === 'gut') { this.ropes.add(x, y, z, vx * 0.7, vy * 0.8, vz * 0.7, 0.35 + Math.random() * 0.5); continue; }
      if (this.list.length >= this.most) this.list.shift();
      this.list.push({
        name, x, y, z, vx, vy, vz,
        q: new THREE.Quaternion().setFromEuler(_e.set(Math.random() * 6, Math.random() * 6, 0)),
        sx: (Math.random() - 0.5) * 14, sy: (Math.random() - 0.5) * 14,
        s: 0.8 + Math.random() * 0.45, flat: null, still: false, k: 0, sq: 0, sv: 0,
      });
    }
  }

  update(dt, cam) {
    const env = this.env;
    let n = 0;
    for (const p of this.list) {
      if (!p.still) {
        if (!p.flat) {
          p.vx += env.g[0] * dt; p.vy += env.g[1] * dt; p.vz += env.g[2] * dt;
          p.y += p.vy * dt;
          p.q.multiply(_q.setFromEuler(_e.set(p.sx * dt, p.sy * dt, 0)));
        } else {
          // Down: it slaps flat, slides a hand's breadth and quivers.
          const slow = Math.exp(-9 * dt);
          p.vx *= slow; p.vz *= slow; p.k = Math.min(1, p.k + dt * 7);
          p.q.slerp(p.flat, p.k);
          p.sv += (-420 * p.sq - 11 * p.sv) * Math.min(dt, 0.03); p.sq += p.sv * Math.min(dt, 0.03);
          p.t = (p.t || 0) + dt;
          if (p.t > 0.9) { p.still = true; p.sq = 0; }
        }
        p.x += p.vx * dt; p.z += p.vz * dt;
        if (env.side) { _at[0] = p.x; _at[1] = p.y; _at[2] = p.z; if (env.side(_at, 0, 0.05, null)) { p.x = _at[0]; p.y = _at[1]; p.z = _at[2]; p.vx *= -0.1; p.vz *= -0.1; } }
        const g = env.floor(p.x, p.y, p.z);
        if (p.y < g - 60) continue;
        if (p.flat) p.y = g;
        else if (p.y <= g + 0.02) {
          p.y = g;
          p.sv = -Math.min(5, -p.vy * 0.9);
          p.flat = new THREE.Quaternion().setFromUnitVectors(UP, env.slope(p.x, p.z)).multiply(_q2.setFromAxisAngle(UP, Math.random() * 6.283));
          env.land(p.x, g, p.z, p.vx, p.vz);
        }
      }
      const q = Math.max(-0.4, Math.min(0.4, p.sq));
      this.offal.put(p.name, _m.compose(_p.set(p.x, p.y, p.z), p.q, _s.set(p.s * (1 - q * 0.6), p.s * (1 + q), p.s * (1 - q * 0.6))), cam ? Math.hypot(p.x - cam.x, p.y - cam.y, p.z - cam.z) : 1);
      this.list[n++] = p;
    }
    this.list.length = n;
    this.ropes.step(dt, env);
    this.ropes.draw();
  }

  clear() { this.list.length = 0; this.ropes.clear(); this.offal.begin(); this.offal.end(); }
  dispose() { this.offal.dispose(); this.ropes.dispose(); }
}
const _at = [0, 0, 0], _e = new THREE.Euler();

// ------------------------------------------------------------- blood on walls

const THROWN = 12;
/**
 * Blood thrown at whatever stood in its way: the sides of a bomber, her ribs, her guns and
 * seats, the front of a house. Each throw is a point, a way and a breadth, and the surface it
 * comes down on works out for itself where it is struck, so it lies on every shape there is
 * with nothing to fit. On anything upright it runs.
 * `paint(material)` for whatever it may land on; `frame` is what they ride in, or null for the world.
 */
export class Thrown {
  constructor() {
    const v = () => Array.from({ length: THROWN }, () => new THREE.Vector4());
    this.u = { uThrown: { value: 0 }, uThrownA: { value: v() }, uThrownB: { value: v() }, uThrownC: { value: v() }, uThrownIn: { value: new THREE.Matrix4() }, uThrownUp: { value: new THREE.Vector3(0, 1, 0) }, uDeep: { value: null }, uNow: NOW };
    this.next = 0;
    this.frame = null;
  }

  /** From `at`, along `way` (both in the frame), its spread `wide` (a tangent), carrying `far` metres. `cell` of the picture. */
  add(at, way, wide = 0.45, far = 2.5, cell = null) {
    const i = this.next, u = this.u;
    this.next = (i + 1) % THROWN;
    u.uDeep.value ||= atlas();
    u.uThrownA.value[i].set(at.x, at.y, at.z, cell ?? SPLATS[Math.floor(Math.random() * SPLATS.length)]);
    _n.copy(way).normalize();
    u.uThrownB.value[i].set(_n.x, _n.y, _n.z, wide);
    u.uThrownC.value[i].set(far, NOW.value, Math.random() * 6.283, Math.random() * 50);
    u.uThrown.value = Math.min(THROWN, Math.max(u.uThrown.value, i + 1));
  }

  clear() { this.u.uThrown.value = 0; this.next = 0; }

  /** Where the frame is this frame. */
  update() {
    if (!this.frame || !this.u.uThrown.value) return;
    this.u.uThrownIn.value.copy(this.frame.matrixWorld).invert();
    this.u.uThrownUp.value.set(0, 1, 0).transformDirection(this.u.uThrownIn.value);
  }

  paint(mat) {
    if (mat.userData.thrown) return mat;
    mat.userData.thrown = this;
    const was = mat.onBeforeCompile, key = mat.customProgramCacheKey;
    mat.onBeforeCompile = (s, r) => {
      was.call(mat, s, r);
      Object.assign(s.uniforms, this.u);
      s.fragmentShader = s.fragmentShader.replace('void main() {', `${THROWN_FRAG()}\nvoid main() {`)
        .replace('#include <normal_fragment_begin>', `if (uThrown > 0) thrownOn(diffuseColor.rgb);\n#include <normal_fragment_begin>`)
        .replace('#include <lights_fragment_end>', `#include <lights_fragment_end>
  // Wet, it takes the light.
  if (gThrown > 0.0) { vec3 e = normalize(vViewPosition); float rim = pow(1.0 - clamp(dot(normalize(normal), e), 0.0, 1.0), 4.0); reflectedLight.directDiffuse += reflectedLight.directDiffuse * gThrown * rim; }`);
    };
    mat.customProgramCacheKey = () => `${key.call(mat)}-thrown`;
    mat.needsUpdate = true;
    return mat;
  }
}
const THROWN_FRAG = () => `${NOISE}
uniform int uThrown; uniform vec4 uThrownA[${THROWN}], uThrownB[${THROWN}], uThrownC[${THROWN}];
uniform mat4 uThrownIn; uniform vec3 uThrownUp; uniform highp sampler2D uDeep; uniform float uNow;
float gThrown = 0.0; float gThrownPx;
float thrownHash(float n) { return fract(sin(n * 12.9898) * 43758.5453); }
float thrownAt(vec3 v, vec4 B, float cell, float roll) {
  float f = dot(v, B.xyz);
  if (f <= 0.02) return 0.0;
  vec3 s = normalize(cross(B.xyz, abs(B.y) < 0.9 ? vec3(0.0, 1.0, 0.0) : vec3(1.0, 0.0, 0.0))), t = cross(B.xyz, s), q = v - B.xyz * f;
  float R = 0.05 + B.w * f, c = cos(roll), d = sin(roll);
  vec2 at = vec2(dot(q, s), dot(q, t)) / R;
  at = vec2(at.x * c - at.y * d, at.x * d + at.y * c);
  if (max(abs(at.x), abs(at.y)) > 0.98) return 0.0;
  return textureLod(uDeep, (vec2(mod(cell, ${ACROSS}.0), floor(cell / ${ACROSS}.0)) + at * 0.5 + 0.5) / vec2(${ACROSS}.0, ${DOWN}.0), clamp(log2(gThrownPx * ${SIDE}.0 / (2.0 * R)), 0.0, 5.0)).r;
}
void thrownOn(inout vec3 colour) {
  // Where this is: worked back from the eye, so no material need hand it on.
  vec3 p = (uThrownIn * vec4(cameraPosition + (vec4(-vViewPosition, 0.0) * viewMatrix).xyz, 1.0)).xyz;
  vec3 n = normalize(cross(dFdx(p), dFdy(p)));
  gThrownPx = max(length(dFdx(p)), 1e-5);
  float steep = 1.0 - abs(dot(n, uThrownUp)), deep = 0.0, dry = 1.0;
  for (int i = 0; i < ${THROWN}; i++) {
    if (i >= uThrown) break;
    vec4 A = uThrownA[i], B = uThrownB[i], C = uThrownC[i];
    vec3 v = p - A.xyz;
    if (dot(v, v) > C.x * C.x) continue;
    float age = uNow - C.y, thin = 1.0 - smoothstep(0.55, 1.0, length(v) / C.x);
    if (age < 0.0) continue;
    // Not on what it only grazed.
    float full = smoothstep(0.04, 0.22, abs(dot(n, normalize(v))));
    float here = thrownAt(v, B, A.w, C.z);
    if (steep > 0.45) {
      // It runs: a thread down from here and there where it lies thick, longer as it goes.
      vec3 across = normalize(cross(uThrownUp, n) + vec3(1e-4));
      float lane = dot(p, across) * 42.0 + C.w, id = floor(lane), off = abs(fract(lane) - 0.5 + (bloodNoise(p * 23.0) - 0.5) * 0.35);
      float most = (0.06 + 0.42 * thrownHash(id) * thrownHash(id + 3.7)) * (1.0 - exp(-age / 3.5));
      if (thrownHash(id + 9.1) > 0.35 && off < 0.30) for (int k = 1; k <= 5; k++) {
        float up = most * float(k) / 5.0;
        here = max(here, smoothstep(0.30, 0.65, thrownAt(v + uThrownUp * up, B, A.w, C.z)) * (1.0 - smoothstep(0.10, 0.30 - 0.12 * float(k) / 5.0, off)) * 0.55);
      }
    }
    here *= thin * full;
    if (here > deep) { deep = here; dry = 1.0 - exp(-max(0.0, age - 6.0) / 150.0); }
  }
  float lies = smoothstep(0.07, 0.15, deep);
  if (lies <= 0.0) return;
  float thick = 1.0 - exp(-deep * 4.0);
  vec3 blood = mix(mix(vec3(0.112, 0.0036, 0.0030), vec3(0.034, 0.0010, 0.0010), thick), vec3(0.050, 0.0085, 0.0050), dry);
  colour = mix(colour, blood, lies * mix(0.80, 0.97, thick));
  gThrown = lies * (1.0 - dry);
}`;

// ------------------------------------------------------------- the mist

/** Fine blood hanging a moment in the air (and the dirt a round kicks up): soft cards lit as the ground is. */
export class Mist {
  constructor(scene, most = 420) {
    this.scene = scene;
    this.most = most;
    const g = new THREE.PlaneGeometry(1, 1);
    this.look = new THREE.InstancedBufferAttribute(new Float32Array(most * 4), 4).setUsage(THREE.DynamicDrawUsage);
    this.at = new THREE.InstancedBufferAttribute(new Float32Array(most * 4), 4).setUsage(THREE.DynamicDrawUsage);
    g.setAttribute('aLook', this.look);
    g.setAttribute('aAt', this.at);
    const mat = new THREE.MeshLambertMaterial({ transparent: true, depthWrite: false });
    mat.userData.painted = true;
    mat.onBeforeCompile = (s) => {
      s.vertexShader = `attribute vec4 aLook; attribute vec4 aAt; varying vec4 vLook; varying vec3 vPuff;\n${s.vertexShader}`
        .replace('#include <beginnormal_vertex>', 'vec3 objectNormal = vec3(0.0, 1.0, 0.0);')
        .replace('#include <begin_vertex>', 'vec3 transformed = aAt.xyz; vLook = aLook; vPuff = vec3(position.xy, floor(aLook.w) * 3.7);')
        .replace('#include <project_vertex>', `vec4 mvPosition = modelViewMatrix * vec4(transformed, 1.0);
  mvPosition.xy += position.xy * aAt.w;
  gl_Position = projectionMatrix * mvPosition;`);
      s.fragmentShader = `varying vec4 vLook; varying vec3 vPuff;\n${NOISE}\n${s.fragmentShader}`
        .replace('#include <map_fragment>', `
  float r = length(vPuff.xy) * 2.0;
  float body = (1.0 - smoothstep(0.15, 1.0, r)) * smoothstep(0.42, 1.02, bloodNoise(vec3(vPuff.xy * 6.0, vPuff.z)) * 0.65 + bloodNoise(vec3(vPuff.xy * 21.0, vPuff.z)) * 0.55);
  diffuseColor = vec4(vLook.rgb, fract(vLook.a) * body);
  if (diffuseColor.a < 0.004) discard;`);
    };
    mat.customProgramCacheKey = () => 'bloodmist';
    this.mesh = new THREE.InstancedMesh(g, mat, most);
    const one = new THREE.Matrix4();
    for (let i = 0; i < most; i++) this.mesh.setMatrixAt(i, one);
    this.mesh.frustumCulled = false;
    this.mesh.renderOrder = 3;
    this.mesh.count = 0;
    this.mesh.visible = false;
    this.list = [];
    scene.add(this.mesh);
  }

  puff(x, y, z, n, size, tint, dx = 0, dz = 0) {
    for (let k = 0; k < n; k++) {
      if (this.list.length >= this.most) this.list.shift();
      const along = Math.random() * 2.2;
      this.list.push({
        x: x + (Math.random() - 0.5) * 0.12, y: y + (Math.random() - 0.5) * 0.12, z: z + (Math.random() - 0.5) * 0.12,
        vx: dx * along + (Math.random() - 0.5) * 1.1, vy: Math.random() * 0.5, vz: dz * along + (Math.random() - 0.5) * 1.1,
        t: 0, life: 0.45 + Math.random() * 0.7, s: size * (0.6 + Math.random() * 0.8), tint, seed: Math.floor(Math.random() * 60),
      });
    }
  }

  update(dt) {
    const L = this.list;
    let n = 0;
    for (let i = 0; i < L.length; i++) {
      const p = L[i];
      p.t += dt;
      if (p.t > p.life) continue;
      const slow = Math.exp(-3.2 * dt);
      p.vx *= slow; p.vz *= slow; p.vy = p.vy * slow - 0.5 * dt;
      p.x += p.vx * dt; p.y += p.vy * dt; p.z += p.vz * dt;
      const k = p.t / p.life;
      this.at.setXYZW(n, p.x, p.y, p.z, p.s * (0.45 + 1.3 * Math.sqrt(k)));
      this.look.setXYZW(n, p.tint[0], p.tint[1], p.tint[2], p.seed + 0.62 * (1 - k) ** 1.6);
      L[n++] = p;
    }
    L.length = n;
    this.mesh.count = n;
    this.mesh.visible = n > 0;
    if (n) { sendUsed(this.at, n); sendUsed(this.look, n); }
  }

  dispose() { this.scene.remove(this.mesh); this.mesh.geometry.dispose(); this.mesh.material.dispose(); this.mesh.dispose(); }
}
