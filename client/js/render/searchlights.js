// Searchlights.
//
// Where they stand is measured off each ship's own model and written down
// (shared/lampSeats.js, made by build/bridges/seats.py): real platforms of
// hers, big enough for the light and the man behind it, with a clear arc on
// their own side and none of her guns in the way. The lights themselves are
// models (lampKit.data.js, build/bridges/lights.py): each navy's own, on its
// pedestal, trained and elevated in its yoke. She is also drawn once from
// straight overhead into a small height map, which is the plan of her the
// searchlight panel shows (see Hud.buildLampPanel) and the deck a man walks.
//
// What a lamp throws is three things. The beam itself, a long soft cone drawn
// additively, which is what you see of a searchlight from anywhere but in
// front of it -- and which stands out far more in fog or rain, because then
// the air has something in it to light. The pool it puts on the sea, which
// the ocean shader draws (it is not lit by three's lights). And for the few
// lamps nearest the eye a real spotlight, so a ship caught in one lights up.

import * as THREE from '../../../vendor/three.module.js';
import { lampCount, seatsOf, LAMP_PITCH } from '../../../shared/searchlights.js';
import { Assembly, kitMaterial, lampKitReady, loadLampKit, paintNear, palette, partOf, piece, superAtOf } from './bridgeKit.js';
import { freeboardOf } from '../../../shared/sim.js';

/** How far a beam is drawn, in metres. */
export const BEAM_LENGTH = 2200;
/** Half the angle of the beam. A real one was a degree or two across. */
export const BEAM_HALF = 0.022;
/** How many lamps get a real spotlight at once: the nearest to the eye. */
export const SPOTS = 3;

const LAMP_COLOR = new THREE.Color(0xfff2d6);

// Plans already worked out, by class. Her lines do not change.
const PLANS = new Map();

/**
 * Her plan from overhead, and her lamps on it.
 *
 * Returns { lamps: [{ x, y, z, side, name }], map: { w, h, halfX, halfZ,
 * heights } } in her own frame: bow at +z, port at +x. Without a renderer --
 * in the tests, under node -- the lamps are put where a ship of her size would
 * have them, which is near enough for anything that is not drawn.
 */
export function lampPlan(view, renderer = null) {
  const cls = view.cls;
  const key = view.classId || cls?.id;
  if (PLANS.has(key)) return PLANS.get(key);
  let plan = null;
  if (renderer && view.group) {
    try { plan = measuredPlan(view, renderer); } catch { plan = null; }
  }
  if (!plan) plan = { lamps: lampsOf(view), map: null };
  PLANS.set(key, plan);
  return plan;
}

/** Her lamps, off the table: feet on her plating, in her own frame. */
function lampsOf(view) {
  const cls = view.cls;
  const seats = seatsOf(cls) || [];
  // A design made in the yard wears another ship's upperworks, and her lights with them.
  const at = superAtOf(view.group);
  if (seats.length || (cls && cls.lampSpots) || cls?.monster) {
    return seats.map(([kind, x, y, z, side, name]) => (at
      ? { kind, x: x * at.s, y: at.y(y, z), z: z * at.s, side, name } : { kind, x, y, z, side, name }));
  }
  // Nobody has measured her: as many as she is said to have, where a ship her size has them.
  const L = cls.hull.length, B = cls.hull.beam, up = freeboardOf(cls) + 4;
  return Array.from({ length: lampCount(cls) }, (_, k) => ({
    kind: 'sl_modern', x: (k & 1 ? -1 : 1) * B * 0.25, y: up, z: (k < 2 ? 0.15 : -0.15) * L, side: k & 1 ? -1 : 1, name: k < 2 ? 'Bridge' : 'Aft',
  }));
}

