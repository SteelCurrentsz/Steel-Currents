// The New Year's fireworks: over the sea in a battle and behind the title.
//
// Every star of a shell is worked out on the card from when it was let go: the
// climb, the burst, the air stopping it and its fall, and the tail it leaves
// behind it, so a shell costs one small draw and nothing a frame here. They go
// up miles out and burst well over the horizon, clear of the ships.
import * as THREE from '../../../vendor/three.module.js';
import { audio } from '../audio.js';

const LAG = 5;            // lengths of a star's tail
const VERT = /* glsl */`
attribute vec3 way;       // which way this star is thrown
attribute vec4 rnd;
uniform vec3 uFrom, uAt, uRight, uUp;
uniform vec4 uBurst;      // how broad, how fast the air stops it, how heavy, how long it burns
uniform vec3 uTail;       // its tail in seconds, how much it glitters, how it is spread (0 a ball, 1 flat to the eye)
uniform float uT, uRise, uShare;
uniform vec2 uPx;         // half the picture, in pixels
uniform vec3 uHot, uCol, uCol2;
varying vec3 vCol;
varying float vA, vAcross, vAlong;
vec3 climb(float s) {
  float u = clamp(s / uRise, 0.0, 1.0), k = 1.0 - (1.0 - u) * (1.0 - u);
  return mix(uFrom, uAt, k) + uRight * sin(s * 9.0 + rnd.y * 0.6) * 1.5;
}
vec3 star(float s) {
  float k = uBurst.y, e = 1.0 - exp(-k * max(s, 0.0));
  vec3 w = mix(way, uRight * way.x + uUp * way.y, uTail.z);
  vec3 p = uAt + w * uBurst.x * e * (0.93 + 0.07 * rnd.w);
  p.y -= uBurst.z * (max(s, 0.0) / k - e / (k * k));
  return p;
}
void main() {
  float t = uT - uRise, along = position.x, life = uBurst.w * (0.82 + 0.18 * rnd.z);
  vec3 a, b; float glow, wide = 1.0;
  if (rnd.x > uShare) { gl_Position = vec4(0.0, 0.0, 2.0, 1.0); vA = 0.0; return; }
  if (t < 0.0) {
    // Going up: the stars are the sparks she leaves behind her.
    float lag = rnd.y * rnd.y * 0.75, s = uT - lag;
    if (s < 0.0 || rnd.w > 0.6) { gl_Position = vec4(0.0, 0.0, 2.0, 1.0); vA = 0.0; return; }
    vec3 fall = vec3(rnd.z - 0.5, -0.8, rnd.w - 0.3) * lag * 9.0;
    a = climb(s - 0.05 * (1.0 - along)) + fall; b = climb(s - 0.05 * (1.0 - along) + 0.02) + fall;
    glow = (1.0 - lag / 0.75) * 0.5 * smoothstep(0.0, 0.25, uT);
    vCol = mix(vec3(1.0, 0.62, 0.25), vec3(1.0, 0.86, 0.6), rnd.z); wide = 0.7;
  } else {
    float s = t - uTail.x * (1.0 - along) * min(1.0, t * 2.5);
    a = star(s); b = star(s + 0.03);
    float u = t / life;
    if (u >= 1.0) { gl_Position = vec4(0.0, 0.0, 2.0, 1.0); vA = 0.0; return; }
    glow = pow(1.0 - u, mix(0.6, 0.3, uTail.z)) * smoothstep(0.0, 0.03, t);
    // Late on a glittering star winks.
    float wink = step(0.45, fract(sin(floor(uT * 17.0 + rnd.x * 60.0) * 12.9898 + rnd.y * 78.2) * 43758.5));
    glow *= mix(1.0, wink * 1.7, uTail.y * smoothstep(0.3, 0.6, u));
    vec3 c = mix(uCol, uCol2, step(0.66, rnd.y));
    vCol = mix(uHot, c, smoothstep(0.0, 0.16, u));
  }
  vec4 pa = projectionMatrix * viewMatrix * vec4(a, 1.0), pb = projectionMatrix * viewMatrix * vec4(b, 1.0);
  vec2 d = (pb.xy / max(pb.w, 1.0) - pa.xy / max(pa.w, 1.0)) * uPx;
  d = dot(d, d) > 1e-8 ? normalize(d) : vec2(0.0, 1.0);
  float px = max(1.35, uBurst.x * 0.015 * wide * (1.0 + 0.6 * uTail.z) * projectionMatrix[1][1] * uPx.y / max(pa.w, 1.0)) * (0.45 + 0.55 * along);
  // Hanging still it is a spark as long as it is broad, not a tail of no length.
  pa.xy += (vec2(-d.y, d.x) * position.y * px + d * (along - 0.5) * 2.4 * px) / uPx * pa.w;
  if (pa.w < 5.0) { gl_Position = vec4(0.0, 0.0, 2.0, 1.0); vA = 0.0; return; }
  gl_Position = pa;
  vA = glow; vAcross = position.y; vAlong = along;
}`;
const FRAG = /* glsl */`
uniform float uGain, uDay;
varying vec3 vCol;
varying float vA, vAcross, vAlong;
void main() {
  float a = vA * (1.0 - vAcross * vAcross) * mix(0.2, 1.0, vAlong * vAlong);
  if (a < 0.004) discard;
  vec3 c = mix(vCol, vec3(1.0), smoothstep(0.9, 1.0, vAlong) * 0.22 * (1.0 - uDay));
  // Not put through the film's tone curve, which turns a red star pink: only
  // the finishing chain, drawn in a wide range, does that to it later.
#ifdef TONE_MAPPING
  gl_FragColor = vec4(min(c * uGain * 1.1, vec3(1.0)), a);
#else
  gl_FragColor = vec4(c * uGain * 1.5, a);
#endif
  #include <colorspace_fragment>
  gl_FragColor = vec4(gl_FragColor.rgb * a, a * uDay);
}`;
const GLOW_VERT = /* glsl */`
attribute vec4 at; attribute vec3 tint; varying vec2 vQ; varying vec3 vT;
void main() { vQ = position.xy * 2.0; vT = tint; vec4 m = viewMatrix * vec4(at.xyz, 1.0); m.xy += position.xy * at.w * 2.0; gl_Position = projectionMatrix * m; }`;
const GLOW_FRAG = /* glsl */`
varying vec2 vQ; varying vec3 vT;
void main() { float r = dot(vQ, vQ); if (r >= 1.0) discard; float e = 1.0 - r; gl_FragColor = vec4(vT * (exp(-r * 7.0) * 0.5 + 0.10) * e * e, 1.0);
  #include <tonemapping_fragment>
  #include <colorspace_fragment>
}`;

