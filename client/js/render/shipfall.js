// What is left standing on nothing, falls.
//
// Holes used to be the end of it. A shell took a piece out of the side of her
// bridge, then another, then a bomb took the deck under her director, and what
// was above them stayed exactly where it had been: a rangefinder and half a
// platform hanging in the air over a hole, the top of a mast standing on
// nothing. Steel does not do that. Cut through what holds it up and it comes
// down -- drops through the hole, or, held on one side still, leans, tears
// the last of its plating and goes over, and lands on her deck with a crash,
// buckled where it hit, or goes over the side into the sea.
//
// So after she is hit, a little at a time over the next few frames, her
// upperworks are walked corner to shared corner (see Plating.cornerIds) to
// find what is still joined to what. Each piece of her that was one piece
// when the battle began had a foot -- the lowest part of it, where it stood on
// her -- and a piece of it that has been cut off from its foot is standing on
// nothing. And a separate thing standing on her (a mast stepped on a bridge
// roof, a boat on its chocks) that had her under its foot and no longer has
// is standing on nothing too. Either way it is cut out of her -- the very
// triangles, in her own paint, crumpled as she was -- and handed to gravity.
//
// What falls is a rigid body of her own steel, in her own frame while it is
// on her (her decks are what it lands on; her heel and her trim are the slope
// it slides down) and in the world's once it goes over the side: real mass and
// inertia off its own plate, contacts at its corners against whatever of her
// is under them, a little bounce and a lot of friction, as steel on steel has.
// It falls over about the edge that still holds it, it lands, it buckles where
// it lands -- a tall thing kinks -- and it lies there, or slides off her and
// goes down.

import * as THREE from '../../../vendor/three.module.js';
import { NumMap } from './nummap.js';
import { inRing, LIP } from './plating.js';
import { showWhenReady } from './warmgate.js';
import { vnoise } from './crumple.js';

const G = 9.81;
/** The side of a cell her upperworks are laid out in, metres. */
const CELL = 0.6;
/** How far steel reaches out sideways from what stands under it, cells. */
const REACH = 9;
/** Plate narrower than this (metres) is a wire or a rod: it holds nothing up. */
const WIRE = 0.07;
/** Pieces bigger than this are her, not a piece of her: they stay. */
const MAX_TRIS = 60000;
/** How much work a frame, milliseconds. */
const BUDGET = 2.5;
/** How long after a hit before she is looked over, seconds (holes come in salvos). */
const SETTLE = 0.25;
/** Steel on steel. */
const BOUNCE = 0.12;
const GRIP = 0.6;
/** Pieces of her falling at once on one ship, before the rest wait. */
const AWAKE = 16;
/** And how many she keeps lying about at all. */
const KEEP = 48;

const TV = new THREE.Vector3();
const TQ = new THREE.Quaternion();
const TM = new THREE.Matrix4();
const M3 = new THREE.Matrix3();
const M3B = new THREE.Matrix3();

/** What is left of this frame's looking over, shared by every ship (see `frame`); all each wants where no battle sets it. */
let share = Infinity;

export class ShipFall {
  constructor(view) {
    this.view = view;
    this.snap = null;
    this.zones = [];
    this.wait = -1;
    this.job = null;
    this.bodies = [];
    this.vox = null;
    /** Milliseconds spent looking her over, all told (for measuring). */
    this.spent = 0;
  }

  get plating() { return this.view.plating; }

  /** A new frame: this many milliseconds of looking over between all the ships that want it. */
  static frame(ms = BUDGET) { share = ms; }

  /** Whether this frame's share of the work is done. */
  due() { return performance.now() > this.deadline; }

  /** Before she is first opened: how she was joined up, taken while it still can be. */
  before() {
    const P = this.plating;
    if (!P || this.vox || this.snap) return;
    this.snap = P.parts.map((p) => p.idx.array.slice());
  }

  /** She has been opened here: look her over shortly. */
  poke(x, y, z, r) {
    if (!this.plating) return;
    this.before();
    this.zones.push([x, y, z, r]);
    if (this.wait < 0 && !this.job) this.wait = SETTLE;
  }

  step(dt) {
    const v = this.view;
    if (v.rupture || v.halves || !v.group.parent) {
      this.job = null;
    } else {
      if (this.wait >= 0) {
        this.wait -= dt;
        if (this.wait < 0 && !this.job) this.job = this.check();
      }
      // (Not while a blow to her is being worked out: her plate is about to change.)
      if (this.job && share > 0 && !(this.view.crumple && this.view.crumple.job)) {
        const t0 = performance.now(), most = Math.min(BUDGET, share);
        this.deadline = t0 + most;
        try {
          while (performance.now() - t0 < most) {
            if (this.job.next().done) {
              this.job = null;
              if (this.zones.length) this.wait = SETTLE;
              break;
            }
          }
        } catch (e) {
          // A look over her that went wrong is not worth a battle.
          console.warn('shipfall', e);
          this.job = null;
        }
        this.spent += performance.now() - t0;
        share -= performance.now() - t0;
      }
    }
    if (this.bodies.length) this.stepBodies(Math.min(dt, 1 / 30));
  }

  // ------------------------------------------------------------ the look ---
  //
  // Her models are seldom one welded skin: a tower is a stack of boxes, a
  // platform is a plate with its rails and its guns set on it, none of them
  // sharing a corner with the next. So what holds what up is not read off
  // which corners are shared but off where her steel is: her upperworks are
  // laid out in cells (CELL a side) -- a cell is full while any piece of her
  // plating passes through it -- and her support is flooded up from her deck
  // through full cells that touch. A full cell the flood cannot reach any
  // more is standing on nothing.