const HEIGHT_VERT = /* glsl */`
uniform float uLum;
varying float vY;
varying float vDark;
void main() {
  vec4 w = modelMatrix * vec4(position, 1.0);
  vY = w.y;
  float lum = uLum;
#ifdef USE_COLOR
  lum *= dot(color.rgb, vec3(0.3, 0.59, 0.11));
#endif
  // Black paint: a funnel cap, the top of a stack. Not a platform for a lamp.
  vDark = lum < 0.045 ? 1.0 : 0.0;
  gl_Position = projectionMatrix * viewMatrix * w;
}
`;
const HEIGHT_FRAG = /* glsl */`
varying float vY;
varying float vDark;
void main() {
  // Metres over a hundred and twenty, in two channels: coarse and fine; and
  // whether it is painted black, in the third.
  float h = clamp(vY / 120.0, 0.0, 0.9999);
  float c = floor(h * 255.0) / 255.0;
  gl_FragColor = vec4(c, (h - c) * 255.0, vDark, 1.0);
}
`;

/** The height materials a plan is drawn with, by paint and by whether it is per vertex: a few dozen at most. */
const HEIGHT_MATS = new Map();

/**
 * Her plan, worked out without making the page wait on the graphics card.
 *
 * Reading the picture straight back (measuredPlan) stops everything until the
 * card has finished all it was given -- every ship being built and every
 * shader being compiled behind the loading screen -- and it was done for each
 * class in the battle in turn: more than half of the time a battle took to
 * build. Here the picture is drawn and its pixels are fetched in the
 * background, and the next ship is built while they come back.
 */
const PENDING = new Map();
export function lampPlanAsync(view, renderer = null) {
  const cls = view.cls;
  const key = view.classId || cls?.id;
  if (PLANS.has(key)) return Promise.resolve(PLANS.get(key));
  if (PENDING.has(key)) return PENDING.get(key);
  if (!renderer || !view.group || !renderer.readRenderTargetPixelsAsync) {
    return Promise.resolve(lampPlan(view, renderer));
  }
  let drawn = null;
  try { drawn = drawPlan(view, renderer); } catch { drawn = null; }
  if (!drawn) return Promise.resolve(lampPlan(view, renderer));
  const job = renderer.readRenderTargetPixelsAsync(drawn.rt, 0, 0, drawn.w, drawn.h, drawn.buf)
    .then(() => readPlan(view, drawn), () => null)
    .then((plan) => {
      drawn.rt.dispose();
      PENDING.delete(key);
      // Measured the slow way in the meantime, by something that could not wait.
      if (PLANS.has(key)) return PLANS.get(key);
      const out = plan || { lamps: lampsOf(view), map: null };
      PLANS.set(key, out);
      return out;
    });
  PENDING.set(key, job);
  return job;
}

function measuredPlan(view, renderer) {
  const drawn = drawPlan(view, renderer);
  if (!drawn) return null;
  try {
    renderer.readRenderTargetPixels(drawn.rt, 0, 0, drawn.w, drawn.h, drawn.buf);
  } finally {
    drawn.rt.dispose();
  }
  return readPlan(view, drawn);
}

