// The sea thrown off a ship's bow as she drives into it.
//
// Played from film, as the shell splashes and the blasts are. A length of water
// driven up and out along a ship's flare was simulated once (build/splash-sim.c,
// kinds 4 to 7): it leaves her plating as a sheet, frays into ropes along its
// lip, tears open, hangs, and comes down as spray that the air has slowed. There
// are two takes of it from abeam of her, where it is a curtain, and two from
// ahead, where it is a wing standing out from her side; whichever the eye is
// nearer to is the one that is played.
//
// Breakers says where her bow has struck the sea and how hard; this flies what
// comes of it. Many lengths of it, each a little after the last and of its own
// height, are one curtain running aft along her. It leaves with some of her way
// on it, the air takes that off, and she runs on through where it was, so it
// goes aft past her; it never goes inside her, and the wind has the top of it.

import * as THREE from '../../../vendor/three.module.js';
import { filmScale, filmUniforms, litBy } from './explosion.js';
import { SMOKE_U } from './softsmoke.js';

/** Lengths of it in the air at once, on the best preset. */
const CARDS = 340;
/** The film, fetched once and shared by every scene. */
export const film = { u: null, meta: null, ready: false, loading: false, queue: [] };
const TAKES = ['abeamA', 'abeamB', 'aheadA', 'aheadB'];

function sheets() {
  if (film.u) return film.u;
  const blank = (v) => { const t = new THREE.DataTexture(new Uint8Array([v, v, v, 255]), 1, 1); t.needsUpdate = true; return { value: t }; };
  film.u = { uA: blank(0), uB: blank(128), uM: blank(128) };
  return film.u;
}

function load(scale) {
  if (film.loading || typeof Image === 'undefined' || typeof document === 'undefined') return;
  film.loading = true;
  import('./bowFilm.data.js').then(async ({ FILM, SHEETS }) => {
    const u = sheets();
    await Promise.all(['a', 'b', 'm'].map(async (s) => {
      const img = new Image();
      img.src = SHEETS[s];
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
      film.queue.push([u[`u${s.toUpperCase()}`], t]);
    }));
    film.meta = FILM;
    film.queue.push(null);
  }).catch((e) => { console.warn('bow film', e); });
}

/** The next sheet to the graphics card, one a frame. */
function pump() {
  if (!film.queue.length) return;
  const q = film.queue.shift();
  if (q === null) { film.ready = true; return; }
  q[0].value.dispose();
  q[0].value = q[1];
}