  /** The cells, laid out once, off her plating as it was before she was first opened. */
  *baseline() {
    const P = this.plating;
    const view = this.view;
    const low = (view.deckY || 4) - 0.8;
    const index = new NumMap(16384);
    const cx = [], cy = [], cz = [];
    const cellAt = (x, y, z) => {
      const ix = Math.floor(x / CELL), iy = Math.floor(y / CELL), iz = Math.floor(z / CELL);
      const k = ((ix + 2048) * 4096 + (iy + 2048)) * 4096 + (iz + 2048);
      let c = index.get(k);
      if (c === undefined) { c = cx.length; index.set(k, c); cx.push(ix); cy.push(iy); cz.push(iz); }
      return c;
    };
    const starts = [], lists = [], live = [], weaks = [];
    let k = 0;
    for (let pi = 0; pi < P.parts.length; pi++) {
      const part = P.parts[pi];
      const sa = this.snap ? this.snap[pi] : part.idx.array;
      const pa = part.mesh.geometry.attributes.position.array;
      const count = part.count;      // (it goes on over several frames)
      const start = new Int32Array(count + 1);
      const list = [];
      const on = new Uint8Array(count);
      const weak = new Uint8Array(count);
      for (let t = 0; t < count; t++) {
        start[t] = list.length;
        if ((++k & 255) === 0 && this.due()) yield;
        const o = t * 3;
        if (part.cent[o + 1] < low) continue;
        // (Triangles her plating was cut into since are read as they are.)
        const ix = o + 2 < sa.length ? sa : part.idx.array;
        const A = ix[o] * 3, B = ix[o + 1] * 3, C = ix[o + 2] * 3;
        if (A === B && A === C) continue;
        // Every cell it passes through: points laid over it no further apart
        // than a cell.
        const e = Math.max(
          Math.hypot(pa[B] - pa[A], pa[B + 1] - pa[A + 1], pa[B + 2] - pa[A + 2]),
          Math.hypot(pa[C] - pa[B], pa[C + 1] - pa[B + 1], pa[C + 2] - pa[B + 2]),
          Math.hypot(pa[A] - pa[C], pa[A + 1] - pa[C + 1], pa[A + 2] - pa[C + 2]));
        const n = Math.min(24, Math.max(1, Math.ceil(e / CELL)));
        // A wire, a rail, a thin rod: no width to carry anything. It goes
        // with what it is made fast to, and holds nothing up.
        {
          const ux = pa[B] - pa[A], uy = pa[B + 1] - pa[A + 1], uz = pa[B + 2] - pa[A + 2];
          const vx = pa[C] - pa[A], vy = pa[C + 1] - pa[A + 1], vz = pa[C + 2] - pa[A + 2];
          const area2 = Math.hypot(uy * vz - uz * vy, uz * vx - ux * vz, ux * vy - uy * vx);
          if (area2 / Math.max(e, 1e-6) < WIRE) weak[t] = 1;
        }
        const from = list.length;
        for (let i = 0; i <= n; i++) {
          for (let j = 0; j <= n - i; j++) {
            const u = i / n, v = j / n, w = 1 - u - v;
            const c = cellAt(pa[A] * u + pa[B] * v + pa[C] * w, pa[A + 1] * u + pa[B + 1] * v + pa[C + 1] * w,
              pa[A + 2] * u + pa[B + 2] * v + pa[C + 2] * w);
            let dup = false;
            for (let q = from; q < list.length; q++) if (list[q] === c) { dup = true; break; }
            if (!dup) list.push(c);
          }
        }
        on[t] = 1;
      }
      start[count] = list.length;
      starts.push(start);
      lists.push(Int32Array.from(list));
      live.push(on);
      weaks.push(weak);
      if (this.due()) yield;
    }
    const N = cx.length;
    // Which cells touch which: all 26 round each.
    const adjStart = new Int32Array(N + 1);
    const adj = [];
    for (let c = 0; c < N; c++) {
      adjStart[c] = adj.length;
      for (let dx = -1; dx <= 1; dx++) for (let dy = -1; dy <= 1; dy++) for (let dz = -1; dz <= 1; dz++) {
        if (!dx && !dy && !dz) continue;
        const kk = ((cx[c] + dx + 2048) * 4096 + (cy[c] + dy + 2048)) * 4096 + (cz[c] + dz + 2048);
        const nb = index.get(kk);
        if (nb !== undefined) adj.push(nb);
      }
      if ((c & 255) === 255 && this.due()) yield;
    }
    adjStart[N] = adj.length;
    // The bottom of it: on her deck, which is held up by her hull.
    const ground = new Uint8Array(N);
    const floor = Math.floor(low / CELL) + 1;
    for (let c = 0; c < N; c++) if (cy[c] <= floor) ground[c] = 1;
    const occ = new Int32Array(N);
    yield;
    for (let pi = 0; pi < P.parts.length; pi++) {
      const st = starts[pi], li = lists[pi], on = live[pi];
      const wk = weaks[pi];
      if (this.due()) yield;
      for (let t = 0; t < on.length; t++) if (on[t] && !wk[t]) for (let q = st[t]; q < st[t + 1]; q++) occ[li[q]]++;
    }
    this.vox = {
      index, cx: Int16Array.from(cx), cy: Int16Array.from(cy), cz: Int16Array.from(cz),
      starts, lists, live, weaks, adjStart, adj: Int32Array.from(adj), ground, occ,
      was: Uint8Array.from(occ, (v) => (v > 0 ? 1 : 0)), held: null, reached: new Uint8Array(N),
      checks: 0,
    };
    // Her gear drawn in meshes of its own (railings and nets cut out of
    // cards, fittings merged by paint): each triangle rides the cell of her
    // plating it stands in or nearest under it.
    this.vox.riders = [];
    const parts = new Set(P.parts.map((q) => q.mesh));
    for (const m of view.group.children) {
      if (!m.isMesh || m.isInstancedMesh || parts.has(m) || m.userData.fallen || !m.geometry.index) continue;
      if (m.name !== 'cards' && !m.userData.mergeKey) continue;
      const geo = m.geometry;
      const pa = geo.attributes.position.array;
      const ia = geo.index.array;
      const tn = ia.length / 3;
      const cell = new Int32Array(tn).fill(-1);
      let any = false;
      for (let t = 0; t < tn; t++) {
        const a = ia[t * 3] * 3, b = ia[t * 3 + 1] * 3, c = ia[t * 3 + 2] * 3;
        const x = (pa[a] + pa[b] + pa[c]) / 3, y = (pa[a + 1] + pa[b + 1] + pa[c + 1]) / 3, z = (pa[a + 2] + pa[b + 2] + pa[c + 2]) / 3;
        if (y < low + CELL) continue;
        const ix = Math.floor(x / CELL), iy = Math.floor(y / CELL), iz = Math.floor(z / CELL);
        search: for (let r = 0; r <= 3; r++) {
          for (let dy = 0; dy >= -r - 1; dy--) for (let dx = -r; dx <= r; dx++) for (let dz = -r; dz <= r; dz++) {
            const k2 = ((ix + dx + 2048) * 4096 + (iy + dy + 2048)) * 4096 + (iz + dz + 2048);
            const cc = index.get(k2);
            if (cc !== undefined) { cell[t] = cc; any = true; break search; }
          }
        }
        if ((++k & 63) === 0 && this.due()) yield;
      }
      if (any) this.vox.riders.push({ mesh: m, cell });
    }
    // What was held up when she was whole: what is not, never was, and is
    // left alone (an aerial drawn a hand off its yard).
    yield* this.flood();
    this.vox.held = this.vox.reached.slice();
    // And what was joined to her at all (an overhang further out than steel
    // holds itself up stays while it is joined, and falls once it is not).
    this.vox.joined = new Uint8Array(this.vox.occ.length);
    yield* this.flood(250, this.vox.joined);
    this.vox.wasJoined = this.vox.joined.slice();
    this.snap = null;
  }

  /**
   * Support flooded up from her deck through full cells: into vox.reached.
   * Steel stands on what is under it, and reaches out sideways only so far
   * (REACH) from a column that stands on her: a tower whose own legs are gone
   * is not held up by the funnel beside it that it touches with one corner.
   */
  *flood(reach = REACH, R = this.vox.reached) {
    const V = this.vox;
    const N = V.occ.length;
    const out = V.out || (V.out = new Uint8Array(N));
    out.fill(255);
    R.fill(0);
    let queue = new Int32Array(Math.max(1024, N));
    let head = 0, tail = 0, len = 0;
    const push = (c) => {
      if (len === queue.length) {
        const q = new Int32Array(queue.length * 2);
        for (let i = 0; i < len; i++) q[i] = queue[(head + i) % queue.length];
        queue = q; head = 0; tail = len;
      }
      queue[tail] = c; tail = (tail + 1) % queue.length; len++;
    };
    for (let c = 0; c < N; c++) if (V.ground[c] && V.occ[c] > 0) { out[c] = 0; R[c] = 1; push(c); }
    const cx = V.cx, cz = V.cz;
    let k = 0;
    while (len) {
      const c = queue[head]; head = (head + 1) % queue.length; len--;
      const h = out[c];
      for (let q = V.adjStart[c]; q < V.adjStart[c + 1]; q++) {
        const nb = V.adj[q];
        if (V.occ[nb] <= 0 || (V.block && V.block[nb])) continue;
        const nh = h + (cx[nb] !== cx[c] || cz[nb] !== cz[c] ? 1 : 0);
        if (nh > reach || nh >= out[nb]) continue;
        out[nb] = nh;
        R[nb] = 1;
        push(nb);
      }
      if ((++k & 63) === 0 && this.due()) yield;
    }
  }

