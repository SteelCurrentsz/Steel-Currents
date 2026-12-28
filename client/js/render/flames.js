// Fire aboard a ship, and the smoke off it.
//
// Both are film of the real thing, as the explosions are (see explosion.js):
// oil burning on a deck was simulated once as gas in three dimensions
// (kind 3 in build/explosion-sim.c) and filmed for five seconds that run into
// each other end to end. Nobody told it to flicker. Hot gas climbing off a
// pool of fire rolls the air in under itself, and a ring of flame is let go
// and goes up, about 1.5 / sqrt(width) times a second; the flame is broken up
// by it, burns where it meets the air, and goes over to soot at the top. What
// it was drawn with before was noise climbing a cone.
//
//   a fire   several films at once, each its own size, place and moment, the
//            biggest slowest, leaning over in the wind about its own foot
//   smoke    puffs of the simulation's own soot leaving the head of it: each
//            climbs on its heat, slows, spreads through the air, turns over,
//            and goes off downwind, lit by whatever sun the battle has and
//            from beneath by the fire while it is still over it
//   embers   a few, on the draught
//
// Everything is one instanced draw, furthest first, so the smoke of one fire
// goes in front of the next one and not through it.

import * as THREE from '../../../vendor/three.module.js';
import { film, filmUniforms, loadFilm, pump, litBy, filmScale, FIRE_LIGHT } from './explosion.js';
import { SMOKE_U, SMOKE_VERT, SMOKE_FRAG } from './softsmoke.js';

// How many fires can burn at once, how many films each is made of, and how
// many puffs of smoke and embers can be in the air.
const MAX_FIRES = 64;
const CARDS = 3;
const MAX_PUFFS = 1100;
const MAX_EMBERS = 220;
const MAX = MAX_FIRES * CARDS + MAX_PUFFS + MAX_EMBERS + MAX_FIRES;

// What an instance is.
const FIRE = 0, PUFF = 1, EMBER = 2, HALO = 3;
/** How wide the pool that was filmed is, metres; everything is by how much bigger or smaller a fire is. */
const POOL = 6;

const VERT = /* glsl */`
attribute vec4 iP;   // where its middle is, and the frame it is on
attribute vec4 iA;   // half its width in metres, its turn, what it is (and its sign: mirrored), how much of it is left
attribute vec4 iB;   // tone, fire, seed, thickness
attribute vec4 iC;   // how far the wind has carried its top (x, z), the fire's light on it from beneath, its age
uniform vec3 uSunDir;
varying vec2 vQ;
flat varying vec4 vA;
flat varying vec4 vB;
flat varying vec4 vC;
flat varying vec3 vSun;
#include <common>
#include <fog_pars_vertex>
#include <logdepthbuf_pars_vertex>
${SMOKE_VERT}
void main() {
  float kind = abs(iA.z) - 1.0;
  float side = sign(iA.z);
  float ext = iA.x;
  vec2 q = position.xy * 2.0;
  vQ = q;
  // Stood upright by the world, not by the camera.
  vec3 U = mat3(viewMatrix) * vec3(0.0, 1.0, 0.0);
  float ul = length(U.xy);
  vec2 up = normalize(mix(vec2(0.0, 1.0), U.xy / max(ul, 1e-3), smoothstep(0.08, 0.35, ul)));
  vec2 rt = vec2(up.y, -up.x);
  float c = cos(iA.y), s = sin(iA.y);
  vec2 r = vec2(c * q.x - s * q.y, s * q.x + c * q.y);
  vec4 centre = viewMatrix * vec4(iP.xyz, 1.0);
  vec3 p = centre.xyz;
  // From above, a standing flame is seen foreshortened.
  p.xy += (rt * r.x + up * r.y * (kind < 0.5 ? clamp(ul, 0.35, 1.0) : 1.0)) * ext;
  float h = r.y * 0.5 + 0.5;
  if (kind < 0.5) p += mat3(viewMatrix) * vec3(iC.x, 0.0, iC.y) * h * sqrt(max(h, 0.0));
  vRay = transpose(mat3(viewMatrix)) * p;
  vPuff = vec3(-centre.z, ext, ext * (kind < 0.5 ? 0.22 : 0.6));
  vVoid = kind > 0.5 && kind < 1.5 ? voidsOf(iP.xyz, ext, iC.w) : vec2(-1.0);
  // Brought a little toward the eye, so the plating it stands in does not cut
  // a ruled edge across it -- but only a little: a fire is behind the turret
  // that is in front of it.
  float cd = length(centre.xyz);
  float pull = kind < 0.5 ? mix(0.10, 0.28, uSoft.x) : kind < 1.5 ? mix(0.45, 0.75, uSoft.x) : 0.3;
  p *= 1.0 - min(ext * pull, cd * 0.5) / max(cd, 1e-3);
  // And let go as the eye goes into it, rather than filling the picture.
  float near = kind > 1.5 ? 1.0 : smoothstep(0.10, 0.6, cd / max(ext, 1.0));
  vec4 mvPosition = vec4(p, 1.0);
  vec3 S = mat3(viewMatrix) * uSunDir;
  vec2 l = vec2(dot(S.xy, rt), dot(S.xy, up));
  l = vec2(c * l.x + s * l.y, -s * l.x + c * l.y);
  vSun = normalize(vec3(l.x * side, l.y, S.z));
  if (kind < 1.5) vQ.x *= side;
  vA = vec4(iP.w, kind, iA.w, near);
  // The way up, on the card: for the light that comes from beneath.
  vB = iB;
  vC = vec4(s * side, c, iC.z, iC.w);
  gl_Position = projectionMatrix * mvPosition;
  #include <logdepthbuf_vertex>
  #include <fog_vertex>
}`;

