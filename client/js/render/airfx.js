// What an aeroplane leaves in the air: her vapour trails, and the flash and
// the smoke of her guns.
//
// The trails are laid behind her wingtips -- only when she is pulled hard and
// the air over her tips is wrung out into cloud -- behind her engines when she
// is high enough for the exhaust to freeze into a contrail, and out of a holed
// tank. Each is a strip of points she has been through, widening and billowing
// as it ages, rebuilt each frame to face the camera, its vapour drawn by a
// shader. One draw call for every trail in the sky. A burning aeroplane's
// flame is drawn on her too (PlaneFires).
//
// The muzzle flash is hers, not the sky's. A flash put into the world where
// the gun was when it fired is left a dozen metres behind a fighter in the
// twentieth of a second it lasts; this one is drawn on her, at each muzzle, in
// her own frame, a different shape every frame the trigger is held. The
// smoke is the sky's: a grey thread off each gun that the slipstream takes and
// the aeroplane flies out of.
import * as THREE from '../../../vendor/three.module.js';

// ---- the trails ------------------------------------------------------------

/**
 * The kinds of trail, and how each one lives.
 *
 * `life` is how long a piece of it lasts, in seconds; `wide` what it is born
 * and dies at, in metres; `head` how long after she has passed through a
 * piece of air the trail is fully formed there -- vapour off a tip is there
 * at once, an engine's contrail is a length or so of clear air behind her
 * before the exhaust freezes, and fuel is there the moment it leaves the
 * hole; `sink` how fast it settles; `drift` how much the air it hangs in
 * stirs it; `puff` how far its edges billow out as it ages, 0 to 1; `body`
 * how dense it is; `rgb` its colour.
 */
const KIND = {
  // A tip's vapour is a wisp wrung out of the air for as long as the wing is
  // working hard, and it is gone again in a second or two.
  tip: {
    life: 1.8, wide: [0.3, 2.4], head: 0.02, sink: 0, drift: 0.15, puff: 0.35, body: 0.8,
    rgb: [0.97, 0.98, 1.0], max: 90,
  },
  // An engine's contrail: a tight bright line a length behind her, which
  // stays a line for a long way and only slowly swells into soft lumpy cloud.
  engine: {
    life: 22, wide: [1.1, 13], head: 0.22, sink: 0.12, drift: 0.25, puff: 1, body: 1,
    rgb: [1.0, 1.0, 1.0], max: 460, step: 5,
  },
  // Petrol out of a holed wing tank: a thin dense jet of white mist straight
  // out of the hole that fans out and evaporates in a few seconds.
  fuel: {
    life: 4.5, wide: [0.22, 6], head: 0, sink: 0.6, drift: 0.5, puff: 0.8, body: 0.85,
    rgb: [0.94, 0.95, 0.96], max: 200, step: 1.2,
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
    // Each trail has its own lumps: no two of them alike.
    this.seed = Math.random() * 61;
    this.dir = Math.random() * Math.PI * 2;
  }

  push(x, y, z, a, t) {
    const last = this.pts[this.pts.length - 1];
    // A new point every metre and a half or every fortieth of a second,
    // whichever comes first, so a fast aeroplane's trail is as smooth as a
    // slow one's; in between the newest point rides with her, so the trail
    // always reaches right back to whatever is laying it. An engine's trail
    // lives a long time and is laid coarser, so what is kept of it reaches
    // back as far as it lasts.
    const step = this.step || 1.5;
    if (last && this.pts.length > 1 && Math.hypot(x - last.x, y - last.y, z - last.z) < step
      && t - last.t < step / 60) {
      const prev = this.pts[this.pts.length - 2];
      last.d = prev.d + Math.hypot(x - prev.x, y - prev.y, z - prev.z);
      last.x = x; last.y = y; last.z = z; last.a = a; last.t = t;
      return;
    }
    const d = last ? last.d + Math.hypot(x - last.x, y - last.y, z - last.z) : 0;
    this.pts.push({ x, y, z, a, t, d });
    if (this.pts.length > this.max) this.pts.shift();
  }

  trim(t) {
    while (this.pts.length > 1 && t - this.pts[1].t > this.life) this.pts.shift();
    if (this.pts.length === 1 && t - this.pts[0].t > this.life) this.pts.length = 0;
  }
}

/*
 * The vapour itself is drawn by the shader, not out of a picture: a round
 * soft core, bright and dense in the middle and thinning to its edges, whose
 * edges are eaten into by billows of noise that grow as it ages. Young, it is
 * a clean white line; old, a broad soft lumpy road of cloud, darker on the
 * side away from the sun. Nothing repeats, because nothing is tiled.
 */
