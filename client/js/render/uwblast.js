// An explosion under the water, as it is seen under the water: a torpedo's
// warhead, a depth charge, a Hedgehog's or an RBU's bomb.
//
// What happens is well known, because navies measured it with pressure gauges
// and high-speed cameras in the 1940s. The charge goes off in a flash, and
// the shock front leaves it at the speed of sound in water, ~1,500 m/s, as a
// thin shell. Behind it the gas of the explosion is a bubble that keeps
// growing long after, overshooting until the water's pressure stops it at
// its greatest radius, then collapses again, faster, to a fraction of that
// size, rebounds, and pulses like that two or three times, each pulse
// smaller and shorter. It climbs at every collapse. Its size and period come
// from the charge W (kg of TNT) and the depth D (m), with the atmosphere's
// 10 m of water added to the depth:
//
//   Rmax = 3.38 (W / (D + 10))^(1/3)  m        T = 2.11 W^(1/3) / (D + 10)^(5/6)  s
//
// so a Mk 6's 136 kg at 30 m makes a bubble ten metres across that pulses
// twice a second, and a torpedo's 300 kg at 4 m a bubble far bigger than the
// depth it went off at: that one does not pulse, it vents straight up
// through the surface, which is the column seen from a bridge. Once it has
// pulsed out (or vented) the gas breaks up into a cloud of bubbles of every
// size, which climb to the surface and leave it boiling white.
//
// All of it is drawn here, cheaply: a handful of instanced spheres for the
// bubbles and the shock fronts, and one pool of point sprites, worked out in
// the vertex stage, for the cloud.

import * as THREE from '../../../vendor/three.module.js';

const ATM = 10;                 // metres of water the air above weighs
const SHOCK = 1450;             // m/s, the shock front
const SHRINK = 0.66;            // each pulse's size (and period) against the last
const PULSES = 3;

/** The bubble of W kg of TNT going off at depth D: its radius and period. */
export function bubbleOf(kg, depth) {
  const W = Math.max(0.5, kg), D = Math.max(0.5, depth);
  return {
    rmax: 3.38 * Math.cbrt(W / (D + ATM)),
    period: (2.11 * Math.cbrt(W)) / Math.pow(D + ATM, 5 / 6),
  };
}

/**
 * The bubble's radius (of its first, greatest size) and how far it has
 * climbed (in its first radius) at time t of a blast, and whether it has
 * pulsed out. A pulse swells fast, lingers at its greatest size and falls in
 * hard; it is at its smallest, a sixth of the size, between pulses.
 */
export function bubbleAt(B, t) {
  let t0 = 0, rise = 0;
  for (let i = 0; i < B.pulses; i++) {
    const q = SHRINK ** i, T = B.period * q;
    if (t < t0 + T) {
      const u = (t - t0) / T;
      const rmin = 0.16 * q;
      const r = rmin + (q - rmin) * Math.pow(Math.sin(Math.PI * u), 0.55);
      // It climbs as it collapses, most of all as it is smallest.
      rise += B.climb * q * smooth((u - 0.55) / 0.45);
      return { r: i === 0 && u < 0.5 ? Math.max(r, 0.08) : r, rise, pulse: i, u, done: false };
    }
    t0 += T;
    rise += B.climb * q;
  }
  return { r: 0.16 * SHRINK ** B.pulses, rise, pulse: B.pulses, u: 1, done: true, over: t - t0 };
}
const smooth = (x) => { const c = Math.min(1, Math.max(0, x)); return c * c * (3 - 2 * c); };

// ---------------------------------------------------------- the shaders --