const FRAG = /* glsl */`
uniform sampler2D uCurl;
uniform sampler2D fireA; uniform sampler2D fireB; uniform sampler2D fireM;
uniform sampler2D fuelA; uniform sampler2D fuelB; uniform sampler2D fuelM;
uniform vec3 uSun;      // the sun on a white wall, over pi
uniform vec3 uSky;      // the sky's light on it
uniform vec3 uGround;   // and the sea's
uniform vec4 uFilm;     // frames across a sheet, frames, em, ep
uniform float uMove;
varying vec2 vQ;
flat varying vec4 vA;   // frame, what, keep, near
flat varying vec4 vB;   // tone, fire, seed, thickness
flat varying vec4 vC;   // which way is up, the light from beneath, age
flat varying vec3 vSun;
#include <common>
#include <fog_pars_fragment>
#include <logdepthbuf_pars_fragment>
${FIRE_LIGHT}
${SMOKE_FRAG}
vec2 cell(float f, vec2 uv) {
  float g = uFilm.x, row = floor(f / g + 0.001);
  // Kept half a texel in, so no frame shows the edge of its neighbour.
  uv = clamp(uv, 0.004, 0.996);
  return vec2((f - row * g + uv.x) / g, 1.0 - (row + 1.0 - uv.y) / g);
}

void main() {
  #include <logdepthbuf_fragment>
  float keep = vA.z, a;
  vec3 col;
  bool light = false;
  if (vA.y > 1.5) {
    // An ember, or the glow of the whole fire on the haze round it: light,
    // which covers nothing.
    float r = length(vQ);
    if (r > 1.0) discard;
    light = true;
    float e = vA.y < 2.5 ? (1.0 - r) * (1.0 - r) * 3.0 : (exp(-r * 4.5) - 0.0111) * 0.30;
    col = fireLight(e * keep * vB.y);
    if (vA.y > 2.5) col = vec3(1.0, 0.40, 0.10) * e * keep * vB.y;
    a = 0.0;
  } else {
    vec2 uv = vQ * 0.5 + 0.5;
    bool fire = vA.y < 0.5;
    // The curls ride out with the cloud and turn over slowly in it.
    vec2 cuv = vQ * (fire ? 0.6 : 0.9) + vB.z * 7.0;
    vec3 n1 = texture2D(uCurl, cuv - vec2(0.0, vC.w * (fire ? 0.35 : 0.012))).rgb;
    vec3 n2 = texture2D(uCurl, cuv * 3.1 + n1.xy * 0.12 + vec2(vC.w * 0.017, fire ? -vC.w * 0.9 : 0.0)).rgb;
    uv += ((n1.xy - 0.5) * 0.014 + (n2.xy - 0.5) * 0.010) * (fire ? smoothstep(0.0, 0.2, uv.y) : 1.0);
    if (uv.x < 0.0 || uv.x > 1.0 || uv.y < 0.0 || uv.y > 1.0) discard;
    float f0 = floor(vA.x), k = vA.x - f0;
    // A fire's film has no end: the last frame goes into the first.
    float f1 = fire ? mod(f0 + 1.0, uFilm.y) : min(f0 + 1.0, uFilm.y - 1.0);
    vec2 dx = dFdx(uv) / uFilm.x, dy = dFdy(uv) / uFilm.x;
    // Between one frame and the next, everything is carried along the way it
    // was going rather than one picture being faded into the other.
    vec3 A, B;
    vec2 c0, c1;
#ifdef THRIFT
    // One picture of it, carried along till the next takes its place.
    c0 = cell(f0, uv - (textureGrad(fuelM, cell(f0, uv), dx, dy).xy - 0.50196) * 2.0 * uMove * k);
    A = textureGrad(fuelA, c0, dx, dy).rgb;
#else
    vec2 mv = (fire ? textureGrad(fireM, cell(f0, uv), dx, dy).xy : textureGrad(fuelM, cell(f0, uv), dx, dy).xy) - 0.50196;
    mv *= 2.0 * uMove;
    c0 = cell(f0, uv - mv * k); c1 = cell(f1, uv + mv * (1.0 - k));
    if (fire) A = mix(textureGrad(fireA, c0, dx, dy).rgb, textureGrad(fireA, c1, dx, dy).rgb, k);
    else A = mix(textureGrad(fuelA, c0, dx, dy).rgb, textureGrad(fuelA, c1, dx, dy).rgb, k);
#endif
    if (A.r < 0.012 && A.g < 0.02) discard;
#ifdef THRIFT
    B = textureGrad(fuelB, c0, dx, dy).rgb;
#else
    if (fire) B = mix(textureGrad(fireB, c0, dx, dy).rgb, textureGrad(fireB, c1, dx, dy).rgb, k);
    else B = mix(textureGrad(fuelB, c0, dx, dy).rgb, textureGrad(fuelB, c1, dx, dy).rgb, k);
#endif
    B *= B;
    float top = A.b * A.b;
    float n = n1.r * 0.55 + n2.g * 0.45;
    // Thin smoke is torn, not faded: the curls eat into the edges, and at the
    // last into the whole of it, the thick knots going last.
    float edge = 4.0 * A.r * (1.0 - A.r);
    a = clamp(A.r + (n - 0.5) * 0.75 * edge, 0.0, 1.0);
    float tau = -log(1.0 - min(a, 0.992)) * vB.w;
    if (fire) {
      // Its smoke is handed on, going up, to the puffs that leave the head of it.
      tau *= 1.0 - smoothstep(0.42, 0.86, uv.y + (n1.r - 0.5) * 0.3);
      tau *= keep;
    } else {
      float gone = 1.0 - keep;
      tau *= exp(-2.7 * gone * gone * (0.55 + 0.9 * (1.0 - n1.r))) * smoothstep(0.0, 0.3, keep);
    }
    tau *= smokeLeft(min(1.0, dot(vQ, vQ)), n1.g);
    a = (1.0 - exp(-tau)) * vA.w;
    float foot = fire ? smoothstep(0.0, 0.05, uv.y - 0.004 - n1.r * 0.03) : 1.0;
    a *= foot;

    // The light on it: the sun off whichever side it is on, through the edges
    // when it is behind; the sky above, and what the sea sends back.
    vec3 w = vSun * vSun;
    float lit = w.x * (vSun.x > 0.0 ? B.r : B.g)
              + w.y * (vSun.y > 0.0 ? top : 0.12 * B.b)
              + w.z * (vSun.z > 0.0 ? B.b : 0.10 + 0.9 * pow(1.0 - A.r, 1.5));
    float relief = 0.72 + 0.56 * (n1.b * 0.5 + n2.b * 0.5);
    vec3 lamp = uSun * lit * relief * relief + uSky * (0.20 + 0.52 * top + 0.28 * B.b) * relief + uGround * (0.25 + 0.3 * B.b) * (1.0 - top);
    float tone = max(0.0, vB.x + (n1.g - 0.5) * 0.10);
    vec3 soot = mix(vec3(0.030, 0.027, 0.025), vec3(0.34, 0.31, 0.275), min(tone, 1.0));
#ifdef FUNNEL
    // Off a boiler, not a fire: grey, with hardly any brown in it. Past 1 it is no
    // soot at all but steam: water in drops, near white.
    soot = mix(vec3(0.026, 0.026, 0.027), vec3(0.285, 0.298, 0.32), min(tone, 1.0));
    soot = mix(soot, vec3(0.80, 0.82, 0.84), clamp(vB.x - 1.0, 0.0, 1.0));
#endif
    // And the fire's own, from underneath: strongest on what faces down at it.
    // -- and it gets in only as far as the smoke is thin, or the billow juts out.
    float under = clamp(0.45 - 0.75 * dot(vQ, vC.xy) + (n1.b - 0.5) * 0.7, 0.0, 1.0);
    lamp += vec3(1.0, 0.27, 0.05) * vC.z * under * under * under * (1.0 - 0.75 * top) * relief * relief;
    col = soot * lamp;
    if (fire) {
      float e = pow(A.g, uFilm.w) * uFilm.z * vB.y;
      e *= 0.45 + 1.05 * smoothstep(0.18, 0.80, n1.b * 0.45 + n2.r * 0.55);
      col += fireLight(e) * 1.7 / max(A.r, 0.25);
    }
    if (a < 0.004) discard;
  }
  gl_FragColor = vec4(col, 1.0);
  #include <tonemapping_fragment>
  #include <colorspace_fragment>
  if (light) {
    // The haze takes from a light and adds nothing to it.
    #ifdef USE_FOG
      #ifdef FOG_EXP2
        gl_FragColor.rgb *= exp(-fogDensity * fogDensity * vFogDepth * vFogDepth);
      #else
        gl_FragColor.rgb *= 1.0 - smoothstep(fogNear, fogFar, vFogDepth);
      #endif
    #endif
    gl_FragColor.a = 0.0;
  } else {
    #include <fog_fragment>
    gl_FragColor = vec4(gl_FragColor.rgb * a, a);
  }
}`;