const TRAIL_HEAD = /* glsl */`
attribute vec4 aux;
varying vec4 vAux;
`;
const TRAIL_FRAG_HEAD = /* glsl */`
varying vec4 vAux;
float trHash(vec2 p) { return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453); }
float trNoise(vec2 p) {
  vec2 i = floor(p), f = fract(p);
  f = f * f * (3.0 - 2.0 * f);
  return mix(mix(trHash(i), trHash(i + vec2(1.0, 0.0)), f.x),
    mix(trHash(i + vec2(0.0, 1.0)), trHash(i + vec2(1.0, 1.0)), f.x), f.y);
}
float trFbm(vec2 p) {
  float s = 0.0, a = 0.5;
  for (int i = 0; i < 4; i++) { s += a * trNoise(p); p = p * 2.07 + vec2(3.1, 7.7); a *= 0.5; }
  return s / 0.9375;
}
`;
const TRAIL_FRAG = /* glsl */`
{
  // aux: x across the trail -1..1, y along it in widths, z its age 0..1,
  // w how much it billows.
  float acr = vAux.x;
  float life = vAux.z;
  float puff = vAux.w * smoothstep(0.0, 0.35, life);
  // Billows: big ones along it, finer ones over them, turning over slowly.
  vec2 q = vec2(vAux.y * 0.55, acr * 0.6 + life * 1.7);
  float n = trFbm(q);
  float fine = trFbm(q * 3.3 + vec2(5.2, 1.3));
  // Its edge, eaten in by the billows -- hardly at all while it is young.
  float rim = 1.0 - puff * (0.5 - 0.45 * n) - 0.1 * puff * (1.0 - fine);
  float a = abs(acr + (fine - 0.5) * 0.3 * puff);
  float core = 1.0 - smoothstep(rim * (0.35 - 0.2 * puff), rim, a);
  // Round, not flat: thickest through the middle.
  core *= sqrt(max(0.0, 1.0 - a * a * 0.85));
  // And lumpy through: denser in some places than others, more so with age.
  core *= mix(1.0, 0.45 + 0.75 * n * (0.7 + 0.5 * fine), puff);
  diffuseColor.a *= clamp(core, 0.0, 1.0);
  // Lit from one side: the billows' shadowed side a touch grey.
  diffuseColor.rgb *= 1.0 - (0.06 + 0.14 * puff) * smoothstep(-0.4, 1.0, acr) * (1.2 - fine);
}
`;

