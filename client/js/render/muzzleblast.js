// What a big gun leaves in the air when it goes off.
//
// Three things, on three clocks. A tongue of flame driven out down the bore,
// white where it leaves the muzzle, gone in a tenth of a second. The ball of
// burning gas it blows up into, a fifth of a second. And what that burns out
// to, which is the part that makes it a gun: a bank of dun smoke, shoved out
// along the bore faster than anything else on the screen and stopped dead by
// the air, that then only hangs there, rolling over, drifting down the wind
// and thinning into rags for fifteen or twenty seconds while the ship steams
// out from under it.
//
// The last two are one and the same gas, and are drawn as one: cards of the
// explosions' film (explosion.js), simulated burning propellant and soot, each
// run fast through its fire and slowly after, so the smoke is what the
// fireball became and not something faded in over the top of it. They are in the
// explosions' own pool, sorted with everything else that is burning. Only the
// tongue of flame and its glare are drawn here.

import * as THREE from '../../../vendor/three.module.js';
import { ExplosionSystem, filmUniforms, FIRE_LIGHT } from './explosion.js';
import { sendUsed } from './sent.js';

// What each piece drawn here is.
const GLARE = 0;   // the light of it
const JET = 3;     // the tongue of flame driven out down the bore

/**
 * How big a gun's blast is, in metres: roughly the distance its cloud is
 * thrown out down the bore. A sixteen-inch gun puts its smoke fifty metres out;
 * a five-inch about sixteen. Near enough in proportion to the bore, because the
 * charge goes up with its cube and a ball of gas with the cube root of that.
 */
export function blastSize(caliber) {
  return 1 + caliber * 0.12;
}

/**
 * How a blast is built: how many cards of each kind, how long they last.
 *
 * `sibling` is a barrel of a mounting whose first barrel has already been
 * drawn this frame. Three barrels of one turret fire into one cloud, not
 * three, and drawing three full clouds on top of one another turns a broadside
 * into a white wall.
 */
export function blastRecipe(caliber, sibling = false, intensity = 1) {
  const S = Math.min(1.2, caliber / 406);
  // Every one of them is fire first and smoke after.
  let smoke = caliber >= 300 ? 6 : caliber >= 180 ? 5 : caliber >= 100 ? 3 : 2;
  smoke = Math.max(1, Math.round(smoke * Math.min(1.2, Math.max(0.6, intensity))));
  if (sibling) smoke = Math.max(1, Math.round(smoke * 0.34));
  return {
    size: blastSize(caliber),
    // How long the gas burns: the fireball off a heavy gun hangs a good fifth
    // of a second before it has gone to smoke.
    flashLife: Math.min(0.38, 0.15 + caliber * 0.00045),
    // And every barrel its own jet of flame down the bore.
    jetLife: 0.07 + caliber * 0.0001,
    smoke,
    smokeLife: 9 + caliber * 0.034,
    mist: !sibling && caliber >= 100,
    mistLife: 1.6 + 2 * S,
  };
}

// --------------------------------------------------------------- noise --

/**
 * Random values laid out so one bilinear fetch gives two layers of a 3D
 * lattice: the green channel is the red one shifted by (37, 17), which is
 * where the next layer up starts. One texture read per octave of value noise
 * instead of eight hashes, which is the difference between a cloud the GPU can
 * afford a screenful of and one it cannot.
 */
export function noiseTexture() {
  const N = 256;
  const r = new Uint8Array(N * N);
  let s = 0x9e3779b9;
  for (let i = 0; i < r.length; i++) {
    s = (Math.imul(s ^ (s >>> 15), 0x2c1b3c6d) + 0x6d2b79f5) >>> 0;
    s ^= s >>> 12;
    r[i] = s & 255;
  }
  const data = new Uint8Array(N * N * 2);
  for (let y = 0; y < N; y++) {
    for (let x = 0; x < N; x++) {
      const o = (y * N + x) * 2;
      data[o] = r[y * N + x];
      data[o + 1] = r[((y + 17) & 255) * N + ((x + 37) & 255)];
    }
  }
  const tex = new THREE.DataTexture(data, N, N, THREE.RGFormat, THREE.UnsignedByteType);
  tex.wrapS = tex.wrapT = THREE.RepeatWrapping;
  tex.magFilter = tex.minFilter = THREE.LinearFilter;
  tex.generateMipmaps = false;
  tex.needsUpdate = true;
  return tex;
}

