// Every ship dressed for the New Year, as navies do it: signal flags from her
// stem over her mastheads to her stern, and by night a row of lamps along the
// same line and round the edge of her deck. Where the lines run is measured off
// each ship's own model (build/newyear-rigs.mjs).
//
// None of it is on the ship as the battle knows her: it is drawn where she is,
// and no shell, shadow, damage picture or searchlight ever meets it. As she is
// hit it is shot away, and it is gone once she sinks, breaks or dives.
import * as THREE from '../../../vendor/three.module.js';
import { SHIP_CLASSES } from '../../../shared/ships.js';
import { RIGS } from './rigs.js';

// ---- the flags: the international code's own, painted once ----------------
const W = '#f4f1e8', R = '#c3182b', B = '#17418f', Y = '#f3c321', K = '#1c1c20';
const CELL = 64, COLS = 8;
const FLAGS = [
  // Letters.
  (c) => { half(c, W, B); }, (c) => { all(c, R); },
  (c) => { rows(c, [B, W, R, W, B]); }, (c) => { rows(c, [Y, B, B, Y]); }, (c) => { rows(c, [B, R]); },
  (c) => { all(c, W); poly(c, R, [32, 0, 64, 32, 32, 64, 0, 32]); }, (c) => { cols(c, [Y, B, Y, B, Y, B]); }, (c) => { half(c, W, R); },
  (c) => { all(c, Y); disc(c, K, 15); }, (c) => { rows(c, [B, W, B]); }, (c) => { half(c, Y, B); },
  (c) => { quarters(c, Y, K, K, Y); }, (c) => { all(c, B); saltire(c, W, 13); }, (c) => { check(c, B, W); },
  (c) => { all(c, R); poly(c, Y, [0, 0, 64, 64, 0, 64]); }, (c) => { all(c, B); c.fillStyle = W; c.fillRect(19, 19, 26, 26); },
  (c) => { all(c, R); cross(c, Y, 14); }, (c) => { all(c, W); c.fillStyle = B; c.fillRect(11, 11, 42, 42); },
  (c) => { cols(c, [R, W, B]); }, (c) => { quarters(c, R, W, W, R); }, (c) => { all(c, W); saltire(c, R, 12); },
  (c) => { all(c, B); c.fillStyle = W; c.fillRect(10, 10, 44, 44); c.fillStyle = R; c.fillRect(21, 21, 22, 22); },
  (c) => { all(c, W); cross(c, B, 14); }, (c) => { bend(c, Y, R); },
  (c) => { all(c, Y); poly(c, K, [0, 0, 32, 32, 0, 64]); poly(c, R, [64, 0, 32, 32, 64, 64]); poly(c, B, [0, 64, 32, 32, 64, 64]); },
  // Pendants, tapered as they are.
  (c) => { all(c, W); disc(c, R, 13, 24); taper(c); }, (c) => { all(c, B); disc(c, W, 13, 24); taper(c); }, (c) => { cols(c, [R, W, B]); taper(c); },
  (c) => { all(c, R); cross(c, W, 12, 24); taper(c); }, (c) => { half(c, Y, B); taper(c); }, (c) => { rows(c, [K, W]); taper(c); }, (c) => { half(c, Y, R); taper(c); },
];
function all(c, a) { c.fillStyle = a; c.fillRect(0, 0, 64, 64); }
function half(c, a, b) { all(c, a); c.fillStyle = b; c.fillRect(32, 0, 32, 64); }
function rows(c, l) { l.forEach((a, i) => { c.fillStyle = a; c.fillRect(0, 64 * i / l.length, 64, 64 / l.length + 0.5); }); }
function cols(c, l) { l.forEach((a, i) => { c.fillStyle = a; c.fillRect(64 * i / l.length, 0, 64 / l.length + 0.5, 64); }); }
function poly(c, a, p) { c.fillStyle = a; c.beginPath(); c.moveTo(p[0], p[1]); for (let i = 2; i < p.length; i += 2) c.lineTo(p[i], p[i + 1]); c.fill(); }
function disc(c, a, r, x = 32) { c.fillStyle = a; c.beginPath(); c.arc(x, 32, r, 0, 7); c.fill(); }
function cross(c, a, w, x = 32) { c.fillStyle = a; c.fillRect(x - w / 2, 0, w, 64); c.fillRect(0, 32 - w / 2, 64, w); }
function saltire(c, a, w) { c.strokeStyle = a; c.lineWidth = w; c.beginPath(); c.moveTo(-4, -4); c.lineTo(68, 68); c.moveTo(68, -4); c.lineTo(-4, 68); c.stroke(); }
function quarters(c, a, b, d, e) { [a, b, d, e].forEach((q, i) => { c.fillStyle = q; c.fillRect(32 * (i % 2), 32 * (i >> 1), 32, 32); }); }
function check(c, a, b) { for (let i = 0; i < 16; i++) { c.fillStyle = ((i % 4) + (i >> 2)) % 2 ? b : a; c.fillRect(16 * (i % 4), 16 * (i >> 2), 16, 16); } }
function bend(c, a, b) { all(c, a); c.strokeStyle = b; c.lineWidth = 9; c.beginPath(); for (let i = -64; i < 128; i += 25) { c.moveTo(i - 4, 68); c.lineTo(i + 68, -4); } c.stroke(); }
function taper(c) { c.globalCompositeOperation = 'destination-in'; poly(c, '#000', [0, 0, 64, 17, 64, 47, 0, 64]); c.globalCompositeOperation = 'source-over'; }

