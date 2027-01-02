// The wind sea: thousands of waves at once, worked out on the graphics card.
//
// The long swell a ship rides is two dozen Gerstner waves (shared/sea.js),
// because the server has to be able to work it out too. Two dozen waves are a
// swell and not a sea: from any height they line up into bands. What lies on top of
// them -- everything from a sixty-metre wind wave down to a ripple a hand
// across -- is made here, the way the sea makes it: a spectrum. How much
// energy a wind of this strength puts into waves of every length and heading
// (JONSWAP, spread round the wind as Hasselmann measured it), each with a
// random phase, all of them running at the speed deep water lets them, summed
// by a Fourier transform (Tessendorf). No two crests are alike and nothing in
// it is in step with anything else, so there is no pattern in it to see.
//
// It is done in a few square patches of sea of sizes that share no common
// measure ("cascades"), each carrying its own band of wavelengths, and laid
// side by side in one texture so the whole transform is a handful of passes
// over a small picture. What comes out, per patch:
//
//   lift   how far the water has moved, x, y and z      (the vertex stage)
//   slope  its slope along x and z, the mean of the
//          slope squared, and the foam lying on it      (the fragment stage)
//
// Both with mip levels. That is what keeps the far sea still: a pixel that
// covers a hundred ripples reads their average, and the squared slope says
// how rough what was averaged away is, which goes into the width of the
// glitter instead of into shimmer.
//
// The foam is where the sideways throw of the water folds the surface over on
// itself, which is what a breaking wave is. It is kept from frame to frame on
// the water it was made on, and dies there over some seconds, so a whitecap
// leaves its lace down the back of the wave that has passed.

import * as THREE from '../../../vendor/three.module.js';

const G = 9.81;
/** How long before every wave is back where it began, in seconds. */
export const SEA_LOOP = 512;
/** How hard its crests are drawn up sharp: 0 is round, 1.5 about to fold. */
const THROW = 1.35;
/** And how far they are pushed over the way they run (see LEAN in shared/sea.js). */
const TIP = 0.45;
/** The way the wind sea runs: the middle of the swell's own fan (WAVES). */
export const SEA_WIND = [0.80, 0.60];

/**
 * The patches, in metres, and the band of wavelengths each one carries. The
 * bands meet end to end. `long` is where the first hands over to the swell.
 */
export function cascadesFor(n, count = 3) {
  const sizes = count === 2 ? [397, 47] : n >= 256 ? [977, 157, 27] : [641, 113, 21];
  const cut = count === 2 ? [9.4] : n >= 256 ? [27, 5.4] : [20.5, 4.2];
  return sizes.map((size, i) => ({
    size,
    top: i === 0 ? Infinity : cut[i - 1],
    low: i === sizes.length - 1 ? 0 : cut[i],
  }));
}

/** A repeatable pair of normally spread random numbers for a cell of a patch. */
function gauss(c, x, y, out) {
  let h = (Math.imul(x + 1, 374761393) + Math.imul(y + 1, 668265263) + Math.imul(c + 1, 2147483647)) | 0;
  h = Math.imul(h ^ (h >>> 13), 1274126177); h ^= h >>> 16;
  const a = ((h >>> 0) + 1) / 4294967297;
  h = Math.imul(h ^ (h >>> 15), 0x2c1b3c6d); h = Math.imul(h ^ (h >>> 12), 0x297a2d39); h ^= h >>> 15;
  const b = (h >>> 0) / 4294967296;
  const r = Math.sqrt(-2 * Math.log(a));
  out[0] = r * Math.cos(2 * Math.PI * b);
  out[1] = r * Math.sin(2 * Math.PI * b);
}

/** One over the integral of |cos(t/2)|^2s round the circle, by s. */
const SPREAD = (() => {
  const t = new Float64Array(321);
  for (let i = 0; i <= 320; i++) {
    const s = i / 10;
    let sum = 0;
    for (let k = 0; k < 256; k++) sum += Math.pow(Math.abs(Math.cos((k + 0.5) / 256 * Math.PI)), 2 * s);
    t[i] = 1 / (sum * 2 * Math.PI / 256);
  }
  return t;
})();

