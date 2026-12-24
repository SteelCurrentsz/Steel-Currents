// Her plate, laid in a sheet, hit, and put back on her bent.
//
// sheetmetal.js knows how a sheet of steel goes. This lays one on a ship where
// she was struck, and carries her own plating by what became of it:
//
//   1. her plating round the hit is read (a picture of how far each part of it
//      stands off the plate that was struck), and a sheet is laid on it: up
//      her side, and, where her side runs out at a deck, over the edge and in
//      along the deck, as one sheet, because that is how she is built and it
//      is why a ship's deck rucks up when her side is driven in;
//   2. the blow is worked out on it;
//   3. every triangle of hers lying in the sheet is cut along the sheet's own
//      lines -- exactly along them, so a tear in the sheet is a tear between
//      her triangles, and two of her plates that met still meet -- and each
//      piece is carried by the face it lies in. What stands off the sheet (her
//      rails, a bracket, the frames and decks behind it) goes with it, less the
//      further off it is.
//
// SHE IS NEVER ADDED TO AND NEVER TAKEN FROM. Every triangle drawn afterwards
// is a piece of one of hers, all of hers are still there, and since the sheet
// can't come apart (see `tear` in sheetmetal.js) all of it is still fast to
// her. `ledger` keeps count, and a test holds it to that.

import { Sheet, dice, through } from './sheetmetal.js';

const BUCKET = 6;
/** Off the sheet by less than this (metres) is the sheet: plate, doublers, strakes, port rims. */
const SKIN = 0.42;

const dot = (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2];
const cross = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]];
const norm = (a) => { const l = Math.hypot(a[0], a[1], a[2]) || 1; return [a[0] / l, a[1] / l, a[2] / l]; };
const ramp = (x) => (x <= 0 ? 0 : x >= 1 ? 1 : x * x * (3 - 2 * x));
const clamp = (x, a, b) => (x < a ? a : x > b ? b : x);

/** A triangle whose corners stand further than this, along her, from its middle is kept in a list of its own. */
const LONG = 2.5;
const tooLong = (part, t) => {
  const pa = part.mesh.geometry.attributes.position.array, ia = part.idx.array, o = t * 3;
  const a = pa[ia[o] * 3 + 2], b = pa[ia[o + 1] * 3 + 2], c = pa[ia[o + 2] * 3 + 2];
  return Math.max(a, b, c) - Math.min(a, b, c) > LONG;
};
/** The long ones among these triangles, filed (new ones, and at first all of them). */
export function fileLong(part, from = 0, slots = null) {
  if (!part.long) { part.long = new Set(); from = 0; slots = null; }
  if (slots) for (let i = 0; i < slots.length; i += 4) if (tooLong(part, slots[i])) part.long.add(slots[i]); else part.long.delete(slots[i]);
  for (let t = from; t < part.count; t++) if (tooLong(part, t)) part.long.add(t);
}

/**
 * Every live triangle of these buffers that comes within `R` of a point:
 * [part, t]. `one`: stop at the first. `only(pa, a, b, c)` may turn one away
 * by where its corners are (their places in `pa`).
 */
export const trianglesNear = (parts, c, R, skip = null, how = {}) => through(findNear(parts, c, R, skip, how));
/** The same a piece at a time: a big ship has thirty thousand to look at. */
function* findNear(parts, c, R, skip = null, { one = false, only = null } = {}) {
  const out = [];
  let turn = 0;
  const x0 = c[0] - R, x1 = c[0] + R, y0 = c[1] - R, y1 = c[1] + R, z0 = c[2] - R, z1 = c[2] + R;
  for (const part of parts) {
    if (z1 < part.minZ - 20 || z0 > part.maxZ + 20) continue;
    if (!part.long) fileLong(part);
    const pa = part.mesh.geometry.attributes.position.array, ia = part.idx.array, dead = part.dead, count = part.count;
    const look = (t) => {
      if (dead[t] || t >= count) return false;
      const o = t * 3, A = ia[o] * 3, B = ia[o + 1] * 3, C = ia[o + 2] * 3;
      const az = pa[A + 2], bz = pa[B + 2], cz = pa[C + 2];
      if ((az > z1 && bz > z1 && cz > z1) || (az < z0 && bz < z0 && cz < z0)) return false;
      const ax = pa[A], bx = pa[B], cx = pa[C];
      if ((ax > x1 && bx > x1 && cx > x1) || (ax < x0 && bx < x0 && cx < x0)) return false;
      const ay = pa[A + 1], by = pa[B + 1], cy = pa[C + 1];
      if ((ay > y1 && by > y1 && cy > y1) || (ay < y0 && by < y0 && cy < y0)) return false;
      if ((only && !only(pa, A, B, C)) || (skip && skip(part, t))) return false;
      out.push([part, t]);
      return one;
    };
    const lo = Math.max(0, Math.floor((z0 - LONG - 1 - part.minZ) / BUCKET));
    const hi = Math.min(part.buckets.length - 1, Math.floor((z1 + LONG + 1 - part.minZ) / BUCKET));
    for (let b = lo; b <= hi; b++) {
      const list = part.buckets[b];
      if (!list) continue;
      for (let i = 0; i < list.length; i++) if (look(list[i])) return out;
      if ((turn += list.length) > 4000) { turn = 0; yield; }
    }
    // And the long ones, filed by a middle that is further off.
    for (const t of part.long) {
      const b = Math.max(0, Math.min(part.buckets.length - 1, Math.floor((part.cent[t * 3 + 2] - part.minZ) / BUCKET)));
      if ((b < lo || b > hi) && look(t)) return out;
    }
  }
  return out;
}

/** A flat frame on a plate: where it is, two ways across it, and out of it. */
class Flat {
  constructor(c, n, up) {
    this.c = c; this.n = n;
    this.e2 = norm([up[0] - n[0] * dot(up, n), up[1] - n[1] * dot(up, n), up[2] - n[2] * dot(up, n)]);
    this.e1 = cross(this.e2, n);
  }

  u(x, y, z) { const e = this.e1, c = this.c; return (x - c[0]) * e[0] + (y - c[1]) * e[1] + (z - c[2]) * e[2]; }

  w(x, y, z) { const e = this.e2, c = this.c; return (x - c[0]) * e[0] + (y - c[1]) * e[1] + (z - c[2]) * e[2]; }

  off(x, y, z) { const e = this.n, c = this.c; return (x - c[0]) * e[0] + (y - c[1]) * e[1] + (z - c[2]) * e[2]; }

  at(u, w, o) { const { c, e1, e2, n } = this; return [0, 1, 2].map((k) => c[k] + e1[k] * u + e2[k] * w + n[k] * o); }
}

/**
 * How far her plating stands off a flat frame, at every step of a grid across
 * it: every layer of it met, for `follow` to choose between.
 */
function* survey(tris, F, u0, w0, nu, nw, ds, lo, hi, face) {
  const K = 6;
  const got = new Float32Array(nu * nw * K).fill(NaN);
  const have = new Uint8Array(nu * nw);
  let turn = 0;
  for (const [part, t] of tris) {
    if (++turn > 1500) { turn = 0; yield; }
    const pa = part.mesh.geometry.attributes.position.array, ia = part.idx.array;
    const o = t * 3, U = [], W = [], O = [];
    for (let k = 0; k < 3; k++) {
      const v = ia[o + k] * 3;
      U.push((F.u(pa[v], pa[v + 1], pa[v + 2]) - u0) / ds); W.push((F.w(pa[v], pa[v + 1], pa[v + 2]) - w0) / ds); O.push(F.off(pa[v], pa[v + 1], pa[v + 2]));
    }
    if (Math.min(...O) > hi || Math.max(...O) < lo) continue;
    const det = (U[1] - U[0]) * (W[2] - W[0]) - (U[2] - U[0]) * (W[1] - W[0]);
    // Turned away from the plate that was struck: another plate.
    const ex = [(U[1] - U[0]) * ds, (W[1] - W[0]) * ds, O[1] - O[0]], ey = [(U[2] - U[0]) * ds, (W[2] - W[0]) * ds, O[2] - O[0]];
    const cr = cross(ex, ey), cl = Math.hypot(...cr);
    if (cl < 1e-9 || Math.abs(cr[2]) / cl < face) continue;
    const i0 = Math.max(0, Math.ceil(Math.min(...U))), i1 = Math.min(nu - 1, Math.floor(Math.max(...U)));
    const j0 = Math.max(0, Math.ceil(Math.min(...W))), j1 = Math.min(nw - 1, Math.floor(Math.max(...W)));
    if (i1 >= i0 && j1 >= j0) turn += ((i1 - i0 + 1) * (j1 - j0 + 1)) >> 3;
    for (let j = j0; j <= j1; j++) for (let i = i0; i <= i1; i++) {
      const a = ((U[1] - i) * (W[2] - j) - (U[2] - i) * (W[1] - j)) / det;
      const b = ((U[2] - i) * (W[0] - j) - (U[0] - i) * (W[2] - j)) / det;
      const c = 1 - a - b;
      if (a < -1e-4 || b < -1e-4 || c < -1e-4) continue;
      const off = a * O[0] + b * O[1] + c * O[2];
      if (off < lo || off > hi) continue;
      const q = j * nu + i;
      if (have[q] < K) got[q * K + have[q]++] = off;
    }
  }
  return { got, have, K, nu, nw, ds, u0, w0 };
}

/** One layer followed out from (i, j) starting at `off`, step by step, no jumps. */
function follow(S, i0, j0, off, jump = 0.6) {
  const { got, have, K, nu, nw, ds } = S;
  const z = new Float32Array(nu * nw).fill(NaN);
  const pick = (q, want, tol) => {
    let best = NaN, d = tol;
    for (let k = 0; k < have[q]; k++) {
      const e = Math.abs(got[q * K + k] - want);
      if (e < d) { d = e; best = got[q * K + k]; }
    }
    return best;
  };
  // The nearest reading of the plate to where it was struck.
  let s = -1;
  for (let r = 0; r < 14 && s < 0; r++) for (let j = -r; j <= r && s < 0; j++) for (let i = -r; i <= r; i++) {
    if (Math.max(Math.abs(i), Math.abs(j)) !== r) continue;
    const a = i0 + i, b = j0 + j;
    if (a < 0 || b < 0 || a >= nu || b >= nw) continue;
    const v = pick(b * nu + a, off, 1.6);
    if (v === v) { z[b * nu + a] = v; s = b * nu + a; break; }
  }
  if (s < 0) return z;
  const q = [s];
  const tol = ds * 1.1 + jump * 0.25;
  for (let h = 0; h < q.length; h++) {
    const p = q[h], i = p % nu, j = (p / nu) | 0;
    for (const [di, dj] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) {
      const a = i + di, b = j + dj;
      if (a < 0 || b < 0 || a >= nu || b >= nw) continue;
      const m = b * nu + a;
      if (z[m] === z[m]) continue;
      // On the way it was going, if it was.
      const pi = i - di, pj = j - dj;
      let want = z[p];
      if (pi >= 0 && pj >= 0 && pi < nu && pj < nw && z[pj * nu + pi] === z[pj * nu + pi]) want += clamp(z[p] - z[pj * nu + pi], -ds, ds) * 0.7;
      const v = pick(m, want, tol);
      if (v === v) { z[m] = v; q.push(m); }
    }
  }
  return z;
}