/** Her overhead picture, drawn into a target of its own and left there. */
function drawPlan(view, renderer) {
  const g = view.group;
  const cls = view.cls;
  // Drawn in her own frame: where she is in the world is put back after.
  const keep = { p: g.position.clone(), q: g.quaternion.clone(), s: g.scale.clone(), par: g.parent };
  g.position.set(0, 0, 0);
  g.quaternion.identity();
  g.scale.set(1, 1, 1);
  g.updateMatrixWorld(true);
  // Only her: whatever else rides on her group -- the ring round her on the
  // plot, a wake, the lamps themselves -- is put out of the picture for the
  // moment it is taken. Anything standing well outside her length or her
  // beam is not part of her.
  const L = cls.hull.length, B = cls.hull.beam;
  const hidden = [];
  const cb = new THREE.Box3();
  for (const c of g.children) {
    if (!c.visible) continue;
    cb.setFromObject(c);
    if (cb.isEmpty()) continue;
    const far = Math.max(Math.abs(cb.min.z), Math.abs(cb.max.z)) > L * 0.62
      || Math.max(Math.abs(cb.min.x), Math.abs(cb.max.x)) > B * 0.9
      || c.userData.lamp !== undefined;
    if (far) { c.visible = false; hidden.push(c); }
  }
  const halfZ = L * 0.52 + 2;
  const halfX = B * 0.5 * 1.12 + 1;
  // Fine enough across her that a bridge wing is a few pixels wide.
  const w = 96;
  const h = Math.max(128, Math.min(1024, Math.round(w * (halfZ / halfX))));
  const cam = new THREE.OrthographicCamera(-halfX, halfX, halfZ, -halfZ, 1, 400);
  // Straight down, bow at the top of the picture. The camera's right is then
  // her -x, which is her starboard: the plan reads the way a plan is drawn.
  cam.position.set(0, 200, 0);
  cam.up.set(0, 0, 1);
  cam.lookAt(0, 0, 0);
  cam.updateMatrixWorld(true);
  const rt = new THREE.WebGLRenderTarget(w, h, { depthBuffer: true });
  // A height material a mesh, by how dark its paint is and whether it is
  // painted per vertex: the black of a funnel cap is what tells it from a
  // platform, and a merged mesh carries its paint in its vertex colours.
  // Kept from ship to ship (see HEIGHT_MATS): thrown away after each, their
  // two programs were compiled again for every class that joined a battle,
  // and in the same breath as a read back from the card that waits for them.
  const mats = HEIGHT_MATS;
  const swapped = [];
  const heightMat = (lum, vc) => {
    const key = `${Math.round(lum * 40)}:${vc ? 1 : 0}`;
    if (!mats.has(key)) {
      mats.set(key, new THREE.ShaderMaterial({
        vertexShader: HEIGHT_VERT, fragmentShader: HEIGHT_FRAG, side: THREE.DoubleSide,
        vertexColors: vc, uniforms: { uLum: { value: lum } },
      }));
    }
    return mats.get(key);
  };
  g.traverse((o) => {
    if (!o.isMesh || !o.material) return;
    const m0 = Array.isArray(o.material) ? o.material[0] : o.material;
    // What is never drawn is not her: hit boxes and proxies carry a material
    // that is switched off, and swapping it for one that is not would stand
    // them up in the picture as solid platforms in the air.
    if (!m0 || m0.visible === false || (m0.transparent && (m0.opacity ?? 1) < 0.3)) {
      if (o.visible) { o.visible = false; hidden.push(o); }
      return;
    }
    const col = m0 && m0.color ? m0.color : null;
    const lum = col ? col.r * 0.3 + col.g * 0.59 + col.b * 0.11 : 1;
    const vc = !!(m0 && m0.vertexColors && o.geometry?.attributes?.color);
    swapped.push([o, o.material]);
    o.material = heightMat(lum, vc);
  });
  const scene = new THREE.Scene();
  if (keep.par) keep.par.remove(g);
  scene.add(g);
  const prevTarget = renderer.getRenderTarget();
  const prevClear = renderer.getClearColor(new THREE.Color());
  const prevAlpha = renderer.getClearAlpha();
  const buf = new Uint8Array(w * h * 4);
  try {
    renderer.setClearColor(0x000000, 0);
    renderer.setRenderTarget(rt);
    renderer.clear();
    renderer.render(scene, cam);
  } finally {
    renderer.setRenderTarget(prevTarget);
    renderer.setClearColor(prevClear, prevAlpha);
    scene.remove(g);
    for (const [o, m] of swapped) o.material = m;
    for (const c of hidden) c.visible = true;
    if (keep.par) keep.par.add(g);
    g.position.copy(keep.p);
    g.quaternion.copy(keep.q);
    g.scale.copy(keep.s);
    g.updateMatrixWorld(true);
  }
  return { rt, w, h, halfX, halfZ, buf };
}

/** Her plan off the pixels of her overhead picture. */
function readPlan(view, { w, h, halfX, halfZ, buf }) {
  // Heights, in metres; NaN where there is nothing of her.
  const heights = new Float32Array(w * h);
  const dark = new Uint8Array(w * h);
  let any = 0;
  for (let i = 0; i < w * h; i++) {
    const a = buf[i * 4 + 3];
    if (a < 128) { heights[i] = NaN; continue; }
    heights[i] = (buf[i * 4] / 255 + buf[i * 4 + 1] / 255 / 255) * 120;
    dark[i] = buf[i * 4 + 2] > 128 ? 1 : 0;
    any++;
  }
  if (any < 50) return null;
  const map = { w, h, halfX, halfZ, heights, dark };
  return { lamps: lampsOf(view), map };
}