const VERT = /* glsl */`
attribute vec4 iP;   // where it leaves the sea, and the frame it is on
attribute vec4 iA;   // half its width, its height, how solid, which take (and its sign: mirrored)
attribute vec4 iB;   // how far the wind has its top (x, z), seed, age over life
attribute vec4 iC;   // the way it was thrown (x, z), her side on the picture from the middle of it, how far overhead the eye is
uniform vec3 uSunDir;
varying vec2 vUv;
varying float vDeep;    // how far off the eye this is
flat varying vec4 vA;   // frame, column and row of the take, how solid
flat varying vec4 vB;   // seed, age, height, half as thick as it is
flat varying vec3 vSun; // along its right, up, and out of it at the eye
#include <common>
#include <fog_pars_vertex>
#include <logdepthbuf_pars_vertex>
void main() {
  vec2 q = vec2(position.x * 2.0, position.y + 0.5);
  float take = abs(iA.w) - 1.0, ahead = step(1.5, take), side = sign(iA.w);
  vec2 to = cameraPosition.xz - iP.xz;
  to /= max(length(to), 1e-3);
  vec2 rt = vec2(to.y, -to.x), out2 = iC.xy;
  // Its right on the screen: across the line of sight; and from well overhead, along her.
  vec2 al = vec2(-out2.y, out2.x);
  al *= dot(al, rt) < 0.0 ? -1.0 : 1.0;
  vec2 r2 = normalize(mix(rt, al, (1.0 - ahead) * iC.w));
  // From ahead, her side is at one edge of the picture and the wing stands out from it.
  if (ahead > 0.5) side = dot(rt, out2) < 0.0 ? -1.0 : 1.0;
  vec3 p = iP.xyz;
  p.xz += r2 * (q.x * iA.x - ahead * side * iC.z);
  // It leans out from her; looked down on, that is most of what is seen of it.
  float lean = (1.0 - ahead) * mix(0.10, 0.86, iC.w);
  p.y += q.y * iA.y * sqrt(1.0 - lean * lean);
  p.xz += out2 * q.y * iA.y * lean;
  p.xz += iB.xy * q.y * sqrt(q.y);
  vUv = vec2(q.x * side * 0.5 + 0.5, q.y);
  vSun = vec3(dot(uSunDir.xz, r2) * side, uSunDir.y, dot(uSunDir.xz, to));
  vec4 mvPosition = viewMatrix * vec4(p, 1.0);
  // Toward the eye along the line of sight on her near side, so the swell and her plating
  // don't rule lines across it. On her far side she stands before it.
  float cd = length(mvPosition.xyz), near = smoothstep(-0.15, 0.35, dot(to, out2));
  mvPosition.xyz *= 1.0 - near * min(iA.x * 0.16 + 0.3, cd * 0.4) / max(cd, 1e-3);
  vDeep = -mvPosition.z;
  vA = vec4(iP.w, mod(take, 2.0), floor(take * 0.5 + 0.01), iA.z * smoothstep(0.2, 1.1, cd / max(iA.x, 1.0)));
  vB = vec4(iB.z, iB.w, iA.y, 0.25 + 0.22 * iA.x);
  gl_Position = projectionMatrix * mvPosition;
  #include <logdepthbuf_vertex>
  #include <fog_vertex>
}`;