// ------------------------------------------------------------- shaders --

const VERT = /* glsl */`
attribute vec4 iP;   // the muzzle (or the middle of the glare), and how long it is
attribute vec4 iD;   // the way the bore points, and how wide the flame is
attribute vec4 iA;   // age, how far through its life, which it is, seed
varying vec2 vQ;
flat varying vec4 vA;
varying vec2 vS;  // how side on it is seen; how far out it is, for one seen down the bore
varying float vUp;     // how far clear of the sea
#include <common>
#include <fog_pars_vertex>
#include <logdepthbuf_pars_vertex>
void main() {
  vec4 mvPosition = viewMatrix * vec4(iP.xyz, 1.0);
  vec2 q = position.xy * 2.0;
  vA = iA; vS = vec2(1.0); vUp = 1.0;
  vQ = q;
  if (iA.z > 1.5) {
    // The jet: a card laid along the bore as the eye sees it, from the muzzle
    // out, as wide as the flame. Seen down the bore it shortens to a bloom as
    // wide as it is long, which is what a gun firing at you looks like.
    vec3 d = normalize(mat3(viewMatrix) * iD.xyz);
    float al = length(d.xy), W = iD.w;
    vec2 ax = al > 1e-3 ? d.xy / al : vec2(1.0, 0.0);
    float run = iP.w * al + 2.0 * W, along = (q.x * 0.5 + 0.5) * run - W;
    mvPosition.xy += ax * along + vec2(-ax.y, ax.x) * q.y * W;
    mvPosition.z += d.z * iP.w * (q.x * 0.5 + 0.5);
    vQ = vec2(along / max(iP.w * al, W * 0.2), q.y);
    vS = vec2(smoothstep(0.12, 0.45, al), along / W);
  } else {
    // A flash miles off is still a flash: the light of it blooms to a few
    // pixels whatever the geometry says, and a salvo you cannot see fired is
    // one you cannot see coming.
    float R = max(iP.w, 0.011 * -mvPosition.z / projectionMatrix[1][1]);
    float cd = length(mvPosition.xyz);
    mvPosition.xy += q * R;
    vUp = (iP.y + viewMatrix[1][0] * q.x * R + viewMatrix[1][1] * q.y * R) / (R * 0.35);
    mvPosition.xyz *= 1.0 - min(R * 0.6, cd * 0.4) / cd;
  }
  gl_Position = projectionMatrix * mvPosition;
  #include <logdepthbuf_vertex>
  #include <fog_vertex>
}`;

