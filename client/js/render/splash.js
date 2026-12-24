// Shell and bomb splashes: the water a round throws up when it misses, and the
// swell that runs out from it.
//
// Played from film, as the explosions are (explosion.js). Each kind was
// simulated once as water (build/splash-sim.c): a few million drops thrown out
// of the sea, held back by the air and dragging it with them, so a column goes
// up in ropes, hangs, sheds its veils and falls back into the sea because that
// is what the water did, and a small one is quick and a great one slow because
// time runs as the root of the height. The film says how thick the water is at
// every point and how it takes the light from each side, and it is lit here by
// whatever sun the battle has.
//
//   shell   a crown flung out low, then a sheaf of jets nearly straight up
//   bomb    burst just under: a fan of tongues, narrow at its foot
//   charge  the sea domes up white, and the gas breaks through it in plumes
//
// It is the one effect in a naval action a captain reads for *information* --
// how far off the salvo fell, and whether it was straddling -- so it stands
// upright in the world where the round went in, and from an aeroplane or a
// masthead it is the same splash filmed from overhead, laid on the sea.
//
// Everything here is driven off one number: the bore of the gun that fired.
//
//   bore     column      who fires it
//   127 mm    ~20 m      a destroyer's 5-inch
//   203 mm    ~35 m      a heavy cruiser's 8-inch
//   356 mm    ~63 m      a King George V's 14-inch
//   460 mm    ~83 m      Yamato
//
// Which is about right: a 5-inch splash is a spout you can lose in the swell
// and an 18-inch splash is taller than the ship that fired it, which is what
// made spotting the fall of shot possible at all.

import * as THREE from '../../../vendor/three.module.js';
import { noiseTexture, SKIES, SPRAY_TINT } from './muzzleblast.js';
import { filmScale, filmUniforms, litBy } from './explosion.js';

const G = 9.81;
// Splashes standing at once: a fleet action's salvoes and a strafing run's spouts.
const CARDS = 420;
const PUFFS = 700;
const DROPS = 1400;

/** The reference bore all the scaling hangs off: a 5-inch destroyer gun. */
const REF_BORE = 127;

/**
 * How big a splash a bore throws.
 *
 * Height goes up a little faster than the bore because the shell's mass goes
 * up as its cube, and the water thrown is mass times velocity; the exponents
 * are fitted to the four figures in the table above rather than derived, which
 * is honest about what they are.
 */
export function splashSize(bore = REF_BORE) {
  const k = Math.max(0.35, bore / REF_BORE);
  return {
    height: 23 * Math.pow(k, 1.12),
    // A splash is a *mass* of water, not a spout: the column that comes up off
    // a heavy shell is nearly half as wide as it is tall, boiling outwards as
    // it rises. A narrow spike is what a stone dropped in a pond does.
    radius: 5.4 * Math.pow(k, 1.02),
  };
}

// ---- the film, fetched once and shared by every scene ----------------------

// The two shells are on one set of sheets, side by side, and the bomb and the
// depth charge on another, so all that is up is two draws.
const REELS = ['shells', 'blasts'];
const REEL_OF = { shellA: [0, 0], shellB: [0, 1], bomb: [1, 0], charge: [1, 1] };
export const film = { u: null, meta: null, ready: false, loading: false, queue: [] };

function reelUniforms() {
  if (film.u) return film.u;
  const blank = (v) => { const t = new THREE.DataTexture(new Uint8Array([v, v, v, 255]), 1, 1); t.needsUpdate = true; return t; };
  film.u = REELS.map(() => ({ uA: { value: blank(0) }, uB: { value: blank(128) }, uT: { value: blank(0) }, uM: { value: blank(128) } }));
  return film.u;
}

/** Fetch it, `scale` of its detail. The first scene to ask decides; see loadFilm in explosion.js. */
function loadReels(scale) {
  if (film.loading || typeof Image === 'undefined' || typeof document === 'undefined') return;
  film.loading = true;
  import('./splashFilm.data.js').then(async ({ FILM, SHEETS }) => {
    const u = reelUniforms();
    await Promise.all(REELS.flatMap((r, i) => ['a', 'b', 't', 'm'].map(async (s) => {
      const img = new Image();
      img.src = SHEETS[r][s];
      await img.decode();
      let src = img;
      if (scale < 1 && s !== 'm') {
        src = document.createElement('canvas');
        src.width = Math.round(img.width * scale);
        src.height = Math.round(img.height * scale);
        src.getContext('2d').drawImage(img, 0, 0, src.width, src.height);
      }
      const t = new THREE.Texture(src);
      t.colorSpace = THREE.NoColorSpace;
      t.minFilter = s === 'm' ? THREE.LinearFilter : THREE.LinearMipmapLinearFilter;
      t.magFilter = THREE.LinearFilter;
      t.generateMipmaps = s !== 'm';
      t.needsUpdate = true;
      film.queue.push([u[i][`u${s.toUpperCase()}`], t]);
    })));
    film.meta = FILM;
    film.queue.push(null);
  }).catch((e) => { console.warn('splash film', e); });
}

/** Hand the graphics card the next sheet, one a frame, so no shot waits for them. */
function pump() {
  if (!film.queue.length) return;
  const q = film.queue.shift();
  if (q === null) { film.ready = true; return; }
  q[0].value.dispose();
  q[0].value = q[1];
}

const REEL_VERT = /* glsl */`
attribute vec4 iP;   // where it stands on the sea, and the frame it is on
attribute vec4 iA;   // half its width, its height, how solid, which film on the sheet (and its sign: mirrored)
attribute vec4 iB;   // how far its top leans (x, z), seed, age over life
attribute vec2 iC;   // 1 seen from overhead, laid on the sea; how much of the burst's smoke is in it
uniform vec3 uSunDir;
varying vec2 vUv;
flat varying vec4 vA;   // frame, column of the sheet, how solid, lying
flat varying vec4 vB;   // seed, age, dirt, height
flat varying vec3 vSun; // along its right, up, and out of it at the eye
#include <common>
#include <fog_pars_vertex>
#include <logdepthbuf_pars_vertex>
void main() {
  float side = sign(iA.w);
  vec2 q = vec2(position.x * 2.0, position.y + 0.5);
  vec3 p = iP.xyz;
  if (iC.x > 0.5) {
    // Its lit side to the sun, and turned off that by its seed so no two lie alike.
    float turn = atan(uSunDir.z, uSunDir.x) + (side < 0.0 ? 3.14159 : 0.0) + (fract(iB.z * 7.31) - 0.5) * 1.3;
    float c = cos(turn), s = sin(turn);
    vec2 r = vec2(q.x, position.y * 2.0);
    p.xz += vec2(c * r.x * side + s * r.y, s * r.x * side - c * r.y) * iA.x;
    p.xz += iB.xy * 0.3;
    vUv = vec2(q.x * 0.5 + 0.5, q.y);
    vSun = vec3((c * uSunDir.x + s * uSunDir.z) * side, uSunDir.y, 0.0);
  } else {
    // Upright, and turned about its own foot to face the eye.
    vec2 to = cameraPosition.xz - iP.xz;
    to /= max(length(to), 1e-3);
    vec2 rt = vec2(to.y, -to.x);
    p.xz += rt * q.x * iA.x;
    p.y += q.y * iA.y;
    p.xz += iB.xy * q.y * sqrt(q.y);
    vUv = vec2(q.x * side * 0.5 + 0.5, q.y);
    vSun = vec3(dot(uSunDir.xz, rt) * side, uSunDir.y, dot(uSunDir.xz, to));
  }
  vec4 mvPosition = viewMatrix * vec4(p, 1.0);
  // Toward the eye along the line of sight, so the waves it stands among do
  // not rule a line across it; the same place on the screen.
  float cd = length(mvPosition.xyz);
  mvPosition.xyz *= 1.0 - min(iA.x * 0.22 + 0.6, cd * 0.4) / max(cd, 1e-3);
  vA = vec4(iP.w, abs(iA.w) - 1.0, iA.z * smoothstep(0.15, 0.9, cd / max(iA.x, 1.0)), iC.x);
  vB = vec4(iB.z, iB.w, iC.y, iA.y);
  gl_Position = projectionMatrix * mvPosition;
  #include <logdepthbuf_vertex>
  #include <fog_vertex>
}`;