const FRAG = /* glsl */`
uniform sampler2D uA, uB, uM, uCurl;
uniform highp sampler2D uSceneZ;
uniform vec3 uSoft;
uniform vec3 uSun, uSky, uGround;   // on a white wall, over pi
uniform vec4 uFilm;                 // columns and rows of a take, frames, furthest move
varying vec2 vUv;
varying float vDeep;
flat varying vec4 vA;
flat varying vec4 vB;
flat varying vec3 vSun;
#include <common>
#include <fog_pars_fragment>
#include <logdepthbuf_pars_fragment>
vec2 cell(float f, vec2 uv) {
  float row = floor(f / uFilm.x + 0.001);
  uv = clamp(uv, 0.008, 0.992);
  return vec2((f - row * uFilm.x + uv.x + vA.y * uFilm.x) / (uFilm.x * 2.0), 1.0 - (row + 1.0 - uv.y + vA.z * uFilm.y) / (uFilm.y * 2.0));
}
void main() {
  #include <logdepthbuf_fragment>
  vec2 uv = vUv;
  float f0 = floor(vA.x), k = vA.x - f0, f1 = min(f0 + 1.0, uFilm.z - 1.0);
  vec2 per = 0.5 / uFilm.xy, dx = dFdx(uv) * per, dy = dFdy(uv) * per;
  vec3 n1 = texture2D(uCurl, uv * vec2(1.3, 0.9) + vB.x * 7.0).rgb;
  vec3 n2 = texture2D(uCurl, uv * vec2(5.3, 3.1) + n1.xy * 0.1 - vB.x * 3.0).rgb;
  // No two lengths of it alike: each is pulled about by its own seed.
  uv += (n1.xy - 0.5) * vec2(0.07, 0.05) * uv.y + (n2.xy - 0.5) * vec2(0.012, 0.010);
  // Between one frame and the next everything is carried along the way it was going.
  vec2 mv = (textureGrad(uM, cell(f0, uv), dx, dy).xy - 0.50196) * 2.0 * uFilm.w;
  vec2 c0 = cell(f0, uv - mv * k), c1 = cell(f1, uv + mv * (1.0 - k));
  vec3 A = mix(textureGrad(uA, c0, dx, dy).rgb, textureGrad(uA, c1, dx, dy).rgb, k);
  if (A.r < 0.01) discard;
  vec3 B = mix(textureGrad(uB, c0, dx, dy).rgb, textureGrad(uB, c1, dx, dy).rgb, k);
  A.yz *= A.yz; B.xy *= B.xy;
  vec3 w = vSun * vSun;
  float sky = A.y, heavy = B.z;
  // Off whichever side the sun is on; from behind it the thin of it is brighter than any.
  float lit = w.x * (vSun.x > 0.0 ? B.r : B.g) + w.y * (vSun.y > 0.0 ? A.y : 0.0)
      + w.z * (vSun.z > 0.0 ? A.z : 0.14 + 1.15 * pow(1.0 - A.r, 1.3));
  // Its edges are drops and not a skin.
  float edge = 4.0 * A.r * (1.0 - A.r), n = n1.r * 0.4 + n2.g * 0.6;
  float a = clamp(A.r + (n - 0.5) * 0.9 * edge, 0.0, 1.0);
  // At the last it goes thin places first.
  float gone = smoothstep(0.45, 1.0, vB.y), tau = -log(1.0 - min(a, 0.99));
  a = 1.0 - exp(-tau * vA.w * exp(-4.0 * gone * (0.5 + 1.1 * (1.0 - n))) * (1.0 - smoothstep(0.86, 1.0, vB.y)));
  // Through before the picture's own edges, and out of the sea in a torn line.
  float out1 = abs(uv.x * 2.0 - 1.0);
  a *= 1.0 - smoothstep(0.80, 0.99, out1 + (n - 0.5) * 0.25);
  a *= 1.0 - smoothstep(0.88, 1.0, uv.y + (n - 0.5) * 0.15);
  float foot = 0.03 + 0.10 * out1 * out1 + (n1.r - 0.45) * 0.20 + (n2.g - 0.5) * 0.10;
  a *= smoothstep(foot - 0.05, foot + 0.09, uv.y);
  // And only as thick as what of it stands before the steel or the swell there.
  if (uSoft.x > 0.5) {
    float z = texelFetch(uSceneZ, ivec2(gl_FragCoord.xy), 0).r;
    z = uSoft.y * uSoft.z / (uSoft.z - z * (uSoft.z - uSoft.y));
    a *= smoothstep(0.0, 1.0, (z - vDeep) / vB.w);
  }
  if (a < 0.004) discard;
  float relief = 0.86 + 0.28 * (n1.b * 0.4 + n2.b * 0.6);
  vec3 light = uSun * (0.08 + 0.95 * lit) * relief + uSky * (0.40 + 0.46 * sky + 0.14 * A.z) * relief + uGround * 0.35 * (1.0 - sky);
  // White water, with the sea's own green in the shade of the solid of it.
  vec3 body = mix(vec3(0.90, 0.92, 0.93), vec3(0.66, 0.79, 0.80), heavy * (1.0 - lit) * (1.0 - 0.6 * vB.y));
  // Under a low red sun it is pale and not sand; by night and in a storm it has the grey of the sky on it.
  const vec3 L = vec3(0.3, 0.55, 0.15);
  float lum = dot(light, L), day = smoothstep(0.15, 0.68, dot(uSun, L) + max(uSun.r - uSun.b, 0.0));
  light = mix(lum * mix(vec3(1.0), uSky / max(dot(uSky, L), 1e-4), 0.6), mix(vec3(lum), light, 0.35), day) * mix(0.72, 1.0, day);
  gl_FragColor = vec4(body * light, 1.0);
  #include <tonemapping_fragment>
  #include <colorspace_fragment>
  #include <fog_fragment>
  gl_FragColor = vec4(gl_FragColor.rgb * a, a);
}`;

