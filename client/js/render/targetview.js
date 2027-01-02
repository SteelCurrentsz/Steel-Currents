// The targeting panel's picture of her: the ship herself, as she is built for
// the battle, with her turrets trained and her guns laid as they are on the
// water this instant. It opens off her starboard bow-quarter, fitted to the
// panel, and a drag turns the view round her and a pinch or the wheel brings
// it in; the mounting picked on the bar over it is ringed where it stands.
//
// She is a light copy of the ship (lightModel): the same pieces and paint, their
// plates welded no coarser than the panel can show, and drawn with the ship's
// own plates, every one, once she is brought in close. The captain's own is taken
// off his ship as she is built, behind the loading screen; a second whole ship built when the
// key was pressed was a hundred megabytes and half a second, and every class
// ever shown was kept so for good.

import * as THREE from '../../../vendor/three.module.js';
import { BoardRenderer } from './boardgl.js';
import { buildShip, loadShips, shipReady } from './ships.js';
import { lodWork } from './lodwork.js';
import { SHIP_CLASSES } from '../../../shared/ships.js';
import { MARK_KIND, MARK_COLOUR } from './damageboard.js';
import { ROW, LOG_CAP } from '../../../shared/hitlog.js';

// Her models, one a class, the last few shown.
const MODELS = new Map();
const KEEP = 2;
/** Brought in closer than this, the welded plates would be seen to be welded. */
const CLOSE = 1.25;
/** Most of her own plates handed to the card in a frame, bytes (one piece at least). */
const HAND = 4e6;

/** Without what hangs on it, which may lead anywhere: a copy would go after it. */
function bare(o, copy) {
  const u = o.userData;
  o.userData = {};
  try { return copy(o); } finally { o.userData = u; }
}

/**
 * A built ship copied light: every piece of her on a node of its own as she has
 * them, so her mountings still train, with the big ones' plates welded in cubes
 * `cube` metres on a side. `lasting`: the ship goes on without it (she is the one in
 * the battle), so it holds none of her, and asks her for her own plates only while she is there.
 */
export function lightModel(built, len, lasting = false, cube = len / 1400) {
  const { levels } = lodWork();
  const near = [];
  const nodes = new Map(), paints = new Map(), plates = new Map(), welded = new Set();
  const plate = (g) => {
    if (plates.has(g)) return plates.get(g);
    let out = g;
    const tris = (g.index ? g.index.count : g.attributes.position?.count || 0) / 3;
    const plain = Object.values(g.attributes).every((a) => a.isBufferAttribute && !a.isInterleavedBufferAttribute && !a.isInstancedBufferAttribute);
    if (tris > 400 && plain && !g.groups.length && !Object.keys(g.morphAttributes).length && g.drawRange.count === Infinity) {
      if (!g.boundingSphere) g.computeBoundingSphere();
      if (!g.boundingBox) g.computeBoundingBox();
      const { min, max } = g.boundingBox, radius = g.boundingSphere.radius;
      const it = levels({
        attrs: Object.entries(g.attributes).map(([name, a]) => ({ name, array: a.array, itemSize: a.itemSize, normalized: a.normalized, count: a.count })),
        index: g.index ? g.index.array : null, box: [min.x, min.y, min.z, max.x, max.y, max.z], radius, only: cube / radius, paints: true,
      });
      let r = it.next();
      while (!r.done) r = it.next();
      const made = r.value[0];
      if (made && made.index.length / 3 < tris * 0.9) {
        out = new THREE.BufferGeometry();
        for (const a of made.attrs) out.setAttribute(a.name, new THREE.BufferAttribute(a.array, a.itemSize, a.normalized));
        out.setIndex(new THREE.BufferAttribute(made.index, 1));
        out.boundingBox = g.boundingBox.clone();
        out.boundingSphere = g.boundingSphere.clone();
      }
    }
    // (One left whole is a copy too: what a hit does to the ship is not done to her picture.)
    if (out !== g) welded.add(out);
    else out = bare(g, (q) => q.clone());
    plates.set(g, out);
    return out;
  };
  const paint = (m) => {
    if (Array.isArray(m)) return m.map(paint);
    if (!paints.has(m)) {
      const c = bare(m, (q) => q.clone());
      c.userData = { ...m.userData };
      for (const k of ['onBeforeCompile', 'customProgramCacheKey']) if (Object.hasOwn(m, k)) c[k] = m[k];
      paints.set(m, c);
    }
    return paints.get(m);
  };
  const copy = (o) => {
    // Nothing of the battle on her: no plot ring, no searchlight beams.
    if (o.userData.marker || o.userData.lamp !== undefined) return null;
    const c = bare(o, (q) => q.clone(false));
    nodes.set(o, c);
    if (c.geometry) {
      const g = c.geometry = plate(o.geometry);
      if (welded.has(g)) {
        const ref = lasting ? new WeakRef(o) : null;
        near.push({ node: c, far: g, own: null, of: ref ? () => ref.deref()?.geometry : () => o.geometry });
      }
    }
    if (c.material) c.material = paint(o.material);
    for (const k of ['onBeforeRender', 'onAfterRender']) if (Object.hasOwn(o, k)) c[k] = o[k];
    for (const q of o.children) { const d = copy(q); if (d) c.add(d); }
    return c;
  };
  const group = copy(built.group);
  const list = (l) => (l || []).map((o) => {
    const c = o && nodes.get(o);
    if (c && o.userData.gunNode) c.userData.gunNode = nodes.get(o.userData.gunNode);
    return c || null;
  });
  const torps = built.torpMounts && built.torpMounts.length ? built.torpMounts : built.group.userData.torpMounts;
  return { near, group, turrets: list(built.turrets), secMounts: list(built.secMounts), aaMounts: list(built.aaMounts), torpMounts: list(torps) };
}

