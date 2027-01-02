// The smoke and fire a burning fragment leaves behind it.
//
// Look at any photograph of a ship or an ammunition dump going up and the
// pieces themselves are hardly there -- what you see is the trails: dozens of
// thin curving streaks, bright where the piece is still burning and grey
// where it has gone out, falling away from the cloud like the branches of a
// willow. A fragment without one reads as a speck; with one it reads as a
// piece of something, burning, on its way down.
//
// One pool of puffs, one draw call. A puff is laid where the piece was at the
// moment it was let go, and from then on it goes its own way: it burns for a
// moment, goes out to smoke, swells, drifts and thins. Everything after the
// moment of laying is worked out in the vertex stage, so the CPU writes a puff
// once and never touches it again -- and because a puff can be laid with a
// delay, a piece whose arc is known in advance has its whole trail written the
// moment it is thrown.

import * as THREE from '../../../vendor/three.module.js';
import { film, filmUniforms, litBy, FIRE_LIGHT } from './explosion.js';
import { SMOKE_U } from './softsmoke.js';

const VERT = /* glsl */`
uniform float uTime;
uniform float uPix;        // pixels per metre at one metre
uniform float uMaxPx;      // the most a puff is ever drawn across, in pixels
uniform float uLean;       // how much of its own depth it is stood toward the eye by
uniform float uFrames;     // how many frames the film has
uniform vec3 uSunDir;
attribute vec3 drift;      // how it moves off once laid, metres a second
attribute vec4 born;       // x: when it is laid, y: how long it lasts, z: size laid, w: growth
attribute vec3 kind;       // x: fraction of its life spent burning, y: seed, z: tone
varying float vAge;
flat varying vec3 vKind;
flat varying vec4 vTurn;   // cos and sin of its turn, its frame, how wide it is drawn
flat varying vec3 vSun;
flat varying vec2 vDeep;   // how far off it is, and how deep
uniform vec3 uSoft;
#include <common>
#include <fog_pars_vertex>
#include <logdepthbuf_pars_vertex>

void main() {
  float age = (uTime - born.x) / born.y;
  vAge = age;
  vKind = kind;
  vTurn = vec4(1.0, 0.0, 0.0, 1.0);
  vSun = vec3(0.0, 0.0, 1.0);
  vDeep = vec2(1.0);
  vec4 mvPosition = vec4(0.0, 0.0, -1.0, 1.0);
  if (age < 0.0 || age > 1.0) {
    gl_Position = vec4(2.0, 2.0, 2.0, 1.0);
    gl_PointSize = 0.0;
  } else {
    float t = age * born.y;
    // What it was thrown off with dies away quickly in still air; what it
    // keeps is the slow climb of anything warm.
    vec3 pos = position + drift * (1.0 - exp(-t * 1.4)) / 1.4 + vec3(0.0, 1.1 * t, 0.0);
    mvPosition = modelViewMatrix * vec4(pos, 1.0);
    gl_Position = projectionMatrix * mvPosition;
    // It swells fast while it is hot and then only slowly: smoke spreads by
    // mixing, and mixing goes as the root of the time. (The film has a margin
    // round its cloud, so a card is laid that much wider.)
    float size = (born.z + born.w * sqrt(t)) * 1.22;
    // A puff is as deep as it is wide. Drawn at its near side rather than its
    // middle, a deck it is rolling over does not rule it off in a straight line.
    vDeep = vec2(-mvPosition.z, size * 0.3);
    float lean = max(uLean, 0.75 * uSoft.x);
    if (lean > 0.0) gl_Position = projectionMatrix * vec4(mvPosition.xyz * max(0.3, 1.0 - lean * size * 0.5 / max(1.0, -mvPosition.z)), 1.0);
    gl_PointSize = clamp(size * uPix / max(1.0, -mvPosition.z), 1.2, uMaxPx);
    float spin = kind.y * 6.2832 + t * (kind.y - 0.5) * 1.1;
    float c = cos(spin), s = sin(spin);
    // Which moment of the film it is: fire going over to soot if it was laid
    // burning, else soot alone.
    float f = kind.x > 0.1 ? 5.0 + floor(fract(kind.y * 7.31) * 14.0) : floor(uFrames * (0.55 + 0.32 * fract(kind.y * 7.31)));
    vTurn = vec4(c, s, f, gl_PointSize);
    // The sun, in the frame of the turned picture.
    vec3 S = mat3(viewMatrix) * uSunDir;
    vSun = normalize(vec3(c * S.x + s * S.y, -s * S.x + c * S.y, S.z));
  }
  #include <logdepthbuf_vertex>
  #include <fog_vertex>
}
`;