const FRAG = /* glsl */`
// How much further past white the fire is let go: 1 everywhere but Ultra
// Graphics, whose frame blooms what is over one.
#ifndef HDR
#define HDR 1.0
#endif
uniform sampler2D uCurl;
varying vec2 vQ;
flat varying vec4 vA;
varying vec2 vS;
varying float vUp;
#include <common>
#include <fog_pars_fragment>
#include <logdepthbuf_pars_fragment>
${FIRE_LIGHT}
void main() {
  #include <logdepthbuf_fragment>
  float age = vA.x, u = vA.y, seed = vA.w, a = 0.0, e;
  vec3 col;
  if (vA.z > 1.5) {
    // Out to its length in a couple of frames, and torn off the muzzle as the
    // last of the gas leaves.
    float reach = smoothstep(-0.012, 0.035, age);
    float s = vQ.x / reach, y = vQ.y;
    vec2 at = vec2(s * 0.42 - age * 5.0 + seed, y * 0.22 + seed * 3.1);
    vec3 n1 = texture2D(uCurl, at).rgb;
    vec3 n2 = texture2D(uCurl, vec2(s * 1.15 - age * 11.0, y * 0.75 - seed)).rgb;
    float n = n1.r * 0.6 + n2.g * 0.4;
    // Narrow at the muzzle and opening out, its edges drawn out into tongues.
    float w = mix(0.16, 0.74, pow(clamp(s, 0.0, 1.0), 0.8)) * (0.62 + 0.8 * n);
    float q = y / w + (n1.g - 0.5) * 1.3 * s;
    e = exp(-2.4 * q * q) * smoothstep(-0.16, 0.02, s) * (1.0 - smoothstep(0.30 + 0.62 * n, 0.60 + 0.42 * n, s));
    e *= mix(13.0, 2.2, smoothstep(0.0, 0.75, s)) * (0.45 + 1.1 * n2.b);
    // Down the bore: a round bloom with rays to it.
    float r = length(vec2(vS.y, y)), ang = atan(y, vS.y) * 0.159155;
    float ray = texture2D(uCurl, vec2(ang * 2.0 + seed, 0.2 + seed)).r;
    float b = exp(-r * r * (9.0 - 6.0 * ray)) * 9.0 * (1.0 - smoothstep(0.7, 1.0, r));
    e = mix(b, e, vS.x) * pow(1.0 - u, 1.5) * (1.0 - smoothstep(0.8, 1.0, abs(y)));
    if (e < 0.01) discard;
    col = fireLight(e) * 1.7 * HDR;
    a = min(0.85, e * 0.35);
  } else {
    float r = length(vQ);
    if (r > 1.0) discard;
    float ang = atan(vQ.y, vQ.x) * 0.159155;
    float ray = texture2D(uCurl, vec2(ang * 3.0 + seed, 0.37 + seed)).r;
    float q = r / (0.75 + 0.45 * ray);
    e = (exp(-q * q * 60.0) * 9.0 + exp(-q * 6.0) * 0.9) * (1.0 - smoothstep(0.5, 1.0, r)) * pow(1.0 - u, 1.8);
    e *= smoothstep(-0.2, 1.0, vUp);
    if (e < 0.004) discard;
    col = (fireLight(e) + vec3(0.18, 0.15, 0.11) * e) * HDR;
  }
  gl_FragColor = vec4(col, 1.0);
  #include <tonemapping_fragment>
  #include <colorspace_fragment>
  // The haze takes from a light and adds nothing to it.
  #ifdef USE_FOG
    #ifdef FOG_EXP2
      gl_FragColor.rgb *= exp(-fogDensity * fogDensity * vFogDepth * vFogDepth);
    #else
      gl_FragColor.rgb *= 1.0 - smoothstep(fogNear, fogFar, vFogDepth);
    #endif
  #endif
  gl_FragColor.a = a;
}`;

// ---------------------------------------------------------- the light --

/**
 * What the air is like, as the smoke sees it: the colour of the sun on its lit
 * side, of the sky on its shaded side, of the sea under it. In display
 * colours, because that is what these shaders write -- the same as the
 * explosions, so a burning ship and the gun that set her alight agree.
 */
export const SKIES = {
  day: { sun: [0.74, 0.71, 0.65], sky: [0.40, 0.44, 0.50], ground: [0.24, 0.29, 0.32] },
  dawn: { sun: [0.72, 0.52, 0.36], sky: [0.30, 0.29, 0.35], ground: [0.13, 0.15, 0.18] },
  dusk: { sun: [0.68, 0.49, 0.37], sky: [0.27, 0.27, 0.34], ground: [0.12, 0.14, 0.17] },
  night: { sun: [0.21, 0.24, 0.31], sky: [0.10, 0.12, 0.17], ground: [0.04, 0.05, 0.07] },
};

export const SPRAY_TINT = [0.86, 0.89, 0.92];

const MAX = 256;

const _side = new THREE.Vector3();
const _up = new THREE.Vector3();
const rand = (a, b) => a + Math.random() * (b - a);

/** Every gun blast in the scene: its fire and smoke in the explosions' pool, its flames in one of their own. */
export class MuzzleBlasts {
  constructor(scene, { intensity = 1, max = MAX } = {}) {
    this.scene = scene;
    this.intensity = intensity;
    this.max = max;
    this.parts = [];
    // The barrels already drawn this frame, so the second and third of a
    // turret join the first one's cloud instead of making their own.
    this.batch = [];
    this.wind = { x: 0, z: 0 };
    // The explosions' pool the smoke goes in: whoever owns one hands it over
    // (see Effects.muzzle), else one is made for it.
    this.bursts = null;
    this.own = null;

    const geo = new THREE.InstancedBufferGeometry();
    geo.setAttribute('position', new THREE.Float32BufferAttribute(
      [-0.5, -0.5, 0, 0.5, -0.5, 0, 0.5, 0.5, 0, -0.5, 0.5, 0], 3));
    geo.setIndex([0, 1, 2, 0, 2, 3]);
    this.at = ['iP', 'iD', 'iA'].map((name) => {
      const a = new THREE.InstancedBufferAttribute(new Float32Array(max * 4), 4);
      a.setUsage(THREE.DynamicDrawUsage);
      geo.setAttribute(name, a);
      return a;
    });
    geo.instanceCount = 0;
    this.geo = geo;
    this.mat = new THREE.ShaderMaterial({
      vertexShader: VERT,
      fragmentShader: FRAG,
      uniforms: { ...THREE.UniformsUtils.clone(THREE.UniformsLib.fog), uCurl: { value: null } },
      fog: true, transparent: true, depthWrite: false, side: THREE.DoubleSide,
      // Premultiplied: a flame hides what is behind it and adds its own light.
      blending: THREE.CustomBlending, blendEquation: THREE.AddEquation,
      blendSrc: THREE.OneFactor, blendDst: THREE.OneMinusSrcAlphaFactor,
      blendSrcAlpha: THREE.OneFactor, blendDstAlpha: THREE.OneMinusSrcAlphaFactor,
    });
    if (typeof document !== 'undefined') this.mat.uniforms.uCurl = filmUniforms().uCurl;

    this.mesh = new THREE.Mesh(geo, this.mat);
    this.mesh.frustumCulled = false;
    this.mesh.matrixAutoUpdate = false;
    this.mesh.renderOrder = 12;
    this.mesh.visible = false;
    this.mesh.userData.alwaysDraw = true;
    scene.add(this.mesh);
  }