/** A layer read between its steps; NaN off it. */
function readAt(S, z, u, w) {
  const x = (u - S.u0) / S.ds, y = (w - S.w0) / S.ds;
  const i = Math.floor(x), j = Math.floor(y);
  let sum = 0, k = 0;
  for (const [a, b] of [[0, 0], [1, 0], [0, 1], [1, 1]]) {
    const p = i + a, q = j + b;
    if (p < 0 || q < 0 || p >= S.nu || q >= S.nw) continue;
    const v = z[q * S.nu + p];
    if (v !== v) continue;
    const f = (a ? x - i : 1 - x + i) * (b ? y - j : 1 - y + j) + 1e-4;
    sum += v * f; k += f;
  }
  return k > 0.24 ? sum / k : NaN;
}

/** Where a point falls among a patch's faces: a flat list of faces per square. */
class Where {
  constructor(P, tris, s) {
    this.P = P; this.T = tris; this.s = s;
    let u0 = Infinity, w0 = Infinity, u1 = -Infinity, w1 = -Infinity;
    for (let i = 0; i < P.length; i += 2) { u0 = Math.min(u0, P[i]); u1 = Math.max(u1, P[i]); w0 = Math.min(w0, P[i + 1]); w1 = Math.max(w1, P[i + 1]); }
    this.u0 = u0; this.w0 = w0; this.u1 = u1; this.w1 = w1;
    this.nu = Math.max(1, Math.ceil((u1 - u0) / s) + 1); this.nw = Math.max(1, Math.ceil((w1 - w0) / s) + 1);
    this.cells = new Array(this.nu * this.nw);
    for (let t = 0; t < tris.length / 3; t++) {
      const a = tris[t * 3] * 2, b = tris[t * 3 + 1] * 2, c = tris[t * 3 + 2] * 2;
      this.over(Math.min(P[a], P[b], P[c]), Math.min(P[a + 1], P[b + 1], P[c + 1]), Math.max(P[a], P[b], P[c]), Math.max(P[a + 1], P[b + 1], P[c + 1]),
        (q) => { (this.cells[q] || (this.cells[q] = [])).push(t); });
    }
  }

  over(a, b, c, d, fn) {
    const i0 = Math.max(0, Math.floor((a - this.u0) / this.s)), i1 = Math.min(this.nu - 1, Math.floor((c - this.u0) / this.s));
    const j0 = Math.max(0, Math.floor((b - this.w0) / this.s)), j1 = Math.min(this.nw - 1, Math.floor((d - this.w0) / this.s));
    for (let j = j0; j <= j1; j++) for (let i = i0; i <= i1; i++) fn(j * this.nu + i);
  }

  bary(t, u, w) {
    const { P, T } = this;
    const a = T[t * 3] * 2, b = T[t * 3 + 1] * 2, c = T[t * 3 + 2] * 2;
    const d = (P[b] - P[a]) * (P[c + 1] - P[a + 1]) - (P[c] - P[a]) * (P[b + 1] - P[a + 1]);
    if (Math.abs(d) < 1e-12) return null;
    const x = ((P[b] - u) * (P[c + 1] - w) - (P[c] - u) * (P[b + 1] - w)) / d;
    const y = ((P[c] - u) * (P[a + 1] - w) - (P[a] - u) * (P[c + 1] - w)) / d;
    return [x, y, 1 - x - y];
  }

  /** The face a point is in, and where in it. */
  find(u, w) {
    if (!(u >= this.u0 && w >= this.w0 && u <= this.u1 && w <= this.w1)) return null;
    const q = Math.floor((w - this.w0) / this.s) * this.nu + Math.floor((u - this.u0) / this.s);
    for (const t of this.cells[q] || []) {
      const b = this.bary(t, u, w);
      if (b && b[0] >= -1e-6 && b[1] >= -1e-6 && b[2] >= -1e-6) return [t, b];
    }
    return null;
  }
}

/**
 * A hit. `c` the point struck and `n` the way her plate faces there (out of
 * her); `r` how big a hole it makes; `out` for a burst inside her (her plate
 * goes the way it faces, not in). Options: `depth` how far she is driven in at
 * the middle, `zone` how far out the plate is drawn in, `thick` metres of
 * steel, `wrap` whether to go over a deck edge, `limit` the furthest in anything
 * may go, `down` which way is down in her frame, `parts` her plating,
 * `inner` what is inside her, `skip(part, t)` a fitting (moved, never cut).
 *
 * Works out everything first and touches nothing: returns null when there is
 * no plate there to lay a sheet on, else { sheet, fine, jobs, field, ... } for
 * `press` to put on her. `laying` is the same a piece at a time.
 */