export class BowSpray {
  constructor(scene, intensity = 1) {
    this.scene = scene;
    this.max = Math.round(CARDS * Math.min(1, Math.max(0.35, intensity * 0.75)));
    this.cards = [];
    this.live = [];
    this.wind = { x: 0, z: 0 };
    this.lamps = null;
    const g = this.geo = new THREE.InstancedBufferGeometry();
    g.setAttribute('position', new THREE.Float32BufferAttribute([-0.5, -0.5, 0, 0.5, -0.5, 0, 0.5, 0.5, 0, -0.5, 0.5, 0], 3));
    g.setIndex([0, 1, 2, 0, 2, 3]);
    this.at = ['iP', 'iA', 'iB', 'iC'].map((n) => {
      const a = new THREE.InstancedBufferAttribute(new Float32Array(this.max * 4), 4);
      a.setUsage(THREE.DynamicDrawUsage);
      g.setAttribute(n, a);
      return a;
    });
    // One of no size is always drawn, so the film and its shader are up before they are wanted.
    this.at[1].array[3] = 1;
    g.instanceCount = 1;
    this.mat = new THREE.ShaderMaterial({
      vertexShader: VERT, fragmentShader: FRAG,
      uniforms: {
        ...THREE.UniformsUtils.clone(THREE.UniformsLib.fog), ...sheets(),
        uSceneZ: SMOKE_U.uSceneZ, uSoft: SMOKE_U.uSoft, uCurl: filmUniforms().uCurl,
        uSunDir: { value: new THREE.Vector3(0.4, 0.7, 0.5).normalize() },
        uSun: { value: new THREE.Color(0.7, 0.65, 0.58) },
        uSky: { value: new THREE.Color(0.35, 0.39, 0.43) },
        uGround: { value: new THREE.Color(0.08, 0.10, 0.11) },
        uFilm: { value: new THREE.Vector4(8, 6, 48, 0.15) },
      },
      fog: true, transparent: true, depthWrite: false, side: THREE.DoubleSide,
      blending: THREE.CustomBlending, blendEquation: THREE.AddEquation,
      blendSrc: THREE.OneFactor, blendDst: THREE.OneMinusSrcAlphaFactor,
      blendSrcAlpha: THREE.OneFactor, blendDstAlpha: THREE.OneMinusSrcAlphaFactor,
    });
    this.mesh = new THREE.Mesh(g, this.mat);
    this.mesh.frustumCulled = false;
    this.mesh.matrixAutoUpdate = false;
    this.mesh.renderOrder = 3;
    this.mesh.userData.alwaysDraw = true;
    scene.add(this.mesh);
    load(filmScale({ particles: intensity }));
  }

  /**
   * One length of the sea thrown up.
   * @param c.x,y,z   where it leaves the sea, against her plating
   * @param c.h       how high it goes, metres
   * @param c.ox,oz   the way her side faces there, level, of length one
   * @param c.vx,vz   her way on it as it leaves, metres a second
   * @param c.broad   its length along her against the film's own
   * @param c.delay   seconds until it goes up
   * @param c.keep    (card) => puts it back outside her side, or nothing
   */
  throw(c) {
    if (!(c.h > 0) || !Number.isFinite(c.x + c.y + c.z)) return null;
    Object.assign(c, {
      age: -(c.delay || 0), broad: c.broad || 1, solid: c.solid ?? 1, take: -1,
      side: Math.random() < 0.5 ? -1 : 1, seed: Math.random(), pace: 0.92 + 0.16 * Math.random(),
    });
    if (this.cards.length < this.max) { this.cards.push(c); return c; }
    // Full: the smallest there is makes way, or this one is let go.
    let k = 0;
    for (let i = 1; i < this.cards.length; i++) if (this.cards[i].h < this.cards[k].h) k = i;
    if (this.cards[k].h > c.h) return null;
    this.cards[k] = c;
    return c;
  }