/**
 * How much of the sea's energy is in waves of this wavenumber and heading, in
 * m^4: what a wind of `U` metres a second has raised over `fetch` metres.
 */
export function seaSpectrum(kx, kz, U, fetch = 300000) {
  const k = Math.hypot(kx, kz);
  if (k < 1e-6) return 0;
  const w = Math.sqrt(G * k);
  // Never bigger waves than the wind can keep running (Pierson and Moskowitz).
  const wp = Math.max(22 * Math.cbrt((G * G) / (U * fetch)), (0.855 * G) / U);
  const alpha = 0.076 * Math.pow((U * U) / (fetch * G), 0.22);
  const sg = w <= wp ? 0.07 : 0.09;
  const r = Math.exp(-((w - wp) ** 2) / (2 * sg * sg * wp * wp));
  const S = (alpha * G * G) / w ** 5 * Math.exp(-1.25 * (wp / w) ** 4) * Math.pow(3.3, r);
  // Spread round the wind: tight for the big waves, nearly every way for the
  // small ones.
  const u = w / wp;
  let s = u < 1 ? 6.97 * Math.pow(u, 4.06) : 9.77 * Math.pow(u, -2.33 - 1.45 * ((U * wp) / G - 1.17));
  s = Math.min(16, Math.max(0.75, s));
  const c = (kx * SEA_WIND[0] + kz * SEA_WIND[1]) / k;
  const half = Math.sqrt(Math.max(0, (1 + c) / 2));
  const D = SPREAD[Math.round(s * 10)] * Math.pow(half, 2 * s);
  return S * (G / (2 * w)) / k * D;
}

/**
 * The starting amplitudes of every wave in every patch, side by side: h0(k)
 * and the conjugate of h0(-k), which is what the transform wants to hand.
 */
export function startingWaves(n, cascades, U) {
  const C = cascades.length;
  const data = new Float32Array(n * C * n * 4);
  const g = [0, 0];
  const amp = (c, x, y) => {
    const kx = (x < n / 2 ? x : x - n) * 2 * Math.PI / cascades[c].size;
    const kz = (y < n / 2 ? y : y - n) * 2 * Math.PI / cascades[c].size;
    const k = Math.hypot(kx, kz);
    if (k < 1e-6) return null;
    const len = (2 * Math.PI) / k;
    if (len >= cascades[c].top || len < cascades[c].low) return null;
    if (x === n / 2 || y === n / 2) return null;
    // The swell carries the long end of it: what is left there is only enough
    // to keep one crest from being the twin of the next.
    const t = Math.min(1, Math.max(0, (118 - len) / 74));
    const long = 0.03 + 0.97 * t * t * (3 - 2 * t);
    // The shortest of them are steeper than the tail of a JONSWAP has them
    // (Cox and Munk's photographs of glitter).
    const fine = 1 + 0.9 * Math.min(1, Math.max(0, (6 - len) / 5));
    const dk = (2 * Math.PI) / cascades[c].size;
    return 0.5 * Math.sqrt(seaSpectrum(kx, kz, U) * long * fine) * dk;
  };
  for (let c = 0; c < C; c++) {
    for (let y = 0; y < n; y++) {
      for (let x = 0; x < n; x++) {
        const mx = (n - x) % n, my = (n - y) % n;
        const a = amp(c, x, y);
        const b = amp(c, mx, my);
        const o = (y * n * C + c * n + x) * 4;
        if (a !== null) { gauss(c, x, y, g); data[o] = g[0] * a; data[o + 1] = g[1] * a; }
        if (b !== null) { gauss(c, mx, my, g); data[o + 2] = g[0] * b; data[o + 3] = -g[1] * b; }
      }
    }
  }
  return data;
}