/** What the view asks of a model: how big she is, and points of her to fit her to the panel by. */
function measured(m) {
  // Measured on what is drawn of her: anything hidden would make her box
  // bigger than she is.
  m.group.updateMatrixWorld(true);
  const box = new THREE.Box3();
  m.group.traverseVisible((o) => {
    if (!o.isMesh || !o.geometry) return;
    if (!o.geometry.boundingBox) o.geometry.computeBoundingBox();
    box.union(o.geometry.boundingBox.clone().applyMatrix4(o.matrixWorld));
  });
  m.size = box.getSize(new THREE.Vector3());
  // And a scatter of points off her own surfaces, which is what is fitted
  // to the panel: her box seen across a corner is far wider than she is.
  m.points = [];
  const v = new THREE.Vector3();
  m.group.traverseVisible((o) => {
    const pos = o.isMesh && o.geometry?.attributes?.position;
    if (!pos) return;
    const step = Math.max(1, Math.floor(pos.count / 60));
    for (let i = 0; i < pos.count; i += step) m.points.push(v.fromBufferAttribute(pos, i).applyMatrix4(o.matrixWorld).clone());
  });
  m.mid = box.getCenter(new THREE.Vector3());
  return m;
}

/** Her own plates put away again, off the card too. */
function stepBack(m) {
  for (const q of m.near) if (q.own) { q.node.geometry = q.far; q.own.dispose(); q.own = null; }
}

/**
 * Her own plates put on her, some a frame: the very arrays the ship has, in
 * buffers of this panel's own, so letting go of them here takes nothing from
 * the battle.
 */
function comeClose(m) {
  let sent = 0;
  for (const q of m.near) {
    if (q.own) continue;
    const g = q.of();
    if (!g || !g.attributes.position?.count) continue;
    // (Forty mountings of a kind have one set of plates between them.)
    const same = m.near.find((r) => r.own && r.own.userData.of === g.uuid);
    if (same) { q.node.geometry = q.own = same.own; continue; }
    const own = q.own = new THREE.BufferGeometry();
    for (const [name, a] of Object.entries(g.attributes)) {
      own.setAttribute(name, new THREE.BufferAttribute(a.array, a.itemSize, a.normalized));
      sent += a.array.byteLength;
    }
    if (g.index) { own.setIndex(new THREE.BufferAttribute(g.index.array, 1)); sent += g.index.array.byteLength; }
    own.userData.of = g.uuid;
    own.boundingBox = q.far.boundingBox;
    own.boundingSphere = q.far.boundingSphere;
    q.node.geometry = own;
    if (sent > HAND) return;
  }
}

function letGo(m) {
  stepBack(m);
  m.group.traverse((o) => { o.geometry?.dispose?.(); for (const q of [o.material].flat()) q?.dispose?.(); });
}