let sheet = null;
function flagSheet() {
  if (sheet || typeof document === 'undefined') return sheet;
  const cv = document.createElement('canvas'), rowsN = Math.ceil(FLAGS.length / COLS);
  cv.width = CELL * COLS; cv.height = CELL * rowsN;
  const c = cv.getContext('2d');
  FLAGS.forEach((paint, i) => {
    c.save(); c.beginPath(); c.translate((i % COLS) * CELL, ((i / COLS) | 0) * CELL); c.rect(0, 0, CELL, CELL); c.clip();
    paint(c); c.restore();
  });
  sheet = new THREE.CanvasTexture(cv);
  sheet.colorSpace = THREE.SRGBColorSpace; sheet.anisotropy = 4; sheet.flipY = false;
  return sheet;
}

// ---- where it all hangs ---------------------------------------------------
/** Along a ship's line, `step` metres at a time, sagging a little between her mastheads. */
function along(line, step) {
  const out = [];
  for (let i = 1; i < line.length; i++) {
    const a = line[i - 1], b = line[i], d = Math.hypot(b[0] - a[0], b[1] - a[1], b[2] - a[2]);
    if (d < step * 2) continue;
    const n = Math.max(2, Math.round(d / step)), sag = Math.min(1.6, d * 0.012);
    for (let k = i === 1 ? 0 : 1; k <= n; k++) {
      const t = k / n;
      out.push([a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t + 0.5 - 4 * sag * t * (1 - t), a[2] + (b[2] - a[2]) * t, k === 0 || (i === 1 && k === 0) ? 0 : 1]);
    }
  }
  return out;
}

/** Her line as it is rigged: a carrier's stays on her island's side, clear of the aeroplanes. */
function rigged(id) {
  const rig = RIGS[id], cls = SHIP_CLASSES[id];
  if (!rig || !cls) return null;
  let line = rig.line;
  if (cls.type === 'CV') {
    const p = line.reduce((a, b) => (b[1] > a[1] ? b : a)), L = cls.hull.length;
    const near = rig.edge.reduce((a, e) => (Math.abs(e[2] - p[2]) < Math.abs(a[2] - p[2]) ? e : a), rig.edge[0]);
    if (!near || Math.abs(p[0]) < near[0] * 0.35 || p[1] < near[1] + 10) line = null;
    else {
      const x = Math.sign(p[0]) * near[0];
      line = [[x, near[1] + 1.2, p[2] - L * 0.2], p, [x, near[1] + 1.2, p[2] + L * 0.2]];
    }
  }
  return { line, edge: rig.edge, L: cls.hull.length };
}

