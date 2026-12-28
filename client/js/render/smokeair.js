// The air the smoke is in, and what is in its way.
//
// Smoke used to be carried down the wind and nothing else: a fire forward
// blew aft through the bridge, a screen lay through the ship that made it and a
// burning town's smoke went into the hill behind it. Every puff now asks this
// what the air is doing where it is:
//
//   ships    each class has a field round her: how far every point is from her
//            steel and which way out, off the model she is drawn with. Air comes up to
//            her, turns along her and goes round and over; close behind her
//            upperworks it is slack and curls back. She drags some with her as she goes
//   ashore   hills and standing houses the same, off the ground's own heights
//   the sea  smoke lies on it and never goes in
//   blasts   shove away what was hanging there before, and a big fire then draws
//            the air round it in and up
//   bodies   a shell, an aeroplane: a tunnel through the smoke that closes (see
//            softsmoke.js), and a twist in the air behind it
//
// It is all looks. The simulation's own smoke (laySmoke) knows nothing of it,
// so what hides a ship is where it always was.

import * as THREE from '../../../vendor/three.module.js';
import { landCeiling } from '../../../shared/world.js';
import { solidGround, buildingAt, ruinOf, standingHeight } from '../../../shared/works.js';
import { SMOKE_U, VOIDS } from './softsmoke.js';

const clamp = (v, a, b) => (v < a ? a : v > b ? b : v);

// ---- a ship's field ------------------------------------------------------------

/** Room round her that the field covers, in cells. */
const PAD = 6;

/**
 * How far every point round a shape of heights is from it: `top[k * nx + i]`
 * over a cell of plan, -Infinity where there is nothing. Under nought is
 * inside. A generator: the biggest ship is some 60,000 cells.
 */
export function* fieldOf(top, nx, nz, cell, x0, z0, y0) {
  let high = y0;
  for (const t of top) if (t > high) high = t;
  const X = nx + 2 * PAD, Z = nz + 2 * PAD, Y = Math.ceil((high - y0) / cell) + PAD, N = X * Y * Z;
  const solid = new Uint8Array(N);
  for (let k = 0; k < nz; k++) for (let i = 0; i < nx; i++) {
    const n = Math.min(Y, Math.round((top[k * nx + i] - y0) / cell));
    for (let j = 0; j < n; j++) solid[((k + PAD) * Y + j) * X + i + PAD] = 1;
  }
  yield;
  // Distances passed on from neighbour to neighbour, once each way: outside
  // to her steel, inside to the open.
  const near = [];
  for (let c = -1; c <= 0; c++) for (let b = -1; b <= 1; b++) for (let a = -1; a <= 1; a++) {
    if (c < 0 || b < 0 || (b === 0 && a < 0)) near.push([a, b, c, Math.hypot(a, b, c)]);
  }
  const run = function* (want) {
    const D = new Float32Array(N).fill(1e3);
    for (let n = 0; n < N; n++) if (solid[n] === want) D[n] = 0;
    for (const s of [1, -1]) {
      for (let q = 0; q < Z; q++) {
        const k = s > 0 ? q : Z - 1 - q;
        for (let r = 0; r < Y; r++) {
          const j = s > 0 ? r : Y - 1 - r;
          for (let p = 0; p < X; p++) {
            const i = s > 0 ? p : X - 1 - p, n = (k * Y + j) * X + i;
            let d = D[n];
            if (d === 0) continue;
            for (const [a, b, c, w] of near) {
              const u = i + a * s, v = j + b * s, t = k + c * s;
              if (u < 0 || v < 0 || t < 0 || u >= X || v >= Y || t >= Z) continue;
              const e = D[(t * Y + v) * X + u] + w;
              if (e < d) d = e;
            }
            D[n] = d;
          }
        }
        if (q % 6 === 0) yield;
      }
    }
    return D;
  };
  const out = yield* run(1), into = yield* run(0);
  const d = new Float32Array(N);
  for (let n = 0; n < N; n++) d[n] = (solid[n] ? 0.5 - into[n] : out[n] - 0.5) * cell;
  return { d, X, Y, Z, cell, x0: x0 - PAD * cell, y0, z0: z0 - PAD * cell, high };
}

