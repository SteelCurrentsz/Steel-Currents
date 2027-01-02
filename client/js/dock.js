// The design dock: the ship being designed on the Modding screen, standing in
// an empty space ruled with a glowing grid, to be turned and looked over from
// any side. Nothing in it but her: the void is so she can be seen properly.
//
// She is built the way any ship is (render/ships.js): off the models of the
// ships her parts came from, once they have been fetched.

import * as THREE from '../../vendor/three.module.js';
import { buildShipModel, loadShips, shipReady } from './render/ships.js';

const VOID = 0x020b14;
const CYAN = 0x3fd8ff;

/**
 * A square grid `size` across with a line every `step`, each line drawn as
 * short pieces: a line that runs out behind the camera is dropped whole by
 * some graphics drivers, which left the grid showing only far off.
 */
function grid(size, step, color, opacity) {
  const h = size / 2;
  const piece = 20;
  const pos = [];
  for (let a = -h; a <= h + 1e-6; a += step) {
    for (let b = -h; b < h; b += piece) {
      const e = Math.min(h, b + piece);
      pos.push(a, 0, b, a, 0, e, b, 0, a, e, 0, a);
    }
  }
  const geo = new THREE.BufferGeometry();
  geo.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3));
  return new THREE.LineSegments(geo, new THREE.LineBasicMaterial({ color, transparent: true, opacity, depthWrite: false }));
}

export class Dock {
  constructor(canvas, { onStatus = () => {} } = {}) {
    this.canvas = canvas;
    this.onStatus = onStatus;
    this.renderer = new THREE.WebGLRenderer({ canvas, antialias: true, powerPreference: 'high-performance' });
    this.renderer.setPixelRatio(Math.min(2, window.devicePixelRatio || 1));
    this.renderer.outputColorSpace = THREE.SRGBColorSpace;
    this.renderer.toneMapping = THREE.ACESFilmicToneMapping;
    this.renderer.toneMappingExposure = 1.15;
    this.scene = new THREE.Scene();
    this.scene.background = new THREE.Color(VOID);
    this.scene.fog = new THREE.Fog(VOID, 500, 1800);
    this.camera = new THREE.PerspectiveCamera(32, 1, 1, 5000);

    // Light enough to read every plate of her, with a cold edge off the grid.
    this.scene.add(new THREE.HemisphereLight(0xdfe9f3, 0x1b2a36, 1.4));
    const sun = new THREE.DirectionalLight(0xffffff, 2.2);
    sun.position.set(180, 260, 120);
    this.scene.add(sun);
    const rim = new THREE.DirectionalLight(CYAN, 1.1);
    rim.position.set(-200, 80, -260);
    this.scene.add(rim);

    // The grid: a coarse one, a fine one, and rings out from where she stands.
    this.floor = new THREE.Group();
    this.floor.add(grid(1600, 50, CYAN, 0.6), grid(1600, 10, CYAN, 0.16));
    for (const r of [60, 120, 200]) {
      const ring = new THREE.Mesh(new THREE.RingGeometry(r - 0.4, r, 96),
        new THREE.MeshBasicMaterial({ color: CYAN, transparent: true, opacity: 0.25, side: THREE.DoubleSide }));
      ring.rotation.x = -Math.PI / 2;
      ring.position.y = 0.05;
      this.floor.add(ring);
    }
    this.scene.add(this.floor);

    this.ship = null;
    this.target = new THREE.Vector3(0, 8, 0);
    this.yaw = -0.75;
    this.pitch = 0.32;
    this.dist = 300;
    this.idle = 0;
    this.want = 0;
    this.grab(canvas);
    this.ro = new ResizeObserver(() => this.resize());
    this.ro.observe(canvas);
    this.resize();
    this.running = false;
  }