export const lay = (how) => through(laying(how));
export function* laying({ parts, c, n, r, out = false, depth = null, zone = null, thick = 0.02, wrap = true, limit = Infinity,
  down = [0, -1, 0], seed = 1, skip = null, power = 1, arms = null, coarse = 1, sag = 0.035, way = null }) {
  const rnd = dice(seed + 7);
  // Thick plate gives less and tears less.
  const give = clamp(1 - (thick - 0.025) * 3.2, 0.2, 1);
  const Rd = zone || r * (1.75 + 0.55 * give) + 0.5;
  const D = Math.min(limit, (depth == null ? r * 0.5 : depth) * (0.35 + 0.65 * give) * power);
  // A few hundred corners for a shell's hole, two thousand for a torpedo's.
  let s = clamp(Rd / (7.5 + 9.5 * clamp((r - 0.6) / 3, 0, 1)), 0.08, 0.5) * coarse;
  const side = Math.abs(n[1]) < 0.62;
  const near = yield* findNear(parts, c, Rd * 1.45 + 1.5, skip);
  if (!near.length) return null;
  yield;
  // The way her plate faces, over the whole of what is struck and not only
  // the one piece of it: her side, not a rubbing strake.
  {
    const s0 = [0, 0, 0];
    let turn = 0;
    for (const [part, t] of near) {
      if ((++turn & 2047) === 0) yield;
      const pa = part.mesh.geometry.attributes.position.array, ia = part.idx.array, o = t * 3;
      const A = ia[o] * 3, B = ia[o + 1] * 3, C = ia[o + 2] * 3;
      const f = cross([pa[B] - pa[A], pa[B + 1] - pa[A + 1], pa[B + 2] - pa[A + 2]], [pa[C] - pa[A], pa[C + 1] - pa[A + 1], pa[C + 2] - pa[A + 2]]);
      const a = Math.hypot(...f);
      if (a < 1e-8) continue;
      const k = dot(f, n) / a;
      if (Math.abs(k) < 0.8) continue;
      const m = [(pa[A] + pa[B] + pa[C]) / 3 - c[0], (pa[A + 1] + pa[B + 1] + pa[C + 1]) / 3 - c[1], (pa[A + 2] + pa[B + 2] + pa[C + 2]) / 3 - c[2]];
      if (Math.hypot(...m) > Rd || Math.abs(dot(m, n)) > 0.8) continue;
      for (let j = 0; j < 3; j++) s0[j] += f[j] * Math.sign(k);
    }
    if (Math.hypot(...s0) > 1e-6) n = norm(s0);
  }
  const F = new Flat(c, n, side ? [0, 1, 0] : [1, 0, 0]);
  const half = Rd + s * 1.5;
  const ds = clamp(s * 0.45, 0.08, 0.2);
  const m0 = Math.ceil(half / ds) + 1;
  const lo = -Math.max(1.6, Rd * 0.55), hi = Math.max(1.2, Rd * 0.5);
  const S1 = yield* survey(near, F, -m0 * ds, -m0 * ds, m0 * 2 + 1, m0 * 2 + 1, ds, lo, hi, 0.3);
  yield;
  const z1 = follow(S1, m0, m0, 0);
  yield;
  if (!(readAt(S1, z1, 0, 0) === readAt(S1, z1, 0, 0))) {
    let any = 0;
    for (const v of z1) if (v === v) any++;
    if (any < 6) return null;
  }

  // ---- her side's upper edge, and the deck in from it ----
  const nu = Math.max(8, Math.round((half * 2) / s) + 1);
  s = (half * 2) / (nu - 1);
  let edge = null, deckF = null, S2 = null, z2 = null, inw = null;
  if (side && wrap) {
    const e = new Float32Array(nu).fill(NaN);
    let k = 0;
    for (let i = 0; i < nu; i++) {
      const u = -half + i * s;
      // Up her side from where she was struck till it runs out.
      let w = Math.min(0, half * 0.2), top = NaN, miss = 0;
      for (; w <= half + 0.01; w += ds) {
        const v = readAt(S1, z1, u, w);
        if (v === v) { top = w; miss = 0; } else if (++miss > 3) break;
      }
      if (top === top && top < half - ds * 2) { e[i] = top; k++; }
    }
    if (k > nu * 0.6) {
      // Inboard: into her, level.
      inw = norm([-n[0], 0, -n[2]]);
      const mid = e.filter((v) => v === v).sort((a, b) => a - b)[k >> 1];
      const eo = readAt(S1, z1, 0, mid - ds);
      const pe = F.at(0, mid, eo === eo ? eo : 0);
      deckF = new Flat(pe, [0, 1, 0], inw);
      if (dot(deckF.e1, F.e1) < 0) deckF.e1 = deckF.e1.map((q) => -q);
      const m2 = Math.ceil((half * 1.0) / ds) + 1, n2 = Math.ceil((half * 0.8) / ds) + 8;
      S2 = yield* survey(near, deckF, -m2 * ds, -8 * ds, m2 * 2 + 1, n2, ds, -1.8, 0.7, 0.6);
      z2 = follow(S2, m2, 8 + Math.ceil(0.7 / ds), 0, 0.5);
      let ok = 0, tried = 0;
      for (let i = 0; i < nu; i++) {
        if (e[i] !== e[i]) continue;
        const u = -half + i * s;
        const wo = readAt(S1, z1, u, e[i] - ds);
        const p = F.at(u, e[i], wo === wo ? wo : 0);
        const du = deckF.u(...p), dw = deckF.w(...p);
        tried++;
        let y = NaN;
        for (const q of [0.35, 0.6, 0.9, 1.3]) { const v = readAt(S2, z2, du, dw + q); if (v === v) { y = v; break; } }
        if (y !== y) { e[i] = NaN; continue; }
        // A bulwark stands above her deck: the sheet turns in at the deck.
        const dy = deckF.c[1] + y - p[1];
        if (Math.abs(dy) < 2) { e[i] += dy / Math.max(0.3, F.e2[1]); ok++; } else e[i] = NaN;
      }
      if (ok > tried * 0.7 && ok > nu * 0.5) {
        edge = e;
        for (let i = 0; i < nu; i++) if (e[i] !== e[i]) { let a = i, b = i; while (a >= 0 && e[a] !== e[a]) a--; while (b < nu && e[b] !== e[b]) b++; edge[i] = a < 0 ? e[b] : b >= nu ? e[a] : e[a] + (e[b] - e[a]) * (i - a) / (b - a); }
        // A break in her deck (a forecastle's end) is a step, not a slope: held to what a sheet can follow.
        const sm = edge.slice();
        for (let i = 0; i < nu; i++) { let q = 0, m = 0; for (let j = -2; j <= 2; j++) if (i + j >= 0 && i + j < nu) { q += edge[i + j]; m++; } sm[i] = q / m; }
        edge = sm;
        if (Math.min(...edge) < s * 1.2 - half * 0.9) edge = null;
      }
    }
  }
  if (!edge) { deckF = null; S2 = null; }
  yield;

  // ---- the sheet ----
  const rows = [];
  const wTop = (i) => (edge ? edge[i] : half);
  const nw = Math.max(6, Math.round(((edge ? edge.reduce((a, b) => a + b) / nu : half) + half) / s) + 1);
  const nd = edge ? Math.max(4, Math.round((half * 0.62) / s)) : 0;
  const N = nu * (nw + nd);
  const id = new Int32Array(N).fill(-1);
  const rest = [], held = [], line = [], heavy = [], uvS = [], uvD = [], grid = [];
  // Her frames: every so far along her, and her decks and stringers up her.
  const bay = clamp(r * 0.42, s * 3, 2.4), ph = rnd() * bay, bayW = bay * 1.35, phw = rnd() * bayW;
  const frameAt = (x, b, p) => { const q = ((x + p) % b + b) % b; return Math.min(q, b - q) < s * 0.55 ? 1 : 0; };
  for (let j = 0; j < nw + nd; j++) for (let i = 0; i < nu; i++) {
    const rimmed = i === 0 || j === 0 || i === nu - 1 || j === nw + nd - 1;
    const corner = edge && j === nw - 1;
    const ju = rimmed ? 0 : (rnd() - 0.5) * 0.46 * s, jw = rimmed || corner ? 0 : (rnd() - 0.5) * 0.46 * s;
    const u = -half + i * s + ju;
    if (j < nw) {
      const f = j / (nw - 1);
      const t = clamp((u + half) / s, 0, nu - 1), i0 = Math.min(nu - 2, Math.floor(t));
      const top = wTop(i0) + (wTop(i0 + 1) - wTop(i0)) * (t - i0);
      const w = -half + (top + half) * f + jw;
      let o = readAt(S1, z1, u, corner ? w - ds * 0.7 : w);
      if (corner && o !== o) o = readAt(S1, z1, u, w - ds * 2);
      if (o !== o) continue;
      id[j * nu + i] = rest.length / 3;
      const p = F.at(u, w, o);
      rest.push(...p); uvS.push(u, w); uvD.push(corner ? deckF.u(...p) : NaN, corner ? deckF.w(...p) : NaN);
      line.push(corner ? 1 : Math.max(frameAt(u, bay, ph), frameAt(w, bayW, phw) * 0.7));
      heavy.push(1);
    } else {
      const k = j - nw + 1;
      const e = id[(nw - 1) * nu + i];
      if (e < 0) continue;
      const du = uvD[e * 2] + ju, dw = uvD[e * 2 + 1] + k * s + jw;
      const o = readAt(S2, z2, du, dw);
      if (o !== o) continue;
      id[j * nu + i] = rest.length / 3;
      rest.push(...deckF.at(du, dw, o)); uvS.push(NaN, NaN); uvD.push(du, dw);
      line.push(Math.max(frameAt(du, bay, ph), 0));
      heavy.push(1);
    }
    held.push(rimmed ? 1 : 0); grid.push(i, j);
  }
  const tris = [];
  const cellHas = new Uint8Array((nu - 1) * (nw + nd - 1));
  for (let j = 0; j < nw + nd - 1; j++) for (let i = 0; i < nu - 1; i++) {
    const a = id[j * nu + i], b = id[j * nu + i + 1], cc = id[(j + 1) * nu + i], d = id[(j + 1) * nu + i + 1];
    const put = (p, q, m) => { if (p >= 0 && q >= 0 && m >= 0) { tris.push(p, q, m); cellHas[j * (nu - 1) + i] = 1; } };
    if (rnd() < 0.5) { put(a, b, d); put(a, d, cc); } else { put(a, b, cc); put(b, d, cc); }
  }
  if (tris.length < 60) return null;
  // Wound to face out of her: her side by `n`, her deck up.
  {
    const o = tris[0] * 3, p = tris[1] * 3, q = tris[2] * 3;
    const f = cross([rest[p] - rest[o], rest[p + 1] - rest[o + 1], rest[p + 2] - rest[o + 2]], [rest[q] - rest[o], rest[q + 1] - rest[o + 1], rest[q + 2] - rest[o + 2]]);
    if (dot(f, n) < 0) for (let t = 0; t < tris.length; t += 3) { const h = tris[t + 1]; tris[t + 1] = tris[t + 2]; tris[t + 2] = h; }
  }
  // Where the plate that was struck ends at a corner of her -- the side of a
  // deckhouse, a bulkhead -- it is fast to the next one, and holds.
  {
    const at = new Map();
    for (let t = 0; t < tris.length; t += 3) for (let k = 0; k < 3; k++) {
      const p = tris[t + k], q = tris[t + (k + 1) % 3], key = p < q ? p * 65536 + q : q * 65536 + p;
      at.set(key, (at.get(key) || 0) + 1);
    }
    for (const [key, m] of at) if (m === 1) { held[Math.floor(key / 65536)] = 1; held[key % 65536] = 1; }
  }
  // What stands on her deck holds it: a deckhouse's sides, a gun's barbette.
  let seen = 0;
  if (edge) for (const [part, t] of near) {
    if ((++seen & 2047) === 0) yield;
    const pa = part.mesh.geometry.attributes.position.array, ia = part.idx.array, o = t * 3;
    const A = ia[o] * 3, B = ia[o + 1] * 3, C = ia[o + 2] * 3;
    const y0 = Math.min(pa[A + 1], pa[B + 1], pa[C + 1]) - deckF.c[1], y1 = Math.max(pa[A + 1], pa[B + 1], pa[C + 1]) - deckF.c[1];
    if (y1 - y0 < 1.3 || y0 > 1 || y1 < 1.2) continue;
    const u0 = Math.min(...[A, B, C].map((v) => deckF.u(pa[v], pa[v + 1], pa[v + 2]))), u1 = Math.max(...[A, B, C].map((v) => deckF.u(pa[v], pa[v + 1], pa[v + 2])));
    const w0 = Math.min(...[A, B, C].map((v) => deckF.w(pa[v], pa[v + 1], pa[v + 2])));
    if (w0 < 1.1) continue;
    if (u1 - u0 < 0.3) continue;
    for (let i = 0; i < held.length; i++) if (uvD[i * 2] > u0 - s * 0.5 && uvD[i * 2] < u1 + s * 0.5 && uvD[i * 2 + 1] > w0 - s * 0.6) held[i] = 1;
  }
  yield;
  const sheet = new Sheet({ rest, tris, held, line, heavy });
  yield;

  // ---- the blow ----
  const dirIn = out ? n : n.map((q) => -q);
  const along = way ? norm(way) : null;
  const into = along && !out ? norm([0, 1, 2].map((k) => dirIn[k] * 0.8 + along[k] * 0.35)) : dirIn;
  const nv = held.length;
  const lean = 0.85 + rnd() * 0.4;        // longer fore and aft than up and down, some of them
  const dist = new Float64Array(nv);
  let mid = -1, md = Infinity;
  for (let i = 0; i < nv; i++) {
    const u = uvS[i * 2];
    if (u === u) dist[i] = Math.hypot(u / lean, uvS[i * 2 + 1]);
    else {
      // Over her deck edge: up her side to it, and in.
      const e = id[(nw - 1) * nu + grid[i * 2]];
      const ue = e >= 0 ? uvS[e * 2] : 0, we = e >= 0 ? uvS[e * 2 + 1] : 0;
      dist[i] = Math.hypot(ue / lean, we + Math.max(0, uvD[i * 2 + 1] - (e >= 0 ? uvD[e * 2 + 1] : 0)));
    }
    if (!held[i] && dist[i] < md) { md = dist[i]; mid = i; }
  }
  if (mid < 0) return null;
  const isDeck = (i) => uvS[i * 2] !== uvS[i * 2];
  // Her middle shattered: tears run out from it, some along her seams (level,
  // and up a frame), some anyhow, further the thinner she is.
  const count = arms == null ? Math.round(clamp(4 + give * 3 + rnd() * 2, 4, 9)) : arms;
  const tearing = arms !== 0;
  if (count) {
    const a0 = rnd() * 6.28;
    for (let k = 0; k < count; k++) {
      let a = a0 + (k + (rnd() - 0.5) * 0.55) / count * 6.2832;
      if (side && rnd() < 0.45) a = Math.round(a / 1.5708) * 1.5708 + (rnd() - 0.5) * 0.3;
      const d = [0, 1, 2].map((q) => F.e1[q] * Math.cos(a) + F.e2[q] * Math.sin(a));
      sheet.run(mid, d, r * (0.4 + rnd() * 0.95) * (0.5 + 0.5 * give), rnd, 0.7);
    }
  }
  const V = 26;
  const dt = (s * 0.34) / V;
  const fineness = clamp((r - 0.6) / 3, 0, 1);
  const steps = Math.round(38 + 22 * fineness), settle = Math.round(22 + 18 * fineness);
  const tr = new Float64Array(sheet.nt), deckT = new Uint8Array(sheet.nt), jag = new Float64Array(sheet.nt);
  for (let t = 0; t < sheet.nt; t++) {
    let q = 0, dk = 0;
    for (let k = 0; k < 3; k++) { q += dist[tris[t * 3 + k]] / 3; if (isDeck(tris[t * 3 + k])) dk = 1; }
    tr[t] = q; deckT[t] = dk; jag[t] = 0.6 + rnd() * 0.8;
  }
  const prof = (d) => (d >= Rd ? 0 : (1 - (d / Rd) ** 2) ** 2);
  const body = Rd * 1.0;
  const k0 = V * clamp(D / (Rd * 0.42), 0.15, 1);
  const A = (V * V) / Math.max(0.4, r) * 1.6;
  // The gas goes on bearing on what it has laid open until it has laid it over.
  const lift = side && !out ? 0.1 : 0;
  yield* sheet.striking({
    into, dt, steps, settle, seed, tearing, fastest: V * 1.3,
    kick: (i) => { const v = sheet.of[i]; return k0 * prof(dist[v]) * (isDeck(v) ? 0.12 : 1) * (0.9 + 0.2 * rnd()); },
    push: (t, time) => {
      const q = tr[t];
      if (deckT[t]) return q < body && time < steps * dt * 0.6 ? -A * lift * (1 - q / body) * jag[t] * (out ? -1 : 1) : 0;
      if (q > r * 1.25) return 0;
      const f = 1 - q / (r * 1.25);
      return (out ? -1 : 1) * A * f * jag[t] * give * clamp(power, 0.6, 1.4);
    },
    down: down.map((q) => q * (V * V) / Math.max(0.5, r) * 0.012),
    stretch: 0.1 + thick * 0.5, stiff: 0.22 + (1 - give) * 0.5, crease: 0.015, crush: 0.86, rounds: 3, ease: Math.round(36 + 34 * fineness), drag: V / r * 0.25,
    grain: side ? (x, y, z) => { const m = Math.abs(x * F.e1[0] + y * F.e1[1] + z * F.e1[2]), v = Math.abs(x * F.e2[0] + y * F.e2[1] + z * F.e2[2]); return Math.max(m, v) > 0.94 ? 1 : 0; } : null,
    floor: stops({ c, n: dirIn, far: Math.min(limit, Math.max(D * 2.2, r * 1.15)), back: 0.12 + r * 0.14, sheet, isDeck, sag: Math.max(0.5, D * 0.8), lift: 0.35 + r * 0.16 }),
  });
  // It dies out into her: no line where the sheet was laid.
  for (let i = 0; i < sheet.n; i++) {
    const v = sheet.of[i];
    if (held[v]) continue;
    const gi = grid[v * 2], gj = grid[v * 2 + 1];
    const rim = Math.min(gi, nu - 1 - gi, gj, nw + nd - 1 - gj) / 4.5;
    const k = ramp(rim) * ramp((1.32 - dist[v] / Rd) / 0.5);
    if (k < 1) for (let q = 0; q < 3; q++) sheet.x[i * 3 + q] = sheet.rest[v * 3 + q] + (sheet.x[i * 3 + q] - sheet.rest[v * 3 + q]) * k;
  }
  yield;
  const fine = sheet.finer(r < 1.5 ? Infinity : sag * coarse);
  yield;
  const bent = new Bent({ F, deckF, sheet, fine, s, half, nu, nw, nd, id, uvS, uvD, edge, held, r, Rd, c, n, out, give, thick, seed, dist, near, skip, tris, grid, read: { S1, z1 } });
  yield* bent.take();
  return bent;
}

