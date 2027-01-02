// The burst of a thermite anti-aircraft rocket (the Hyuga's 12 cm): a cone
// of burning pellets thrown forward off the rocket's line, each a white-hot
// point drawing a thick white smoke trail after it, so that the burst opens
// in the sky like a flower and hangs there as a spray of white streaks long
// after the pellets have burnt out. That is what the films of Japanese
// incendiary shrapnel show, and nothing like the black knot of a heavy
// shell.
//
// One pool, one draw call, nothing done on the CPU once a pellet is thrown:
// each pellet is a strip of SEG points laid along where it was over the last
// few seconds, worked out in the vertex stage from where and how it was
// thrown (drag that goes as its speed, and gravity), turned to face the eye
// and widened as its smoke spreads. Smoke is laid only while it burns.

import * as THREE from '../../../vendor/three.module.js';

const SEG = 14;
// How far back along its path a pellet's strip reaches (seconds), and how
// long a stretch of its smoke lasts.
const WINDOW = 6.0;
const SMOKE = 5.5;

const VERT = /* glsl */`
uniform float uTime;
uniform float uPix;
uniform float uFogDensity;
uniform vec3 uWind;
attribute float s;      // 0 at the pellet, 1 at the far end of its strip
attribute float side;   // -1 or 1 across it
attribute vec3 aFrom;
attribute vec3 aVel;
attribute vec4 aBorn;   // x: when, y: how long it burns, z: drag, w: seed
varying float vAcross;
varying float vSmoke;
varying float vHead;
varying float vHot;
varying float vFog;

vec3 at(float t, float k) {
  float e = 1.0 - exp(-k * t);
  vec3 p = aFrom + aVel * e / k;
  p.y -= 9.81 * (t / k - e / (k * k));
  return p;
}
vec3 velAt(float t, float k) {
  float x = exp(-k * t);
  vec3 v = aVel * x;
  v.y -= 9.81 * (1.0 - x) / k;
  return v;
}

void main() {
  float age = uTime - aBorn.x;
  float burn = aBorn.y, k = aBorn.z, seed = aBorn.w;
  if (age < 0.0 || age > burn + ${WINDOW.toFixed(2)}) {
    gl_Position = vec4(2.0, 2.0, 2.0, 1.0);
    return;
  }
  // Where the pellet was at this point of its strip, and how long ago.
  float span = min(age, ${WINDOW.toFixed(2)});
  // Its points packed toward the pellet, so the hot head is a short
  // streak and the smoke runs long behind it.
  float ts = age - pow(s, 1.9) * span;
  float gone = step(burn, ts);          // laid after it burnt out: nothing
  ts = min(ts, burn);
  float ago = age - ts;
  vec3 p = at(ts, k);
  // Its smoke drifts with the wind and rises a little, and spreads.
  p += uWind * ago + vec3(0.0, 0.35, 0.0) * ago;
  p += vec3(sin(seed * 91.0 + ts * 0.9), cos(seed * 57.0 + ts * 0.7), sin(seed * 23.0 + ts * 0.8)) * 0.5 * ago;
  vec3 dir = velAt(ts, k) + uWind;
  vec3 view = p - cameraPosition;
  float dist = length(view);
  vec3 across = cross(dir, view);
  float l = length(across);
  across = l > 1e-4 ? across / l : vec3(1.0, 0.0, 0.0);
  // Thick at once (thermite smoke is dense), thicker as it spreads; never
  // under a pixel and a half, but then the thinner for it.
  float w = 0.45 + 0.85 * ago;
  float pixW = 1.6 * dist / uPix;
  float thin = w / max(w, pixW);
  w = max(w, pixW);
  // The pellet itself: never smaller than a hot point you can see.
  float head = (1.0 - step(0.001, s)) * (1.0 - step(burn, age));
  w = mix(w, max(w, max(0.9, 3.0 * dist / uPix)), head);
  p += across * side * w * 0.5;
  vAcross = side;
  float burning = 1.0 - step(burn, age);
  vHead = burning * (1.0 - step(0.001, s)) * thin;
  vHot = burning * (1.0 - smoothstep(0.0, 0.25, ago));
  float dens = (1.0 - smoothstep(0.35 * ${SMOKE.toFixed(2)}, ${SMOKE.toFixed(2)}, ago)) * smoothstep(0.0, 0.08, ago + 0.02);
  vSmoke = dens * (1.0 - gone) * (1.0 - smoothstep(0.85, 1.0, s)) * thin;
  vec4 mv = viewMatrix * vec4(p, 1.0);
  gl_Position = projectionMatrix * mv;
  float fd = uFogDensity * dist;
  vFog = 1.0 - exp(-fd * fd);
}
`;

