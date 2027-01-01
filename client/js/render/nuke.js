// An atomic burst, as it is seen.
//
// Three things make it up, and this file keeps them together and in time:
//
//   the cloud   the fireball and the mushroom on land, Baker's dome, column
//               and base surge on the sea: a volume, drawn in nukevolume.js
//   the shock   a dome of squeezed air racing out at many times the speed of
//               sound, seen by how it bends what is behind it (renderShock)
//   the light   one of the scene's own lights, lent for the flash and the
//               fire; the sea takes it too (uNukeAt in ocean.js)
//
// The slick the shock drives over the water is drawn by the sea itself
// (burstMarks in ocean.js), and the wave after it is the sea (burstSwell).
//
// Everything is made once for the battle and compiled before the bomb goes
// (see warm): nothing about a burst compiles a shader or brings a light into
// the scene in the frame it goes off.
import * as THREE from '../../../vendor/three.module.js';
import { NUKE, nukeFront } from '../../../shared/nuke.js';
import { NukeVolumes, MUSHROOM_LIFE, gradeFor, shapeOf } from './nukevolume.js';

// ---------------------------------------------------------------- textures

/**
 * A tileable noise, four channels of it: the billows' lumps, the bend of
 * their surface, and the boil in the fireball. Made once, in numbers, so it
 * needs no canvas.
 */
let NOISE = null;
function noiseTexture() {
  if (NOISE) return NOISE;
  const N = 128;
  const data = new Uint8Array(N * N * 4);
  const lattice = (seed, P) => {
    const g = new Float32Array(P * P);
    let s = seed;
    for (let i = 0; i < g.length; i++) {
      s = (s * 1664525 + 1013904223) >>> 0;
      g[i] = s / 4294967296;
    }
    return g;
  };
  const fbm = (seed) => {
    const out = new Float32Array(N * N);
    let amp = 0.5, total = 0;
    for (let o = 0; o < 5; o++) {
      const P = 4 << o;
      const g = lattice(seed + o * 7919, P);
      for (let y = 0; y < N; y++) {
        for (let x = 0; x < N; x++) {
          const fx = (x / N) * P, fy = (y / N) * P;
          const ix = Math.floor(fx), iy = Math.floor(fy);
          let ux = fx - ix, uy = fy - iy;
          ux = ux * ux * (3 - 2 * ux); uy = uy * uy * (3 - 2 * uy);
          const a = g[(iy % P) * P + (ix % P)], b = g[(iy % P) * P + ((ix + 1) % P)];
          const c = g[((iy + 1) % P) * P + (ix % P)], d = g[((iy + 1) % P) * P + ((ix + 1) % P)];
          out[y * N + x] += amp * ((a * (1 - ux) + b * ux) * (1 - uy) + (c * (1 - ux) + d * ux) * uy);
        }
      }
      total += amp;
      amp *= 0.5;
    }
    for (let i = 0; i < out.length; i++) out[i] /= total;
    return out;
  };
  const ch = [fbm(11), fbm(23), fbm(37), fbm(53)];
  for (let i = 0; i < N * N; i++) {
    for (let c = 0; c < 4; c++) {
      // Stretched out of the middle, where the sum of octaves crowds.
      const v = Math.min(1, Math.max(0, (ch[c][i] - 0.5) * 1.9 + 0.5));
      data[i * 4 + c] = Math.round(v * 255);
    }
  }
  NOISE = new THREE.DataTexture(data, N, N, THREE.RGBAFormat);
  NOISE.wrapS = NOISE.wrapT = THREE.RepeatWrapping;
  NOISE.magFilter = THREE.LinearFilter;
  NOISE.minFilter = THREE.LinearMipmapLinearFilter;
  NOISE.generateMipmaps = true;
  NOISE.needsUpdate = true;
  return NOISE;
}

// ------------------------------------------------------------------ shapes