/** The mean of the squared slope of the last (smallest) patch, off its waves. */
export function meanSlope2(data, n, cascades) {
  const c = cascades.length - 1;
  const d = (2 * Math.PI) / cascades[c].size;
  let sum = 0;
  for (let y = 0; y < n; y++) {
    for (let x = 0; x < n; x++) {
      const o = (y * n * cascades.length + c * n + x) * 4;
      const kx = (x < n / 2 ? x : x - n) * d, kz = (y < n / 2 ? y : y - n) * d;
      sum += (data[o] ** 2 + data[o + 1] ** 2 + data[o + 2] ** 2 + data[o + 3] ** 2) * (kx * kx + kz * kz);
    }
  }
  return sum;
}

/** The wind that raises a sea state, in metres a second. */
export function windOf(state, wx = null) {
  const blow = Math.max(3.2, 3.6 + state * 2.7);
  return Math.min(23, blow * Math.sqrt(Math.min(1.6, wx?.swell || 1)));
}

// --------------------------------------------------------------- the shaders

const QUAD_VERT = /* glsl */`
in vec3 position;
void main() { gl_Position = vec4(position.xy, 0.0, 1.0); }
`;
const HEAD = /* glsl */`
precision highp float;
precision highp int;
precision highp sampler2D;
`;

// Every wave moved on to this moment, and the eight things wanted of it packed
// two to a complex number (they are all real on the water, so each pair comes
// out of one transform, one in the real half and one in the imaginary).
const START_FRAG = /* glsl */`${HEAD}
uniform sampler2D uH0;
uniform int uN;
uniform float uSize[4];
uniform float uPhase;      // how far through SEA_LOOP the clock is, 0..1
const float TIP = ${TIP.toFixed(3)};
layout(location = 0) out vec4 o0;
layout(location = 1) out vec4 o1;
vec2 cmul(vec2 a, vec2 b) { return vec2(a.x * b.x - a.y * b.y, a.x * b.y + a.y * b.x); }
vec2 ci(vec2 a) { return vec2(-a.y, a.x); }
void main() {
  ivec2 p = ivec2(gl_FragCoord.xy);
  int c = p.x / uN;
  ivec2 m = ivec2(p.x - c * uN, p.y);
  vec4 h0 = texelFetch(uH0, p, 0);
  if (h0 == vec4(0.0)) { o0 = o1 = vec4(0.0); return; }
  vec2 k = vec2(m.x < uN / 2 ? m.x : m.x - uN, m.y < uN / 2 ? m.y : m.y - uN) * 6.28318530718 / uSize[c];
  float kl = max(length(k), 1e-5);
  // Every wave comes round a whole number of times in the loop, so the clock
  // can be wrapped and the sines never run out of float.
  float w = floor(sqrt(${G.toFixed(2)} * kl) * ${(SEA_LOOP / (2 * Math.PI)).toFixed(6)} + 0.5);
  float ph = 6.28318530718 * fract(w * uPhase);
  vec2 e = vec2(cos(ph), sin(ph));
  // Running down the wind: e^(i(kx - wt)).
  vec2 h1 = cmul(h0.xy, vec2(e.x, -e.y)), h2 = cmul(h0.zw, e);
  vec2 h = h1 + h2;
  vec2 kn = k / kl;
  vec2 ih = ci(h);
  // Thrown toward its crest, which sharpens it; and its crest thrown over the
  // way the wave is going (h1 runs along k and h2 back along it), which is
  // what gives a wave a long back and a short steep face.
  vec2 t = ih + (h1 - h2) * TIP;
  vec2 it = ci(t);
  vec2 Dx = t * kn.x, Dz = t * kn.y;
  vec2 Dxz = it * k.x * kn.y;
  vec2 sx = ih * k.x, sz = ih * k.y;
  vec2 Dxx = it * k.x * kn.x, Dzz = it * k.y * kn.y;
  o0 = vec4(Dx + ci(Dz), h + ci(Dxz));
  o1 = vec4(sx + ci(sz), Dxx + ci(Dzz));
}
`;

