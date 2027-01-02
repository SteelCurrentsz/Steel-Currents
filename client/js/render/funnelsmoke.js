// What comes up a ship's funnels as she steams.
//
// A warship at a cruise makes hardly any smoke: her engineers were hauled over
// the coals for it, since it gave her away from over the horizon. What stands over
// the funnel is hot gas, a thin brown-grey haze that comes out fast, is bent over
// by the wind she makes and is gone a few ship's lengths astern. She smokes
// when something changes: worked up to more speed her fires are forced before
// the air catches up, and it comes out dark and rolling until they are trimmed; now and
// then one is trimmed badly and a dirty gout goes up. And when way is taken off
// her the boilers go on making steam nobody wants, which lifts the safety
// valves and roars off white up the pipe abaft the funnel.
//
// It depends on what she burns (FUEL): coal is black and thick whatever she does,
// diesels are a thin blue-grey, gas turbines all but clear. On a cold day the
// water in it shows white. A carrier's goes up her island, or, on the Japanese
// ones, out of her side and down at the water (CARRIERS).
//
// The puffs are the film of real soot the smoke screens are made of
// (smokescreen.js), in the same air (smokeair.js): round her own upperworks, shoved
// by blasts and guns. Looks only: nothing in the simulation knows of it.

import * as THREE from '../../../vendor/three.module.js';
import { film } from './explosion.js';
import { SmokeScreens } from './smokescreen.js';
import { sendUsed } from './sent.js';
import { FUNNEL_TOPS } from './funnelTops.js';

/** How dark it is and how thick, at a cruise; and how much darker and thicker forced. */
const FUEL = {
  oil: { tone: 0.34, thick: 0.085, dark: 0.07, forced: 0.55, steam: true },
  coal: { tone: 0.12, thick: 0.38, dark: 0.03, forced: 0.8, steam: true },
  // The Kuznetsov, seen from one end of the Channel to the other.
  mazut: { tone: 0.13, thick: 0.42, dark: 0.04, forced: 0.7, steam: true },
  diesel: { tone: 0.46, thick: 0.06, dark: 0.16, forced: 0.28, steam: false },
  gas: { tone: 0.55, thick: 0.035, dark: 0.30, forced: 0.12, steam: false },
};
const BURNS = {
  ironduke: 'coal', agincourt: 'coal', kuznetsov: 'mazut',
  evarts: 'diesel', spee: 'diesel', scheer: 'diesel', kurfurst: 'diesel', hannover: 'diesel', sboat: 'diesel', pt: 'diesel', higgins: 'diesel', lcm: 'diesel',
  burke: 'gas', slava: 'gas', guangzhou: 'gas',
};

/**
 * Where a carrier's comes out, which her datasheet does not say: [across, along, up, half
 * its breadth, half its length, and how fast it is thrown outboard and down (m/s) where the
 * funnel is turned over]. Measured off her model. The nuclear ones have none.
 */
export const CARRIERS = {
  hosho: [[-7.3, 28.2, 11, 1.3, 1.3, 1, 0], [-7.3, 17.2, 11, 1.3, 1.3, 1, 0], [-7.3, 6.2, 11, 1.3, 1.3, 1, 0]],
  ryujo: [[-15.1, -12.4, 7.8, 1.3, 2, 4, 5], [-14.3, -19.9, 8.1, 1.1, 1.5, 4, 5]],
  soryu: [[-19.4, 14, 9.0, 1.3, 4.1, 4, 6], [-19.4, -1.95, 9.0, 1.3, 3.9, 4, 6]],
  shokaku: [[-23.2, 9.3, 6.4, 1.3, 4.1, 4, 6], [-23.2, -1.1, 6.4, 1.3, 3.9, 4, 6]],
  akagi: [[-18.9, 24, 9.1, 1.9, 6.1, 4, 6], [-17.2, 9.3, 10.4, 1, 2.2, 4, 6]],
  taiho: [[-22.2, 12.9, 29.9, 2.1, 5.6, 2, 0]],
  shinano: [[-27.2, -6.5, 31.9, 1.6, 4.7, 2, 0]],
  grafzeppelin: [[-11.7, 23.4, 34.9, 1.6, 2.4, 0, 0]],
  implacable: [[-13.2, 11, 28.6, 1.8, 4, 0, 0]],
  illustrious: [[-12.5, 11, 28, 1.8, 4.6, 0, 0]],
  bearn: [[-17.6, 12, 33, 1.7, 5, 0, 0]],
  aquila: [[-16, -0.4, 35.4, 1.8, 4, 0, 0]],
  lexington: [[-14.2, 0, 41.6, 1.7, 14, 0, 0]],
  hornet: [[-11.1, 2.6, 33, 1.6, 6, 0, 0]],
  enterprise: [[-11.1, 2.6, 33, 1.6, 6, 0, 0]],
  essex: [[-13.5, 6.9, 34.4, 1.8, 4.4, 0, 0]],
  midwaycv: [[-18.2, 0, 34.2, 1.8, 7, 0, 0]],
  wasp: [[-9.6, -4.4, 36.6, 1.9, 1.6, 0, 0]],
  ranger: [-1, 1].flatMap((s) => [-67.4, -59, -50.6].map((z) => [12.3 * s, z, 23.2, 0.8, 0.8, 0, 0])),
  casablanca: [-1, 1].flatMap((s) => [-3, 3].map((z) => [14.4 * s, z, 13.4, 0.5, 0.8, 3, 0])),
  bogue: [[14.4, 8.6, 14.8, 0.6, 0.9, 3, 0], [14.4, 12.4, 14.8, 0.6, 0.9, 3, 0], [-14.4, -14.6, 14.8, 0.6, 0.9, 3, 0]],
  kuznetsov: [[-28, -44, 41, 2.6, 5.5, 0, 0]],
};

