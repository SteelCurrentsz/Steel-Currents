// What an aeroplane leaves in the air: her vapour trails, and the flash and
// the smoke of her guns.
//
// The trails are laid behind her wingtips -- only when she is pulled hard and
// the air over her tips is wrung out into cloud -- behind her engines when she
// is high enough for the exhaust to freeze into a contrail, and out of a holed
// tank. Each is the line of points she has been through, drawn as soft puffs
// of vapour strung along it that grow, wander apart and fade as it ages, so
// it reads as white air and not a strip. One draw call for every trail. A
// burning aeroplane's flame is drawn on her too (PlaneFires).
//
// The muzzle flash is hers, not the sky's. A flash put into the world where
// the gun was when it fired is left a dozen metres behind a fighter in the
// twentieth of a second it lasts; this one is drawn on her, at each muzzle, in
// her own frame, a different shape every frame the trigger is held. The
// smoke is the sky's: a grey thread off each gun that the slipstream takes and
// the aeroplane flies out of.
import * as THREE from '../../../vendor/three.module.js';
import { sendUsed } from './sent.js';
import { film, filmUniforms, litBy, FIRE_LIGHT } from './explosion.js';

// ---- the trails ------------------------------------------------------------

/**
 * The kinds of trail, and how each one lives.
 *
 * `life` is how long a piece of it lasts, in seconds; `wide` how broad it is
 * born and how broad it has spread to by the end, in metres; `head` how long
 * after she has passed through a piece of air the trail is fully formed
 * there -- vapour off a tip is there at once, an engine's contrail is a
 * length or so of clear air behind her before the exhaust freezes, and fuel
 * is there the moment it leaves the hole; `sink` how fast it settles;
 * `drift` how far its puffs wander apart as it ages; `gap` how far apart its
 * puffs are laid while it is young (they thin out as it spreads); `body` how
 * dense it is; `patch` how much it breaks up into thick and thin stretches
 * as it ages; `rgb` its colour.
 */
const KIND = {
  // A tip's vapour is a wisp wrung out of the air for as long as the wing is
  // working hard, and it is gone again in a second or two.
  tip: {
    life: 1.6, wide: [0.4, 3.5], head: 0.02, sink: 0, drift: 0.6, gap: 0.35, body: 0.4, patch: 0.6,
    rgb: [0.97, 0.98, 1.0], max: 140,
  },
  // An engine's contrail: a narrow dense streak a length behind her that
  // spreads into soft broken cloud and thins away.
  engine: {
    life: 16, wide: [1.3, 28], head: 0.35, sink: 0.25, drift: 1.2, gap: 1.0, body: 0.55,
    patch: 1, rgb: [0.97, 0.98, 1.0], max: 720, step: 5,
  },
  // Petrol out of a holed wing tank: a thin dense jet of white mist straight
  // out of the hole that fans out and evaporates in a few seconds.
  fuel: {
    life: 3.5, wide: [0.3, 7], head: 0, sink: 0.6, drift: 0.9, gap: 0.22, body: 0.6, patch: 0.7,
    rgb: [0.93, 0.94, 0.95], max: 260, step: 1.2,
  },
};

// The air the trails hang in moves, a little, all one way: an old trail is
// carried off its line rather than left hanging exactly where it was laid.
const WIND = { x: 1.1, z: 0.6 };

class Trail {
  constructor(kind) {
    Object.assign(this, KIND[kind]);
    this.pts = [];
    this.seen = 0;
    // Each trail has its own puffs: no two of them alike.
    this.seed = Math.floor(Math.random() * 100000);
  }

  push(x, y, z, a, t) {
    const last = this.pts[this.pts.length - 1];
    // A new point every metre and a half or every fortieth of a second,
    // whichever comes first; in between the newest point rides with her, so
    // the trail always reaches right back to whatever is laying it. An
    // engine's trail lives a long time and is laid coarser.
    // Measured from the point before it, and from when the newest was laid
    // (`b`), not from where it has since been carried to.
    const step = this.step || 1.5;
    const prev = this.pts[this.pts.length - 2];
    if (last && prev && Math.hypot(x - prev.x, y - prev.y, z - prev.z) < step
      && t - last.b < step / 60) {
      last.d = prev.d + Math.hypot(x - prev.x, y - prev.y, z - prev.z);
      last.x = x; last.y = y; last.z = z; last.a = a; last.t = t;
      return;
    }
    const d = last ? last.d + Math.hypot(x - last.x, y - last.y, z - last.z) : 0;
    this.pts.push({ x, y, z, a, t, d, b: t });
    if (this.pts.length > this.max) this.pts.shift();
  }

  trim(t) {
    while (this.pts.length > 1 && t - this.pts[1].t > this.life) this.pts.shift();
    if (this.pts.length === 1 && t - this.pts[0].t > this.life) this.pts.length = 0;
  }
}

/** A number from 0 to 1 that is always the same for the same `n`. */
function hash(n) {
  const s = Math.sin(n * 12.9898 + 78.233) * 43758.5453;
  return s - Math.floor(s);
}

/**
 * Four puffs of vapour, side by side in one picture: each a soft round body
 * whose edge is broken into lumps, denser and lit in some places than others.
 * Strung together, many of them overlapping, they are the trail -- seen from
 * any side, end-on as well, as a body of white air and not a strip.
 */