  /** The pool the smoke goes in. */
  pool() {
    if (this.bursts) return this.bursts;
    if (!this.own) { this.own = new ExplosionSystem(this.scene, {}); this.own.wind = this.wind; }
    return this.own;
  }

  /** `wind` is metres a second over the water, x and z. (The light is the scene's own.) */
  setAtmosphere({ wind = null } = {}) {
    if (wind) { this.wind.x = wind.x || 0; this.wind.z = wind.z || 0; }
  }

  /** One flame into the pool, in place of the most nearly gone if it is full. */
  add(p) {
    p.age = 0; p.seed = Math.random();
    if (this.parts.length < this.max) { this.parts.push(p); return; }
    let k = 0;
    this.parts.forEach((q, i) => { if (q.age / q.life > this.parts[k].age / this.parts[k].life) k = i; });
    this.parts[k] = p;
  }

  /** Whether a barrel within a few metres of (x, y, z) has fired this frame. */
  near(x, y, z) {
    for (const b of this.batch) {
      const dx = b.x - x, dy = b.y - y, dz = b.z - z;
      if (dx * dx + dy * dy + dz * dz < 64) return true;
    }
    return false;
  }

  /**
   * A gun going off at (x, y, z), its bore pointing along `dir`.
   *
   * Call once a barrel. The first barrel of a mounting gets the full blast;
   * the others fired in the same frame from within a few metres of it get
   * their own flame and a share of the cloud.
   */
  fire(x, y, z, dir, caliber = 152) {
    if (!Number.isFinite(x + y + z)) return;
    const sibling = this.near(x, y, z);
    this.batch.push({ x, y, z });

    const R = blastRecipe(caliber, sibling, this.intensity);
    const L = R.size, d = dir, B = this.pool();
    // Two directions across the bore, for scattering things off its line.
    _side.set(-d.z, 0, d.x);
    if (_side.lengthSq() < 1e-6) _side.set(1, 0, 0);
    _side.normalize();
    _up.crossVectors(_side, d).normalize();
    if (_up.y < 0) _up.negate();

    this.add({ kind: JET, x, y, z, dx: d.x, dy: d.y, dz: d.z, len: 0.8 * L * rand(0.9, 1.15), w: 0.2 * L, life: R.jetLife * rand(0.9, 1.1) });
    this.add({ kind: GLARE, x: x + d.x * 0.12 * L, y: y + d.y * 0.12 * L, z: z + d.z * 0.12 * L, dx: 0, dy: 0, dz: 0, len: (sibling ? 0.4 : 0.75) * L, w: 0, life: R.flashLife * 0.55 });

    // The gas, thrown out down the bore, each lot of it further than the last
    // and each stopped where the air stops it, so what stands there is a bank
    // with a shape: dense by the muzzle, ragged at the far end. It is alight as
    // it goes, the near of it longest, and is smoke by the time it has stopped.
    const n = R.smoke;
    for (let i = 0; i < n; i++) {
      const f = sibling ? rand(0.12, 0.7) : n > 1 ? i / (n - 1) : 0.4;
      const reach = (0.18 + 1.35 * f + rand(-0.06, 0.06)) * L, drag = rand(5.5, 7.5) - 1.5 * f;
      const s = rand(-0.22, 0.22) * L * (0.4 + f), h = rand(-0.10, 0.20) * L * (0.4 + f);
      const start = 0.03 * L;
      B.card({
        kind: 'gun',
        x: x + d.x * start, y: y + d.y * start, z: z + d.z * start,
        vx: (d.x * (reach - start) + _side.x * s + _up.x * h) * drag,
        vy: (d.y * (reach - start) + _side.y * s + _up.y * h) * drag,
        vz: (d.z * (reach - start) + _side.z * s + _up.z * h) * drag,
        drag,
        w: (0.46 + 0.26 * Math.sin(f * 2.6)) * L * rand(0.88, 1.14) * (sibling ? 0.9 : 1),
        // Through its fire in a fifth of a second, and then as slowly as any
        // cloud of its size.
        kick: rand(1.45, 1.75), kickT: R.flashLife * 0.85, rate: 0.30 * rand(0.85, 1.15),
        fire: (2.5 - 1.1 * f) * (sibling ? 0.8 : 1), tone: rand(0.62, 0.80), pale: 0.25,
        thick: rand(0.8, 1.0) * (0.18 + 0.82 * Math.min(1, caliber / 180)), rise: 0.5 + 0.9 * Math.min(1, caliber / 406),
        rot: rand(-3, 3), turn: rand(-0.04, 0.04),
        life: R.smokeLife * rand(0.8, 1.15) * (1 - 0.25 * f),
      });
    }

    // The blast on the water, if the gun is low enough over it for the blast
    // to reach it -- which a heavy gun laid for a near target always is.
    if (R.mist && y < 0.07 * caliber + 3) {
      // The skin of it whipped off in a mist, torn and soon gone. No ring.
      const wx = x + d.x * 0.45 * L, wz = z + d.z * 0.45 * L;
      for (let i = caliber >= 200 ? 0 : 1; i < 2; i++) {
        B.card({
          kind: 'air', x: wx + rand(-0.15, 0.15) * L, y: 1, z: wz + rand(-0.15, 0.15) * L, vx: d.x * L * 0.9, vz: d.z * L * 0.9, drag: 2.5,
          w: 0.5 * L * rand(0.8, 1.2), from: 0.3, fire: 0, tone: 1.6, thick: 0.15, flat: 0.32, life: R.mistLife * rand(0.8, 1.3), rise: 0.2,
        });
      }
    }
  }