const NONE = [];
const SEATS = new Map();

/** Every mouth of a class: [across, along, up, half breadth, half length, out, down], in her own frame. */
export function mouthsOf(cls) {
  let m = SEATS.get(cls);
  if (m) return m;
  const f = cls.hull.funnels, T = FUNNEL_TOPS[cls.id], B = cls.hull.beam;
  m = CARRIERS[cls.id] || (f ? f.map(([x, z, y], i) => [x, z, y, ...(T?.[i] || [Math.min(2.4, 0.075 * B), Math.min(4, 0.12 * B)]), 0, 0]) : NONE);
  // (A design off the drawing board is a class of its own, and there may be any number of those.)
  if (!cls.custom) SEATS.set(cls, m);
  return m;
}
export const fuelOf = (cls) => FUEL[BURNS[cls.id] || 'oil'];

/** How far off any is made, metres. */
const FAR = 12000;
/** How soon the wind has it, a second; and what it was thrown up with is spent. */
const STOP = 1.1, SPENT = 0.55;
/** How long each lives, in turn: it takes them all to join up at the mouth, and few of them further off. */
const SHARE = [1, 0.4, 0.72, 0.5];

const P = new THREE.Vector3(), V = new THREE.Vector3();
const j = () => Math.random() - 0.5;
const clamp = (v, a, b) => Math.min(b, Math.max(a, v));

export class FunnelSmoke extends SmokeScreens {
  constructor(scene, max = 1500, opts = {}) {
    super(scene, Math.round(max * (opts.thrift ? 0.4 : 1)), { ...opts, funnel: true });
    this.thrift = !!opts.thrift;
    this.boilers = new Map();
    // The wind over the sea, as the scene keeps it, and whether the water in it shows.
    this.wind = { x: 4, z: 2 };
    this.cold = 0;
  }

  /** Everything in the air is let go of (the title's battle begins again). */
  clear() { this.puffs.length = 0; this.boilers.clear(); }