const COL = {
  gold: 0xffa626, champagne: 0xffd27a, red: 0xff2418, green: 0x22ff5c, blue: 0x3470ff, violet: 0xa845ff, silver: 0xe0eaff, rose: 0xff5595, aqua: 0x2fdcff,
};
const PAIRS = [['red', 'gold'], ['blue', 'silver'], ['green', 'gold'], ['violet', 'rose'], ['gold', 'champagne'], ['aqua', 'silver'], ['red', 'silver'], ['blue', 'gold']];
// How broad (of the shell's size), drag, weight, burning time, tail, glitter, flat.
const KINDS = {
  peony:  [1.0, 1.7, 11, 2.3, 0.22, 0.15, 0, 'ball'],
  chrys:  [1.12, 1.35, 12, 3.0, 0.75, 0.5, 0, 'ball'],
  willow: [1.05, 1.0, 21, 5.0, 1.5, 0.85, 0, 'ball'],
  palm:   [1.1, 1.25, 16, 3.2, 1.0, 0.2, 0, 'palm'],
  ring:   [1.0, 1.7, 9, 2.4, 0.2, 0.1, 0, 'ring'],
  year:   [1.0, 2.6, 2.2, 5.4, 0.05, 0.12, 1, 'year'],
};
const NAMES = ['peony', 'peony', 'chrys', 'chrys', 'willow', 'palm', 'ring'];

/** The strokes of 2027, each figure one wide and two high. */
function figures(text) {
  const arc = (cx, cy, rx, ry, a0, a1, n = 14) => Array.from({ length: n + 1 }, (_, i) => { const a = a0 + (a1 - a0) * i / n; return [cx + Math.cos(a) * rx, cy + Math.sin(a) * ry]; });
  const P = Math.PI;
  const F = {
    2: [...arc(0, 0.5, 0.5, 0.5, P * 0.95, -P * 0.22), [-0.5, -1], [0.52, -1]],
    0: arc(0, 0, 0.52, 1, 0, P * 2, 26),
    7: [[-0.5, 1], [0.52, 1], [-0.14, -1]],
  };
  const out = [];
  let x = -(text.length - 1) * 0.72;
  for (const ch of text) { out.push(F[ch].map(([a, b]) => [a + x, b])); x += 1.44; }
  return out;
}