// One pass of the transform (Stockham): R shorter ones put together, along x
// or along y. Four at a time, so a patch of 256 is done in four passes a side.
const FFT_FRAG = /* glsl */`${HEAD}
uniform sampler2D uA;
uniform sampler2D uB;
uniform int uN;
uniform int uP;            // how long the ones being put together are
uniform bool uAcross;
layout(location = 0) out vec4 o0;
layout(location = 1) out vec4 o1;
vec4 tw(vec4 a, vec2 w) {
  return vec4(a.x * w.x - a.y * w.y, a.x * w.y + a.y * w.x, a.z * w.x - a.w * w.y, a.z * w.y + a.w * w.x);
}
void main() {
  ivec2 p = ivec2(gl_FragCoord.xy);
  int base = 0;
  int o;
  if (uAcross) { base = (p.x / uN) * uN; o = p.x - base; } else o = p.y;
  int T = uN / RADIX;
  int L = uP * RADIX;
  int at = o % L;
  int i = (o / L) * uP + (o % uP);
  float a = 6.28318530718 * float(at) / float(L);
  vec2 w1 = vec2(cos(a), sin(a));
  vec4 s0 = vec4(0.0), s1 = vec4(0.0);
  vec2 w = vec2(1.0, 0.0);
  for (int r = 0; r < RADIX; r++) {
    int j = i + r * T;
    ivec2 q = uAcross ? ivec2(base + j, p.y) : ivec2(p.x, j);
    s0 += tw(texelFetch(uA, q, 0), w);
    s1 += tw(texelFetch(uB, q, 0), w);
    w = vec2(w.x * w1.x - w.y * w1.y, w.x * w1.y + w.y * w1.x);
  }
  o0 = s0;
  o1 = s1;
}
`;

// Out of the transform and into what the sea is drawn from, a patch at a time.
const LAY_FRAG = /* glsl */`${HEAD}
uniform sampler2D uA;
uniform sampler2D uB;
uniform sampler2D uWas;    // this patch's slopes last time, for the foam on it
uniform int uN;
uniform int uC;
uniform float uThrow;      // how hard the crests are drawn up sharp
uniform float uFoamAt;     // how far the surface has to fold before it breaks
uniform float uFoamGain;
uniform float uFade;       // how much of the foam is left after this step
uniform float uSink;       // and how much of it has gone altogether
layout(location = 0) out vec4 oLift;
layout(location = 1) out vec4 oSlope;
void main() {
  ivec2 p = ivec2(gl_FragCoord.xy);
  ivec2 q = ivec2(p.x + uC * uN, p.y);
  vec4 a = texelFetch(uA, q, 0);
  vec4 b = texelFetch(uB, q, 0);
  float Jx = 1.0 + uThrow * b.z, Jz = 1.0 + uThrow * b.w, Jc = uThrow * a.w;
  float J = Jx * Jz - Jc * Jc;
  // The slope of the water as it stands once it has been thrown sideways.
  vec2 s = b.xy / max(vec2(Jx, Jz), vec2(0.35));
  float was = texelFetch(uWas, p, 0).w;
  float breaking = clamp((uFoamAt - J) * uFoamGain, 0.0, 1.0);
  float foam = max(breaking, was * uFade - uSink);
  oLift = vec4(a.x * uThrow, a.z, a.y * uThrow, J);
  oSlope = vec4(s, dot(s, s), clamp(foam, 0.0, 1.0));
}
`;