/** What fire and its smoke are drawn with; a ship's smoke screen too (smokescreen.js), at half the looks where
 * `thrift` is asked: smoke only, no flames. `funnel`: what a ship's boilers make (funnelsmoke.js). */
export function fireMaterial({ thrift = false, funnel = false } = {}) {
  const mat = new THREE.ShaderMaterial({
    defines: { ...(thrift && { THRIFT: '' }), ...(funnel && { FUNNEL: '' }) },
    vertexShader: VERT, fragmentShader: FRAG,
    uniforms: {
      ...THREE.UniformsUtils.clone(THREE.UniformsLib.fog),
      uSunDir: { value: new THREE.Vector3(0.4, 0.7, 0.5).normalize() },
      uSun: { value: new THREE.Color(0.7, 0.65, 0.58) },
      uSky: { value: new THREE.Color(0.35, 0.39, 0.43) },
      uGround: { value: new THREE.Color(0.08, 0.10, 0.11) },
      uFilm: { value: new THREE.Vector4(8, 64, 6, 2.6) },
      uMove: { value: 0.12 },
    },
    fog: true, transparent: true, depthWrite: false, side: THREE.DoubleSide,
    blending: THREE.CustomBlending, blendEquation: THREE.AddEquation,
    blendSrc: THREE.OneFactor, blendDst: THREE.OneMinusSrcAlphaFactor,
    blendSrcAlpha: THREE.OneFactor, blendDstAlpha: THREE.OneMinusSrcAlphaFactor,
  });
  Object.assign(mat.uniforms, SMOKE_U);
  if (typeof document !== 'undefined') {
    const u = filmUniforms();
    for (const n of ['uCurl', 'fireA', 'fireB', 'fireM', 'fuelA', 'fuelB', 'fuelM']) mat.uniforms[n] = u[n];
  }
  return mat;
}