const REEL_FRAG = /* glsl */`
uniform sampler2D uA, uB, uT, uM, uCurl;
uniform vec3 uSun, uSky, uGround;   // on a white wall, over pi
uniform vec4 uFilm;                 // columns and rows of a film on its sheet, frames, furthest move
varying vec2 vUv;
flat varying vec4 vA;
flat varying vec4 vB;
flat varying vec3 vSun;
#include <common>
#include <fog_pars_fragment>
#include <logdepthbuf_pars_fragment>
vec2 cell(float f, vec2 uv) {
  float row = floor(f / uFilm.x + 0.001);
  uv = clamp(uv, 0.006, 0.994);
  return vec2((f - row * uFilm.x + uv.x + vA.y * uFilm.x) / (uFilm.x * 2.0), 1.0 - (row + 1.0 - uv.y) / uFilm.y);
}
void main() {
  #include <logdepthbuf_fragment>
  vec2 uv = vUv;
  float f0 = floor(vA.x), k = vA.x - f0, f1 = min(f0 + 1.0, uFilm.z - 1.0);
  vec2 per = vec2(1.0 / (uFilm.x * 2.0), 1.0 / uFilm.y);
  vec2 dx = dFdx(uv) * per, dy = dFdy(uv) * per;
  vec3 n1 = texture2D(uCurl, uv * vec2(1.7, 1.1) + vB.x * 7.0).rgb;
  vec3 n2 = texture2D(uCurl, uv * vec2(6.1, 3.7) + n1.xy * 0.1 - vB.x * 3.0).rgb;
  vec3 A;
  float lit, sky, heavy;
  if (vA.w > 0.5) {
    A = mix(textureGrad(uT, cell(f0, uv), dx, dy).rgb, textureGrad(uT, cell(f1, uv), dx, dy).rgb, k);
    A.yz *= A.yz;
    // The light straight down it takes alike all over; what shows its heaps
    // and the hollows between is the light across it.
    sky = 0.75 * A.z; heavy = 0.5;
    lit = mix(A.z, 0.35 + 0.65 * A.z, max(vSun.y, 0.0)) * 0.72;
  } else {
    uv += (n2.xy - 0.5) * vec2(0.012, 0.007);
    // Between one frame and the next everything is carried along the way it was going.
    vec2 mv = (textureGrad(uM, cell(f0, uv), dx, dy).xy - 0.50196) * 2.0 * uFilm.w;
    vec2 c0 = cell(f0, uv - mv * k), c1 = cell(f1, uv + mv * (1.0 - k));
    A = mix(textureGrad(uA, c0, dx, dy).rgb, textureGrad(uA, c1, dx, dy).rgb, k);
    if (A.r < 0.01) discard;
    vec3 B = mix(textureGrad(uB, c0, dx, dy).rgb, textureGrad(uB, c1, dx, dy).rgb, k);
    A.yz *= A.yz; B.xy *= B.xy;
    sky = A.y; heavy = B.z;
    // Off whichever side the sun is on; and from behind it the thin of the
    // spray is brighter than any of it, as water throws light on ahead.
    vec3 w = vSun * vSun;
    lit = w.x * (vSun.x > 0.0 ? B.r : B.g) + w.y * (vSun.y > 0.0 ? A.y : 0.0)
        + w.z * (vSun.z > 0.0 ? A.z : 0.14 + 1.15 * pow(1.0 - A.r, 1.3));
  }
  if (A.r < 0.01) discard;
  // Its edges are drops and not a skin: the thin of it is broken up finer than the film has it.
  float edge = 4.0 * A.r * (1.0 - A.r), n = n1.r * 0.4 + n2.g * 0.6;
  float a = clamp(A.r + (n - 0.5) * 0.85 * edge, 0.0, 1.0);
  // At the last it goes thin places first, never as one pale shape.
  float gone = smoothstep(0.62, 1.0, vB.y), tau = -log(1.0 - min(a, 0.992));
  a = 1.0 - exp(-tau * exp(-4.5 * gone * (0.5 + 1.1 * (1.0 - n))) * (1.0 - smoothstep(0.9, 1.0, vB.y)));
  if (vA.w < 0.5) {
    // Its foot is round and torn: higher at the sides than in the middle, as
    // a ring of broken water stands, and never ruled along the sea. And it
    // is through before the picture's own edge.
    float out1 = abs(uv.x * 2.0 - 1.0), foot = uv.y * vB.w;
    float base = min(0.075 * vB.w, 7.0) * (out1 * out1 * 0.75 + (n1.r - 0.42) * 1.3 + (n2.g - 0.5) * 0.3);
    a *= smoothstep(base - 0.022 * vB.w, base + 0.03 * vB.w, foot);
    a *= 1.0 - smoothstep(0.80, 0.99, out1 + (n - 0.5) * 0.3);
  } else {
    a *= 1.0 - smoothstep(0.78, 0.98, length(uv * 2.0 - 1.0) + (n - 0.5) * 0.3);
  }
  a *= vA.z;
  if (a < 0.004) discard;
  float relief = 0.86 + 0.28 * (n1.b * 0.4 + n2.b * 0.6);
  vec3 light = uSun * (0.08 + 0.95 * lit) * relief + uSky * (0.40 + 0.46 * sky + 0.14 * A.z) * relief + uGround * 0.35 * (1.0 - sky);
  // White water; where it is thick and low still a little of the sea's own
  // green in its shade, and a bomb's is fouled with its smoke.
  vec3 body = mix(vec3(0.90, 0.92, 0.93), vec3(0.76, 0.85, 0.87), heavy * (1.0 - lit) * 0.7);
  body *= mix(vec3(1.0), vec3(0.50, 0.48, 0.46), vB.z * smoothstep(0.35, 0.75, n1.g * 0.6 + n2.r * 0.4) * A.r);
  // Under a low red sun white water is pale and not sand, as the crests round
  // it are; and by night it is a grey shape and no lamp.
  float lum = dot(light, vec3(0.3, 0.55, 0.15));
  light = mix(vec3(lum), light, 0.35) * mix(0.55, 1.0, smoothstep(0.15, 0.68, dot(uSun, vec3(0.3, 0.55, 0.15)) + max(uSun.r - uSun.b, 0.0)));
  gl_FragColor = vec4(body * light, 1.0);
  #include <tonemapping_fragment>
  #include <colorspace_fragment>
  #include <fog_fragment>
  gl_FragColor = vec4(gl_FragColor.rgb * a, a);
}`;

