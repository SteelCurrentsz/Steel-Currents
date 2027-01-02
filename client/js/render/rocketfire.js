// The fire a rocket's motor makes, and the smoke it leaves.
//
// The flame of a small rocket is a jet, not a bonfire: a hand's breadth across
// where it leaves the nozzle and a few metres long. Down the middle of it goes
// a needle of gas too hot to look at, squeezed and let go by the air as it
// slows, so it is beaded with brighter knots (the shock diamonds); round that a
// sheath of flame where the air gets at it, orange and torn, its end coming
// away in licks. It is lit by the same law the game's fires are (fireLight in
// explosion.js) and torn by the same curls, so a rocket and a burning ship are
// the same stuff.
//
// The smoke is one thin unbroken cord drawn out behind it while the motor
// burns, no wider at first than the rocket, and spreading as the root of its
// age as the air is mixed into it: the same smoke over more and more air, so
// it pales as it widens. It is laid as short lengths, each fading into the
// next (their weights add to one everywhere along it), and everything after
// the laying is worked out on the graphics card.

import * as THREE from '../../../vendor/three.module.js';
import { sendUsed } from './sent.js';
import { filmUniforms, litBy, FIRE_LIGHT } from './explosion.js';

const quad = () => {
  const g = new THREE.InstancedBufferGeometry();
  g.setAttribute('position', new THREE.Float32BufferAttribute([-1, -1, 0, 1, -1, 0, 1, 1, 0, -1, 1, 0], 3));
  g.setIndex([0, 1, 2, 0, 2, 3]);
  return g;
};

// A length of something round, from one point to another, as the eye sees it:
// a card along it, turned to face, as wide as it is thick. Seen end on, it is
// as long as it is wide. Leaves the card's own axes in S (across) and V (to
// the eye).
const CARD = /* glsl */`
vec3 S, V; float Lg, Rd;
vec4 lay(vec3 a, vec3 b, float r, float least, vec2 q) {
  vec3 mid = (a + b) * 0.5, d = b - a;
  V = normalize(-mid);
  S = cross(d, V);
  S = length(S) > 1e-4 ? normalize(S) : normalize(cross(vec3(0.0, 1.0, 0.01), V));
  vec3 A = cross(V, S);
  // (Whichever way round that came out, along is from a to b.)
  if (dot(A, d) < 0.0) A = -A;
  Rd = r;
  Lg = max(dot(A, d), least * r);
  return vec4(mid + A * q.x * Lg * 0.5 + S * q.y * r * 1.25, 1.0);
}`;

const SMOKE_VERT = /* glsl */`
attribute vec4 iA;   // where it begins, and when that was laid
attribute vec4 iB;   // where it ends, and when
attribute vec4 iC;   // where between the two it is thickest, how long it lasts, how far along the trail, seed
attribute vec4 iD;   // how thick it is laid, how it spreads, how dense, how pale
uniform float uTime; uniform float uPx; uniform vec2 uWind; uniform vec3 uSunDir;
varying vec2 vQ;
varying float vS; varying float vE;
flat varying vec4 vA;  // thickest at, tau, tone, seed
flat varying vec3 vL;  // the sun, across and toward the eye; how new
#include <common>
#include <fog_pars_vertex>
#include <logdepthbuf_pars_vertex>
${CARD}
// Each place along it wanders a little its own way, and goes with the wind.
vec3 stray(vec4 p, float t) {
  float h = p.w * 91.7;
  vec3 j = vec3(sin(h), 0.6 + 0.5 * sin(h * 1.7), cos(h * 1.3));
  return p.xyz + j * 0.22 * sqrt(t) + vec3(uWind.x, 0.0, uWind.y) * (t - (1.0 - exp(-t * 1.5)) / 1.5);
}
void main() {
  float ta = max(0.0, uTime - iA.w), tb = max(0.0, uTime - iB.w), t = 0.5 * (ta + tb), k = t / iC.y;
  vec4 mvPosition = vec4(0.0, 0.0, 1.0, 1.0);
  vQ = position.xy; vA = vec4(0.0); vL = vec3(0.0); vS = vE = 0.0;
  if (k >= 1.0 || iD.x <= 0.0) { gl_Position = vec4(2.0, 2.0, 2.0, 1.0); return; }
  vec3 a = (viewMatrix * vec4(stray(iA, ta), 1.0)).xyz, b = (viewMatrix * vec4(stray(iB, tb), 1.0)).xyz;
  float r = iD.x + iD.y * sqrt(t), run = distance(iA.xyz, iB.xyz);
  float far = length(a + b) * 0.5, least = 0.8 * far / uPx;
  // Never under a pixel, but as much fainter as it is drawn wider.
  float thin = 1.0;
  if (r < least) { thin = r / least; r = least; }
  mvPosition = lay(a, b, r, 1.2, position.xy);
  float tau = iD.z * (iD.x / (iD.x + iD.y * sqrt(t))) * thin * run / Lg;
  tau *= exp(-2.5 * k * k) * (1.0 - smoothstep(0.6, 1.0, k)) * smoothstep(0.6, 3.0, far / r);
  vS = iC.z + (position.x * 0.5 + 0.5) * run;
  vE = vS / r;
  vA = vec4(iC.x, tau, iD.w, iC.w);
  vec3 sun = mat3(viewMatrix) * uSunDir;
  vL = vec3(dot(sun, S), dot(sun, V), exp(-t / 0.05));
  gl_Position = projectionMatrix * mvPosition;
  #include <logdepthbuf_vertex>
  #include <fog_vertex>
}`;