/** The furthest a flame is leant by the wind: how far over its head is for how high. */
const LEAN = 0.62;

const rand = (a, b) => a + Math.random() * (b - a);
const clamp = THREE.MathUtils.clamp;

export class Flames {
  /**
   * `intensity` is the quality setting's particle scale: it decides how much
   * smoke is put into the air, never how big a fire is.
   */
  constructor(scene, intensity = 1) {
    this.scene = scene;
    this.intensity = intensity;
    this.fires = new Map();
    this.time = 0;
    // Which way the air is going, in metres a second; the battle sets it.
    this.wind = { x: 0, z: 0 };
    // Lent by the scene: whose flash lights the biggest fires near the eye
    // light the ship with (see Effects.holdLight).
    this.effects = null;
    this.lit = [];
    this.puffs = [];
    this.embers = [];
    this.live = [];

    const g = new THREE.InstancedBufferGeometry();
    g.setAttribute('position', new THREE.Float32BufferAttribute([-0.5, -0.5, 0, 0.5, -0.5, 0, 0.5, 0.5, 0, -0.5, 0.5, 0], 3));
    g.setIndex([0, 1, 2, 0, 2, 3]);
    this.at4 = ['iP', 'iA', 'iB', 'iC'].map((n) => {
      const a = new THREE.InstancedBufferAttribute(new Float32Array(MAX * 4), 4);
      a.setUsage(THREE.DynamicDrawUsage);
      g.setAttribute(n, a);
      return a;
    });
    g.instanceCount = 1;
    g.boundingSphere = new THREE.Sphere(new THREE.Vector3(), 1);
    this.geo = g;
    this.mat = fireMaterial();
    // The air it goes off in, and what is in its way (see smokeair.js): the scene's, if it has one.
    this.air = null;
    this.mesh = new THREE.Mesh(g, this.mat);
    this.mesh.frustumCulled = false;
    this.mesh.matrixAutoUpdate = false;
    this.mesh.renderOrder = 10;
    this.mesh.userData.alwaysDraw = true;
    scene.add(this.mesh);
    loadFilm(filmScale({ particles: intensity }));
  }

