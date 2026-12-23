// Steel that bends.
//
// A hole used to be the only thing a hit did to her plating: a ragged window
// with her insides behind it, and the plate round it a fair, gentle dish. That
// is not what a shell, a bomb or another ship's stem does to steel. Look at a
// destroyer back in harbour with her bow stove in, or a battleship's side
// where something hit it: the plate is not gone, it is *there*, crumpled --
// buckled into folds between her frames, dished in and creased, torn open in
// the middle and the torn edges peeled back in tongues of bent plate.
//
// Nothing is added to her and nothing is taken off her: every fold and every
// torn tongue is her own plating, cut finer where it bends and moved, and
// still fast to her. Two things, all on her own model and in her own frame:
//
//   blow     a shell, a bomb or a torpedo. A sheet of steel is laid on her
//            plate where it was struck and the blow worked out on it -- the
//            sheet stretches, gives, rucks up and rips as steel does (see
//            sheetmetal.js) -- and then her own plating is carried by what
//            the sheet did (see platefit.js). A hole is where the plate
//            parted and folded back, not a piece taken out of her.
//
//   crush    her bow or her stern driven back on itself by a collision:
//            shortened, folded like a concertina, twisted and dropped, her
//            plating, her insides, her holes and her guns all moved by one
//            field, so nothing of her comes apart by it.
//
// What a hole leaves standing on nothing comes down (shipfall.js).

import * as THREE from '../../../vendor/three.module.js';
import { markable } from './pieces.js';
import { laying, pressing, trianglesNear } from './platefit.js';
import { through } from './sheetmetal.js';
import { darkInside } from './shellholes.js';
import { GPU } from './gpusafe.js';

// ---------------------------------------------------------------- noise ----

function ihash(x, y, z, s) {
  let h = (x * 374761393 + y * 668265263 + z * 2147483647 + s * 1274126177) | 0;
  h = Math.imul(h ^ (h >>> 13), 1274126177);
  h ^= h >>> 16;
  return (h >>> 0) / 4294967295;
}

/** Smooth value noise, 0..1, the same for the same point on every screen. */
export function vnoise(x, y, z, s = 0) {
  const xi = Math.floor(x), yi = Math.floor(y), zi = Math.floor(z);
  const xf = x - xi, yf = y - yi, zf = z - zi;
  const u = xf * xf * (3 - 2 * xf), v = yf * yf * (3 - 2 * yf), w = zf * zf * (3 - 2 * zf);
  const l = (a, b, t) => a + (b - a) * t;
  const c = (i, j, k) => ihash(xi + i, yi + j, zi + k, s);
  return l(
    l(l(c(0, 0, 0), c(1, 0, 0), u), l(c(0, 1, 0), c(1, 1, 0), u), v),
    l(l(c(0, 0, 1), c(1, 0, 1), u), l(c(0, 1, 1), c(1, 1, 1), u), v), w);
}

function rng(seed) {
  let h = ((seed | 0) * 2654435761 + 0x9e3779b9) >>> 0;
  return () => {
    h ^= h << 13; h >>>= 0; h ^= h >>> 17; h ^= h << 5; h >>>= 0;
    return (h % 100000) / 100000;
  };
}

/**
 * A field that is dear to work out, worked out once at each point of a lattice
 * (only where it is asked for) and read between them.
 */