// The noise everything on the water is broken up by, and the pattern foam
// lies in, drawn once and read ever after. It used to be worked out afresh for
// every pixel of the sea, some forty times over.
//   r  four octaves of value noise, 32 cells across the tile
//   g  foam: the net of threads churned water leaves, big cells and small
//   b  foam close to: bubbles
//   a  a second noise, eight cells across, soft
const NOISE_FRAG = /* glsl */`${HEAD}
uniform float uRes;
out vec4 o;
float h1(vec2 p, float per, float s) {
  p = mod(p, per) + 1.0;
  uvec2 u = uvec2(p) * uvec2(1597334677u, 3812015801u) + uint(s * 7919.0);
  uint n = (u.x ^ u.y) * 1597334677u;
  n ^= n >> 15; n *= 2246822519u; n ^= n >> 13;
  return float(n) / 4294967295.0;
}
vec2 h2(vec2 p, float per, float s) { return vec2(h1(p, per, s), h1(p, per, s + 3.0)); }
// Noise off gradients, not heights: heights on a lattice show the lattice.
float lean(vec2 i, vec2 f, float per, float s) {
  float a = h1(i, per, s) * 6.28318530718;
  return dot(vec2(cos(a), sin(a)), f);
}
float vn(vec2 p, float per, float s) {
  vec2 i = floor(p), f = fract(p);
  vec2 u = f * f * f * (f * (f * 6.0 - 15.0) + 10.0);
  float n = mix(mix(lean(i, f, per, s), lean(i + vec2(1, 0), f - vec2(1, 0), per, s), u.x),
                mix(lean(i + vec2(0, 1), f - vec2(0, 1), per, s), lean(i + vec2(1, 1), f - vec2(1, 1), per, s), u.x), u.y);
  return 0.5 + n * 0.98;
}
float fbm(vec2 uv, float cells, float s) {
  float v = 0.0, a = 0.5;
  for (int i = 0; i < 4; i++) { v += a * vn(uv * cells, cells, s + float(i)); cells *= 2.0; a *= 0.5; }
  return v;
}
// How far it is to the nearest wall between two cells.
float wall(vec2 uv, float cells, float s) {
  vec2 p = uv * cells, n = floor(p), f = fract(p);
  vec2 mg = vec2(0.0), mr = vec2(0.0);
  float md = 8.0;
  for (int j = -1; j <= 1; j++) for (int i = -1; i <= 1; i++) {
    vec2 g = vec2(i, j);
    vec2 r = g + h2(n + g, cells, s) * 0.9 + 0.05 - f;
    float d = dot(r, r);
    if (d < md) { md = d; mr = r; mg = g; }
  }
  md = 8.0;
  for (int j = -2; j <= 2; j++) for (int i = -2; i <= 2; i++) {
    vec2 g = mg + vec2(i, j);
    vec2 r = g + h2(n + g, cells, s) * 0.9 + 0.05 - f;
    if (dot(mr - r, mr - r) > 1e-5) md = min(md, dot(0.5 * (mr + r), normalize(r - mr)));
  }
  return md;
}
void main() {
  vec2 uv = gl_FragCoord.xy / uRes;
  float n = fbm(uv, 32.0, 1.0);
  float soft = fbm(uv, 8.0, 9.0);
  // Stirred: nothing in churned water runs straight.
  vec2 w1 = vec2(fbm(uv, 6.0, 21.0), fbm(uv, 6.0, 33.0)) - 0.47;
  vec2 w2 = vec2(fbm(uv, 24.0, 45.0), fbm(uv, 24.0, 57.0)) - 0.47;
  vec2 q = uv + w1 * 0.16 + w2 * 0.030;
  float a = wall(q, 6.0, 71.0), b = wall(q + 0.37, 14.0, 83.0), c = wall(q + 0.71, 34.0, 95.0);
  float big = exp(-a * 9.0), mid = exp(-b * 6.5), sml = exp(-c * 4.5);
  float patches = fbm(uv + w1 * 0.1, 5.0, 101.0);
  float lace = big * 0.55 + mid * 0.42 + sml * 0.26 + (patches - 0.47) * 0.95 + (n - 0.47) * 0.35;
  float d = wall(uv + w2 * 0.02, 46.0, 111.0), e = wall(uv + 0.29, 90.0, 123.0);
  float bub = exp(-d * 4.0) * 0.6 + exp(-e * 3.2) * 0.4;
  o = vec4(n, lace, bub, soft);
}
`;