let SHAPES = null;
function shapes() {
  if (SHAPES) return SHAPES;
  SHAPES = {
    // The shock: a dome over the burst, a little past the horizontal so its
    // foot is under the water and the ground.
    shell: new THREE.SphereGeometry(1, 64, 28, 0, Math.PI * 2, 0, Math.PI * 0.56),
  };
  for (const g of Object.values(SHAPES)) g.userData.shared = true;
  return SHAPES;
}

// ----------------------------------------------------------------- shaders

const SHOCK_VERT = /* glsl */`
varying vec3 vN;
varying vec3 vV;
varying vec3 vP;
void main() {
  vec4 mv = modelViewMatrix * vec4(position, 1.0);
  vN = normalize(normalMatrix * normal);
  vV = -mv.xyz;
  vP = position;
  gl_Position = projectionMatrix * mv;
}
`;

const SHOCK_FRAG = /* glsl */`
uniform sampler2D uScreen;
uniform sampler2D uNoise;
uniform vec2 uRes;
uniform float uBend;     // how hard it bends the light, at its strongest
uniform float uSkin;     // the condensation flashing on it
uniform float uTime;
varying vec3 vN;
varying vec3 vV;
varying vec3 vP;
void main() {
  vec3 n = normalize(vN);
  float face = abs(dot(n, normalize(vV)));
  // A thin shell of dense air bends the light most where the eye looks
  // through the most of it, which is along its rim.
  float rim = 1.0 - face;
  float band = pow(rim, 6.0);
  // Past the first seconds there is no skin, and where it does not bend the
  // light either there is nothing to draw: said before the noise is read,
  // since from inside the shock this is the whole screen.
  if (band < 0.003 && uSkin < 0.01) discard;
  // The skin of condensation that flashes on it in the first instants:
  // ragged, thickest low down and at its rim, never a clean bubble.
  float h = clamp(vP.y, 0.0, 1.0);
  float ns = texture2D(uNoise, vec2(atan(vP.z, vP.x) * 0.9, h * 1.3) + uTime * 0.01).r * 0.65
           + texture2D(uNoise, vP.xz * 1.7 + 0.3).g * 0.35;
  float skin = uSkin * smoothstep(0.42, 0.75, ns) * (0.25 + 0.75 * rim * rim) * (1.0 - 0.6 * h);
  if (band < 0.003 && skin < 0.01) discard;
  vec2 uv = gl_FragCoord.xy / uRes;
  vec2 dir = length(n.xy) > 1e-4 ? normalize(n.xy) : vec2(0.0);
  vec2 off = dir * band * uBend;
  // Split a little by colour, as a lens of air does.
  float r = texture2D(uScreen, uv + off * 1.08).r;
  float g = texture2D(uScreen, uv + off).g;
  float b = texture2D(uScreen, uv + off * 0.92).b;
  vec3 col = vec3(r, g, b);
  // Squeezed, it is a shade brighter along its edge and darker just inside.
  col *= 1.0 + uBend * (9.0 * pow(rim, 18.0) - 5.0 * band * (1.0 - band));
  col = mix(col, vec3(0.93, 0.95, 0.98), clamp(skin, 0.0, 0.85));
  gl_FragColor = vec4(col, clamp(max(band * 3.0 * step(0.001, uBend), skin), 0.0, 1.0));
}
`;

// ------------------------------------------------------------------ helpers

const smooth = (e0, e1, x) => {
  const t = Math.min(1, Math.max(0, (x - e0) / (e1 - e0)));
  return t * t * (3 - 2 * t);
};

/**
 * Bursts kept made up and compiled for the next one: a burst takes its parts
 * from here and gives them back, so nothing is allocated, uploaded or
 * compiled in the frame a bomb goes off -- and twenty warheads off a B-52 are
 * not twenty sets of buffers.
 */
const POOL = 6;

/**
 * The most bursts drawn at once. Past this the oldest is let go: a sky with
 * seven mushrooms in it does not look any different from one with six, and
 * costs a great deal more.
 */
const MAX_LIVE = 6;

/** How long a burst is counted as still going off (see Nukes.busy), seconds. */
const BUSY_FOR = 25;