const SMOKE_FRAG = /* glsl */`
uniform sampler2D uCurl;
uniform vec3 uSun; uniform vec3 uSky; uniform vec3 uGround;
varying vec2 vQ;
varying float vS; varying float vE;
flat varying vec4 vA; flat varying vec3 vL;
#include <common>
#include <fog_pars_fragment>
#include <logdepthbuf_pars_fragment>
${FIRE_LIGHT}
void main() {
  #include <logdepthbuf_fragment>
  float u = vQ.x * 0.5 + 0.5, y = vQ.y * 1.25;
  float w = u < vA.x ? u / max(vA.x, 1e-3) : (1.0 - u) / max(1.0 - vA.x, 1e-3);
  vec3 n1 = texture2D(uCurl, vec2(vS * 0.045 + vA.w, y * 0.16 + vA.w)).rgb;
  vec3 n2 = texture2D(uCurl, vec2(vS * 0.17 - vA.w, y * 0.42)).rgb;
  float n = n1.r * 0.55 + n2.g * 0.45;
  float e = y + (n1.g - 0.5) * 0.5 + (n2.r - 0.5) * 0.35;
  float a = 1.0 - exp(-vA.y * w * smoothstep(0.0, 1.6, vE + (n - 0.5) * 0.8) * exp(-3.0 * e * e) * (0.35 + 1.3 * n) * (1.0 - smoothstep(0.9, 1.25, abs(y))));
  if (a < 0.004) discard;
  float c = clamp(y, -1.0, 1.0), relief = 0.75 + 0.5 * n2.b;
  float lit = 0.5 + 0.5 * (c * vL.x + sqrt(1.0 - c * c) * vL.y);
  vec3 col = mix(vec3(0.10, 0.092, 0.085), vec3(0.62, 0.61, 0.59), vA.z)
    * (uSun * (0.15 + 0.85 * lit) * relief + uSky * 0.8 + uGround * 0.4);
  // Lit from inside by the jet while that is still going by.
  col += fireLight(1.6 * vL.z);
  gl_FragColor = vec4(col, 1.0);
  #include <tonemapping_fragment>
  #include <colorspace_fragment>
  #include <fog_fragment>
  gl_FragColor = vec4(gl_FragColor.rgb * a, a);
}`;