// ------------------------------------------------------------ the sea's maps

const TRI = (() => {
  const g = new THREE.BufferGeometry();
  g.setAttribute('position', new THREE.Float32BufferAttribute([-1, -1, 0, 3, -1, 0, -1, 3, 0], 3));
  g.boundingSphere = new THREE.Sphere(new THREE.Vector3(), 10);
  return g;
})();
const CAM = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1);

function pass(fragmentShader, uniforms, defines = {}) {
  const mat = new THREE.RawShaderMaterial({
    glslVersion: THREE.GLSL3, vertexShader: QUAD_VERT, fragmentShader, uniforms, defines,
    depthTest: false, depthWrite: false, blending: THREE.NoBlending,
  });
  const mesh = new THREE.Mesh(TRI, mat);
  mesh.frustumCulled = false;
  const scene = new THREE.Scene();
  scene.matrixWorldAutoUpdate = false;
  scene.add(mesh);
  return { mat, scene, u: uniforms };
}

/** Draw passes with the renderer put back exactly as it was found. */
function withRenderer(renderer, fn) {
  const target = renderer.getRenderTarget();
  const auto = renderer.autoClear;
  const shadow = renderer.shadowMap ? renderer.shadowMap.autoUpdate : false;
  renderer.autoClear = true;
  if (renderer.shadowMap) renderer.shadowMap.autoUpdate = false;
  try { fn(); } finally {
    renderer.autoClear = auto;
    if (renderer.shadowMap) renderer.shadowMap.autoUpdate = shadow;
    renderer.setRenderTarget(target);
  }
}

/**
 * Whether the graphics card has let go of the page, for now. Nothing asked of it then means
 * anything (every extension is "missing") and nothing drawn is drawn: whatever is made once
 * and kept has to wait until it is back.
 */
export function away(renderer) {
  try { return renderer.getContext().isContextLost() === true; } catch { return false; }
}

/** Whether this device can draw into the half-float pictures all this needs. */
function able(renderer) {
  try {
    const gl = renderer.getContext();
    if (typeof WebGL2RenderingContext !== 'undefined' && !(gl instanceof WebGL2RenderingContext)) return false;
    return !!(gl.getExtension('EXT_color_buffer_float') || gl.getExtension('EXT_color_buffer_half_float'));
  } catch { return false; }
}

const cardTexture = (renderer, tex) => {
  try { return renderer.properties.get(tex).__webglTexture || null; } catch { return null; }
};

/** The noise and foam tile, one for every sea there is. */
const NOISE = { rt: null, on: null, pass: null, size: 512 };
export function seaNoise() {
  if (!NOISE.rt) {
    NOISE.rt = new THREE.WebGLRenderTarget(NOISE.size, NOISE.size, {
      type: THREE.HalfFloatType, format: THREE.RGBAFormat, depthBuffer: false, stencilBuffer: false,
      wrapS: THREE.RepeatWrapping, wrapT: THREE.RepeatWrapping,
      minFilter: THREE.LinearMipmapLinearFilter, magFilter: THREE.LinearFilter, generateMipmaps: true,
    });
  }
  return NOISE.rt.texture;
}
/** Draw it, if this graphics context has not got it yet (or has lost it). */
export function bakeSeaNoise(renderer) {
  if (away(renderer)) return;
  const tex = seaNoise();
  const have = cardTexture(renderer, tex);
  if (have && have === NOISE.on) return;
  if (!able(renderer)) return;
  if (!NOISE.pass) NOISE.pass = pass(NOISE_FRAG, { uRes: { value: NOISE.size } });
  withRenderer(renderer, () => {
    renderer.setRenderTarget(NOISE.rt);
    renderer.render(NOISE.pass.scene, CAM);
  });
  NOISE.on = cardTexture(renderer, tex);
}