function shape(kind, n) {
  const way = [], rnd = [];
  if (kind === 'year') {
    const lines = figures('2027'), legs = [];
    let all = 0;
    for (const l of lines) for (let i = 1; i < l.length; i++) { const d = Math.hypot(l[i][0] - l[i - 1][0], l[i][1] - l[i - 1][1]); legs.push([l[i - 1], l[i], d, all]); all += d; }
    n = Math.max(n * 2, 170);
    for (let i = 0; i < n; i++) {
      const s = all * (i + 0.5) / n, g = legs.find((q) => s <= q[3] + q[2]) || legs[legs.length - 1], k = (s - g[3]) / g[2];
      way.push((g[0][0] + (g[1][0] - g[0][0]) * k) * 0.62, (g[0][1] + (g[1][1] - g[0][1]) * k) * 0.62, 0);
    }
  } else if (kind === 'ring') {
    const tilt = new THREE.Euler(0.9, 0.3, 0.4);
    const v = new THREE.Vector3();
    for (let i = 0; i < n; i++) {
      const a = Math.PI * 2 * i / (n * 0.62);
      if (i < n * 0.62) v.set(Math.cos(a), 0, Math.sin(a)); else v.randomDirection().multiplyScalar(0.36);
      v.applyEuler(tilt); way.push(v.x, v.y, v.z);
    }
  } else if (kind === 'palm') {
    const v = new THREE.Vector3(), arms = 13;
    for (let i = 0; i < n; i++) {
      const j = i % arms, y = 1 - 1.5 * (j + 0.5) / arms, r = Math.sqrt(1 - y * y), a = j * 2.39996;
      v.set(Math.cos(a) * r, y, Math.sin(a) * r).multiplyScalar(1 - 0.24 * Math.random());
      way.push(v.x + (Math.random() - 0.5) * 0.05, v.y + (Math.random() - 0.5) * 0.05, v.z + (Math.random() - 0.5) * 0.05);
    }
  } else {
    // Evenly round a ball, with a smaller one of the other colour inside it.
    for (let i = 0; i < n; i++) {
      const y = 1 - 2 * (i + 0.5) / n, r = Math.sqrt(1 - y * y), a = i * 2.39996 + Math.random() * 0.12, k = 0.94 + Math.random() * 0.06;
      way.push(Math.cos(a) * r * k, y * k, Math.sin(a) * r * k);
    }
  }
  n = way.length / 3;
  for (let i = 0; i < n; i++) rnd.push(Math.random(), Math.random(), Math.random(), Math.random());
  const pos = [], idx = [];
  for (let i = 0; i <= LAG; i++) for (const y of [-1, 1]) pos.push(i / LAG, y, 0);
  for (let i = 0; i < LAG; i++) { const q = i * 2; idx.push(q, q + 2, q + 1, q + 1, q + 2, q + 3); }
  const g = new THREE.InstancedBufferGeometry();
  g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3));
  g.setIndex(idx);
  g.setAttribute('way', new THREE.InstancedBufferAttribute(new Float32Array(way), 3));
  g.setAttribute('rnd', new THREE.InstancedBufferAttribute(new Float32Array(rnd), 4));
  g.instanceCount = n;
  return g;
}

const pick = (a) => a[(Math.random() * a.length) | 0];
const UP = new THREE.Vector3(0, 1, 0);