const JET_VERT = /* glsl */`
attribute vec4 iA;   // the nozzle, and how thick the jet is
attribute vec4 iB;   // its tip, and its seed
attribute vec2 iC;   // how bright; 1 for the glow round it
uniform float uPx;
varying vec2 vQ;
flat varying vec4 vA;  // bright, glow, how end on, seed
flat varying vec2 vL;  // how long it is, and how many of its own breadths
#include <common>
#include <fog_pars_vertex>
#include <logdepthbuf_pars_vertex>
${CARD}
void main() {
  vec3 a = (viewMatrix * vec4(iA.xyz, 1.0)).xyz, b = (viewMatrix * vec4(iB.xyz, 1.0)).xyz;
  float r = iA.w, least = 0.9 * length(a) / uPx, thin = 1.0;
  if (r < least) { thin = r / least; r = least; }
  vec4 mvPosition = lay(a, b, r, iC.y > 0.5 ? 2.5 : 1.2, position.xy);
  vQ = position.xy;
  vL = vec2(distance(iA.xyz, iB.xyz), distance(iA.xyz, iB.xyz) / max(iA.w, 1e-3));
  float seen = length(cross(b - a, V)) / max(r * 2.0, 1e-3);
  vA = vec4(iC.x * sqrt(thin), iC.y, 1.0 - smoothstep(0.5, 1.6, seen), iB.w);
  gl_Position = projectionMatrix * mvPosition;
  #include <logdepthbuf_vertex>
  #include <fog_vertex>
}`;

const JET_FRAG = /* glsl */`
uniform sampler2D uCurl; uniform float uTime;
varying vec2 vQ;
flat varying vec4 vA; flat varying vec2 vL;
#include <common>
#include <fog_pars_fragment>
#include <logdepthbuf_pars_fragment>
${FIRE_LIGHT}
void main() {
  #include <logdepthbuf_fragment>
  float u = vQ.x * 0.5 + 0.5, y = vQ.y * 1.25, r = length(vQ);
  vec3 col; float a = 0.0;
  if (vA.y > 0.5) {
    if (r > 1.0) discard;
    // The light of it: hard and small at the heart, and a wide faint bloom.
    col = (vec3(1.0, 0.40, 0.10) * max(0.0, exp(-r * 4.6) - 0.010) * 0.42 + vec3(1.0, 0.62, 0.30) * 0.10 * exp(-r * r * 30.0)) * vA.x;
  } else {
    // The gas goes down it far faster than the rocket goes up.
    vec3 n1 = texture2D(uCurl, vec2(u * vL.x * 0.16 - uTime * 3.1 + vA.w, y * 0.17 + vA.w)).rgb;
    vec3 n2 = texture2D(uCurl, vec2(u * vL.x * 0.47 - uTime * 7.3, y * 0.46 - vA.w)).rgb;
    float n = n1.r * 0.55 + n2.g * 0.45;
    // The sheath: close at the nozzle, opening out, then torn away in licks.
    float wide = mix(0.36, 0.86, smoothstep(0.0, 0.38, u)) * (1.0 - 0.42 * smoothstep(0.55, 1.0, u)) * (0.70 + 0.62 * n);
    float q = y / wide + ((n1.g - 0.5) * 1.5 + (n2.r - 0.5) * 0.8) * u;
    float torn = 1.0 - smoothstep(0.22 + 0.60 * n, 0.50 + 0.56 * n, u);
    float e = exp(-2.9 * q * q) * torn * mix(2.3, 1.15, smoothstep(0.0, 0.6, u)) * (0.40 + 1.25 * n2.b);
    // The needle, and the knots along it, a breadth and a half apart.
    float along = u * vL.y / 3.1, knot = pow(0.5 + 0.5 * cos(6.2832 * (along - 0.32)), 3.0) * exp(-along * 0.42);
    float thin = 0.34 * (1.0 - 0.75 * smoothstep(0.0, 0.62, u)) * (0.86 + 0.3 * knot) * (0.85 + 0.3 * n);
    float w = y / thin + (n1.g - 0.5) * 1.4 * u;
    e += exp(-2.2 * w * w) * (1.0 - smoothstep(0.30 + 0.25 * n, 0.55 + 0.25 * n, u)) * mix(5.2, 2.6, smoothstep(0.0, 0.5, u)) * (0.42 + 2.1 * knot);
    // From astern, straight up it: a ball of light with a ragged rim.
    e = mix(e, exp(-(4.4 - 2.2 * n) * r * r) * 7.0, vA.z) * vA.x;
    e *= 1.0 - smoothstep(0.95, 1.25, abs(y));
    if (e < 0.01) discard;
    col = fireLight(e) * 1.7;
    a = min(0.7, e * 0.35);
  }
  gl_FragColor = vec4(col, 1.0);
  #include <tonemapping_fragment>
  #include <colorspace_fragment>
  #ifdef USE_FOG
    #ifdef FOG_EXP2
      gl_FragColor.rgb *= exp(-fogDensity * fogDensity * vFogDepth * vFogDepth);
    #else
      gl_FragColor.rgb *= 1.0 - smoothstep(fogNear, fogFar, vFogDepth);
    #endif
  #endif
  gl_FragColor.a = a;
}`;