const FRAG = /* glsl */`
uniform sampler2D uCurl;
uniform sampler2D fuelA;
uniform sampler2D fuelB;
uniform vec3 uSun;      // the sun on a white wall, over pi
uniform vec3 uSky;      // the sky's light on it
uniform vec3 uGround;   // and the sea's
uniform vec4 uFilm;     // frames across a sheet, frames, em, ep
uniform highp sampler2D uSceneZ;
uniform vec3 uSoft;
flat varying vec2 vDeep;
varying float vAge;
flat varying vec3 vKind;
flat varying vec4 vTurn;
flat varying vec3 vSun;
#include <common>
#include <fog_pars_fragment>
#include <logdepthbuf_pars_fragment>
${FIRE_LIGHT}
void main() {
  #include <logdepthbuf_fragment>
  // Each turned its own way, so a trail of them is not a string of copies.
  // (A point's y runs down; the film's runs up.)
  vec2 pv = vec2(gl_PointCoord.x - 0.5, 0.5 - gl_PointCoord.y) * 2.0;
  vec2 p = vec2(vTurn.x * pv.x + vTurn.y * pv.y, -vTurn.y * pv.x + vTurn.x * pv.y);
  float r = length(pv);
  if (r > 1.0) discard;
  // A puff a few pixels across has no billows to show: a plain soft dot that
  // runs into the next.
  float detail = smoothstep(4.0, 16.0, vTurn.w);
  float seed = vKind.y * 7.0;
  vec3 n1 = texture2D(uCurl, p * 0.55 + seed + vec2(0.0, vAge * 0.10)).rgb;
  vec2 uv = clamp(p * 0.5 + 0.5 + (n1.xy - 0.5) * 0.10, 0.006, 0.994);
  float g = uFilm.x, row = floor(vTurn.z / g + 0.001);
  vec2 at = vec2((vTurn.z - row * g + uv.x) / g, 1.0 - (row + 1.0 - uv.y) / g);
  vec3 A = texture2D(fuelA, at).rgb, B = texture2D(fuelB, at).rgb;
  float rim = 1.0 - smoothstep(0.55, 1.0, r);
  float dot0 = 0.75 * (1.0 - smoothstep(0.0, 1.0, r));
  float edge = 4.0 * A.r * (1.0 - A.r);
  float a = mix(dot0, clamp(A.r + (n1.r - 0.5) * 0.7 * edge, 0.0, 1.0) * rim, detail);
  if (a < 0.01) discard;

  float burn = vKind.x;
  // How far it is through the burning part of its life, and whether it has
  // left it yet. A puff laid with less than nought never had any fire in it.
  float fire = burn < 0.05 ? 0.0 : 1.0 - smoothstep(burn * 0.5, burn + 0.02, vAge);
  float hot = 1.0 - smoothstep(0.0, max(burn, 0.01), vAge);

  // Smoke: from oily black to the near-white of steam and spray, paler as the
  // air gets into it.
  float tone = vKind.z;
  vec3 soot = mix(vec3(0.040, 0.036, 0.033), vec3(0.72, 0.73, 0.74), pow(clamp(tone, 0.0, 1.0), 1.5));
  // (Below -1.5 it is the brown gas of a launching charge.)
  if (burn < -1.5) soot = mix(soot * vec3(1.10, 0.95, 0.72), vec3(0.24, 0.20, 0.155), 0.7 * smoothstep(0.05, 0.6, vAge));
  soot += vec3(0.030) * smoothstep(0.2, 1.0, vAge) * (0.4 + 0.6 * n1.b);
  B = mix(vec3(0.7), B, detail); B *= B;
  float top = mix(0.5, A.b * A.b, detail);
  vec3 w = vSun * vSun;
  float lit = w.x * (vSun.x > 0.0 ? B.r : B.g)
            + w.y * (vSun.y > 0.0 ? top : 0.12 * B.b)
            + w.z * (vSun.z > 0.0 ? B.b : 0.10 + 0.9 * pow(1.0 - a, 1.5));
  float relief = 0.80 + 0.40 * n1.b;
  vec3 col = soot * (uSun * lit * relief * 1.7 + uSky * (0.24 + 0.50 * top + 0.28 * B.b) * relief + uGround * 0.35 * (1.0 - top));

  // It thins as the same smoke gets into more and more air: the edges first,
  // the thick of it last.
  float left = 1.0 - vAge;
  float tau = -log(1.0 - min(a, 0.985)) * mix(0.95 * pow(left, 1.5), 1.2, fire);
  // Only what of it is in front of whatever solid stands there (see softsmoke.js).
  if (uSoft.x > 0.5) {
    float z = texelFetch(uSceneZ, ivec2(gl_FragCoord.xy), 0).r, h = vDeep.y * sqrt(max(0.0, 1.0 - r * r)) + 0.1;
    z = uSoft.y * uSoft.z / (uSoft.z - z * (uSoft.z - uSoft.y));
    tau *= smoothstep(-h, h, z - vDeep.x);
  }
  a = 1.0 - exp(-tau);

  // Fire: the film's own, white only in a flare's heart.
  if (fire > 0.0) {
    float e = mix(0.55 * a, pow(A.g, uFilm.w) * uFilm.z, detail) * (0.5 + 1.1 * hot) * fire;
    if (tone > 0.9) e = max(e, 5.0 * exp(-r * r * 7.0) * fire);
    col += fireLight(e) * 1.6 / max(a, 0.25);
    if (tone > 0.9) { col += vec3(1.0, 0.86, 0.66) * 3.0 * exp(-r * r * 9.0) * fire; a = max(a, exp(-r * r * 6.0) * fire); }
  }
  if (a < 0.004) discard;
  gl_FragColor = vec4(col, a);
  #include <tonemapping_fragment>
  #include <colorspace_fragment>
  #include <fog_fragment>
}
`;