function lattice(fn, cell, lo, hi) {
  const O = lo.map((q) => Math.floor(q / cell) - 1), N = hi.map((q, k) => Math.ceil(q / cell) + 2 - O[k]);
  const nx = N[0], nxy = N[0] * N[1];
  const V = new Float32Array(nxy * N[2] * 3), had = new Uint8Array(nxy * N[2]), W = [0, 0, 0];
  return (x, y, z, D) => {
    const X = x / cell - O[0], Y = y / cell - O[1], Z = z / cell - O[2];
    const i = Math.floor(X), j = Math.floor(Y), k = Math.floor(Z), a = X - i, b = Y - j, c = Z - k;
    if (i < 0 || j < 0 || k < 0 || i + 1 >= N[0] || j + 1 >= N[1] || k + 1 >= N[2]) return fn(x, y, z, D) || (D[0] = D[1] = D[2] = 0, false);
    let u = 0, v = 0, w = 0, any = false;
    for (let q = 0; q < 8; q++) {
      const p = i + (q & 1) + (j + ((q >> 1) & 1)) * nx + (k + (q >> 2)) * nxy;
      if (!had[p]) {
        had[p] = 1;
        if (fn((i + (q & 1) + O[0]) * cell, (j + ((q >> 1) & 1) + O[1]) * cell, (k + (q >> 2) + O[2]) * cell, W)) { had[p] = 2; V[p * 3] = W[0]; V[p * 3 + 1] = W[1]; V[p * 3 + 2] = W[2]; }
      }
      if (had[p] < 2) continue;
      any = true;
      const f = (q & 1 ? a : 1 - a) * (q & 2 ? b : 1 - b) * (q & 4 ? c : 1 - c);
      u += V[p * 3] * f; v += V[p * 3 + 1] * f; w += V[p * 3 + 2] * f;
    }
    D[0] = u; D[1] = v; D[2] = w;
    return any;
  };
}

export class Crumple {
  /**
   * `view` is the ship's view: her plating (and its walls), her shader holes,
   * her group. Everything here is in her own frame.
   */
  constructor(view) {
    this.view = view;
    this.D = [0, 0, 0];
    // Set by a battle: a blow is worked out over the next few frames (`work`)
    // and put on her when it is done. A torpedo's takes about a second, and
    // all in one frame the picture stopped for it. Its own smoke covers it.
    this.later = false;
    this.job = null;
  }

  /** What is being worked out gone on with for a few milliseconds. Whether there is any left. */
  work(until) {
    while (this.job) {
      if (this.job.next().done) this.job = null;
      else if (performance.now() >= until) break;
    }
    return !!this.job;
  }

  /** All of it, now: the next blow falls on what this one left. */
  finish() { if (this.job) { const g = this.job; this.job = null; through(g); } }

  /** Done now, or begun and left for `work`. */
  go(g) {
    this.finish();
    if (!this.later) return through(g);
    this.job = g;
    return 1;
  }

  get plating() { return this.view.plating; }

  // ----------------------------------------------------- the blow itself ---

  /**
   * Her plate hit: a sheet laid on it, the blow worked out on the sheet, and
   * her own plating bent, rucked, torn and folded as the sheet was (see
   * sheetmetal.js and platefit.js). Nothing is taken off her and nothing is
   * put on her. Returns how many of her triangles it moved, or 0 where there
   * is no plate to hit (`miss` is called then as well).
   */
  blow(c, n, r, opts = {}) {
    if (!this.plating || !GPU.marks) return 0;
    return this.go(this.blowing(c, n, r, opts));
  }

  *blowing(c, n, r, opts) {
    const P = this.plating;
    // Her small gear is carried whole; a length of her side that happens to be
    // filed as a piece of her (they are welded up in runs) is plate, and once
    // it has been cut it is part of her for good and never comes off in one.
    const skip = (part, t) => { const q = this.pieceAt(part, t); return !!q && q.r < 2.2; };
    // (A ship hit over and over is cut coarser as she fills up with folds: Plating.coarse.)
    const how = { parts: P.parts, c, n, r, skip, down: this.view.localDown(),
      coarse: P.coarse, ...opts };
    // Some of her is small -- a locker, the leg of a mast, a tub's rim -- and
    // wants a small sheet, cut fine; and some of it is her gear, not her plate.
    const bent = (yield* laying(how)) || (yield* laying({ ...how, coarse: 0.55 * P.coarse }))
      || (yield* laying({ ...how, r: r * 0.6, zone: r, depth: (opts.depth || r * 0.5) * 0.6, coarse: 0.6 * P.coarse, skip: null }));
    if (!bent) { if (opts.miss) opts.miss(); return 0; }
    const R = bent.half * 1.5 + bent.behind;
    for (const part of P.parts) if (c[2] + R > part.minZ && c[2] - R < part.maxZ && trianglesNear([part], c, bent.half, null, { one: true }).length) markable(part.mesh);
    for (const q of (this.view.fittings && this.view.fittings.pieces) || []) {
      if (q.fitting && q.r >= 2.2 && Math.hypot(q.cx - c[0], q.cy - c[1], q.cz - c[2]) < R + q.r) q.fitting = false;
    }
    const inner = opts.inside === false ? [] : P.inner;
    for (const part of inner) if (c[2] + R > part.minZ && c[2] - R < part.maxZ) markable(part.mesh);
    const { work, ledger } = yield* pressing(bent, { parts: P.parts, inner, skip, soot: opts.soot ?? 0.8 });
    if (this.later) yield* P.putting(work); else P.put(work);
    if (!this.later) this.last = { bent, ledger };   // (for a test: it is megabytes)
    // Open where it was torn: dark inside, and nothing stands on it.
    const H = this.view.holes;
    if (H && opts.arms !== 0) {
      darkInside(P.inner, H.U);
      H.open(c[0], c[1], c[2], r, bent.n[0], bent.n[1], bent.n[2], opts.thick);
    }
    // The mountings on the deck that went, with it.
    this.shift((x, y, z, D) => bent.carry(x, y, z, D), c, bent.half);
    return ledger.tris;
  }