function keep(classId, built, lasting) {
  const m = measured(lightModel(built, SHIP_CLASSES[classId].hull.length, lasting));
  MODELS.set(classId, m);
  for (const [id, old] of MODELS) { if (MODELS.size <= KEEP) break; letGo(old); MODELS.delete(id); }
  return m;
}

// The class whose next ship built is to be copied for this panel.
let wanted = null;
export function wantModel(classId) { wanted = classId && !MODELS.has(classId) ? classId : null; }

/** A ship just built, before the battle has done anything to her: copied if she is the one wanted. */
export function offerModel(classId, built) {
  if (wanted !== classId) return;
  wanted = null;
  if (shipReady(classId)) keep(classId, built, true);
}

/** The battle is over: they go with it. */
export function forgetModels() {
  wanted = null;
  for (const m of MODELS.values()) letGo(m);
  MODELS.clear();
}

export class TargetingView {
  constructor(canvas) {
    this.canvas = canvas;
    // One context shared by every board: see boardgl.js.
    this.renderer = new BoardRenderer(canvas);
    this.renderer.setClearColor(0x000000, 0);
    this.renderer.setPixelRatio(Math.min(2, window.devicePixelRatio || 1));
    this.renderer.outputColorSpace = THREE.SRGBColorSpace;
    this.scene = new THREE.Scene();
    this.scene.add(new THREE.HemisphereLight(0xc4d8e6, 0x2a3440, 1.35));
    const sun = new THREE.DirectionalLight(0xfff1dc, 1.6);
    sun.position.set(0.6, 1, 0.35);
    this.scene.add(sun);
    this.camera = new THREE.PerspectiveCamera(28, 2, 1, 6000);
    this.models = MODELS;
    this.shown = null;
    this.classId = null;
    // Where the view stands round her: a bearing and an elevation off her
    // middle, and how far in from the fitted distance.
    this.yaw = Math.atan2(-0.62, 0.72);
    this.pitch = 0.32;
    this.zoom = 1;
    this.pick = null;
    this.ring = new THREE.Mesh(new THREE.RingGeometry(0.86, 1, 48),
      new THREE.MeshBasicMaterial({ color: 0xffc94a, transparent: true, opacity: 0.9, side: THREE.DoubleSide, depthTest: false }));
    this.ring.rotation.x = -Math.PI / 2;
    this.ring.renderOrder = 10;
    this.ring.visible = false;
    this.scene.add(this.ring);
    this.last = 0;
    this.bindDrag();
  }

  /** Drag to turn round her; pinch or the wheel to come in. */
  bindDrag() {
    const c = this.canvas;
    c.style.touchAction = 'none';
    const pts = new Map();
    let last = null, spread = 0;
    const gap = () => { const [a, b] = [...pts.values()]; return Math.hypot(a.x - b.x, a.y - b.y); };
    c.addEventListener('pointerdown', (e) => {
      c.setPointerCapture?.(e.pointerId);
      pts.set(e.pointerId, { x: e.clientX, y: e.clientY });
      last = { x: e.clientX, y: e.clientY };
      if (pts.size === 2) spread = gap();
      e.preventDefault();
    });
    c.addEventListener('pointermove', (e) => {
      if (!pts.has(e.pointerId)) return;
      pts.set(e.pointerId, { x: e.clientX, y: e.clientY });
      if (pts.size >= 2) {
        const g = gap();
        if (spread > 0) this.zoom = THREE.MathUtils.clamp(this.zoom * (g / spread), 0.6, 4);
        spread = g;
        return;
      }
      const dx = e.clientX - last.x, dy = e.clientY - last.y;
      last = { x: e.clientX, y: e.clientY };
      this.last = 0;
      this.yaw -= dx * 0.01;
      this.pitch = THREE.MathUtils.clamp(this.pitch + dy * 0.008, -0.15, 1.45);
      e.preventDefault();
    });
    const up = (e) => { pts.delete(e.pointerId); spread = pts.size >= 2 ? gap() : 0; if (pts.size === 1) last = [...pts.values()][0]; };
    c.addEventListener('pointerup', up);
    c.addEventListener('pointercancel', up);
    c.addEventListener('wheel', (e) => {
      this.zoom = THREE.MathUtils.clamp(this.zoom * Math.exp(-e.deltaY * 0.0015), 0.6, 4);
      e.preventDefault();
    }, { passive: false });
  }