export class RocketFire {
  constructor(scene, { max = 7000, jets = 260 } = {}) {
    this.scene = scene;
    this.max = max; this.jets = jets * 2;
    this.time = 0; this.n = 0; this.at = 0; this.lo = Infinity; this.hi = -1;
    this.wind = { x: 0, z: 0 };
    const attr = (g, name, count, k, fill = 0) => {
      const a = new THREE.InstancedBufferAttribute(new Float32Array(count * k).fill(fill), k);
      a.setUsage(THREE.DynamicDrawUsage);
      g.setAttribute(name, a);
      return a;
    };
    const film = typeof document !== 'undefined' ? filmUniforms().uCurl : { value: null };
    const mat = (vertexShader, fragmentShader, extra) => new THREE.ShaderMaterial({
      vertexShader, fragmentShader,
      uniforms: { ...THREE.UniformsUtils.clone(THREE.UniformsLib.fog), uTime: { value: 0 }, uPx: { value: 900 }, ...extra },
      fog: true, transparent: true, depthWrite: false, side: THREE.DoubleSide,
      blending: THREE.CustomBlending, blendEquation: THREE.AddEquation,
      blendSrc: THREE.OneFactor, blendDst: THREE.OneMinusSrcAlphaFactor,
      blendSrcAlpha: THREE.OneFactor, blendDstAlpha: THREE.OneMinusSrcAlphaFactor,
    });
    const sg = quad(), jg = quad();
    this.smoke = ['iA', 'iB', 'iC', 'iD'].map((k) => attr(sg, k, max, 4, k === 'iA' || k === 'iB' ? -1e6 : 0));
    this.jet = [attr(jg, 'iA', this.jets, 4), attr(jg, 'iB', this.jets, 4), attr(jg, 'iC', this.jets, 2)];
    // (`mat` is the smoke's: litBy looks for it by that name.)
    this.mat = mat(SMOKE_VERT, SMOKE_FRAG, {
      uWind: { value: new THREE.Vector2() },
      uSunDir: { value: new THREE.Vector3(0.4, 0.7, 0.5).normalize() },
      uSun: { value: new THREE.Color(0.7, 0.65, 0.58) },
      uSky: { value: new THREE.Color(0.35, 0.39, 0.43) },
      uGround: { value: new THREE.Color(0.08, 0.10, 0.11) },
    });
    this.jetMat = mat(JET_VERT, JET_FRAG, {});
    this.mat.uniforms.uCurl = this.jetMat.uniforms.uCurl = film;
    sg.instanceCount = 0; jg.instanceCount = 0;
    const size = new THREE.Vector2();
    this.meshes = [[sg, this.mat, 9], [jg, this.jetMat, 10]].map(([g, m, order]) => {
      const o = new THREE.Mesh(g, m);
      o.frustumCulled = false;
      o.matrixAutoUpdate = false;
      o.renderOrder = order;
      o.visible = false;
      o.userData.alwaysDraw = true;
      o.onBeforeRender = (R, _s, cam) => {
        R.getCurrentViewport?.(this.vp || (this.vp = new THREE.Vector4()));
        const h = this.vp?.w || R.getDrawingBufferSize(size).y;
        if (cam.isPerspectiveCamera) { m.uniforms.uPx.value = h * 0.5 * cam.projectionMatrix.elements[5]; m.uniformsNeedUpdate = true; }
      };
      if (m === this.mat) o.onAfterRender = () => { this.lo = Infinity; this.hi = -1; };
      scene.add(o);
      return o;
    });
  }

  /** Call once a frame, before anything is burnt or laid. */
  begin(dt) { this.time += dt; this.n = 0; }