export class Fireworks {
  /**
   * @param effects whose lamps one is borrowed from, for the light on the ships
   * @param power  0 to 1: how much the device can draw
   * @param day    0 at night, 1 at noon
   */
  constructor(scene, { effects = null, power = 1, day = 0, dim = 1, loud = 1 } = {}) {
    this.scene = scene; this.effects = effects; this.day = day; this.dim = dim; this.loud = loud;
    this.most = power < 0.4 ? 3 : power < 0.8 ? 6 : 10;
    const n = power < 0.4 ? 60 : power < 0.8 ? 100 : 150;
    this.geo = {};
    for (const k of ['ball', 'palm', 'ring', 'year']) this.geo[k] = shape(k, n);
    this.shells = []; this.queue = []; this.time = 0;
    this.px = new THREE.Vector2(640, 360);
    for (let i = 0; i < this.most; i++) {
      const mat = new THREE.ShaderMaterial({
        vertexShader: VERT, fragmentShader: FRAG, transparent: true, depthWrite: false, fog: false, side: THREE.DoubleSide,
        blending: THREE.CustomBlending, blendSrc: THREE.OneFactor, blendDst: THREE.OneMinusSrcAlphaFactor,
        blendSrcAlpha: THREE.ZeroFactor, blendDstAlpha: THREE.OneFactor,
        uniforms: {
          uFrom: { value: new THREE.Vector3() }, uAt: { value: new THREE.Vector3() }, uRight: { value: new THREE.Vector3(1, 0, 0) }, uUp: { value: UP.clone() },
          uBurst: { value: new THREE.Vector4() }, uTail: { value: new THREE.Vector3() }, uT: { value: 0 }, uRise: { value: 1 }, uShare: { value: 1 }, uPx: { value: this.px },
          uHot: { value: new THREE.Color(1, 0.95, 0.85) }, uCol: { value: new THREE.Color() }, uCol2: { value: new THREE.Color() },
          uGain: { value: (day > 0.5 ? 1.2 : 1.55) * dim }, uDay: { value: day * 0.85 },
        },
      });
      const mesh = new THREE.Mesh(this.geo.ball, mat);
      mesh.frustumCulled = false; mesh.visible = false; mesh.renderOrder = -4; mesh.matrixAutoUpdate = false; mesh.castShadow = false;
      scene.add(mesh);
      this.shells.push({ mesh, u: mat.uniforms, on: false, size: 100, light: new THREE.PointLight(0xffffff, 0), said: false });
    }
    // The light of each burst in the air round it.
    const g = new THREE.InstancedBufferGeometry();
    g.setAttribute('position', new THREE.Float32BufferAttribute([-0.5, -0.5, 0, 0.5, -0.5, 0, 0.5, 0.5, 0, -0.5, 0.5, 0], 3));
    g.setIndex([0, 1, 2, 0, 2, 3]);
    this.at = new THREE.InstancedBufferAttribute(new Float32Array(this.most * 4), 4).setUsage(THREE.DynamicDrawUsage);
    this.tint = new THREE.InstancedBufferAttribute(new Float32Array(this.most * 3), 3).setUsage(THREE.DynamicDrawUsage);
    g.setAttribute('at', this.at); g.setAttribute('tint', this.tint); g.instanceCount = 0;
    this.glow = new THREE.Mesh(g, new THREE.ShaderMaterial({ vertexShader: GLOW_VERT, fragmentShader: GLOW_FRAG, transparent: true, depthWrite: false, fog: false, blending: THREE.AdditiveBlending }));
    this.glow.frustumCulled = false; this.glow.renderOrder = -5; this.glow.visible = false;
    scene.add(this.glow);
    /** As Effects keeps its own, for the sea to be lit by (Ocean.lightBy). */
    this.lights = [];
    this.lamp = null;
  }

  /** One shell from the sea at x, z, to burst `h` up. */
  fire({ x, z, h, size = 130, kind = pick(NAMES), cols = pick(PAIRS), eye = null, after = 0 }) {
    if (after > 0) { this.queue.push({ due: this.time + after, x, z, h, size, kind, cols, eye }); return; }
    const s = this.shells.find((q) => !q.on);
    if (!s) return;
    const k = KINDS[kind] || KINDS.peony, u = s.u;
    s.on = true; s.said = false; s.size = size; s.kind = kind;
    s.mesh.geometry = this.geo[k[7]]; s.mesh.visible = true;
    u.uAt.value.set(x, h, z);
    u.uFrom.value.set(x + (Math.random() - 0.5) * h * 0.12, 0, z + (Math.random() - 0.5) * h * 0.12);
    u.uT.value = 0; u.uRise.value = 1.5 + h / 700;
    u.uBurst.value.set(k[0] * size, k[1], k[2] * size / 130, k[3] * (0.95 + size / 1500));
    u.uTail.value.set(k[4], k[5], k[6]);
    if (kind === 'willow') cols = ['gold', 'champagne'];
    if (kind === 'year') cols = ['gold', 'champagne'];
    u.uCol.value.set(COL[cols[0]]); u.uCol2.value.set(COL[kind === 'year' ? 'gold' : cols[1]]);
    s.light.color.copy(u.uCol.value).lerp(new THREE.Color(1, 0.9, 0.75), 0.35);
    s.light.position.copy(u.uAt.value);
    if (eye) { u.uRight.value.set(-(z - eye.z), 0, x - eye.x).normalize(); }
  }

  /** `n` shells together in front of `camera`, `far` metres off, within `wide` radians of where it looks. */
  volley(camera, n, { far = [2600, 3800], wide = 0.75, high = [0.2, 0.31], size = [200, 330], over = 2.2, kind = null, bear = null } = {}) {
    const e = camera.position, d = camera.getWorldDirection(new THREE.Vector3());
    const to = bear ?? Math.atan2(d.x, d.z);
    let last = null;
    for (let i = 0; i < n; i++) {
      // Spread along the horizon, not on top of one another.
      let a = to + (Math.random() * 2 - 1) * wide;
      if (last !== null && Math.abs(a - last) < wide * 0.3) a += wide * 0.45 * (a < to ? 1 : -1);
      last = a;
      const r = far[0] + Math.random() * (far[1] - far[0]);
      this.fire({
        x: e.x + Math.sin(a) * r, z: e.z + Math.cos(a) * r, h: r * (high[0] + Math.random() * (high[1] - high[0])),
        size: size[0] + Math.random() * (size[1] - size[0]), kind: kind || undefined, eye: { x: e.x, z: e.z }, after: i ? Math.random() * over + 0.05 : 0,
      });
    }
  }