  /**
   * One ship steaming, every frame she is seen: her model's `group` as it lies, going
   * `v` metres a second on heading `h`. `screen`: she is making smoke, which is another thing (smokescreen.js).
   */
  steam(key, cls, group, v, h, dt, eye, screen = false) {
    const mouths = mouthsOf(cls);
    if (!mouths.length || !(dt > 0)) return;
    const d = eye ? Math.hypot(group.position.x - eye.x, group.position.z - eye.z) : 0;
    const top = Math.max(1, cls.maxSpeed || 15), want = clamp(Math.abs(v) / top, 0, 1);
    let b = this.boilers.get(key);
    if (!b) this.boilers.set(key, b = { power: want, slow: want, was: want, forced: 0, valves: 0, gout: 5 + Math.random() * 40, dirty: 0, seen: 0, due: mouths.map(() => Math.random()), wisp: mouths.map(() => Math.random()) });
    b.seen = this.time;
    // Her fires come after her speed by some seconds; how far they are behind it is how hard they are forced.
    b.power += (want - b.power) * (1 - Math.exp(-dt / 2));
    b.slow += (want - b.slow) * (1 - Math.exp(-dt / 14));
    const F = fuelOf(cls), gain = b.power - b.slow;
    b.forced += (clamp((gain - 0.03) * 3.2, 0, 1) - b.forced) * (1 - Math.exp(-dt / 1.5));
    // Way taken off her: the valves lift, and seat themselves again when it has gone.
    if (F.steam && gain < -0.13 && b.valves <= 0) b.valves = 9 + Math.random() * 6;
    b.valves = Math.max(0, b.valves - dt);
    // A burner trimmed badly, now and then: more often the harder she steams.
    b.gout -= dt * (0.4 + want);
    if (b.gout <= 0) { b.gout = 25 + Math.random() * 60; b.dirty = 0.35 + Math.random() * 0.4; }
    b.dirty *= Math.exp(-dt / 3.5);
    if (d > FAR || screen) return;

    const force = Math.max(b.forced, b.dirty), burn = 0.25 + 0.75 * b.power ** 1.5;
    const sh = Math.sin(h), ch = Math.cos(h), vx = sh * v, vz = ch * v, W = this.wind;
    // Laid close enough to join up: by how fast the air goes by, and fewer, larger, further off or when there is a great deal of it.
    const far = 1 + d / 1400, room = clamp(2.2 * (1 - this.puffs.length / this.max), 0.15, 1) * (this.thrift ? 0.8 : 1);
    const by = Math.hypot(W.x - vx, W.z - vz);
    group.updateMatrix();
    for (let i = 0; i < mouths.length; i++) {
      const [x, z, y, hw, hl, out, down] = mouths[i], r = (hw * 0.8 + hl * 0.12) * Math.sqrt(far), up = 5 + 8 * burn;
      const rate = clamp((0.6 * by + 0.5 * up) / (0.9 * r), 1.2, 9) * Math.min(2.2, Math.sqrt(hl / hw)) / Math.sqrt(far) * room;
      b.due[i] -= dt * rate;
      for (let n = 0; b.due[i] <= 0 && n < 4; n++) {
        b.due[i] += 1;
        const late = Math.min(dt, -Math.min(0, b.due[i] - 1) / rate);
        P.set(x + j() * hw * 0.9, y - 0.3, z + j() * hl * 1.5).applyMatrix4(group.matrix);
        V.set(Math.sign(x) * out, 0, 0).transformDirection(group.matrix).multiplyScalar(out);
        this.lay1(P, vx + V.x, down ? -down : up, vz + V.z, r, late, F, force, burn, down > 0);
      }
      if (b.due[i] <= 0) b.due[i] = 1;
      // Her steam pipe, up the after side of it. When she is quiet a thin feather of it, on and off.
      const idle = F.steam && !out && d < 1800 && Math.sin(this.time * 0.11 + i * 2.1 + x + z) > 0.55 ? 0.3 : 0;
      const blow = b.valves > 0 ? Math.min(1, b.valves / 3) : idle;
      if (!blow || d > 5000) continue;
      b.wisp[i] -= dt * 24 * room / far * (0.45 + 0.55 * blow);
      for (let n = 0; b.wisp[i] <= 0 && n < 4; n++) {
        b.wisp[i] += 1;
        P.set(x, y + 0.3, z - (hl + 0.3) * 0.95).applyMatrix4(group.matrix);
        this.feather(P, vx, vz, blow, far, Math.random() * dt);
      }
      if (b.wisp[i] <= 0) b.wisp[i] = 1;
    }
  }

  push(p) { if (this.puffs.length < this.max) this.puffs.push(p); }