const BUBBLE_VERT = /* glsl */`
uniform float uTime;
attribute vec4 aLook;   // x: how ragged, y: flash, z: how much shows, w: seed
varying vec3 vN;
varying vec3 vView;
varying vec3 vWorld;
varying float vFlash;
varying float vShow;
varying float vFog;
uniform float uFogDensity;
void main() {
  vec3 n = normalize(position);
  float s = aLook.w * 31.0;
  // A bubble is never a sphere for long: its skin ripples, and more each
  // pulse, until it breaks up.
  float wob = sin(dot(n, vec3(3.1, 1.7, 2.3)) * 2.0 + uTime * 9.0 + s)
            + 0.6 * sin(dot(n, vec3(-2.2, 3.4, 1.1)) * 3.3 - uTime * 13.0 + s * 1.7)
            + 0.35 * sin(dot(n, vec3(1.3, -2.9, 3.6)) * 5.1 + uTime * 17.0 + s * 2.3);
  // And it is flattened underneath as it climbs (its floor pushes in first).
  float squash = aLook.x * 0.6 * smoothstep(0.2, -1.0, n.y);
  vec3 p = position * (1.0 + aLook.x * 0.12 * wob - squash * 0.25);
  vec4 world = instanceMatrix * vec4(p, 1.0);
  world = modelMatrix * world;
  vWorld = world.xyz;
  vN = normalize(mat3(modelMatrix) * mat3(instanceMatrix) * n);
  vView = cameraPosition - world.xyz;
  vFlash = aLook.y;
  vShow = aLook.z;
  vec4 mv = viewMatrix * world;
  gl_Position = projectionMatrix * mv;
  float fd = uFogDensity * length(mv.xyz);
  vFog = 1.0 - exp(-fd * fd);
}
`;

const BUBBLE_FRAG = /* glsl */`
uniform vec3 uFogColor;
uniform float uShell;   // 1: a shock front, drawn as its thin bright skin only
varying vec3 vN;
varying vec3 vView;
varying vec3 vWorld;
varying float vFlash;
varying float vShow;
varying float vFog;
void main() {
  // Nothing of it above the sea: a bubble that reaches the surface is gone
  // into the air there.
  if (vWorld.y > -0.05) discard;
  vec3 v = normalize(vView);
  float c = abs(dot(normalize(vN), v));
  float rim = pow(1.0 - c, uShell > 0.5 ? 6.0 : 2.2);
  // The gas inside is dark; its skin, where it is seen edge on, catches the
  // light coming down from the surface and shines like quicksilver, brightest
  // on top.
  float top = 0.55 + 0.45 * clamp(normalize(vN).y, -1.0, 1.0);
  vec3 skin = vec3(0.8, 0.9, 0.94) * (0.55 + 0.8 * top);
  // Seen through, the gas is the grey-brown of what the explosive burnt to.
  vec3 gas = vec3(0.30, 0.29, 0.25) * (0.6 + 0.4 * top);
  vec3 col = mix(gas, skin, rim);
  float a = uShell > 0.5 ? rim * 0.9 : 0.5 + 0.45 * rim;
  col = mix(col, uFogColor, vFog);
  a *= 1.0 - vFog * 0.85;
  // The flash: the gas white-hot for the first moments, and that light
  // carries through the water further than anything lit by day.
  col += vec3(1.0, 0.82, 0.55) * vFlash * (1.4 + 1.4 * c) * (1.0 - vFog * 0.5);
  a = max(a, vFlash * 0.95);
  a *= vShow;
  gl_FragColor = vec4(col * a, a);
}
`;