/**
 * How far any of it may go. Driven in: no further than `far`, with her
 * machinery and her other side behind it; and hardly at all back out past where
 * her side stood (`back`), since what drove it in is what is out there. Her
 * deck: down no further than `sag` and up no further than `lift`.
 */
function stops({ c, n, far, back, sheet, isDeck, sag, lift }) {
  const rest = sheet.rest, soft = (d, m) => (d <= m * 0.75 ? d : m * 0.75 + m * 0.25 * (1 - Math.exp(-(d - m * 0.75) / (m * 0.25))));
  return (x, o, v) => {
    const r = v * 3;
    if (isDeck(v)) {
      const d = x[o + 1] - rest[r + 1];
      const e = d < 0 ? -soft(-d, sag) : soft(d, lift);
      x[o + 1] += e - d;
    }
    const d = (x[o] - rest[r]) * n[0] + (x[o + 1] - rest[r + 1]) * n[1] + (x[o + 2] - rest[r + 2]) * n[2];
    const e = d >= 0 ? soft(d, far) : -soft(-d, back);
    if (e !== d) for (let k = 0; k < 3; k++) x[o + k] += n[k] * (e - d);
  };
}

/** What became of a sheet, and how it carries whatever is near it. */
class Bent {
  constructor(o) {
    Object.assign(this, o);
  }

  /** What it needs to know of itself before it can carry anything, a piece at a time. */
  *take() {
    const { fine, F, deckF } = this;
    // How sharply the plate turns at each corner of it, a metre.
    const fan = fine.fan = new Float64Array(fine.hurt.length);
    for (let t = 0; t < fine.tris.length; t += 3) for (let k = 0; k < 3; k++) {
      const a = fine.tris[t + k] * 3, b = fine.tris[t + (k + 1) % 3] * 3, A = fine.p1, M = fine.n1;
      const l = Math.hypot(A[a] - A[b], A[a + 1] - A[b + 1], A[a + 2] - A[b + 2]) || 1;
      const f = Math.hypot(M[a] - M[b], M[a + 1] - M[b + 1], M[a + 2] - M[b + 2]) / Math.max(l, 0.05);
      if (f > fan[a / 3]) fan[a / 3] = f;
      if (f > fan[b / 3]) fan[b / 3] = f;
    }
    yield;
    // The fine sheet flat again, side and deck, to find her triangles in.
    const nf = fine.tris.length / 3, nv = fine.hurt.length;
    const deckTri = new Uint8Array(nf), lay = new Uint8Array(this.sheet.nt);
    for (let t = 0; t < this.sheet.nt; t++) {
      let dk = 0;
      for (let k = 0; k < 3; k++) if (this.uvS[this.tris[t * 3 + k] * 2] !== this.uvS[this.tris[t * 3 + k] * 2]) dk = 1;
      lay[t] = dk;
    }
    for (let t = 0; t < nf; t++) deckTri[t] = lay[fine.from[t]];
    this.deckTri = deckTri;
    const flat = (Q) => { const P = new Float64Array(nv * 2); for (let i = 0; i < nv; i++) { P[i * 2] = Q.u(fine.p0[i * 3], fine.p0[i * 3 + 1], fine.p0[i * 3 + 2]); P[i * 2 + 1] = Q.w(fine.p0[i * 3], fine.p0[i * 3 + 1], fine.p0[i * 3 + 2]); } return P; };
    const mk = (Q, dk) => {
      const P = flat(Q), T = [], from = [];
      for (let t = 0; t < nf; t++) if (deckTri[t] === dk) { T.push(fine.tris[t * 3], fine.tris[t * 3 + 1], fine.tris[t * 3 + 2]); from.push(t); }
      if (!T.length) return null;
      // As far as it moved at all: past that her plate is left whole.
      const box = [Infinity, Infinity, -Infinity, -Infinity];
      for (const v of T) {
        const o = v * 3;
        if (Math.abs(fine.p1[o] - fine.p0[o]) + Math.abs(fine.p1[o + 1] - fine.p0[o + 1]) + Math.abs(fine.p1[o + 2] - fine.p0[o + 2]) < 0.004) continue;
        box[0] = Math.min(box[0], P[v * 2]); box[1] = Math.min(box[1], P[v * 2 + 1]); box[2] = Math.max(box[2], P[v * 2]); box[3] = Math.max(box[3], P[v * 2 + 1]);
      }
      const m = this.s;
      return { flat: Q, W: new Where(P, T, this.s * 0.75), P, T, from, box: [box[0] - m, box[1] - m, box[2] + m, box[3] + m] };
    };
    this.faces = [mk(F, 0)].filter(Boolean);
    yield;
    const over = deckF ? mk(deckF, 1) : null;
    if (over) this.faces.push(over);
    yield;
    // How everything near it goes, smoothed over tears: for her rails, her
    // frames, and what is behind her plate.
    const { nu, nw, nd } = this, N = nu * (nw + nd);
    const D = new Float64Array(N * 3), have = new Float64Array(N);
    const sum = new Float64Array(this.sheet.nv * 3), num = new Float64Array(this.sheet.nv);
    for (let i = 0; i < this.sheet.n; i++) { const v = this.sheet.of[i]; num[v]++; for (let k = 0; k < 3; k++) sum[v * 3 + k] += this.sheet.x[i * 3 + k] - this.sheet.rest[v * 3 + k]; }
    for (let q = 0; q < N; q++) { const v = this.id[q]; if (v < 0) continue; have[q] = 1; for (let k = 0; k < 3; k++) D[q * 3 + k] = sum[v * 3 + k] / num[v]; }
    for (let pass = 0; pass < 5; pass++) {
      const E = D.slice(), h = have.slice();
      for (let j = 0; j < nw + nd; j++) for (let i = 0; i < nu; i++) {
        const q = j * nu + i;
        if (i === 0 || i === nu - 1 || j === 0 || j === nw + nd - 1) { if (!have[q]) h[q] = 1; continue; }
        if (have[q] && pass > 2) continue;
        let m = have[q] ? 2 : 0, a = D[q * 3] * m, b = D[q * 3 + 1] * m, cc = D[q * 3 + 2] * m;
        for (const p of [q - 1, q + 1, q - nu, q + nu]) if (have[p]) { m++; a += D[p * 3]; b += D[p * 3 + 1]; cc += D[p * 3 + 2]; }
        if (m) { E[q * 3] = a / m; E[q * 3 + 1] = b / m; E[q * 3 + 2] = cc / m; h[q] = 1; }
      }
      D.set(E); have.set(h);
    }
    yield;
    // What is near the plate goes with the dent, not with a flap that has been
    // laid right over: held to what the plate as a whole did, and smooth.
    const most = 0.35 + this.r * 0.5;
    for (let q = 0; q < N; q++) {
      const l = Math.hypot(D[q * 3], D[q * 3 + 1], D[q * 3 + 2]);
      if (l > most * 0.5) { const k = (most * 0.5 + most * 0.5 * (1 - Math.exp(-(l - most * 0.5) / (most * 0.5)))) / l; D[q * 3] *= k; D[q * 3 + 1] *= k; D[q * 3 + 2] *= k; }
    }
    for (let pass = 0; pass < 6; pass++) {
      const E = D.slice();
      for (let j = 1; j < nw + nd - 1; j++) for (let i = 1; i < nu - 1; i++) {
        const q = (j * nu + i) * 3;
        for (let k = 0; k < 3; k++) D[q + k] = E[q + k] * 0.4 + (E[q - 3 + k] + E[q + 3 + k] + E[q - nu * 3 + k] + E[q + nu * 3 + k]) * 0.15;
      }
    }
    this.D = D;
    this.deepest = 0;
    for (let q = 0; q < N; q++) this.deepest = Math.max(this.deepest, Math.hypot(D[q * 3], D[q * 3 + 1], D[q * 3 + 2]));
    this.behind = Math.max(2.2, this.deepest * 2.4);
  }

  /**
   * Whether a triangle (its corners' places in `pa`) can be moved by this at
   * all. False only where `carry` would be false for every point of it: nine
   * in ten of what stands within reach of a hit, and not worth another look.
   */
  touches(pa, A, B, C) {
    const L = this.lies || (this.lies = this.bounds());
    for (let g = 0; g < 2; g++) {
      const Q = L[g];
      if (!Q) continue;
      const { c, e1, e2, n } = Q.flat;
      const ax = pa[A] - c[0], ay = pa[A + 1] - c[1], az = pa[A + 2] - c[2];
      const bx = pa[B] - c[0], by = pa[B + 1] - c[1], bz = pa[B + 2] - c[2];
      const cx = pa[C] - c[0], cy = pa[C + 1] - c[1], cz = pa[C + 2] - c[2];
      let in3 = true;
      for (let q = 0; q < 3; q++) {
        const e = q === 0 ? e1 : q === 1 ? e2 : n, lo = Q.lo[q], hi = Q.hi[q];
        const a = ax * e[0] + ay * e[1] + az * e[2], b = bx * e[0] + by * e[1] + bz * e[2], d = cx * e[0] + cy * e[1] + cz * e[2];
        if ((a < lo && b < lo && d < lo) || (a > hi && b > hi && d > hi)) { in3 = false; break; }
      }
      if (in3) return true;
    }
    return false;
  }

  /** Where it can reach: a box on her side, and one on her deck. */
  bounds() {
    const { F, deckF, half, behind, s, nd, id, nu, nw, uvD, edge } = this, m = 0.1;
    this.offAt(0, 0);
    let o0 = 0, o1 = 0;
    for (const o of this.offs) if (o === o) { if (o < o0) o0 = o; if (o > o1) o1 = o; }
    const out = [{ flat: F, lo: [-half - m, -half - m, o0 - behind - m], hi: [half + m, (edge ? Math.max(half, ...edge) + 2.2 : Infinity) + m, o1 + 1.6 + m] }, null];
    if (deckF) {
      let w0 = Infinity, w1 = -Infinity;
      for (let i = 0; i < nu; i++) { const e = id[(nw - 1) * nu + i], q = e >= 0 ? uvD[e * 2 + 1] : 0; if (q < w0) w0 = q; if (q > w1) w1 = q; }
      out[1] = { flat: deckF, lo: [-half - s - m, w0 - 0.6 - m, -behind - m], hi: [half + s + m, w1 + (nd + 1) * s + m, 3.7 + m] };
    }
    return out;
  }

  field(i, j, out) {
    const { nu, nw, nd, D } = this;
    if (!(i > 0 && j > 0 && i < nu - 1 && j < nw + nd - 1)) { out[0] = out[1] = out[2] = 0; return out; }
    const a = Math.floor(i), b = Math.floor(j), f = i - a, g = j - b;
    for (let k = 0; k < 3; k++) {
      const p = D[(b * nu + a) * 3 + k], q = D[(b * nu + a + 1) * 3 + k], u = D[((b + 1) * nu + a) * 3 + k], v = D[((b + 1) * nu + a + 1) * 3 + k];
      out[k] = (p + (q - p) * f) * (1 - g) + (u + (v - u) * f) * g;
    }
    return out;
  }