export class Contrails {
  constructor(scene, maxQuads = 16000) {
    this.trails = new Map();
    this.max = maxQuads;
    this.time = 0;
    const pos = new Float32Array(maxQuads * 4 * 3);
    const col = new Float32Array(maxQuads * 4 * 4);
    const aux = new Float32Array(maxQuads * 4 * 4);
    const idx = new Uint32Array(maxQuads * 6);
    for (let q = 0; q < maxQuads; q++) {
      const v = q * 4;
      idx.set([v, v + 1, v + 2, v + 2, v + 1, v + 3], q * 6);
    }
    this.geo = new THREE.BufferGeometry();
    this.pos = new THREE.BufferAttribute(pos, 3).setUsage(THREE.DynamicDrawUsage);
    this.col = new THREE.BufferAttribute(col, 4).setUsage(THREE.DynamicDrawUsage);
    this.aux = new THREE.BufferAttribute(aux, 4).setUsage(THREE.DynamicDrawUsage);
    this.geo.setAttribute('position', this.pos);
    this.geo.setAttribute('color', this.col);
    this.geo.setAttribute('aux', this.aux);
    this.geo.setIndex(new THREE.BufferAttribute(idx, 1));
    this.geo.setDrawRange(0, 0);
    const mat = new THREE.MeshBasicMaterial({
      vertexColors: true, transparent: true, depthWrite: false,
      side: THREE.DoubleSide, fog: true,
    });
    mat.onBeforeCompile = (sh) => {
      sh.vertexShader = TRAIL_HEAD + sh.vertexShader.replace('#include <begin_vertex>',
        '#include <begin_vertex>\n  vAux = aux;');
      sh.fragmentShader = TRAIL_FRAG_HEAD + sh.fragmentShader.replace('#include <map_fragment>',
        '#include <map_fragment>\n' + TRAIL_FRAG);
    };
    mat.customProgramCacheKey = () => 'vapour-trail-2';
    this.mesh = new THREE.Mesh(this.geo, mat);
    this.mesh.frustumCulled = false;
    this.mesh.renderOrder = 2;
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
    // The tips: nothing at all in ordinary flight -- a white line ruled
    // behind every wingtip of every aeroplane in the sky is not what anybody
    // ever saw. It comes when she is hauled round hard and fast (low pressure
    // over the tip is what condenses the vapour, and it goes as the lift she
    // is making) and goes when she eases off.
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
    // And the engine's own, once she is up where the air is cold enough: a
    // proper contrail, thin at first and spreading into a broad white road.
    // Tuned to the heights this battle is fought at rather than to the eight
    // thousand metres a real contrail wants: a strike down at a few hundred
    // metres leaves no road behind it, and the heavies up at their bombing
    // height and anything that climbs above them do.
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

  /** Age them and rebuild the ribbons to face `camera`. */
  update(dt, camera) {
    this.time += dt;
    const t = this.time;
    const pos = this.pos.array;
    const col = this.col.array;
    const aux = this.aux.array;
    const eye = camera.position;
    let q = 0;
    const side = new THREE.Vector3();
    const dir = new THREE.Vector3();
    const view = new THREE.Vector3();
    // Where each point is now, and how wide: worked out once a point, not
    // once for each of the two quads that share it.
    const P = this.scratch || (this.scratch = []);
    for (const [id, tr] of this.trails) {
      tr.trim(t);
      if (!tr.pts.length && t - tr.seen > 1) { this.trails.delete(id); continue; }
      const pts = tr.pts;
      const n = pts.length;
      if (n < 2) continue;
      const [r, g, b] = tr.rgb;
      // A typical width for this trail, so its billows are the size of it.
      const scale = (tr.wide[0] + tr.wide[1]) * 0.25;
      for (let i = 0; i < n; i++) {
        const p = pts[i];
        const age = Math.max(0, t - p.t);
        const life = Math.min(1, age / tr.life);
        // It spreads quickly at first and then slowly, the way a plume of
        // vapour mixes into the air round it.
        const w = (tr.wide[0] + (tr.wide[1] - tr.wide[0]) * Math.sqrt(life)) * 0.5;
        // And settles as it goes, and is carried off by the wind -- all of it
        // together, so it stays a straight line in the sky rather than
        // snaking, with no more than a slow sway from the air it is in.
        const sway = tr.drift * Math.sqrt(age);
        const sw = Math.sin(p.d / (scale * 9) + tr.seed) * sway;
        const o = P[i] || (P[i] = {});
        o.x = p.x + WIND.x * age * 0.5 + Math.cos(tr.dir) * sw;
        o.y = p.y - tr.sink * age;
        o.z = p.z + WIND.z * age * 0.5 + Math.sin(tr.dir) * sw;
        o.w = w;
        o.life = life;
        // Forming behind her rather than painted on at her tail, and fading
        // to nothing at its far end rather than cut off.
        const form = tr.head > 0 ? Math.min(1, age / tr.head) : 1;
        const fade = 1 - smooth(0.55, 1, life);
        // A trail gets thinner as it gets wider: the same vapour, spread.
        const thin = Math.min(1, Math.sqrt(tr.wide[0] / (w * 2)) * 1.6);
        o.a = Math.min(1, p.a * tr.body * form * form * fade * (0.45 + 0.55 * thin));
        // The newest end comes up out of nothing over the first metres, and
        // the oldest goes out.
        if (i === 0) o.a = 0;
        o.s = 1 - 0.07 * life;
        // Wrapped, so a long flight does not run the noise out of precision.
        o.u = (p.d / scale) % 1024 + tr.seed;
      }
      for (let i = 0; i < n - 1 && q < this.max; i++) {
        const a = P[i], c = P[i + 1];
        if (Math.hypot(c.x - a.x, c.y - a.y, c.z - a.z) > 60) continue;
        if (a.a <= 0.002 && c.a <= 0.002) continue;
        dir.set(c.x - a.x, c.y - a.y, c.z - a.z);
        view.set((a.x + c.x) * 0.5 - eye.x, (a.y + c.y) * 0.5 - eye.y, (a.z + c.z) * 0.5 - eye.z);
        side.crossVectors(dir, view);
        const sl = side.length();
        if (sl < 1e-6) continue;
        side.multiplyScalar(1 / sl);
        // Seen end-on a flat ribbon goes to a line; widened a little as it
        // turns towards the eye, it stays a round trail instead.
        const end = Math.abs(dir.dot(view)) / Math.max(1e-6, dir.length() * view.length());
        const grow = 1 + end * end * 0.8;
        const v = q * 4;
        const put = (k, p, s) => {
          const w = p.w * grow;
          pos[(v + k) * 3] = p.x + side.x * w * s;
          pos[(v + k) * 3 + 1] = p.y + side.y * w * s;
          pos[(v + k) * 3 + 2] = p.z + side.z * w * s;
          col[(v + k) * 4] = r * p.s;
          col[(v + k) * 4 + 1] = g * p.s;
          col[(v + k) * 4 + 2] = b * p.s;
          col[(v + k) * 4 + 3] = p.a;
          aux[(v + k) * 4] = s;
          aux[(v + k) * 4 + 1] = p.u;
          aux[(v + k) * 4 + 2] = p.life;
          aux[(v + k) * 4 + 3] = tr.puff;
        };
        put(0, a, -1);
        put(1, a, 1);
        put(2, c, -1);
        put(3, c, 1);
        q++;
      }
    }
    this.geo.setDrawRange(0, q * 6);
    this.mesh.visible = q > 0;
    if (q) {
      this.pos.needsUpdate = true;
      this.col.needsUpdate = true;
      this.aux.needsUpdate = true;
    }
  }
}

function smooth(a, b, x) {
  const k = Math.max(0, Math.min(1, (x - a) / (b - a)));
  return k * k * (3 - 2 * k);
}

// ---- fire on an aeroplane ----------------------------------------------------

/*
 * A burning aeroplane's fire is on her: a tongue of flame out of the place she
 * was hit -- her holed wing tank, her engine -- streaming back along the way
 * she is flying, flickering and never the same shape twice. It is drawn in the
 * world where she is this frame, so it goes with her; the smoke it makes is
 * the sky's, and is left behind her as a trail (Effects.smokeRun).
 */
const FLAME_VERT = /* glsl */`
attribute float seed;
attribute float heat;
varying vec2 vUv;
varying float vSeed;
varying float vHeat;
void main() {
  vUv = uv;
  vSeed = seed;
  vHeat = heat;
  gl_Position = projectionMatrix * modelViewMatrix * instanceMatrix * vec4(position, 1.0);
}
`;
const FLAME_FRAG = /* glsl */`
uniform float uTime;
varying vec2 vUv;
varying float vSeed;
varying float vHeat;
float flHash(vec2 p) { return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453); }
float flNoise(vec2 p) {
  vec2 i = floor(p), f = fract(p);
  f = f * f * (3.0 - 2.0 * f);
  return mix(mix(flHash(i), flHash(i + vec2(1.0, 0.0)), f.x),
    mix(flHash(i + vec2(0.0, 1.0)), flHash(i + vec2(1.0, 1.0)), f.x), f.y);
}
float flFbm(vec2 p) {
  float s = 0.0, a = 0.5;
  for (int i = 0; i < 4; i++) { s += a * flNoise(p); p = p * 2.03 + vec2(1.7, 9.2); a *= 0.5; }
  return s / 0.9375;
}
void main() {
  // y runs from the root of the flame (0) to its tip (1); x across it.
  float along = vUv.y;
  float acr = vUv.x * 2.0 - 1.0;
  // Torn by the slipstream: the noise rushes back along it.
  float n = flFbm(vec2(acr * 2.2 + vSeed, along * 3.5 - uTime * 11.0 + vSeed * 7.0));
  float m = flFbm(vec2(acr * 5.0 - vSeed, along * 7.0 - uTime * 17.0));
  // Fat at the root, drawn out to ragged licks at the tip.
  float wide = mix(0.95, 0.12, pow(along, 0.8)) * (0.7 + 0.6 * n);
  float body = 1.0 - smoothstep(wide * 0.35, wide, abs(acr + (m - 0.5) * 0.35 * along));
  float tip = 1.0 - smoothstep(0.25 + 0.55 * n, 0.95, along);
  float root = smoothstep(0.0, 0.07, along);
  float k = body * tip * root;
  if (k < 0.004) discard;
  // White-yellow in the heart of it, orange, then a dull red where it goes
  // into smoke.
  float hot = clamp(1.25 - along * 1.5 - abs(acr) * 0.9 + (n - 0.5) * 0.6, 0.0, 1.0);
  vec3 c = mix(vec3(0.55, 0.08, 0.01), vec3(1.0, 0.42, 0.06), smoothstep(0.0, 0.45, hot));
  c = mix(c, vec3(1.0, 0.82, 0.42), smoothstep(0.45, 0.8, hot));
  c = mix(c, vec3(1.0, 0.97, 0.85), smoothstep(0.82, 1.0, hot));
  gl_FragColor = vec4(c * (0.9 + 0.5 * vHeat), k * (0.75 + 0.25 * vHeat));
}
`;

/** Three blades crossed along +z, from 0 to 1: a flame seen from anywhere. */
function tongueGeometry() {
  const pos = [], uv = [], idx = [];
  const SEG = 6;
  for (let b = 0; b < 3; b++) {
    const ang = (b / 3) * Math.PI;
    const cx = Math.cos(ang), cy = Math.sin(ang);
    const base = pos.length / 3;
    for (let j = 0; j <= SEG; j++) {
      const z = j / SEG;
      for (const s of [-0.5, 0.5]) {
        pos.push(cx * s, cy * s, z);
        uv.push(s + 0.5, z);
      }
    }
    for (let j = 0; j < SEG; j++) {
      const v = base + j * 2;
      idx.push(v, v + 1, v + 2, v + 2, v + 1, v + 3);
    }
  }
  const g = new THREE.BufferGeometry();
  g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3));
  g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2));
  g.setIndex(idx);
  return g;
}

