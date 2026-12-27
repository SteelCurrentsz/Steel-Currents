// What an atomic burst's front does as it goes over the world.
//
// The shock itself is a dome of squeezed air, seen by how it bends what is
// behind it (nuke.js). This is everything it picks up and pushes: a wall of
// dust torn off the land, or of spray off the sea, racing out along the ground
// under it; the gust as it goes over the eye, and the air drawn back in after
// it, which every fire, burst and trail of smoke in the battle leans on; trees
// laid flat away from it; windows; and whatever was lying about thrown on.
//
// All of it keeps the front the simulation wrecks ships with (nukeFront): a card
// that slows as `1 / NUKE.tau` a second is on that front at every moment, for
// nothing a frame.

import { NUKE, nukeFront } from '../../../shared/nuke.js';
import { groundHeight } from '../../../shared/world.js';

/** How near the eye the front throws up its own ground, and lays trees over one by one, metres. */
const NEAR = 620;
const CELL = 90;
const rand = (a, b) => a + Math.random() * (b - a);

export class NukeBlast {
  /** `on`: what of the scene it works on: { world, bursts, flora, works(), pieces, effects }. */
  constructor(on, particles = 1) {
    Object.assign(this, on);
    this.many = Math.max(0.3, Math.min(1, particles));
    this.live = [];
    this.calm = { x: 0, z: 0 };
    this.gust = { x: 0, z: 0 };
  }

  /** One has gone off. `late` how long ago, for a battle joined in the middle of it. */
  add(x, z, land, k = 1, late = 0) {
    const s = land ? NUKE.landReach : 1, reach = NUKE.reach * k * s;
    const n = { x, z, land, k, reach, t: late, r: 0, past: null, cells: null, laid: false };
    this.live.push(n);
    this.works?.()?.shatter?.nuke(x, z, k, land, late);
    if (late < 1) this.wall(n);
  }

  /**
   * What the front tears off the ground, or the sea, and drives along at its
   * foot: a skirt no higher than a big ship is long, on the front while that is
   * young and strong, dropping behind and settling as it weakens.
   */
  wall(n) {
    const W = this.world, v0 = n.reach / NUKE.tau;
    // How far each row gets, as a share of all the front's own way; how many.
    n.skirt = [];
    for (const [f, many] of [[0.5, 112], [0.3, 60]]) {
      const count = Math.round(many * this.many), drag = 1 / (NUKE.tau * f), R = n.reach * f;
      for (let i = 0; i < count; i++) {
        const a = ((i + Math.random() * 0.5) / count) * Math.PI * 2, s = Math.sin(a), c = Math.cos(a), v = v0 * rand(0.9, 1.02);
        // What it runs over last is what it is made of when it is seen.
        const dry = groundHeight(W, n.x + s * R * 0.7, n.z + c * R * 0.7) > 0.5 || groundHeight(W, n.x + s * R * 0.35, n.z + c * R * 0.35) > 0.5;
        const card = this.bursts.card({
          kind: 'air', x: n.x, y: 4, z: n.z, vx: s * v, vz: c * v, vy: 0, drag, rise: 0,
          w: 90, from: 0.12, rate: rand(0.3, 0.45), life: (dry ? 12 : 5) * rand(0.75, 1.25), fire: 0, drift: 0.4, turn: rand(-0.015, 0.015),
          tone: dry ? rand(0.5, 0.72) : rand(1.6, 1.95), thick: dry ? 0.55 : 0.34, flat: 0.4,
        });
        if (card) n.skirt.push({ card, broad: rand(0.85, 1.2) * ((2 * Math.PI) / count) * 2.3, high: (dry ? rand(110, 175) : rand(60, 100)) });
      }
    }
  }

  /** The ring opens, and each length of it with it: it stays one wall, and no higher. */
  spread(n) {
    for (const { card: c, broad, high } of n.skirt) {
      c.w = Math.max(80, Math.hypot(c.x - n.x, c.z - n.z) * broad);
      c.flat = Math.min(0.6, high / c.w);
      c.y = c.w * c.flat * 0.2;
    }
  }