function puffTexture() {
  if (typeof document === 'undefined') return null;
  const S = 128;
  const c = document.createElement('canvas');
  c.width = S * 2; c.height = S * 2;
  const g = c.getContext('2d');
  const img = g.createImageData(S * 2, S * 2);
  const vn = (x, y, s) => {
    const xi = Math.floor(x), yi = Math.floor(y);
    let xf = x - xi, yf = y - yi;
    xf = xf * xf * (3 - 2 * xf); yf = yf * yf * (3 - 2 * yf);
    const h = (i, j) => hash(i * 157 + j * 311 + s * 1013);
    return (h(xi, yi) * (1 - xf) + h(xi + 1, yi) * xf) * (1 - yf)
      + (h(xi, yi + 1) * (1 - xf) + h(xi + 1, yi + 1) * xf) * yf;
  };
  const fbm = (x, y, s) => {
    let v = 0, a = 0.5, f = 1;
    for (let o = 0; o < 5; o++) { v += a * vn(x * f, y * f, s + o * 7); a *= 0.5; f *= 2.03; }
    return v / 0.96875;
  };
  for (let q = 0; q < 4; q++) {
    const ox = (q % 2) * S, oy = Math.floor(q / 2) * S;
    for (let y = 0; y < S; y++) {
      for (let x = 0; x < S; x++) {
        const u = (x + 0.5) / S * 2 - 1, v = (y + 0.5) / S * 2 - 1;
        const r = Math.hypot(u, v);
        const n = fbm(u * 2.6 + q * 5, v * 2.6, q * 3 + 1);
        const fine = fbm(u * 7 + 11, v * 7 + q, q * 3 + 2);
        // The edge, broken into lumps; the middle soft and full.
        const edge = r + (n - 0.5) * 0.75 + (fine - 0.5) * 0.18;
        let a = Math.max(0, Math.min(1, (0.92 - edge) / 0.62));
        a = a * a * (3 - 2 * a);
        a *= 0.65 + 0.5 * n;
        // Lit from above: the tops of the lumps bright, their undersides a
        // touch grey, carried in the colour.
        const lit = 0.8 + 0.2 * Math.max(0, Math.min(1, n * 1.3 - v * 0.35));
        const k = ((oy + y) * S * 2 + ox + x) * 4;
        const L = Math.round(255 * lit);
        img.data[k] = L; img.data[k + 1] = L; img.data[k + 2] = L;
        img.data[k + 3] = Math.round(255 * Math.max(0, Math.min(1, a)));
      }
    }
  }
  g.putImageData(img, 0, 0);
  const t = new THREE.CanvasTexture(c);
  t.colorSpace = THREE.SRGBColorSpace;
  t.generateMipmaps = true;
  t.minFilter = THREE.LinearMipmapLinearFilter;
  return t;
}

const PUFF_VERT = /* glsl */`
attribute vec2 corner;
attribute vec3 iPos;
attribute vec4 iData;   // size, turn, opacity, brightness
attribute vec4 iTint;   // colour, and which of the four puffs
varying vec2 vUv;
varying float vA;
varying vec3 vCol;
varying float vUp;
#include <fog_pars_vertex>
void main() {
  vec4 mvPosition = modelViewMatrix * vec4(iPos, 1.0);
  float c = cos(iData.y), s = sin(iData.y);
  vec2 r = vec2(c * corner.x - s * corner.y, s * corner.x + c * corner.y);
  mvPosition.xy += r * iData.x;
  gl_Position = projectionMatrix * mvPosition;
  float q = iTint.w;
  vUv = (corner * 0.5 + 0.5 + vec2(mod(q, 2.0), floor(q / 2.0))) * 0.5;
  vA = iData.z;
  vCol = iTint.rgb * iData.w;
  // Which way is up on the screen at this corner, for the light.
  vUp = corner.y;
  #include <fog_vertex>
}
`;
const PUFF_FRAG = /* glsl */`
uniform sampler2D map;
varying vec2 vUv;
varying float vA;
varying vec3 vCol;
varying float vUp;
#include <fog_pars_fragment>
void main() {
  vec4 t = texture2D(map, vUv);
  float a = t.a * vA;
  if (a < 0.004) discard;
  // The sun is above: the top of each puff a little brighter than its belly.
  vec3 col = vCol * t.rgb * (0.9 + 0.1 * vUp);
  gl_FragColor = vec4(col, a);
  #include <tonemapping_fragment>
  #include <colorspace_fragment>
  #include <fog_fragment>
}
`;

export class Contrails {
  constructor(scene, max = 30000) {
    this.trails = new Map();
    this.max = max;
    this.time = 0;
    const geo = new THREE.InstancedBufferGeometry();
    geo.setAttribute('corner', new THREE.Float32BufferAttribute([-1, -1, 1, -1, -1, 1, 1, 1], 2));
    // three wants a position attribute to know how many vertices there are.
    geo.setAttribute('position', new THREE.Float32BufferAttribute(new Float32Array(12), 3));
    geo.setIndex([0, 1, 2, 2, 1, 3]);
    this.iPos = new THREE.InstancedBufferAttribute(new Float32Array(max * 3), 3).setUsage(THREE.DynamicDrawUsage);
    this.iData = new THREE.InstancedBufferAttribute(new Float32Array(max * 4), 4).setUsage(THREE.DynamicDrawUsage);
    this.iTint = new THREE.InstancedBufferAttribute(new Float32Array(max * 4), 4).setUsage(THREE.DynamicDrawUsage);
    geo.setAttribute('iPos', this.iPos);
    geo.setAttribute('iData', this.iData);
    geo.setAttribute('iTint', this.iTint);
    geo.instanceCount = 0;
    this.geo = geo;
    this.mesh = new THREE.Mesh(geo, new THREE.ShaderMaterial({
      uniforms: THREE.UniformsUtils.merge([THREE.UniformsLib.fog, { map: { value: null } }]),
      vertexShader: PUFF_VERT, fragmentShader: PUFF_FRAG,
      transparent: true, depthWrite: false, fog: true,
    }));
    this.mesh.material.uniforms.map.value = puffTexture();
    this.mesh.frustumCulled = false;
    this.mesh.renderOrder = 2;
    this.mesh.visible = false;
    scene.add(this.mesh);
  }

  trail(id, kind) {
    let tr = this.trails.get(id);
    if (!tr) { tr = new Trail(kind); this.trails.set(id, tr); }
    return tr;
  }