  /** The year, in lights. */
  year(camera, { far = 2500, high = 0.25, size = 560, after = 0 } = {}) {
    const e = camera.position, d = camera.getWorldDirection(new THREE.Vector3()), a = Math.atan2(d.x, d.z);
    this.fire({ x: e.x + Math.sin(a) * far, z: e.z + Math.cos(a) * far, h: far * high, size, kind: 'year', eye: { x: e.x, z: e.z }, after });
  }

  update(dt, camera, off = false) {
    this.time += dt;
    for (let i = this.queue.length - 1; i >= 0; i--) if (this.queue[i].due <= this.time) { const q = this.queue.splice(i, 1)[0]; this.fire({ ...q, after: 0 }); }
    let n = 0;
    this.lights.length = 0;
    let best = null;
    for (const s of this.shells) {
      if (!s.on) continue;
      const u = s.u; u.uT.value += dt;
      const t = u.uT.value - u.uRise.value;
      if (t > u.uBurst.value.w) { s.on = false; s.mesh.visible = false; s.light.intensity = 0; continue; }
      s.mesh.visible = !off;
      if (t < 0) { s.light.intensity = 0; continue; }
      if (!s.said) { s.said = true; this.bang(u.uAt.value, s.size, s.kind, camera); }
      const k = (Math.exp(-t * 5) * 0.9 + Math.exp(-t * 0.9) * 0.55 * Math.max(0, 1 - t / u.uBurst.value.w)) * (1 - this.day * 0.9) * this.dim;
      s.light.intensity = k * 7e5 * Math.min(1.6, s.size / 220);
      this.lights.push({ light: s.light });
      if (!best || s.light.intensity > best.intensity) best = s.light;
      const p = u.uAt.value, c = s.light.color, g = s.kind === 'year' ? 0.1 : 0.42;
      this.at.setXYZW(n, p.x, p.y - 4 * t * t, p.z, s.size * (1.5 + t * 0.25));
      this.tint.setXYZ(n, c.r * k * g, c.g * k * g, c.b * k * g);
      n++;
    }
    this.glow.geometry.instanceCount = n;
    this.glow.visible = n > 0 && !off;
    if (n) { this.at.needsUpdate = true; this.tint.needsUpdate = true; }
    // The brightest is lit on the ships too, with a lamp borrowed while it burns.
    if (best && !off && this.effects?.holdLight && best.intensity > 3e4) {
      if (!this.lamp) { this.lamp = this.effects.holdLight(); if (this.lamp) this.lamp.userData.bare = true; }
      if (this.lamp) { this.lamp.position.copy(best.position); this.lamp.color.copy(best.color); this.lamp.distance = 0; this.lamp.intensity = best.intensity * 6; }
    } else if (this.lamp) { this.effects.releaseLight(this.lamp); this.lamp = null; }
  }

  /** Heard as they are seen from there: a soft thud, and the crackle after. */
  bang(at, size, kind, camera) {
    if (!(audio.ctx && audio.ctx.state === 'running') || !camera) return;
    const k = this.loud * Math.min(1.3, size / 260);
    try {
      audio.burst({ f: 170, q: 0.4, type: 'lowpass', dur: 1.1, gain: 0.55 * k, at, ref: 900, attack: 0.004, rate: 0.8 });
      audio.thump(92, 34, 0.55, 0.3 * k, at, 900);
      if (kind === 'chrys' || kind === 'willow') for (let i = 0; i < 5; i++) audio.burst({ f: 1500 + Math.random() * 1500, q: 2, dur: 0.03, gain: 0.16 * k, at, ref: 900, after: 1.1 + Math.random() * 1.5 });
    } catch { /* not heard */ }
  }

  resize(w, h) { this.px.set(w / 2, h / 2); }

  dispose() {
    if (this.lamp) { this.effects.releaseLight(this.lamp); this.lamp = null; }
    for (const s of this.shells) { this.scene.remove(s.mesh); s.mesh.material.dispose(); }
    for (const g of Object.values(this.geo)) g.dispose();
    this.scene.remove(this.glow); this.glow.geometry.dispose(); this.glow.material.dispose();
    this.queue.length = 0;
  }
}
