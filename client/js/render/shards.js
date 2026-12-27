// What an aeroplane blown apart throws: the pieces too small to be pieces.
//
// The big parts of her -- a wing, the tail, the engine -- are models of their
// own (see breakup.js). Round them goes everything else: skin, frames, glass,
// the contents of the cockpit, a cloud of scraps that leaves the fireball fast,
// loses its way in a second or two and then flutters down. They used to be
// round grey sprites, and then flat pictures of torn ones, which is still what
// they looked like. A scrap is a solid thing: a bit of plate with a torn edge
// and a bend in it, that turns over as it falls, is dark on its far side and
// flashes when a face of it comes round to the sun. So each is one: a small
// sheet, torn and bent its own way (no two alike), lit by the scene's own sun.
//
// One pool, one draw call, and nothing done on the CPU after a scrap is thrown:
// where it is at any moment, how it is turned and what shape it was torn to are
// worked out in the vertex stage from how it was thrown and a number of its
// own, with air drag that takes most of its speed off it in the first second
// and leaves it falling at the slow terminal speed of a sheet of light alloy.

import * as THREE from '../../../vendor/three.module.js';
import { litBy } from './explosion.js';

const VERT = /* glsl */`
uniform float uTime;
uniform float uPix;
attribute vec3 origin;
attribute vec3 vel;
attribute vec4 born;   // x: when, y: how long, z: size in metres, w: seed
attribute vec3 what;   // hot: 0 cold, 1 burning; heft: 0 a scrap of skin, 1 a lump of steel, -1 window glass; the height of the ground under it, 0 at sea
varying float vAge;
varying float vSeed;
varying float vHot;
varying float vEdge;
varying float vThin;
varying float vGlass;
varying vec3 vPos;
varying vec3 vOwn;
#include <common>
#include <fog_pars_vertex>
#include <logdepthbuf_pars_vertex>
float hs(float n) { return fract(sin(n * 12.9898 + born.w * 78.233) * 43758.5453); }
void main() {
  float age = (uTime - born.x) / born.y;
  vAge = age;
  vSeed = born.w;
  vHot = what.x;
  vGlass = step(what.y, -0.5);
  float heft = max(0.0, what.y), ground = what.z;
  gl_Position = vec4(2.0, 2.0, 2.0, 1.0);
  if (age < 0.0 || age > 1.0) return;
  float t = age * born.y;
  // Drag that goes as the speed, and a sheet of skin has a lot of it: what it
  // was thrown with is spent in a second or two, and after that it falls at a
  // few metres a second, fluttering. A lump keeps it, and comes down like one.
  float k = mix(mix(1.4 + born.w * 1.2, 0.28, heft), 0.55 + born.w * 0.5, vGlass);
  float e = 1.0 - exp(-k * t);
  vec3 at = origin + vel * e / k;
  at.y -= 9.81 * (t / k - e / (k * k));
  // A light sheet slides about on the air as it comes down.
  float loose = (1.0 - heft) * (1.0 - vGlass) * smoothstep(0.4, 2.0, t);
  at.xz += loose * 0.9 * vec2(sin(t * (1.7 + born.w * 2.0) + born.w * 50.0), cos(t * (1.3 + born.w * 2.3) + born.w * 31.0));
  bool down = false;
  // A scrap that has come down ashore lies where it fell; one that has
  // reached the sea is in it.
  if (ground > 0.5 && at.y < ground) { down = true; at.y = ground + 0.05; }
  else if (at.y < 0.0) return;
  // Torn: each corner of the sheet pulled in or out its own way, longer one way
  // than the other, curled about one line and creased along another.
  vec2 g = position.xy;                       // -1..1, four corners a side
  float n = floor((g.x + 1.0) * 1.5 + 0.5) + 4.0 * floor((g.y + 1.0) * 1.5 + 0.5);
  float rim = max(abs(g.x), abs(g.y));
  vec2 q = g * (1.0 - rim * 0.62 * hs(n + 3.0)) + 0.22 * (vec2(hs(n + 21.0), hs(n + 43.0)) - 0.5);
  float slim = 0.16 + 0.75 * hs(101.0) * hs(102.0);
  q.y *= slim;
  float a1 = hs(103.0) * 3.14159;
  float cr = abs(dot(g, vec2(cos(a1), sin(a1))) - 0.4 * (hs(104.0) - 0.5));
  float z = (0.25 * hs(105.0) + 0.05) * g.x * g.x + (0.12 + 0.45 * hs(106.0)) * cr * slim + 0.10 * (hs(n + 60.0) - 0.5);
  z *= 1.0 - vGlass;
  vec3 p = vec3(q, z + position.z * mix(0.012, 0.07, heft));
  vEdge = rim;
  vOwn = vec3(g, position.z);
  // Turning over about an axis of its own; slower as the air takes hold of it.
  vec3 ax = normalize(vec3(hs(107.0) - 0.5, hs(108.0) - 0.5, hs(109.0) - 0.5) + 1e-3);
  float w = (5.0 + 22.0 * hs(110.0)) / (0.5 + 1.2 * min(born.z, 3.0));
  float th = hs(111.0) * 6.28 + (down ? 0.0 : w * (t * 0.35 + 0.65 * e / k));
  if (down) { ax = vec3(1.0, 0.0, 0.0); th = 1.45; }
  p = p * cos(th) + cross(ax, p) * sin(th) + ax * dot(ax, p) * (1.0 - cos(th));
  // Never less than a pixel or so across: a splinter a mile off is a speck,
  // not a flicker; it is let thin out instead.
  float dist = -(viewMatrix * vec4(at, 1.0)).z;
  float px = born.z * 0.5 * uPix / max(1.0, dist);
  vThin = clamp(px / 0.8, 0.25, 1.0);
  p *= born.z * 0.5 * max(1.0, 0.8 / max(px, 1e-3));
  vec4 mvPosition = viewMatrix * vec4(at + p, 1.0);
  vPos = mvPosition.xyz;
  gl_Position = projectionMatrix * mvPosition;
  #include <logdepthbuf_vertex>
  #include <fog_vertex>
}
`;