/** The field at a point: `out` is [distance, and the way out as three], or null off the edge of it. */
export function sampleField(F, x, y, z, out) {
  const u = (x - F.x0) / F.cell - 0.5, w = (z - F.z0) / F.cell - 0.5;
  // Under the bottom of it is as good as at the bottom.
  const v = Math.max(0, (y - F.y0) / F.cell - 0.5);
  if (u < 0 || w < 0 || u >= F.X - 1 || w >= F.Z - 1 || v >= F.Y - 1) return null;
  const i = u | 0, j = v | 0, k = w | 0, a = u - i, b = v - j, c = w - k, D = F.d;
  const n = (k * F.Y + j) * F.X + i, m = n + F.X, p = n + F.X * F.Y, q = p + F.X;
  const d000 = D[n], d100 = D[n + 1], d010 = D[m], d110 = D[m + 1], d001 = D[p], d101 = D[p + 1], d011 = D[q], d111 = D[q + 1];
  const a0 = 1 - a, b0 = 1 - b, c0 = 1 - c;
  const e00 = d000 * a0 + d100 * a, e10 = d010 * a0 + d110 * a, e01 = d001 * a0 + d101 * a, e11 = d011 * a0 + d111 * a;
  const gx = ((d100 - d000) * b0 + (d110 - d010) * b) * c0 + ((d101 - d001) * b0 + (d111 - d011) * b) * c;
  const gy = (e10 - e00) * c0 + (e11 - e01) * c, gz = (e01 - e00) * b0 + (e11 - e10) * b;
  const l = Math.hypot(gx, gy, gz);
  out[0] = (e00 * b0 + e10 * b) * c0 + (e01 * b0 + e11 * b) * c;
  if (l < 1e-4) { out[1] = 0; out[2] = 1; out[3] = 0; } else { out[1] = gx / l; out[2] = gy / l; out[3] = gz / l; }
  return out;
}

/**
 * How high she stands over each cell of her plan, off the plating she is drawn
 * with: the highest level at which there is deck or roof enough to cover near half
 * the cell. So her masts, rails and wires stop nothing.
 */
export function* topsOf(group, length, beam) {
  const cell = clamp(length / 90, 1.4, 3);
  const nx = Math.ceil((beam * 1.35 + 2) / cell), nz = Math.ceil((length * 1.06 + 2) / cell);
  const x0 = -nx * cell / 2, z0 = -nz * cell / 2, y0 = 0, STEP = 1, NY = 70;
  const area = new Float32Array(nx * nz * NY);
  const inv = new THREE.Matrix4().copy(group.matrixWorld).invert(), M = new THREE.Matrix4();
  const meshes = [];
  group.traverse((o) => {
    const m = o.material;
    if (!o.isMesh || o.isInstancedMesh || o.isSkinnedMesh || !o.geometry?.attributes?.position || !m) return;
    const f = Array.isArray(m) ? m[0] : m;
    if (!f || f.transparent || f.isShaderMaterial || f.isMeshBasicMaterial) return;
    meshes.push(o);
  });
  let seen = 0;
  for (const o of meshes) {
    const P = o.geometry.attributes.position, I = o.geometry.index;
    if (!P.count || !(P.array || P.data?.array)?.length) continue;
    M.multiplyMatrices(inv, o.matrixWorld);
    const e = M.elements, n = I && I.array.length ? I.count : P.count, v = new Float64Array(9);
    for (let t = 0; t + 2 < n; t += 3) {
      if (++seen % 4000 === 0) yield;
      for (let c = 0; c < 3; c++) {
        const q = I ? I.getX(t + c) : t + c, x = P.getX(q), y = P.getY(q), z = P.getZ(q);
        v[c * 3] = e[0] * x + e[4] * y + e[8] * z + e[12];
        v[c * 3 + 1] = e[1] * x + e[5] * y + e[9] * z + e[13];
        v[c * 3 + 2] = e[2] * x + e[6] * y + e[10] * z + e[14];
      }
      const ax = v[3] - v[0], az = v[5] - v[2], bx = v[6] - v[0], bz = v[8] - v[2];
      const flat = Math.abs(ax * bz - az * bx) / 2;
      if (flat < 1e-4) continue;
      // Wide ones shared out over the cells they cover.
      const wide = Math.max(Math.abs(ax), Math.abs(az), Math.abs(bx), Math.abs(bz), Math.abs(ax - bx), Math.abs(az - bz));
      const m = Math.min(40, Math.max(1, Math.ceil(wide / (cell * 0.6)))), share = flat / (m * m);
      for (let a = 0; a < m; a++) for (let b = 0; b < m; b++) {
        let s = (a + 1 / 3) / m, r = (b + 1 / 3) / m;
        if (s + r > 1) { s = 1 - s; r = 1 - r; }
        const x = v[0] + ax * s + bx * r, z = v[2] + az * s + bz * r, y = v[1] + (v[4] - v[1]) * s + (v[7] - v[1]) * r;
        const i = Math.floor((x - x0) / cell), k = Math.floor((z - z0) / cell), j = Math.floor((y - y0) / STEP);
        if (i < 0 || k < 0 || j < 0 || i >= nx || k >= nz || j >= NY) continue;
        area[(k * nx + i) * NY + j] += share;
      }
    }
  }
  const top = new Float32Array(nx * nz).fill(-Infinity), need = cell * cell * 0.45;
  for (let q = 0; q < nx * nz; q++) {
    let sum = 0;
    for (let j = NY - 1; j >= 0; j--) if ((sum += area[q * NY + j]) >= need) { top[q] = y0 + (j + 0.5) * STEP; break; }
  }
  return { top, nx, nz, cell, x0, z0, y0 };
}