const CLOUD_VERT = /* glsl */`
uniform float uTime;
uniform float uPix;
uniform float uFogDensity;
attribute vec3 aVel;
attribute vec4 aBorn;   // x: when, y: how long, z: radius, w: seed
varying float vFade;
varying float vFog;
void main() {
  float t = uTime - aBorn.x;
  if (t < 0.0 || t > aBorn.y) { gl_Position = vec4(2.0, 2.0, 2.0, 1.0); gl_PointSize = 0.0; return; }
  float r = aBorn.z, seed = aBorn.w;
  // Thrown out a little and stopped by the water at once; then climbing at
  // the speed its size gives it, a big one fastest, wobbling as it goes.
  float k = 3.0;
  float e = 1.0 - exp(-k * t);
  vec3 p = position + aVel * e / k;
  float climb = 0.22 + 2.1 * sqrt(r);
  p.y += climb * t;
  p.x += sin(t * (3.0 + seed * 4.0) + seed * 40.0) * r * 1.5;
  p.z += cos(t * (2.5 + seed * 3.0) + seed * 17.0) * r * 1.5;
  if (p.y > -0.05) { gl_Position = vec4(2.0, 2.0, 2.0, 1.0); gl_PointSize = 0.0; return; }
  vec4 mv = modelViewMatrix * vec4(p, 1.0);
  gl_Position = projectionMatrix * mv;
  gl_PointSize = clamp(2.0 * r * uPix / max(0.5, -mv.z), 1.0, 96.0);
  vFade = smoothstep(0.0, 0.15, t) * (1.0 - smoothstep(aBorn.y * 0.8, aBorn.y, t));
  float fd = uFogDensity * length(mv.xyz);
  vFog = 1.0 - exp(-fd * fd);
}
`;

const CLOUD_FRAG = /* glsl */`
uniform vec3 uFogColor;
varying float vFade;
varying float vFog;
void main() {
  vec2 d = gl_PointCoord - 0.5;
  float l = length(d) * 2.0;
  if (l > 1.0) discard;
  // A bubble: a bright ring of a skin, a glint on top, near clear inside.
  float ring = smoothstep(0.62, 0.95, l) * (1.0 - smoothstep(0.95, 1.0, l));
  float glint = (1.0 - smoothstep(0.0, 0.22, length(d - vec2(-0.14, -0.16))));
  vec3 col = vec3(0.82, 0.93, 0.97);
  float a = (0.28 + 0.65 * ring + 0.6 * glint) * vFade;
  col = mix(col, uFogColor, vFog);
  a *= 1.0 - vFog * 0.9;
  gl_FragColor = vec4(col * a, a);
}
`;

// ----------------------------------------------------------- the module --

const premul = {
  transparent: true,
  depthWrite: false,
  blending: THREE.CustomBlending,
  blendSrc: THREE.OneFactor,
  blendDst: THREE.OneMinusSrcAlphaFactor,
  blendSrcAlpha: THREE.OneFactor,
  blendDstAlpha: THREE.OneMinusSrcAlphaFactor,
};

export class UnderwaterBlasts {
  constructor(scene, { max = 24, cloud = 4096, flash = null } = {}) {
    this.scene = scene;
    // The flash lights the water round it for a moment: lent a light by the
    // effects' pool, so no light is added to the scene (which would rebuild
    // every material).
    this.flash = flash;
    this.max = max;
    this.time = 0;
    this.list = [];
    const fog = () => ({
      uFogColor: { value: new THREE.Color(0x0a2531) },
      uFogDensity: { value: 0.011 },
    });
    const sphere = new THREE.IcosahedronGeometry(1, 3);
    const look = () => {
      const a = new THREE.InstancedBufferAttribute(new Float32Array(max * 4), 4);
      a.setUsage(THREE.DynamicDrawUsage);
      return a;
    };
    const make = (shell) => {
      const geo = sphere.clone();
      geo.setAttribute('aLook', look());
      const mat = new THREE.ShaderMaterial({
        vertexShader: BUBBLE_VERT, fragmentShader: BUBBLE_FRAG,
        uniforms: { uTime: { value: 0 }, uShell: { value: shell ? 1 : 0 }, ...fog() },
        side: THREE.DoubleSide, ...premul,
      });
      const m = new THREE.InstancedMesh(geo, mat, max);
      m.instanceMatrix.setUsage(THREE.DynamicDrawUsage);
      m.frustumCulled = false;
      m.count = 0;
      m.renderOrder = 8;
      scene.add(m);
      return m;
    };
    this.bubbles = make(false);
    this.shocks = make(true);

    // The cloud of bubbles it breaks up into.
    this.cloudMax = cloud;
    this.next = 0;
    this.lo = Infinity;
    this.hi = -1;
    const geo = new THREE.BufferGeometry();
    const at = (k, fill = 0) => {
      const a = new THREE.BufferAttribute(new Float32Array(cloud * k).fill(fill), k);
      a.setUsage(THREE.DynamicDrawUsage);
      return a;
    };
    geo.setAttribute('position', at(3));
    geo.setAttribute('aVel', at(3));
    geo.setAttribute('aBorn', at(4, -1e9));
    this.cloudGeo = geo;
    this.cloudMat = new THREE.ShaderMaterial({
      vertexShader: CLOUD_VERT, fragmentShader: CLOUD_FRAG,
      uniforms: { uTime: { value: 0 }, uPix: { value: 900 }, ...fog() },
      ...premul,
    });
    this.cloud = new THREE.Points(geo, this.cloudMat);
    this.cloud.frustumCulled = false;
    this.cloud.renderOrder = 8;
    const size = new THREE.Vector2();
    this.cloud.onBeforeRender = (renderer, sc, camera) => {
      if (camera.isPerspectiveCamera) {
        renderer.getDrawingBufferSize(size);
        this.cloudMat.uniforms.uPix.value = size.y / (2 * Math.tan((camera.fov * Math.PI) / 360));
      }
    };
    scene.add(this.cloud);

    this.dummy = new THREE.Object3D();
  }