  /** One puff of what her fires make. */
  lay1(at, vx, vy, vz, r, late, F, force, burn, low) {
    const share = SHARE[this.laid++ & 3], cold = this.cold;
    const tone = F.tone + (F.dark - F.tone) * force + Math.random() * 0.05;
    this.push({
      x: at.x + vx * late * 0.5, y: at.y + vy * late, z: at.z + vz * late * 0.5,
      vx: vx + j() * 1.6, vy: vy * (0.8 + 0.4 * Math.random()), vz: vz + j() * 1.6,
      // Hot, so it goes on climbing, less and less as the air gets into it.
      rise: (low ? 1.6 : 1.1) + 1.2 * Math.random() + 0.8 * force,
      age: late, ttl: (9 + 6 * burn + 13 * force) * (0.8 + 0.4 * Math.random()) * share, r0: r * (0.85 + 0.35 * Math.random()), grow: (2.0 + 1.6 * Math.random() + 0.7 * force) * Math.sqrt(r / 2),
      // Frost on the air: the water in it comes out white a little way off the mouth.
      tone, pale: cold * 0.9, thick: (F.thick * (0.45 + 0.55 * burn) + F.forced * force + 0.22 * cold) * (0.75 + 0.5 * Math.random()),
      from: 0.34 + Math.random() * 0.14, seed: Math.random(), side: Math.random() < 0.5 ? -1 : 1, rot: j() * 6.28, turn: j() * 0.3, torn: 0,
    });
  }

  /** One puff of steam off the valves: a hard white jet that is broad, then nothing. */
  feather(at, vx, vz, blow, far, late) {
    const up = 5 + 12 * blow;
    this.push({
      x: at.x, y: at.y + up * late, z: at.z, vx: vx + j() * 1.2, vy: up * (0.85 + 0.3 * Math.random()), vz: vz + j() * 1.2, rise: 0.8,
      age: late, ttl: (1.3 + 2.3 * blow) * (0.7 + 0.6 * Math.random()) * (1 + this.cold), r0: (0.34 + 0.36 * blow) * Math.sqrt(far), grow: 1.0 + 1.9 * blow,
      tone: 1.85, pale: 0, thick: 0.35 + 0.65 * blow, from: 0.32 + Math.random() * 0.1, seed: Math.random(),
      side: Math.random() < 0.5 ? -1 : 1, rot: j() * 6.28, turn: j() * 0.5, torn: 0,
    });
  }

  update(dt, camera = null) {
    this.time += dt;
    for (const [k, b] of this.boilers) if (this.time - b.seen > 30) this.boilers.delete(k);
    const L = this.puffs, meta = film.ready ? film.meta : null, F = meta?.kinds.fuel, W = this.wind;
    const kh = 1 - Math.exp(-STOP * dt), kv = 1 - Math.exp(-SPENT * dt);
    let n = 0;
    for (const p of L) {
      p.age += dt;
      if (p.age >= p.ttl) continue;
      L[n++] = p;
      p.vx += (W.x - p.vx) * kh; p.vz += (W.z - p.vz) * kh; p.vy += (p.rise / (1 + p.age * 0.09) - p.vy) * kv;
      p.x += p.vx * dt; p.y += p.vy * dt; p.z += p.vz * dt;
      p.rot += p.turn * dt;
      p.e = p.r0 + p.grow * Math.sqrt(p.age);
      this.air?.feel(p, p.e, dt, p.age);
      p.torn *= 1 - 0.12 * Math.min(1, dt);
      p.y = Math.max(p.y, p.e * 0.4);
    }
    L.length = n;
    const S = this.lay(camera, F);
    if (!S) return;
    const [A0, A, B, C] = this.at4.map((a) => a.array);
    for (let i = 0; i < n; i++) {
      const p = S[i], q = i * 4, u = p.age / p.ttl;
      const at = p.from + (0.98 - p.from) * (1 - Math.exp(-2.0 * u));
      A0[q] = p.x; A0[q + 1] = p.y; A0[q + 2] = p.z; A0[q + 3] = Math.min(meta.frames - 1.01, meta.frames * Math.pow(at, 1 / F.pow));
      A[q] = p.e * 1.15; A[q + 1] = p.rot; A[q + 2] = 2 * p.side;
      // No edge to it where it leaves the mouth, and torn away to nothing as it goes.
      A[q + 3] = Math.min(1, 0.55 + p.age / 0.5) * Math.min(1, (1 - u) / 0.7);
      const g = Math.min(1, u / 0.7), w = p.pale * Math.min(1, p.age / 0.9);
      B[q] = p.tone + (p.tone > 1 ? 0 : 0.22 * g + (1.75 - p.tone) * w); B[q + 1] = 0; B[q + 2] = p.seed;
      // The same smoke in more air is thinner.
      B[q + 3] = p.thick * 1.25 * Math.pow(p.r0 / p.e, 0.75) * 2 / (1 + 0.35 * p.torn);
      C[q] = 0; C[q + 1] = 0; C[q + 2] = 0; C[q + 3] = p.age;
    }
    for (const a of this.at4) sendUsed(a, n);
  }
}