const FRAG = /* glsl */`
uniform vec3 uSunDir;
uniform vec3 uSun;
uniform vec3 uSky;
uniform vec3 uGround;
varying float vAge;
varying float vSeed;
varying float vHot;
varying float vEdge;
varying float vThin;
varying float vGlass;
varying vec3 vPos;
varying vec3 vOwn;
#include <common>
#include <fog_pars_fragment>
#include <logdepthbuf_pars_fragment>
void main() {
  #include <logdepthbuf_fragment>
  vec3 n = normalize(cross(dFdx(vPos), dFdy(vPos)));
  // Paint on one side of it and primer or bare metal on the other; bright where it tore.
  float mottle = fract(sin(dot(floor(vOwn.xy * 3.0 + vSeed * 9.0), vec2(12.9, 78.2))) * 43758.5);
  vec3 paint = mix(vec3(0.045, 0.05, 0.055), vec3(0.20, 0.215, 0.23), fract(vSeed * 7.3));
  vec3 back = mix(vec3(0.05, 0.035, 0.028), vec3(0.12, 0.05, 0.03), fract(vSeed * 13.7));
  vec3 base = (vOwn.z > 0.0 ? paint : back) * (0.55 + 0.45 * mottle);
  base = mix(base, vec3(0.30), smoothstep(0.93, 1.0, vEdge) * 0.6);
  vec3 L = normalize(mat3(viewMatrix) * uSunDir), up = normalize(mat3(viewMatrix) * vec3(0.0, 1.0, 0.0));
  float d = max(0.0, dot(n, L));
  float s = pow(max(0.0, dot(n, normalize(L - normalize(vPos)))), 38.0);
  vec3 col = base * (uSun * d + mix(uGround, uSky, 0.5 + 0.5 * dot(n, up))) + uSun * s * 0.45;
  // One off the middle of the fire is hot where it is thin, for a second.
  float t = vHot * (1.0 - smoothstep(0.05, 0.45, vAge));
  float glow = t * (0.25 + 0.75 * vEdge * vEdge) * (0.5 + 0.5 * mottle);
  col += vec3(1.6, 0.34, 0.05) * glow * glow;
  float solid = 1.0;
  if (vGlass > 0.5) {
    // Window glass: next to nothing square on, the sky in it edge on, green
    // along the break, and a hard flash as a face of it comes round to the sun.
    float skim = pow(1.0 - abs(dot(n, normalize(vPos))), 3.0);
    float glint = pow(max(0.0, abs(dot(n, normalize(L - normalize(vPos))))), 16.0);
    col = uSky * (1.7 + 2.6 * skim) * vec3(0.92, 1.0, 0.98) + uSun * glint * 2.6;
    col = mix(col, vec3(0.42, 0.62, 0.57) * (uSky * 2.0 + uSun * 0.4), smoothstep(0.86, 1.0, vEdge) * 0.7);
    solid = clamp(0.55 + 0.4 * skim + glint + 0.35 * smoothstep(0.86, 1.0, vEdge), 0.0, 1.0);
  }
  gl_FragColor = vec4(col, solid * vThin * (1.0 - smoothstep(0.85, 1.0, vAge)));
  #include <tonemapping_fragment>
  #include <colorspace_fragment>
  #include <fog_fragment>
}
`;

