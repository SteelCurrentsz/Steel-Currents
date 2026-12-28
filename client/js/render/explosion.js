// Explosions, played from film.
//
// A blast used to be worked out in the shader as a ball of noise, and a ball
// is what it looked like. These are pictures of the real thing: each kind was
// simulated once as burning gas, soot and thrown wreckage in three dimensions
// (build/explosion-sim.c), and what is played here is its film -- how thick
// the smoke is at every point, how bright the fire in it burns, how it takes
// the light from each side, and which way it is moving. So the smoke rolls
// over because it rolled over, the tongues of dirt slow in the air and fall
// because they did, and the same film is lit by whatever sun the battle has.
//
//   ground  high explosive on something solid: a fan of black tongues thrown
//           up out of a short hard fire, falling back round a standing cloud
//   fuel    petrol, oil and cordite: rolling fire going over to black soot
//   air     high explosive in the open air: a knot of black smoke that hangs
//   gun     a gun's charge: alight for an instant, then a bank of pale smoke in
//           great soft heads (see muzzleblast.js)
//
// A blast is a handful of cards, each playing one of these at its own size,
// speed and moment. Big things burn slowly: gas rises as the root of how big
// it is, so a magazine's film runs at a third of the speed of a shell's.
//
// Everything is pooled and drawn in one instanced draw, furthest first.

import * as THREE from '../../../vendor/three.module.js';
import { SMOKE_U, SMOKE_VERT, SMOKE_FRAG } from './softsmoke.js';

const KINDS = ['ground', 'fuel', 'air', 'gun'];
const FLASH = 4, RING = 5;
const CARDS = 1000;

// ---- the film, fetched once and shared by every scene ----------------------

const blank = (r, g, b) => {
  const t = new THREE.DataTexture(new Uint8Array([r, g, b, 255]), 1, 1);
  t.needsUpdate = true;
  return t;
};

/** Curls finer than the film has, for the edges and the relief close to. */
function curls() {
  const N = 128, d = new Uint8Array(N * N * 4);
  let s = 99173;
  const rnd = () => { s = (s * 1664525 + 1013904223) >>> 0; return s / 4294967296; };
  const field = () => {
    const out = new Float32Array(N * N);
    for (let o = 0, n = 8, a = 0.5; o < 4; o++, n *= 2, a *= 0.55) {
      const l = Float32Array.from({ length: n * n }, rnd);
      for (let y = 0; y < N; y++) for (let x = 0; x < N; x++) {
        const u = (x / N) * n, v = (y / N) * n, i = Math.floor(u), j = Math.floor(v);
        let f = u - i, g = v - j;
        f = f * f * (3 - 2 * f); g = g * g * (3 - 2 * g);
        const q = (p, r) => l[(r % n) * n + (p % n)];
        out[y * N + x] += a * ((q(i, j) * (1 - f) + q(i + 1, j) * f) * (1 - g) + (q(i, j + 1) * (1 - f) + q(i + 1, j + 1) * f) * g);
      }
    }
    // Spread over the whole range: summed noise huddles round its middle.
    let lo = Infinity, hi = -Infinity;
    for (const v of out) { if (v < lo) lo = v; if (v > hi) hi = v; }
    return out.map((v) => (v - lo) / (hi - lo));
  };
  const f = [field(), field(), field()];
  for (let i = 0; i < N * N; i++) { for (let c = 0; c < 3; c++) d[i * 4 + c] = f[c][i] * 255; d[i * 4 + 3] = 255; }
  const t = new THREE.DataTexture(d, N, N);
  t.wrapS = t.wrapT = THREE.RepeatWrapping;
  t.magFilter = THREE.LinearFilter;
  t.minFilter = THREE.LinearMipmapLinearFilter;
  t.generateMipmaps = true;
  t.needsUpdate = true;
  return t;
}

/** Everything the shaders read of the film; `ready` once it has all come. */
export const film = { u: null, meta: null, ready: false, loading: null, queue: [] };

export function filmUniforms() {
  if (film.u) return film.u;
  film.u = { uCurl: { value: curls() } };
  for (const k of [...KINDS, 'fire']) {
    film.u[`${k}A`] = { value: blank(0, 0, 0) };
    film.u[`${k}B`] = { value: blank(128, 128, 128) };
    film.u[`${k}M`] = { value: blank(128, 128, 128) };
  }
  return film.u;
}

/** How much of the film's detail a graphics preset (QUALITY in settings.js) is given. */
export const filmScale = (q) => {
  // Whole only where the screen can show it: on a phone or a tablet three quarters is all it could (60 MB less).
  const across = typeof window === 'undefined' ? 0 : Math.max(window.innerWidth, window.innerHeight) * Math.min(q.pixelRatio || 1.5, window.devicePixelRatio || 1);
  if (q.particles >= 1.3) return across && across < 1800 && q.particles < 2 ? 0.75 : 1;
  return q.particles >= 1 ? 0.75 : 0.5;
};