  /** How a point of hers that is not in the sheet goes: with the plate, less the further it is off it. */
  carry(x, y, z, out) {
    const { F, deckF, half, s, nu, nw, edge } = this;
    const u = F.u(x, y, z), w = F.w(x, y, z), o = F.off(x, y, z);
    out[0] = out[1] = out[2] = 0;
    if (u < -half || u > half) return false;
    const i = (u + half) / s;
    const top = edge ? edge[Math.min(nu - 1, Math.max(0, Math.round(i)))] : half;
    let w1 = 0, w2 = 0;
    const A = this.t1 || (this.t1 = [0, 0, 0]), B = this.t2 || (this.t2 = [0, 0, 0]);
    // Her side.
    {
      const over = edge ? Math.max(0, w - top) : 0;
      const j = (Math.min(w, top) + half) / (top + half) * (nw - 1);
      const base = this.offAt(i, j);
      const d = base === base ? base - o : -o;
      const f = d >= 0 ? 1 - d / this.behind : 1 + d / 1.6;
      w1 = clamp(f, 0, 1) * clamp(1 - over / 2.2, 0, 1);
      if (w1 > 0) this.field(i, edge ? Math.min(j, nw - 1) : j, A);
    }
    if (deckF) {
      const du = deckF.u(x, y, z), dw = deckF.w(x, y, z), up = deckF.off(x, y, z);
      const e = this.id[(nw - 1) * nu + clamp(Math.round(i), 0, nu - 1)];
      const q = dw - (e >= 0 ? this.uvD[e * 2 + 1] : 0);
      if (q > -0.6) {
        const f = up >= 0 ? 1 - Math.max(0, up - 1.3) / 2.4 : 1 + up / this.behind;
        w2 = clamp(f, 0, 1);
        if (w2 > 0) this.field((du + half) / s, nw - 1 + Math.max(0, q) / s, B);
      }
    }
    const m = Math.max(1, w1 + w2);
    for (let k = 0; k < 3; k++) out[k] = (A[k] * (w1 > 0 ? w1 : 0) + B[k] * (w2 > 0 ? w2 : 0)) / m;
    return Math.abs(out[0]) + Math.abs(out[1]) + Math.abs(out[2]) > 1e-4;
  }

  /**
   * Where a point lying on the plate itself went, by the very face it is on:
   * so what meets the sheet at its edge (her bottom at the turn of her bilge, a
   * ledge) still meets it. Null off the plate.
   */
  onto(x, y, z, near, out) {
    const { fine } = this, { p0, p1, n0, n1, tris: T } = fine;
    for (const S of this.faces) {
      const g = S.W.find(S.flat.u(x, y, z), S.flat.w(x, y, z));
      if (!g) continue;
      const f = S.from[g[0]] * 3, b = g[1];
      let e = 0;
      const at = [0, 0, 0], r = [0, 0, 0], m0 = [0, 0, 0], m1 = [0, 0, 0];
      for (let j = 0; j < 3; j++) { const v = T[f + j] * 3; for (let c = 0; c < 3; c++) { at[c] += b[j] * p1[v + c]; r[c] += b[j] * p0[v + c]; m0[c] += b[j] * n0[v + c]; m1[c] += b[j] * n1[v + c]; } }
      const M0 = norm(m0), M1 = norm(m1);
      e = (x - r[0]) * M0[0] + (y - r[1]) * M0[1] + (z - r[2]) * M0[2];
      if (Math.abs(e) > near) continue;
      out[0] = at[0] + M1[0] * e - r[0] - M0[0] * e;
      out[1] = at[1] + M1[1] * e - r[1] - M0[1] * e;
      out[2] = at[2] + M1[2] * e - r[2] - M0[2] * e;
      return true;
    }
    return false;
  }

  /** How far her side stands off the flat frame at a place in the grid. */
  offAt(i, j) {
    if (!this.offs) {
      const { nu, nw, id, sheet, F } = this;
      const O = this.offs = new Float64Array(nu * nw).fill(NaN);
      for (let q = 0; q < nu * nw; q++) if (id[q] >= 0) { const v = id[q] * 3; O[q] = F.off(sheet.rest[v], sheet.rest[v + 1], sheet.rest[v + 2]); }
      for (let pass = 0; pass < 60; pass++) {
        let any = false;
        const P = O.slice();
        for (let b = 0; b < nw; b++) for (let a = 0; a < nu; a++) {
          const q = b * nu + a;
          if (P[q] === P[q]) continue;
          for (const p of [a > 0 ? q - 1 : -1, a < nu - 1 ? q + 1 : -1, b > 0 ? q - nu : -1, b < nw - 1 ? q + nu : -1]) if (p >= 0 && P[p] === P[p]) { O[q] = P[p]; any = true; break; }
        }
        if (!any) break;
      }
    }
    return this.offs[clamp(Math.round(j), 0, this.nw - 1) * this.nu + clamp(Math.round(i), 0, this.nu - 1)];
  }
}

/** Corner attributes of a buffer being added to. */
class Adding {
  constructor(part) {
    this.part = part;
    const geo = part.mesh.geometry;
    this.attrs = [];
    for (const name of Object.keys(geo.attributes)) {
      const A = geo.attributes[name];
      if (A.isInterleavedBufferAttribute) continue;
      this.attrs.push({ name, A, w: A.itemSize, add: [] });
    }
    this.v0 = part.vused || geo.attributes.position.count;
    this.nv = this.v0;
    this.slots = [];     // [t, a, b, c] her slot, its first piece
    this.extra = [];     // more pieces of it, on the end
    this.off = [];       // and which of hers each was cut from
    this.soot = [];
    // What she was painted, under what soot she has already (see sooted).
    const S = geo.userData.soot;
    this.paint = S ? S.paint : null; this.level = S ? S.level : null;
    this.rest = [];      // where each corner was
    this.kind = [];      // which of the ways below carried it (for a test)
    this.moved = [];     // corners of hers to lock
  }

  /** A corner between three of hers (weights), put at p with normal m. */
  corner(tri, b, p, m, shade, kind = 0) {
    const pa = this.part.mesh.geometry.attributes.position.array;
    for (let j = 0; j < 3; j++) this.rest.push(pa[tri[0] * 3 + j] * b[0] + pa[tri[1] * 3 + j] * b[1] + pa[tri[2] * 3 + j] * b[2]);
    this.kind.push(kind);
    for (const { name, A, w, add } of this.attrs) {
      if (name === 'position') { add.push(p[0], p[1], p[2]); continue; }
      if (name === 'normal') { add.push(m[0], m[1], m[2]); continue; }
      const arr = name === 'color' && this.paint ? this.paint : A.array;
      for (let j = 0; j < w; j++) add.push(arr[tri[0] * w + j] * b[0] + arr[tri[1] * w + j] * b[1] + arr[tri[2] * w + j] * b[2]);
    }
    const L = this.level;
    this.soot.push(L ? Math.min(shade, (L[tri[0]] * b[0] + L[tri[1]] * b[1] + L[tri[2]] * b[2]) / 255) : shade);
    return this.nv++;
  }

  /**
   * Corners that are one corner made one: every triangle of hers brings three
   * of its own, and where two of them meet, unbent or bent alike, theirs are
   * the same in every way. Without it a ship was left with three corners a
   * triangle, five times what she needs.
   */
  weld() { through(this.welding()); }

  *welding() {
    const n = this.nv - this.v0;
    if (n < 2) return;
    const { attrs, rest, soot, kind } = this;
    const size = 1 << Math.ceil(Math.log2(n * 1.5)), head = new Int32Array(size).fill(-1), next = new Int32Array(n), to = new Int32Array(n);
    const tol = attrs.map(({ name, A }) => (name === 'position' ? 5e-4 : name === 'normal' ? 0.03 : A.array instanceof Float32Array ? 2e-3 : 1.01));
    const same = (a, b) => {
      for (let j = 0; j < 3; j++) if (Math.abs(rest[a * 3 + j] - rest[b * 3 + j]) > 5e-4) return false;
      if (Math.abs(soot[a] - soot[b]) > 0.02) return false;
      for (let q = 0; q < attrs.length; q++) {
        const { add, w } = attrs[q], e = tol[q];
        for (let j = 0; j < w; j++) if (Math.abs(add[a * w + j] - add[b * w + j]) > e) return false;
      }
      return true;
    };
    let m = 0;
    for (let i = 0; i < n; i++) {
      if ((i & 2047) === 2047) yield;
      const o = i * 3;
      const h = (Math.imul(Math.round(rest[o] * 256), 73856093) ^ Math.imul(Math.round(rest[o + 1] * 256), 19349663) ^ Math.imul(Math.round(rest[o + 2] * 256), 83492791)) & (size - 1);
      let j = head[h], tries = 0;
      while (j >= 0 && tries < 24 && !same(j, i)) { j = next[j]; tries++; }
      if (j >= 0 && tries < 24) { to[i] = j; continue; }
      // Kept, moved down over what was not.
      if (m !== i) {
        for (let k = 0; k < 3; k++) rest[m * 3 + k] = rest[o + k];
        soot[m] = soot[i]; kind[m] = kind[i];
        for (const { add, w } of attrs) for (let k = 0; k < w; k++) add[m * w + k] = add[i * w + k];
      }
      to[i] = m; next[m] = head[h]; head[h] = m; m++;
    }
    rest.length = m * 3; soot.length = m; kind.length = m;
    for (const { add, w } of attrs) add.length = m * w;
    const v0 = this.v0;
    for (let i = 0; i < this.slots.length; i += 4) for (let k = 1; k < 4; k++) this.slots[i + k] = v0 + to[this.slots[i + k] - v0];
    for (let i = 0; i < this.extra.length; i++) this.extra[i] = v0 + to[this.extra[i] - v0];
    this.nv = v0 + m;
    // A sliver thinner than that is nothing now: gone from the list, and where
    // it was a triangle's first piece another of its pieces has that place.
    const { extra, off, slots } = this, flat = (a, b, c) => a === b || b === c || c === a, first = new Map();
    for (let i = 0; i < slots.length; i += 4) if (flat(slots[i + 1], slots[i + 2], slots[i + 3])) first.set(slots[i], i);
    let k = 0;
    for (let i = 0; i < off.length; i++) {
      const o = i * 3, a = extra[o], b = extra[o + 1], c = extra[o + 2];
      if (flat(a, b, c)) continue;
      const q = first.get(off[i]);
      if (q !== undefined) { slots[q + 1] = a; slots[q + 2] = b; slots[q + 3] = c; first.delete(off[i]); continue; }
      extra[k * 3] = a; extra[k * 3 + 1] = b; extra[k * 3 + 2] = c; off[k++] = off[i];
    }
    extra.length = k * 3; off.length = k;
  }

  face(t, a, b, c, first) { if (first) this.slots.push(t, a, b, c); else { this.extra.push(a, b, c); this.off.push(t); } }
}

/**
 * A sheet's lie put on her: her triangles in it cut along it and carried.
 * Returns the buffers to be added to (for Plating to write), and the ledger.
 */