function at(map, i, j) {
  if (i < 0 || j < 0 || i >= map.w || j >= map.h) return NaN;
  return map.heights[j * map.w + i];
}

/**
 * Her plan as a picture, for the searchlight panel: lit by height, the way an
 * overhead photograph of a ship at sea reads -- dark deck, pale tops.
 */
export function planImage(plan, width = 160) {
  const m = plan.map;
  if (!m || typeof document === 'undefined') return null;
  const cv = document.createElement('canvas');
  cv.width = m.w;
  cv.height = m.h;
  const ctx = cv.getContext('2d');
  const img = ctx.createImageData(m.w, m.h);
  let lo = Infinity, hi = -Infinity;
  for (const y of m.heights) if (Number.isFinite(y)) { lo = Math.min(lo, y); hi = Math.max(hi, y); }
  for (let j = 0; j < m.h; j++) {
    for (let i = 0; i < m.w; i++) {
      // Top of the picture is her bow: row j counts up from the stern.
      const o = ((m.h - 1 - j) * m.w + i) * 4;
      const y = at(m, i, j);
      if (!Number.isFinite(y)) { img.data[o + 3] = 0; continue; }
      const t = (y - lo) / Math.max(1, hi - lo);
      // A little relief off the slope, so the edges of things read.
      const dx = (at(m, i + 1, j) || y) - (at(m, i - 1, j) || y);
      const dz = (at(m, i, j + 1) || y) - (at(m, i, j - 1) || y);
      const shade = Math.max(-0.25, Math.min(0.25, (dx - dz) * 0.06));
      const v = Math.max(0, Math.min(1, 0.22 + 0.62 * Math.sqrt(t) + shade));
      img.data[o] = 70 + 150 * v;
      img.data[o + 1] = 82 + 150 * v;
      img.data[o + 2] = 92 + 140 * v;
      img.data[o + 3] = 255;
    }
  }
  ctx.putImageData(img, 0, 0);
  void width;
  return cv;
}

// ---------------------------------------------------------------- beams --

const BEAM_VERT = /* glsl */`
varying float vAlong;
varying vec3 vN;
varying vec3 vV;
varying float vFogK;
uniform float uFogDensity;
void main() {
  // The cone is laid along +z, from the lamp (0) to its far end (1).
  vAlong = clamp(position.z / ${BEAM_LENGTH.toFixed(1)}, 0.0, 1.0);
  vec4 mv = modelViewMatrix * vec4(position, 1.0);
  vN = normalize(normalMatrix * normal);
  vV = normalize(-mv.xyz);
  float fd = uFogDensity * length(mv.xyz);
  vFogK = exp(-fd * fd);
  gl_Position = projectionMatrix * mv;
}
`;
const BEAM_FRAG = /* glsl */`
uniform vec3 uColor;
uniform float uStrength;
varying float vAlong;
varying vec3 vN;
varying vec3 vV;
varying float vFogK;
void main() {
  // Brightest down the middle of the cone as the eye sees it, soft at its
  // edges, and dying away along its length -- quickly at first, then slowly:
  // the light scattered back out of the air falls off as the beam spreads.
  float core = pow(abs(dot(normalize(vN), normalize(vV))), 1.3);
  float fall = pow(1.0 - vAlong, 1.6) * (0.35 + 0.65 * exp(-vAlong * 5.0));
  float a = core * fall * uStrength * mix(0.35, 1.0, vFogK);
  gl_FragColor = vec4(uColor * a, a);
}
`;