  /** Turned by a finger or the mouse, zoomed by a pinch or the wheel. */
  grab(el) {
    const pts = new Map();
    let pinch = 0;
    el.style.touchAction = 'none';
    el.addEventListener('pointerdown', (e) => { el.setPointerCapture(e.pointerId); pts.set(e.pointerId, [e.clientX, e.clientY]); this.idle = 0; });
    el.addEventListener('pointermove', (e) => {
      if (!pts.has(e.pointerId)) return;
      const [x0, y0] = pts.get(e.pointerId);
      pts.set(e.pointerId, [e.clientX, e.clientY]);
      this.idle = 0;
      if (pts.size === 1) {
        this.yaw -= (e.clientX - x0) * 0.008;
        this.pitch = Math.max(0.04, Math.min(1.4, this.pitch + (e.clientY - y0) * 0.006));
      } else if (pts.size === 2) {
        const [a, b] = [...pts.values()];
        const d = Math.hypot(a[0] - b[0], a[1] - b[1]);
        if (pinch) this.zoom(pinch / d);
        pinch = d;
      }
    });
    const up = (e) => { pts.delete(e.pointerId); if (pts.size < 2) pinch = 0; };
    el.addEventListener('pointerup', up);
    el.addEventListener('pointercancel', up);
    el.addEventListener('wheel', (e) => { e.preventDefault(); this.idle = 0; this.zoom(Math.exp(e.deltaY * 0.0012)); }, { passive: false });
  }

  zoom(f) {
    const L = this.length || 200;
    this.dist = Math.max(L * 0.35, Math.min(L * 4, this.dist * f));
  }

  resize() {
    const w = this.canvas.clientWidth || 1;
    const h = this.canvas.clientHeight || 1;
    this.renderer.setSize(w, h, false);
    this.camera.aspect = w / h;
    this.camera.updateProjectionMatrix();
  }

  /** Put the ship of class `id` in the dock, once her parts are in. */
  async show(id) {
    const ask = ++this.want;
    if (!shipReady(id)) {
      this.onStatus('Fetching her parts…');
      try { await loadShips([id]); } catch { if (ask === this.want) this.onStatus('Her parts could not be fetched. Check the connection.'); return; }
    }
    if (ask !== this.want) return;
    this.onStatus('');
    let built;
    try { built = buildShipModel(id); } catch (e) {
      console.warn('dock:', e);
      this.onStatus('She could not be drawn.');
      return;
    }
    if (ask !== this.want) return;
    this.clear();
    this.ship = built.group;
    this.scene.add(this.ship);
    const L = built.length || 150;
    const first = !this.length;
    this.length = L;
    this.target.set(0, (built.deckY || 8) * 0.8, 0);
    if (first) this.dist = L * 1.45;
    this.zoom(1);
  }

  clear() {
    if (!this.ship) return;
    this.scene.remove(this.ship);
    // Only what was made for her alone: the rest is her donors', kept for the next.
    this.ship.traverse((o) => { if (o.userData?.disposable) o.geometry?.dispose(); });
    this.ship = null;
  }

  start() {
    if (this.running) return;
    this.running = true;
    let last = performance.now();
    const tick = (now) => {
      if (!this.running) return;
      const dt = Math.min(0.1, (now - last) / 1000);
      last = now;
      this.idle += dt;
      // Left alone, she turns slowly on the grid.
      if (this.idle > 4) this.yaw += dt * 0.12;
      const c = Math.cos(this.pitch);
      this.camera.position.set(
        this.target.x + Math.sin(this.yaw) * c * this.dist,
        this.target.y + Math.sin(this.pitch) * this.dist,
        this.target.z + Math.cos(this.yaw) * c * this.dist,
      );
      this.camera.lookAt(this.target);
      this.renderer.render(this.scene, this.camera);
      this.raf = requestAnimationFrame(tick);
    };
    this.raf = requestAnimationFrame(tick);
  }

  stop() {
    this.running = false;
    cancelAnimationFrame(this.raf);
  }

  dispose() {
    this.stop();
    this.clear();
    this.ro.disconnect();
    this.renderer.dispose();
  }
}