const FRAG = /* glsl */`
uniform vec3 uFogColor;
uniform float uLight;
uniform float uGlow;
varying float vAcross;
varying float vSmoke;
varying float vHead;
varying float vHot;
varying float vFog;
void main() {
  float edge = 1.0 - vAcross * vAcross;
  // Smoke: white, lit by the day, a little warm where it has just left the
  // fire; soft across its width.
  vec3 smoke = mix(vec3(0.88, 0.88, 0.86) * uLight, vec3(1.0, 0.72, 0.42), vHot * 0.55);
  smoke = mix(smoke, uFogColor, vFog * 0.85);
  float a = vSmoke * edge * 0.78 * (1.0 - vFog * 0.6);
  // The pellet's own fire hides what is behind it.
  a = max(a, vHead * edge * 0.85);
  smoke = mix(smoke, vec3(1.0, 0.8, 0.5), vHead);
  // The pellet itself: white-hot, added over whatever is behind it.
  vec3 glow = vec3(1.0, 0.66, 0.3) * vHead * edge * uGlow * (1.0 - vFog * 0.8);
  gl_FragColor = vec4(smoke * a + glow, a);
}
`;

export class ThermiteBursts {
  constructor(scene, max = 4096) {
    this.max = max;
    this.next = 0;
    this.time = 0;
    this.lo = Infinity;
    this.hi = -1;
    const fog = scene.fog;
    const geo = new THREE.InstancedBufferGeometry();
    const pos = new Float32Array(SEG * 2 * 3);
    const sv = new Float32Array(SEG * 2), side = new Float32Array(SEG * 2);
    for (let i = 0; i < SEG; i++) {
      for (let j = 0; j < 2; j++) {
        sv[i * 2 + j] = i / (SEG - 1);
        side[i * 2 + j] = j ? 1 : -1;
      }
    }
    const index = [];
    for (let i = 0; i < SEG - 1; i++) {
      const a = i * 2;
      index.push(a, a + 1, a + 2, a + 1, a + 3, a + 2);
    }
    geo.setIndex(index);
    geo.setAttribute('position', new THREE.BufferAttribute(pos, 3));
    geo.setAttribute('s', new THREE.BufferAttribute(sv, 1));
    geo.setAttribute('side', new THREE.BufferAttribute(side, 1));
    const inst = (k, fill = 0) => {
      const a = new THREE.InstancedBufferAttribute(new Float32Array(max * k).fill(fill), k);
      a.setUsage(THREE.DynamicDrawUsage);
      return a;
    };
    geo.setAttribute('aFrom', inst(3));
    geo.setAttribute('aVel', inst(3));
    geo.setAttribute('aBorn', inst(4, -1e9));
    geo.instanceCount = max;
    this.geo = geo;
    this.mat = new THREE.ShaderMaterial({
      vertexShader: VERT,
      fragmentShader: FRAG,
      uniforms: {
        uTime: { value: 0 },
        uPix: { value: 900 },
        uGlow: { value: 1.2 },
        uWind: { value: new THREE.Vector3(1.2, 0, 0.6) },
        uLight: {
          value: fog ? 0.35 + 0.65 * Math.min(1, 2.2 * (0.2126 * fog.color.r
            + 0.7152 * fog.color.g + 0.0722 * fog.color.b)) : 1,
        },
        uFogColor: { value: fog ? fog.color.clone() : new THREE.Color(0, 0, 0) },
        uFogDensity: { value: fog ? (fog.density || 0) : 0 },
      },
      transparent: true,
      depthWrite: false,
      side: THREE.DoubleSide,
      // Premultiplied: the smoke goes over what is behind it, the pellets'
      // fire is added to it.
      blending: THREE.CustomBlending,
      blendSrc: THREE.OneFactor,
      blendDst: THREE.OneMinusSrcAlphaFactor,
      blendSrcAlpha: THREE.OneFactor,
      blendDstAlpha: THREE.OneMinusSrcAlphaFactor,
    });
    this.mesh = new THREE.Mesh(geo, this.mat);
    this.mesh.frustumCulled = false;
    this.mesh.renderOrder = 9;
    const size = new THREE.Vector2();
    this.mesh.onBeforeRender = (renderer, _scene, camera) => {
      if (!camera.isPerspectiveCamera) return;
      renderer.getDrawingBufferSize(size);
      this.mat.uniforms.uPix.value = size.y / (2 * Math.tan((camera.fov * Math.PI) / 360));
    };
    scene.add(this.mesh);
  }