  /** Whether a triangle of her is there now: not taken, not folded away, not inside a hole's cut. */
  alive(part, t, holes) {
    if (part.dead[t]) return false;
    const ia = part.idx.array;
    const o = t * 3;
    if (ia[o] === ia[o + 1] && ia[o] === ia[o + 2]) return false;
    if (holes.length) {
      const x = part.cent[o], y = part.cent[o + 1], z = part.cent[o + 2];
      for (const h of holes) {
        const dx = x - h[0], dy = y - h[1], dz = z - h[2];
        const reach = h[3] * LIP * 1.6 + 1;
        if (dx * dx + dy * dy + dz * dz > reach * reach) continue;
        if (inRing(h, x, y, z)) return false;
      }
    }
    return true;
  }

  /**
   * Her plating cut finer since the cells were laid out (a dent or a tear
   * works on her own plate, cut small where it is bent): each new triangle
   * filed into the cells it passes through, so the plate it was cut from
   * holds up what it did. Cells that were not there are not made: nothing
   * new stands on her that was not standing before.
   */
  *extend(pi) {
    const V = this.vox;
    const part = this.plating.parts[pi];
    const old = V.live[pi].length;
    if (part.count <= old) return;
    const low = (this.view.deckY || 4) - 0.8;
    const pa = part.mesh.geometry.attributes.position.array;
    const ia = part.idx.array;
    // Only what is new is worked out, and put on the end of what there is.
    const count = part.count, base = V.starts[pi][old];
    const start = new Int32Array(count - old + 1), list = [];
    const weak = new Uint8Array(count - old);
    for (let t = old; t < count; t++) {
      start[t - old] = base + list.length;
      if ((t & 255) === 0 && this.due()) yield;
      const o = t * 3;
      if (part.cent[o + 1] < low) continue;
      const A = ia[o] * 3, B = ia[o + 1] * 3, C = ia[o + 2] * 3;
      if (A === B && A === C) continue;
      const e = Math.max(
        Math.hypot(pa[B] - pa[A], pa[B + 1] - pa[A + 1], pa[B + 2] - pa[A + 2]),
        Math.hypot(pa[C] - pa[B], pa[C + 1] - pa[B + 1], pa[C + 2] - pa[B + 2]),
        Math.hypot(pa[A] - pa[C], pa[A + 1] - pa[C + 1], pa[A + 2] - pa[C + 2]));
      const n = Math.min(24, Math.max(1, Math.ceil(e / CELL)));
      const ux = pa[B] - pa[A], uy = pa[B + 1] - pa[A + 1], uz = pa[B + 2] - pa[A + 2];
      const vx = pa[C] - pa[A], vy = pa[C + 1] - pa[A + 1], vz = pa[C + 2] - pa[A + 2];
      if (Math.hypot(uy * vz - uz * vy, uz * vx - ux * vz, ux * vy - uy * vx) / Math.max(e, 1e-6) < WIRE) weak[t - old] = 1;
      const from = list.length;
      for (let i = 0; i <= n; i++) {
        for (let j = 0; j <= n - i; j++) {
          const u = i / n, v = j / n, w = 1 - u - v;
          const x = pa[A] * u + pa[B] * v + pa[C] * w, y = pa[A + 1] * u + pa[B + 1] * v + pa[C + 1] * w;
          const z = pa[A + 2] * u + pa[B + 2] * v + pa[C + 2] * w;
          const k = ((Math.floor(x / CELL) + 2048) * 4096 + (Math.floor(y / CELL) + 2048)) * 4096 + (Math.floor(z / CELL) + 2048);
          const c = V.index.get(k);
          if (c === undefined) continue;
          let dup = false;
          for (let q = from; q < list.length; q++) if (list[q] === c) { dup = true; break; }
          if (!dup) list.push(c);
        }
      }
    }
    start[count - old] = base + list.length;
    const longer = (was, n, add, at) => { const a = new was.constructor(n); a.set(at < was.length ? was.subarray(0, at) : was); a.set(add, at); return a; };
    V.starts[pi] = longer(V.starts[pi], count + 1, start, old);
    V.lists[pi] = longer(V.lists[pi], base + list.length, list, base);
    V.weaks[pi] = longer(V.weaks[pi], count, weak, old);
    V.live[pi] = longer(V.live[pi], count, [], old);
  }

  /** A triangle of her gone (or back): the cells it passes through emptied by it. */
  mark(pi, t, on) {
    const V = this.vox;
    if (V.live[pi][t] === on) return;
    V.live[pi][t] = on;
    if (V.weaks[pi][t]) return;
    const st = V.starts[pi], li = V.lists[pi], d = on ? 1 : -1;
    for (let q = st[t]; q < st[t + 1]; q++) V.occ[li[q]] += d;
  }

  *check() {
    const P = this.plating;
    const view = this.view;
    if (!P) return;
    if (!this.vox) yield* this.baseline();
    const V = this.vox;
    const zones = this.zones;
    this.zones = [];
    const holes = view.holes ? view.holes.list.slice(-24) : [];
    // What has gone since: near where she was hit (and all of her now and
    // then, for what went some other way).
    const full = (++V.checks % 6) === 0;
    let k = 0;
    for (let pi = 0; pi < P.parts.length; pi++) {
      const part = P.parts[pi];
      yield* this.extend(pi);
      const st = V.starts[pi];
      const on = V.live[pi];
      const was = (t) => t < on.length && st[t + 1] > st[t];
      if (full) {
        for (let t = 0; t < part.count; t++) {
          if ((++k & 255) === 0 && this.due()) yield;
          if (!was(t)) continue;
          this.mark(pi, t, this.alive(part, t, holes) ? 1 : 0);
        }
        continue;
      }
      for (const zn of zones) {
        const pad = zn[3] * 2.5 + 14;
        const lo = Math.max(0, Math.floor((zn[2] - pad - part.minZ) / 6));
        const hi = Math.min(part.buckets.length - 1, Math.floor((zn[2] + pad - part.minZ) / 6));
        for (let b = lo; b <= hi; b++) {
          const list = part.buckets[b];
          if (!list) continue;
          for (const t of list) {
            if ((++k & 127) === 0 && this.due()) yield;
            if (!was(t)) continue;
            const a = this.alive(part, t, holes) ? 1 : 0;
            if (a !== on[t]) this.mark(pi, t, a);
          }
        }
      }
    }
    // A hole cuts what passes through it, however long the plate it is cut
    // in (a leg of her mast, a ladder's stringer): the cells in it are empty.
    const block = V.block || (V.block = new Uint8Array(V.occ.length));
    block.fill(0);
    for (const h of holes) {
      const reach = h[3] * 2.6 + 0.6;
      const n = Math.ceil(reach / CELL);
      const ix = Math.floor(h[0] / CELL), iy = Math.floor(h[1] / CELL), iz = Math.floor(h[2] / CELL);
      for (let dx = -n; dx <= n; dx++) {
        if (this.due()) yield;
        for (let dy = -n; dy <= n; dy++) for (let dz = -n; dz <= n; dz++) {
          const c = V.index.get(((ix + dx + 2048) * 4096 + (iy + dy + 2048)) * 4096 + (iz + dz + 2048));
          if (c === undefined) continue;
          if (inRing(h, (ix + dx + 0.5) * CELL, (iy + dy + 0.5) * CELL, (iz + dz + 0.5) * CELL)) block[c] = 1;
        }
      }
    }
    yield* this.flood();
    yield* this.flood(250, V.joined);
    const N = V.occ.length;
    // Held: within reach of what stands, or, for what never was, still
    // joined on.
    const R = V.hold || (V.hold = new Uint8Array(N));
    for (let c = 0; c < N; c++) R[c] = V.reached[c] || (!V.held[c] && V.joined[c]) ? 1 : 0;
    // The cells standing on nothing that stood on something, in pieces that
    // touch: each piece one thing coming down.
    const piece = new Int32Array(N).fill(-1);
    let pieces = 0;
    const queue = [];
    for (let c = 0; c < N; c++) {
      if (R[c] || V.occ[c] <= 0 || !V.wasJoined[c] || piece[c] >= 0) continue;
      piece[c] = pieces;
      queue.length = 0;
      queue.push(c);
      while (queue.length) {
        const x = queue.pop();
        if ((++k & 1023) === 0 && this.due()) yield;
        for (let q = V.adjStart[x]; q < V.adjStart[x + 1]; q++) {
          const nb = V.adj[q];
          if (piece[nb] >= 0 || R[nb] || V.occ[nb] <= 0) continue;
          piece[nb] = pieces;
          queue.push(nb);
        }
      }
      pieces++;
      if (this.due()) yield;
    }
    // Her guns standing where the deck under them has gone: not her main
    // turrets, on their barbettes, but every mounting stood on a deck or a
    // platform or a tub.
    yield* this.mounts(zones);
    if (!pieces) { this.orphans(zones); return; }
    // Its triangles: every one of hers alive in a falling piece and in no
    // cell that is still held up.
    const tris = new Map();
    const box = new Map();
    for (let pi = 0; pi < P.parts.length; pi++) {
      const part = P.parts[pi];
      const st = V.starts[pi], li = V.lists[pi], on = V.live[pi], wk = V.weaks[pi];
      for (let t = 0; t < part.count; t++) {
        // (By how many are looked at, not how many are found: she has two
        // hundred thousand, and it all went by in one frame.)
        if ((++k & 1023) === 0 && this.due()) yield;
        if (!on[t]) continue;
        // A plate across the break goes with whichever side has most of it:
        // it tears there.
        let p = -1, held = 0, gone = 0;
        for (let q = st[t]; q < st[t + 1]; q++) {
          const c = li[q];
          if (R[c]) held++;
          else if (piece[c] >= 0) { gone++; if (p < 0) p = piece[c]; }
        }
        if (p < 0 || (!wk[t] && held >= gone)) continue;
        let l = tris.get(p);
        if (!l) {
          tris.set(p, (l = []));
          box.set(p, { lo: [Infinity, Infinity, Infinity], hi: [-Infinity, -Infinity, -Infinity] });
        }
        l.push(pi, t);
        const bx = box.get(p);
        for (let a = 0; a < 3; a++) {
          const v = part.cent[t * 3 + a];
          if (v < bx.lo[a]) bx.lo[a] = v;
          if (v > bx.hi[a]) bx.hi[a] = v;
        }
      }
    }
    for (const [p, list] of tris) {
      if (this.view.rupture) return;
      if (list.length / 2 > MAX_TRIS) continue;
      yield* P.layOut(box.get(p).lo[2], box.get(p).hi[2], () => this.due());
      if (this.view.rupture) return;
      this.drop(list, box.get(p), zones, this.riding(piece, p));
      yield;
    }
    this.orphans(zones);
  }