// -------------------------------------------------------------------- bursts

export class Nukes {
  /**
   * `lights` lends the flash a light (see Effects.holdLight). A burst used to
   * bring a point light of its own into the scene, and a light added to a
   * scene -- or taken out of it again -- changes every lit shader in it: the
   * whole fleet, every material of every ship, was recompiled the instant the
   * bomb went off and again when the light went, which was a freeze of
   * seconds at exactly the moment worth watching. The scene's own flash
   * lights are always there, so borrowing one costs nothing to compile.
   */
  constructor(scene, lights = null, { particles = 1 } = {}) {
    this.scene = scene;
    // What draws the clouds, as finely as the graphics preset allows.
    this.volumes = new NukeVolumes(gradeFor(particles));
    this.lights = lights;
    this.live = [];
    this.kept = null;
    this.flash = 0;
    this.jolt = 0;
    // The shock pass: its own little scene, drawn over the battle's with a
    // copy of what the battle's looked like (see renderShock).
    this.shockScene = null;
    this.screen = null;
    // Parts made up and waiting for a burst (see POOL).
    this.pool = [];
  }

  /**
   * Every shader a burst is drawn with, compiled ahead of it under the
   * battle's own lights and fog, while nothing is happening -- not in the
   * frame the bomb goes off. The materials are kept for the battle, because
   * a program no material holds is thrown away.
   */
  warm(renderer, camera) {
    if (!renderer) return;
    this.renderer = renderer;
    this.warmCamera = camera;
    if (!this.kept) {
      this.volumes.build(renderer);
      const parts = this.parts();
      this.kept = parts;
      // And the first burst's parts are these: made, uploaded and compiled.
      this.pool.push(parts);
      // The copy of the frame the shock is drawn over, at the size it will be.
      try { this.screenFor(renderer); } catch { /* made when it is first wanted */ }
    }
    this.volumes.compile(renderer);
    this.compileKept();
  }

  /**
   * The kept parts compiled again under the lights the battle has now.
   *
   * How many lights a scene has is part of every shader in it, the burst's
   * own included, and the battle goes on adding them after these were first
   * compiled -- Monster One's two, put in the moment after -- so what was
   * compiled ahead of time was the wrong program, and the cloud was
   * built again in the frame the bomb went off: the longest stall
   * of the burst, right at the start of it, wherever the eye was. They are
   * compiled again whenever the lights have changed (see update), while
   * nothing is going off.
   */
  compileKept() {
    const parts = this.kept, renderer = this.renderer, camera = this.warmCamera;
    // In the sky now: drawn, and so compiled as it stands.
    if (!parts || !renderer || !camera || !this.pool.includes(parts)) return;
    this.warmedFor = this.lightsNow();
    const scene = new THREE.Scene();
    const { lay, glow } = parts.vol;
    lay.visible = glow.visible = true;
    scene.add(lay, glow);
    // The shock is drawn in a pass of its own, with no lights and no fog,
    // and a program is compiled for the scene it is drawn in.
    const pass = new THREE.Scene();
    pass.add(parts.shock);
    try {
      for (const [sc, under] of [[scene, this.scene], [pass, pass]]) {
        const done = renderer.compileAsync ? renderer.compileAsync(sc, camera, under)
          : renderer.compile(sc, camera, under);
        done?.catch?.(() => {});
      }
    } catch { /* compiled the first time one is drawn instead */ }
    lay.visible = glow.visible = false;
  }

  /** The lights the battle's shaders are compiled for, as a key: how many of each kind are showing. */
  lightsNow() {
    let dir = 0, point = 0, spot = 0, hemi = 0, area = 0, shadow = 0;
    this.scene.traverseVisible((o) => {
      if (!o.isLight) return;
      if (o.isDirectionalLight) dir++;
      else if (o.isPointLight) point++;
      else if (o.isSpotLight) spot++;
      else if (o.isHemisphereLight) hemi++;
      else if (o.isRectAreaLight) area++;
      if (o.castShadow) shadow++;
    });
    return `${dir},${point},${spot},${hemi},${area},${shadow}`;
  }