// ---- the air ---------------------------------------------------------------------

/** How big the middle of a puff is that nothing solid is let into: a share of it, and metres at most. */
const CORE = 0.42, CORE_MAX = 11;
/** How fine the smoke is filed, to ask quickly whether there is any about. */
const CELL = 64;
const key = (i, j, k) => (i + 2048) * 16777216 + (k + 2048) * 4096 + (j + 64);

const S = [0, 0, 0, 0], V = new THREE.Vector3();

export class SmokeAir {
  /**
   * @param o.ships  () => the ships' views
   * @param o.world  the battle's, for the land and the towns on it
   */
  constructor({ ships = null, world = null } = {}) {
    this.ships = ships;
    this.world = world;
    this.ashore = !!world && !!(world.land?.length || world.islands?.length);
    this.time = 0;
    this.dt = 0;
    this.hulls = [];
    this.was = new Map();      // a view: where she was, and how she goes
    this.wind = { x: 0, z: 0 };   // (a funnel may smoke before the first `begin`)
    this.fields = new Map();   // a class: her field, or null while it is being worked out
    this.job = null;
    this.kicks = []; this.coming = [];
    this.draws = [];
    this.voids = [];
    this.bodies = new Map();
    this.about = new Set(); this.filing = new Set();
    this.turn = 0;
  }

  /** The start of a frame, before any smoke is moved. */
  begin(dt, eye = null, wind = null) {
    this.time += dt;
    this.dt = dt;
    this.turn++;
    this.wind = wind || this.wind || { x: 0, z: 0 };
    // What went off since the last one is felt in this one.
    const k = this.kicks; k.length = 0; this.kicks = this.coming; this.coming = k;
    const a = this.about; a.clear(); this.about = this.filing; this.filing = a;
    for (let i = this.draws.length - 1; i >= 0; i--) if ((this.draws[i].age += dt) > this.draws[i].life) this.draws.splice(i, 1);
    this.pose(dt, eye);
    this.work(1.2);
    this.age(dt);
  }

  /** Where every ship near enough to matter lies, and how fast she goes. */
  pose(dt, eye) {
    const H = this.hulls;
    H.length = 0;
    if (!this.ships) return;
    let want = null, near = Infinity;
    for (const v of this.ships()) {
      const g = v.group, cls = v.cls;
      if (!g || !g.visible || !cls?.hull || cls.monster || v.rupture || (v.depth || 0) > 3) continue;
      const p = g.position, d = eye ? Math.hypot(p.x - eye.x, p.z - eye.z) : 0;
      if (d > 6000) continue;
      let w = this.was.get(v);
      if (!w) this.was.set(v, w = { x: p.x, z: p.z, vx: 0, vz: 0, seen: 0, inv: new THREE.Matrix4(), F: null });
      w.seen = this.time;
      if (dt > 1e-4) {
        const vx = (p.x - w.x) / dt, vz = (p.z - w.z) / dt, s = Math.min(1, dt * 4);
        // (Put somewhere else at a stroke is not steaming there.)
        if (Math.hypot(vx, vz) < 60) { w.vx += (vx - w.vx) * s; w.vz += (vz - w.vz) * s; }
        w.x = p.x; w.z = p.z;
      }
      const F = this.fields.get(cls.id);
      if (F === undefined) { if (!v.standIn && d < near) { near = d; want = v; } continue; }
      if (!F) continue;
      g.updateWorldMatrix(true, false);
      w.inv.copy(g.matrixWorld).invert();
      w.m = g.matrixWorld.elements; w.F = F; w.px = p.x; w.pz = p.z; w.py = p.y;
      w.r = cls.hull.length * 0.55 + PAD * F.cell;
      H.push(w);
    }
    if (want && !this.job) {
      const { id, hull } = want.cls;
      this.fields.set(id, null);
      const g = want.group;
      this.job = { id, run: (function* build() {
        const T = yield* topsOf(g, hull.length, hull.flightDeck ? Math.max(hull.beam, hull.flightDeck.beam || hull.beam * 1.4) : hull.beam);
        return yield* fieldOf(T.top, T.nx, T.nz, T.cell, T.x0, T.z0, T.y0);
      })() };
    }
    if (this.turn % 300 === 0) for (const [v, w] of this.was) if (this.time - w.seen > 5) this.was.delete(v);
  }