  /**
   * Torn plate round her holes left hanging off nothing (what it was torn
   * from has gone, cut away by later holes or come down): it falls.
   */
  orphans(zones) {
    if (!zones.length) return;
    const V = this.vox;
    const hangs = (x, y, z) => {
      if (!zones.some((zn) => Math.abs(zn[2] - z) < zn[3] * 3 + 10)) return false;
      const ix = Math.floor(x / CELL), iy = Math.floor(y / CELL), iz = Math.floor(z / CELL);
      for (let dx = -2; dx <= 2; dx++) for (let dy = -2; dy <= 2; dy++) for (let dz = -2; dz <= 2; dz++) {
        const c = V.index.get(((ix + dx + 2048) * 4096 + (iy + dy + 2048)) * 4096 + (iz + dz + 2048));
        if (c !== undefined && (V.hold || V.reached)[c]) return false;
      }
      // Below her upperworks (her side, her deck) she is not laid out in
      // cells: what hangs there hangs off her.
      return iy > Math.floor(((this.view.deckY || 4) - 0.8) / CELL) + 2;
    };
    // The cut edges of holes in steel that is no longer there.
    const P = this.plating;
    if (P && P.cut) P.cut.hideWhere(hangs);
  }

  /** Her gear standing in piece `p`: taken out of its meshes, as [mesh, geometry] in her frame. */
  riding(piece, p) {
    const out = [];
    for (const r of this.vox.riders) {
      const geo = r.mesh.geometry;
      const ia = geo.index.array;
      const take = [];
      for (let t = 0; t < r.cell.length; t++) {
        const c = r.cell[t];
        if (c < 0 || piece[c] !== p) continue;
        const o = t * 3;
        if (ia[o] === ia[o + 1] && ia[o] === ia[o + 2]) continue;
        take.push(t);
      }
      if (!take.length) continue;
      const map = new Map();
      const idx = [];
      for (const t of take) for (let k = 0; k < 3; k++) {
        const v = ia[t * 3 + k];
        let j = map.get(v);
        if (j === undefined) { j = map.size; map.set(v, j); }
        idx.push(j);
      }
      const g = new THREE.BufferGeometry();
      for (const name of Object.keys(geo.attributes)) {
        const A = geo.attributes[name];
        const arr = new A.array.constructor(map.size * A.itemSize);
        for (const [v, j] of map) for (let q = 0; q < A.itemSize; q++) arr[j * A.itemSize + q] = A.array[v * A.itemSize + q];
        g.setAttribute(name, new THREE.BufferAttribute(arr, A.itemSize, A.normalized));
      }
      g.setIndex(new THREE.BufferAttribute(map.size > 65535 ? new Uint32Array(idx) : new Uint16Array(idx), 1));
      // Out of its mesh: folded away.
      let from = Infinity, to = -1;
      for (const t of take) {
        const o = t * 3;
        ia[o + 1] = ia[o]; ia[o + 2] = ia[o];
        from = Math.min(from, o); to = Math.max(to, o + 3);
      }
      if (geo.index.addUpdateRange) geo.index.addUpdateRange(from, to - from);
      geo.index.needsUpdate = true;
      out.push([r.mesh, g]);
    }
    return out;
  }

  /** Whether anything of her is held up round a point: [now, was]. */
  around(x, y, z, R) {
    const V = this.vox;
    const n = Math.ceil(R / CELL);
    const ix = Math.floor(x / CELL), iy = Math.floor(y / CELL), iz = Math.floor(z / CELL);
    let was = false;
    for (let dx = -n; dx <= n; dx++) for (let dy = -n; dy <= 1; dy++) for (let dz = -n; dz <= n; dz++) {
      const c = V.index.get(((ix + dx + 2048) * 4096 + (iy + dy + 2048)) * 4096 + (iz + dz + 2048));
      if (c === undefined || !V.wasJoined[c]) continue;
      was = true;
      if (V.occ[c] > 0 && (V.hold || V.reached)[c]) return [true, true];
    }
    return [false, was];
  }

  *mounts(zones) {
    const view = this.view;
    if (!view.mountList || !zones.length) return;
    const g = view.group;
    g.updateMatrixWorld(true);
    const inv = new THREE.Matrix4().copy(g.matrixWorld).invert();
    const at = new THREE.Vector3();
    for (const kind of ['sec', 'aa']) {
      const list = view.mountList(kind) || [];
      for (let i = 0; i < list.length; i++) {
        const m = list[i];
        if (!m || m.userData.gone || !m.visible) continue;
        m.getWorldPosition(at).applyMatrix4(inv);
        if (!zones.some((zn) => Math.hypot(zn[0] - at.x, zn[1] - at.y, zn[2] - at.z) < zn[3] * 2.5 + 8)) continue;
        // Its foot: where it stands, and a little below.
        const [now, was] = this.around(at.x, at.y - 0.3, at.z, 1.4);
        if (!was || now) continue;
        this.dropObject(m, kind, at, zones);
        yield;
      }
    }
  }