export const press = (bent, how) => through(pressing(bent, how));
/** The same a piece at a time. Nothing of hers is touched till its answer is `put` on her. */
export function* pressing(bent, { parts, inner = [], skip = null, soot = 0.8 }) {
  const { faces, fine, r, Rd } = bent;
  const R = bent.half * 1.5 + bent.behind;
  const only = bent.touches ? (pa, a, b, c) => bent.touches(pa, a, b, c) : null;
  const near = yield* findNear(parts, bent.c, R, null, { only });
  const work = new Map();
  const addTo = (part) => { let a = work.get(part); if (!a) work.set(part, (a = new Adding(part))); return a; };
  const ledger = { before: 0, after: 0, tris: 0 };
  const D = [0, 0, 0], E0 = [0, 0, 0], E1 = [0, 0, 0], E2 = [0, 0, 0];
  const p0 = fine.p0, p1 = fine.p1, n0 = fine.n0, n1 = fine.n1, T = fine.tris;
  yield;
  let n = 0;
  for (const [part, t] of near) {
    if ((++n & 31) === 0) yield;
    const geo = part.mesh.geometry;
    const pa = geo.attributes.position.array, na = geo.attributes.normal ? geo.attributes.normal.array : null, ia = part.idx.array;
    const o = t * 3, tri = [ia[o], ia[o + 1], ia[o + 2]];
    const P = tri.map((v) => [pa[v * 3], pa[v * 3 + 1], pa[v * 3 + 2]]);
    const f = cross([P[1][0] - P[0][0], P[1][1] - P[0][1], P[1][2] - P[0][2]], [P[2][0] - P[0][0], P[2][1] - P[0][1], P[2][2] - P[0][2]]);
    const area = Math.hypot(...f);
    const fitted = skip && skip(part, t);
    let done = false;
    if (area > 1e-9 && !fitted) {
      const fnm = [f[0] / area, f[1] / area, f[2] / area];
      for (const S of faces) {
        if (Math.abs(dot(fnm, S.flat.n)) < 0.3) continue;
        const U = P.map((p) => [S.flat.u(...p), S.flat.w(...p)]);
        // Lies in the sheet? Its corners, and its middle, near the plate as laid.
        let hit = 0, off = false;
        const m = [0, 1, 2].map((k) => (P[0][k] + P[1][k] + P[2][k]) / 3);
        for (const [q, uw] of [[P[0], U[0]], [P[1], U[1]], [P[2], U[2]], [m, [(U[0][0] + U[1][0] + U[2][0]) / 3, (U[0][1] + U[1][1] + U[2][1]) / 3]]]) {
          const g = S.W.find(uw[0], uw[1]);
          if (!g) continue;
          const b = g[1], c = T_(S, g[0]);
          let e = 0;
          for (let k = 0; k < 3; k++) { const v = c[k] * 3; e += b[k] * ((q[0] - p0[v]) * n0[v] + (q[1] - p0[v + 1]) * n0[v + 1] + (q[2] - p0[v + 2]) * n0[v + 2]); }
          if (Math.abs(e) > SKIN) off = true; else hit++;
        }
        if (off) continue;
        if (!hit) {
          // A big plate with every corner outside it may still run through it.
          const x0 = Math.min(U[0][0], U[1][0], U[2][0]), x1 = Math.max(U[0][0], U[1][0], U[2][0]), y0 = Math.min(U[0][1], U[1][1], U[2][1]), y1 = Math.max(U[0][1], U[1][1], U[2][1]);
          if (x1 < S.W.u0 || x0 > S.W.u1 || y1 < S.W.w0 || y0 > S.W.w1) continue;
        }
        done = yield* cutIn(S, part, t, tri, P, U, f, na);
        break;
      }
    }
    if (done) continue;
    yield* loose(part, t, tri, P, na, fitted);
  }
  for (const part of inner) for (const [, t] of yield* findNear([part], bent.c, R, null, { only })) {
    if ((++n & 31) === 0) yield;
    const geo = part.mesh.geometry, pa = geo.attributes.position.array, na = geo.attributes.normal ? geo.attributes.normal.array : null, ia = part.idx.array, o = t * 3;
    const tri = [ia[o], ia[o + 1], ia[o + 2]];
    yield* loose(part, t, tri, tri.map((v) => [pa[v * 3], pa[v * 3 + 1], pa[v * 3 + 2]]), na, false, true);
  }
  for (const A of work.values()) { yield; yield* A.welding(); }
  yield;
  ledger.mended = yield* fasten(work);
  yield;
  return { work, ledger };

  function T_(S, k) { const t = S.from[k] * 3; return [T[t], T[t + 1], T[t + 2]]; }

  /** How black: hard round the hole, ragged, gone at the edge of the dent. */
  function shadeAt(d, edge, hurt, x, y, z) {
    const g = 0.5 + 0.5 * Math.sin(x * 1.7 + z * 1.1 + Math.sin(y * 2.3 + z * 0.7) * 1.6);
    const q = d / (r * (1.25 + 0.5 * g));
    let k = q < 1 ? 1 - q * q * 0.5 : Math.max(0, 0.5 * (1 - (q - 1) / 0.8));
    k = Math.min(1, k * (0.75 + 0.35 * g));
    // Torn edges and sharp folds are scraped to the metal: the soot sits
    // thinner on them.
    k *= 1 - 0.45 * edge * (1 - g * 0.5);
    return 1 - soot * k;
  }

  /**
   * One of her triangles cut along the sheet's lines and each piece carried by
   * the face it is in. What of it runs on past the sheet stays where it is.
   */
  function* cutIn(S, part, t, tri, P, U, f, na) {
    const W = S.W;
    // The pieces, as polygons of weights on her three corners.
    const x0 = Math.min(U[0][0], U[1][0], U[2][0]), x1 = Math.max(U[0][0], U[1][0], U[2][0]), y0 = Math.min(U[0][1], U[1][1], U[2][1]), y1 = Math.max(U[0][1], U[1][1], U[2][1]);
    const B = S.box;
    if (x1 <= B[0] || x0 >= B[2] || y1 <= B[1] || y0 >= B[3]) return false;
    // Cut fine already, by a hit before this one: it goes whole, with the face
    // its middle is in, and is not cut to powder.
    if (Math.max(len(P[0], P[1]), len(P[1], P[2]), len(P[2], P[0])) < bent.s * 0.8) return ride(S, part, t, tri, P, U, f, na);
    const cand = new Set();
    W.over(Math.max(x0, B[0]), Math.max(y0, B[1]), Math.min(x1, B[2]), Math.min(y1, B[3]), (q) => { for (const k of W.cells[q] || []) cand.add(k); });
    if (!cand.size) return false;
    let whole = [[1, 0, 0], [0, 1, 0], [0, 0, 1]];
    const uAt = (b) => b[0] * U[0][0] + b[1] * U[1][0] + b[2] * U[2][0], wAt = (b) => b[0] * U[0][1] + b[1] * U[1][1] + b[2] * U[2][1];
    const total = Math.abs((U[1][0] - U[0][0]) * (U[2][1] - U[0][1]) - (U[2][0] - U[0][0]) * (U[1][1] - U[0][1]));
    if (total < 1e-10) return false;
    let first = true, got = 0;
    // What runs on past where the plate moved, taken off in as few pieces as it goes.
    const past = [];
    for (const h of [(z) => uAt(z) - B[0], (z) => B[2] - uAt(z), (z) => wAt(z) - B[1], (z) => B[3] - wAt(z)]) {
      const o = clip(whole, (z) => -h(z));
      if (areaOf(o) > 1e-7) { past.push(o); whole = clip(whole, h); }
      if (!whole.length) return false;
    }
    const share = areaOf(whole);
    const A = addTo(part);
    const pieces = [];
    // One big plate may have thousands of the sheet's faces over it, and be a
    // tenth of a second's work by itself: it stops for breath too. (Nothing of
    // hers changes till all of it is done, so it finds things as it left them.)
    let turn = 0;
    for (const k of cand) {
      if ((++turn & 127) === 0) yield;
      const g = [W.T[k * 3], W.T[k * 3 + 1], W.T[k * 3 + 2]];
      const q = g.map((v) => [W.P[v * 2], W.P[v * 2 + 1]]);
      if (Math.min(q[0][0], q[1][0], q[2][0]) > x1 || Math.max(q[0][0], q[1][0], q[2][0]) < x0 || Math.min(q[0][1], q[1][1], q[2][1]) > y1 || Math.max(q[0][1], q[1][1], q[2][1]) < y0) continue;
      const way = (q[1][0] - q[0][0]) * (q[2][1] - q[0][1]) - (q[2][0] - q[0][0]) * (q[1][1] - q[0][1]) > 0 ? 1 : -1;
      let poly = whole;
      for (let e = 0; e < 3 && poly.length; e++) {
        const a = q[e], b = q[(e + 1) % 3];
        poly = clipLine(poly, U, a, b, way, 1);
      }
      const ar = areaOf(poly);
      if (ar < 1e-9 / Math.max(1e-6, total)) continue;
      got += ar;
      pieces.push([k, poly]);
    }
    if (!pieces.length) return false;
    // Over it on the picture is not in it: a plate metres behind, with its
    // corners out past the sheet, is not cut by it.
    for (const [k, poly] of pieces) {
      if ((++turn & 127) === 0) yield;
      const b = [0, 1, 2].map((j) => poly.reduce((q, z) => q + z[j], 0) / poly.length);
      const y = W.bary(k, uAt(b), wAt(b)) || UNIT[0];
      let e = 0;
      for (let j = 0; j < 3; j++) { const v = W.T[k * 3 + j] * 3; for (let c = 0; c < 3; c++) e += y[j] * (b[0] * P[0][c] + b[1] * P[1][c] + b[2] * P[2][c] - p0[v + c]) * n0[v + c]; }
      if (Math.abs(e) > SKIN * 1.6) return false;
    }
    const base = na ? tri.map((v) => [na[v * 3], na[v * 3 + 1], na[v * 3 + 2]]) : null;
    const emit = (poly, put) => {
      const ids = poly.map(put);
      for (let i = 1; i + 1 < ids.length; i++) { A.face(t, ids[0], ids[i], ids[i + 1], first); first = false; }
    };
    for (const [k, poly] of pieces) {
      if ((++turn & 31) === 0) yield;
      const g = [W.T[k * 3], W.T[k * 3 + 1], W.T[k * 3 + 2]], f0 = S.from[k];
      const g0 = g[0] * 3, g1 = g[1] * 3, g2 = g[2] * 3, s1 = fine.s1, sf = f0 * 9;
      const [P0, P1, P2] = P;
      emit(poly, (b) => {
        const b0 = b[0], b1 = b[1], b2 = b[2];
        const y = W.bary(k, uAt(b), wAt(b)) || UNIT[0], y0 = y[0], y1 = y[1], y2 = y[2];
        const qx = b0 * P0[0] + b1 * P1[0] + b2 * P2[0], qy = b0 * P0[1] + b1 * P1[1] + b2 * P2[1], qz = b0 * P0[2] + b1 * P1[2] + b2 * P2[2];
        const on = (T3, c) => y0 * T3[g0 + c] + y1 * T3[g1 + c] + y2 * T3[g2 + c];
        const dx = qx - on(p0, 0), dy = qy - on(p0, 1), dz = qz - on(p0, 2);
        let ax = on(n0, 0), ay = on(n0, 1), az = on(n0, 2), l = 1 / (Math.hypot(ax, ay, az) || 1);
        ax *= l; ay *= l; az *= l;
        let bx = on(n1, 0), by = on(n1, 1), bz = on(n1, 2); l = 1 / (Math.hypot(bx, by, bz) || 1);
        bx *= l; by *= l; bz *= l;
        const e = dx * ax + dy * ay + dz * az;
        // What stands off the plate stands off it less where it is sharply
        // folded, or it would open out like a fan.
        const e1 = e * fold(e, y0 * fine.fan[g[0]] + y1 * fine.fan[g[1]] + y2 * fine.fan[g[2]]);
        // Off the plate by as much as it was; along it, where it was.
        OUT[0] = on(p1, 0) + bx * e1 + dx - ax * e; OUT[1] = on(p1, 1) + by * e1 + dy - ay * e; OUT[2] = on(p1, 2) + bz * e1 + dz - az * e;
        let sx = y0 * s1[sf] + y1 * s1[sf + 3] + y2 * s1[sf + 6], sy = y0 * s1[sf + 1] + y1 * s1[sf + 4] + y2 * s1[sf + 7], sz = y0 * s1[sf + 2] + y1 * s1[sf + 5] + y2 * s1[sf + 8];
        l = 1 / (Math.hypot(sx, sy, sz) || 1); sx *= l; sy *= l; sz *= l;
        let nx = ax, ny = ay, nz = az;
        if (base) {
          nx = b0 * base[0][0] + b1 * base[1][0] + b2 * base[2][0]; ny = b0 * base[0][1] + b1 * base[1][1] + b2 * base[2][1]; nz = b0 * base[0][2] + b1 * base[1][2] + b2 * base[2][2];
          l = 1 / (Math.hypot(nx, ny, nz) || 1); nx *= l; ny *= l; nz *= l;
        }
        const sg = nx * ax + ny * ay + nz * az < 0 ? -1 : 1;
        // Her own shading where she is not bent, the bent plate's where she is.
        const tn = clamp((1 - (sx * ax + sy * ay + sz * az)) * 40, 0, 1);
        nx = nx * (1 - tn) + sg * sx * tn; ny = ny * (1 - tn) + sg * sy * tn; nz = nz * (1 - tn) + sg * sz * tn;
        l = 1 / (Math.hypot(nx, ny, nz) || 1);
        NRM[0] = nx * l; NRM[1] = ny * l; NRM[2] = nz * l;
        const d = Math.hypot(qx - bent.c[0], qy - bent.c[1], qz - bent.c[2]);
        return A.corner(tri, b, OUT, NRM, shadeAt(d, y0 * fine.edge[g[0]] + y1 * fine.edge[g[1]] + y2 * fine.edge[g[2]], 0, qx, qy, qz));
      });
    }
    // The rest of a plate that runs on past the sheet: cut off along the same
    // lines, and left as it was.
    if (got < share - 1e-6) {
      let over = [whole];
      for (const [k] of pieces) {
        if ((turn += over.length) > 160) { turn = 0; yield; }
        const q = [0, 1, 2].map((j) => [W.P[W.T[k * 3 + j] * 2], W.P[W.T[k * 3 + j] * 2 + 1]]);
        const way = (q[1][0] - q[0][0]) * (q[2][1] - q[0][1]) - (q[2][0] - q[0][0]) * (q[1][1] - q[0][1]) > 0 ? 1 : -1;
        const next = [];
        for (let poly of over) {
          for (let e = 0; e < 3 && poly.length; e++) {
            const a = q[e], b = q[(e + 1) % 3];
            const outside = clipLine(poly, U, a, b, way, -1);
            if (areaOf(outside) > 1e-7) next.push(outside);
            poly = clipLine(poly, U, a, b, way, 1);
            if (areaOf(poly) < 1e-7) poly = [];
          }
        }
        over = next;
        if (over.length > 400) break;
      }
      past.push(...over);
    }
    {
      for (const poly of past) {
        if ((++turn & 31) === 0) yield;
        if (areaOf(poly) < 1e-7) continue;
        emit(poly, (b) => {
          const q = [0, 1, 2].map((j) => b[0] * P[0][j] + b[1] * P[1][j] + b[2] * P[2][j]);
          const n = base ? norm([0, 1, 2].map((c) => b[0] * base[0][c] + b[1] * base[1][c] + b[2] * base[2][c])) : [0, 1, 0];
          bent.carry(q[0], q[1], q[2], D);
          return A.corner(tri, b, [q[0] + D[0], q[1] + D[1], q[2] + D[2]], n, shadeAt(Math.hypot(q[0] - bent.c[0], q[1] - bent.c[1], q[2] - bent.c[2]), 0, 0, q[0], q[1], q[2]), 2);
        });
      }
    }
    ledger.tris++;
    ledger.before += 1; ledger.after += 1;
    return true;
  }

  /** One small piece carried whole by the face its middle is in. */
  function ride(S, part, t, tri, P, U, f, na) {
    const W = S.W, g = W.find((U[0][0] + U[1][0] + U[2][0]) / 3, (U[0][1] + U[1][1] + U[2][1]) / 3);
    if (!g) return false;
    const [k] = g, q = [W.T[k * 3], W.T[k * 3 + 1], W.T[k * 3 + 2]];
    const A = addTo(part), out = [];
    for (let i = 0; i < 3; i++) {
      const y = W.bary(k, U[i][0], U[i][1]);
      const r0 = [0, 0, 0], r1 = [0, 0, 0], m0 = [0, 0, 0], m1 = [0, 0, 0];
      for (let j = 0; j < 3; j++) { const v = q[j] * 3; for (let c = 0; c < 3; c++) { r0[c] += y[j] * p0[v + c]; r1[c] += y[j] * p1[v + c]; m0[c] += y[j] * n0[v + c]; m1[c] += y[j] * n1[v + c]; } }
      const M0 = norm(m0), M1 = norm(m1), e = dot(sub(P[i], r0), M0);
      out.push([0, 1, 2].map((c) => r1[c] + M1[c] * e + P[i][c] - r0[c] - M0[c] * e));
    }
    const fa = norm(f), fb = norm(cross(sub(out[1], out[0]), sub(out[2], out[0])));
    const ids = tri.map((v, i) => {
      const n = na ? [na[v * 3], na[v * 3 + 1], na[v * 3 + 2]] : fa;
      return A.corner(tri, UNIT[i], out[i], norm([0, 1, 2].map((c) => n[c] + fb[c] - fa[c])), shadeAt(len(P[i], bent.c), 0, 0, P[i][0], P[i][1], P[i][2]), 1);
    });
    A.face(t, ids[0], ids[1], ids[2], true);
    ledger.tris++; ledger.before++; ledger.after++;
    return true;
  }

  /** A piece of her that is not in the sheet, carried by it: cut finer only where it is long and she is bent. */
  function* loose(part, t, tri, P, na, fitted, deep = false) {
    // Anywhere near it moved?
    let any = false;
    const m = [0, 1, 2].map((k) => (P[0][k] + P[1][k] + P[2][k]) / 3);
    const big = Math.max(len(P[0], P[1]), len(P[1], P[2]), len(P[2], P[0]));
    for (const q of [P[0], P[1], P[2], m]) if (bent.carry(q[0], q[1], q[2], D)) { any = true; break; }
    const L = fitted ? Infinity : Math.max(0.5, bent.s * 1.6, deep ? 1.2 : 0);
    if (!any) {
      if (big < L) return;
      // A long one may run through with both ends clear.
      for (let i = 1; i < 8 && !any; i++) for (const [a, b] of [[0, 1], [1, 2], [2, 0]]) {
        const f = i / 8;
        if (bent.carry(P[a][0] + (P[b][0] - P[a][0]) * f, P[a][1] + (P[b][1] - P[a][1]) * f, P[a][2] + (P[b][2] - P[a][2]) * f, D)) { any = true; break; }
      }
      if (!any) return;
    }
    const A = addTo(part);
    ledger.moved = (ledger.moved || 0) + 1;
    const base = na ? tri.map((v) => [na[v * 3], na[v * 3 + 1], na[v * 3 + 2]]) : null;
    let first = true;
    const f0 = cross(sub(P[1], P[0]), sub(P[2], P[0]));
    const at = (b) => [0, 1, 2].map((j) => b[0] * P[0][j] + b[1] * P[1][j] + b[2] * P[2][j]);
    const done = (bs) => {
      const q = bs.map(at);
      const go = (exact) => q.map((a) => { if (!(exact && bent.onto(a[0], a[1], a[2], 0.2, D))) bent.carry(a[0], a[1], a[2], D); return [a[0] + D[0], a[1] + D[1], a[2] + D[2]]; });
      let p = go(!deep);
      // Drawn out across a tear: it goes by the plate as a whole instead.
      if (!deep) for (let i = 0; i < 3; i++) if (len(p[i], p[(i + 1) % 3]) > len(q[i], q[(i + 1) % 3]) * 1.5 + 0.12) { p = go(false); break; }
      // Turned as its own face is turned.
      const f1 = cross(sub(p[1], p[0]), sub(p[2], p[0]));
      const l0 = Math.hypot(...f0) || 1, l1 = Math.hypot(...f1) || 1;
      const ids = bs.map((b, i) => {
        const n = base ? [0, 1, 2].map((c) => b[0] * base[0][c] + b[1] * base[1][c] + b[2] * base[2][c]) : [0, 1, 0];
        const nn = bent.turn ? bent.turn(q[i], n) : norm([0, 1, 2].map((c) => n[c] + f1[c] / l1 - f0[c] / l0));
        const d = len(q[i], bent.c);
        return A.corner(tri, b, p[i], nn, deep ? 0.2 + 0.6 * clamp((d - r) / (r * 2), 0, 1) : shadeAt(d, 0, 0, q[i][0], q[i][1], q[i][2]), fitted ? 4 : 3);
      });
      A.face(t, ids[0], ids[1], ids[2], first); first = false;
    };
    // A side is cut by where its ends are, so two plates that share it agree.
    const want = (a, b) => bends(a, b, L);
    // (Last in, first out, each one's pieces put on in reverse, so they come in
    // the order they lie. A deck in one plate is thousands: it stops for breath.)
    const todo = [[[1, 0, 0], [0, 1, 0], [0, 0, 1]]], left = [8];
    let turn = 0;
    while (todo.length) {
      const bs = todo.pop(), lvl = left.pop();
      const q = bs.map(at);
      const cut = lvl > 0 ? [want(q[0], q[1]), want(q[1], q[2]), want(q[2], q[0])] : [false, false, false];
      const k = cut[0] + cut[1] + cut[2];
      if ((++turn & 31) === 0) yield;
      if (!k) { done(bs); continue; }
      let [a, b, c] = bs, [x, y, z] = cut;
      const mid = (p, w) => [0, 1, 2].map((j) => (p[j] + w[j]) / 2);
      if (k === 3) { const ab = mid(a, b), bc = mid(b, c), ca = mid(c, a); todo.push([ab, bc, ca], [ca, bc, c], [ab, b, bc], [a, ab, ca]); left.push(lvl - 1, lvl - 1, lvl - 1, lvl - 1); continue; }
      for (let i = 0; i < 3 && !(x && (k === 1 || y)); i++) { [a, b, c] = [b, c, a]; [x, y, z] = [y, z, x]; }
      const ab = mid(a, b);
      if (k === 1) { todo.push([ab, b, c], [a, ab, c]); left.push(lvl - 1, lvl - 1); } else { const bc = mid(b, c); todo.push([a, bc, c], [a, ab, bc], [ab, b, bc]); left.push(lvl - 1, lvl - 1, lvl - 1); }
    }
  }

  /**
   * Whether a side has to be cut to follow the plate: whether what lies along
   * it goes anywhere its two ends would not take it. Off its ends alone, so two
   * plates that share it say the same.
   */
  function bends(a, b, L) {
    const l = len(a, b);
    if (l < L) return false;
    const c = bent.c, d = sub(b, a);
    const k = clamp(dot(sub(c, a), d) / (l * l), 0, 1);
    if (Math.hypot(a[0] + d[0] * k - c[0], a[1] + d[1] * k - c[1], a[2] + d[2] * k - c[2]) > Rd * 1.5 + 1) return false;
    if (l > Rd) return true;
    bent.carry(a[0], a[1], a[2], E0); bent.carry(b[0], b[1], b[2], E1);
    const tol = (bent.tol || 0.035) + l * 0.02;
    for (let q = 0; q < 3; q++) {
      const f = q === 0 ? 0.5 : q === 1 ? 0.25 : 0.75;
      bent.carry(a[0] + d[0] * f, a[1] + d[1] * f, a[2] + d[2] * f, E2);
      const e = Math.abs(E2[0] - E0[0] - (E1[0] - E0[0]) * f) + Math.abs(E2[1] - E0[1] - (E1[1] - E0[1]) * f) + Math.abs(E2[2] - E0[2] - (E1[2] - E0[2]) * f);
      if (e > tol * 1.3) return true;
      if (l < 1) break;
    }
    return false;
  }
}