/** A sheet four corners by four, with a front and a back. */
function sheet() {
  const pos = [], idx = [];
  for (const z of [1, -1]) for (let j = 0; j < 4; j++) for (let i = 0; i < 4; i++) pos.push(i / 1.5 - 1, j / 1.5 - 1, z);
  const quad = (a, b, c, d) => idx.push(a, b, c, a, c, d);
  for (let j = 0; j < 3; j++) for (let i = 0; i < 3; i++) {
    const a = j * 4 + i;
    quad(a, a + 1, a + 5, a + 4); quad(a + 16, a + 20, a + 21, a + 17);
  }
  // Its edge.
  const rim = [0, 1, 2, 3, 7, 11, 15, 14, 13, 12, 8, 4];
  rim.forEach((a, i) => { const b = rim[(i + 1) % rim.length]; quad(b, a, a + 16, b + 16); });
  return { pos, idx };
}

export class Shards {
  constructor(scene, max = 2400) {
    this.max = max;
    this.next = 0;
    this.time = 0;
    this.lo = Infinity;
    this.hi = -1;
    this.scene = scene;
    // Nothing alive after this: none of it is drawn when nothing is in the air.
    this.until = -1;
    const { pos, idx } = sheet();
    const geo = new THREE.InstancedBufferGeometry();
    geo.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3));
    geo.setIndex(idx);
    const at = (k, fill = 0) => {
      const a = new THREE.InstancedBufferAttribute(new Float32Array(max * k).fill(fill), k);
      a.setUsage(THREE.DynamicDrawUsage);
      return a;
    };
    geo.setAttribute('origin', at(3));
    geo.setAttribute('vel', at(3));
    geo.setAttribute('born', at(4, -1e9));
    geo.setAttribute('what', at(3));
    geo.instanceCount = max;
    geo.boundingSphere = new THREE.Sphere(new THREE.Vector3(), 1e7);
    this.geo = geo;
    this.mat = new THREE.ShaderMaterial({
      vertexShader: VERT,
      fragmentShader: FRAG,
      uniforms: {
        ...THREE.UniformsUtils.clone(THREE.UniformsLib.fog),
        uTime: { value: 0 },
        uPix: { value: 900 },
        uSunDir: { value: new THREE.Vector3(0.4, 0.7, 0.5).normalize() },
        uSun: { value: new THREE.Color(0.7, 0.65, 0.58) },
        uSky: { value: new THREE.Color(0.35, 0.39, 0.43) },
        uGround: { value: new THREE.Color(0.08, 0.10, 0.11) },
      },
      fog: true,
      transparent: true,
      side: THREE.DoubleSide,
    });
    this.points = new THREE.Mesh(geo, this.mat);
    this.points.frustumCulled = false;
    this.points.renderOrder = 9;
    const size = new THREE.Vector2();
    this.points.onBeforeRender = (renderer, _scene, camera) => {
      if (!camera.isPerspectiveCamera) return;
      renderer.getDrawingBufferSize(size);
      this.mat.uniforms.uPix.value = size.y / (2 * Math.tan((camera.fov * Math.PI) / 360));
    };
    scene.add(this.points);
  }

  /** One scrap, thrown from a point at a velocity. */
  throw(x, y, z, vx, vy, vz, { life = 4, size = 0.6, hot = 0, floor = 0, heft = 0 } = {}) {
    const i = this.next;
    this.next = (i + 1) % this.max;
    const g = this.geo.attributes;
    g.origin.setXYZ(i, x, y, z);
    g.vel.setXYZ(i, vx, vy, vz);
    g.born.setXYZW(i, this.time, life, size, Math.random());
    g.what.setXYZ(i, hot, heft, floor);
    this.until = Math.max(this.until, this.time + life);
    if (i < this.lo) this.lo = i;
    if (i > this.hi) this.hi = i;
  }

  update(dt) {
    this.time += dt;
    this.mat.uniforms.uTime.value = this.time;
    litBy(this);
    // (One is always drawn, of no size, so its shader is made before the first shot.)
    this.geo.instanceCount = this.time > this.until ? 1 : this.max;
    if (this.hi < 0) return;
    for (const k of ['origin', 'vel', 'born', 'what']) {
      const a = this.geo.attributes[k];
      // (What an undrawn frame left is still to go up; a long run of those, and all of it goes.)
      if (a.updateRanges.length > 6) { a.clearUpdateRanges(); a.addUpdateRange(0, a.array.length); a.needsUpdate = true; continue; }
      a.addUpdateRange(this.lo * a.itemSize, (this.hi - this.lo + 1) * a.itemSize);
      a.needsUpdate = true;
    }
    this.lo = Infinity;
    this.hi = -1;
  }

  dispose() {
    this.scene.remove(this.points);
    this.geo.dispose();
    this.mat.dispose();
  }
}