const BEAM_GEO = new Map();
/** The beam out of a lens `r` metres in radius. */
function beamGeometry(r) {
  if (BEAM_GEO.has(r)) return BEAM_GEO.get(r);
  const far = Math.tan(BEAM_HALF) * BEAM_LENGTH;
  // A cylinder's top is its +y end, and turned about x by a right angle +y
  // goes to +z -- so the wide end is the top, and goes out to the far end of
  // the beam, with the narrow one at the lamp.
  const g = new THREE.CylinderGeometry(far + r, r, BEAM_LENGTH, 20, 24, true);
  // Along +z, starting at the lamp.
  g.rotateX(Math.PI / 2);
  g.translate(0, 0, BEAM_LENGTH / 2);
  BEAM_GEO.set(r, g);
  return g;
}

let LENS = null, LENS_MAT = null;

/** One part of a light in one ship's paint, shared by every light like it. */
const PARTS = new Map();
function partGeometry(kind, part, paint) {
  const key = `${kind}/${part}/${paint}`;
  if (!PARTS.has(key)) {
    const a = new Assembly(palette({ paint }), false);
    a.part(kind, part, new THREE.Matrix4());
    const g = a.geometry();
    g.userData.shared = true;
    PARTS.set(key, g);
  }
  return PARTS.get(key);
}

/** The same light from a long way off: a pedestal, a drum and its dark mouth. */
function farPart(a, at, turn, size, paint) {
  const { D, H } = size, N = 8, R = D * 0.58;
  const q = (x, y, z) => { const v = new THREE.Vector3(x, y, z).applyAxisAngle(THREE.Object3D.DEFAULT_UP, turn); return [v.x + at.x, v.y + at.y, v.z + at.z]; };
  for (let i = 0; i < N; i++) {
    const b = i / N * Math.PI * 2, c = (i + 1) / N * Math.PI * 2, r = D * 0.3;
    a.quad(q(Math.sin(b) * r, 0, Math.cos(b) * r), q(Math.sin(c) * r, 0, Math.cos(c) * r), q(Math.sin(c) * r, H - R, Math.cos(c) * r), q(Math.sin(b) * r, H - R, Math.cos(b) * r), 'paint');
    const p = (t, z, k = R) => q(Math.cos(t) * k, H + Math.sin(t) * k, z);
    a.quad(p(b, size.f), p(c, size.f), p(c, -size.f), p(b, -size.f), 'paint');
    a.quad(q(0, H, size.f), q(0, H, size.f), p(b, size.f), p(c, size.f), 'trim');
    a.quad(q(0, H, -size.f), q(0, H, -size.f), p(c, -size.f), p(b, -size.f), 'paint');
  }
  void paint;
}

/** Past this the plain ones are drawn, and past FAR_OUT none at all: a light is two metres high. */
const FAR = 260, FAR_OUT = 3200;

/**
 * The lamps on one ship's model. While they are all dark and stowed she
 * carries them in one mesh; a lit one, or one being trained, is its own
 * pedestal, yoke and barrel, and the beam out of it.
 */
export class ShipLamps {
  constructor(view, plan, haze = 0.3) {
    this.view = view;
    this.plan = plan;
    this.haze = haze;
    this.held = -1;
    this.group = new THREE.Group();
    this.group.userData.lamp = -1;
    this.group.userData.dynamic = true;
    view.group.add(this.group);
    this.lamps = plan.lamps.map((p, k) => this.build(p, k));
    this.rest = null;
    this.far = null;
    this.dressed = false;
    this.apart = null;
    if (!plan.lamps.length) return;
    if (lampKitReady()) this.dress();
    else if (typeof window !== 'undefined') loadLampKit().then(() => { if (!this.gone) this.dress(); }, () => {});
  }

  build(p, k) {
    const size = piece(p.kind)?.size || { D: 0.9, H: 1.7, f: 0.4 };
    const base = new THREE.Group();
    base.position.set(p.x, p.y, p.z);
    base.userData.lamp = k;
    const yaw = new THREE.Group();
    base.add(yaw);
    const tilt = new THREE.Group();
    tilt.position.y = size.H;
    yaw.add(tilt);
    this.group.add(base);
    // Stowed looking out over her side; one on her middle line aft, over her stern.
    const cls = this.view.cls, rest = p.side ? p.side * Math.PI / 2 : cls.type === 'SS' || cls.hull.length < 45 ? 0 : Math.PI;
    yaw.rotation.y = rest;
    return { p, base, yaw, tilt, size, lens: null, beam: null, on: false, rest, yawNow: rest, pitchNow: 0 };
  }