/** One reel's pool: every splash of its two films in one draw, furthest first. */
function reelMesh(scene, uniforms) {
  const g = new THREE.InstancedBufferGeometry();
  g.setAttribute('position', new THREE.Float32BufferAttribute([-0.5, -0.5, 0, 0.5, -0.5, 0, 0.5, 0.5, 0, -0.5, 0.5, 0], 3));
  g.setIndex([0, 1, 2, 0, 2, 3]);
  const at = [['iP', 4], ['iA', 4], ['iB', 4], ['iC', 2]].map(([n, w]) => {
    const a = new THREE.InstancedBufferAttribute(new Float32Array(CARDS * 2 * w), w);
    a.setUsage(THREE.DynamicDrawUsage);
    g.setAttribute(n, a);
    return a;
  });
  // One of no size is always drawn, so the film and its shader are on the
  // graphics card before the first round falls.
  at[1].array[3] = 1;
  g.instanceCount = 1;
  const mat = new THREE.ShaderMaterial({
    vertexShader: REEL_VERT, fragmentShader: REEL_FRAG, uniforms,
    fog: true, transparent: true, depthWrite: false, side: THREE.DoubleSide,
    blending: THREE.CustomBlending, blendEquation: THREE.AddEquation,
    blendSrc: THREE.OneFactor, blendDst: THREE.OneMinusSrcAlphaFactor,
    blendSrcAlpha: THREE.OneFactor, blendDstAlpha: THREE.OneMinusSrcAlphaFactor,
  });
  const mesh = new THREE.Mesh(g, mat);
  mesh.frustumCulled = false;
  mesh.matrixAutoUpdate = false;
  mesh.renderOrder = 3;
  mesh.userData.alwaysDraw = true;
  scene.add(mesh);
  return { g, at, mat, mesh, live: [] };
}

/**
 * Spray and white water, as cards that face the eye.
 *
 * Two kinds share the one vertex stage. A drop is drawn out along the way it
 * is going across the screen -- water in flight is a streak, never a dot --
 * and a puff of white water is a soft card with no outline of its own: its
 * shape is a threshold walked through noise, so its edge is torn and ragged
 * and it comes apart into holes as it ages, which is what spray does and what
 * a lit ball of geometry, however knobbled, never did.
 */
const CARD_VERT = /* glsl */`
attribute vec4 iPos;     // where, and its half-width
attribute vec4 iShape;   // height over width, opacity, seed, how far through its life
attribute vec3 iVel;     // which way it is going, for a streak
uniform float uStretch;  // how many seconds of its flight a streak is drawn
uniform float uFogDensity;
varying vec2 vUv;
varying vec4 vShape;
varying float vFog;
varying float vThin;
varying float vAspect;

void main() {
  vUv = position.xy * 2.0;
  vShape = iShape;
  vec4 mv = viewMatrix * vec4(iPos.xyz, 1.0);
  vec3 vv = (viewMatrix * vec4(iVel, 0.0)).xyz;
  float depth = min(mv.z, -0.5);
  vec2 sv = vv.xy - mv.xy * (vv.z / depth);
  float sl = length(sv) * uStretch;
  vec2 ax = sl > 1e-4 ? normalize(sv) : vec2(0.0, 1.0);
  vec2 pe = vec2(-ax.y, ax.x);
  float R = iPos.w;
  // Never less than about a pixel, and thinned in proportion rather than
  // left to sparkle as it crosses the pixel grid.
  float least = 0.0018 * -depth / projectionMatrix[1][1];
  vThin = R < least ? (R * R) / (least * least) : 1.0;
  R = max(R, least);
  float along = R * iShape.x + 0.5 * sl;
  vAspect = along / R;
  mv.xy += ax * (position.y * 2.0 * along) + pe * (position.x * 2.0 * R);
  // Not cut off by the eye going into it.
  vThin *= smoothstep(0.4 * R, 2.0 * R + 0.8, -mv.z);
  float fd = uFogDensity * length(mv.xyz);
  vFog = 1.0 - exp(-fd * fd);
  gl_Position = projectionMatrix * mv;
}
`;

const CARD_FRAG = /* glsl */`
uniform sampler2D uNoise;
uniform vec3 uSunCol;
uniform vec3 uSkyCol;
uniform vec3 uFogColor;
uniform vec3 uTint;
uniform float uSunUp;
varying vec2 vUv;
varying vec4 vShape;
varying float vFog;
varying float vThin;
varying float vAspect;

float vn(vec3 x) {
  vec3 p = floor(x);
  vec3 f = fract(x);
  f = f * f * (3.0 - 2.0 * f);
  vec2 uv = p.xy + vec2(37.0, 17.0) * p.z + f.xy;
  vec2 rg = texture2D(uNoise, (uv + 0.5) / 256.0).xy;
  return mix(rg.x, rg.y, f.z);
}

void main() {
  vec2 p = vUv;
  float seed = vShape.z;
  float k = vShape.w;
  float a;
  float lit;
#ifdef DROP
  // A drop, or a little clot of them: a streak bright at its head and
  // tapering off behind, frayed along its length.
  float across = 1.0 - smoothstep(0.15, 1.0, abs(p.x));
  float along = 1.0 - smoothstep(0.35, 1.0, abs(p.y));
  float head = 0.45 + 0.55 * smoothstep(-0.9, 0.7, p.y);
  float fray = vn(vec3(p.x * 2.5 + seed * 41.0, p.y * vAspect * 1.5 + seed * 13.0, seed * 7.0));
  a = across * along * head * (0.55 + 0.7 * fray);
  lit = 0.95 + 0.1 * fray;
#else
  // White water: thrown, torn and blowing apart.
  float r = length(p);
  vec3 s3 = vec3(p * 1.35 + seed * 37.0, seed * 9.0 + k * 1.2);
  float f1 = vn(s3);
  float f2 = vn(s3 * 2.3 + vec3(3.3, 1.7, 0.0));
  float f3 = vn(vec3(p.x * 6.5 + seed * 11.0, p.y * 3.0 - k * 2.4, seed * 5.0 + 2.0));
  float f = f1 * 0.52 + f2 * 0.3 + f3 * 0.18;
  // The edge is the noise, not a circle: a soft falloff pushed in and out by
  // the coarse octaves so no two are the same shape and none is round.
  float f4 = vn(vec3(p * 4.2 + seed * 23.0, seed * 3.0 + k * 0.8));
  float edge = r + (f1 - 0.5) * 1.1 + (f2 - 0.5) * 0.5 + (f4 - 0.5) * 0.35;
  float env = 1.0 - smoothstep(0.22, 0.85, edge);
  // Torn apart as it goes: the threshold climbs through the noise, so the
  // thin places open into holes first and it ends as threads and nothing.
  float thr = 0.26 + 0.55 * k;
  float body = smoothstep(thr - 0.1, thr + 0.18, f * 0.8 + f4 * 0.2 + (1.0 - r) * 0.25);
  // And under the body a faint haze of what it is shedding.
  float haze = 0.22 * (1.0 - k) * env;
  a = max(env * body, haze) * (0.8 + 0.35 * f3);
  // Lit from above, and darker where it is thick: it has some body to it,
  // rather than being flat white paper.
  lit = mix(0.8, 1.06, smoothstep(-0.8, 0.9, p.y + (f2 - 0.5) * 0.6))
      * mix(1.0, 0.86, smoothstep(0.55, 0.95, env * body));
#endif
  a *= vShape.y * vThin;
  if (a < 0.003) discard;
  vec3 sun = mix(uSunCol, vec3(dot(uSunCol, vec3(0.333))), 0.5);
  vec3 col = uTint * (uSkyCol * 1.2 + sun * (0.62 + 0.38 * uSunUp)) * lit * 1.1;
  col = mix(col, uFogColor, vFog);
  gl_FragColor = vec4(col * a, a);
}
`;