  /**
   * Keep a fire burning at a place on a ship.
   *
   * Called every frame for every compartment that is alight: the key is what
   * ties this frame's call to the same fire as last frame's, so the flames
   * live and climb rather than being respawned from nothing. Stop calling and
   * the fire dies back on its own.
   *
   * `way` is how the ship it is on is going: { v, h }, metres a second and her
   * heading. A fire aboard her leans with the wind over her decks, not the
   * wind over the sea (see airOver). A fire that stands still needs none.
   */
  at(key, x, y, z, heat, span = 8, way = null) {
    let f = this.fires.get(key);
    if (!f) {
      if (this.fires.size >= MAX_FIRES) return;
      f = {
        x, y, z, heat: 0, seen: 0, span,
        // Each film of it: where over the fire it stands (in the fire's own
        // widths), how big against the whole, which part of the film it is
        // on, how fast, and which way round.
        parts: Array.from({ length: CARDS }, (_, i) => {
          const a = Math.random() * Math.PI * 2, d = i ? 0.2 + 0.16 * Math.random() : 0.05;
          return { dx: Math.cos(a) * d, dz: Math.sin(a) * d, big: i ? rand(0.4, 0.62) : rand(0.74, 0.86),
            at: Math.random(), rate: rand(0.9, 1.12), side: Math.random() < 0.5 ? -1 : 1, seed: Math.random() };
        }),
        phase: Math.random() * 10,
        due: 0, sparks: 0,
      };
      this.fires.set(key, f);
    }
    f.x = x; f.y = y; f.z = z;
    f.span = span;
    f.way = way ? { v: way.v || 0, h: way.h || 0 } : null;
    // Eased, so a fire that has just caught grows into its size and one that
    // has been put out dies back rather than snapping off.
    f.heat += (heat - f.heat) * 0.035;
    f.seen = 0.35;
  }

  /** How big a fire is, in metres: as wide as its compartment lets it be. */
  size(f) {
    const h = Math.max(0.05, f.heat);
    const w = clamp(f.span * 0.62, 4, 34) * (0.35 + 0.8 * h);
    // How high the flame of a pool of burning oil stands over how wide it is
    // falls off as it gets bigger (Heskestad): two and a half times for a
    // small one, under twice for a great one.
    return { w, h: w * (1.5 + 1.0 / Math.sqrt(0.6 + w / 9)), heat: h };
  }

  /**
   * The air round a fire: `x`, `z` what it feels and leans to, and `wx`, `wz`
   * the same over the ground, which is what its smoke goes with.
   *
   * On a ship that is the wind less her own way, and never on toward her bow:
   * a following wind that is faster than she is is broken by her upperworks,
   * and what is left over her decks is a quarter of her own speed. So a fire
   * aboard goes up, aft and to leeward, whichever way the wind is.
   */
  airOver(f) {
    let x = this.wind.x, z = this.wind.z;
    if (!f.way) return { x, z, wx: x, wz: z };
    const s = Math.sin(f.way.h), c = Math.cos(f.way.h);
    x -= s * f.way.v; z -= c * f.way.v;
    const on = Math.max(0, x * s + z * c + 0.25 * Math.max(0, f.way.v));
    x -= s * on; z -= c * on;
    return { x, z, wx: x + s * f.way.v, wz: z + c * f.way.v };
  }

  update(dt, camera = null) {
    this.time += dt;
    pump();
    litBy(this);
    const meta = film.meta;
    if (meta) {
      this.mat.uniforms.uFilm.value.set(meta.grid, meta.frames, meta.em, meta.ep);
      this.mat.uniforms.uMove.value = meta.mv;
    }
    const M = film.ready ? meta.kinds.fire : null;
    const live = this.live;
    live.length = 0;
    // Lit up by day there is no glow to see on the air, and by night a great deal.
    const u = this.mat.uniforms, day = u.uSky.value.g + 0.6 * u.uSun.value.g, dark = 1 / (1 + (Math.max(0, day) / 0.24) ** 2.5);
    this.dark = dark;
    // The fires: retire the ones nobody is feeding, draw the rest.
    for (const [key, f] of this.fires) {
      f.seen -= dt;
      if (f.seen <= 0) f.heat += (0 - f.heat) * Math.min(1, dt * 1.8);
      if (f.seen <= 0 && f.heat < 0.02) { this.fires.delete(key); continue; }
      const s = this.size(f);
      // Over in the wind: by how fast it blows against how fast the flame of
      // a fire that wide climbs. (Leant further than LEAN it lay along the
      // deck: however it blows, a fire goes up.)
      const air = f.air = this.airOver(f), W = Math.hypot(air.x, air.z);
      const tilt = W > 0.1 ? Math.min(LEAN, (0.62 * W) / Math.sqrt(9.81 * s.w)) / W : 0;
      f.lx = air.x * tilt; f.lz = air.z * tilt;
      // Only as wide as it has caught: a small one is one flame.
      const parts = s.w < 4 ? 1 : s.w < 8 ? 2 : CARDS;
      for (let c = 0; c < parts && M; c++) {
        const p = f.parts[c];
        const w = s.w * (parts === 1 ? 1 : p.big), k = w / POOL, e = M.metres * k;
        // The bigger, the slower: gas climbs as the root of how big it is.
        p.at = (p.at + dt * p.rate / (M.tend * Math.sqrt(k))) % 1;
        const o = this.next();
        o.kind = FIRE; o.x = f.x + p.dx * s.w; o.y = f.y + e * M.mid[0] - 0.02 * e; o.z = f.z + p.dz * s.w;
        o.f = p.at * meta.frames; o.e = e; o.rot = 0; o.side = p.side; o.keep = Math.min(1, s.heat * 3);
        o.tone = 0.05; o.fire = 0.5 * Math.min(1, 0.45 + s.heat); o.seed = p.seed; o.thick = 1;
        o.lx = f.lx * 2 * e; o.lz = f.lz * 2 * e; o.under = 0.5; o.age = this.time * p.rate / Math.sqrt(k) + p.seed * 40;
        o.over = 0;
      }
      // Its glow on the haze and smoke round it.
      const flick = 0.86 + 0.09 * Math.sin(this.time * 7.1 + f.phase) + 0.06 * Math.sin(this.time * 2.7 + f.phase * 2.3);
      f.flick = flick;
      if (M) {
        const o = this.next();
        o.kind = HALO; o.x = f.x; o.y = f.y + s.h * 0.4; o.z = f.z; o.f = 0; o.e = s.w * 3.4; o.rot = 0; o.side = 1;
        o.keep = Math.min(1, s.heat * 1.6) * flick; o.tone = 0; o.fire = 0.75 * dark; o.seed = f.phase; o.thick = 1; o.lx = o.lz = 0; o.under = 0; o.age = 0; o.over = s.w;
      }
      // Smoke off the head of it, more the harder it burns. Shared out when a
      // great many are burning, so the last fire on the list is not starved of
      // smoke by the first. A big fire's puffs are bigger, not more: they
      // are laid by how far the last has climbed against how big it is, so
      // there is no gap between them where they leave the flame.
      f.due -= dt * (2.6 * (1.5 + 1.15 * Math.sqrt(9.81 * s.w)) / s.w) * (0.55 + 0.45 * s.heat)
        * clamp(this.intensity, 0.5, 1.25) * Math.min(1, 22 / Math.max(1, this.fires.size));
      while (f.due <= 0) { f.due += 1; this.puff(f, s); }
      f.sparks -= dt * 5 * s.heat * Math.min(1.5, this.intensity);
      while (f.sparks <= 0) { f.sparks += rand(0.4, 1.8); this.ember(f, s); }
    }
    this.stepSmoke(dt, meta);
    this.stepEmbers(dt);
    this.light(camera);
    this.write(camera);
  }