  /** Her lights put on her, once the models are in. */
  dress() {
    this.dressed = true;
    const paint = paintNear(this.view, this.plan.lamps);
    this.paint = paint;
    const near = new Assembly(palette({ paint }), false), far = new Assembly(palette({ paint }), false);
    const m = new THREE.Matrix4(), t = new THREE.Matrix4();
    for (const l of this.lamps) {
      l.size = piece(l.p.kind).size;
      l.tilt.position.y = l.size.H;
      m.makeTranslation(l.p.x, l.p.y, l.p.z);
      near.part(l.p.kind, 'body', m);
      m.multiply(t.makeRotationY(l.rest));
      for (const part of ['yaw', 'tilt']) near.part(l.p.kind, part, t.copy(m).multiply(new THREE.Matrix4().makeTranslation(...partOf(l.p.kind, part).at)));
      farPart(far, l.p, l.rest, l.size);
    }
    this.rest = new THREE.Mesh(near.geometry(), kitMaterial());
    this.far = new THREE.Mesh(far.geometry(), kitMaterial());
    this.far.visible = false;
    for (const q of [this.rest, this.far]) { q.userData.dynamic = true; q.castShadow = true; this.group.add(q); }
  }

  /** One lamp's own moving model and its beam, made the first time it is wanted. */
  open(l) {
    if (l.beam) return;
    const lens = l.size.D / 2;
    if (this.dressed) {
      const mesh = (part, to) => {
        const o = new THREE.Mesh(partGeometry(l.p.kind, part, this.paint), kitMaterial());
        o.castShadow = true;
        o.userData.dynamic = true;
        to.add(o);
        return o;
      };
      mesh('body', l.base);
      const at = partOf(l.p.kind, 'yaw').at;
      mesh('yaw', l.yaw).position.set(...at);
      mesh('tilt', l.tilt);
    }
    l.lens = new THREE.Mesh(LENS ||= new THREE.CircleGeometry(1, 28), LENS_MAT ||= new THREE.MeshBasicMaterial({ color: 0xfff6e4 }));
    l.lens.scale.setScalar(lens * 0.97);
    l.lens.position.z = l.size.f + 0.012;
    l.lens.visible = false;
    l.tilt.add(l.lens);
    l.beam = new THREE.Mesh(beamGeometry(lens), new THREE.ShaderMaterial({
      vertexShader: BEAM_VERT, fragmentShader: BEAM_FRAG,
      uniforms: {
        uColor: { value: LAMP_COLOR.clone() },
        uStrength: { value: 0.8 + 1.3 * this.haze },
        uFogDensity: { value: 0 },
      },
      transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide,
    }));
    l.beam.position.z = l.size.f + 0.03;
    l.beam.visible = false;
    l.beam.frustumCulled = false;
    l.beam.renderOrder = 6;
    l.tilt.add(l.beam);
  }

  /**
   * Where each is trained and whether it is lit. `states` is [{ on, yaw,
   * pitch }] by index, or null for all of them dark. A dark one nobody stands
   * behind (`held`) goes back to its stowed bearing.
   */
  set(states, dt = 0, fog = null) {
    let still = true;
    this.lamps.forEach((l, k) => {
      const s = states && states[k];
      const on = !!(s && s.on);
      const mine = s && (on || k === this.held);
      const yaw = mine ? s.yaw : l.rest, pitch = mine ? s.pitch : 0;
      // Trained round by hand, not snapped: eased toward where it is laid.
      const kk = dt > 0 ? 1 - Math.exp(-dt / (mine ? 0.12 : 0.6)) : 1;
      const d = Math.atan2(Math.sin(yaw - l.yawNow), Math.cos(yaw - l.yawNow));
      l.yawNow += d * kk;
      l.pitchNow += (pitch - l.pitchNow) * kk;
      if (mine || Math.abs(d) * (1 - kk) > 0.01 || Math.abs(l.pitchNow) > 0.01) still = false;
      if (on) this.open(l);
      l.yaw.rotation.y = l.yawNow;
      // Up is a negative rotation about her x when +z is the way it faces.
      l.tilt.rotation.x = -Math.max(LAMP_PITCH.min, Math.min(LAMP_PITCH.max, l.pitchNow));
      if (on !== l.on) {
        l.on = on;
        l.beam.visible = on;
        l.lens.visible = on;
      }
      if (fog && l.beam) l.beam.material.uniforms.uFogDensity.value = fog.density || 0;
    });
    this.show(!still);
  }