  /**
   * Ring one of her mountings, or none: `{ kind, i, at }` off the bar over the
   * picture (see targetingMounts), `at` where her datasheet stands it.
   */
  select(pick) { this.pick = pick || null; }

  /** The model's mounting a pick names, if the model has one for it. */
  mountOf(pick) {
    const m = this.shown;
    if (!m || !pick) return null;
    const torps = (m.torpMounts && m.torpMounts.length ? m.torpMounts : m.group.userData.torpMounts) || [];
    const list = pick.kind === 'main' ? m.turrets : pick.kind === 'sec' ? m.secMounts
      : pick.kind === 'dp' ? m.aaMounts : torps;
    return (list || [])[pick.i] || null;
  }

  /** Show this class: built once, and kept for the next time she is asked for. */
  build(classId) {
    if (classId === this.classId) return;
    // Not fetched yet: asked for, and shown on a later frame once it is in.
    if (!shipReady(classId)) { loadShips([classId], null, { quiet: true }).catch(() => {}); return; }
    if (this.shown) { this.rest(); this.scene.remove(this.shown.group); }
    let m = this.models.get(classId);
    if (!m) m = keep(classId, buildShip(classId), false);
    this.scene.add(m.group);
    this.shown = m;
    this.classId = classId;
  }

  /**
   * Her mountings as they are on the water: the training and the elevation of
   * every turret copied off `live`, her view in the battle. Nothing is copied
   * from a ship with no view to read.
   */
  follow(live) {
    const m = this.shown;
    if (!m || !live) return;
    const lists = [[m.turrets, live.turrets], [m.secMounts, live.secMounts], [m.aaMounts, live.aaMounts]];
    for (const [mine, theirs] of lists) {
      if (!mine || !theirs) continue;
      const n = Math.min(mine.length, theirs.length);
      for (let i = 0; i < n; i++) {
        const a = mine[i], b = theirs[i];
        if (!a || !b) continue;
        // Gone through her deck on the water, gone from the picture too.
        a.visible = !b.userData.gone;
        a.rotation.y = b.rotation.y;
        const ga = a.userData.gunNode, gb = b.userData.gunNode;
        if (ga && gb && ga !== a) ga.rotation.x = gb.rotation.x;
      }
    }
  }

  /**
   * Every hit she has taken, each marked where it struck: red for one that
   * got in, orange for one that holed her and was stopped by her armour,
   * white for one her armour turned away. The spot it struck and nothing
   * round it -- a penetration is a hole in one place, not a compartment.
   * `book` is her damage book (see hitbook.js), in her own frame.
   */
  setHits(id, book) {
    const m = this.shown;
    const key = `${id}|${this.classId}|${book ? book.v : 0}`;
    if (key === this.hitKey) return;
    this.hitKey = key;
    const beam = m ? Math.min(m.size.x, m.size.z) || 20 : 20;
    const rad = Math.max(0.8, beam * 0.045);
    if (!this.hitDots || this.hitRad !== rad) {
      if (this.hitDots) { this.scene.remove(this.hitDots); this.hitDots.geometry.dispose(); this.hitDots.dispose(); }
      this.hitDots = new THREE.InstancedMesh(new THREE.SphereGeometry(rad, 10, 8), new THREE.MeshBasicMaterial({
        color: 0xffffff, transparent: true, opacity: 0.92, depthTest: false, depthWrite: false,
      }), LOG_CAP + 1);
      this.hitDots.renderOrder = 11;
      this.hitDots.frustumCulled = false;
      this.hitRad = rad;
      this.scene.add(this.hitDots);
    }
    const M = new THREE.Matrix4(), c = new THREE.Color();
    let n = 0;
    // What only marked her first, so what got in is drawn over it.
    for (const pass of ['none', 'dent', 'pen']) {
      for (const row of (m && book && book.rows) || []) {
        if (row[ROW.x] === null || (MARK_KIND[row[ROW.kind]] || 'pen') !== pass || n >= LOG_CAP) continue;
        const k = pass === 'pen' ? 1.35 : row[ROW.kind] === 'strafe' ? 0.5 : 1;
        M.makeScale(k, k, k).setPosition(row[ROW.x], row[ROW.y], row[ROW.z]);
        this.hitDots.setMatrixAt(n, M);
        this.hitDots.setColorAt(n++, c.setHex(MARK_COLOUR[pass]));
      }
    }
    this.hitDots.count = n;
    this.hitDots.visible = n > 0;
    this.hitDots.instanceMatrix.needsUpdate = true;
    if (this.hitDots.instanceColor) this.hitDots.instanceColor.needsUpdate = true;
  }