export class PlaneFires {
  constructor(scene, max = 96) {
    this.max = max;
    this.n = 0;
    const geo = tongueGeometry();
    this.seed = new THREE.InstancedBufferAttribute(new Float32Array(max), 1).setUsage(THREE.DynamicDrawUsage);
    this.heat = new THREE.InstancedBufferAttribute(new Float32Array(max), 1).setUsage(THREE.DynamicDrawUsage);
    geo.setAttribute('seed', this.seed);
    geo.setAttribute('heat', this.heat);
    this.uniforms = { uTime: { value: 0 } };
    this.mesh = new THREE.InstancedMesh(geo, new THREE.ShaderMaterial({
      uniforms: this.uniforms, vertexShader: FLAME_VERT, fragmentShader: FLAME_FRAG,
      transparent: true, depthWrite: false, blending: THREE.AdditiveBlending,
      side: THREE.DoubleSide,
    }), max);
    this.mesh.instanceMatrix.setUsage(THREE.DynamicDrawUsage);
    this.mesh.frustumCulled = false;
    this.mesh.count = 0;
    this.mesh.visible = false;
    this.mesh.renderOrder = 3;
    scene.add(this.mesh);
    // The glow of it on her wing and fuselage: one light, on the nearest.
    this.light = new THREE.PointLight(0xff8a3a, 0, 45, 2);
    scene.add(this.light);
    this.near = Infinity;
    this.seeds = new Map();
    this.m = new THREE.Matrix4();
    this.q = new THREE.Quaternion();
    this.r = new THREE.Quaternion();
    this.s = new THREE.Vector3();
    this.d = new THREE.Vector3();
    this.p = new THREE.Vector3();
  }