/** A patch of flat calm, for a sea whose maps have not been drawn yet. */
export const CALM = new THREE.DataTexture(new Uint8Array(4), 1, 1);
CALM.needsUpdate = true;

export class SeaFFT {
  /**
   * @param n      how fine each patch is: 128, or 256 on a strong machine
   * @param count  how many patches: three, or two for potato mode
   */
  constructor({ n = 128, count = 3, anisotropy = 4 } = {}) {
    this.n = n;
    this.cascades = cascadesFor(n, count);
    this.anisotropy = anisotropy;
    this.wind = 0;
    this.want = 8;
    this.last = null;
    this.flip = 0;
    this.rough = 0.02;   // the mean squared slope of the smallest patch
    this.dead = false;
    this.turns = 0;      // how many times it has been worked since it was built
    this.tries = 0;      // and how many times it has come out blank
    this.lift = this.cascades.map(() => CALM);
    this.slope = this.cascades.map(() => CALM);
  }

  /** What wind the sea is up to. The waves are laid out again when it changes. */
  setWind(U) { this.want = U; }

  build() {
    const { n } = this;
    const C = this.cascades.length;
    const work = () => new THREE.WebGLRenderTarget(n * C, n, {
      count: 2, type: THREE.HalfFloatType, format: THREE.RGBAFormat, depthBuffer: false, stencilBuffer: false,
      minFilter: THREE.NearestFilter, magFilter: THREE.NearestFilter, generateMipmaps: false,
    });
    this.work = [work(), work()];
    this.out = this.cascades.map(() => [0, 1].map(() => {
      const rt = new THREE.WebGLRenderTarget(n, n, {
        count: 2, type: THREE.HalfFloatType, format: THREE.RGBAFormat, depthBuffer: false, stencilBuffer: false,
        wrapS: THREE.RepeatWrapping, wrapT: THREE.RepeatWrapping,
        minFilter: THREE.LinearMipmapLinearFilter, magFilter: THREE.LinearFilter, generateMipmaps: true,
      });
      rt.textures[1].anisotropy = this.anisotropy;
      return rt;
    }));
    this.h0 = new THREE.DataTexture(new Float32Array(n * C * n * 4), n * C, n, THREE.RGBAFormat, THREE.FloatType);
    const sizes = [0, 1, 2, 3].map((i) => (this.cascades[i] ? this.cascades[i].size : 1));
    this.start = pass(START_FRAG, { uH0: { value: this.h0 }, uN: { value: n }, uSize: { value: sizes }, uPhase: { value: 0 } });
    this.steps = [];
    let p = 1;
    while (p < n) {
      const radix = n / p >= 4 ? 4 : 2;
      this.steps.push({ p, radix });
      p *= radix;
    }
    this.fft = {};
    for (const { radix } of this.steps) {
      this.fft[radix] ||= pass(FFT_FRAG, {
        uA: { value: null }, uB: { value: null }, uN: { value: n }, uP: { value: 1 }, uAcross: { value: true },
      }, { RADIX: radix });
    }
    this.lay = pass(LAY_FRAG, {
      uA: { value: null }, uB: { value: null }, uWas: { value: null }, uN: { value: n }, uC: { value: 0 },
      uThrow: { value: THROW }, uFoamAt: { value: 0.4 }, uFoamGain: { value: 2 }, uFade: { value: 1 }, uSink: { value: 0 },
    });
  }