/** How much of `e` metres off the plate is kept where its lie turns by `fan` a metre. */
const fold = (e, fan) => 1 / (1 + Math.max(0, Math.abs(e) * fan - 0.35) * 2);
const OUT = [0, 0, 0], NRM = [0, 0, 0];
/**
 * Every scrap still fast to her. A piece carried whole over a tear can come
 * away from both sides of it: any run of her plate that was joined to the ship
 * before the blow and is joined to nothing now is put back against the plate
 * it was joined to, by the corner of it that is nearest to where it was. So
 * nothing of hers is ever left in the air. Returns how many it put back.
 */
function* fasten(work) {
  const As = [...work.values()];
  let n = 0;
  const base = As.map((A) => { const o = n; n += A.nv - A.v0; return o; });
  if (!n) return 0;
  // Which corners are her insides': a scrap of plating is tied to plating before a bulkhead.
  const inner = new Uint8Array(n);
  [...work.keys()].forEach((part, i) => { if (part.key === 'in') inner.fill(1, base[i], i + 1 < As.length ? base[i + 1] : n); });
  const X = new Float64Array(n * 3), R = new Float64Array(n * 3);
  As.forEach((A, i) => { X.set(A.attrs.find((q) => q.name === 'position').add, base[i] * 3); R.set(A.rest, base[i] * 3); });
  const J = new Int32Array(n), W = new Int32Array(n);
  for (let i = 0; i < n; i++) J[i] = W[i] = i;
  const find = (P, a) => { while (P[a] !== a) { P[a] = P[P[a]]; a = P[a]; } return a; };
  const face = (a, b, c) => { for (const P of [J, W]) { P[find(P, a)] = find(P, b); P[find(P, b)] = find(P, c); } };
  As.forEach((A, i) => {
    const o = base[i] - A.v0;
    for (let k = 0; k < A.slots.length; k += 4) face(A.slots[k + 1] + o, A.slots[k + 2] + o, A.slots[k + 3] + o);
    for (let k = 0; k < A.extra.length; k += 3) face(A.extra[k] + o, A.extra[k + 1] + o, A.extra[k + 2] + o);
  });
  yield;
  // Corners that stood together: one after another through each place. (Those of
  // one run are joined already, and don't count: a thin post's own crowded the
  // plate it stood on out of the list, and it was left hanging.)
  const C = 0.04, size = 1 << Math.ceil(Math.log2(n * 2)), head = new Int32Array(size).fill(-1), next = new Int32Array(n), pa = [], pb = [];
  const hash = (x, y, z) => (Math.imul(x, 73856093) ^ Math.imul(y, 19349663) ^ Math.imul(z, 83492791)) & (size - 1);
  for (let i = 0; i < n; i++) {
    if ((i & 2047) === 2047) yield;
    const o = i * 3, fx = R[o] / C, fy = R[o + 1] / C, fz = R[o + 2] / C;
    const x = Math.floor(fx), y = Math.floor(fy), z = Math.floor(fz);
    // This place and the one over whichever wall of it is nearest, each way.
    const sx = fx - x < 0.5 ? -1 : 1, sy = fy - y < 0.5 ? -1 : 1, sz = fz - z < 0.5 ? -1 : 1;
    for (let q = 0; q < 8; q++) {
      let m = 0;
      for (let j = head[hash(x + (q & 1 ? sx : 0), y + (q & 2 ? sy : 0), z + (q & 4 ? sz : 0))]; j >= 0 && m < 12; j = next[j]) {
        const p = j * 3;
        if (Math.abs(R[p] - R[o]) < C * 0.5 && Math.abs(R[p + 1] - R[o + 1]) < C * 0.5 && Math.abs(R[p + 2] - R[o + 2]) < C * 0.5 && find(J, i) !== find(J, j)) { pa.push(i); pb.push(j); m++; }
      }
    }
    const h = hash(x, y, z);
    next[i] = head[h]; head[h] = i;
  }
  yield;
  const apart = (a, b) => { a *= 3; b *= 3; return Math.hypot(X[a] - X[b], X[a + 1] - X[b + 1], X[a + 2] - X[b + 2]); };
  for (let k = 0; k < pa.length; k++) {
    if ((k & 4095) === 4095) yield;
    W[find(W, pa[k])] = find(W, pb[k]);
    if (apart(pa[k], pb[k]) < 0.015) J[find(J, pa[k])] = find(J, pb[k]);
  }
  yield;
  // Fast: joined to something that did not move.
  const fast = new Uint8Array(n), was = new Uint8Array(n), went = new Float64Array(n);
  for (let i = 0; i < n; i++) { const o = i * 3; went[i] = Math.abs(X[o] - R[o]) + Math.abs(X[o + 1] - R[o + 1]) + Math.abs(X[o + 2] - R[o + 2]); if (went[i] < 0.004) { fast[find(J, i)] = 1; was[find(W, i)] = 1; } }
  yield;
  // A run that has nothing standing still in it (a frame inside her that only
  // touches her side) still holds together: by whatever of it moved least.
  const least = new Map();
  for (let i = 0; i < n; i++) { const r = find(W, i); if (was[r]) continue; const h = least.get(r); if (h === undefined || went[i] < went[h]) least.set(r, i); }
  for (const [r, i] of least) { was[r] = 1; fast[find(J, i)] = 1; }
  yield;
  let open = [];
  for (let k = 0; k < pa.length; k++) if (was[find(W, pa[k])] && find(J, pa[k]) !== find(J, pb[k]) && !(fast[find(J, pa[k])] && fast[find(J, pb[k])])) open.push(k);
  if (!open.length) return 0;
  yield;
  const of = new Map();
  for (let i = 0; i < n; i++) { const r = find(J, i); if (fast[r]) continue; const l = of.get(r); if (l) l.push(i); else of.set(r, [i]); }
  yield;
  let mended = 0;
  for (let guard = 0; open.length && guard < 400; guard++) {
    if ((guard & 3) === 3) yield;
    // For each loose run with a neighbour that is fast, its nearest joint.
    const best = new Map(), left = [];
    for (const k of open) {
      let a = pa[k], b = pb[k];
      const fa = fast[find(J, a)], fb = fast[find(J, b)];
      if (fa && fb) continue;
      left.push(k);
      if (!fa && !fb) continue;
      if (fa) { const h = a; a = b; b = h; }
      const r = find(J, a), d = apart(a, b) + (inner[b] && !inner[a] ? 0.5 : 0), had = best.get(r);
      if (!had || d < had[0]) best.set(r, [d, a, b]);
    }
    if (!best.size) break;
    for (const [r, [, a, b]] of best) {
      const dx = X[b * 3] - X[a * 3], dy = X[b * 3 + 1] - X[a * 3 + 1], dz = X[b * 3 + 2] - X[a * 3 + 2];
      for (const i of of.get(r) || []) { X[i * 3] += dx; X[i * 3 + 1] += dy; X[i * 3 + 2] += dz; }
      fast[r] = 1;
      mended++;
    }
    open = left;
  }
  if (mended) As.forEach((A, i) => { const add = A.attrs.find((q) => q.name === 'position').add; for (let k = 0; k < add.length; k++) add[k] = X[base[i] * 3 + k]; });
  return mended;
}