  /**
   * Lay trail behind one aeroplane for this frame.
   *
   * `key` is which aeroplane; `m` is her world matrix; `tips` is where her
   * wingtips are in her own frame and `nose` her engine; `g` is how hard she
   * is pulling, `v` how fast she is going and `y` how high she is. `has`
   * says which tips she still has -- a wing shot off takes its tip and its
   * trail with it -- and `engine` whether her engine's trail is laid at all.
   * `nose` may be a list of points instead of one, for an aeroplane with more
   * than one engine.
   */
  lay(key, m, tips, nose, g, v, y, has = null, engine = true) {
    const t = this.time;
    // The tips: nothing at all in ordinary flight. It comes when she is
    // hauled round hard and fast (low pressure over the tip is what condenses
    // the vapour, and it goes as the lift she is making) and goes when she
    // eases off.
    const pull = Math.max(0, Math.min(1, (Math.abs(g) - 2.2) / 3));
    const fast = Math.max(0, Math.min(1, (v - 60) / 60));
    const a = Math.min(0.7, pull * pull * (0.35 + 0.65 * fast));
    const p = new THREE.Vector3();
    tips.forEach((tip, i) => {
      const id = key + ':' + i;
      // That wingtip has gone: so has its trail, at once.
      if (has && !has[i]) { this.trails.delete(id); return; }
      if (a <= 0.01 && !this.trails.has(id)) return;
      const tr = this.trail(id, 'tip');
      p.fromArray(tip).applyMatrix4(m);
      tr.push(p.x, p.y, p.z, a, t);
      tr.seen = t;
    });
    // And the engine's own, once she is up where the air is cold enough.
    // Tuned to the heights this battle is fought at rather than to the eight
    // thousand metres a real contrail wants: a strike down at a few hundred
    // metres leaves no trail, the heavies at their bombing height do.
    const high = Math.max(0, Math.min(1, (y - 700) / 900));
    const ea = Math.min(0.95, high * (0.55 + 0.45 * high) * Math.max(0.7, fast));
    const noses = Array.isArray(nose[0]) ? nose : [nose];
    noses.forEach((n, k) => {
      const id = key + ':e' + k;
      if (!engine || (ea <= 0.01 && !this.trails.has(id))) return;
      const tr = this.trail(id, 'engine');
      p.fromArray(n).applyMatrix4(m);
      tr.push(p.x, p.y, p.z, ea, t);
      tr.seen = t;
    });
  }

  /**
   * Fuel streaming out of a holed tank, at `x, y, z` in the world, this
   * frame. `key` is which tank on which aeroplane; `a` how thick the plume is.
   */
  vent(key, x, y, z, a = 1) {
    const tr = this.trail(key + ':f', 'fuel');
    tr.push(x, y, z, a, this.time);
    tr.seen = this.time;
  }

  /**
   * Age them, and lay the puffs that make them for this frame.
   *
   * Each puff sits at a fixed distance along the line she flew, so it stays
   * where it is from frame to frame and only grows, drifts and fades. Young,
   * they are small and packed close -- a narrow dense streak. As the trail
   * spreads they grow, wander apart and every other one is let go, so an old
   * trail is a broken row of soft cloud and not a ruled line; a trail far off
   * is laid with fewer, bigger ones.
   */
  update(dt, camera) {
    this.time += dt;
    const t = this.time;
    const pos = this.iPos.array;
    const dat = this.iData.array;
    const tint = this.iTint.array;
    const eye = camera.position;
    let q = 0;
    const P = this.scratch || (this.scratch = []);
    for (const [id, tr] of this.trails) {
      tr.trim(t);
      if (!tr.pts.length && t - tr.seen > 1) { this.trails.delete(id); continue; }
      const pts = tr.pts;
      const n = pts.length;
      if (n < 2) continue;
      const [r, g, b] = tr.rgb;
      for (let i = 0; i < n; i++) {
        const p = pts[i];
        const age = Math.max(0, t - p.t);
        const life = Math.min(1, age / tr.life);
        const o = P[i] || (P[i] = {});
        // Spreads quickly at first and then slowly, as a plume of vapour
        // mixes into the air round it; settles, and goes down the wind.
        o.w = tr.wide[0] + (tr.wide[1] - tr.wide[0]) * Math.pow(life, 0.45);
        o.x = p.x + WIND.x * age * 0.5;
        o.y = p.y - tr.sink * age;
        o.z = p.z + WIND.z * age * 0.5;
        o.d = p.d;
        o.life = life;
        o.age = age;
        const form = tr.head > 0 ? Math.min(1, age / tr.head) : 1;
        // Fading out over the back half of its life, not cut off.
        const k = Math.max(0, Math.min(1, (life - 0.4) / 0.6));
        const fade = 1 - k * k * (3 - 2 * k);
        o.a = i === 0 ? 0 : Math.min(1, p.a * tr.body * form * form * fade);
      }
      const gap = tr.gap;
      for (let i = 0; i < n - 1 && q < this.max; i++) {
        const A = P[i], C = P[i + 1];
        const span = C.d - A.d;
        if (span <= 1e-3 || span > 80) continue;
        if (A.a <= 0.002 && C.a <= 0.002) continue;
        // How many puffs to skip here: as many as it has spread, and as far
        // off as it is.
        const w = Math.max(A.w, C.w);
        const far = Math.hypot(A.x - eye.x, A.y - eye.y, A.z - eye.z);
        const want = Math.max(1, w / (gap * 2.6), far / 220);
        let stride = 1;
        while (stride * 2 <= want && stride < 256) stride *= 2;
        const step = gap * stride;
        // Each puff a little wider than the trail is, overlapping its
        // neighbours; together they come to the trail's own density.
        const over = Math.max(1, (w * 1.1) / step);
        const k0 = Math.ceil(A.d / step);
        const k1 = C.d / step;
        for (let k = k0; k < k1 && q < this.max; k++) {
          const d = k * step;
          const f = (d - A.d) / span;
          const kk = k * stride;
          const h1 = hash(kk + tr.seed), h2 = hash(kk * 1.37 + tr.seed + 17);
          const h3 = hash(kk * 2.11 + tr.seed + 41), h4 = hash(kk * 0.71 + tr.seed + 89);
          const life = A.life + (C.life - A.life) * f;
          const age = A.age + (C.age - A.age) * f;
          const wd = A.w + (C.w - A.w) * f;
          const al = A.a + (C.a - A.a) * f;
          if (al <= 0.002) continue;
          // Wandering off the line as the air it is in turns over: little
          // while it is young, a good deal once it is old.
          const wan = wd * (0.18 + 0.4 * Math.min(1, life * 3)) * tr.drift + Math.sqrt(age) * 0.3 * tr.drift;
          const x = A.x + (C.x - A.x) * f + (h1 - 0.5) * wan;
          const y = A.y + (C.y - A.y) * f + (h2 - 0.5) * wan * 0.7;
          const z = A.z + (C.z - A.z) * f + (h3 - 0.5) * wan;
          // Some puffs bigger than others, and some thinner, so its density
          // comes and goes along it.
          const size = wd * (0.42 + 0.35 * h4) * (1 + 0.25 * Math.min(1, life * 2));
          const lump = 0.35 + 1.3 * hash(kk * 3.3 + tr.seed + 7) * Math.min(1, 0.5 + life * 2);
          // And in stretches: thick here, nearly gone there, more so the
          // older it is -- the way a real trail breaks up.
          const pv = d / 70 + tr.seed * 0.013;
          const pi = Math.floor(pv), pf = pv - pi;
          const ps = pf * pf * (3 - 2 * pf);
          const pn = hash(pi + tr.seed) * (1 - ps) + hash(pi + 1 + tr.seed) * ps;
          const patchy = 1 - tr.patch * Math.min(1, 0.25 + life * 1.6) * (1 - pn) * 0.85;
          const each = Math.min(1, (1 - Math.pow(1 - Math.min(0.98, al * patchy), 1 / over)) * lump);
          pos[q * 3] = x; pos[q * 3 + 1] = y; pos[q * 3 + 2] = z;
          dat[q * 4] = size;
          dat[q * 4 + 1] = h2 * 6.283 + age * (h1 - 0.5) * 0.15;
          dat[q * 4 + 2] = each;
          dat[q * 4 + 3] = 1 - 0.1 * life;
          tint[q * 4] = r; tint[q * 4 + 1] = g; tint[q * 4 + 2] = b;
          tint[q * 4 + 3] = Math.floor(h3 * 4) % 4;
          q++;
        }
      }
    }
    this.geo.instanceCount = q;
    this.mesh.visible = q > 0;
    if (q) {
      sendUsed(this.iPos, q);
      sendUsed(this.iData, q);
      sendUsed(this.iTint, q);
    }
  }
}