/**
 * Fetch it. `scale` 1 for the whole film, less for a device that is short of
 * memory: the first scene to ask decides. The sheets are handed to the
 * graphics card one a frame (see pump), before anything has gone off, so the
 * first shot of a battle is not the one that waits for them.
 */
export function loadFilm(scale) {
  if (film.loading || typeof Image === 'undefined' || typeof document === 'undefined') return;
  const fetch = async (from, kinds) => {
    const { FILM, SHEETS } = await from;
    const u = filmUniforms();
    await Promise.all(kinds.flatMap((k) => ['a', 'b', 'm'].map(async (s) => {
      const img = new Image();
      img.src = SHEETS[k][s];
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
      film.queue.push([u[`${k}${s.toUpperCase()}`], t]);
    })));
    return FILM;
  };
  // The blasts', the guns', and the fire's (see flames.js).
  film.loading = Promise.all([fetch(import('./explosionFilm.data.js'), KINDS.slice(0, 3)), fetch(import('./gunFilm.data.js'), ['gun']), fetch(import('./fireFilm.data.js'), ['fire']).catch((e) => { console.warn('fire film', e); return { kinds: {} }; })])
    .then(([a, g, b]) => {
      film.meta = { ...a, kinds: { ...a.kinds, ...g.kinds, ...b.kinds } };
      film.queue.push(null);
    }).catch((e) => { console.warn('explosion film', e); });
}

/** Hand the card the next sheet, if one is waiting. */
export function pump() {
  if (!film.queue.length) return;
  const q = film.queue.shift();
  if (q === null) { film.ready = true; return; }
  q[0].value.dispose();
  q[0].value = q[1];
}

// ---- the cards ---------------------------------------------------------------

/**
 * What burning gas looks like on film, by how bright it is: a dull red where
 * it is going out or seen through soot, orange, and white only at its hottest.
 */
export const FIRE_LIGHT = /* glsl */`
vec3 fireLight(float e) {
  return vec3(e, pow(e, 1.42) * 0.36, pow(e, 2.1) * 0.075);
}
`;

const VERT = /* glsl */`
attribute vec4 iP;   // where its middle is, and the frame it is on
attribute vec4 iA;   // half its width in metres, its turn, which film (and its sign: mirrored), how much of it is left
attribute vec4 iB;   // tone, fire, seed, thickness
attribute vec4 iC;   // how far the wind has carried its top (x, z), how upright it stands (under 0: how flat it lies), its age
uniform vec3 uSunDir;
varying vec2 vQ;
flat varying vec4 vA;
flat varying vec4 vB;
flat varying vec4 vC;
flat varying vec3 vSun;
varying float vUp;     // how far over the sea, for what stands clear of it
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
  vec4 mvPosition;
  float near = 1.0;
  vUp = 1.0;
  vPuff = vec3(0.0, ext, ext);
  vVoid = vec2(-1.0);
  vRay = vec3(0.0, 0.0, -1.0);
  if (kind > 4.5) {
    // Lying on the water.
    mvPosition = viewMatrix * vec4(iP.xyz + vec3(q.x, 0.0, -q.y) * ext, 1.0);
    vSun = vec3(0.0, 1.0, 0.0);
  } else {
    // Stood upright by the world, not by the camera: smoke goes up, whatever
    // way the aeroplane it is watched from is banking.
    vec3 U = mat3(viewMatrix) * vec3(0.0, 1.0, 0.0);
    float ul = length(U.xy);
    vec2 up = normalize(mix(vec2(0.0, 1.0), U.xy / max(ul, 1e-3), smoothstep(0.08, 0.35, ul)));
    vec2 rt = vec2(up.y, -up.x);
    float c = cos(iA.y), s = sin(iA.y);
    vec2 r = vec2(c * q.x - s * q.y, s * q.x + c * q.y);
    vec4 centre = viewMatrix * vec4(iP.xyz, 1.0);
    // From above, a standing cloud is seen foreshortened.
    float tall = iC.z < 0.0 ? mix(1.0, -iC.z, ul) : mix(1.0, clamp(ul, 0.6, 1.0), iC.z);
    vec3 p = centre.xyz;
    p.xy += (rt * r.x + up * r.y * tall) * ext;
    float h = r.y * 0.5 + 0.5;
    p += mat3(viewMatrix) * vec3(iC.x, 0.0, iC.y) * h * sqrt(max(h, 0.0));
    // It goes into the sea softly, not cut off along the swell.
    if (kind > 0.5 && kind < 3.5) vUp = (iP.y + (transpose(mat3(viewMatrix)) * (p - centre.xyz)).y) / clamp(ext * 0.3, 0.5, 9.0);
    // Brought toward the eye along the line of sight, so the plating it is
    // standing in does not cut a ruled edge across it; the same place and size
    // on the screen.
    vRay = transpose(mat3(viewMatrix)) * p;
    vPuff = vec3(-centre.z, ext, ext * (kind < 0.5 ? 0.45 : iC.z < 0.0 ? 0.4 : 0.62));
    if (kind < 3.5) vVoid = voidsOf(iP.xyz, ext, iC.w);
    float cd = length(centre.xyz);
    float pull = kind > 3.5 ? 0.9 : mix(0.55, 0.78, uSoft.x);
    p *= 1.0 - min(ext * pull, cd * 0.5) / max(cd, 1e-3);
    // And let go as the eye goes into it, rather than filling the picture.
    near = smoothstep(0.12, 0.7, cd / max(ext, 1.0));
    mvPosition = vec4(p, 1.0);
    vec3 S = mat3(viewMatrix) * uSunDir;
    vec2 l = vec2(dot(S.xy, rt), dot(S.xy, up));
    l = vec2(c * l.x + s * l.y, -s * l.x + c * l.y);
    vSun = normalize(vec3(l.x * side, l.y, S.z));
  }
  if (kind < 3.5) vQ.x *= side;
  vA = vec4(iP.w, kind, iA.w, near);
  vB = iB;
  vC = iC;
  gl_Position = projectionMatrix * mvPosition;
  #include <logdepthbuf_vertex>
  #include <fog_vertex>
}`;