  render() {
    const m = this.shown;
    if (!m) return;
    // Thirty pictures a second, but every frame while she is being turned.
    const at = performance.now();
    if (at - this.last < 22) return;
    this.last = at;
    this.resting = false;
    const w = this.canvas.clientWidth || 300;
    const h = this.canvas.clientHeight || 150;
    const pr = this.renderer.getPixelRatio();
    if (this.canvas.width !== Math.round(w * pr) || this.canvas.height !== Math.round(h * pr)) {
      this.renderer.setSize(w, h, false);
      this.camera.aspect = w / Math.max(1, h);
      this.camera.updateProjectionMatrix();
    }
    // Brought in until she just fills the panel from wherever it is looking
    // at her, with a margin -- so a destroyer and a battleship each fill it,
    // broadside or end on -- and then in or out by the pinch. Worked out again
    // only when the view has turned.
    const cam = this.camera;
    const cp = Math.cos(this.pitch);
    const look = new THREE.Vector3(Math.sin(this.yaw) * cp, Math.sin(this.pitch), Math.cos(this.yaw) * cp);
    const key = `${m.mid.x}|${this.yaw.toFixed(3)}|${this.pitch.toFixed(3)}|${cam.aspect.toFixed(3)}`;
    if (this.fitKey !== key || this.fitFor !== m) {
      const pts = m.points;
      const step = Math.max(1, Math.floor(pts.length / 700));
      const fits = (d) => {
        cam.position.copy(m.mid).addScaledVector(look, d);
        cam.lookAt(m.mid);
        cam.updateMatrixWorld(true);
        const q = new THREE.Vector3();
        for (let k = 0; k < pts.length; k += step) {
          q.copy(pts[k]).project(cam);
          if (Math.abs(q.x) > 0.94 || Math.abs(q.y) > 0.9 || q.z >= 1) return false;
        }
        return true;
      };
      let lo = 1, hi = Math.max(m.size.x, m.size.z) * 8;
      for (let k = 0; k < 22; k++) { const mid = (lo + hi) / 2; if (fits(mid)) hi = mid; else lo = mid; }
      this.fitD = hi;
      this.fitKey = key;
      this.fitFor = m;
    }
    cam.position.copy(m.mid).addScaledVector(look, this.fitD / this.zoom);
    cam.lookAt(m.mid);
    // The ring round the mounting picked, where it stands on her now.
    const mount = this.mountOf(this.pick);
    if (this.pick && (mount || this.pick.at)) {
      let x, y, z, r;
      if (mount) {
        const b = new THREE.Box3().setFromObject(mount);
        const c = b.getCenter(new THREE.Vector3()), sz = b.getSize(new THREE.Vector3());
        x = c.x; y = b.min.y + 0.3; z = c.z; r = Math.max(2.5, Math.max(sz.x, sz.z) * 0.62);
      } else {
        x = this.pick.at.x; z = this.pick.at.z; y = m.mid.y; r = 4;
      }
      this.ring.position.set(x, y, z);
      this.ring.scale.setScalar(r);
      this.ring.material.opacity = 0.65 + 0.3 * Math.sin(performance.now() / 180);
      this.ring.visible = true;
    } else {
      this.ring.visible = false;
    }
    if (this.zoom > CLOSE) comeClose(m); else if (this.zoom < CLOSE * 0.9) stepBack(m);
    this.renderer.render(this.scene, this.camera);
  }

  /** The panel is down: what it had on the card is let go of, but her pictures. */
  rest() {
    if (!this.shown || this.resting) return;
    this.resting = true;
    stepBack(this.shown);
    this.shown.group.traverse((o) => o.geometry?.dispose?.());
  }

  dispose() {
    this.rest();
    if (this.shown) this.scene.remove(this.shown.group);
    this.shown = null;
    this.renderer.dispose();
    // A canvas a context; the panel's canvas goes when the panel does.
    this.renderer.forceContextLoss();
  }
}