// ---- fire on an aeroplane ----------------------------------------------------

/**
 * The fire on an aeroplane: petrol burning in the slipstream.
 *
 * Film, as the ships' fires and every explosion are (explosion.js), and not
 * noise. Two things make it up. Out of the hole come licks of the pool-fire
 * film, a dozen or so small ones torn off one after another, each laid over
 * along the stream and never drawn out to more than twice its breadth: one
 * picture pulled out to the length of the whole flame was a ruled streak (28
 * Dec 2026). And round and behind them gouts of the petrol film, each playing
 * on from fire into black soot as it is carried astern -- so from the side it is a long torn
 * flame that goes over to smoke, and from dead astern, where a chasing pilot
 * sees it, a boiling of fire with the smoke rolling out round it.
 *
 * Every gout is worked out in the vertex shader from one row a fire. They are
 * drawn in their order along the stream, furthest from the eye first (`flip`),
 * so the smoke of one lies properly over the fire of the next.
 */
const GOUTS = 13;     // gouts of burning petrol a fire
const LICKS = 14;     // licks of flame at the hole
const RATE = 5.5;     // gouts let go a second
const FLAME_VERT = /* glsl */`
uniform float uMeta;       // the frames there are
uniform vec3 uSunDir;
attribute vec2 corner;
attribute vec2 spr;        // which gout, or which lick; 1 for a lick
attribute vec4 iRoot;      // where the hole is, and the fire's seed
attribute vec4 iDir;       // the way the stream goes, and how long it is
attribute vec4 iData;      // width, heat, how many gouts it has let go, 1 when its tail is nearer the eye than its root
varying vec2 vQ;
flat varying vec4 vA;      // frame, lick, how much of it there is, near
flat varying vec4 vB;      // fire, soot, seed, age
flat varying vec3 vSun;
#include <common>
#include <fog_pars_vertex>
#include <logdepthbuf_pars_vertex>
float h1(float n) { return fract(sin(n * 12.9898) * 43758.5453); }
void main() {
  float wide = iData.x, heat = iData.y, seed = iRoot.w, len = iDir.w;
  vec3 dir = iDir.xyz;
  vec3 s1 = normalize(cross(dir, abs(dir.y) < 0.9 ? vec3(0.0, 1.0, 0.0) : vec3(1.0, 0.0, 0.0)));
  vec3 s2 = cross(dir, s1);
  vec3 vd = mat3(viewMatrix) * dir;
  float al = length(vd.xy);
  vec2 ax = al > 1e-3 ? vd.xy / al : vec2(0.0, 1.0);
  vec2 q = corner, r;
  vec3 c;
  float hw, hl, turn = 0.0, side = 1.0;
  if (spr.y > 0.5) {
    // A lick: torn off at the hole, carried down the stream, burnt out before
    // the gouts are. Drawn small and many, so the whole of it is ragged.
    float phase = iData.z * 3.0 + seed * 5.0;
    float slot = iData.w > 0.5 ? spr.x : float(${LICKS - 1}) - spr.x;
    float t = (slot + fract(phase)) / float(${LICKS});
    float id = floor(phase) - slot;
    float r1 = h1(id * 1.3 + seed), r2 = h1(id * 2.9 + seed * 2.0), r3 = h1(id * 4.7 + seed * 3.0);
    float go = t * (0.7 + 0.3 * t);
    c = iRoot.xyz + dir * len * 0.62 * go + (s1 * (r1 - 0.5) + s2 * (r2 - 0.5)) * wide * (0.12 + 0.75 * go);
    hw = wide * (0.34 + 0.5 * sqrt(t)) * (0.75 + 0.5 * r3);
    hl = hw * (1.0 + 0.85 * al);
    turn = (r2 - 0.5) * 0.7;
    side = r1 < 0.5 ? -1.0 : 1.0;
    vA = vec4(fract(r3 + t * 0.35) * uMeta, 1.0, smoothstep(0.0, 0.08, t) * (1.0 - smoothstep(0.5, 1.0, t)) * (0.6 + 0.4 * heat), 1.0);
    vB = vec4(1.2 - 0.6 * t, 0.8, r2, t * 2.0 + r1 * 20.0);
    r = vec2(q.x * hw, q.y * hl);
  } else {
    float phase = iData.z + seed * 7.0;
    float slot = iData.w > 0.5 ? spr.x : float(${GOUTS - 1}) - spr.x;
    float t = (slot + fract(phase)) / float(${GOUTS});
    float id = floor(phase) - slot;
    float r1 = h1(id * 1.7 + seed), r2 = h1(id * 3.1 + seed * 2.0), r3 = h1(id * 5.9 + seed * 3.0);
    // Let go slowly at the hole and taken up by the slipstream.
    float go = t * (0.62 + 0.38 * t);
    c = iRoot.xyz + dir * len * go + (s1 * (r1 - 0.5) + s2 * (r2 - 0.5)) * wide * (0.1 + 0.7 * go) + vec3(0.0, wide * 0.22 * go * go, 0.0);
    float sz = wide * (0.22 + 0.95 * pow(go, 0.7)) * (0.8 + 0.4 * r3);
    hw = sz; hl = sz * (1.0 + 0.4 * al * (1.0 - 0.5 * go));
    turn = (r1 - 0.5) * 6.283 + (r2 - 0.5) * 1.2 * t;
    side = r3 < 0.5 ? -1.0 : 1.0;
    // From its fire on to black soot. The first of it is hidden in the licks:
    // out in the open there it was a string of white lumps.
    vA = vec4(mix(9.0, 34.0, pow(t, 0.8)), 0.0, smoothstep(0.06, 0.3, t) * (1.0 - smoothstep(0.72, 1.0, t)), 1.0);
    vB = vec4(0.95 * (0.55 + 0.45 * heat) * (1.0 - 0.5 * t), mix(0.35, 1.1, t), r2, t * 3.0 + r1 * 9.0);
    r = vec2(q.x * hw, q.y * hl);
  }
  vec4 centre = viewMatrix * vec4(c, 1.0);
  vec3 p = centre.xyz;
  vec2 px = vec2(ax.y, -ax.x);
  p.xy += px * r.x + ax * r.y;
  // Brought a little toward the eye, so the plating it pours over does not
  // cut it in half.
  float cd = length(centre.xyz);
  p *= 1.0 - min(hw * 0.5, cd * 0.4) / max(cd, 1e-3);
  vA.w = smoothstep(0.15, 1.1, cd / max(hw, 0.5));
  // The picture is turned on its card; the card lies along the stream.
  float cs = cos(turn), sn = sin(turn);
  vQ = vec2(cs * q.x + sn * q.y, -sn * q.x + cs * q.y) * vec2(side, 1.0);
  vec3 S = mat3(viewMatrix) * uSunDir;
  vec2 l = vec2(dot(S.xy, px), dot(S.xy, ax));
  vSun = normalize(vec3((cs * l.x + sn * l.y) * side, -sn * l.x + cs * l.y, S.z));
  vec4 mvPosition = vec4(p, 1.0);
  gl_Position = projectionMatrix * mvPosition;
  #include <logdepthbuf_vertex>
  #include <fog_vertex>
}
`;
const FLAME_FRAG = /* glsl */`
uniform sampler2D uCurl;
uniform sampler2D fireA; uniform sampler2D fireB; uniform sampler2D fireM;
uniform sampler2D fuelA; uniform sampler2D fuelB; uniform sampler2D fuelM;
uniform vec3 uSun;
uniform vec3 uSky;
uniform vec3 uGround;
uniform vec4 uFilm;     // frames across a sheet, frames, em, ep
uniform float uMove;
varying vec2 vQ;
flat varying vec4 vA;
flat varying vec4 vB;
flat varying vec3 vSun;
#include <common>
#include <fog_pars_fragment>
#include <logdepthbuf_pars_fragment>
${FIRE_LIGHT}
vec2 cell(float f, vec2 uv) {
  float g = uFilm.x, row = floor(f / g + 0.001);
  uv = clamp(uv, 0.004, 0.996);
  return vec2((f - row * g + uv.x) / g, 1.0 - (row + 1.0 - uv.y) / g);
}
void main() {
  #include <logdepthbuf_fragment>
  bool lick = vA.y > 0.5;
  // The corners of a turned picture are outside it.
  if (max(abs(vQ.x), abs(vQ.y)) > 1.0) discard;
  vec2 uv = vQ * 0.5 + 0.5;
  vec2 cuv = vQ * 0.7 + vB.z * 7.0;
  vec3 n1 = texture2D(uCurl, cuv - vec2(0.0, vB.w * 0.22)).rgb;
  vec3 n2 = texture2D(uCurl, cuv * 3.1 + n1.xy * 0.12 - vec2(0.0, vB.w * 0.55)).rgb;
  uv += ((n1.xy - 0.5) * 0.05 + (n2.xy - 0.5) * 0.02) * (lick ? smoothstep(0.0, 0.2, uv.y) : 1.0);
  if (uv.x < 0.0 || uv.x > 1.0 || uv.y < 0.0 || uv.y > 1.0) discard;
  float f0 = floor(vA.x), k = vA.x - f0, f1 = mod(f0 + 1.0, uFilm.y);
  vec2 dx = dFdx(uv) / uFilm.x, dy = dFdy(uv) / uFilm.x;
  vec3 A, B;
  if (lick) {
    vec2 mv = (textureGrad(fireM, cell(f0, uv), dx, dy).xy - 0.50196) * 2.0 * uMove;
    vec2 c0 = cell(f0, uv - mv * k), c1 = cell(f1, uv + mv * (1.0 - k));
    A = mix(textureGrad(fireA, c0, dx, dy).rgb, textureGrad(fireA, c1, dx, dy).rgb, k);
    B = textureGrad(fireB, c0, dx, dy).rgb;
  } else {
    vec2 mv = (textureGrad(fuelM, cell(f0, uv), dx, dy).xy - 0.50196) * 2.0 * uMove;
    vec2 c0 = cell(f0, uv - mv * k), c1 = cell(f1, uv + mv * (1.0 - k));
    A = mix(textureGrad(fuelA, c0, dx, dy).rgb, textureGrad(fuelA, c1, dx, dy).rgb, k);
    B = textureGrad(fuelB, c0, dx, dy).rgb;
  }
  if (A.r < 0.012 && A.g < 0.02) discard;
  B *= B;
  float top = A.b * A.b, n = n1.r * 0.55 + n2.g * 0.45;
  float edge = 4.0 * A.r * (1.0 - A.r);
  float a = clamp(A.r + (n - 0.5) * 0.9 * edge, 0.0, 1.0);
  a = (1.0 - exp(log(1.0 - min(a, 0.992)) * vB.y * vA.z)) * vA.w;
  if (lick) a *= smoothstep(0.0, 0.22, uv.y) * (1.0 - smoothstep(0.6, 0.95, uv.y));
  if (a < 0.004) discard;
  vec3 w = vSun * vSun;
  float lit = w.x * (vSun.x > 0.0 ? B.r : B.g) + w.y * (vSun.y > 0.0 ? top : 0.12 * B.b)
            + w.z * (vSun.z > 0.0 ? B.b : 0.10 + 0.9 * pow(1.0 - A.r, 1.5));
  float relief = 0.72 + 0.56 * (n1.b * 0.5 + n2.b * 0.5);
  vec3 lamp = uSun * lit * relief * relief * 1.5 + uSky * (0.20 + 0.52 * top + 0.28 * B.b) * relief + uGround * (0.25 + 0.3 * B.b) * (1.0 - top);
  vec3 col = vec3(0.034, 0.030, 0.028) * lamp;
  float e = pow(A.g, uFilm.w) * uFilm.z * vB.x;
  e *= 0.35 + 1.2 * smoothstep(0.18, 0.80, n1.b * 0.45 + n2.r * 0.55);
  col += fireLight(e) * 1.7 / max(A.r, 0.25);
  gl_FragColor = vec4(col, 1.0);
  #include <tonemapping_fragment>
  #include <colorspace_fragment>
  #include <fog_fragment>
  gl_FragColor = vec4(gl_FragColor.rgb * a, a);
}
`;