  /** An instance to fill in, kept from one frame to the next so there is nothing to clear up. */
  next() {
    const pool = this.pool || (this.pool = []);
    const o = pool[this.live.length] || (pool[this.live.length] = {});
    this.live.push(o);
    return o;
  }

  /** A puff of smoke leaving the head of a fire. */
  puff(f, s) {
    if (this.puffs.length >= MAX_PUFFS) return;
    const up = s.h * rand(0.72, 1.12), a = Math.random() * Math.PI * 2, d = Math.sqrt(Math.random()) * s.w * 0.26;
    const lean = up * Math.sqrt(up / Math.max(1, s.h * 1.9));
    this.puffs.push({
      x: f.x + (f.lx || 0) * lean + Math.cos(a) * d,
      y: f.y + up,
      z: f.z + (f.lz || 0) * lean + Math.sin(a) * d,
      vx: (f.lx || 0) * 6, vz: (f.lz || 0) * 6,
      ax: f.air ? f.air.wx : this.wind.x, az: f.air ? f.air.wz : this.wind.z,
      // As fast as gas climbs off a fire that size.
      vy: (1.5 + 1.15 * Math.sqrt(9.81 * s.w)) * rand(0.62, 0.95) * (0.6 + 0.4 * s.heat),
      r0: s.w * rand(0.42, 0.62),
      w: s.w,
      age: 0,
      // Every other one only fills the gaps low down, and is gone by the time
      // the rest have grown together.
      ttl: (17 + 13 * s.heat) * rand(0.8, 1.25) * ((this.odd = !this.odd) ? 0.34 : 1) * (0.6 + 0.4 * Math.min(1, s.w / 12)),
      tone: rand(0.02, 0.13) + 0.12 * Math.max(0, 0.5 - s.heat),
      thick: (0.75 + 0.4 * s.heat) * rand(0.85, 1.1),
      hot: s.heat,
      from: rand(0.30, 0.42), seed: Math.random(), side: Math.random() < 0.5 ? -1 : 1,
      rot: rand(-Math.PI, Math.PI), turn: rand(-0.09, 0.09),
    });
  }

