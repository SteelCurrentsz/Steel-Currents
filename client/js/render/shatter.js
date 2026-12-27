// Windows going.
//
// The first thing a big explosion does to a town, and the furthest off, is
// break its glass: long after a blast has stopped being able to move a wall it
// still takes out every pane in the street. So each great burst sends a front
// out through the town, at the speed the blast itself goes, and as it reaches a
// house the panes come out of it: gone from the windows for good (a picture of
// the town from overhead says how much of the glass is left at each place, and
// the walls are drawn off that), and near the eye the splinters of them fall
// glinting into the street.
//
// Nothing in the simulation knows of a window: it is looks only.

import * as THREE from '../../../vendor/three.module.js';
import { NUKE, nukeFront } from '../../../shared/nuke.js';
import { stageOf, STAGE, ruinOf } from '../../../shared/works.js';
import { Shards } from './shards.js';
import { townGlass } from './townskin.js';

const N = 256;
const SOUND = 340;
/** How near the eye a house must be for its splinters to be thrown, metres. */
const NEAR = 850;
/** What is out in each world's towns, kept past the view that shows it. */
const KEPT = new WeakMap();

/** How far off, metres, a burst of this bore (mm) breaks windows: a great bomb a long way, a small shell only where it struck. */
export function glassReach(cal, bomb = false) {
  if (bomb) return cal >= 200 ? Math.min(420, 40 + (cal - 200) * 0.75) : cal * 0.12;
  return cal >= 280 ? 30 + (cal - 280) * 0.4 : cal * 0.07;
}

export class Shatter {
  constructor(scene, world, plans, lite = false) {
    this.world = world;
    this.plans = plans;
    this.fronts = [];
    this.max = lite ? 600 : 2600;
    this.shards = new Shards(scene, this.max);
    let x0 = Infinity, x1 = -Infinity, z0 = Infinity, z1 = -Infinity;
    for (const plan of plans) for (const b of plan.buildings) {
      const r = Math.hypot(b.w, b.d) / 2 + 6;
      x0 = Math.min(x0, b.x - r); x1 = Math.max(x1, b.x + r); z0 = Math.min(z0, b.z - r); z1 = Math.max(z1, b.z + r);
    }
    this.x = x0; this.z = z0; this.size = Math.max(1, x1 - x0, z1 - z0);
    this.mid = [x0 + this.size / 2, z0 + this.size / 2];
    let px = KEPT.get(world);
    if (!px) KEPT.set(world, px = new Uint8Array(N * N));
    this.px = px;
    this.tex = new THREE.DataTexture(px, N, N, THREE.RedFormat);
    this.tex.minFilter = this.tex.magFilter = THREE.LinearFilter;
    this.tex.needsUpdate = true;
    townGlass(this.tex, this.x, this.z, this.size);
    /** Told where glass is falling near the eye: the sound of it. */
    this.heard = null;
  }

  /** A burst at (x, z) that breaks windows out to `R` metres, `hard` how many of those nearest it. */
  burst(x, z, R, hard = 1) {
    if (R < 1) return;
    // Out of reach of every town.
    if (Math.hypot(x - this.mid[0], z - this.mid[1]) > R + this.size * 0.71) return;
    if (this.fronts.length > 24) this.fronts.shift();
    this.fronts.push({ x, z, R, hard, t: 0, r: 0, far: (t) => 25 + SOUND * t });
  }

  /** An atomic burst, `k` its scale: the windows go with its own front, a good way past where it moves walls. */
  nuke(x, z, k = 1, land = true, age = 0) {
    const s = land ? NUKE.landReach : 1, R = NUKE.reach * k * s * 2.2;
    this.fronts.push({ x, z, R, hard: 1.6, nuke: true, t: age, r: 0, far: (t) => Math.max(nukeFront(t, land, k), SOUND * t) });
  }

  /** One window's worth, where a round went in. */
  pane(x, y, z, n = 3) {
    this.mark(x, z, 0, 5, 5, 0.35);
    for (let i = 0; i < n; i++) this.shards.throw(x, y, z, (Math.random() - 0.5) * 6, Math.random() * 2, (Math.random() - 0.5) * 6, { life: 3 + Math.random() * 2, size: 0.12 + Math.random() * 0.25, heft: -1 });
  }