  update(dt, camera) {
    pump();
    litBy(this);
    const meta = film.meta, eye = camera ? camera.position : null, W = this.wind, live = this.live;
    if (meta) this.mat.uniforms.uFilm.value.set(meta.gx, meta.gy, meta.frames, meta.mv);
    live.length = 0;
    const off = Math.exp(-dt / 0.9);
    for (let i = this.cards.length - 1; i >= 0; i--) {
      const c = this.cards[i];
      c.age += dt;
      // Not gone up yet: it is still against her, and goes on with her.
      if (c.age < 0) { c.x += (c.wayX || 0) * dt; c.z += (c.wayZ || 0) * dt; continue; }
      const m = meta && meta.kinds[TAKES[Math.max(0, c.take)]], k = m ? c.h / m.high : c.h / 13;
      // Water falls as fast whatever threw it: time runs as the root of the height.
      const s = c.age * c.pace / Math.sqrt(k), tend = m ? m.tend : 4.4;
      if (s >= tend) {
        const last = this.cards.pop();
        if (last !== c) this.cards[i] = last;
        continue;
      }
      c.x += c.vx * dt; c.z += c.vz * dt;
      c.vx *= off; c.vz *= off;
      c.keep?.(c, dt);
      if (!m || !film.ready) continue;
      let over = 0;
      c.d = 0;
      if (eye) {
        const dx = eye.x - c.x, dy = eye.y - c.y - c.h * 0.4, dz = eye.z - c.z, flat = Math.hypot(dx, dz);
        c.d = Math.hypot(flat, dy);
        over = Math.min(1, Math.max(0, (dy / (c.d || 1) - 0.35) / 0.45));
        // Which way it is looked at, settled as it goes up: a curtain does not turn into a wing.
        if (c.take < 0) {
          const facing = Math.abs(dx * c.ox + dz * c.oz) / (flat || 1);
          c.take = (facing > 0.62 || over > 0.45 ? 0 : 2) + (Math.random() < 0.5 ? 0 : 1);
        }
      } else if (c.take < 0) c.take = 0;
      const n = meta.frames - 1, f = Math.min(n, Math.max(0, meta.frames * Math.pow(s / tend, 1 / m.pow) - 0.6));
      const i0 = Math.floor(f), i1 = Math.min(n, i0 + 1), half = k * (m.half[i0] + (m.half[i1] - m.half[i0]) * (f - i0));
      c.f = f; c.life = s / tend; c.over = over;
      c.up = 2 * half; c.e = half * (c.take < 2 ? c.broad : 1); c.root = meta.root * k;
      const top = c.up / (c.h * 1.1), blown = Math.min(c.age * 0.45, 1.5) * top;
      c.wx = W.x * blown; c.wz = W.z * blown;
      live.push(c);
    }
    if (live.length > 1) live.sort((a, b) => b.d - a.d);
    const [P, A, B, C] = this.at.map((a) => a.array);
    live.forEach((c, n) => {
      const j = n * 4;
      P[j] = c.x; P[j + 1] = c.y - 0.02 * c.up; P[j + 2] = c.z; P[j + 3] = c.f;
      A[j] = c.e; A[j + 1] = c.up; A[j + 2] = c.solid; A[j + 3] = (c.take + 1) * c.side;
      B[j] = c.wx; B[j + 1] = c.wz; B[j + 2] = c.seed; B[j + 3] = c.life;
      C[j] = c.ox; C[j + 1] = c.oz; C[j + 2] = c.root; C[j + 3] = c.over;
    });
    if (!live.length) { A[0] = A[1] = A[2] = 0; A[3] = 1; }
    const n = Math.max(1, live.length);
    this.geo.instanceCount = n;
    for (const a of this.at) { a.clearUpdateRanges(); a.addUpdateRange(0, n * 4); a.needsUpdate = true; }
  }

  dispose() {
    this.cards.length = this.live.length = 0;
    this.mesh.removeFromParent();
    this.geo.dispose();
    this.mat.dispose();
  }
}