  /** A few ms of whatever field is being worked out. */
  work(ms = Infinity) {
    const J = this.job;
    if (!J) return;
    const until = performance.now() + ms;
    try {
      do {
        const r = J.run.next();
        if (r.done) { this.fields.set(J.id, r.value); this.job = null; return; }
      } while (performance.now() < until);
    } catch (e) { console.warn('smoke field', J.id, e); this.job = null; }
  }

  /** How much more wind there is up there than on the water. */
  shear(y) { return clamp(Math.pow((Math.max(0, y) + 3) / 22, 0.13), 0.78, 1.35); }

  /**
   * What the air does to one puff this frame. `p` has x, y, z and vx, vy, vz (which are
   * changed); `r` is half how wide it is, `age` how old. `oy` is how far its
   * middle is over p.y; `give` how readily it goes (1 for smoke, less for
   * what is still a fireball). `p.torn` counts what has torn at it: it is thinner for it, and
   * `p.wide` how much wider going round things has made it.
   */
  feel(p, r, dt, age, oy = 0, give = 1) {
    if (!(dt > 0) || !Number.isFinite(p.x + p.y + p.z)) return;
    const y = p.y + oy, core = Math.min(CORE_MAX, r * CORE) * (0.4 + 0.6 * give);
    if (r > 2) this.filing.add(key(Math.floor(p.x / CELL), Math.floor(y / CELL), Math.floor(p.z / CELL)));
    if (age > 0.25) {
      for (const k of this.kicks) {
        const dx = p.x - k.x, dy = y - k.y, dz = p.z - k.z, d = Math.hypot(dx, dy, dz), R = k.r + r * 0.4;
        if (d >= R) continue;
        // The bigger it is against the blast, the less of it is shoved.
        const f = (1 - d / R) ** 2 * k.v * give / (1 + 0.6 * r / k.r), l = Math.max(d, 0.5);
        p.vx += (dx / l) * f; p.vy += (dy / l) * f * 0.7 + f * 0.12; p.vz += (dz / l) * f;
        p.torn = Math.min(2.5, (p.torn || 0) + f * 0.02);
      }
      for (const q of this.draws) {
        const dx = p.x - q.x, dz = p.z - q.z, d = Math.hypot(dx, dz), R = q.w * 3;
        if (d >= R || d < 1 || y > q.y + q.w * 4) continue;
        // In along the ground to the foot of it, and up in the middle.
        const f = (1 - d / R) * Math.sqrt(q.w) * (1 - q.age / q.life) * dt * give;
        p.vx -= (dx / d) * f * 1.6; p.vz -= (dz / d) * f * 1.6; p.vy += f * Math.max(0, 1 - d / q.w) * 2;
      }
      for (const w of this.voids) if (w.twist && w.age < 0.5) this.twist(p, y, r, w, dt * give);
    }
    let rough = 0;
    for (const h of this.hulls) {
      const dx = p.x - h.px, dz = p.z - h.pz, R = h.r + core;
      if (dx * dx + dz * dz > R * R || y > h.py + h.F.high + 30) continue;
      V.set(p.x, y, p.z).applyMatrix4(h.inv);
      if (!sampleField(h.F, V.x, V.y, V.z, S)) continue;
      const m = h.m, a = S[1], b = S[2], c = S[3];
      rough = Math.max(rough, this.meet(p, core, S[0], m[0] * a + m[4] * b + m[8] * c, m[1] * a + m[5] * b + m[9] * c, m[2] * a + m[6] * b + m[10] * c, h.vx, h.vz, dt, give, h.px, h.pz, h.r));
    }
    if (this.ashore) rough = Math.max(rough, this.land(p, y, core, dt, give));
    // What has been round something is broken up by it, and wider and thinner after:
    // so a plume is not left in pieces where some of it was held up and some was not.
    if (rough > 0) p.wide = Math.min(1.7, (p.wide || 1) + rough * 0.45 * dt * give);
    // On the water it lies, and spreads.
    const low = core * 0.35;
    if (y < low && p.vy < 0) { const s = Math.hypot(p.vx, p.vz) || 1, k = 1 + 0.25 * Math.min(1, -p.vy / s); p.vx *= k; p.vz *= k; p.vy = 0; }
    // And it is never carried along dead straight: eddies, broad ones and
    // small, more of them round anything the wind has had to go round.
    const W = this.wind, A = give * (0.10 * Math.hypot(W.x, W.z) + 0.25) * (1 + 2.2 * rough), T = this.time, s = 1 / (14 + r);
    const u = p.x * s, v = y * s, w = p.z * s;
    p.x += A * dt * (Math.sin(v * 1.7 + T * 0.43) + Math.cos(w * 1.3 - T * 0.31));
    p.z += A * dt * (Math.sin(u * 1.5 - T * 0.37) + Math.cos(v * 1.9 + T * 0.29));
    p.y += A * dt * 0.6 * (Math.sin(w * 1.6 + T * 0.41) + Math.cos(u * 1.4 + T * 0.35)) * Math.min(1, Math.max(0, y) / (core + 1));
  }