/** One fire's cards: a quad each, its corner and its place in the stream. */
function flameGeometry() {
  const corner = [], spr = [], idx = [];
  for (let k = 0; k < GOUTS + LICKS; k++) {
    const v = corner.length / 2, lick = k >= GOUTS;
    for (const [x, y] of [[-1, -1], [1, -1], [1, 1], [-1, 1]]) {
      corner.push(x, y);
      spr.push(lick ? LICKS - 1 - (k - GOUTS) : GOUTS - 1 - k, lick ? 1 : 0);
    }
    idx.push(v, v + 1, v + 2, v, v + 2, v + 3);
  }
  const g = new THREE.InstancedBufferGeometry();
  // three.js wants a position attribute to count the vertices by.
  g.setAttribute('position', new THREE.Float32BufferAttribute(new Float32Array(corner.length / 2 * 3), 3));
  g.setAttribute('corner', new THREE.Float32BufferAttribute(corner, 2));
  g.setAttribute('spr', new THREE.Float32BufferAttribute(spr, 2));
  g.setIndex(idx);
  return g;
}

export class PlaneFires {
  constructor(scene, max = 96) {
    this.scene = scene;
    this.max = max;
    this.rows = [];
    this.n = 0;
    const geo = flameGeometry();
    const dyn = (k) => new THREE.InstancedBufferAttribute(new Float32Array(max * k), k).setUsage(THREE.DynamicDrawUsage);
    this.iRoot = dyn(4);
    this.iDir = dyn(4);
    this.iData = dyn(4);
    geo.setAttribute('iRoot', this.iRoot);
    geo.setAttribute('iDir', this.iDir);
    geo.setAttribute('iData', this.iData);
    geo.instanceCount = 0;
    this.geo = geo;
    this.uniforms = {
      ...THREE.UniformsUtils.clone(THREE.UniformsLib.fog),
      uMeta: { value: 64 },
      uSunDir: { value: new THREE.Vector3(0.4, 0.7, 0.5).normalize() },
      uSun: { value: new THREE.Color(0.7, 0.65, 0.58) },
      uSky: { value: new THREE.Color(0.35, 0.39, 0.43) },
      uGround: { value: new THREE.Color(0.08, 0.10, 0.11) },
      uFilm: { value: new THREE.Vector4(8, 64, 6, 2.6) },
      uMove: { value: 0.12 },
    };
    if (typeof document !== 'undefined') {
      const u = filmUniforms();
      for (const n of ['uCurl', 'fireA', 'fireB', 'fireM', 'fuelA', 'fuelB', 'fuelM']) this.uniforms[n] = u[n];
    }
    this.mat = new THREE.ShaderMaterial({
      uniforms: this.uniforms, vertexShader: FLAME_VERT, fragmentShader: FLAME_FRAG,
      fog: true, transparent: true, depthWrite: false, side: THREE.DoubleSide,
      blending: THREE.CustomBlending, blendEquation: THREE.AddEquation,
      blendSrc: THREE.OneFactor, blendDst: THREE.OneMinusSrcAlphaFactor,
      blendSrcAlpha: THREE.OneFactor, blendDstAlpha: THREE.OneMinusSrcAlphaFactor,
    });
    this.mesh = new THREE.Mesh(geo, this.mat);
    this.mesh.frustumCulled = false;
    this.mesh.visible = false;
    // Over the smoke she trails (trails.js), which starts where this ends.
    this.mesh.renderOrder = 9;
    scene.add(this.mesh);
    // The glow of it on her wing and fuselage: one light, on the nearest.
    this.light = new THREE.PointLight(0xff8a3a, 0, 45, 2);
    scene.add(this.light);
    this.near = Infinity;
    // Each fire's own seed, and how far it has burnt. Kept and added to, never
    // worked out as the clock times its pace: a minute into a battle the least
    // change of her speed then threw every gout somewhere else, every frame.
    this.fires = new Map();
    this.clock = 0;
    this.d = new THREE.Vector3();
  }