  /**
   * A motor burning, this frame: its nozzle, the way the gas goes (a unit
   * vector), how long and how thick the jet is, in metres, and how hard it burns.
   */
  burn(x, y, z, dx, dy, dz, len, r, bright = 1, seed = 0) {
    if (this.n + 2 > this.jets || !(len > 0) || !Number.isFinite(x + y + z)) return;
    const [A, B, C] = this.jet.map((a) => a.array);
    // The jet; and the light of it on the haze, close round it.
    for (const [l, w, e, glow] of [[len, r, bright, 0], [len * 0.36, len * 0.42, bright * 0.5, 1]]) {
      const i = this.n++, j = i * 4;
      A[j] = x; A[j + 1] = y; A[j + 2] = z; A[j + 3] = w;
      B[j] = x + dx * l; B[j + 1] = y + dy * l; B[j + 2] = z + dz * l; B[j + 3] = seed % 7;
      C[i * 2] = e; C[i * 2 + 1] = glow;
    }
  }

  /** A trail to be laid. `S` is { r0, grow, life, dense, tone }. */
  trail(S) { return { S, pts: [], s: 0, seed: Math.random() }; }

  /** Carry a trail on to a point, laid now (or `ago` seconds since). */
  lay(t, x, y, z, ago = 0) {
    if (!Number.isFinite(x + y + z)) return;
    const p = t.pts, last = p[p.length - 1];
    if (last && (last.x - x) ** 2 + (last.y - y) ** 2 + (last.z - z) ** 2 < 0.09) return;
    p.push({ x, y, z, t: this.time - ago });
    if (p.length === 3) { this.put(t, p[0], p[1], p[2]); p.shift(); }
  }

  /** The motor is out: its last length fades away to nothing. */
  end(t) {
    // (The last laid already falls away to nothing at its end.)
    t.pts.length = 0;
  }

  put(t, a, m, b) {
    const i = this.at, j = i * 4, S = t.S, [A, B, C, D] = this.smoke.map((q) => q.array);
    this.at = (i + 1) % this.max;
    const d0 = Math.hypot(m.x - a.x, m.y - a.y, m.z - a.z), d1 = Math.hypot(b.x - m.x, b.y - m.y, b.z - m.z);
    A[j] = a.x; A[j + 1] = a.y; A[j + 2] = a.z; A[j + 3] = a.t;
    B[j] = b.x; B[j + 1] = b.y; B[j + 2] = b.z; B[j + 3] = b.t;
    C[j] = d0 / (d0 + d1 || 1); C[j + 1] = S.life; C[j + 2] = t.s; C[j + 3] = t.seed;
    D[j] = S.r0; D[j + 1] = S.grow; D[j + 2] = S.dense; D[j + 3] = S.tone;
    t.s += d0;
    this.lo = Math.min(this.lo, i); this.hi = Math.max(this.hi, i);
    this.used = Math.max(this.used || 0, i + 1);
    this.until = Math.max(this.until || 0, this.time + S.life);
  }

  /** Call once a frame, after. */
  flush() {
    const [smoke, jet] = this.meshes;
    jet.geometry.instanceCount = this.n;
    jet.visible = this.n > 0;
    if (this.n) for (const a of this.jet) sendUsed(a, this.n);
    smoke.visible = this.time < (this.until || 0);
    // All gone: begin again from the start of the pool.
    if (!smoke.visible) { this.at = 0; this.used = 0; this.lo = Infinity; this.hi = -1; } else litBy(this);
    smoke.geometry.instanceCount = this.used || 0;
    this.mat.uniforms.uTime.value = this.time;
    this.jetMat.uniforms.uTime.value = this.time % 1000;
    this.mat.uniforms.uWind.value.set(this.wind.x, this.wind.z);
    if (this.hi >= 0) {
      for (const a of this.smoke) {
        a.clearUpdateRanges();
        a.addUpdateRange(this.lo * 4, (this.hi - this.lo + 1) * 4);
        a.needsUpdate = true;
      }
      // (Forgotten once it has gone up, not before: a frame may not be drawn.)
    }
  }

  dispose() {
    for (const o of this.meshes) { this.scene.remove(o); o.geometry.dispose(); o.material.dispose(); }
  }
}