  /** A mounting whose deck has gone: it is the battle's, but it is not left in the air. */
  dropObject(m, kind, at, zones) {
    const view = this.view;
    m.userData.gone = true;
    m.userData.laid = false;
    try { if (view.lookMount) view.lookMount(m, 'gone', 3); } catch { /* its look is not worth a battle */ }
    let zone = zones[0];
    let best = Infinity;
    for (const zn of zones) {
      const d = Math.hypot(zn[0] - at.x, zn[2] - at.z);
      if (d < best) { best = d; zone = zn; }
    }
    const body = new Body(this, null, null, null, null, zone, m);
    if (body.mesh) this.bodies.push(body);
  }

  // ----------------------------------------------------------- the fall ---

  /** Cut a piece out of her (`list`: part, triangle, ...) and let it go. */
  drop(list, c, zones, riders = []) {
    const P = this.plating;
    const view = this.view;
    const keyOf = new Map();
    const pos = [];
    const col = [];
    const nrm = [];
    const idx = [];
    const cuts = new Map();
    for (let i = 0; i < list.length; i += 2) {
      const part = P.parts[list[i]];
      const t = list[i + 1];
      const geo = part.mesh.geometry;
      const pa = geo.attributes.position.array;
      const na = geo.attributes.normal ? geo.attributes.normal.array : null;
      const ca = geo.attributes.color;
      const mm = Array.isArray(part.mesh.material) ? part.mesh.material[0] : part.mesh.material;
      const paint = mm && mm.color ? [mm.color.r, mm.color.g, mm.color.b] : [0.32, 0.34, 0.36];
      if (mm && mm.map) { paint[0] *= 0.85; paint[1] *= 0.85; paint[2] *= 0.85; }
      const div = ca && ca.array instanceof Uint8Array && !ca.normalized ? 255 : 1;
      const ia = part.idx.array;
      const o = t * 3;
      if (this.vox) this.mark(list[i], t, 0);
      let killed = cuts.get(part);
      if (!killed) cuts.set(part, (killed = []));
      killed.push(t, ia[o], ia[o + 1], ia[o + 2]);
      for (let kk = 0; kk < 3; kk++) {
        const v = ia[o + kk];
        const key = list[i] * 16777216 + v;
        let j = keyOf.get(key);
        if (j === undefined) {
          j = pos.length / 3;
          keyOf.set(key, j);
          pos.push(pa[v * 3], pa[v * 3 + 1], pa[v * 3 + 2]);
          if (na) nrm.push(na[v * 3], na[v * 3 + 1], na[v * 3 + 2]); else nrm.push(0, 1, 0);
          if (ca) col.push(paint[0] * ca.getX(v) / div, paint[1] * ca.getY(v) / div, paint[2] * ca.getZ(v) / div);
          else col.push(paint[0], paint[1], paint[2]);
        }
        idx.push(j);
      }
    }
    // Out of her: folded away. (No torn edge is made for it: it is a piece
    // that was already joined to nothing of her.)
    for (const [part, killed] of cuts) {
      const ia = part.idx.array;
      let from = Infinity, to = -1;
      part.above?.fresh(); part.ahead?.fresh();
      for (let i = 0; i < killed.length; i += 4) {
        const t = killed[i], o = t * 3;
        part.dead[t] = 1;
        ia[o + 1] = ia[o]; ia[o + 2] = ia[o];
        if (o < from) from = o;
        if (o + 3 > to) to = o + 3;
      }
      if (part.idx.addUpdateRange) part.idx.addUpdateRange(from, to - from);
      part.idx.needsUpdate = true;
      // (Gone, not moved: the stretches laid out still hold, less these.)
      part.above?.changed([]); part.ahead?.changed([]);
      P.torn += killed.length / 4;
    }
    // Her fittings that were part of it are gone from her with it.
    const F = view.fittings;
    if (F && F.pieces) {
      for (let b = Math.round(c.lo[2] / 8) - 1; b <= Math.round(c.hi[2] / 8) + 1; b++) {
        for (const piece of F.buckets.get(b) || []) {
          if (!piece.on) continue;
          if (piece.cx < c.lo[0] - 1 || piece.cx > c.hi[0] + 1 || piece.cy < c.lo[1] - 1 || piece.cy > c.hi[1] + 1) continue;
          const s = piece.spans[0];
          const I = s && s.mesh.geometry.index ? s.mesh.geometry.index.array : null;
          if (I && I[s.i0] === I[s.i0 + 1] && I[s.i0] === I[s.i0 + 2]) piece.on = false;
        }
      }
    }
    if (pos.length < 9) return;
    // Darker and torn where it broke from her: its foot.
    const n = pos.length / 3;
    let ymin = Infinity;
    for (let i = 0; i < n; i++) ymin = Math.min(ymin, pos[i * 3 + 1]);
    for (let i = 0; i < n; i++) {
      const h = pos[i * 3 + 1] - ymin;
      if (h > 1.2) continue;
      const k = (1 - h / 1.2) * (0.45 + 0.4 * vnoise(pos[i * 3] * 2, pos[i * 3 + 1] * 2, pos[i * 3 + 2] * 2, 9));
      col[i * 3] *= 1 - k * 0.8; col[i * 3 + 1] *= 1 - k * 0.82; col[i * 3 + 2] *= 1 - k * 0.84;
    }
    // Which way it goes: off the side of it that still holds it, toward
    // where she was hit.
    let zone = zones[0] || [c.lo[0], c.lo[1], (c.lo[2] + c.hi[2]) / 2, 2];
    let best = Infinity;
    const mid = [(c.lo[0] + c.hi[0]) / 2, (c.lo[1] + c.hi[1]) / 2, (c.lo[2] + c.hi[2]) / 2];
    for (const zn of zones) {
      const d = Math.hypot(zn[0] - mid[0], zn[2] - mid[2]);
      if (d < best) { best = d; zone = zn; }
    }
    const body = new Body(this, new Float32Array(pos), new Float32Array(col), new Float32Array(nrm), idx, zone);
    if (!body.mesh) { for (const [, g] of riders) g.dispose(); return; }
    // Her gear that stood on it comes down on it, in its own look.
    for (const [m, g] of riders) {
      g.translate(-body.p.x, -body.p.y, -body.p.z);
      g.computeBoundingSphere();
      const ride = new THREE.Mesh(g, m.material);
      ride.userData.fallen = true;
      ride.userData.noSplit = true;
      ride.castShadow = m.castShadow;
      body.mesh.add(ride);
      (body.riders || (body.riders = [])).push(g);
    }
    this.bodies.push(body);
    // Whatever stood on it stands on nothing now: look again where it was.
    this.zones.push([mid[0], mid[1], mid[2], Math.max(2, (c.hi[1] - c.lo[1]) * 0.5)]);
    // Too many: the oldest lying still are cleared away.
    while (this.bodies.length > KEEP) {
      const i = this.bodies.findIndex((b) => b.mode === 'sleep' || b.mode === 'sea');
      if (i < 0) break;
      this.bodies[i].dispose();
      this.bodies.splice(i, 1);
    }
  }

  stepBodies(dt) {
    const g = this.view.group;
    if (!g.parent) return;
    // Down, in her frame: her heel and her trim are the slope of her deck.
    TQ.copy(g.getWorldQuaternion(TQ)).invert();
    const down = TV.set(0, -G, 0).applyQuaternion(TQ).clone();
    let awake = 0;
    this.bodies = this.bodies.filter((b) => {
      if (b.mode !== 'sleep' && b.mode !== 'sea') {
        if (++awake > AWAKE) return true;
      }
      if (b.step(dt, down)) return true;
      b.dispose();
      return false;
    });
  }