  /**
   * One puff against one solid thing: `d` metres from it, (nx, ny, nz) the way
   * out, and it going (hx, hz), its middle at (cx, cz) and `half` as long as it is. Answers how broken the air is there, 0 to 1.
   */
  meet(p, core, d, nx, ny, nz, hx, hz, dt, give, cx, cz, half) {
    const reach = core * 1.6 + 3;
    if (d >= core + reach) return 0;
    let k = clamp((core + reach - d) / reach, 0, 1);
    k = k * k * (3 - 2 * k) * give;
    let ux = p.vx - hx, uy = p.vy, uz = p.vz - hz;
    const un = ux * nx + uy * ny + uz * nz, was = Math.hypot(ux, uy, uz);
    if (un < 0) {
      // Coming at it: turned along it, and going round it no slower than it came.
      ux -= nx * un * k; uy -= ny * un * k; uz -= nz * un * k;
      const now = Math.hypot(ux, uy, uz);
      const e = 1 + (Math.min(1.6, (was * 0.9) / Math.max(now, 0.1)) - 1) * k;
      if (e > 1) { ux *= e; uy *= e; uz *= e; }
    } else {
      // In the lee of a wall it is slack: held back, curling in and down.
      const wall = (1 - Math.abs(ny)) * k, hold = Math.exp(-0.7 * wall * dt);
      ux *= hold; uz *= hold;
      ux -= nx * wall * was * 0.5 * dt; uz -= nz * wall * was * 0.5 * dt; uy -= wall * Math.min(3, was * 0.3) * dt;
    }
    // The wind that is stopped there piles up and gets away along it: over the
    // top, and to the nearer end. Without this what comes square at a wall
    // would hang on it for good.
    const W = this.wind, press = -((W.x - hx) * nx + (W.z - hz) * nz) * this.shear(p.y);
    if (press > 0.2) {
      let tx = -nz, tz = nx;
      const l = Math.hypot(tx, tz) || 1, on = ((p.x - cx) * tx + (p.z - cz) * tz) / l;
      const s = (on < 0 ? -1 : 1) * Math.min(1, 0.25 + Math.abs(on) / half) / l;
      tx *= s; tz *= s;
      // (Up along the slope of it, not off it.)
      let ty = 0.75; const o = ty * ny; tx -= nx * o; tz -= nz * o; ty -= ny * o;
      const q = Math.hypot(tx, ty, tz) || 1, want = press * 0.9 * k, has = (ux * tx + uy * ty + uz * tz) / q;
      if (has < want) { const g = (want - has) * Math.min(1, dt * 2.2) / q; ux += tx * g; uy += ty * g; uz += tz * g; }
    }
    // And what is against it goes along with it a little.
    const drag = Math.exp(-0.35 * k * dt);
    p.vx = hx + ux * drag; p.vy = uy; p.vz = hz + uz * drag;
    if (d < core) {
      // In it: eased out, faster the deeper it is, never put out at a stroke.
      const o = Math.min((core - d) * Math.min(1, dt * 5 * give), (6 + was) * dt);
      p.x += nx * o; p.y += ny * o; p.z += nz * o;
    }
    return k * Math.min(1, was / 8);
  }