  /** The copy of the picture the shock bends, the size of the drawing buffer. */
  screenFor(renderer) {
    const size = renderer.getDrawingBufferSize(TMP2);
    const w = Math.floor(size.x), h = Math.floor(size.y);
    if (!(w > 0 && h > 0)) return null;
    if (!this.screen || this.screen.image.width !== w || this.screen.image.height !== h) {
      this.screen?.dispose();
      this.screen = new THREE.FramebufferTexture(w, h);
      this.screen.minFilter = this.screen.magFilter = THREE.LinearFilter;
    }
    return this.screen;
  }

  /** What one burst is drawn with, unlit and unplaced. */
  parts() {
    const S = shapes();
    const noise = noiseTexture();
    // The shock: drawn in a pass of its own, over a copy of the picture.
    const shock = new THREE.Mesh(S.shell, new THREE.ShaderMaterial({
      uniforms: {
        uScreen: { value: null }, uNoise: { value: noise }, uRes: { value: new THREE.Vector2(1, 1) },
        uBend: { value: 0 }, uSkin: { value: 0 }, uTime: { value: 0 },
      },
      vertexShader: SHOCK_VERT,
      fragmentShader: SHOCK_FRAG,
      transparent: true,
      depthWrite: false,
      side: THREE.DoubleSide,
      toneMapped: false,
    }));
    shock.frustumCulled = false;
    shock.visible = false;
    return { shock, vol: this.volumes.part() };
  }

  /**
   * A burst at (x, y, z). `land` when it went off on the ground rather than
   * the sea: a fireball and a mushroom then, rather than a column of water.
   * `t0` is when, on the clock `update` is handed -- the battle's, which is
   * the one the sea runs on -- so the burst and its wave keep time together.
   */
  add(x, y, z, land = false, t0 = null, k = 1) {
    // Too many in the sky at once: the oldest goes.
    while (this.live.length >= MAX_LIVE) this.drop(this.live.shift());
    const p = this.pool.pop() || this.parts();
    p.vol.seen = 0;
    // Where its layers are sorted among whatever else can be seen through.
    p.vol.lay.position.set(x, 0, z);
    p.vol.glow.position.set(x, 0, z);
    this.scene.add(p.vol.lay, p.vol.glow);
    // The shock is not in the battle's scene but in its own pass.
    const ss = this.shockScene || (this.shockScene = new THREE.Scene());
    p.shock.position.set(x, Math.max(0, y), z);
    p.shock.visible = false;
    ss.add(p.shock);
    // What the flash lights: everything on the sea, from the burst. One of
    // the scene's own lights, lent for as long as the flash is worth drawing.
    const lamp = this.lights?.holdLight?.() || null;
    if (lamp) {
      lamp.color.setHex(0xfff0d0);
      lamp.intensity = 0;
      lamp.distance = 0;
      // The cloud is its own glow: a halo about its lamp stood in front of it like a sun.
      lamp.userData.bare = true;
      lamp.position.set(x, 300, z);
    }
    this.live.push({ ...p, lamp, x, z, y: Math.max(0, y), t: 0, t0, land, front: 0, k: k > 0 ? k : 1 });
    this.flash = Math.max(this.flash, Math.min(1, 0.45 + 0.55 * k));
  }

  /** Give the flash's light back to the scene. */
  dropLamp(n) {
    if (!n.lamp) return;
    this.lights?.releaseLight?.(n.lamp);
    n.lamp = null;
  }

  /** Take one burst out of the picture and give back what it held. */
  drop(n) {
    this.scene.remove(n.vol.lay, n.vol.glow);
    this.volumes.rest(n.vol);
    this.shockScene?.remove(n.shock);
    this.dropLamp(n);
    const p = { shock: n.shock, vol: n.vol };
    // Kept for the next burst, made up as it is (see POOL).
    if (this.pool.length < POOL) { this.pool.push(p); return; }
    this.disposeParts(p);
  }