  /** The piece of her gear a triangle of her plating belongs to, or null. */
  pieceAt(part, t) {
    let m = part.pieceOf;
    if (!m) {
      m = part.pieceOf = new Map();
      const F = this.view.fittings;
      for (const pc of (F && F.pieces) || []) {
        if (!pc.fitting) continue;
        for (const s of pc.spans) if (s.mesh === part.mesh) for (let i = s.i0; i < s.i0 + s.ic; i += 3) m.set((i / 3) | 0, pc);
      }
    }
    return m.get(t) || null;
  }

  /** Small mountings standing on plate that moved, moved with it. */
  shift(fn, c, R) {
    const view = this.view, D = [0, 0, 0], g = view.group;
    g.updateMatrixWorld(true);
    const inv = new THREE.Matrix4().copy(g.matrixWorld).invert(), at = new THREE.Vector3();
    for (const m of [...(view.aaMounts || []), ...(view.secMounts || [])]) {
      if (!m || !m.parent || m.userData.fallen) continue;
      m.getWorldPosition(at).applyMatrix4(inv);
      if (Math.hypot(at.x - c[0], at.y - c[1], at.z - c[2]) > R * 1.6) continue;
      if (!fn(at.x, at.y, at.z, D)) continue;
      at.set(at.x + D[0], at.y + D[1], at.z + D[2]).applyMatrix4(g.matrixWorld);
      m.parent.worldToLocal(at);
      m.position.copy(at);
    }
  }

  // ------------------------------------------------------ her own steel ---

  /**
   * Her bow (`end` 1) or her stern (-1) driven back on itself by `by`
   * metres: shortened, folded, twisted and dropped, over a length of her that
   * is as long as a crush that size crumples, her sides burst first where
   * they fold. Everything of her there goes the same way -- plating, insides,
   * holes, mountings. Nothing is added to her: every fold is her own plate.
   */
  crush(end, by, seed = 0) {
    if (!this.plating || by <= 0.05) return 0;
    return this.go(this.crushing(end, by, seed));
  }