const G = 9.81;

export class SmokeTrails {
  /**
   * `maxPx` is how big one puff may ever be drawn. A trail off a piece of
   * wreckage is seen from a ship a mile off and never needs more than the
   * default; smoke off an aeroplane is seen from the cockpit of the one
   * chasing her, thirty metres astern, and capped there it shrinks to a
   * string of dots the nearer the camera gets.
   */
  constructor(scene, max = 9000, { maxPx = 220, lean = 0 } = {}) {
    this.scene = scene;
    this.max = max;
    this.next = 0;
    // When the last puff laid will be gone: nothing is drawn after that.
    this.until = -1;
    this.time = 0;
    this.lo = Infinity;
    this.hi = -1;
    const geo = new THREE.BufferGeometry();
    const at = (n, k, fill = 0) => {
      const a = new THREE.BufferAttribute(new Float32Array(n * k).fill(fill), k);
      a.setUsage(THREE.DynamicDrawUsage);
      return a;
    };
    geo.setAttribute('position', at(max, 3));
    geo.setAttribute('drift', at(max, 3));
    geo.setAttribute('born', at(max, 4, -1e9));
    geo.setAttribute('kind', at(max, 3));
    this.geo = geo;
    this.mat = new THREE.ShaderMaterial({
      vertexShader: VERT,
      fragmentShader: FRAG,
      uniforms: {
        ...THREE.UniformsUtils.clone(THREE.UniformsLib.fog),
        uTime: { value: 0 },
        uPix: { value: 900 },
        uMaxPx: { value: maxPx },
        uLean: { value: lean },
        uFrames: { value: 64 },
        uFilm: { value: new THREE.Vector4(8, 64, 6, 2.6) },
        // The battle's own sun and sky, kept in step by litBy.
        uSunDir: { value: new THREE.Vector3(0.4, 0.7, 0.5).normalize() },
        uSun: { value: new THREE.Color(0.7, 0.65, 0.58) },
        uSky: { value: new THREE.Color(0.35, 0.39, 0.43) },
        uGround: { value: new THREE.Color(0.08, 0.10, 0.11) },
      },
      fog: true,
      transparent: true,
      depthWrite: false,
    });
    this.mat.uniforms.uSoft = SMOKE_U.uSoft;
    this.mat.uniforms.uSceneZ = SMOKE_U.uSceneZ;
    // The film's own, by reference: every scene plays the same one.
    if (typeof document !== 'undefined') {
      const u = filmUniforms();
      for (const n of ['uCurl', 'fuelA', 'fuelB']) this.mat.uniforms[n] = u[n];
    }
    this.points = new THREE.Points(geo, this.mat);
    this.points.frustumCulled = false;
    // Under the fireballs, so the cloud a piece is thrown out of covers the
    // start of its trail rather than the other way round.
    this.points.renderOrder = 8;
    // Sized off whatever is drawing it, so nobody has to remember to tell it
    // the window has changed.
    const size = new THREE.Vector2();
    this.points.onBeforeRender = (renderer, _scene, camera) => {
      if (!camera.isPerspectiveCamera) return;
      renderer.getDrawingBufferSize(size);
      this.mat.uniforms.uPix.value = size.y / (2 * Math.tan((camera.fov * Math.PI) / 360));
    };
    scene.add(this.points);
  }