  /**
   * The sea as it is at `time`, into the maps. Nothing is done when the clock
   * has not moved (a paused battle), or on a card that cannot (the maps stay
   * flat, and the swell and the wakes are the sea).
   */
  update(renderer, time) {
    // Lost while a battle was loading, this once read as a card that cannot do it,
    // and that battle had no waves on it but the swell (28 Dec 2026, an iPad).
    if (this.dead || away(renderer)) return;
    if (!this.work) {
      if (!able(renderer)) { this.dead = true; return; }
      this.build();
    }
    if (this.want !== this.wind) {
      this.wind = this.want;
      this.h0.image.data.set(startingWaves(this.n, this.cascades, this.wind));
      this.h0.needsUpdate = true;
      this.rough = meanSlope2(this.h0.image.data, this.n, this.cascades);
      this.last = null;
    }
    // A new graphics context (an iPad gives one back now and then) has none
    // of this on it: draw it again even if the clock is standing still.
    const card = cardTexture(renderer, this.slope[0]);
    if (this.last !== null && time === this.last && card) return;
    const dt = this.last === null ? 0 : Math.min(0.25, Math.max(0, time - this.last));
    this.last = time;
    withRenderer(renderer, () => {
      const draw = (ps, rt) => { renderer.setRenderTarget(rt); renderer.render(ps.scene, CAM); };
      this.start.u.uPhase.value = ((time % SEA_LOOP) + SEA_LOOP) % SEA_LOOP / SEA_LOOP;
      let [from, to] = this.work;
      draw(this.start, from);
      for (const across of [true, false]) {
        for (const { p, radix } of this.steps) {
          const f = this.fft[radix];
          f.u.uA.value = from.textures[0];
          f.u.uB.value = from.textures[1];
          f.u.uP.value = p;
          f.u.uAcross.value = across;
          draw(f, to);
          [from, to] = [to, from];
        }
      }
      const was = this.flip;
      this.flip ^= 1;
      const L = this.lay.u;
      L.uA.value = from.textures[0];
      L.uB.value = from.textures[1];
      this.cascades.forEach((c, i) => {
        L.uC.value = i;
        L.uWas.value = this.out[i][was].textures[1];
        // Foam: how readily each size of wave breaks, and how long the lace a
        // breaker leaves lies on the water. The ripples carry none.
        const [at, gain, life] = this.foamOf(i);
        L.uFoamAt.value = at;
        L.uFoamGain.value = gain;
        L.uFade.value = Math.exp(-dt / life);
        L.uSink.value = dt * 0.02;
        draw(this.lay, this.out[i][this.flip]);
        this.lift[i] = this.out[i][this.flip].textures[0];
        this.slope[i] = this.out[i][this.flip].textures[1];
      });
    });
    if (++this.turns === 8 && this.tries < 3 && this.blank(renderer)) {
      this.tries++;
      this.dispose();
    }
  }

  /**
   * Whether nothing has come of it: a card short of memory, or given back half
   * way through, can take every order and draw none of them, and the sea is then
   * the swell alone with nothing said. Looked at once, a few frames in, and built
   * again if so. A card that will not have its pictures read is taken at its word.
   */
  blank(renderer) {
    const N = 8, UNREAD = 0xfe01, got = new Uint16Array(N * N * 4).fill(UNREAD);
    try { renderer.readRenderTargetPixels(this.out[0][this.flip], 0, 0, N, N, got); } catch { return false; }
    // Its last figure is how the water is spread, one where it is flat: the other three are the lift.
    for (let i = 0; i < got.length; i++) if (i % 4 < 3 && (got[i] & 0x7fff)) return false;
    return true;
  }

  foamOf(i) {
    // The big waves say where the sea is breaking and the short ones on their
    // backs say what the breaking looks like: the sea shader multiplies the
    // two, so a whitecap has the short sea's shape and not one round blot.
    if (i === 0) return [0.90, 5.5, 5];
    if (i === 1 && this.cascades.length > 2) return [0.92, 4.5, 2.4];
    return [-9, 1, 1];
  }

  dispose() {
    for (const rt of [...(this.work || []), ...(this.out || []).flat()]) rt.dispose();
    this.h0?.dispose();
    for (const ps of [this.start, this.lay, ...Object.values(this.fft || {})]) ps?.mat.dispose();
    this.work = null;
    this.out = null;
    this.lift = this.cascades.map(() => CALM);
    this.slope = this.cascades.map(() => CALM);
    this.last = null;
    this.wind = 0;
    this.turns = 0;
  }
}