const UNIT = [[1, 0, 0], [0, 1, 0], [0, 0, 1]];
const sub = (a, b) => [a[0] - b[0], a[1] - b[1], a[2] - b[2]];
const len = (a, b) => Math.hypot(a[0] - b[0], a[1] - b[1], a[2] - b[2]);

/** A polygon (of weights) kept where `h` is not negative. */
function clip(poly, h) {
  const out = [];
  const v = poly.map(h);
  for (let i = 0; i < poly.length; i++) {
    const j = (i + 1) % poly.length, a = v[i], b = v[j];
    if (a >= 0) out.push(poly[i]);
    if ((a >= 0) !== (b >= 0)) {
      const f = a / (a - b), p = poly[i], q = poly[j];
      out.push([p[0] + (q[0] - p[0]) * f, p[1] + (q[1] - p[1]) * f, p[2] + (q[2] - p[2]) * f]);
    }
  }
  return out.length > 2 ? out : [];
}

/**
 * The same against the line a..b in the sheet's flat, where `U` says her three
 * corners lie in it: what is on its `way` side (`sg` 1) or past it (-1). By far
 * the most of the cutting is this one, thousands of times for a big plate.
 */
let CUTV = new Float64Array(64);
function clipLine(poly, U, a, b, way, sg) {
  const n = poly.length;
  if (n > CUTV.length) CUTV = new Float64Array(n * 2);
  const u0 = U[0][0], u1 = U[1][0], u2 = U[2][0], w0 = U[0][1], w1 = U[1][1], w2 = U[2][1];
  const ax = a[0], ay = a[1], dx = b[0] - ax, dy = b[1] - ay, k = way * sg;
  let inside = 0;
  for (let i = 0; i < n; i++) {
    const p = poly[i];
    const h = k * (dx * (p[0] * w0 + p[1] * w1 + p[2] * w2 - ay) - dy * (p[0] * u0 + p[1] * u1 + p[2] * u2 - ax));
    CUTV[i] = h;
    if (h >= 0) inside++;
  }
  if (inside === n) return poly;
  if (!inside) return NONE;
  const out = [];
  for (let i = 0; i < n; i++) {
    const j = i + 1 < n ? i + 1 : 0, p = CUTV[i], q = CUTV[j];
    if (p >= 0) out.push(poly[i]);
    if ((p >= 0) !== (q >= 0)) {
      const f = p / (p - q), P = poly[i], Q = poly[j];
      out.push([P[0] + (Q[0] - P[0]) * f, P[1] + (Q[1] - P[1]) * f, P[2] + (Q[2] - P[2]) * f]);
    }
  }
  return out.length > 2 ? out : NONE;
}
const NONE = Object.freeze([]);

/** Its share of the triangle it was cut from. */
function areaOf(p) {
  let a = 0;
  for (let i = 1; i + 1 < p.length; i++) a += Math.abs((p[i][1] - p[0][1]) * (p[i + 1][2] - p[0][2]) - (p[i + 1][1] - p[0][1]) * (p[i][2] - p[0][2]));
  return a;
}