  stepSmoke(dt, meta) {
    const F = film.ready ? meta.kinds.fuel : null;
    let n = 0;
    for (const p of this.puffs) {
      p.age += dt;
      if (p.age >= p.ttl) continue;
      this.puffs[n++] = p;
      // Climbing on its own heat, which it loses as it takes in air; and
      // taken by the wind more and more as it slows and spreads.
      const k = Math.exp(-dt / 6);
      const slow = 1.6 + 0.5 * Math.sqrt(p.w);
      p.vy = slow + (p.vy - slow) * k;
      const hold = Math.min(1, dt * (0.5 + 0.5 * Math.min(1, p.age / 3)));
      const up = this.air ? this.air.shear(p.y) : 1;
      p.vx += (p.ax * up - p.vx) * hold;
      p.vz += (p.az * up - p.vz) * hold;
      p.x += p.vx * dt; p.y += p.vy * dt; p.z += p.vz * dt;
      p.rot += p.turn * dt;
      if (this.air) this.air.feel(p, p.e || p.r0, dt, p.age);
      if (!F) continue;
      const u = p.age / p.ttl;
      // Air is taken in at about an eighth of the way it has gone.
      const e = (p.r0 * (1.15 + 0.35 * Math.sqrt(p.age)) + 0.16 * (Math.hypot(p.vx, p.vy, p.vz) * p.age) ** 0.88) * (p.wide || 1);
      p.e = e;
      // Its own part of the film, slower and slower: it never stops turning over.
      const at = p.from + (0.98 - p.from) * (1 - Math.exp(-2.2 * u));
      const o = this.next();
      o.kind = PUFF; o.x = p.x; o.y = p.y; o.z = p.z; o.f = Math.min(meta.frames - 1.01, meta.frames * Math.pow(at, 1 / F.pow));
      o.e = e; o.rot = p.rot; o.side = p.side;
      o.keep = Math.min(1, p.age / (0.35 + 0.13 * Math.sqrt(p.w) * 2)) * Math.min(1, (1 - u) / 0.75);
      // Browner and paler as the air gets into it.
      o.tone = p.tone + 0.16 * u; o.fire = 0; o.seed = p.seed;
      // The same soot through more and more air.
      o.thick = p.thick * Math.min(1.25, 1.5 * Math.pow(p.r0 / e, 0.75)) / (1 + 0.35 * (p.torn || 0));
      o.lx = o.lz = 0; o.under = (9 + 13 * (this.dark || 0)) * p.hot * Math.exp(-p.age / ((0.45 + 0.12 * Math.sqrt(p.w)) * (1 + 1.2 * (this.dark || 0)))); o.age = p.age; o.over = 0;
    }
    this.puffs.length = n;
  }

  /** Something burning, light enough to go up with it. */
  ember(f, s) {
    if (this.embers.length >= MAX_EMBERS) return;
    this.embers.push({
      x: f.x + rand(-0.35, 0.35) * s.w, y: f.y + rand(0.1, 0.6) * s.h, z: f.z + rand(-0.35, 0.35) * s.w,
      vx: 0, vy: Math.sqrt(9.81 * s.w) * rand(0.5, 1.2), vz: 0, w: s.w,
      ax: f.air ? f.air.wx : this.wind.x, az: f.air ? f.air.wz : this.wind.z,
      age: 0, ttl: rand(1.2, 4.2), e: rand(0.05, 0.14), ph: Math.random() * 6.28, hot: rand(0.7, 1.6),
    });
  }

  stepEmbers(dt) {
    let n = 0;
    const T = this.time;
    for (const p of this.embers) {
      p.age += dt;
      if (p.age >= p.ttl) continue;
      this.embers[n++] = p;
      // Carried about by the eddies, and coming down as the draught lets go of it.
      const k = Math.min(1, dt * 2.2), g = 1.6 + 0.4 * Math.sqrt(p.w);
      p.vx += (p.ax * 0.8 + Math.sin(T * 2.3 + p.ph) * g + Math.sin(T * 5.1 + p.ph * 3) * g * 0.6 - p.vx) * k;
      p.vz += (p.az * 0.8 + Math.cos(T * 2.0 + p.ph * 2) * g + Math.cos(T * 4.7 + p.ph) * g * 0.6 - p.vz) * k;
      p.vy += (-1.4 + Math.sin(T * 3.3 + p.ph) * 1.5 - p.vy) * Math.min(1, dt * 0.55);
      p.x += p.vx * dt; p.y += p.vy * dt; p.z += p.vz * dt;
      const u = p.age / p.ttl;
      const o = this.next();
      o.kind = EMBER; o.x = p.x; o.y = p.y; o.z = p.z; o.f = 0; o.e = p.e; o.rot = 0; o.side = 1;
      o.keep = (1 - u) * Math.min(1, p.age * 8); o.tone = 0; o.fire = p.hot * (0.75 + 0.25 * Math.sin(T * 17 + p.ph)); o.seed = p.ph; o.thick = 1;
      o.lx = o.lz = 0; o.under = 0; o.age = 0; o.over = 1;
    }
    this.embers.length = n;
  }