  disposeParts(p) {
    p.shock.material.dispose();
    this.volumes.disposePart(p.vol);
  }

  /** The battle is over: give back the kept shaders and anything still burning. */
  dispose() {
    for (const n of this.live) this.drop(n);
    this.live.length = 0;
    for (const p of this.pool) this.disposeParts(p);
    this.pool.length = 0;
    this.kept = null;
    this.volumes.dispose();
    this.screen?.dispose();
    this.screen = null;
  }

  /**
   * Whether a burst is still in its first violent seconds -- the flash, the
   * shock going out, ships being taken apart -- rather than only a cloud
   * hanging in the sky.
   */
  get busy() {
    for (const n of this.live) if (n.t < BUSY_FOR) return true;
    return false;
  }

  /** How bright the whole sky is, 0..1, for whatever is drawing a white-out over the screen. */
  get whiteOut() { return this.flash || 0; }

  /** How hard the shock has just struck the eye, once: 0..1, taken and cleared. */
  takeJolt() {
    const j = this.jolt;
    this.jolt = 0;
    return j;
  }

  /** The sun and the sky, as the scene has them now, for lighting the cloud. */
  light() {
    const L = this.lit || (this.lit = {
      dir: new THREE.Vector3(0.3, 0.8, 0.4).normalize(), sun: new THREE.Color(1, 1, 1),
      sky: new THREE.Color(0.6, 0.65, 0.7), ground: new THREE.Color(0.15, 0.18, 0.2), found: false,
    });
    if (!L.found) {
      for (const o of this.scene.children) {
        if (o.isDirectionalLight && !L.sunLight) L.sunLight = o;
        if (o.isHemisphereLight && !L.hemi) L.hemi = o;
      }
      L.found = true;
    }
    if (L.sunLight) {
      L.dir.copy(L.sunLight.position).sub(L.sunLight.target.position).normalize();
      L.sun.copy(L.sunLight.color).multiplyScalar(L.sunLight.intensity * (L.sunLight.userData.film || 1));
    }
    if (L.hemi) {
      const k = L.hemi.intensity * (L.hemi.userData.film || 1);
      L.sky.copy(L.hemi.color).multiplyScalar(k);
      L.ground.copy(L.hemi.groundColor).multiplyScalar(k);
    }
    return L;
  }

  update(dt, camera = null, clock = null) {
    this.flash = Math.max(0, (this.flash || 0) - dt * 0.9);
    if (!this.live.length) {
      // Every couple of seconds, while the sky is clear: have the lights
      // changed since the burst was compiled for them?
      this.lightCheck = (this.lightCheck || 0) + dt;
      if (this.lightCheck > 2 && this.kept) {
        this.lightCheck = 0;
        if (this.lightsNow() !== this.warmedFor) this.compileKept();
      }
      return;
    }
    const L = this.light();
    for (let i = this.live.length - 1; i >= 0; i--) {
      const n = this.live[i];
      const K = n.k;
      // On the battle's clock when there is one, so the cloud, the shock and
      // the wave in the sea all keep the same time.
      n.t = n.t0 != null && Number.isFinite(clock) ? Math.max(0, clock - n.t0) : n.t + dt;
      const t = n.t;
      if (t > (n.land ? MUSHROOM_LIFE : NUKE.life)) {
        this.drop(n);
        this.live.splice(i, 1);
        continue;
      }
      if (n.lamp) {
        n.lamp.intensity = K * K * ((n.land ? 4.5e7 : 3e7) * Math.exp(-t / 0.6) + (n.land ? 4e6 : 1.2e6) * Math.exp(-t / (n.land ? 9 : 3)));
        n.lamp.position.set(n.x, n.y + shapeOf(t, n.land, n.vol.shape).fireY * K + 60, n.z);
        // Forty seconds on it is lighting nothing a ship would show, and the
        // scene's gun flashes want it back.
        if (t > (n.land ? 40 : 15)) { n.lamp.intensity = 0; this.dropLamp(n); }
      }
      // The shock, and the moment it reaches the eye.
      const front = nukeFront(t, n.land, K);
      const reach = NUKE.reach * K * (n.land ? NUKE.landReach : 1);
      let far = 0;
      if (camera) {
        const d = Math.hypot(camera.position.x - n.x, camera.position.y - n.y, camera.position.z - n.z);
        far = d;
        if (n.front < d && front >= d) {
          this.jolt = Math.max(this.jolt, Math.max(0.3, (n.land ? 1.3 : 1) * (1 - d / reach)));
        }
      }
      n.front = front;
      this.shock(n, t, front, reach, far);
    }
  }