  dispose() {
    for (const b of this.bodies) b.dispose();
    this.bodies = [];
    this.job = null;
  }
}

/** A material for her steel coming down: her paint per corner, lit as she is. */
let BODY_MAT = null;
function bodyMaterial() {
  if (!BODY_MAT) {
    BODY_MAT = new THREE.MeshPhongMaterial({ vertexColors: true, side: THREE.DoubleSide, shininess: 10, specular: 0x1a1a1a });
  }
  return BODY_MAT;
}

/** The fourteen ways a box has corners and faces: what a piece's contacts are picked along. */
const DIRS = [];
for (const x of [-1, 0, 1]) for (const y of [-1, 0, 1]) for (const z of [-1, 0, 1]) {
  if (!x && !y && !z) continue;
  if (Math.abs(x) + Math.abs(y) + Math.abs(z) === 2) continue;
  const l = Math.hypot(x, y, z);
  DIRS.push([x / l, y / l, z / l]);
}

class Body {
  constructor(fall, pos, col, nrm, idx, zone, obj = null) {
    this.fall = fall;
    const view = fall.view;
    if (obj) { this.fromObject(obj, zone); return; }
    const n = pos.length / 3;
    // Its mass and its middle off its own plate: every triangle's area.
    let A = 0, cx = 0, cy = 0, cz = 0;
    for (let i = 0; i < idx.length; i += 3) {
      const a = idx[i] * 3, b = idx[i + 1] * 3, c = idx[i + 2] * 3;
      const ux = pos[b] - pos[a], uy = pos[b + 1] - pos[a + 1], uz = pos[b + 2] - pos[a + 2];
      const vx = pos[c] - pos[a], vy = pos[c + 1] - pos[a + 1], vz = pos[c + 2] - pos[a + 2];
      const ar = 0.5 * Math.hypot(uy * vz - uz * vy, uz * vx - ux * vz, ux * vy - uy * vx);
      A += ar;
      cx += ar * (pos[a] + pos[b] + pos[c]) / 3;
      cy += ar * (pos[a + 1] + pos[b + 1] + pos[c + 1]) / 3;
      cz += ar * (pos[a + 2] + pos[b + 2] + pos[c + 2]) / 3;
    }
    if (A < 1e-4) return;
    cx /= A; cy /= A; cz /= A;
    for (let i = 0; i < n; i++) { pos[i * 3] -= cx; pos[i * 3 + 1] -= cy; pos[i * 3 + 2] -= cz; }
    // Its inertia, as the thin shell it is (mass 1).
    let xx = 0, yy = 0, zz = 0, xy = 0, xz = 0, yz = 0;
    for (let i = 0; i < idx.length; i += 3) {
      const a = idx[i] * 3, b = idx[i + 1] * 3, c = idx[i + 2] * 3;
      const ux = pos[b] - pos[a], uy = pos[b + 1] - pos[a + 1], uz = pos[b + 2] - pos[a + 2];
      const vx = pos[c] - pos[a], vy = pos[c + 1] - pos[a + 1], vz = pos[c + 2] - pos[a + 2];
      const w = 0.5 * Math.hypot(uy * vz - uz * vy, uz * vx - ux * vz, ux * vy - uy * vx) / A / 3;
      for (const q of [a, b, c]) {
        const x = pos[q], y = pos[q + 1], z = pos[q + 2];
        xx += w * (y * y + z * z); yy += w * (x * x + z * z); zz += w * (x * x + y * y);
        xy -= w * x * y; xz -= w * x * z; yz -= w * y * z;
      }
    }
    const pad = 0.05;
    this.Ib = new THREE.Matrix3().set(xx + pad, xy, xz, xy, yy + pad, yz, xz, yz, zz + pad);
    this.Iinv = this.Ib.clone().invert();
    this.pos = pos;
    // Its corners it lands on.
    this.pickContacts();
    const geo = new THREE.BufferGeometry();
    geo.setAttribute('position', new THREE.BufferAttribute(pos, 3));
    geo.setAttribute('normal', new THREE.BufferAttribute(nrm, 3));
    geo.setAttribute('color', new THREE.BufferAttribute(col, 3));
    geo.setIndex(n > 65535 ? new THREE.BufferAttribute(new Uint32Array(idx), 1) : new THREE.BufferAttribute(new Uint16Array(idx), 1));
    geo.computeBoundingSphere();
    this.geo = geo;
    this.mesh = new THREE.Mesh(geo, bodyMaterial());
    this.mesh.userData.fallen = true;
    this.mesh.userData.noSplit = true;
    this.mesh.castShadow = true;
    this.mesh.receiveShadow = true;
    this.mesh.position.set(cx, cy, cz);
    view.group.add(this.mesh);
    showWhenReady(this.mesh);
    this.p = this.mesh.position;
    this.q = this.mesh.quaternion;
    this.v = new THREE.Vector3();
    this.w = new THREE.Vector3();
    this.size = Math.cbrt(A);
    this.area = A;
    this.mode = 'air';
    this.still = 0;
    this.t = 0;
    this.hit = 0;
    this.kinked = false;
    this.floors = new Array(this.contacts.length).fill(null);
    this.look = 0;
    // A nudge off the side that held it: toward where she was hit, so it
    // does not stand balanced on the edge of a hole.
    let dx = zone[0] - cx, dz = zone[2] - cz;
    const dl = Math.hypot(dx, dz);
    if (dl < 0.2) { dx = cx >= 0 ? 1 : -1; dz = 0; } else { dx /= dl; dz /= dl; }
    // Turning about the horizontal axis square to that, top going that way.
    this.w.set(dz, 0, -dx).multiplyScalar(0.25 + Math.random() * 0.35);
    this.v.set(dx * 0.4, -0.2, dz * 0.4);
  }

  /** A whole thing of hers (a mounting) as a body: its box for its shape. */
  fromObject(obj, zone) {
    const view = this.fall.view;
    const g = view.group;
    g.updateMatrixWorld(true);
    const inv = new THREE.Matrix4().copy(g.matrixWorld).invert();
    const box = new THREE.Box3();
    const v = new THREE.Vector3();
    obj.traverse((o) => {
      if (!o.isMesh || !o.geometry || !o.visible) return;
      if (!o.geometry.boundingBox) o.geometry.computeBoundingBox();
      const b = o.geometry.boundingBox;
      for (let k = 0; k < 8; k++) {
        v.set(k & 1 ? b.max.x : b.min.x, k & 2 ? b.max.y : b.min.y, k & 4 ? b.max.z : b.min.z)
          .applyMatrix4(o.matrixWorld).applyMatrix4(inv);
        box.expandByPoint(v);
      }
    });
    if (box.isEmpty()) return;
    const c = box.getCenter(new THREE.Vector3());
    const h = box.getSize(new THREE.Vector3()).multiplyScalar(0.5);
    const pivot = new THREE.Object3D();
    pivot.position.copy(c);
    pivot.userData.fallen = true;
    pivot.userData.noSplit = true;
    g.add(pivot);
    pivot.updateMatrixWorld(true);
    pivot.attach(obj);
    this.mesh = pivot;
    this.geo = null;
    this.pos = null;
    const a = h.x * 2, b = h.y * 2, d = h.z * 2;
    this.Ib = new THREE.Matrix3().set((b * b + d * d) / 12 + 0.05, 0, 0, 0, (a * a + d * d) / 12 + 0.05, 0, 0, 0, (a * a + b * b) / 12 + 0.05);
    this.Iinv = this.Ib.clone().invert();
    this.contacts = [];
    for (let k = 0; k < 8; k++) this.contacts.push(new THREE.Vector3(k & 1 ? h.x : -h.x, k & 2 ? h.y : -h.y, k & 4 ? h.z : -h.z));
    for (const sx of [-1, 1]) this.contacts.push(new THREE.Vector3(sx * h.x, -h.y, 0), new THREE.Vector3(0, -h.y, sx * h.z));
    this.rad = h.length();
    this.p = pivot.position;
    this.q = pivot.quaternion;
    this.v = new THREE.Vector3();
    this.w = new THREE.Vector3();
    this.size = Math.cbrt(a * b * d + 1e-3);
    this.area = 2 * (a * b + b * d + a * d);
    this.mode = 'air';
    this.still = 0;
    this.t = 0;
    this.hit = 0;
    this.kinked = true;
    this.floors = new Array(this.contacts.length).fill(null);
    this.look = 0;
    let dx = zone[0] - c.x, dz = zone[2] - c.z;
    const dl = Math.hypot(dx, dz);
    if (dl < 0.2) { dx = c.x >= 0 ? 1 : -1; dz = 0; } else { dx /= dl; dz /= dl; }
    this.w.set(dz, 0, -dx).multiplyScalar(0.3 + Math.random() * 0.4);
    this.v.set(dx * 0.3, -0.3, dz * 0.3);
  }