  /**
   * A plain cloud with no fire in it: dust off the ground under a coast gun,
   * say. Velocity is metres a second at birth; it stops the way the gun smoke
   * does. `tint` is its colour in daylight, of which its paleness is kept.
   */
  puff(x, y, z, vx, vy, vz, size, life, tint = [0.7, 0.67, 0.62], opacity = 0.6) {
    this.pool().card({
      kind: 'gun', x, y, z, vx, vy, vz, drag: 3, w: size * 1.35, life, from: 0.33, fire: 0, tone: 0.45 + 0.9 * (tint[0] - 0.3),
      thick: opacity * 1.5, rise: 0.3, rot: rand(-3, 3), turn: rand(-0.05, 0.05),
    });
  }

  update(dt, camera) {
    this.batch.length = 0;
    if (this.own) this.own.update(dt, camera);
    const parts = this.parts;
    for (let i = parts.length - 1; i >= 0; i--) {
      const p = parts[i];
      p.age += dt;
      if (p.age >= p.life) { parts[i] = parts[parts.length - 1]; parts.pop(); }
    }
    const count = parts.length, [P, D, A] = this.at.map((a) => a.array);
    this.geo.instanceCount = count;
    this.mesh.visible = count > 0;
    if (!count) return;
    parts.forEach((p, i) => {
      const o = i * 4;
      P[o] = p.x; P[o + 1] = p.y; P[o + 2] = p.z; P[o + 3] = p.len;
      D[o] = p.dx; D[o + 1] = p.dy; D[o + 2] = p.dz; D[o + 3] = p.w;
      A[o] = p.age; A[o + 1] = p.age / p.life; A[o + 2] = p.kind; A[o + 3] = p.seed;
    });
    for (const a of this.at) sendUsed(a, count);
  }

  dispose() {
    this.mesh.removeFromParent();
    this.geo.dispose();
    this.mat.dispose();
    if (this.own) { this.own.mesh.removeFromParent(); this.own.geo.dispose(); this.own.mat.dispose(); this.own = null; }
  }
}