  begin(eye = null) { this.n = 0; this.near = Infinity; this.eye = eye; }

  /**
   * One fire, this frame: at `p` in the world, on an aeroplane going at `vel`
   * (the flame streams back off her along it). `size` is how big a fire for
   * how big an aeroplane, `heat` 0 to 1 how hard it is burning. Returns where
   * the flame's tip is, so the smoke can be made to start there.
   */
  burn(key, p, vel, size = 1, heat = 1, eye = null, out = null) {
    if (!Number.isFinite(p.x) || !Number.isFinite(p.y) || !Number.isFinite(p.z)) return null;
    const sp = Math.hypot(vel.x, vel.y, vel.z);
    // A fast aeroplane blows her fire out long and thin behind her; a slow
    // one's stands fatter and shorter.
    const d = sp > 1 ? this.d.set(-vel.x / sp, -vel.y / sp, -vel.z / sp)
      : this.d.set(0, 1, 0);
    const stretch = Math.max(0.7, Math.min(1.3, sp / 85));
    let fire = this.fires.get(key);
    if (!fire) { fire = { sd: Math.random() * 40, ran: Math.random(), at: this.clock }; this.fires.set(key, fire); }
    fire.ran += Math.min(0.1, this.clock - fire.at) * RATE * Math.sqrt(stretch / Math.max(0.5, size));
    fire.at = this.clock;
    const len = size * (6.5 + 4.5 * heat) * stretch;
    const wide = size * (1.2 + 0.6 * heat) / Math.sqrt(stretch);
    if (this.n < this.max) {
      const o = this.rows[this.n] || (this.rows[this.n] = {});
      this.n++;
      // Its root a little in front of the hole, so it comes out of her
      // rather than starting in the air behind it.
      o.x = p.x - d.x * 0.3 * size; o.y = p.y - d.y * 0.3 * size; o.z = p.z - d.z * 0.3 * size;
      o.dx = d.x; o.dy = d.y; o.dz = d.z; o.len = len; o.wide = wide; o.sd = fire.sd; o.heat = heat; o.ran = fire.ran;
      o.far = 0; o.flip = 0;
      if (eye) {
        const ex = eye.x - o.x, ey = eye.y - o.y, ez = eye.z - o.z;
        o.far = ex * ex + ey * ey + ez * ez;
        o.flip = ex * d.x + ey * d.y + ez * d.z > 0 ? 1 : 0;
      }
    }
    if (eye) {
      const e = Math.hypot(p.x - eye.x, p.y - eye.y, p.z - eye.z);
      if (e < this.near && e < 700) {
        this.near = e;
        this.light.position.copy(p).addScaledVector(d, len * 0.3);
        this.light.intensity = (30 + Math.random() * 25) * size * (0.6 + 0.4 * heat);
        this.light.distance = 25 * size + 15;
      }
    }
    return out ? out.copy(p).addScaledVector(d, len * 0.62) : null;
  }