  update(dt, eye) {
    const wind = this.effects?.wind;
    if (wind) {
      // The battle's own wind, whatever this was added to it last frame.
      this.calm.x = wind.x - this.gust.x; this.calm.z = wind.z - this.gust.z;
      this.gust.x = this.gust.z = 0;
    }
    for (let i = this.live.length - 1; i >= 0; i--) {
      const n = this.live[i], r0 = n.r;
      n.t += dt;
      if (n.skirt) { if (n.t < 14) this.spread(n); else n.skirt = null; }
      const r1 = (n.r = nukeFront(n.t, n.land, n.k));
      const dx = eye.x - n.x, dz = eye.z - n.z, d = Math.max(1, Math.hypot(dx, dz)), ux = dx / d, uz = dz / d;
      const hard = Math.max(0, 1 - d / n.reach);
      if (r1 > d - NEAR && r0 < d + NEAR && d < n.reach + NEAR) this.near(n, r0, r1, eye, ux, uz, hard);
      if (n.past === null && r1 >= d) { n.past = 0; if (hard > 0) this.over(n, eye, ux, uz, hard); }
      if (n.past !== null && wind) {
        // Hard out, and gone in a second or two; then the air comes back in, to
        // fill what the fireball has left, for longer and not so hard.
        const t = (n.past += dt), out = 52 * Math.exp(-t / 0.65), back = 17 * Math.min(1, Math.max(0, (t - 1.1) / 1.4)) * Math.exp(-Math.max(0, t - 2.5) / 3.2);
        const v = (out - back) * Math.sqrt(hard);
        this.gust.x += ux * v; this.gust.z += uz * v;
      }
      // The woods it has been through, out of sight of the eye: planted again, flat.
      if (!n.laid && n.t > 1.6) { n.laid = true; this.flora?.gale?.(n.x, n.z, n.reach * 0.55); }
      if (n.t > 16 && (n.past === null || n.past > 16)) this.live.splice(i, 1);
    }
    if (wind) {
      const g = Math.hypot(this.gust.x, this.gust.z);
      if (g > 60) { this.gust.x *= 60 / g; this.gust.z *= 60 / g; }
      wind.x = this.calm.x + this.gust.x; wind.z = this.calm.z + this.gust.z;
    }
  }

  /** The front among what stands near the eye. */
  near(n, r0, r1, eye, ux, uz, hard) {
    if (!n.cells) {
      n.cells = [];
      const m = Math.ceil(NEAR / CELL);
      for (let i = -m; i <= m; i++) for (let j = -m; j <= m; j++) {
        const x = (Math.round(eye.x / CELL) + i) * CELL, z = (Math.round(eye.z / CELL) + j) * CELL, d = Math.hypot(x - n.x, z - n.z);
        if (groundHeight(this.world, x, z) > 0.3) n.cells.push({ x, z, d });
      }
      n.cells.sort((a, b) => b.d - a.d);
    }
    if (this.flora) {
      let few = 26;
      while (n.cells.length && n.cells[n.cells.length - 1].d <= r1 && few-- > 0) {
        const c = n.cells.pop();
        if (1 - c.d / n.reach > 0.3) this.flora.fell(c.x, c.z, CELL * 0.64, Math.atan2(c.x - n.x, c.z - n.z));
      }
    }
    if (hard > 0) {
      this.works?.()?.gale(n.x, n.z, r0, r1, Math.min(1, hard * 1.2));
      this.pieces?.gale(n.x, n.z, r0, r1, 30 * hard);
    }
  }

  /** As it goes over the eye: one line of dust, or of spray, across the whole of it, torn up and driven on. */
  over(n, eye, ux, uz, hard) {
    for (const [back, k] of [[-40, 1], [90, 0.7]]) {
      const count = Math.round(22 * this.many * k), gap = (2 * NEAR) / count;
      for (let i = 0; i < count; i++) {
        const a = -NEAR + (i + Math.random()) * gap, b = back + rand(-30, 30), x = eye.x + ux * b - uz * a, z = eye.z + uz * b + ux * a;
        // Not on top of the eye, where it would only be a blank screen.
        if (Math.hypot(x - eye.x, z - eye.z) < 45) continue;
        const g = groundHeight(this.world, x, z), dry = g > 0.3, v = rand(75, 115) * (0.35 + hard), w = gap * rand(1.9, 2.6), flat = rand(0.24, 0.42);
        this.bursts.card({
          kind: 'air', x, y: Math.max(0, g) + w * flat * 0.2, z, vx: ux * v, vz: uz * v, drag: 0.9, w, from: 0.12, rate: 0.6,
          life: (dry ? 6 : 3.2) * rand(0.75, 1.25), delay: Math.max(0, b) / 500, fire: 0, tone: dry ? rand(0.45, 0.65) : rand(1.6, 1.95), thick: (dry ? 0.5 : 0.26) * (0.5 + hard * 0.6), flat,
        });
      }
    }
  }
}