  begin() { this.n = 0; this.near = Infinity; }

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
    const stretch = Math.max(0.6, Math.min(1.6, sp / 70));
    let sd = this.seeds.get(key);
    if (sd === undefined) { sd = Math.random() * 40; this.seeds.set(key, sd); }
    const len = size * (4.5 + 2.5 * heat) * stretch * (0.85 + Math.random() * 0.3);
    const wide = size * (1.1 + 0.7 * heat) / Math.sqrt(stretch) * (0.9 + Math.random() * 0.2);
    if (this.n < this.max) {
      this.q.setFromUnitVectors(this.s.set(0, 0, 1), d);
      this.r.setFromAxisAngle(this.s.set(0, 0, 1), Math.random() * Math.PI);
      this.q.multiply(this.r);
      // Its root a little in front of the hole, so it comes out of her
      // rather than starting in the air behind it.
      this.p.copy(p).addScaledVector(d, -0.3 * size);
      this.m.compose(this.p, this.q, this.s.set(wide, wide, len));
      this.mesh.setMatrixAt(this.n, this.m);
      this.seed.array[this.n] = sd;
      this.heat.array[this.n] = heat;
      this.n++;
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
    return out ? out.copy(p).addScaledVector(d, len * 0.55) : null;
  }

  end(dt) {
    this.uniforms.uTime.value = (this.uniforms.uTime.value + dt) % 1000;
    this.mesh.count = this.n;
    this.mesh.visible = this.n > 0;
    if (this.n) {
      this.mesh.instanceMatrix.needsUpdate = true;
      this.seed.needsUpdate = true;
      this.heat.needsUpdate = true;
    }
    if (this.near === Infinity) this.light.intensity = 0;
    if (this.seeds.size > 400) this.seeds.clear();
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
    if (this.n) this.mesh.instanceMatrix.needsUpdate = true;
    this.lit -= dt;
    if (this.lit <= 0) this.light.intensity = 0;
  }
}