  /**
   * The two biggest fires near the eye light what is round them, in lights
   * lent by the effects: they are in the scene already, so nothing is
   * compiled again, and they are given back when the fire is out.
   */
  light(camera) {
    const fx = this.effects;
    if (!fx?.holdLight) return;
    const best = [];
    for (const [key, f] of this.fires) {
      if (f.heat < 0.12) continue;
      const s = this.size(f), d = camera ? Math.hypot(camera.position.x - f.x, camera.position.y - f.y, camera.position.z - f.z) : 0;
      if (d > 2500) continue;
      // One already lit keeps its light unless another is well ahead of it.
      const held = this.lit.some((l) => l.key === key);
      best.push({ key, f, s, v: (s.w * s.heat * (held ? 1.35 : 1)) / (60 + d) });
    }
    best.sort((a, b) => b.v - a.v);
    // Two lights, each for all that is burning round it: not both on one place.
    const two = best.slice(0, 1), far = best.find((b) => Math.hypot(b.f.x - best[0].f.x, b.f.z - best[0].f.z) > 38);
    if (far) two.push(far);
    for (const t of two) t.all = 0;
    for (const b of best) {
      const t = two.length > 1 && Math.hypot(b.f.x - two[1].f.x, b.f.z - two[1].f.z) < Math.hypot(b.f.x - two[0].f.x, b.f.z - two[0].f.z) ? two[1] : two[0];
      if (Math.hypot(b.f.x - t.f.x, b.f.z - t.f.z) < 70) t.all += Math.pow(b.s.w, 1.7) * Math.min(1, b.s.heat * 1.5);
    }
    best.length = 0; best.push(...two);
    this.lit = this.lit.filter((l) => best.some((b) => b.key === l.key) || (fx.releaseLight(l.light), false));
    for (const b of best) {
      let l = this.lit.find((q) => q.key === b.key);
      if (!l) {
        const light = fx.holdLight();
        if (!light) return;
        l = { key: b.key, light };
        light.color.setHex(0xff8a3c);
        this.lit.push(l);
      }
      // Its middle a third of the way up the flame; as bright as its size, and
      // moving about in it as the flame does.
      const t = this.time * 3 + b.f.phase, j = b.s.w * 0.12;
      l.light.position.set(b.f.x + Math.sin(t * 2.1) * j, b.f.y + b.s.h * 0.35 + 1.5 + Math.sin(t * 1.3) * j, b.f.z + Math.cos(t * 1.7) * j);
      // (By night the eye is open to it: it lights the ship from end to end.)
      const night = 1 + 2.5 * (this.dark || 0);
      l.light.intensity = 9 * Math.min(b.all, 1400) * night * b.f.flick * (fx.flashGain ?? 1);
      l.light.distance = (45 + 7 * Math.pow(b.all, 0.6)) * (1 + 0.4 * (this.dark || 0));
    }
  }

  write(camera) {
    const live = this.live, count = Math.min(live.length, MAX);
    if (camera && count > 1) {
      camera.updateMatrixWorld();
      const q = camera.matrixWorldInverse.elements;
      // Most negative is furthest; light goes over everything at its place.
      for (const c of live) c.depth = q[2] * c.x + q[6] * c.y + q[10] * c.z + q[14] + c.over;
      live.sort((a, b) => a.depth - b.depth);
      // (Sorted, the pool is in another order: it is only somewhere to keep them.)
      for (let i = 0; i < live.length; i++) this.pool[i] = live[i];
    }
    const [P, A, B, C] = this.at4.map((a) => a.array);
    let cx = 0, cy = 0, cz = 0;
    for (let i = 0; i < count; i++) {
      const c = live[i], j = i * 4;
      P[j] = c.x; P[j + 1] = c.y; P[j + 2] = c.z; P[j + 3] = c.f;
      A[j] = c.e; A[j + 1] = c.rot; A[j + 2] = (c.kind + 1) * c.side; A[j + 3] = c.keep;
      B[j] = c.tone; B[j + 1] = c.fire; B[j + 2] = c.seed; B[j + 3] = c.thick;
      C[j] = c.lx; C[j + 1] = c.lz; C[j + 2] = c.under; C[j + 3] = c.age;
      cx += c.x; cy += c.y; cz += c.z;
    }
    if (!count) {
      // One of no size, so the film and its shader are on the graphics card
      // before the first fire is lit.
      A[0] = 0; A[2] = 1; A[3] = 0; P[0] = P[1] = P[2] = P[3] = 0;
    }
    this.geo.instanceCount = Math.max(1, count);
    if (count) this.geo.boundingSphere.center.set(cx / count, cy / count, cz / count);
    for (const a of this.at4) {
      a.clearUpdateRanges();
      a.addUpdateRange(0, Math.max(1, count) * 4);
      a.needsUpdate = true;
    }
  }

  dispose() {
    for (const l of this.lit) this.effects?.releaseLight(l.light);
    this.lit.length = 0;
    this.scene.remove(this.mesh);
    this.geo.dispose();
    this.mat.dispose();
    this.fires.clear();
    this.puffs.length = 0;
    this.embers.length = 0;
  }
}