  /** Its outermost corners, the ones that touch first whichever way it lies. */
  pickContacts() {
    const pos = this.pos;
    const n = pos.length / 3;
    const seen = new Set();
    this.contacts = [];
    for (const d of DIRS) {
      let best = -Infinity, at = -1;
      for (let i = 0; i < n; i++) {
        const s = pos[i * 3] * d[0] + pos[i * 3 + 1] * d[1] + pos[i * 3 + 2] * d[2];
        if (s > best) { best = s; at = i; }
      }
      if (at >= 0 && !seen.has(at)) { seen.add(at); this.contacts.push(new THREE.Vector3(pos[at * 3], pos[at * 3 + 1], pos[at * 3 + 2])); }
    }
    let r = 0;
    for (let i = 0; i < n; i++) r = Math.max(r, Math.hypot(pos[i * 3], pos[i * 3 + 1], pos[i * 3 + 2]));
    this.rad = r;
  }

  /** The inverse inertia in her frame, as it lies now. */
  invWorld(out) {
    TM.makeRotationFromQuaternion(this.q);
    M3.setFromMatrix4(TM);
    M3B.copy(M3).transpose();
    return out.copy(M3).multiply(this.Iinv).multiply(M3B);
  }

  step(dt, down) {
    this.t += dt;
    if (this.mode === 'sea') return this.stepSea(dt);
    const view = this.fall.view;
    const g = view.group;
    // Lying still: looked at now and then, in case the deck under it goes or
    // she heels enough to slide it.
    if (this.mode === 'sleep') {
      this.look -= dt;
      if (this.look > 0) return true;
      this.look = 0.5;
      const tilt = down.angleTo(this.downAt || down);
      if (tilt > 0.22 || !this.resting()) { this.mode = 'air'; this.still = 0; }
      else return this.overSide();
    }
    const sub = 2;
    const h = dt / sub;
    const Iw = this.invWorld(new THREE.Matrix3());
    if (!this.prevY || this.prevY.length !== this.contacts.length) {
      this.prevY = new Float32Array(this.contacts.length);
      const r0 = new THREE.Vector3();
      for (let i = 0; i < this.contacts.length; i++) this.prevY[i] = r0.copy(this.contacts[i]).applyQuaternion(this.q).y + this.p.y;
    }
    const r = new THREE.Vector3(), vr = new THREE.Vector3(), tmp = new THREE.Vector3(), rn = new THREE.Vector3();
    let touched = false;
    for (let s = 0; s < sub; s++) {
      this.v.addScaledVector(down, h);
      this.p.addScaledVector(this.v, h);
      // Spin.
      const wl = this.w.length();
      if (wl > 1e-6) {
        TQ.setFromAxisAngle(tmp.copy(this.w).divideScalar(wl), wl * h);
        this.q.premultiply(TQ).normalize();
      }
      // Against her decks.
      this.look -= h;
      const refresh = this.look <= 0;
      const first = this.turn === undefined;
      if (refresh) { this.look = 0.04; this.turn = first ? 0 : this.turn + 1; }
      for (let i = 0; i < this.contacts.length; i++) {
        r.copy(this.contacts[i]).applyQuaternion(this.q);
        const px = this.p.x + r.x, py = this.p.y + r.y, pz = this.p.z + r.z;
        let f = this.floors[i];
        // (A few corners a step, turn about: all of every piece's at once was
        // a frame lost each time a tower came down.)
        if ((refresh && (first || (i + this.turn) % 2 === 0)) || (f && (Math.abs(f.x - px) > 0.6 || Math.abs(f.z - pz) > 0.6))) {
          const s2 = view.surfaceUnder ? view.surfaceUnder(px, py + 0.4, pz, 0.6) : null;
          f = this.floors[i] = s2 ? { y: s2[0], n: new THREE.Vector3(s2[1], s2[2], s2[3]), x: px, z: pz } : null;
        }
        // Only a corner coming down onto a surface stands on it: one that is
        // already in among her structure (a piece that fell into her
        // upperworks) goes on down through, never climbs out up a ladder of
        // her platforms.
        const was = this.prevY[i];
        this.prevY[i] = py;
        if (!f || py >= f.y) continue;
        if (was < f.y - 0.12) continue;
        this.prevY[i] = f.y;
        touched = true;
        const n = f.n;
        // Out of the deck.
        this.p.addScaledVector(n, (f.y - py) * 0.7);
        vr.copy(this.w).cross(r).add(this.v);
        const vn = vr.dot(n);
        if (vn >= 0) continue;
        if (-vn > this.hit) this.hit = -vn;
        rn.copy(r).cross(n);
        const k = 1 + n.dot(tmp.copy(rn).applyMatrix3(Iw).cross(r));
        const j = -(1 + (-vn > 2 ? BOUNCE : 0)) * vn / k;
        this.v.addScaledVector(n, j);
        this.w.add(tmp.copy(rn).applyMatrix3(Iw).multiplyScalar(j));
        // Its grip on her.
        vr.copy(this.w).cross(r).add(this.v);
        const vt = vr.addScaledVector(n, -vr.dot(n));
        const sp = vt.length();
        if (sp > 1e-5) {
          vt.divideScalar(sp);
          const rt = rn.copy(r).cross(vt);
          const kt = 1 + vt.dot(tmp.copy(rt).applyMatrix3(Iw).cross(r));
          const jt = Math.min(sp / kt, GRIP * j);
          this.v.addScaledVector(vt, -jt);
          this.w.add(tmp.copy(rt).applyMatrix3(Iw).multiplyScalar(-jt));
        }
        // The first time it comes down hard: it buckles where it hit, and
        // dents her deck where it landed.
        if (this.hit > 3 && !this.landed) this.land(r, n, px, py, pz);
      }
    }
    if (touched) {
      this.w.multiplyScalar(Math.exp(-1.2 * dt));
      this.v.multiplyScalar(Math.exp(-0.4 * dt));
      if (this.v.lengthSq() < 0.04 && this.w.lengthSq() < 0.02) this.still += dt; else this.still = 0;
      // Rocking on its corners and going nowhere: a second of that and it has
      // settled (steel lying on steel does not go on twitching).
      if (this.v.lengthSq() < 0.5) { this.w.multiplyScalar(Math.exp(-2.5 * dt)); this.v.multiplyScalar(Math.exp(-1.5 * dt)); }
      if (!this.was) this.was = { p: this.p.clone(), t: this.t };
      else if (this.t - this.was.t > 1) {
        if (this.p.distanceTo(this.was.p) < 0.12 && this.v.lengthSq() < 0.36 && this.w.lengthSq() < 0.25) this.still = 1;
        this.was.p.copy(this.p); this.was.t = this.t;
      }
      if (this.still > 0.7) {
        this.mode = 'sleep';
        this.v.set(0, 0, 0); this.w.set(0, 0, 0);
        this.downAt = down.clone();
        this.look = 0.5;
      }
    } else {
      this.w.multiplyScalar(Math.exp(-0.05 * dt));
    }
    return this.overSide();
  }

