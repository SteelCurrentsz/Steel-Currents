// A ship's lines to the quay.
//
// Stopped abreast of her berth she passes them across, they are hove in taut
// as she comes in sideways, and alongside they hold her: a head line and a
// stern line leading away from her ends, a breast at each, and two springs
// crossed amidships. They run from her deck edge to the bollards along the
// quay's face, sagging by what slack they have, and go up and down with her.

import * as THREE from '../../../vendor/three.module.js';
import { harborsOf, worldToCity, cityToWorld } from '../../../shared/works.js';

const SEGS = 14, SIDES = 5, LINES = 6;
const R = 0.055;
// Where each leaves her, and how much further along the quay it leads, in half-lengths.
const LEAD = [[0.9, 0.16], [0.72, 0], [0.34, -0.42], [-0.34, 0.42], [-0.72, 0], [-0.9, -0.16]];
/** The bollards' spacing along the quay, and how far they stand in from its face. */
const STEP = 20, IN = 2.2;

export class Moorings {
  constructor(scene, world) {
    this.scene = scene;
    this.harbours = harborsOf(world);
    this.world = world;
    this.sets = new Map();
    this.mat = new THREE.MeshPhongMaterial({ color: 0x6e6047, specular: 0x111111, shininess: 6 });
  }

  /** The harbour she lies at, or null. */
  at(x, z) {
    for (const c of this.harbours) {
      const q = worldToCity(c, x, z);
      if (Math.abs(q.u) < c.W / 2 + 60 && q.v > c.D / 2 - 10 && q.v < c.D / 2 + 140) return { c, ...q };
    }
    return null;
  }

  make(view, side) {
    const n = LINES * (SEGS + 1) * SIDES;
    const geo = new THREE.BufferGeometry();
    geo.setAttribute('position', new THREE.BufferAttribute(new Float32Array(n * 3), 3).setUsage(THREE.DynamicDrawUsage));
    geo.setAttribute('normal', new THREE.BufferAttribute(new Float32Array(n * 3), 3).setUsage(THREE.DynamicDrawUsage));
    const idx = [];
    for (let l = 0; l < LINES; l++) for (let i = 0; i < SEGS; i++) for (let k = 0; k < SIDES; k++) {
      const a = (l * (SEGS + 1) + i) * SIDES, b = a + SIDES, k2 = (k + 1) % SIDES;
      idx.push(a + k, b + k, a + k2, a + k2, b + k, b + k2);
    }
    geo.setIndex(idx);
    const mesh = new THREE.Mesh(geo, this.mat);
    mesh.frustumCulled = false;
    // Her deck edge where each leaves her, on the side the quay is on.
    const { length, beam } = view.cls.hull;
    const from = LEAD.map(([f]) => {
      const z = f * length * 0.5;
      for (let x = beam / 2; x > 0.3; x -= 0.4) {
        const on = view.surfaceUnder?.(side * x, view.deckY + 1.2, z, 0.5);
        if (on && on[0] > view.deckY * 0.4) return new THREE.Vector3(side * x, on[0] + 0.12, z);
      }
      return new THREE.Vector3(side * beam * 0.5 * Math.max(0.2, 1 - Math.abs(f) ** 3), view.deckY, z);
    });
    this.scene.add(mesh);
    return { mesh, from, side, view, out: 0 };
  }

  /**
   * Once a frame: `list` holds `{ id, view, state, x, z }` for every ship
   * alongside (2), being hove in (4) or just let go (3).
   */
  update(list, dt) {
    if (!this.harbours.length) return;
    const now = new Set();
    for (const { id, view, state, x, z } of list) {
      const h = this.at(x, z);
      if (!h || !view?.group?.visible) continue;
      let s = this.sets.get(id);
      const m = view.group.matrixWorld.elements;
      // Which of her sides the quay is on: her +x axis against the way out to sea.
      const side = m[0] * Math.sin(h.c.rot) + m[2] * Math.cos(h.c.rot) > 0 ? -1 : 1;
      if (s && (s.view !== view || s.side !== side)) { this.drop(id); s = null; }
      if (!s) {
        if (state === 3) continue;
        s = this.make(view, side);
        this.sets.set(id, s);
        s.out = state === 2 ? 1 : 0;
      }
      // Passed across over a few seconds, and let go quicker.
      s.out = Math.max(0, Math.min(1, s.out + (state === 3 ? -dt / 2.5 : dt / 5)));
      if (state === 3 && !s.out) continue;
      now.add(id);
      this.lay(s, h.c, state === 2);
    }
    for (const id of this.sets.keys()) if (!now.has(id)) this.drop(id);
  }

  lay(s, c, fast) {
    const pos = s.mesh.geometry.attributes.position.array;
    const nor = s.mesh.geometry.attributes.normal.array;
    const half = s.view.cls.hull.length * 0.5;
    const a = this.a || (this.a = new THREE.Vector3());
    let o = 0;
    for (let l = 0; l < LINES; l++) {
      a.copy(s.from[l]).applyMatrix4(s.view.group.matrixWorld);
      const ahead = this.b || (this.b = new THREE.Vector3());
      ahead.set(0, 0, LEAD[l][1] * half).applyMatrix4(s.view.group.matrixWorld);
      const mid = s.view.group.matrixWorld.elements;
      const q = worldToCity(c, a.x + ahead.x - mid[12], a.z + ahead.z - mid[14]);
      const u = Math.max(-c.W / 2 + 6, Math.min(c.W / 2 - 6, Math.round(q.u / STEP) * STEP));
      const e = cityToWorld(c, u, c.D / 2 - IN);
      const ey = c.level + 0.45;
      const dx = e.x - a.x, dy = ey - a.y, dz = e.z - a.z;
      const L = Math.hypot(dx, dy, dz) || 1;
      const sag = fast ? L * 0.035 + 0.1 : L * 0.075 + 0.25;
      // Square to the line, for its thickness.
      const w = Math.hypot(dx, dz) || 1;
      const sx = dz / w, sz = -dx / w;
      for (let i = 0; i <= SEGS; i++) {
        const t = (i / SEGS) * s.out;
        const x = a.x + dx * t, y = a.y + dy * t - 4 * sag * t * (1 - t), z = a.z + dz * t;
        for (let k = 0; k < SIDES; k++) {
          const g = (k / SIDES) * Math.PI * 2, cs = Math.cos(g), sn = Math.sin(g);
          nor[o] = sx * cs; nor[o + 1] = sn; nor[o + 2] = sz * cs;
          pos[o] = x + sx * cs * R; pos[o + 1] = y + sn * R; pos[o + 2] = z + sz * cs * R;
          o += 3;
        }
      }
    }
    s.mesh.geometry.attributes.position.needsUpdate = true;
    s.mesh.geometry.attributes.normal.needsUpdate = true;
  }

  drop(id) {
    const s = this.sets.get(id);
    if (!s) return;
    this.scene.remove(s.mesh);
    s.mesh.geometry.dispose();
    this.sets.delete(id);
  }

  dispose() { for (const id of [...this.sets.keys()]) this.drop(id); this.mat.dispose(); }
}