const FLAG_VERT = /* glsl */`
attribute vec3 at, run; attribute vec2 which;
uniform vec3 uFly; uniform float uTime, uSize, uLife, uFogD;
varying vec2 vUv; varying float vShade, vFog;
void main() {
  if (which.y > uLife) { gl_Position = vec4(0.0, 0.0, 2.0, 1.0); return; }
  float down = position.y, ph = which.y * 40.0 + at.z * 0.35;
  float w = sin(uTime * 5.2 + ph - down * 4.2) * 0.17 + sin(uTime * 8.7 + ph * 1.7 - down * 6.0 + position.x * 2.0) * 0.06;
  vec3 fly = normalize(uFly + vec3(0.0, 0.10 * sin(uTime * 1.7 + ph), 0.0));
  vec3 n = normalize(cross(run, fly));
  vec3 p = at + run * (position.x * uSize) + (fly * down + n * w * down) * uSize;
  float c = cos(uTime * 5.2 + ph - down * 4.2) * 0.17 * 4.2 * down;
  vShade = 0.86 + 0.26 * clamp(c, -1.0, 1.0);
  // Laid with her hoist to the line.
  vec2 cell = vec2(mod(which.x, ${COLS}.0), floor(which.x / ${COLS}.0));
  vUv = (cell + vec2(clamp(down, 0.02, 0.98), clamp(position.x + 0.5, 0.02, 0.98))) / vec2(${COLS}.0, ${Math.ceil(32 / COLS)}.0);
  vec4 mv = modelViewMatrix * vec4(p, 1.0);
  vFog = 1.0 - exp(-uFogD * uFogD * dot(mv.xyz, mv.xyz));
  gl_Position = projectionMatrix * mv;
}`;
const FLAG_FRAG = /* glsl */`
uniform sampler2D uSheet; uniform vec3 uLight, uFog;
varying vec2 vUv; varying float vShade, vFog;
void main() {
  vec4 t = texture2D(uSheet, vUv);
  if (t.a < 0.5) discard;
  gl_FragColor = vec4(mix(t.rgb / max(t.a, 0.01) * uLight * vShade, uFog, vFog), 1.0);
  #include <tonemapping_fragment>
  #include <colorspace_fragment>
}`;
const LAMP_VERT = /* glsl */`
attribute vec2 rnd; uniform float uTime, uLife, uPxM, uBig; varying float vK; varying float vR;
void main() {
  vec4 mv = modelViewMatrix * vec4(position, 1.0); float d = -mv.z;
  if (rnd.y > uLife || d < 1.0) { gl_Position = vec4(0.0, 0.0, 2.0, 1.0); gl_PointSize = 0.0; return; }
  float px = uPxM * uBig / d; vR = rnd.x;
  gl_PointSize = clamp(px, 1.6, 15.0);
  // Smaller than a pixel it is fainter instead.
  vK = min(1.0, 0.25 + px / 1.6 * 0.75) * (0.88 + 0.12 * sin(uTime * 3.0 + rnd.x * 50.0)) * exp(-d / 9000.0);
  gl_Position = projectionMatrix * mv; gl_Position.z -= 0.0002 * gl_Position.w;
}`;
const LAMP_FRAG = /* glsl */`
uniform float uGain; varying float vK; varying float vR;
void main() {
  float r = length(gl_PointCoord * 2.0 - 1.0); if (r > 1.0) discard;
  float a = (exp(-r * r * 9.0) + 0.16 * (1.0 - r)) * vK;
  vec3 c = mix(vec3(1.0, 0.72, 0.36), vec3(1.0, 0.86, 0.62), vR);
  gl_FragColor = vec4(c * uGain * a + vec3(exp(-r * r * 26.0)) * vK * uGain * 0.4, 1.0);
  #include <tonemapping_fragment>
  #include <colorspace_fragment>
}`;