  /**
   * One rocket's burst at (x, y, z), going along (dx, dy, dz) at `speed`:
   * `n` pellets thrown forward in a cone about its line.
   */
  burst(x, y, z, dx, dy, dz, speed = 150, n = 16) {
    const l = Math.hypot(dx, dy, dz) || 1;
    dx /= l; dy /= l; dz /= l;
    // Two directions square to its line, to throw the cone round it.
    let ax = -dz, ay = 0, az = dx;
    const al = Math.hypot(ax, az);
    if (al < 1e-3) { ax = 1; az = 0; } else { ax /= al; az /= al; }
    const bx = dy * az - dz * ay, by = dz * ax - dx * az, bz = dx * ay - dy * ax;
    const fwd = Math.min(90, 0.3 * speed);
    const g = this.geo.attributes;
    for (let i = 0; i < n; i++) {
      // Most of them inside 25 deg of its line, a few wide.
      const wide = Math.random() < 0.15;
      const cone = (wide ? 0.45 + Math.random() * 0.35 : Math.sqrt(Math.random()) * 0.42);
      const turn = Math.random() * Math.PI * 2;
      const c = Math.cos(cone), sn = Math.sin(cone);
      const ux = dx * c + (ax * Math.cos(turn) + bx * Math.sin(turn)) * sn;
      const uy = dy * c + (ay * Math.cos(turn) + by * Math.sin(turn)) * sn;
      const uz = dz * c + (az * Math.cos(turn) + bz * Math.sin(turn)) * sn;
      const v = fwd + 55 + Math.random() * 45;
      const j = this.next;
      this.next = (j + 1) % this.max;
      g.aFrom.setXYZ(j, x, y, z);
      g.aVel.setXYZ(j, ux * v, uy * v, uz * v);
      g.aBorn.setXYZW(j, this.time + Math.random() * 0.04, 1.3 + Math.random() * 1.2, 1.3 + Math.random() * 0.6, Math.random());
      if (j < this.lo) this.lo = j;
      if (j > this.hi) this.hi = j;
    }
  }

  update(dt) {
    this.time += dt;
    this.mat.uniforms.uTime.value = this.time;
    if (this.hi < 0) return;
    for (const k of ['aFrom', 'aVel', 'aBorn']) {
      const a = this.geo.attributes[k];
      a.clearUpdateRanges();
      a.addUpdateRange(this.lo * a.itemSize, (this.hi - this.lo + 1) * a.itemSize);
      a.needsUpdate = true;
    }
    this.lo = Infinity;
    this.hi = -1;
  }
}