const FRAG = /* glsl */`
uniform sampler2D uCurl;
${KINDS.map((k) => `uniform sampler2D ${k}A; uniform sampler2D ${k}B; uniform sampler2D ${k}M;`).join('\n')}
uniform vec3 uSun;      // the sun on a white wall, over pi
uniform vec3 uSky;      // the sky's light on it
uniform vec3 uGround;   // and the sea's
uniform vec4 uFilm;     // frames across a sheet, frames, em, ep
uniform float uMove;
varying vec2 vQ;
flat varying vec4 vA;   // frame, kind, keep, near
flat varying vec4 vB;   // tone, fire, seed, thickness
flat varying vec4 vC;
flat varying vec3 vSun;
varying float vUp;
#include <common>
#include <fog_pars_fragment>
#include <logdepthbuf_pars_fragment>

vec2 cell(float f, vec2 uv) {
  float g = uFilm.x, row = floor(f / g + 0.001);
  // Kept half a texel in, so no frame shows the edge of its neighbour.
  uv = clamp(uv, 0.004, 0.996);
  return vec2((f - row * g + uv.x) / g, 1.0 - (row + 1.0 - uv.y) / g);
}
// The film is on a set of sheets a kind; which is the card's own, so the
// slopes are worked out before the choice is made.
vec4 sheet(int s, vec2 at, vec2 dx, vec2 dy) {
  float k = vA.y;
  if (k < 0.5) return s == 0 ? textureGrad(groundA, at, dx, dy) : s == 1 ? textureGrad(groundB, at, dx, dy) : textureGrad(groundM, at, dx, dy);
  if (k > 2.5) return s == 0 ? textureGrad(gunA, at, dx, dy) : s == 1 ? textureGrad(gunB, at, dx, dy) : textureGrad(gunM, at, dx, dy);
  if (k < 1.5) return s == 0 ? textureGrad(fuelA, at, dx, dy) : s == 1 ? textureGrad(fuelB, at, dx, dy) : textureGrad(fuelM, at, dx, dy);
  return s == 0 ? textureGrad(airA, at, dx, dy) : s == 1 ? textureGrad(airB, at, dx, dy) : textureGrad(airM, at, dx, dy);
}
${FIRE_LIGHT}
${SMOKE_FRAG}
void main() {
  #include <logdepthbuf_fragment>
  float keep = vA.z;
  vec3 col;
  float a;
  if (vA.y > 4.5) {
    // The blast running out over the sea, whipping its skin white.
    float r = length(vQ), t = vC.w;
    if (r > 1.0) discard;
    float n = texture2D(uCurl, vQ * 1.6 + vB.z).r, n2 = texture2D(uCurl, vQ * 5.0 - vB.z).g;
    float front = 0.96 - 0.08 * n;
    a = smoothstep(front - 0.42, front, r) * (1.0 - smoothstep(front, front + 0.03, r));
    a *= smoothstep(0.25, 0.8, n2 * 0.7 + n * 0.5) * keep * vB.w;
    if (a < 0.004) discard;
    col = vec3(0.62) * (uSun * 0.7 + uSky);
  } else if (vA.y > 3.5) {
    // The flash: light, with no edge to it, broken into rays by what is in
    // its way. Added, so it covers nothing.
    float r = length(vQ);
    if (r > 1.0) discard;
    float ang = atan(vQ.y, vQ.x) * 0.159155;
    float ray = texture2D(uCurl, vec2(ang * 2.0 + vB.z, 0.13 + vB.z)).r;
    float ray2 = texture2D(uCurl, vec2(ang * 5.0 - vB.z, 0.61)).g;
    float q = r / (0.80 + 0.22 * ray * ray2 + 0.14 * ray);
    q *= 0.72 + 0.56 * texture2D(uCurl, vQ * 1.3 + vB.z).b;
    float e = exp(-q * q * 48.0) * 12.0 + exp(-q * 6.0) * 1.5;
    e *= (1.0 - smoothstep(0.55, 1.0, r)) * keep;
    if (e < 0.004) discard;
    col = fireLight(e) * vB.y + vec3(0.25, 0.22, 0.18) * e;
    a = 0.0;
  } else {
    vec2 uv = vQ * 0.5 + 0.5;
    // The curls ride out with the cloud and turn over slowly in it.
    vec2 cuv = vQ * 0.9 + vB.z * 7.0;
    vec3 n1 = texture2D(uCurl, cuv + vec2(0.0, -vC.w * 0.012)).rgb;
    // (A gun's smoke is soft: it has no use for the finer curls.)
    float gun = step(2.5, vA.y);
    vec2 cx = dFdx(cuv) * 3.1, cy = dFdy(cuv) * 3.1;
    vec3 n2 = n1.gbr;
    if (gun < 0.5) n2 = textureGrad(uCurl, cuv * 3.1 + n1.xy * 0.12 + vec2(vC.w * 0.017, 0.0), cx, cy).rgb;
    uv += (n1.xy - 0.5) * 0.014 + (n2.xy - 0.5) * 0.010;
    if (uv.x < 0.0 || uv.x > 1.0 || uv.y < 0.0 || uv.y > 1.0) discard;
    float f0 = floor(vA.x), k = vA.x - f0, f1 = min(f0 + 1.0, uFilm.y - 1.0);
    vec2 dx = dFdx(uv) / uFilm.x, dy = dFdy(uv) / uFilm.x;
    // Between one frame and the next, everything is carried along the way it
    // was going rather than one picture being faded into the other.
    vec2 mv = (sheet(2, cell(f0, uv), dx, dy).xy - 0.50196) * 2.0 * uMove;
    vec2 c0 = cell(f0, uv - mv * k), c1 = cell(f1, uv + mv * (1.0 - k));
    vec3 A = mix(sheet(0, c0, dx, dy).rgb, sheet(0, c1, dx, dy).rgb, k);
    if (A.r < 0.012 && A.g < 0.02) discard;
    vec3 B = mix(sheet(1, c0, dx, dy).rgb, sheet(1, c1, dx, dy).rgb, k);
    B *= B;
    float top = A.b * A.b;

    float n = n1.r * 0.55 + n2.g * 0.45;
    // Thin smoke is torn, not faded: the curls eat into the edges, and at the
    // last into the whole of it, the thick knots going last.
    // (A gun's smoke is great soft heads, and keeps the film's own.)
    float edge = 4.0 * A.r * (1.0 - A.r);
    a = clamp(A.r + (n - 0.5) * mix(0.75, 0.32, gun) * edge, 0.0, 1.0);
    // And it goes as smoke goes: the same stuff spread through more and more
    // air, so the edges are lost first, the thick of it last, and nothing is
    // ever a flat shape turned half transparent.
    float gone = 1.0 - keep;
    float tau = -log(1.0 - min(a, 0.992)) * vB.w;
    tau *= exp(-2.7 * gone * gone * (0.55 + 0.9 * (1.0 - n1.r))) * smoothstep(0.0, 0.3, keep);
    tau *= smokeLeft(min(1.0, dot(vQ, vQ)), n1.g);
    a = 1.0 - exp(-tau);
    // Where it stands on something, it comes up out of it rather than being
    // ruled off along it.
    if (vA.y < 0.5) a *= smoothstep(0.0, 0.11, uv.y - 0.012 - n1.r * 0.05);
    a *= vA.w * smoothstep(0.0, 1.0, vUp);

    // The light on it: the sun off whichever side it is on, through the edges
    // when it is behind; the sky above, and what the sea sends back.
    vec3 w = vSun * vSun;
    float lit = w.x * (vSun.x > 0.0 ? B.r : B.g)
              + w.y * (vSun.y > 0.0 ? top : 0.12 * B.b)
              + w.z * (vSun.z > 0.0 ? B.b : 0.10 + 0.9 * pow(1.0 - A.r, 1.5));
    float relief = mix(0.72 + 0.56 * (n1.b * 0.5 + n2.b * 0.5), 0.88 + 0.24 * n1.b, gun);
    // Thick pale smoke is dark in its folds and bright on its heads.
    lit = mix(lit, lit * (0.42 + 1.15 * lit), gun);
    vec3 light = uSun * lit * relief * relief + uSky * mix(0.20 + 0.52 * top + 0.28 * B.b, 0.10 + 0.60 * top + 0.16 * B.b, gun) * relief + uGround * (0.25 + 0.3 * B.b) * (1.0 - top);
    // Burnt oil and cordite are near black; dust, paint and steam are not. No
    // cloud is all one shade.
    float tone = max(0.0, vB.x + (n1.g - 0.5) * 0.10);
    vec3 soot = mix(vec3(0.030, 0.027, 0.025), vec3(0.34, 0.31, 0.275), min(tone, 1.0));
    soot = mix(soot, vec3(0.74, 0.76, 0.78), clamp(tone - 1.0, 0.0, 1.0));
    col = soot * light;

    // And the fire in it, dirty with its own soot.
    // (A gun's is alight all through: its creases glow with what is round them.)
    float hot = A.g;
    if (gun > 0.5 && vA.x < 30.0) {
      vec2 wide = vec2(max(length(dx) + length(dy), 0.012 / uFilm.x));
      float round = sheet(0, c0, vec2(wide.x * 5.0, 0.0), vec2(0.0, wide.y * 5.0)).g;
      hot = mix(hot, round, 0.62);
    }
    if (hot > 0.01 && vB.y > 0.0) {
      float e = pow(hot, uFilm.w) * uFilm.z * vB.y;
      e *= mix(0.30 + 1.25 * smoothstep(0.18, 0.80, n1.b * 0.45 + n2.r * 0.55), 0.35 + 1.3 * n1.b, gun);
      col += fireLight(e) * 1.7 / max(A.r, 0.25);
    }
    if (a < 0.004) discard;
  }
  gl_FragColor = vec4(col, 1.0);
  #include <tonemapping_fragment>
  #include <colorspace_fragment>
  // Multiplied through by its own cover, for one blend: smoke hides what is
  // behind it, and light (cover nought) is only added.
  if (vA.y > 3.5 && vA.y < 4.5) {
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

const rand = (a, b) => a + Math.random() * (b - a);
const PI = Math.PI;

/** The sun and sky `o`'s scene is lit by now, put in its material, so smoke and ships agree. */
export function litBy(o) {
  // Looked for again now and then until it is there: a scene may be lit late.
  if (!o.lamps || (!o.lamps.sun && (o.looked = (o.looked || 0) + 1) % 60 === 0)) {
    o.lamps = { sun: null, hemi: null };
    o.scene.traverse?.((l) => {
      if (l.isDirectionalLight && (!o.lamps.sun || l.intensity > o.lamps.sun.intensity)) o.lamps.sun = l;
      if (!o.lamps.hemi && l.isHemisphereLight) o.lamps.hemi = l;
    });
  }
  const u = o.mat.uniforms, { sun, hemi } = o.lamps;
  if (sun) {
    u.uSunDir.value.copy(sun.position);
    if (sun.target) u.uSunDir.value.sub(sun.target.position);
    u.uSunDir.value.normalize();
    u.uSun.value.copy(sun.color).multiplyScalar(sun.intensity * (sun.userData.film || 1) / PI * 1.5);
  }
  if (hemi) {
    const k = hemi.intensity * (hemi.userData.film || 1) / PI;
    u.uSky.value.copy(hemi.color).multiplyScalar(k);
    u.uGround.value.copy(hemi.groundColor).multiplyScalar(k);
  }
}

/** One pool of blasts, from a stick of bombs down to a burning drum going up. */
export class ExplosionSystem {
  constructor(scene, { slots = CARDS, film: scale = 1 } = {}) {
    this.scene = scene;
    // (x, y, z, scale): the wreckage a blast throws, handed in by whoever
    // owns the effects (see blast).
    this.remains = null;
    // Metres a second over the water.
    this.wind = { x: 3, z: 1.5 };
    this.max = Math.max(CARDS, slots);
    this.cards = [];
    this.live = [];
    this.lamps = null;

    const g = new THREE.InstancedBufferGeometry();
    g.setAttribute('position', new THREE.Float32BufferAttribute([-0.5, -0.5, 0, 0.5, -0.5, 0, 0.5, 0.5, 0, -0.5, 0.5, 0], 3));
    g.setIndex([0, 1, 2, 0, 2, 3]);
    this.at = ['iP', 'iA', 'iB', 'iC'].map((n) => {
      const a = new THREE.InstancedBufferAttribute(new Float32Array(this.max * 4), 4);
      a.setUsage(THREE.DynamicDrawUsage);
      g.setAttribute(n, a);
      return a;
    });
    g.instanceCount = 1;
    g.boundingSphere = new THREE.Sphere(new THREE.Vector3(), 1);
    this.geo = g;
    this.mat = new THREE.ShaderMaterial({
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
    Object.assign(this.mat.uniforms, SMOKE_U);
    // The air it goes off in, and what is in its way (see smokeair.js): the scene's, if it has one.
    this.air = null;
    // The film's own, by reference: every scene plays the same one.
    if (typeof document !== 'undefined') Object.assign(this.mat.uniforms, filmUniforms());
    this.mesh = new THREE.Mesh(g, this.mat);
    this.mesh.frustumCulled = false;
    this.mesh.matrixAutoUpdate = false;
    this.mesh.renderOrder = 11;
    this.mesh.userData.alwaysDraw = true;
    scene.add(this.mesh);
    loadFilm(scale);
  }

  /** A blast is felt by the smoke already hanging there; see SmokeAir.kick. */
  shove(x, y, z, size, power, kind) {
    this.air?.kick(x, y, z, size * 1.9, (9 + 2.4 * Math.sqrt(size)) * (0.8 + 0.6 * power), { draw: size >= 18 && kind !== 'air' ? 3 + 0.4 * Math.sqrt(size) : 0 });
  }

  light() { litBy(this); }

  /**
   * One card: a film, playing.
   * @param o.kind   'ground', 'fuel', 'air' or 'gun' (or 'flash', 'ring')
   * @param o.w      half how wide it is on its last frame, metres
   * @param o.life   how long it stands, seconds, the film and after
   * @param o.rate   how fast the film runs; off its size when not given
   * @param o.from   where in the film it starts, 0 to 1
   * @param o.tone   0 burnt oil, 1 pale dust, 2 spray and steam
   * @param o.fire   how bright its fire is; 0 for smoke alone
   * @param o.thick  how solid
   * @param o.drag   how soon what it was thrown with is spent
   * @param o.rise   metres a second it goes on climbing
   * @param o.pale   how much paler it has gone by half its life, as the air gets into it
   * @param o.kick   seconds of the film it goes through at once, in about `kickT` seconds, before it runs at `rate`
   * @param o.flat   how tall it is against its width, for a bank lying on the sea
   */
  card(o) {
    if (!Number.isFinite(o.x) || !Number.isFinite(o.y) || !Number.isFinite(o.z)) return null;
    const kind = o.kind === 'flash' ? FLASH : o.kind === 'ring' ? RING : KINDS.indexOf(o.kind);
    const c = {
      kind, x: o.x, y: o.y, z: o.z, w: o.w,
      vx: o.vx || 0, vy: o.vy || 0, vz: o.vz || 0, drag: o.drag ?? 1.2, rise: o.rise || 0,
      age: -(o.delay || 0), life: o.life ?? 8, rate: o.rate ?? 1.05 * Math.min(2.2, Math.max(0.42, Math.sqrt(16 / o.w))),
      from: o.from || 0, tone: o.tone ?? 0.2, fire: o.fire ?? 1, thick: o.thick ?? 1,
      rot: o.rot || 0, turn: o.turn || 0, side: Math.random() < 0.5 ? -1 : 1, seed: Math.random(),
      drift: o.drift ?? (kind === 0 ? 0 : 1), flat: o.flat || 0, pale: o.pale || 0, kick: o.kick || 0, kickT: o.kickT || 0.07,
    };
    if (kind < FLASH && !o.kick) c.kick = (kind === 1 ? 0.5 : 0.24) / Math.min(1.6, c.rate);
    // Full, the one most nearly gone makes way, and a flak puff before a
    // ship's smoke: never the one just gone off.
    if (this.cards.length >= this.max) {
      let k = 0, worst = -Infinity;
      this.cards.forEach((q, i) => { const e = q.age / q.life - 0.12 * Math.log2(Math.max(1, q.w)); if (e > worst) { worst = e; k = i; } });
      this.cards[k] = c;
    } else this.cards.push(c);
    return c;
  }

  /** The light of it, for a tenth of a second: too bright to have an edge. */
  flash(x, y, z, w, { delay = 0, life = 0.13 } = {}) {
    this.card({ kind: 'flash', x, y, z, w, life, delay, drift: 0 });
  }

  /** The blast going out over the water. */
  ring(x, z, w, { life = 1.1, y = 1.2 } = {}) {
    this.card({ kind: 'ring', x, y, z, w, life, thick: 0.55, drift: 0 });
  }

  /**
   * Smoke, with no fire in it: gouts coming off a place, each climbing and
   * leaning away on its own, `w` metres across at the end.
   */
  smoke(x, y, z, w, { n = 3, life = 14, tone = 0.12, rise = 2.5, spread = 0.5, over = 1.2, delay = 0, thick = 0.9, from = 0.3 } = {}) {
    for (let i = 0; i < n; i++) {
      const a = Math.random() * PI * 2, d = Math.sqrt(Math.random()) * w * spread;
      this.card({
        kind: Math.random() < 0.6 ? 'air' : 'fuel', x: x + Math.cos(a) * d, y: y + Math.random() * w * 0.3, z: z + Math.sin(a) * d,
        w: w * rand(0.75, 1.2), delay: delay + (n > 1 ? (i / n) * over : 0) + Math.random() * 0.1, life: life * rand(0.75, 1.2),
        from: from + Math.random() * 0.12, fire: 0, tone: Math.max(0, tone + rand(-0.05, 0.06)), thick: thick * rand(0.8, 1.05),
        rise: rise * rand(0.7, 1.3), vy: rise * rand(0.4, 1.4), rot: rand(-0.9, 0.9), turn: rand(-0.03, 0.03),
      });
    }
  }

  /**
   * Set one off.
   * @param size   how big a blast: its fire is about this far across the
   *               middle, its smoke comes to three times that.
   * @param kind   'ground' (on something solid), 'fuel' or 'air'
   * @param debris whether it throws wreckage; 0 for none
   * @param power  0 for a drum going up, 1 for a magazine: more fire in it
   * @param plume  a column of smoke left standing over it
   * @param vel    how fast what went up was going, metres a second
   * @param linger how long the smoke hangs about, against the usual
   */
  blast(x, y, z, {
    size = 40, kind = 'ground', debris = 0, plume = false, power = 0.3, ring = false,
    linger = 1, vel = null, tone = null, flash = true, fire = 1,
  } = {}) {
    const w = size * 1.45, hold = 11 + 2.8 * Math.sqrt(size);
    const vx = vel?.x || 0, vy = vel?.y || 0, vz = vel?.z || 0;
    this.shove(x, y, z, size, power, kind);
    if (flash) this.flash(x, y + (kind === 'ground' ? size * 0.3 : 0), z, size * (1.7 + 0.8 * power));
    const c = { x, y, z, vx, vy, vz, w, life: hold * linger, fire: fire * (0.9 + 0.5 * power), rise: kind === 'ground' ? 0 : 0.6 + 0.03 * size };
    if (kind === 'ground') {
      this.card({ ...c, kind, life: hold * linger * 0.8, tone: tone ?? 0.20, rot: rand(-0.08, 0.08) });
      // Fire of its own up out of the middle of it: what was in there to burn.
      if (power > 0.05) {
        this.card({ ...c, kind: 'fuel', y: y + size * 0.35, w: w * rand(0.6, 0.72) * (0.85 + 0.4 * power), vy: size * 0.35,
          tone: 0.06, rot: rand(-0.5, 0.5), life: hold * linger * 0.85, rise: 1.2 + 0.04 * size });
      }
    } else {
      this.card({ ...c, kind, tone: tone ?? (kind === 'air' ? 0.10 : 0.05), rot: rand(-0.6, 0.6) });
    }
    if (plume) this.smoke(x, y + size * 0.6, z, w * 0.62, { n: 4, life: hold * linger * 1.5, tone: 0.08, rise: 3 + 0.06 * size, over: 2.6, delay: 0.7 });
    if (ring) this.ring(x, z, size * 4.5);
    if (debris > 0 && this.remains) this.remains(x, y, z, Math.min(4, Math.max(0.4, (size - 4) / 5.5)));
  }

  /**
   * One card in the air as it really is: round what is solid, shoved by what
   * goes off by it. The wind on it is not in its own speed, so it is put in
   * for the asking and taken out again. A fireball is hardly moved: it is the blast.
   */
  stir(c, e, mid, up, hold, step) {
    const W = this.wind, wx = W.x * up * c.drift * hold, wz = W.z * up * c.drift * hold, wy = c.rise * hold;
    c.vx += wx; c.vy += wy; c.vz += wz;
    this.air.feel(c, e, step, c.age, mid, c.fire > 0 ? Math.min(1, 0.12 + Math.max(0, c.age - 0.4) * 0.6) : 1);
    c.vx -= wx; c.vy -= wy; c.vz -= wz;
    c.cy = c.y + mid;
  }

  /** Kept for callers that tell it the window has changed; the film needs no telling. */
  resize() {}

  update(dt, camera = null) {
    pump();
    this.light();
    const meta = film.meta;
    if (meta) {
      this.mat.uniforms.uFilm.value.set(meta.grid, meta.frames, meta.em, meta.ep);
      this.mat.uniforms.uMove.value = meta.mv;
    }
    const live = this.live;
    live.length = 0;
    const W = this.wind;
    for (let i = this.cards.length - 1; i >= 0; i--) {
      const c = this.cards[i];
      c.age += dt;
      if (c.age >= c.life) {
        const last = this.cards.pop();
        if (last !== c) this.cards[i] = last;
        continue;
      }
      if (c.age < 0) continue;
      const t = c.age, step = Math.min(dt, t);
      if (c.kind >= FLASH) {
        const k = t / c.life;
        c.f = 0; c.lx = c.lz = 0; c.cy = c.y;
        if (c.kind === FLASH) { c.e = c.w * (0.55 + 0.45 * Math.min(1, t / 0.05)); c.keep = Math.pow(1 - k, 2.2); } else {
          // Slowing as it spreads its strength over a longer and longer rim.
          c.e = c.w * Math.pow(k, 0.55); c.keep = Math.min(1, k * 8) * Math.pow(1 - k, 1.4);
        }
        live.push(c);
        continue;
      }
      if (!film.ready) continue;
      const m = meta.kinds[KINDS[c.kind]], n = meta.frames - 1;
      // The film runs at its own speed over the violent part, and slower and
      // slower after: it never comes to a last frame and stops.
      // It starts with a kick: the first gas leaves at hundreds of metres a
      // second however big the blast is, and only after that does it climb as
      // slowly as its size asks.
      const run = c.from * m.tend + t * c.rate + (c.from > 0 ? 0 : c.kick * (1 - Math.exp(-t / c.kickT))), half = 0.5 * m.tend;
      const s = run <= half ? run : half + half * (1 - Math.exp(-(run - half) / half));
      c.f = Math.min(n, Math.max(0, meta.frames * Math.pow(s / m.tend, 1 / m.pow) - 0.6));
      const i0 = Math.floor(c.f), i1 = Math.min(n, i0 + 1), k = c.f - i0;
      // Past the film, the cloud goes on spreading as the air gets into it.
      const after = Math.max(0, run - m.tend * 0.6) / m.tend;
      const e = c.w * (m.size[i0] * (1 - k) + m.size[i1] * k) * (1 + 0.22 * Math.sqrt(after) + 0.10 * after);
      const mid = c.w * (m.mid[i0] * (1 - k) + m.mid[i1] * k);
      // What it was thrown with dies away; the wind takes hold as it does.
      const d = Math.exp(-c.drag * step), hold = 1 - Math.exp(-t * 0.9);
      c.vx *= d; c.vy *= d; c.vz *= d;
      const up = this.air ? this.air.shear(c.y) : 1;
      c.x += (c.vx + W.x * up * c.drift * hold) * step;
      c.y += (c.vy + c.rise * hold) * step;
      c.z += (c.vz + W.z * up * c.drift * hold) * step;
      c.rot += c.turn * step;
      // A cloud standing on what it came out of leans: its foot stays.
      const lean = c.drift < 1 ? (1 - c.drift) * Math.min(t * 0.55 * hold, 1.4 * e / (Math.hypot(W.x, W.z) + 0.1)) : 0;
      c.lx = W.x * lean; c.lz = W.z * lean;
      c.e = e;
      // The same smoke over more and more air: thinner all the while.
      c.thin = 1 / (1 + 0.45 * after);
      c.cy = c.y + (c.kind === 0 ? e * 0.97 : mid);
      if (this.air && c.kind > 0 && c.drift > 0 && !c.flat) this.stir(c, e, mid, up, hold, step);
      c.keep = Math.min(1, (c.life - t) / (c.life * 0.62));
      if (c.from > 0) c.keep = Math.min(c.keep, 0.25 + t / 0.9);
      live.push(c);
    }
    const count = Math.min(live.length, this.max);
    if (camera && count > 1) {
      camera.updateMatrixWorld();
      const q = camera.matrixWorldInverse.elements;
      // Most negative is furthest; light goes over everything at its place.
      for (const c of live) c.depth = q[2] * c.x + q[6] * c.cy + q[10] * c.z + q[14] + (c.kind === FLASH ? c.e : 0);
      live.sort((a, b) => a.depth - b.depth);
    }
    const [P, A, B, C] = this.at.map((a) => a.array);
    let cx = 0, cy = 0, cz = 0;
    for (let i = 0; i < count; i++) {
      const c = live[i], j = i * 4;
      P[j] = c.x; P[j + 1] = c.cy; P[j + 2] = c.z; P[j + 3] = c.f;
      A[j] = c.e; A[j + 1] = c.rot; A[j + 2] = (c.kind + 1) * c.side; A[j + 3] = c.keep;
      B[j] = c.tone + c.pale * Math.min(1, 2 * c.age / c.life); B[j + 1] = c.fire; B[j + 2] = c.seed; B[j + 3] = c.thick * (c.thin ?? 1) / (1 + 0.35 * (c.torn || 0));
      C[j] = c.lx; C[j + 1] = c.lz; C[j + 2] = c.flat ? -c.flat : c.kind === 0 ? 1 : 0.35; C[j + 3] = c.age;
      cx += c.x; cy += c.cy; cz += c.z;
    }
    if (!count) {
      // One card of no size, so the film and its shader are on the graphics
      // card before the first shot is fired.
      A[0] = 0; A[2] = 1; A[3] = 0; P[0] = P[1] = P[2] = P[3] = 0;
    }
    this.geo.instanceCount = Math.max(1, count);
    if (count) this.geo.boundingSphere.center.set(cx / count, cy / count, cz / count);
    for (const a of this.at) {
      a.clearUpdateRanges();
      a.addUpdateRange(0, Math.max(1, count) * 4);
      a.needsUpdate = true;
    }
  }
}