/** One pool of cards, puffs or drops, drawn in one call. */
function cardMesh(scene, count, uniforms, drop) {
  const geo = new THREE.InstancedBufferGeometry();
  geo.setAttribute('position', new THREE.Float32BufferAttribute(
    [-0.5, -0.5, 0, 0.5, -0.5, 0, 0.5, 0.5, 0, -0.5, 0.5, 0], 3));
  geo.setIndex([0, 1, 2, 0, 2, 3]);
  const attr = (name, n) => {
    const a = new THREE.InstancedBufferAttribute(new Float32Array(count * n), n);
    a.setUsage(THREE.DynamicDrawUsage);
    geo.setAttribute(name, a);
    return a;
  };
  const out = { pos: attr('iPos', 4), shape: attr('iShape', 4), vel: attr('iVel', 3), geo };
  geo.instanceCount = 0;
  const mat = new THREE.ShaderMaterial({
    vertexShader: CARD_VERT,
    fragmentShader: CARD_FRAG,
    defines: drop ? { DROP: 1 } : {},
    uniforms: { ...uniforms, uStretch: { value: drop ? 0.07 : 0.14 } },
    transparent: true,
    depthWrite: false,
    side: THREE.DoubleSide,
    blending: THREE.CustomBlending,
    blendSrc: THREE.OneFactor,
    blendDst: THREE.OneMinusSrcAlphaFactor,
    blendSrcAlpha: THREE.OneFactor,
    blendDstAlpha: THREE.OneMinusSrcAlphaFactor,
  });
  mat.toneMapped = false;
  out.mat = mat;
  out.mesh = new THREE.Mesh(geo, mat);
  out.mesh.frustumCulled = false;
  out.mesh.renderOrder = drop ? 4 : 3;
  scene.add(out.mesh);
  return out;
}

/** Hand the first `n` written cards of a pool to the GPU. */
function flush(c, n) {
  c.geo.instanceCount = n;
  c.mesh.visible = n > 0;
  if (!n) return;
  for (const [a, w] of [[c.pos, 4], [c.shape, 4], [c.vel, 3]]) {
    a.clearUpdateRanges();
    a.addUpdateRange(0, n * w);
    a.needsUpdate = true;
  }
}

/**
 * How each kind of thing that goes into the sea throws it up: which film of
 * it, how tall and wide against what a shell of the same bore throws, the
 * tallest there is of it, how much comes down on a ship beside it (`drops`),
 * and how foul with smoke it is (`dirt`).
 *
 *   shell  a tall narrow sheaf of jets over a low crown
 *   bomb   a fan of tongues
 *   dc     the sea heaving up white first, then plumes bursting up out of it
 *   torp   a tall column standing against a ship's side
 *   drop   a torpedo going in off a low run: low, and thrown forward
 */
const KINDS = {
  shell: { film: 'shell', tall: 1, wide: 1, drops: 1, dirt: 0.05 },
  bomb: { film: 'bomb', tall: 0.85, wide: 1.2, drops: 1.4, maxH: 70, dirt: 0.42 },
  dc: { film: 'charge', tall: 0.6, wide: 1.15, drops: 1.8, maxH: 45, dirt: 0.12 },
  torp: { film: 'bomb', tall: 1, wide: 1, narrow: 0.72, drops: 1.2, maxH: 70, dirt: 0.3 },
  drop: { film: 'shell', tall: 0.5, wide: 0.8, broad: 1.3, throw: 0.35, drops: 0.6, maxH: 25, dirt: 0 },
  // A sea broken against her bow: low and wide, thrown out and back along her
  // side rather than up, with no column in the middle of it. It goes up as
  // torn sheets of white water (see sheet).
  bow: { tall: 0.5, wide: 1.6, drops: 0, maxH: 22, ring: 0, sheets: 14 },
  // Her bow coming down out of the air onto the back of a sea: a slab of
  // water flung out on both sides of her, wider than it is high.
  slam: { tall: 0.42, wide: 2.1, drops: 0, maxH: 18, ring: 0, sheets: 18 },
};

const rnd = (a, b) => a + Math.random() * (b - a);

export class Splashes {
  /**
   * `intensity` is the graphics quality dial the rest of the effects use: it
   * thins the spray on a slow machine and picks how fine the film is, never
   * whether a splash is drawn, because the column carries the information.
   */
  constructor(scene, intensity = 1) {
    this.scene = scene;
    this.intensity = intensity;
    // The waves a splash throws, when there is a sea to write them into (see
    // SplashRings in wakefield.js).
    this.waves = null;

    // The splashes themselves.
    this.lamps = null;
    this.lit = {
      uSunDir: { value: new THREE.Vector3(0.4, 0.7, 0.5).normalize() },
      uSun: { value: new THREE.Color(0.7, 0.65, 0.58) },
      uSky: { value: new THREE.Color(0.35, 0.39, 0.43) },
      uGround: { value: new THREE.Color(0.08, 0.10, 0.11) },
      uFilm: { value: new THREE.Vector4(8, 6, 48, 0.15) },
      uCurl: filmUniforms().uCurl,
    };
    // What litBy reads (explosion.js).
    this.mat = { uniforms: this.lit };
    const reels = reelUniforms();
    this.reels = REELS.map((_, i) => reelMesh(scene, { ...THREE.UniformsUtils.clone(THREE.UniformsLib.fog), ...this.lit, ...reels[i] }));
    this.cards = [];
    loadReels(filmScale({ particles: intensity }));

    // White water thrown off a ship, and the water that comes down on her
    // deck: cards, one draw call each, lit by the sky (see setAtmosphere).
    this.noise = noiseTexture();
    this.fogColor = new THREE.Color(0, 0, 0);
    this.cardU = {
      uNoise: { value: this.noise },
      uSunCol: { value: new THREE.Color() },
      uSkyCol: { value: new THREE.Color() },
      uFogColor: { value: this.fogColor },
      uFogDensity: { value: 0 },
      uTint: { value: new THREE.Color(...SPRAY_TINT) },
      uSunUp: { value: 0.75 },
    };
    this.puffCards = cardMesh(scene, PUFFS, this.cardU, false);
    this.dropCards = cardMesh(scene, DROPS, this.cardU, true);
    this.setAtmosphere({});
    this.puffFree = [];
    for (let i = PUFFS - 1; i >= 0; i--) this.puffFree.push(i);
    this.puffs = [];

    // The spray: it is falling water, drawn as the streaks it makes.
    this.dropPos = new Float32Array(DROPS * 3);
    this.dropSize = new Float32Array(DROPS);
    this.dropAlpha = new Float32Array(DROPS);
    // The sea under each where it was thrown, which is where it goes back in.
    this.dropBase = new Float32Array(DROPS);
    this.dropVel = new Float32Array(DROPS * 3);
    this.dropLife = new Float32Array(DROPS);
    this.dropFree = [];
    for (let i = DROPS - 1; i >= 0; i--) this.dropFree.push(i);
    this.dropsLive = [];
  }