  /**
   * The clouds' pictures for this frame, before the scene they stand in is
   * drawn (see nukevolume.js). `off` under the sea, where none of it shows.
   */
  prepare(renderer, camera, { wind = null, off = false } = {}) {
    this.volumes.prepare(renderer, camera, this.live, this.live.length ? this.light() : null,
      { fog: this.scene.fog, wind, off });
  }

  /**
   * The brightest fire there is, for the sea to take its light from: where it
   * is, and how much light (`w`, nothing when it has gone).
   */
  fireOn(at, tint) {
    at.set(0, 0, 0, 0);
    for (const n of this.live) {
      const S = shapeOf(n.t, n.land, n.vol.shape);
      const w = S.glow * (0.5 + 16 * S.flash) * n.k;
      if (w <= at.w || w < 0.01) continue;
      at.set(n.x, n.y + S.fireY * n.k, n.z, w);
      tint.setRGB(1, 0.42 + 0.5 * S.flash, 0.14 + 0.75 * S.flash);
    }
    return at;
  }

  /**
   * The shock itself, as it is seen: a dome of air squeezed dense, racing
   * out from the burst and bending everything seen through its rim, with a
   * ragged skin of condensation flashed onto it in the first two seconds.
   * Drawn until it has run out to the edge of what it does.
   */
  shock(n, t, front, reach, far) {
    const S = n.shock;
    const life = 10;
    if (t >= life || front <= 1) { S.visible = false; return; }
    S.visible = true;
    S.scale.set(front, front * 0.92, front);
    S.position.set(n.x, n.y, n.z);
    const u = S.material.uniforms;
    // Stronger the nearer it is to the eye, and dying as it runs out.
    const near = far > 0 ? Math.min(1, Math.max(0.45, 1.4 - far / (14000 * n.k))) : 1;
    u.uBend.value = 0.040 * near * (1 - smooth(0.5, life, t)) * (0.6 + 0.4 * (1 - front / (reach * 1.05)));
    u.uSkin.value = (n.land ? 0.3 : 0.6) * Math.exp(-t / 0.6) * smooth(0, 0.08, t);
    u.uTime.value = t;
  }

  /**
   * The shock, drawn over the picture.
   *
   * It is not a thing that can be seen except by what it does to what is
   * behind it: a shell of air squeezed dense, which bends the light through it
   * the way the air over a hot road does, but hard and in a sharp ring. So it
   * is drawn after everything else with a copy of the frame under it, and each
   * pixel of its rim shows the frame from a little further out. Costs one copy
   * of the frame a frame, and only for the seconds there is a shock to see.
   */
  renderShock(renderer, camera) {
    if (!this.live.length || !this.shockScene) return;
    if (!this.live.some((n) => n.shock.visible)) return;
    if (!this.screenFor(renderer)) return;
    const w = this.screen.image.width, h = this.screen.image.height;
    const was = renderer.autoClear;
    try {
      renderer.copyFramebufferToTexture(this.screen);
      for (const n of this.live) {
        const u = n.shock.material.uniforms;
        u.uScreen.value = this.screen;
        u.uRes.value.set(w, h);
      }
      renderer.autoClear = false;
      renderer.render(this.shockScene, camera);
    } catch { /* drawn without it */ }
    renderer.autoClear = was;
  }
}

const TMP2 = new THREE.Vector2();