  /** How high what is solid stands at a point ashore: the ground, or the roof of a house. */
  height(x, z) {
    const W = this.world, g = solidGround(W, x, z);
    if (g <= 0 || !W.works?.cities?.length) return g;
    const b = buildingAt(W, x, z);
    return b ? g + standingHeight(b, ruinOf(W, b.id)) : g;
  }

  /** Hills and houses. Looked at a few times a second for each puff, by turns. */
  land(p, y, core, dt, give) {
    const G = p.gnd || (p.gnd = { n: (Math.random() * 9) | 0, d: Infinity, x: 0, y: 1, z: 0 });
    if (--G.n <= 0) {
      G.n = 9;
      G.d = Infinity;
      if (this.ceiling === undefined || this.turn % 600 === 0) this.ceiling = landCeiling(this.world) + 30;
      if (y < this.ceiling + core) {
        const e = core + 4, h = this.height(p.x, p.z);
        let nx = 0, nz = 0, side = Infinity;
        for (const [a, b] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) {
          const q = this.height(p.x + a * e, p.z + b * e) - y;
          if (q > 0) { nx -= a * Math.min(1, q / e); nz -= b * Math.min(1, q / e); side = e * 0.7; }
        }
        const up = h > 0 ? y - h : Infinity;
        if (up < core * 3 + 6 || side < Infinity) {
          const l = Math.hypot(nx, nz);
          // Against a wall it is the wall that turns it, over a slope the slope.
          const uy = up < core * 3 + 6 ? clamp(1 - up / (core * 3 + 6), 0.25, 1) : 0.3, q = Math.hypot(l, uy);
          G.x = nx / q; G.y = uy / q; G.z = nz / q; G.d = Math.min(side, up); G.h = up <= side ? h : null;
        }
      }
    }
    if (G.d === Infinity) return 0;
    return this.meet(p, core, G.h === null ? G.d : y - G.h, G.x, G.y, G.z, 0, 0, dt, give, p.x + Math.sin(p.z * 0.02) * 20, p.z + Math.cos(p.x * 0.02) * 20, 60);
  }

  /** The twist left in the air behind an aeroplane or a shell: round the way it went, and after it. */
  twist(p, y, r, w, dt) {
    const sx = w.bx - w.ax, sy = w.by - w.ay, sz = w.bz - w.az, ss = sx * sx + sy * sy + sz * sz;
    if (ss < 1) return;
    const u = clamp(((p.x - w.ax) * sx + (y - w.ay) * sy + (p.z - w.az) * sz) / ss, 0, 1);
    const dx = p.x - w.ax - sx * u, dy = y - w.ay - sy * u, dz = p.z - w.az - sz * u, d = Math.hypot(dx, dy, dz), R = w.r0 * 3 + r * 0.5;
    if (d >= R) return;
    const l = Math.sqrt(ss), f = (1 - d / R) * w.twist * dt / (1 + r / (w.r0 * 4)), q = Math.max(d, 1);
    p.vx += (sx / l) * f + ((sy * dz - sz * dy) / (l * q)) * f;
    p.vy += (sy / l) * f + ((sz * dx - sx * dz) / (l * q)) * f - f * 0.5;
    p.vz += (sz / l) * f + ((sx * dy - sy * dx) / (l * q)) * f;
    p.torn = Math.min(2.5, (p.torn || 0) + f * 0.05);
  }

  // ---- what stirs it ----------------------------------------------------------------

  /** Whether there was smoke about a point last frame. */
  near(x, y, z) {
    if (!this.about.size) return false;
    const i = Math.floor(x / CELL), j = Math.floor(y / CELL), k = Math.floor(z / CELL);
    for (let a = -1; a <= 1; a++) for (let b = -1; b <= 1; b++) for (let c = -1; c <= 1; c++) if (this.about.has(key(i + a, j + b, k + c))) return true;
    return false;
  }