  /**
   * A charge of `kg` (TNT) going off at (x, y, z), y under the sea.
   */
  blast(x, y, z, kg) {
    if (!Number.isFinite(x) || !Number.isFinite(y) || !Number.isFinite(z)) return;
    const depth = Math.max(0.5, -y);
    const b = bubbleOf(kg, depth);
    // A bubble that would reach the surface in its first swell vents there
    // and does not pulse again.
    const vents = b.rmax > depth * 0.85;
    const B = {
      x, y: -depth, z, kg, depth, rmax: b.rmax, period: b.period,
      pulses: vents ? 1 : PULSES,
      climb: vents ? 0 : Math.min(depth * 0.25, 0.45 * b.rmax),
      vents, t: 0, seed: Math.random(), shed: 0,
    };
    if (this.list.length >= this.max) this.list.shift();
    this.list.push(B);
    // A flash bright enough to light the hull of a submarine fifty metres off.
    if (this.flash) this.flash(x, -depth, z, Math.min(2.5, 0.4 + Math.cbrt(kg) * 0.25));
  }

  /** The cloud: n bubbles from a ball of radius r about (x, y, z). */
  release(x, y, z, r, n, life = 10, big = 0.35) {
    const g = this.cloudGeo.attributes;
    for (let i = 0; i < n; i++) {
      const u = Math.random(), th = Math.random() * Math.PI * 2, ph = Math.acos(2 * Math.random() - 1);
      const d = r * Math.cbrt(u);
      const sx = Math.sin(ph) * Math.cos(th), sy = Math.cos(ph), sz = Math.sin(ph) * Math.sin(th);
      const j = this.next;
      this.next = (j + 1) % this.cloudMax;
      g.position.setXYZ(j, x + sx * d, y + sy * d, z + sz * d);
      const out = 0.6 + Math.random() * 2.2;
      g.aVel.setXYZ(j, sx * out, sy * out * 0.6, sz * out);
      // Most bubbles small, a few big ragged ones.
      const rad = 0.05 + big * Math.pow(Math.random(), 2.2);
      g.aBorn.setXYZW(j, this.time + Math.random() * 0.3, life * (0.6 + Math.random() * 0.6), rad, Math.random());
      if (j < this.lo) this.lo = j;
      if (j > this.hi) this.hi = j;
    }
  }