  end(dt) {
    const u = this.uniforms;
    this.clock += dt;
    const n = this.n;
    this.geo.instanceCount = n;
    this.mesh.visible = n > 0 && film.ready;
    if (n) {
      litBy(this);
      if (film.meta) {
        u.uFilm.value.set(film.meta.grid, film.meta.frames, film.meta.em, film.meta.ep);
        u.uMove.value = film.meta.mv;
        u.uMeta.value = film.meta.frames;
      }
      // Furthest first, so one machine's smoke lies over the fire behind it.
      const rows = n > 1 ? this.rows.slice(0, n).sort((a, b) => b.far - a.far) : this.rows;
      for (let i = 0; i < n; i++) {
        const o = rows[i];
        this.iRoot.setXYZW(i, o.x, o.y, o.z, o.sd);
        this.iDir.setXYZW(i, o.dx, o.dy, o.dz, o.len);
        this.iData.setXYZW(i, o.wide, o.heat, o.ran, o.flip);
      }
      for (const a of [this.iRoot, this.iDir, this.iData]) sendUsed(a, n);
    }
    if (this.near === Infinity) this.light.intensity = 0;
    // Only the ones that are out are forgotten.
    if (this.fires.size > 200) for (const [k, f] of this.fires) if (this.clock - f.at > 2) this.fires.delete(k);
  }
}

// ---- the guns --------------------------------------------------------------