  *crushing(end, by, seed) {
    const view = this.view;
    const P = this.plating;
    const half = view.cls.hull.length / 2;
    const beam = view.cls.hull.beam / 2;
    const rnd = rng(seed + 5);
    // The crumple zone: three or four times as long as she is shortened, and
    // never more than a third of her.
    const L = Math.min(half * 0.66, Math.max(6, by * (3 + rnd())));
    const tip = end * half * 1.05;
    const z0 = tip - end * L;
    by = Math.min(by, L * 0.45);
    // Her sides burst as they fold: opened first, while the plate is fair, and
    // folded up with the rest of her.
    const down = view.localDown();
    const D0 = view.deckY || 6;
    if (by > 1.2) {
      for (let i = 0; i < 2; i++) {
        const sd = i & 1 ? 1 : -1;
        const z = z0 + end * L * (0.42 + 0.5 * rnd());
        const at = view.sidePlate(sd * beam * 1.2, D0 * (0.25 + 0.6 * rnd()), z);
        if (!at) continue;
        if (GPU.marks) yield* this.blowing(at.slice(0, 3), at.slice(3, 6), Math.min(by * (0.22 + 0.2 * rnd()), D0 * 0.45), {
          thick: 0.016, seed: seed + 31 * i, power: 1.1, out: rnd() < 0.45, soot: 0.15, limit: beam * 0.6, down, inside: false, sag: Infinity, coarse: 1.35 * P.coarse,
        });
      }
    }
    // Then driven back on herself. Plate keeps its length: what she loses
    // along her goes into folds across her, as steep as the shortening asks,
    // and set over from one strake to the next, the diamonds a thin tube
    // crushes into. (All of it one field, the same for every plate that meets
    // at a place, so nothing in her comes apart by it.)
    const lam = Math.min(L / 3, 1.7 + rnd() * 0.9 + by * 0.12);
    const ph = rnd();
    const lean = (rnd() - 0.5) * 2;       // twisted to one side
    const droop = 0.12 + rnd() * 0.25;    // and dropped
    const N = 240, back = new Float64Array(N + 1);
    // How much of each metre is lost, from nothing at the root to most of it at her stem.
    const lost = (q) => Math.min(0.82, (2.2 * by / L) * q ** 1.2);
    for (let i = 1; i <= N; i++) back[i] = back[i - 1] + lost((i - 0.5) / N) * (L / N);
    const fair = back[N] > 0 ? by / back[N] : 1;
    const saw = (t) => { const f = t - Math.floor(t); const a = f < 0.5 ? f * 4 - 1 : 3 - f * 4; return a * (1.25 - 0.25 * a * a); };
    const fn = (x, y, z, D) => {
      const s = (z - z0) * end;
      if (s <= 0) return false;
      const q = Math.min(1, s / L), i = Math.min(N - 1, Math.floor(q * N)), f = q * N - i;
      const c = Math.min(0.9, lost(q) * fair);
      const gone = (back[i] + (back[i + 1] - back[i]) * f) * fair;
      const side = Math.max(-1, Math.min(1, x / Math.max(0.5, beam * 0.16)));
      const up = Math.max(0, Math.min(1, (y - D0 * 0.55) / (D0 * 0.45)));
      const w = saw(s / lam + ph + 0.5 * saw(y / (lam * 1.7) + side * 0.12));
      const h = (lam / 4) * Math.sqrt(1 - (1 - c) * (1 - c));
      const n1 = crinkle(x * 0.45, y * 0.45, z * 0.45, seed, 1), n2 = crinkle(x * 1.1, y * 1.1, z * 1.1, seed + 9, 1), n3 = crinkle(x * 0.5 + 9, y * 0.5, z * 0.5, seed + 4, 1);
      const rough = lam * Math.min(1, c * 1.6);
      D[0] = side * h * w + by * 0.22 * lean * q * q + rough * (0.3 * n1 + 0.1 * n2);
      D[1] = up * h * saw(s / lam + ph + 0.25) * 0.9 - by * droop * q * q + rough * (0.22 * n3 + 0.08 * n2);
      D[2] = -end * gone + end * rough * 0.16 * n1;
      return true;
    };
    const mid = [0, D0 * 0.4, (z0 + tip) / 2];
    const reach = Math.hypot(L / 2 + 2, beam, D0 * 2);
    const field = lattice(fn, Math.max(0.24, beam * 0.02), [-beam * 1.05, -view.cls.hull.draft - 2, Math.min(z0, tip) - 1], [beam * 1.05, D0 + 8, Math.max(z0, tip) + 1]);
    const zone = { c: mid, tol: 0.06, r: 0.01, Rd: reach, half: reach / 1.5, behind: 0.5, s: Math.max(0.28, lam / 7), faces: [], fine: { p0: [], p1: [], n0: [], n1: [], tris: [] },
      carry: field, onto: () => false,
      touches: (pa, a, b, c) => (pa[a + 2] - z0) * end > -1 || (pa[b + 2] - z0) * end > -1 || (pa[c + 2] - z0) * end > -1,
      // The way her plate faces once folded: off the field itself, so a fold is a fold and not a row of flats.
      turn: (p, n) => {
        const e = 0.12, A = [0, 0, 0], B = [0, 0, 0], J = [];
        for (let k = 0; k < 3; k++) {
          const u = p.slice(), v = p.slice(); u[k] += e; v[k] -= e;
          zone.carry(u[0], u[1], u[2], A); zone.carry(v[0], v[1], v[2], B);
          J.push([0, 1, 2].map((j) => (A[j] - B[j]) / (2 * e) + (j === k ? 1 : 0)));
        }
        const [a, b, c] = J, X = (u, v) => [u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0]];
        const bc = X(b, c), ca = X(c, a), ab = X(a, b);
        const o = [0, 1, 2].map((j) => bc[j] * n[0] + ca[j] * n[1] + ab[j] * n[2]);
        const l = Math.hypot(...o);
        return l > 1e-6 ? o.map((q) => q / l) : n;
      } };
    for (const part of P.parts) if (Math.max(z0, tip) + 1 > part.minZ && Math.min(z0, tip) - 1 < part.maxZ) markable(part.mesh);
    for (const part of P.inner) markable(part.mesh);
    const skip = (part, t) => { const q = part.key !== 'in' && this.pieceAt(part, t); return !!q && q.r < 2.2; };
    const { work, ledger } = yield* pressing(zone, { parts: P.parts, inner: P.inner, skip, soot: 0 });
    if (this.later) yield* P.putting(work); else P.put(work);
    const moved = ledger.moved;
    // Her holes (the shader's) moved with the plate they are in.
    const H = view.holes;
    if (H && H.list.length) {
      const D = this.D;
      for (const h of H.list) if (fn(h[0], h[1], h[2], D)) { h[0] += D[0]; h[1] += D[1]; h[2] += D[2]; }
      H.show();
    }
    // Her mountings standing in it go where the deck under them went.
    const D = this.D;
    const g = view.group;
    g.updateMatrixWorld(true);
    const inv = new THREE.Matrix4().copy(g.matrixWorld).invert();
    const tmp = new THREE.Vector3();
    const sph = new THREE.Vector3();
    const move = (ch, at) => {
      const from = at.clone().applyMatrix4(inv);
      if (!fn(from.x, from.y, from.z, D)) return;
      const to = from.set(from.x + D[0], from.y + D[1], from.z + D[2]).applyMatrix4(g.matrixWorld);
      ch.parent.worldToLocal(to);
      const was = ch.parent.worldToLocal(at.clone());
      ch.position.add(to.sub(was));
    };
    const walk = (o) => {
      for (const ch of [...o.children]) {
        const u = ch.userData || {};
        if (u.noSplit || u.alwaysDraw || u.fallen) continue;
        if (ch.isMesh && u.mergeKey) continue;
        if (u.dynamic) { move(ch, ch.getWorldPosition(tmp)); continue; }
        if (ch.isMesh && ch.geometry) {
          if (!ch.geometry.boundingSphere) ch.geometry.computeBoundingSphere();
          sph.copy(ch.geometry.boundingSphere.center).applyMatrix4(ch.matrixWorld);
          move(ch, sph);
          continue;
        }
        walk(ch);
      }
    };
    walk(g);
    return moved;
  }

  /** Nothing of her is added here any more: kept so older callers find nothing to throw. */
  loose() { return []; }

  dispose() { this.job = null; }
}

// -------------------------------------------------------------- helpers ----

/**
 * Crushed sheet: folds with sharp ridges and flat facets between, at three
 * sizes (`f` per metre for the biggest), -1..1.
 */
function crinkle(x, y, z, s, f = 1) {
  let a = 0, amp = 1, norm = 0;
  for (let o = 0; o < 3; o++) {
    const n = vnoise(x * f, y * f, z * f, s + o * 31) * 2 - 1;
    a += ((1 - Math.abs(n)) * 2 - 1) * amp;
    norm += amp;
    f *= 2.3; amp *= 0.5;
  }
  return a / norm;
}