  update(dt, fog) {
    this.time += dt;
    // Under the water the fog is the water's; above it these are hidden by
    // the sea anyway.
    for (const m of [this.bubbles.material, this.shocks.material, this.cloudMat]) {
      m.uniforms.uTime.value = this.time;
      if (fog) {
        m.uniforms.uFogColor.value.copy(fog.color);
        m.uniforms.uFogDensity.value = fog.density || 0;
      }
    }
    const d = this.dummy;
    const lb = this.bubbles.geometry.attributes.aLook, ls = this.shocks.geometry.attributes.aLook;
    let nb = 0, ns = 0;
    const keep = [];
    for (const B of this.list) {
      B.t += dt;
      const t = B.t;
      const s = bubbleAt(B, t);
      const cx = B.x, cz = B.z;
      let cy = Math.min(-0.2, B.y + s.rise);
      // The shock front, for the moment it is in sight.
      const shockR = SHOCK * t;
      if (t < 0.09) {
        d.position.set(cx, B.y, cz);
        d.rotation.set(0, 0, 0);
        d.scale.setScalar(Math.max(0.5, shockR));
        d.updateMatrix();
        this.shocks.setMatrixAt(ns, d.matrix);
        ls.setXYZW(ns, 0, 0, Math.max(0, 1 - t / 0.09) * 0.8, B.seed);
        ns++;
      }
      if (!s.done) {
        // The bubble. A venting one climbs to the surface as it swells and
        // goes up through it.
        let r = s.r * B.rmax;
        if (B.vents) {
          cy = Math.min(-0.2, B.y + (B.depth + r * 0.4) * smooth(t / (B.period * 0.8)));
        }
        d.position.set(cx, cy, cz);
        d.rotation.set(0, B.seed * 6.28, 0);
        // Squashed a little as it collapses, stretched upward as it jets.
        const sq = s.pulse > 0 || s.u > 0.6 ? 1 + 0.18 * Math.sin(Math.PI * s.u) : 1;
        d.scale.set(r, r * sq, r);
        d.updateMatrix();
        this.bubbles.setMatrixAt(nb, d.matrix);
        const flash = Math.max(0, 1 - t / 0.05);
        const rag = 0.25 + 0.35 * s.pulse + (B.vents ? 0.5 * s.u : 0);
        lb.setXYZW(nb, rag, flash, 1, B.seed);
        nb++;
        // Each collapse sheds some of it as small bubbles.
        if (s.pulse > B.shed && !B.vents) {
          B.shed = s.pulse;
          this.release(cx, cy, cz, r * 1.2, Math.round(18 + 10 * B.rmax), 9, 0.18);
        }
        keep.push(B);
      } else if (!B.burst) {
        // Pulsed out (or vented): the gas breaks up into a cloud.
        B.burst = true;
        const r = B.vents ? Math.max(B.depth * 0.6, B.rmax * 0.55) : B.rmax * 0.7;
        const n = Math.min(1100, Math.round(120 + 34 * B.rmax * B.rmax));
        this.release(cx, cy, cz, r, n, 12, B.vents ? 0.7 : 0.55);
        if (B.vents) this.release(cx, cy * 0.5, cz, r * 0.8, n >> 1, 6, 0.4);
        if (t < 0.09) keep.push(B);
      } else if (t < 0.09) keep.push(B);
    }
    this.list = keep;
    this.bubbles.count = nb;
    this.shocks.count = ns;
    if (nb) { this.bubbles.instanceMatrix.needsUpdate = true; lb.needsUpdate = true; }
    if (ns) { this.shocks.instanceMatrix.needsUpdate = true; ls.needsUpdate = true; }
    if (this.hi >= 0) {
      for (const k of ['position', 'aVel', 'aBorn']) {
        const a = this.cloudGeo.attributes[k];
        a.clearUpdateRanges();
        a.addUpdateRange(this.lo * a.itemSize, (this.hi - this.lo + 1) * a.itemSize);
        a.needsUpdate = true;
      }
      this.lo = Infinity;
      this.hi = -1;
    }
  }
}