const SHAPES = new Map();
function shapesOf(id) {
  if (SHAPES.has(id)) return SHAPES.get(id);
  const rig = rigged(id);
  let out = null;
  if (rig) {
    const size = Math.max(1.0, Math.min(2.3, rig.L / 105)), step = size * 1.28;
    const sphere = new THREE.Sphere(new THREE.Vector3(0, 15, 0), rig.L * 0.62);
    out = { size, flags: null, rope: null, lamps: null };
    const lamp = [];
    if (rig.line) {
      const p = along(rig.line, step), at = [], run = [], which = [], rope = [];
      for (let i = 1; i < p.length; i++) {
        const a = p[i - 1], b = p[i];
        if (!b[3]) continue;
        rope.push(a[0], a[1], a[2], b[0], b[1], b[2]);
        const d = Math.hypot(b[0] - a[0], b[1] - a[1], b[2] - a[2]);
        at.push((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, (a[2] + b[2]) / 2);
        run.push((b[0] - a[0]) / d, (b[1] - a[1]) / d, (b[2] - a[2]) / d);
        // Two flags and a pendant, as they are bent on; never one of its kind next to itself.
        const k = at.length / 3;
        which.push(k % 3 === 2 ? 25 + (k * 5) % 7 : (k * 11) % 25, ((k * 0.61803) % 1) * 0.98 + 0.01);
        lamp.push(a[0], a[1] + 0.12, a[2]);
      }
      if (at.length) {
        const g = new THREE.InstancedBufferGeometry(), pos = [], idx = [], N = 5;
        for (let j = 0; j <= N; j++) for (const x of [-0.5, 0.5]) pos.push(x, j / N * 1.12, 0);
        for (let j = 0; j < N; j++) { const q = j * 2; idx.push(q, q + 1, q + 2, q + 1, q + 3, q + 2); }
        g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setIndex(idx);
        g.setAttribute('at', new THREE.InstancedBufferAttribute(new Float32Array(at), 3));
        g.setAttribute('run', new THREE.InstancedBufferAttribute(new Float32Array(run), 3));
        g.setAttribute('which', new THREE.InstancedBufferAttribute(new Float32Array(which), 2));
        g.instanceCount = at.length / 3; g.boundingSphere = sphere; out.flags = g;
        const r = new THREE.BufferGeometry(); r.setAttribute('position', new THREE.Float32BufferAttribute(rope, 3)); r.boundingSphere = sphere; out.rope = r;
      }
    }
    // Round her deck, both sides, a lamp every few metres.
    const gap = Math.max(2.4, rig.L / 80);
    for (const s of [-1, 1]) {
      let left = 0;
      for (let i = 1; i < rig.edge.length; i++) {
        const a = rig.edge[i - 1], b = rig.edge[i], d = Math.hypot(b[0] - a[0], b[1] - a[1], b[2] - a[2]);
        if (b[2] - a[2] > rig.L * 0.12) { left = 0; continue; }
        for (; left < d; left += gap) { const t = left / d; lamp.push(s * (a[0] + (b[0] - a[0]) * t + 0.12), a[1] + (b[1] - a[1]) * t + 0.5, a[2] + (b[2] - a[2]) * t); }
        left -= d;
      }
    }
    if (lamp.length) {
      const g = new THREE.BufferGeometry(), rnd = [];
      for (let i = 0; i < lamp.length / 3; i++) rnd.push((i * 0.381966) % 1, ((i * 0.61803) % 1) * 0.98 + 0.01);
      g.setAttribute('position', new THREE.Float32BufferAttribute(lamp, 3)); g.setAttribute('rnd', new THREE.Float32BufferAttribute(rnd, 2));
      g.boundingSphere = sphere; out.lamps = g;
    }
  }
  SHAPES.set(id, out);
  return out;
}

/** What the flags are lit by at each hour, and how bright the lamps look. */
const LIGHT = { day: [0xffffff, 1.05, 0], dawn: [0xffd9b8, 0.62, 0.8], dusk: [0xffcfa8, 0.6, 0.9], night: [0xffd3a0, 0.34, 1.5] };
const M4 = new THREE.Matrix4();
const FLY = new THREE.Vector3();

export class Dressing {
  constructor(scene, { time = 'night', power = 1 } = {}) {
    this.scene = scene; this.live = new Map(); this.time = 0; this.power = power;
    const L = LIGHT[time] || LIGHT.night;
    this.day = L[2] === 0; this.gain = L[2];
    this.light = new THREE.Color(L[0]).multiplyScalar(L[1]);
    this.rope = new THREE.LineBasicMaterial({ color: this.day ? 0x3a3630 : 0x17140f });
    this.far = power < 0.4 ? 700 : power < 0.8 ? 1500 : 2600;
    this.pxM = { value: 600 };
  }

  make(id) {
    const sh = shapesOf(id);
    if (!sh) return null;
    const g = new THREE.Group(); g.matrixAutoUpdate = false; g.name = 'newyear';
    const u = { uTime: { value: 0 }, uLife: { value: 1 } };
    const one = { g, u, fly: new THREE.Vector3(0, -1, 0), far: [] };
    if (sh.flags && flagSheet()) {
      const m = new THREE.Mesh(sh.flags, new THREE.ShaderMaterial({
        vertexShader: FLAG_VERT, fragmentShader: FLAG_FRAG, side: THREE.DoubleSide, fog: false,
        uniforms: { ...u, uFly: { value: one.fly }, uSize: { value: sh.size }, uSheet: { value: flagSheet() }, uLight: { value: this.light },
          uFog: { value: this.scene.fog?.color || new THREE.Color(0) }, uFogD: { value: this.scene.fog?.density || 0 } },
      }));
      one.far.push([m, this.far]); g.add(m);
      const r = new THREE.LineSegments(sh.rope, this.rope); one.far.push([r, 650]); g.add(r); one.rope = r;
    }
    if (sh.lamps && !this.day) {
      const m = new THREE.Points(sh.lamps, new THREE.ShaderMaterial({
        vertexShader: LAMP_VERT, fragmentShader: LAMP_FRAG, transparent: true, depthWrite: false, fog: false, blending: THREE.AdditiveBlending,
        uniforms: { ...u, uPxM: this.pxM, uBig: { value: 0.95 }, uGain: { value: this.gain } },
      }));
      one.far.push([m, 8000]); g.add(m);
    }
    this.scene.add(g);
    return one;
  }

  /**
   * `ships`: [{ key, id, group, life, own }]. `life` 1 as she was dressed, 0 with nothing left up.
   * `half` is half the picture's height in pixels.
   */
  update(dt, camera, ships, wind, half) {
    this.time += dt;
    this.pxM.value = half * camera.projectionMatrix.elements[5];
    const e = camera.position;
    for (const d of this.live.values()) d.seen = false;
    for (const s of ships) {
      let d = this.live.get(s.key);
      if (!d || d.id !== s.id) { if (d) this.drop(s.key); d = this.make(s.id); if (!d) continue; d.id = s.id; this.live.set(s.key, d); }
      d.seen = true;
      s.group.updateWorldMatrix(true, false);
      const m = s.group.matrixWorld, dist = Math.hypot(m.elements[12] - e.x, m.elements[13] - e.y, m.elements[14] - e.z);
      const L = SHIP_CLASSES[s.id].hull.length;
      // From aboard her, or down her own sights, there is nothing hung in the way.
      const show = s.life > 0.02 && !(s.own && (dist < L * 0.62 || camera.fov < 34));
      d.g.visible = show;
      if (!show) continue;
      d.g.matrix.copy(m); d.g.matrixWorldNeedsUpdate = true;
      d.u.uTime.value = this.time; d.u.uLife.value = s.life;
      if (d.rope) d.rope.visible = s.life > 0.4;
      for (const [o, far] of d.far) if (o !== d.rope) o.visible = dist < far; else o.visible = s.life > 0.4 && dist < far;
      // Down wind of the wind and of her own way, and hanging by their weight.
      M4.copy(m).invert();
      FLY.set(wind.x, 0, wind.z).transformDirection(M4).multiplyScalar(Math.min(1.1, Math.hypot(wind.x, wind.z) * 0.13));
      d.fly.set(FLY.x, -0.8, FLY.z * 0.35 - 0.12).normalize();
    }
    for (const [k, d] of this.live) if (!d.seen) this.drop(k);
  }

  hide() { for (const d of this.live.values()) d.g.visible = false; }

  drop(key) {
    const d = this.live.get(key); if (!d) return;
    this.scene.remove(d.g);
    for (const o of d.g.children) if (o.material !== this.rope) o.material.dispose();
    this.live.delete(key);
  }

  dispose() { for (const k of [...this.live.keys()]) this.drop(k); this.rope.dispose(); }
}
/** For the checks. */
export const dressed = (id) => shapesOf(id);