  /**
   * The hour and the cloud, as the gun smoke and the spray off the ships have
   * them (see MuzzleBlasts.setAtmosphere): white water is lit by the sky.
   */
  setAtmosphere({ preset = 'day', overcast = 0, sunDir = null } = {}) {
    const k = SKIES[preset] || SKIES.day;
    const u = this.cardU;
    const sun = new THREE.Color(...k.sun);
    const sky = new THREE.Color(...k.sky);
    const flat = (sun.r + sun.g + sun.b) / 3;
    const grey = (sky.r + sky.g + sky.b) / 3 + flat * 0.4;
    u.uSunCol.value.copy(sun).multiplyScalar(1 - 0.85 * overcast);
    u.uSkyCol.value.copy(sky).lerp(new THREE.Color(grey, grey, grey + flat * 0.02), overcast);
    if (sunDir) u.uSunUp.value = Math.min(1, Math.max(0, sunDir.y / (sunDir.length() || 1)));
  }

  /**
   * Where the sea stands at a point. A splash goes up out of the water that is
   * there, which in a heavy sea is metres above or below the mean -- stood on
   * nought, a splash in a trough hung in the air and one on a crest was
   * buried in it.
   */
  seaY(x, z) {
    return this.sea ? this.sea.heightAt(x, z) : 0;
  }

  /** The sea the waves go into. See SplashRings. */
  setWaves(waves) { this.waves = waves; }

  /**
   * Where the ships are, as a function handing back the ship views: a splash
   * is kept to her side, and the water it throws comes aboard her (see
   * refreshHulls).
   */
  setHulls(fn) { this.hullSource = fn; }

  /** The sea, to tell when a wave is higher than a deck. */
  setSea(ocean) { this.sea = ocean; }

  /**
   * A sea higher than her deck edge comes aboard: wherever a crest stands over
   * the gunwale it breaks across the deck in white water. Sampled down both
   * sides of every hull near enough to see it, a few times a second.
   */
  overtop(dt) {
    if (!this.sea || !this._hulls || !this._hulls.length) return;
    this.overClock = (this.overClock || 0) - dt;
    if (this.overClock > 0) return;
    this.overClock = 0.18;
    const v = this._ov || (this._ov = new THREE.Vector3());
    let budget = 6;
    for (const h of this._hulls) {
      for (let k = 0; k < 7 && budget > 0; k++) {
        const lz = (k / 6 - 0.5) * 1.8 * h.L;
        for (const side of [-1, 1]) {
          const lx = side * this.halfBeam(h, lz);
          v.set(lx, h.deck, lz).applyMatrix4(h.mw);
          const sea = this.sea.heightAt(v.x, v.z);
          if (sea > v.y + 0.15 && Math.random() < 0.7) {
            budget--;
            // A little in from the edge, which is where it lands.
            const w = (this._ow || (this._ow = new THREE.Vector3())).set(lx * 0.6, h.deck, lz).applyMatrix4(h.mw);
            this.deckSplash(w.x, w.y, w.z, Math.min(3, 0.8 + (sea - v.y) * 1.4));
          }
        }
      }
    }
  }

  /** Every hull on the sea this frame, in a form a point can be tested against. */
  refreshHulls() {
    const out = this._hulls || (this._hulls = []);
    let n = 0;
    if (this.hullSource) {
      for (const v of this.hullSource()) {
        const g = v && v.group;
        if (!g || !g.visible) continue;
        const ud = g.userData || {};
        const L = (ud.length || v.cls?.hull?.length || 0) / 2;
        const B = (ud.beam || v.cls?.hull?.beam || 0) / 2;
        if (!(L > 0 && B > 0)) continue;
        // Her own placing only, not every fitting on her: the renderer brings
        // the thousands of meshes under her up to date once a frame anyway,
        // and doing it here as well was the most expensive line in the game.
        g.updateWorldMatrix(true, false);
        const h = out[n] || (out[n] = { mw: new THREE.Matrix4(), inv: new THREE.Matrix4() });
        h.mw.copy(g.matrixWorld);
        h.inv.copy(g.matrixWorld).invert();
        h.x = h.mw.elements[12];
        h.z = h.mw.elements[14];
        h.L = L;
        h.B = B;
        h.deck = ud.deckY ?? Math.max(4, B * 0.7);
        h.reach = L + B + 4;
        n++;
      }
    }
    out.length = n;
    return out;
  }

  /** How far out her side is at `lz` along her, near enough: full amidships, fining to her ends. */
  halfBeam(h, lz) {
    const t = Math.min(1, Math.abs(lz) / h.L);
    return h.B * Math.sqrt(Math.max(0, 1 - t * t * t * t)) * (lz > 0 ? 1 - 0.3 * t * t : 1);
  }

  /** The hull (x, z) is over, and where it is in her own frame -- or null. */
  hullAt(x, z, pad = 0) {
    const hs = this._hulls;
    if (!hs || !hs.length) return null;
    const v = this._hv || (this._hv = new THREE.Vector3());
    for (const h of hs) {
      if (Math.abs(x - h.x) > h.reach + pad || Math.abs(z - h.z) > h.reach + pad) continue;
      v.set(x, 0, z).applyMatrix4(h.inv);
      if (Math.abs(v.z) > h.L + pad) continue;
      if (Math.abs(v.x) > this.halfBeam(h, v.z) + pad) continue;
      return { h, lx: v.x, lz: v.z };
    }
    return null;
  }

  /** The height of her deck in the world, over a point of her own. */
  deckWorld(h, lx, lz) {
    const v = this._dv || (this._dv = new THREE.Vector3());
    return v.set(lx, h.deck, lz).applyMatrix4(h.mw).y;
  }

  /**
   * Water coming down on a deck: it does not go through her into the sea. It
   * lands, bursts across the planking in a sheet of white and spray, and runs
   * off -- which is what a ship beside a heavy near miss takes aboard.
   */
  deckSplash(x, y, z, size) {
    for (let i = 0; i < 2; i++) {
      const a = Math.random() * Math.PI * 2;
      const s0 = size * rnd(0.5, 0.9);
      this.puff({
        x, y: y + s0 * 0.15, z,
        dx: Math.sin(a) * size * rnd(1, 2.4), dz: Math.cos(a) * size * rnd(1, 2.4), dy: 0,
        s0: s0 * 0.6, s1: s0 * 1.5, squash: 0.35,
        delay: 0, ttl: rnd(0.9, 1.5), peak: 0.85, spread: 0.6, deck: y,
      });
    }
  }

  /**
   * One splash of the film, standing `h` metres at its highest.
   * @param o.film  'shell', 'bomb' or 'charge'
   * @param o.broad its width against the film's own
   * @param o.lx,lz which way its top leans, metres
   */
  card(o) {
    if (!Number.isFinite(o.x) || !Number.isFinite(o.z) || !(o.h > 0)) return;
    const name = o.film === 'shell' ? (Math.random() < 0.5 ? 'shellA' : 'shellB') : o.film;
    const c = {
      ...o, name, floats: o.y == null, y: o.y ?? this.seaY(o.x, o.z), age: 0, delay: o.delay || 0, broad: o.broad || 1, dirt: o.dirt || 0,
      lx: o.lx || 0, lz: o.lz || 0, side: Math.random() < 0.5 ? -1 : 1, seed: Math.random(), pace: rnd(0.94, 1.06),
    };
    // Full, a bullet's spout makes way before a shell's column.
    if (this.cards.length >= CARDS) {
      let k = 0;
      this.cards.forEach((q, i) => { if (q.h < this.cards[k].h) k = i; });
      if (this.cards[k].h > c.h) return;
      this.cards[k] = c;
    } else this.cards.push(c);
  }