  /**
   * Lay one puff.
   * @param delay seconds from now before it appears
   * @param burn  fraction of its life it spends alight, 0 for smoke only
   * @param tone  0 oily black, 1 white steam
   */
  puff(x, y, z, vx, vy, vz, { delay = 0, life = 2.5, size = 1, grow = 3, burn = 0, tone = 0.35 } = {}) {
    const i = this.next;
    this.next = (i + 1) % this.max;
    const g = this.geo.attributes;
    g.position.setXYZ(i, x, y, z);
    g.drift.setXYZ(i, vx, vy, vz);
    g.born.setXYZW(i, this.time + delay, life, size, grow);
    g.kind.setXYZ(i, burn, Math.random(), tone);
    this.until = Math.max(this.until, this.time + delay + life);
    if (i < this.lo) this.lo = i;
    if (i > this.hi) this.hi = i;
  }

  /**
   * The whole trail of a piece whose flight is known now: thrown from a point
   * at a velocity and falling under gravity until it reaches `floor` or its
   * time is up. Laid in one go, each puff waiting its turn.
   *
   * `burnFor` is how long the piece itself burns; the puffs laid in that time
   * are fire, and the ones after are the smoke it trails once it is out.
   */
  arc(x, y, z, vx, vy, vz, {
    flight = 3, floor = 0, spacing = 0.06, size = 1, grow = 2.6, life = 2.8,
    burnFor = 1, tone = 0.4, gravity = G, start = 0, limit = 40, drag = 0, even = false,
  } = {}) {
    let n = 0;
    // `even`: laid by distance, not by time, so it is one thin thread where the
    // piece leaves fast as well as where it hangs at the top; and thinner as
    // it goes, as the piece cools.
    if (even) {
      const at = (t) => { const e = drag > 0 ? (1 - Math.exp(-drag * t)) / drag : t; return [vx * e, vy * e - (drag > 0 ? gravity * (t - e) / drag : 0.5 * gravity * t * t), vz * e]; };
      const gap = size * 0.7;
      let next = gap, len = 0, p = at(0);
      const all = gap * limit;
      for (let t = 0.02; t < flight && n < limit; t += 0.02) {
        const q = at(t);
        const from = p, l0 = len, d = Math.hypot(q[0] - p[0], q[1] - p[1], q[2] - p[2]);
        len += d; p = q;
        for (; next <= len && n < limit; next += gap, n++) {
          const k = (next - l0) / d, f = next / all, py = y + from[1] + (q[1] - from[1]) * k;
          if (py < floor) return;
          this.puff(x + from[0] + (q[0] - from[0]) * k, py, z + from[2] + (q[2] - from[2]) * k, (Math.random() - 0.5) * 1.6, (Math.random() - 0.3) * 1.2, (Math.random() - 0.5) * 1.6, {
            delay: t - 0.02 + 0.02 * k, life: life * (1.2 - 0.7 * f) * (0.7 + Math.random() * 0.5), size: size * (1.25 - 0.7 * f) * (0.75 + Math.random() * 0.4), grow: grow * (1.15 - 0.6 * f), burn: 0, tone,
          });
        }
      }
      return;
    }
    // Laid at least a little way apart in time, and never more of them than
    // the budget allows: a long flight gets a sparser trail, not a longer one.
    const step = Math.max(spacing, (flight - start) / limit);
    for (let t = start; t < flight && n < limit; t += step, n++) {
      // With `drag`, what it was thrown with is spent as it goes (as a shard's
      // is, see shards.js); without, it flies as in a vacuum.
      const e = drag > 0 ? (1 - Math.exp(-drag * t)) / drag : t;
      const py = y + vy * e - (drag > 0 ? gravity * (t - e) / drag : 0.5 * gravity * t * t);
      if (py < floor) break;
      const burning = t < burnFor;
      // Never narrower than the gap to the next one, or the line falls apart
      // into a string of beads wherever the piece is moving fast.
      const keep = drag > 0 ? Math.exp(-drag * t) : 1;
      const gap = Math.hypot(vx * keep, vy * keep - gravity * e, vz * keep) * step;
      const sz = Math.max(size, gap * 2.1);
      // Fire is short-lived and tight; what is left after is a longer, wider
      // smear that hangs where the piece went by.
      this.puff(x + vx * e, py, z + vz * e,
        vx * 0.04 + (Math.random() - 0.5) * 0.8, (Math.random() - 0.3) * 0.8, vz * 0.04 + (Math.random() - 0.5) * 0.8, {
          delay: t,
          life: burning ? life * (0.75 + Math.random() * 0.35) : life * (0.9 + Math.random() * 0.5),
          size: sz * (burning ? 1.15 : 0.9) * (0.8 + Math.random() * 0.4),
          grow: grow * (burning ? 0.8 : 1),
          burn: burning ? Math.min(0.5, 0.18 + 0.3 * (1 - t / Math.max(0.01, burnFor))) : 0,
          tone,
        });
    }
  }

  update(dt) {
    this.time += dt;
    const u = this.mat.uniforms;
    u.uTime.value = this.time;
    this.points.visible = this.time <= this.until;
    if (this.points.visible) {
      litBy(this);
      if (film.meta) { u.uFilm.value.set(film.meta.grid, film.meta.frames, film.meta.em, film.meta.ep); u.uFrames.value = film.meta.frames; }
    }
    if (this.hi < 0) return;
    // Only what was written this frame goes up to the card.
    for (const k of ['position', 'drift', 'born', 'kind']) {
      const a = this.geo.attributes[k];
      a.clearUpdateRanges();
      a.addUpdateRange(this.lo * a.itemSize, (this.hi - this.lo + 1) * a.itemSize);
      a.needsUpdate = true;
    }
    this.lo = Infinity;
    this.hi = -1;
  }
}