  /** The glass out between two distances from a burst. */
  mark(x, z, r0, r1, R, hard) {
    const c = this.size / N;
    const i0 = Math.max(0, Math.floor((x - r1 - this.x) / c)), i1 = Math.min(N - 1, Math.ceil((x + r1 - this.x) / c));
    const j0 = Math.max(0, Math.floor((z - r1 - this.z) / c)), j1 = Math.min(N - 1, Math.ceil((z + r1 - this.z) / c));
    if (i1 < i0 || j1 < j0) return;
    const a = Math.max(0, r0 - c), b = r1 + c, px = this.px;
    let done = false;
    for (let j = j0; j <= j1; j++) for (let i = i0; i <= i1; i++) {
      const d = Math.hypot(this.x + (i + 0.5) * c - x, this.z + (j + 0.5) * c - z);
      if (d < a || d > b) continue;
      const v = Math.min(255, Math.round(255 * hard * Math.sqrt(Math.max(0, 1 - d / (R + c)))));
      if (v > px[j * N + i]) { px[j * N + i] = v; done = true; }
    }
    if (done) this.tex.needsUpdate = true;
  }

  update(dt, eye) {
    for (let k = this.fronts.length - 1; k >= 0; k--) {
      const f = this.fronts[k];
      f.t += dt;
      const r = Math.min(f.R, f.far(f.t));
      if (r > f.r) {
        this.mark(f.x, f.z, f.r, r, f.R, f.hard);
        if (eye) this.fall(f, f.r, r, eye);
        f.r = r;
      }
      if (r >= f.R) this.fronts.splice(k, 1);
    }
    this.shards.update(dt);
  }

  /** Splinters out of the houses the front has just gone through, those near the eye. */
  fall(f, r0, r1, eye) {
    // The nearest the eye have first call on what there is to throw.
    const struck = [];
    for (const plan of this.plans) for (const b of plan.buildings) {
      const ex = b.x - eye.x, ez = b.z - eye.z;
      if (ex * ex + ez * ez > NEAR * NEAR) continue;
      const dx = b.x - f.x, dz = b.z - f.z, d = Math.hypot(dx, dz);
      if (d < r0 || d >= r1) continue;
      const ru = ruinOf(this.world, b.id);
      if (stageOf(ru?.d || 0, !!ru?.c) >= STAGE.gutted) continue;
      struck.push({ b, e: Math.hypot(ex, ez), ux: dx / (d || 1), uz: dz / (d || 1), force: f.hard * Math.sqrt(1 - d / f.R) });
    }
    if (!struck.length) return;
    struck.sort((p, q) => p.e - q.e);
    let room = Math.min(f.room ?? (f.room = Math.round(this.max * 0.85)), Math.round(this.max * 0.35));
    const had = room;
    for (const { b, e, ux, uz, force } of struck) {
      const n = Math.min(room, Math.ceil(Math.min(520, (b.w + b.d) * b.h * 0.2) * Math.min(1, force) * (1 - e / NEAR) ** 6));
      if (n > 0) this.spill(b, n, ux, uz, force * (f.nuke ? 26 : 9), eye);
      if ((room -= n) <= 0) break;
    }
    f.room -= had - Math.max(0, room);
    const near = struck[0].b;
    if (struck[0].e < 400) this.heard?.({ x: near.x, y: near.level + near.h / 2, z: near.z }, Math.min(1, f.hard));
  }

  /** `n` splinters off a house's four fronts, driven the way the blast goes. */
  spill(b, n, ux, uz, v, eye = null) {
    const s = Math.sin(b.rot), k = Math.cos(b.rot), hw = b.w / 2, hd = b.d / 2;
    for (let i = 0; i < n; i++) {
      const long = Math.random() * (b.w + b.d) < b.w;
      let sg = Math.random() < 0.5 ? 1 : -1;
      // Mostly off the fronts the eye can see.
      if (eye && Math.random() < 0.8) sg = (long ? s * (eye.x - b.x) + k * (eye.z - b.z) : k * (eye.x - b.x) - s * (eye.z - b.z)) > 0 ? 1 : -1;
      const a = long ? (Math.random() - 0.5) * b.w : sg * (hw + 0.2), c = long ? sg * (hd + 0.2) : (Math.random() - 0.5) * b.d;
      const na = long ? 0 : sg, nc = long ? sg : 0;
      // The way that front looks; the glass of the one that takes the blast goes
      // in more than out, and what is seen of it is thrown back and falls.
      const nx = k * na + s * nc, nz = -s * na + k * nc, facing = nx * ux + nz * uz;
      const out = (1 + Math.random() * 4) + Math.max(0, facing) * v * 0.6 * Math.random(), along = v * (facing < -0.3 ? 0.05 : 0.5) * Math.random();
      this.shards.throw(b.x + k * a + s * c, b.level + 1 + Math.random() * Math.max(1, b.h - 1.5), b.z - s * a + k * c,
        nx * out + ux * along, Math.random() * 2 - 0.5, nz * out + uz * along,
        { life: 5 + Math.random() * 5, size: 0.22 + 0.75 * Math.random() ** 2, floor: b.level + 0.15, heft: -1 });
    }
  }

  dispose() {
    townGlass(null);
    this.shards.dispose?.();
    this.tex.dispose();
    this.fronts.length = 0;
  }
}