  /** Each light by itself, or all of them in one. */
  show(apart) {
    if (!this.dressed || this.apart === apart) return;
    this.apart = apart;
    if (apart) for (const l of this.lamps) this.open(l);
    for (const l of this.lamps) l.base.visible = apart;
    this.range(this.dist ?? 0);
  }

  /** How far off she is: the plain ones, or none, when the eye could not tell. */
  range(d) {
    this.dist = d;
    if (!this.rest) return;
    const near = d < FAR;
    this.rest.visible = !this.apart && near;
    this.far.visible = !this.apart && !near && d < FAR_OUT;
  }

  /** The lamp's glass and the way it faces, in the world. */
  eye(k, out = { pos: new THREE.Vector3(), dir: new THREE.Vector3() }) {
    const l = this.lamps[k];
    if (!l) return null;
    // Up through her to the world and down through the lamp, so a lamp
    // trained this frame is read where it is trained.
    l.tilt.updateWorldMatrix(true, false);
    out.pos.set(0, 0, l.size.f + 0.05).applyMatrix4(l.tilt.matrixWorld);
    out.dir.set(0, 0, 1).transformDirection(l.tilt.matrixWorld);
    out.size = l.size;
    return out;
  }

  dispose() {
    this.gone = true;
    this.group.removeFromParent();
    for (const m of [this.rest, this.far]) m?.geometry.dispose();
    for (const l of this.lamps) l.beam?.material.dispose();
  }
}

/**
 * The few real spotlights, handed each frame to the lit lamps nearest the eye,
 * and the same lamps described to the sea so it draws the pool each throws.
 * A fixed number of lights, always in the scene: adding and taking away
 * lights makes every material in the scene recompile.
 */
export class LampLights {
  constructor(scene, ocean) {
    this.ocean = ocean;
    this.spots = [];
    for (let i = 0; i < SPOTS; i++) {
      const s = new THREE.SpotLight(LAMP_COLOR, 0, BEAM_LENGTH * 1.2, BEAM_HALF * 1.6, 0.45, 0);
      s.castShadow = false;
      scene.add(s);
      scene.add(s.target);
      this.spots.push(s);
    }
    this.eye = { pos: new THREE.Vector3(), dir: new THREE.Vector3() };
  }

  /** `lit` is [{ lamps: ShipLamps, k }] for every lamp lit this frame. */
  update(lit, camera) {
    const cam = camera.position;
    const list = [];
    for (const it of lit) {
      const e = it.lamps.eye(it.k);
      if (!e) continue;
      list.push({ pos: e.pos.clone(), dir: e.dir.clone(), d: e.pos.distanceToSquared(cam) });
    }
    list.sort((a, b) => a.d - b.d);
    const u = this.ocean?.material?.uniforms;
    for (let i = 0; i < SPOTS; i++) {
      const s = this.spots[i];
      const l = list[i];
      if (!l) {
        s.intensity = 0;
        if (u?.uLampPos) u.uLampPos.value[i].w = 0;
        continue;
      }
      s.intensity = 40;
      s.position.copy(l.pos);
      s.target.position.copy(l.pos).addScaledVector(l.dir, 400);
      s.target.updateMatrixWorld();
      if (u?.uLampPos) {
        u.uLampPos.value[i].set(l.pos.x, l.pos.y, l.pos.z, 1);
        u.uLampDir.value[i].set(l.dir.x, l.dir.y, l.dir.z, Math.cos(BEAM_HALF * 1.5));
      }
    }
  }
}