  /**
   * A blast: what hangs within `r` metres is shoved off at up to `v` metres a
   * second, and there is a hole where it was. `draw` seconds of the air being
   * drawn in after, for one that burns.
   */
  kick(x, y, z, r, v, { draw = 0, hole = 0.55 } = {}) {
    if (!Number.isFinite(x + y + z) || !(r > 0)) return;
    if (this.coming.length < 24) this.coming.push({ x, y, z, r, v });
    if (draw && this.draws.length < 6) this.draws.push({ x, y, z, w: r * 0.5, age: 0, life: draw });
    if (hole && this.near(x, y, z)) this.void({ ax: x, ay: y, az: z, bx: x, by: y + 0.1, bz: z, r0: r * hole, grow: r * 0.25, life: 1.2 + Math.sqrt(r) * 0.45, k: 1, twist: 0 });
  }

  void(w) {
    w.age = 0;
    if (this.voids.length >= VOIDS) {
      // The one most nearly closed makes way.
      let q = 0;
      this.voids.forEach((o, i) => { if (o.age / o.life > this.voids[q].age / this.voids[q].life) q = i; });
      if (this.voids[q].age / this.voids[q].life < 0.15) return null;
      this.voids.splice(q, 1);
    }
    this.voids.push(w);
    return w;
  }

  /**
   * Something going through the air: call every frame with where it is.
   * `id` says which; `r` is how wide a way it makes; `twist` how hard it stirs.
   */
  through(id, x, y, z, r, twist = 8) {
    let b = this.bodies.get(id);
    if (!b) { this.bodies.set(id, b = { x, y, z, seen: this.time, w: null }); return; }
    b.seen = this.time;
    const d = Math.hypot(x - b.x, y - b.y, z - b.z);
    if (d < 0.5) return;
    if (d > 400 || !this.near(x, y, z)) { b.x = x; b.y = y; b.z = z; b.w = null; return; }
    let w = b.w;
    if (w && this.voids.includes(w)) {
      // One length of pipe as long as it goes straight, and not for ever.
      const sx = w.bx - w.ax, sy = w.by - w.ay, sz = w.bz - w.az, l = Math.hypot(sx, sy, sz);
      const on = ((x - b.x) * sx + (y - b.y) * sy + (z - b.z) * sz) / (d * Math.max(l, 1e-3));
      if (on < 0.985 || l > 40 * r) w = null;
      else { w.bx = x; w.by = y; w.bz = z; w.age = Math.min(w.age, 0.15 * w.life); }
    } else w = null;
    if (!w) w = this.void({ ax: b.x, ay: b.y, az: b.z, bx: x, by: y, bz: z, r0: r, grow: r * 0.9, life: 2.2 + 0.35 * r, k: 1, twist });
    b.w = w; b.x = x; b.y = y; b.z = z;
  }

  /** The holes: opening, going down the wind, closing. */
  age(dt) {
    const U = SMOKE_U, W = this.wind;
    for (let i = this.voids.length - 1; i >= 0; i--) {
      const w = this.voids[i];
      w.age += dt;
      if (w.age >= w.life) { this.voids.splice(i, 1); continue; }
      const k = this.shear(w.ay) * dt;
      w.ax += W.x * k; w.bx += W.x * k; w.az += W.z * k; w.bz += W.z * k;
    }
    this.voids.forEach((w, i) => {
      // (It closes by filling in from its sides. A bank is so thick that a
      // hole which only faded would never be seen through at all.)
      const u = w.age / w.life, r = (w.r0 + w.grow * Math.sqrt(w.age)) * Math.sqrt(1 - u * u);
      U.uVoidA.value[i].set(w.ax, w.ay, w.az, r);
      U.uVoidB.value[i].set(w.bx, w.by, w.bz, w.k * Math.min(1, w.age / 0.05 + 0.3) * Math.min(1, (1 - u) * 2.5));
      U.uVoidT.value[i] = w.age;
    });
    U.uVoidN.value = this.voids.length;
    if (this.turn % 120 === 0) for (const [id, b] of this.bodies) if (this.time - b.seen > 1) this.bodies.delete(id);
  }

  dispose() {
    this.voids.length = 0;
    SMOKE_U.uVoidN.value = 0;
    this.hulls.length = 0;
    this.was.clear(); this.fields.clear(); this.bodies.clear();
    this.job = null; this.ships = null; this.world = null;
  }
}