  /** Whether what it lies on is still there under at least two of its corners. */
  resting() {
    const view = this.fall.view;
    const r = new THREE.Vector3();
    let held = 0;
    for (const c of this.contacts) {
      r.copy(c).applyQuaternion(this.q).add(this.p);
      const f = view.surfaceUnder ? view.surfaceUnder(r.x, r.y + 0.4, r.z, 0.6) : null;
      if (f && f[0] > r.y - 0.35) held++;
    }
    return held >= 2;
  }

  /** It came down on her: buckled where it hit, kinked if it is long, her deck dented under it. */
  land(r, n, px, py, pz) {
    this.landed = true;
    const view = this.fall.view;
    if (!this.pos) { this.landFx(px, py, pz); return; }
    const pos = this.pos;
    const cnt = pos.length / 3;
    // Where it hit, in its own frame, and the way it was hit from.
    const inv = this.q.clone().invert();
    const at = r.clone().applyQuaternion(inv);
    const from = n.clone().applyQuaternion(inv);
    const blow = Math.min(0.55, this.hit * 0.045);
    const reach = Math.max(1.2, Math.min(4, this.rad * 0.35));
    for (let i = 0; i < cnt; i++) {
      const o = i * 3;
      const d = Math.hypot(pos[o] - at.x, pos[o + 1] - at.y, pos[o + 2] - at.z);
      if (d > reach) continue;
      const k = (1 - d / reach) ** 2 * blow * (0.6 + 0.8 * vnoise(pos[o] * 1.7, pos[o + 1] * 1.7, pos[o + 2] * 1.7, 4));
      pos[o] += from.x * k; pos[o + 1] += from.y * k; pos[o + 2] += from.z * k;
    }
    // A long thing kinks: bent through its middle by the fall.
    let lo = [Infinity, Infinity, Infinity], hi = [-Infinity, -Infinity, -Infinity];
    for (let i = 0; i < cnt; i++) for (let a = 0; a < 3; a++) { lo[a] = Math.min(lo[a], pos[i * 3 + a]); hi[a] = Math.max(hi[a], pos[i * 3 + a]); }
    const ext = [hi[0] - lo[0], hi[1] - lo[1], hi[2] - lo[2]];
    const ax = ext.indexOf(Math.max(...ext));
    const other = Math.max(...ext.filter((_, i) => i !== ax));
    if (!this.kinked && ext[ax] > 5 && ext[ax] > other * 2.5) {
      this.kinked = true;
      // The end that hit is the end that folds.
      const end = at.getComponent(ax) > (lo[ax] + hi[ax]) / 2 ? 1 : -1;
      const kink = (lo[ax] + hi[ax]) / 2 + end * ext[ax] * (Math.random() * 0.2 - 0.05);
      const axis = new THREE.Vector3().setComponent(ax, 1).cross(from).normalize();
      if (axis.lengthSq() > 0.5) {
        const ang = (0.25 + Math.random() * 0.35) * Math.min(1, this.hit / 8);
        const rot = new THREE.Quaternion().setFromAxisAngle(axis, ang * end);
        const pv = new THREE.Vector3();
        for (let i = 0; i < cnt; i++) {
          const o = i * 3;
          const s = (pos[o + ax] - kink) * end;
          if (s <= 0) continue;
          pv.set(pos[o], pos[o + 1], pos[o + 2]);
          pv.setComponent(ax, pv.getComponent(ax) - kink);
          pv.applyQuaternion(rot);
          pv.setComponent(ax, pv.getComponent(ax) + kink);
          pos[o] = pv.x; pos[o + 1] = pv.y; pos[o + 2] = pv.z;
        }
      }
    }
    this.geo.attributes.position.needsUpdate = true;
    this.geo.computeVertexNormals();
    this.geo.computeBoundingSphere();
    this.pickContacts();
    this.floors = new Array(this.contacts.length).fill(null);
    this.landFx(px, py, pz);
  }

  landFx(px, py, pz) {
    const view = this.fall.view;
    // Her deck dented where something that size came down on it.
    if (view.plating && this.area > 6) {
      view.plating.dent(px, py, pz, Math.min(4.5, 1.4 + this.size * 0.5), Math.min(0.35, this.hit * 0.025 * Math.min(1, this.area / 40)));
    }
    // And the noise and the dust of it.
    const w = this.mesh.localToWorld(new THREE.Vector3());
    if (view.fallFx) view.fallFx.land(w.x, w.y, w.z, this.hit, this.size);
  }

  /** Gone over her side and into the sea: let go of her, into the world. */
  overSide() {
    const view = this.fall.view;
    const g = view.group;
    const w = this.mesh.getWorldPosition(new THREE.Vector3());
    const sea = view.ocean && view.ocean.heightAt ? view.ocean.heightAt(w.x, w.z) : 0;
    if (w.y - this.rad * 0.3 > sea) {
      // Far below anything of her and still going: she has gone on without it.
      if (this.p.y < -30) return false;
      return true;
    }
    const world = g.parent;
    if (!world) return false;
    // Its way, in the world: what it had on her, and hers.
    const q = g.getWorldQuaternion(new THREE.Quaternion());
    const vw = this.v.clone().applyQuaternion(q);
    const h = g.rotation.y, sv = view.speedNow || 0;
    vw.x += Math.sin(h) * sv; vw.z += Math.cos(h) * sv;
    this.w.applyQuaternion(q);
    world.attach(this.mesh);
    this.v.copy(vw);
    this.p = this.mesh.position;
    this.q = this.mesh.quaternion;
    this.mode = 'sea';
    this.sunk = 0;
    // The splash it makes.
    if (view.fallFx) view.fallFx.splash(w.x, w.z, vw.length(), this.size);
    return true;
  }

  /** In the water: slowed hard, turning over slowly, going down. */
  stepSea(dt) {
    const view = this.fall.view;
    const sea = view.ocean && view.ocean.heightAt ? view.ocean.heightAt(this.p.x, this.p.z) : 0;
    const under = this.p.y < sea;
    this.v.y -= G * dt * (under ? 0.12 : 1);
    const drag = Math.exp(-(under ? 2.2 : 0.05) * dt);
    this.v.x *= drag; this.v.z *= drag;
    if (under) this.v.y = Math.max(this.v.y * Math.exp(-1.5 * dt), -1.6);
    this.p.addScaledVector(this.v, dt);
    this.w.multiplyScalar(Math.exp(-(under ? 1 : 0.05) * dt));
    const wl = this.w.length();
    if (wl > 1e-6) { TQ.setFromAxisAngle(TV.copy(this.w).divideScalar(wl), wl * dt); this.q.premultiply(TQ).normalize(); }
    if (under) this.sunk += dt;
    return this.sunk < 14 && this.p.y > sea - 40;
  }

  dispose() {
    if (!this.mesh) return;
    this.mesh.removeFromParent();
    if (this.geo) this.geo.dispose();
    if (this.riders) for (const g of this.riders) g.dispose();
    this.mesh = null;
  }
}