/** A flame, soft and hot in the middle: white through yellow to nothing. */
function flameTexture() {
  if (typeof document === 'undefined') return null;
  const c = document.createElement('canvas');
  c.width = 64; c.height = 64;
  const g = c.getContext('2d');
  const grad = g.createRadialGradient(32, 32, 0, 32, 32, 32);
  grad.addColorStop(0, 'rgba(255,255,240,1)');
  grad.addColorStop(0.25, 'rgba(255,226,140,0.95)');
  grad.addColorStop(0.55, 'rgba(255,150,50,0.55)');
  grad.addColorStop(1, 'rgba(255,90,20,0)');
  g.fillStyle = grad;
  g.fillRect(0, 0, 64, 64);
  const t = new THREE.CanvasTexture(c);
  t.colorSpace = THREE.SRGBColorSpace;
  return t;
}

/**
 * The flash itself: a star facing forward and two crossed blades of flame
 * along the bore, so it reads from the side and from behind as well as head
 * on. Built at unit size along +z, scaled per shot.
 */
function flashGeometry() {
  const parts = [];
  const disc = new THREE.PlaneGeometry(1, 1);
  disc.translate(0, 0, 0.15);
  parts.push(disc);
  for (const r of [0, Math.PI / 2]) {
    const blade = new THREE.PlaneGeometry(0.55, 2.2);
    blade.rotateX(Math.PI / 2);
    blade.translate(0, 0, 1.0);
    blade.rotateZ(r);
    parts.push(blade);
  }
  const pos = [], uv = [], idx = [];
  for (const g of parts) {
    const base = pos.length / 3;
    const p = g.attributes.position, u = g.attributes.uv;
    for (let i = 0; i < p.count; i++) { pos.push(p.getX(i), p.getY(i), p.getZ(i)); uv.push(u.getX(i), u.getY(i)); }
    for (let i = 0; i < g.index.count; i++) idx.push(base + g.index.getX(i));
  }
  const out = new THREE.BufferGeometry();
  out.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3));
  out.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2));
  out.setIndex(idx);
  return out;
}

export class GunFlashes {
  constructor(scene, max = 96) {
    this.max = max;
    this.n = 0;
    this.mesh = new THREE.InstancedMesh(flashGeometry(), new THREE.MeshBasicMaterial({
      map: flameTexture(), color: 0xffffff, transparent: true, depthWrite: false,
      blending: THREE.AdditiveBlending, side: THREE.DoubleSide, fog: false,
    }), max);
    this.mesh.instanceMatrix.setUsage(THREE.DynamicDrawUsage);
    this.mesh.frustumCulled = false;
    this.mesh.count = 0;
    this.mesh.visible = false;
    scene.add(this.mesh);
    // The light of it on her wings and cowling, flickering with it.
    this.light = new THREE.PointLight(0xffb45a, 0, 30, 2);
    scene.add(this.light);
    this.lit = 0;
    this.m = new THREE.Matrix4();
    this.t = new THREE.Matrix4();
    this.q = new THREE.Quaternion();
    this.s = new THREE.Vector3();
    this.v = new THREE.Vector3();
    this.smokeT = new Map();
  }

  begin() { this.n = 0; }

  /**
   * One aeroplane's guns going this frame: a flash at each muzzle, on her, and
   * a puff of smoke off each now and then, left in the air behind her.
   *
   * `m` is her world matrix, `muzzles` her guns in her own frame, `vel` how
   * she is moving, `cal` the calibre of each gun (or one for all), and `key`
   * which aeroplane, so her smoke is paced on its own clock.
   */
  fire(key, m, muzzles, vel, cal, fx, dt, light = true) {
    const p = this.v;
    let smoke = (this.smokeT.get(key) || 0) - dt;
    const puff = smoke <= 0;
    if (puff) smoke = 0.045;
    this.smokeT.set(key, smoke);
    // Down her bore, in the world.
    const bx = m.elements[8], by = m.elements[9], bz = m.elements[10];
    muzzles.forEach((mz, i) => {
      const c = Array.isArray(cal) ? (cal[i] ?? 12.7) : cal;
      const k = 0.5 + c / 28;
      if (this.n < this.max) {
        // A different flash every frame: they never look alike twice, which
        // is what makes a burst read as a burst rather than a lamp.
        const len = k * (0.45 + Math.random() * 0.75);
        const wide = k * (0.5 + Math.random() * 0.45);
        this.q.setFromAxisAngle(this.s.set(0, 0, 1), Math.random() * Math.PI);
        this.t.compose(p.fromArray(mz), this.q, this.s.set(wide, wide, len));
        this.m.multiplyMatrices(m, this.t);
        this.mesh.setMatrixAt(this.n++, this.m);
      }
      if (puff && fx) {
        p.fromArray(mz).applyMatrix4(m);
        // The gas leaves the muzzle at her own speed and stops in the air
        // almost at once, so it is left behind her as a thread off each gun.
        fx.spawn({
          x: p.x + bx * 0.6, y: p.y + by * 0.6, z: p.z + bz * 0.6,
          vx: vel.x * 0.35 + bx * 6, vy: vel.y * 0.35 + by * 6 + 0.4, vz: vel.z * 0.35 + bz * 6,
          size: 0.35 * k, grow: 2.6 * k, ttl: 0.9 + Math.random() * 0.5,
          color: 0xa29f96, opacity: 0.32, drag: 0.92, lift: 0.4,
        });
      }
    });
    if (light) {
      p.set(0, 0, 0);
      for (const mz of muzzles) { p.x += mz[0]; p.y += mz[1]; p.z += mz[2]; }
      p.multiplyScalar(1 / Math.max(1, muzzles.length)).applyMatrix4(m);
      this.light.position.copy(p);
      this.lit = 0.06;
      this.light.intensity = 40 + Math.random() * 60;
    }
  }

  end(dt) {
    this.mesh.count = this.n;
    this.mesh.visible = this.n > 0;
    if (this.n) sendUsed(this.mesh.instanceMatrix, this.n);
    this.lit -= dt;
    if (this.lit <= 0) this.light.intensity = 0;
  }
}