  /**
   * Something in the water at (x, z).
   *
   * `bore` is the gun's calibre in millimetres; a torpedo, a bomb or a depth
   * charge passes the bore that throws the same weight of water. `opts.kind`
   * says what it was -- see KINDS -- because a depth charge and a shell of the
   * same weight do not throw the same shape.
   */
  splash(x, z, bore = REF_BORE, opts = {}) {
    const kind = KINDS[opts.kind] || KINDS.shell;
    const base = splashSize(bore);
    // Never in her. A round that is in the water is in the water beside her,
    // so a splash whose point falls inside a hull -- a near miss under her
    // side, a ship that has moved on since the round was reckoned -- is stood
    // off her side, the side it was nearer. What it throws can still come
    // aboard (see stepDrops and stepPuffs).
    if (!opts.onDeck) {
      if (!this._hulls) this.refreshHulls();
      const at = this.hullAt(x, z, base.radius * kind.wide * 0.3);
      if (at) {
        const side = at.lx === 0 ? (Math.random() < 0.5 ? -1 : 1) : Math.sign(at.lx);
        const out = this.halfBeam(at.h, at.lz) + base.radius * kind.wide * 0.45 + 1;
        const v = (this._sv || (this._sv = new THREE.Vector3())).set(side * out, 0, at.lz).applyMatrix4(at.h.mw);
        x = v.x;
        z = v.z;
      }
    }
    const height = base.height * kind.tall;
    const radius = base.radius * kind.wide;
    // Which way it goes over: on the way the round was going, or downwind,
    // where every column of a salvo leans the same way.
    const lean = Number.isFinite(opts.heading) ? opts.heading
      : this.wind && Math.hypot(this.wind.x, this.wind.z) > 0.3
        ? Math.atan2(this.wind.x, this.wind.z) + rnd(-0.35, 0.35)
        : Math.random() * Math.PI * 2;
    // Held to what each of them actually throws: a torpedo against a ship's
    // side or a bomb stands sixty or seventy metres, whatever weight of water
    // the shell table would give it.
    const h = Math.min(height, kind.maxH || Infinity);
    // Everything below stands on the water that is actually there.
    this.base = this.seaY(x, z);
    if (kind.sheets) this.sheet(x, z, h, Math.min(radius, h * 0.22), kind, lean);
    else {
      const over = h * (kind.throw || rnd(0, 0.10));
      this.card({
        film: kind.film, x, z, h: h * rnd(0.92, 1.08), dirt: kind.dirt,
        broad: (kind.broad || kind.narrow || 1) * rnd(0.92, 1.12), lx: Math.sin(lean) * over, lz: Math.cos(lean) * over,
      });
      if (!opts.child) this.spray(x, z, h, Math.min(radius, h * 0.22), kind, bore);
    }
    // And the wave that runs out from it, into the sea itself, with the white
    // water it leaves where it went in. A sea breaking on a ship's bow leaves
    // none: the water in it was the wave already. See `ring` in KINDS.
    if (this.waves && kind.ring === undefined) this.waves.add(x, z, height, radius, opts.kind === 'dc' ? 1.4 : 1);
  }

  /**
   * A small thing into the sea: an aircraft's round, or a stream of them.
   *
   * Not a shell splash scaled down -- a rifle bullet throws a thin white spout
   * a few metres high that is gone in a second or two, and a stream of them
   * walks a line of those across the water, which is how a pilot sees where
   * his burst went. `bore` is the round's calibre in millimetres: a
   * twenty-millimetre shell throws a good deal more than a thirty.
   */
  spout(x, z, bore = 12.7) {
    const k = Math.max(0.6, Math.min(2, bore / 12.7));
    const h = rnd(3.2, 5) * k, a = Math.random() * Math.PI * 2, over = h * rnd(0, 0.16);
    this.card({ film: 'shell', x, z, h, broad: rnd(0.6, 0.85), lx: Math.sin(a) * over, lz: Math.cos(a) * over });
    // And a little ring off it, while the sea has room for one: the rings off
    // the shell splashes are the ones that matter, and a burst of a hundred
    // rounds must not push them out.
    if (this.waves && this.waves.live.length < 48 && Math.random() < 0.35) this.waves.add(x, z, h * 0.6, rnd(0.8, 1.2) * k, 0.5);
  }

  /**
   * Something of an aeroplane dragging through the sea: a wingtip in a low
   * turn, her belly, her floats. `vx`, `vz` is how fast it is going and `depth`
   * how far into the water it is. The water is thrown up behind it in a sheet
   * and falls back in a line of spray, and the sea is left torn up where it
   * went -- called every frame it is in, it lays that line along her track.
   */
  skim(x, z, vx, vz, depth = 0.3, dt = 1 / 60) {
    const sp = Math.hypot(vx, vz);
    if (sp < 1) return;
    const ux = vx / sp, uz = vz / sp;
    const d = Math.max(0.1, Math.min(2, depth));
    this.base = this.seaY(x, z);
    // How much she throws goes with her speed and how deep she is in.
    const n = Math.min(10, Math.round((1 + sp * dt * 0.6) * (0.6 + d) * this.intensity));
    for (let i = 0; i < n; i++) {
      const s = this.dropFree.pop();
      if (s === undefined) break;
      // Thrown up and out to either side of the thing cutting the water, and
      // carried on a little with it.
      const side = Math.random() < 0.5 ? -1 : 1;
      const out = rnd(2, 6) * (0.6 + d);
      const up = rnd(3, 8) * Math.sqrt(0.5 + d);
      const back = rnd(0, 1) * sp * dt;
      this.dropPos[s * 3] = x - ux * back + rnd(-0.3, 0.3);
      this.dropPos[s * 3 + 1] = this.base + rnd(0.1, 0.4);
      this.dropBase[s] = this.base;
      this.dropPos[s * 3 + 2] = z - uz * back + rnd(-0.3, 0.3);
      this.dropVel[s * 3] = ux * sp * rnd(0.15, 0.4) - uz * side * out;
      this.dropVel[s * 3 + 1] = up;
      this.dropVel[s * 3 + 2] = uz * sp * rnd(0.15, 0.4) + ux * side * out;
      this.dropSize[s] = rnd(0.5, 1.3) * (0.7 + d * 0.6);
      this.dropAlpha[s] = 0;
      this.dropLife[s] = 0;
      this.dropsLive.push(s);
    }
    // The white water torn up where it went through, left lying on the sea.
    this.skimT = (this.skimT || 0) - dt;
    if (this.skimT > 0) return;
    this.skimT = 0.05;
    const w = 0.8 + d * 1.6;
    this.puff({
      x, z, y: 0.2, dx: ux * sp * 0.12, dz: uz * sp * 0.12, dy: 0.4 + d,
      s0: w * 0.8, s1: w * 2.4, squash: 0.75,
      delay: 0, ttl: rnd(1.2, 1.8), peak: 0.75, spread: 0.6, low: true,
    });
    // A rooster tail of it off a deep cut.
    if (d > 0.5) {
      const h = rnd(3, 6) * d;
      this.card({ film: 'shell', x: x - ux * 2, z: z - uz * 2, h, broad: 1.2, lx: ux * h * 0.5, lz: uz * h * 0.5 });
    }
    // And a ripple running out from it, every so often.
    this.skimRing = (this.skimRing || 0) - 0.05;
    if (this.waves && this.skimRing <= 0 && this.waves.live.length < 56) {
      this.skimRing = 0.25;
      this.waves.add(x, z, 4 + d * 6, 1 + d, 0.8);
    }
  }

  /** One puff, of white water thrown. */
  puff(p) {
    const slot = this.puffFree.pop();
    if (slot === undefined) return;
    p.slot = slot;
    p.life = 0;
    p.seed = Math.random();
    // Off the sea where it was thrown, unless it was put on a deck.
    p.base = p.deck === undefined ? (this.base ?? this.seaY(p.x, p.z)) : 0;
    this.puffs.push(p);
  }

  /**
   * A sea broken against a ship: torn sheets of white water flung up and out
   * along the way it was going, which climb, hang a moment and fall back --
   * thrown, not grown, so they arc like the tons of water they are.
   */
  sheet(x, z, height, radius, kind, lean) {
    const n = Math.round(kind.sheets * Math.max(0.6, this.intensity));
    for (let i = 0; i < n; i++) {
      // Fanned either side of the way it is thrown, most of it near the middle.
      const a = lean + (Math.random() + Math.random() - 1) * 0.9;
      const u = Math.random();
      const up = Math.sqrt(2 * G * height * (0.25 + 0.75 * u));
      const out = up * rnd(0.25, 0.6) * kind.wide * 0.6;
      const size = radius * rnd(0.22, 0.42) * (0.7 + 0.5 * (1 - u));
      this.puff({
        x: x + Math.sin(a) * radius * rnd(0, 0.3), z: z + Math.cos(a) * radius * rnd(0, 0.3), y: size * 0.3,
        vx: Math.sin(a) * out, vz: Math.cos(a) * out, vy: up * rnd(0.75, 1.0),
        s0: size * 0.55, s1: size * rnd(1.6, 2.3), squash: rnd(0.75, 1.15),
        delay: rnd(0, 0.12), ttl: rnd(1.3, 2.0) * Math.sqrt(height / 14),
        peak: rnd(0.6, 0.85), spread: 0.3,
      });
    }
  }

  /**
   * The water that comes down on a ship beside it. What falls back in the sea
   * is in the film; these are the drops of it that find a deck, so they are
   * thrown only where there is one to find (see stepDrops).
   */
  spray(x, z, height, radius, kind, bore) {
    if (!this.hullAt(x, z, height * 0.45)) return;
    const k = Math.max(0.35, bore / REF_BORE);
    const n = Math.round(Math.min(160, 12 * Math.pow(k, 1.2) * kind.drops) * this.intensity);
    for (let i = 0; i < n; i++) {
      const s = this.dropFree.pop();
      if (s === undefined) return;
      const a = Math.random() * Math.PI * 2;
      const v = Math.sqrt(2 * G * height * rnd(0.25, 0.95));
      const out = rnd(0.07, 0.24) * v + rnd(0, 0.4) * Math.sqrt(G * radius);
      this.dropPos[s * 3] = x + Math.sin(a) * radius * rnd(0.2, 0.8);
      this.dropPos[s * 3 + 1] = (this.base || 0) + rnd(0.5, 2.5);
      this.dropBase[s] = this.base || 0;
      this.dropPos[s * 3 + 2] = z + Math.cos(a) * radius * rnd(0.2, 0.8);
      this.dropVel[s * 3] = Math.sin(a) * out;
      this.dropVel[s * 3 + 1] = v * rnd(0.55, 0.95);
      this.dropVel[s * 3 + 2] = Math.cos(a) * out;
      this.dropSize[s] = rnd(0.2, 0.45) * (0.7 + k * 0.2);
      this.dropAlpha[s] = 0;
      this.dropLife[s] = -rnd(0, 0.25);
      this.dropsLive.push(s);
    }
  }

  /** `camera` is what they are sorted against, and says which are seen from overhead. */
  update(dt, camera = null) {
    const fog = this.scene.fog;
    if (fog && fog.isFogExp2) {
      // Fog colours live in linear space; these shaders write display colours.
      this.fogColor.copy(fog.color).convertLinearToSRGB();
      this.cardU.uFogDensity.value = fog.density;
    } else {
      this.cardU.uFogDensity.value = 0;
    }
    if (this.waves) this.waves.update(dt);
    this.refreshHulls();
    this.overtop(dt);
    // How many deck splashes a frame may start: a straddle lands a great deal
    // of water on a ship at once, and every drop of it does not need a splash.
    this.deckBudget = 8;
    this.stepCards(dt, camera);
    this.stepPuffs(dt);
    this.stepDrops(dt);
  }

  stepCards(dt, camera) {
    pump();
    litBy(this);
    const meta = film.meta;
    if (meta) this.lit.uFilm.value.set(meta.gx, meta.gy, meta.frames, meta.mv);
    for (const r of this.reels) r.live.length = 0;
    const eye = camera ? camera.position : null, W = this.wind;
    for (let i = this.cards.length - 1; i >= 0; i--) {
      const c = this.cards[i];
      c.age += dt;
      const t = c.age - c.delay;
      if (t < 0) continue;
      if (!meta || !film.ready) { if (t > 3) this.cards.splice(i, 1); continue; }
      const m = meta.kinds[c.name], k = c.h / m.high;
      // Water falls as fast whatever threw it, so a small splash is over in a
      // moment and a great one hangs: time runs as the root of the height.
      const s = t * c.pace / Math.sqrt(k);
      if (s >= m.tend) {
        const last = this.cards.pop();
        if (last !== c) this.cards[i] = last;
        continue;
      }
      const n = meta.frames - 1, f = Math.min(n, Math.max(0, meta.frames * Math.pow(s / m.tend, 1 / m.pow) - 0.6));
      const i0 = Math.floor(f), i1 = Math.min(n, i0 + 1), u = f - i0;
      c.f = f; c.life = s / m.tend;
      c.up = k * (m.half[i0] * (1 - u) + m.half[i1] * u);
      c.e = c.up * c.broad;
      c.up *= 2 * m.tall;
      // The wind has the spray by degrees, and the top of it most; as far as
      // it takes the highest of it, held to what still reads as standing up.
      // It rides the swell it stands in.
      if (this.sea && c.h > 8 && c.floats) c.y = this.sea.heightAt(c.x, c.z);
      const top = c.up / (c.h * 1.05), going = Math.min(1, t / 0.6);
      c.wx = c.lx * going * top; c.wz = c.lz * going * top;
      if (W) { const w = Math.min(t * 0.30, 0.42 * c.h / (Math.hypot(W.x, W.z) + 0.1)); c.wx += W.x * w * top; c.wz += W.z * w * top; }
      // How far overhead the eye is.
      c.over = 0; c.low = 0; c.d = 0;
      if (eye) { const dx = eye.x - c.x, dy = eye.y - c.y - c.h * 0.3, dz = eye.z - c.z; c.d = Math.hypot(dx, dy, dz); c.over = Math.max(0, dy) / (c.d || 1); c.low = Math.max(0, eye.y - c.y) / (c.d || 1); }
      this.reels[REEL_OF[c.name][0]].live.push(c);
    }
    for (const r of this.reels) {
      const live = r.live;
      if (live.length > 1) live.sort((a, b) => b.d - a.d);
      const [P, A, B, C] = r.at.map((a) => a.array);
      let n = 0;
      const put = (c, lying, solid) => {
        const j = n * 4;
        P[j] = c.x; P[j + 1] = c.y + (lying ? 0.4 + c.h * 0.02 : -0.012 * c.up); P[j + 2] = c.z; P[j + 3] = c.f;
        A[j] = c.e; A[j + 1] = c.up; A[j + 2] = solid; A[j + 3] = (REEL_OF[c.name][1] + 1) * c.side;
        B[j] = c.wx; B[j + 1] = c.wz; B[j + 2] = c.seed; B[j + 3] = c.life;
        C[n * 2] = lying ? 1 : 0; C[n * 2 + 1] = c.dirt;
        n++;
      };
      for (const c of live) {
        const o = c.over, high = Math.min(1, Math.max(0, (o - 0.70) / 0.22));
        // Low down, the picture from above is the skirt of white water round
        // its foot; from overhead it is all there is.
        const skirt = Math.min(1, Math.max(0, (c.low - 0.02) / 0.07)) * 0.85;
        if (skirt > 0.02) put(c, true, Math.max(skirt, high));
        if (high < 0.98) put(c, false, 1 - high);
      }
      if (!n) { A[0] = A[1] = A[2] = 0; A[3] = 1; }
      r.g.instanceCount = Math.max(1, n);
      for (const a of r.at) {
        a.clearUpdateRanges();
        a.addUpdateRange(0, Math.max(1, n) * a.itemSize);
        a.needsUpdate = true;
      }
    }
  }

  stepPuffs(dt) {
    const C = this.puffCards;
    const P = C.pos.array, S = C.shape.array, V = C.vel.array;
    let n = 0;
    for (let i = this.puffs.length - 1; i >= 0; i--) {
      const p = this.puffs[i];
      p.life += dt;
      const t = p.life - p.delay;
      if (t >= p.ttl) {
        this.puffFree.push(p.slot);
        this.puffs.splice(i, 1);
        continue;
      }
      if (t < 0) continue;
      const k = t / p.ttl;
      const size = p.s0 + (p.s1 - p.s0) * Math.pow(k, 0.5);
      let x, y, z, vy = 0;
      if (p.vy !== undefined) {
        // Thrown: it flies, and the air takes the way off it.
        const drag = 1 - Math.exp(-t * 0.9);
        x = p.x + p.vx * drag / 0.9;
        z = p.z + p.vz * drag / 0.9;
        y = p.base + p.y + p.vy * t - 0.5 * G * t * t;
        vy = p.vy - G * t;
        if (y < p.base) { y = p.base; vy = 0; }
      } else {
        // Thrown, then stopped by the air: most of the way out in the first
        // third of its life.
        const go = 1 - Math.pow(1 - k, 3);
        x = p.x + p.dx * go;
        z = p.z + p.dz * go;
        y = p.base + Math.max(size * p.squash * 0.2, p.y + p.dy * k);
      }
      // Surge running in under a ship goes up over her, not through her: it
      // comes aboard and across her deck.
      if (p.low) {
        const at = this.hullAt(x, z);
        if (at) {
          const deck = this.deckWorld(at.h, at.lx, at.lz) + size * p.squash * 0.3;
          if (y < deck) y = deck;
        }
      }
      // In quickly, and torn away to nothing as it goes.
      const tear = k < 0.35 ? 0 : (k - 0.35) / 0.65;
      const fade = p.peak * Math.min(1, t * 9) * (1 - tear * tear * (3 - 2 * tear));
      const o = n * 4;
      // A card is soft to its edge, so it is drawn a little larger than the
      // heap of geometry it replaces to cover the same water.
      P[o] = x; P[o + 1] = y; P[o + 2] = z; P[o + 3] = size * (1 + p.spread * k) * 1.25;
      S[o] = p.squash; S[o + 1] = fade; S[o + 2] = p.seed; S[o + 3] = k;
      // A falling clot of water is drawn along its fall.
      V[n * 3] = 0; V[n * 3 + 1] = p.vy !== undefined ? Math.min(0, vy) : 0; V[n * 3 + 2] = 0;
      n++;
    }
    flush(C, n);
  }

  stepDrops(dt) {
    if (!this.dropsLive.length) { flush(this.dropCards, 0); return; }
    const P = this.dropPos;
    const V = this.dropVel;
    const drag = Math.exp(-dt * 0.35);
    for (let i = this.dropsLive.length - 1; i >= 0; i--) {
      const s = this.dropsLive[i];
      this.dropLife[s] += dt;
      if (this.dropLife[s] < 0) continue;
      V[s * 3] *= drag;
      V[s * 3 + 2] *= drag;
      V[s * 3 + 1] -= G * dt;
      P[s * 3] += V[s * 3] * dt;
      P[s * 3 + 1] += V[s * 3 + 1] * dt;
      P[s * 3 + 2] += V[s * 3 + 2] * dt;
      // Thinning as it goes, the way a clot of spray tears itself up in the air.
      const age = this.dropLife[s];
      this.dropAlpha[s] = 0.55 * Math.min(1, age * 6) * Math.max(0.25, 1 - age * 0.12);
      this.dropSize[s] *= 1 + dt * 0.18;
      // Coming down on a deck: it lands there, not in the sea under her.
      if (V[s * 3 + 1] < 0 && this._hulls && this._hulls.length) {
        const at = this.hullAt(P[s * 3], P[s * 3 + 2]);
        if (at) {
          const deck = this.deckWorld(at.h, at.lx, at.lz);
          if (P[s * 3 + 1] <= deck) {
            if (this.deckBudget > 0) {
              this.deckBudget--;
              this.deckSplash(P[s * 3], deck, P[s * 3 + 2], Math.max(0.8, this.dropSize[s]));
            }
            this.dropAlpha[s] = 0;
            this.dropSize[s] = 0;
            this.dropFree.push(s);
            this.dropsLive.splice(i, 1);
            continue;
          }
          // Over her and still above her deck: carry on falling.
          continue;
        }
      }
      if (P[s * 3 + 1] <= this.dropBase[s] && V[s * 3 + 1] < 0) {
        // Back in the sea.
        this.dropAlpha[s] = 0;
        this.dropSize[s] = 0;
        this.dropFree.push(s);
        this.dropsLive.splice(i, 1);
      }
    }
    // And into the cards, drawn out along the way each is going.
    const C = this.dropCards;
    const CP = C.pos.array, CS = C.shape.array, CV = C.vel.array;
    let n = 0;
    for (const s of this.dropsLive) {
      if (this.dropLife[s] < 0 || this.dropAlpha[s] <= 0) continue;
      const o = n * 4;
      CP[o] = P[s * 3]; CP[o + 1] = P[s * 3 + 1]; CP[o + 2] = P[s * 3 + 2];
      // Half-width: a clot of spray is far narrower than it is long in flight.
      CP[o + 3] = this.dropSize[s] * 0.3;
      CS[o] = 1; CS[o + 1] = this.dropAlpha[s] * 1.3; CS[o + 2] = (s * 0.618) % 1; CS[o + 3] = 0;
      CV[n * 3] = V[s * 3]; CV[n * 3 + 1] = V[s * 3 + 1]; CV[n * 3 + 2] = V[s * 3 + 2];
      n++;
    }
    flush(C, n);
  }
}
