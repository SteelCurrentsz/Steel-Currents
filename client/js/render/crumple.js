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
// Nothing is added to her: every fold, tongue and shred is her own plating,
// cut finer where it bends (Plating.densify) and moved. Three things, all on
// her own model and in her own frame:
//
//   buckle   the plating round a hit pushed in (or blown out) and creased:
//            a dish with folds across it on two families of crease, puckered
//            round the hole, the plate dragged toward it. A function of where
//            each corner is and nothing else, so a corner shared by two of her
//            buffers (or two copies of one corner in a seam) moves the same in
//            both and she never cracks open at a seam that was not hit. A long
//            sliver of her model bends only as far as its sides allow (`stiff`,
//            judged by where each corner stands: `longest`).
//
//   tear     the plate round the hole split into tongues of her own plating
//            and folded back off the edge -- in, for a round from outside; up
//            and out, for a burst inside her. Each tongue is still joined to
//            her along its root; its sides are split (corners copied) so it
//            parts from its neighbours. A deck or bulkhead running through
//            the struck plate square stays where it is.
//
//   crush    her bow or her stern driven back on itself by a collision:
//            shortened, folded like a concertina, twisted and dropped -- her
//            plating, her insides, her lining, her holes and her guns all
//            moved by the same field -- and near her stem her plating shredded
//            into sheets peeled back off their hinges (`shred`).
//
// Nothing is left floating: what a hole cuts free falls (Plating.islands),
// and what loses its support comes down (shipfall.js).

import * as THREE from '../../../vendor/three.module.js';
import { ringReach, inRing, LIP, posKey } from './plating.js';
import { GPU } from './gpusafe.js';

const BUCKET = 6;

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

/** Crumple: three octaves, -1..1, with a fold in it (ridged), which is what crushed sheet looks like. */
function crumpleNoise(x, y, z, s) {
  let a = 0, f = 1, amp = 1, norm = 0;
  for (let o = 0; o < 3; o++) {
    const n = vnoise(x * f, y * f, z * f, s + o * 17) * 2 - 1;
    a += (o === 0 ? n : (1 - Math.abs(n)) * 2 - 1) * amp;
    norm += amp;
    f *= 2.13; amp *= 0.5;
  }
  return a / norm;
}

/** A triangle wave, -1..1: a crease is a fold with a sharp line in it, not a sine. */
function tri(x) {
  const f = x - Math.floor(x);
  return Math.abs(f - 0.5) * 4 - 1;
}

function rng(seed) {
  let h = ((seed | 0) * 2654435761 + 0x9e3779b9) >>> 0;
  return () => {
    h ^= h << 13; h >>>= 0; h ^= h >>> 17; h ^= h << 5; h >>>= 0;
    return (h % 100000) / 100000;
  };
}

// --------------------------------------------------------------- colours ----

/** The inside of her plate: red-lead primer, dirty, and black where it burned. */
const PRIMER = [0.2, 0.15, 0.13];
const SOOT = [0.05, 0.045, 0.04];
/** Torn steel, bright where it parted. */
const TORN = [0.62, 0.6, 0.57];
const TORN_DARK = [0.32, 0.3, 0.29];

const mix = (a, b, t) => [a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, a[2] + (b[2] - a[2]) * t];

export class Crumple {
  /**
   * `view` is the ship's view: her plating (and its walls), her shader holes,
   * her group. Everything here is in her own frame.
   */
  constructor(view) {
    this.view = view;
    this.D = [0, 0, 0];
  }

  get plating() { return this.view.plating; }

  /**
   * Move every corner of her plating between `zlo` and `zhi` by `fn(x, y, z,
   * D)`, which writes the move into D and says whether there is one. Her
   * normals are turned with the plate, the centres her hits are looked up by
   * are moved, the cut faces of her holes go with it, and the fair shape
   * her fittings measure their dents from is moved too -- so a later dent dents the crumpled plate, and does not pull
   * it back straight.
   *
   * `whole` takes her insides too (a crush); a buckle round a hole leaves
   * them where they are, behind it.
   */
  warp(zlo, zhi, fn, whole = false) {
    const P = this.plating;
    if (!P) return 0;
    const D = this.D;
    let moved = 0;
    // How long a side each corner has, judged where it stands: her models
    // are cut in seams (paints, flat shading), and two copies of one corner
    // moved by their own sides' lengths parted, opening her plate up.
    this.longAt = this.stiff > 0 ? this.longest(zlo, zhi) : null;
    for (const part of P.parts) {
      if (zhi < part.minZ - 3 || zlo > part.maxZ + 3) continue;
      moved += this.warpPart(part, zlo, zhi, fn, D);
    }
    this.longAt = null;
    if (whole) {
      // Her insides: one buffer for all of her, every corner of it in range.
      this.view.group.traverse((o) => {
        if (!o.isMesh || o.userData.dynamic || o.userData.mergeKey !== 'in') return;
        moved += this.warpAll(o.geometry, zlo, zhi, fn, D);
      });
    }
    if (P.cut) {
      const W = P.cut;
      const A = W.pos;
      let lo = Infinity, hi = -1;
      for (let w = 0; w < W.next * 48 * 3; w += 3) {
        if (A[w] === 0 && A[w + 1] === 0 && A[w + 2] === 0) continue;
        const z = A[w + 2];
        if (z < zlo || z > zhi) continue;
        if (!fn(A[w], A[w + 1], z, D)) continue;
        A[w] += D[0]; A[w + 1] += D[1]; A[w + 2] += D[2];
        if (w < lo) lo = w;
        hi = w;
      }
      if (hi >= 0) {
        const a = W.geo.attributes.position;
        a.addUpdateRange(lo, hi - lo + 3);
        a.needsUpdate = true;
      }
    }
    return moved;
  }

  /** The longest side (squared) at every corner in a band, by where it stands. */
  longest(zlo, zhi) {
    const at = new Map();
    for (const part of this.plating.parts) {
      if (zhi < part.minZ - 3 || zlo > part.maxZ + 3) continue;
      const pa = part.mesh.geometry.attributes.position.array;
      const ia = part.idx.array;
      const lo = Math.max(0, Math.floor((zlo - 3 - part.minZ) / BUCKET) - 6);
      const hi = Math.min(part.buckets.length - 1, Math.floor((zhi + 3 - part.minZ) / BUCKET) + 6);
      for (let b = lo; b <= hi; b++) {
        const list = part.buckets[b];
        if (!list) continue;
        for (const t of list) {
          if (part.dead[t]) continue;
          const A = ia[t * 3] * 3, B = ia[t * 3 + 1] * 3, C = ia[t * 3 + 2] * 3;
          const za = pa[A + 2], zb = pa[B + 2], zc = pa[C + 2];
          if (Math.max(za, zb, zc) < zlo || Math.min(za, zb, zc) > zhi) continue;
          const m = Math.max(
            (pa[A] - pa[B]) ** 2 + (pa[A + 1] - pa[B + 1]) ** 2 + (za - zb) ** 2,
            (pa[B] - pa[C]) ** 2 + (pa[B + 1] - pa[C + 1]) ** 2 + (zb - zc) ** 2,
            (pa[C] - pa[A]) ** 2 + (pa[C + 1] - pa[A + 1]) ** 2 + (zc - za) ** 2);
          for (const o of [A, B, C]) {
            const k = posKey(pa, o);
            const had = at.get(k);
            if (had === undefined || m > had) at.set(k, m);
          }
        }
      }
    }
    return at;
  }

  /** One welded buffer of her plating, through its buckets. */
  warpPart(part, zlo, zhi, fn, D) {
    const geo = part.mesh.geometry;
    const Pa = geo.attributes.position;
    const Na = geo.attributes.normal;
    const pa = Pa.array, na = Na ? Na.array : null;
    const fair = geo.userData.fair || null;
    const ia = part.idx.array;
    const lo = Math.max(0, Math.floor((zlo - 3 - part.minZ) / BUCKET));
    const hi = Math.min(part.buckets.length - 1, Math.floor((zhi + 3 - part.minZ) / BUCKET));
    if (hi < lo) return 0;
    if (part.warpSeen && part.warpSeen.length < Pa.count) part.warpSeen = null;
    const stampArr = part.warpSeen || (part.warpSeen = new Uint32Array(Pa.count));
    const pins = this.pins ? this.pins.get(part) : null;
    const stamp = (this.stamp = ((this.stamp || 0) + 1) >>> 0) || (this.stamp = 1);
    // The corners that move, and how far.
    const moved = [];
    for (let b = lo; b <= hi; b++) {
      const list = part.buckets[b];
      if (!list) continue;
      for (const t of list) {
        for (let k = 0; k < 3; k++) {
          const v = ia[t * 3 + k];
          if (stampArr[v] === stamp) continue;
          stampArr[v] = stamp;
          if (pins && pins.has(v)) continue;
          const o = v * 3;
          const z = pa[o + 2];
          if (z < zlo || z > zhi) continue;
          if (!fn(pa[o], pa[o + 1], z, D)) continue;
          if (D[0] * D[0] + D[1] * D[1] + D[2] * D[2] < 1e-8) continue;
          moved.push(v, D[0], D[1], D[2]);
        }
      }
    }
    if (!moved.length) return 0;
    // Steel bends where it is cut fine enough to bend: a corner of a long
    // sliver of her plating (her models are full of them, a strake's length)
    // moved as far as the plate round it would swing the whole sliver over
    // like a board. So each corner goes as far as its longest side allows.
    if (this.stiff > 0 && this.longAt) {
      const S2 = this.stiff * this.stiff;
      for (let i = 0; i < moved.length; i += 4) {
        const m = this.longAt.get(posKey(pa, moved[i] * 3));
        if (m === undefined || m <= S2) continue;
        const k = this.stiff / Math.sqrt(m);
        moved[i + 1] *= k; moved[i + 2] *= k; moved[i + 3] *= k;
      }
    } else if (this.stiff > 0) {
      const want = new Map();
      for (let i = 0; i < moved.length; i += 4) want.set(moved[i], 0);
      const L2 = (A, B) => (pa[A] - pa[B]) ** 2 + (pa[A + 1] - pa[B + 1]) ** 2 + (pa[A + 2] - pa[B + 2]) ** 2;
      for (let b = Math.max(0, lo - 6); b <= Math.min(part.buckets.length - 1, hi + 6); b++) {
        const list = part.buckets[b];
        if (!list) continue;
        for (const t of list) {
          if (part.dead[t]) continue;
          const a = ia[t * 3], bb = ia[t * 3 + 1], c = ia[t * 3 + 2];
          const ha = want.has(a), hb = want.has(bb), hc = want.has(c);
          if (!ha && !hb && !hc) continue;
          const A = a * 3, B = bb * 3, C = c * 3;
          const m = Math.max(L2(A, B), L2(B, C), L2(C, A));
          if (ha && m > want.get(a)) want.set(a, m);
          if (hb && m > want.get(bb)) want.set(bb, m);
          if (hc && m > want.get(c)) want.set(c, m);
        }
      }
      const S2 = this.stiff * this.stiff;
      for (let i = 0; i < moved.length; i += 4) {
        const m = want.get(moved[i]);
        if (m <= S2) continue;
        const k = this.stiff / Math.sqrt(m);
        moved[i + 1] *= k; moved[i + 2] *= k; moved[i + 3] *= k;
      }
    }
    // The way each moving corner's faces lie, before and after, so its
    // normal is turned by as much as its faces were (and a hard edge she was
    // modelled with stays hard).
    const was = na ? this.faceSums(part, lo, hi, stampArr, stamp, moved) : null;
    let vmin = Infinity, vmax = -1;
    for (let i = 0; i < moved.length; i += 4) {
      const v = moved[i], o = v * 3;
      pa[o] += moved[i + 1]; pa[o + 1] += moved[i + 2]; pa[o + 2] += moved[i + 3];
      if (fair && o + 2 < fair.length) { fair[o] += moved[i + 1]; fair[o + 1] += moved[i + 2]; fair[o + 2] += moved[i + 3]; }
      if (v < vmin) vmin = v;
      if (v > vmax) vmax = v;
    }
    if (na) {
      const now = this.faceSums(part, lo, hi, stampArr, stamp, moved);
      for (const [v, a] of now) {
        const b = was.get(v);
        if (!b) continue;
        const o = v * 3;
        const la = Math.hypot(a[0], a[1], a[2]) || 1, lb = Math.hypot(b[0], b[1], b[2]) || 1;
        let x = na[o] + a[0] / la - b[0] / lb;
        let y = na[o + 1] + a[1] / la - b[1] / lb;
        let z = na[o + 2] + a[2] / la - b[2] / lb;
        const l = Math.hypot(x, y, z);
        if (l < 1e-5) continue;
        na[o] = x / l; na[o + 1] = y / l; na[o + 2] = z / l;
      }
      Na.addUpdateRange(vmin * 3, (vmax - vmin + 1) * 3);
      Na.needsUpdate = true;
    }
    Pa.addUpdateRange(vmin * 3, (vmax - vmin + 1) * 3);
    Pa.needsUpdate = true;
    geo.boundingSphere = null;
    // Where her pieces are now, for the next hit to find them.
    for (let b = lo; b <= hi; b++) {
      const list = part.buckets[b];
      if (!list) continue;
      for (const t of list) {
        const o = t * 3;
        const A = ia[o] * 3, B = ia[o + 1] * 3, C = ia[o + 2] * 3;
        part.cent[o] = (pa[A] + pa[B] + pa[C]) / 3;
        part.cent[o + 1] = (pa[A + 1] + pa[B + 1] + pa[C + 1]) / 3;
        part.cent[o + 2] = (pa[A + 2] + pa[B + 2] + pa[C + 2]) / 3;
      }
    }
    return moved.length / 4;
  }

  /** The area-weighted sum of the faces round each moving corner. */
  faceSums(part, lo, hi, stampArr, stamp, moved) {
    const pa = part.mesh.geometry.attributes.position.array;
    const ia = part.idx.array;
    const want = new Map();
    for (let i = 0; i < moved.length; i += 4) want.set(moved[i], null);
    for (let b = Math.max(0, lo - 1); b <= Math.min(part.buckets.length - 1, hi + 1); b++) {
      const list = part.buckets[b];
      if (!list) continue;
      for (const t of list) {
        if (part.dead[t]) continue;
        const o = t * 3;
        const a = ia[o], bb = ia[o + 1], c = ia[o + 2];
        if (!want.has(a) && !want.has(bb) && !want.has(c)) continue;
        const A = a * 3, B = bb * 3, Cc = c * 3;
        const ux = pa[B] - pa[A], uy = pa[B + 1] - pa[A + 1], uz = pa[B + 2] - pa[A + 2];
        const vx = pa[Cc] - pa[A], vy = pa[Cc + 1] - pa[A + 1], vz = pa[Cc + 2] - pa[A + 2];
        const nx = uy * vz - uz * vy, ny = uz * vx - ux * vz, nz = ux * vy - uy * vx;
        for (const v of [a, bb, c]) {
          if (!want.has(v)) continue;
          let s = want.get(v);
          if (!s) want.set(v, (s = [0, 0, 0]));
          s[0] += nx; s[1] += ny; s[2] += nz;
        }
      }
    }
    for (const [v, s] of want) if (!s) want.delete(v);
    return want;
  }

  /** A whole buffer that is not plating (her insides), every corner in range. */
  warpAll(geo, zlo, zhi, fn, D) {
    const Pa = geo.attributes.position;
    if (!Pa) return 0;
    const pa = Pa.array;
    let vmin = Infinity, vmax = -1, n = 0;
    for (let o = 0; o < pa.length; o += 3) {
      const z = pa[o + 2];
      if (z < zlo || z > zhi) continue;
      if (!fn(pa[o], pa[o + 1], z, D)) continue;
      pa[o] += D[0]; pa[o + 1] += D[1]; pa[o + 2] += D[2];
      const v = o / 3;
      if (v < vmin) vmin = v;
      if (v > vmax) vmax = v;
      n++;
    }
    if (vmax >= 0) {
      Pa.addUpdateRange(vmin * 3, (vmax - vmin + 1) * 3);
      Pa.needsUpdate = true;
      geo.boundingSphere = null;
    }
    return n;
  }

  // ------------------------------------------------------ her own steel ---

  /** Her fittings' triangles in a buffer: they are shed by their own slots, so never split. */
  fitMask(part) {
    if (part.fitMask !== undefined) return part.fitMask;
    let m = null;
    const F = this.view.fittings;
    if (F && F.pieces) {
      for (const pc of F.pieces) {
        // Only what can come off her whole (a locker, a gun tub, a boat):
        // it is shed by its own slots, so it is never cut up. Her hull
        // bands, decks and deckhouses are registered too, but they stay.
        if (!pc.fitting) continue;
        for (const s of pc.spans) {
          if (s.mesh !== part.mesh) continue;
          m = m || new Uint8Array(part.count);
          for (let i = s.i0; i < s.i0 + s.ic; i += 3) m[(i / 3) | 0] = 1;
        }
      }
    }
    part.fitMask = m;
    return m;
  }

  /** How square a triangle of hers is to `n` (its normal's cosine with it). */
  facing(part, t, n) {
    const pa = part.mesh.geometry.attributes.position.array;
    const ia = part.idx.array;
    const A = ia[t * 3] * 3, B = ia[t * 3 + 1] * 3, C = ia[t * 3 + 2] * 3;
    const ux = pa[B] - pa[A], uy = pa[B + 1] - pa[A + 1], uz = pa[B + 2] - pa[A + 2];
    const vx = pa[C] - pa[A], vy = pa[C + 1] - pa[A + 1], vz = pa[C + 2] - pa[A + 2];
    const x = uy * vz - uz * vy, y = uz * vx - ux * vz, z = ux * vy - uy * vx;
    const l = Math.hypot(x, y, z);
    return l > 1e-12 ? (x * n[0] + y * n[1] + z * n[2]) / l : 0;
  }

  fitting(part, t) {
    const m = this.fitMask(part);
    return !!(m && t < m.length && m[t]);
  }

  /**
   * Her plating round a point cut fine enough to crumple (Plating.densify).
   * Returns the seam corners, per buffer, that must not move.
   */
  fine(c, n, R, edge, T = Infinity, cap = 24000, grade = 0, par = 0) {
    const skip = par > 0
      ? (part, t) => this.fitting(part, t) || Math.abs(this.facing(part, t, n)) < par
      : (part, t) => this.fitting(part, t);
    const got = this.plating.densify(c[0], c[1], c[2], R, edge, { skip, n, T, cap, grade });
    const pins = new Map();
    for (const g of got) pins.set(g.part, g.pins);
    return pins;
  }

  /** warp(), with the corners in `pins` (per buffer) held where they are. */
  warpPinned(pins, zlo, zhi, fn, whole = false, stiff = 0) {
    this.pins = pins;
    this.stiff = stiff;
    try { return this.warp(zlo, zhi, fn, whole); } finally { this.pins = null; this.stiff = 0; }
  }

  /**
   * The plate round a hit buckled: pushed in (`out` false) or blown out,
   * dished, creased across on two families of fold and crumpled all over
   * the way crushed sheet steel goes (ridged, sharp-edged), her own plating
   * cut fine first so it has the pieces to do it in. (c, n) is the point
   * struck and the way the plate faces there; `r` the hole; `limit` the
   * furthest any corner may move off the plate.
   */
  buckle(c, n, r, { out = false, thick = 0.02, seed = 0, limit = Infinity, power = 1, keepIn = null } = {}) {
    if (!this.plating || !GPU.marks) return 0;
    const rnd = rng(seed + 11);
    // Armour bends less than plating, and a belt hardly at all.
    const give = Math.min(1, Math.max(0.18, 1 - (thick - 0.02) * 4.5));
    const R = r * (out ? 2.7 : 2.4 + rnd() * 0.7) + 1.0;
    let depth = (out ? 0.36 + r * 0.34 : 0.22 + r * 0.3) * give * power;
    // A shader hole's limit holds only inside it; round it she dents as deep
    // as she will.
    if (!keepIn) depth = Math.min(depth, limit / 1.3);
    depth = Math.min(depth, out ? 2.2 : 1.8);
    if (depth < 0.02) return 0;
    const [a, b] = basis(n);
    const T = Math.max(1.2, r * 0.45);
    // Cut fine: about a fifteenth of the dent across, never under 0.22 m.
    const fineEdge = Math.max(0.25, Math.min(0.5, R / 12));
    const pins = this.fine(c, n, R, fineEdge, T * 2.5, 12000, R * 0.3);
    // The creases: two families at angles of their own, as far apart as her
    // frames, and the puckers round the hole.
    const f1 = rnd() * Math.PI, f2 = f1 + 0.9 + rnd() * 1.2;
    const lam = Math.min(3.2, Math.max(1.1, R * 0.32));
    const k1 = [Math.cos(f1) / lam, Math.sin(f1) / lam], k2 = [Math.cos(f2) / (lam * 0.62), Math.sin(f2) / (lam * 0.62)];
    const s1 = rnd(), s2 = rnd(), s3 = rnd() * 6.28;
    const lobes = 4 + Math.floor(rnd() * 4);
    const sign = out ? 1 : -1;
    const R2 = R * R;
    const fn = (x, y, z, D) => {
      const dx = x - c[0], dy = y - c[1], dz = z - c[2];
      const off = dx * n[0] + dy * n[1] + dz * n[2];
      if (off > T * 2.5 || off < -T * 2.5) return false;
      const u = dx * a[0] + dy * a[1] + dz * a[2];
      const w = dx * b[0] + dy * b[1] + dz * b[2];
      const rr = u * u + w * w;
      if (rr >= R2) return false;
      const q = Math.sqrt(rr) / R;
      const F = (1 - q * q) * (1 - q * q);
      // What stands within the dent's depth behind or before her plate (a
      // bulkhead's head under a deck) goes with it, else the plate is pushed
      // through it.
      const o2 = Math.max(0, Math.abs(off) - depth - 0.3) / T;
      const g = Math.exp(-o2 * o2);
      const k = F * g;
      if (k < 1e-4) return false;
      // Dished: a crater with a hard shoulder rather than a smooth bowl.
      const dish = Math.min(1, (1 - q) * 1.6);
      const crease = 0.5 * tri(u * k1[0] + w * k1[1] + s1) + 0.35 * tri(u * k2[0] + w * k2[1] + s2);
      const th = Math.atan2(w, u);
      const puck = Math.sin(th * lobes + s3) * Math.max(0, 1 - Math.abs(q - 0.4) * 2);
      const fold = crinkle(x, y, z, seed, 1.4);
      let dn = depth * (sign * dish * g + k * (0.3 * crease + 0.22 * puck + 0.42 * fold));
      if (!keepIn || inRing(keepIn, x, y, z)) { if (dn > limit) dn = limit; else if (dn < -limit) dn = -limit; }
      // And the plate dragged toward the hole (in) or away from the burst
      // (out), and rucked sideways where it folded.
      const pull = depth * 0.32 * k * q * (out ? -0.6 : 1);
      const ql = Math.sqrt(rr) || 1;
      const ruck = depth * 0.16 * k;
      const du = -u / ql * pull + ruck * crinkle(x + 7.1, y, z, seed + 3, 1.1);
      const dw = -w / ql * pull + ruck * crinkle(x, y + 5.3, z, seed + 5, 1.1);
      D[0] = n[0] * dn + a[0] * du + b[0] * dw;
      D[1] = n[1] * dn + a[1] * du + b[1] * dw;
      D[2] = n[2] * dn + a[2] * du + b[2] * dw;
      return true;
    };
    return this.warpPinned(pins, c[2] - R - T * 2.5, c[2] + R + T * 2.5, fn, false, fineEdge * 4);
  }

  /**
   * The plate round a hole torn open, as it is: her own plating round the
   * edge of the hole split along ragged lines running out from it into
   * tongues, and each tongue bent back off the hole about its root -- in,
   * for a round that came in from outside; out and over, for a burst inside
   * her -- curled toward its tip, twisted, sagging if it hangs. Nothing is
   * added: the tongues are the plate that was there, cut along the lines
   * between its own triangles (which is what makes the tear ragged).
   *
   * `c`, `n`, `r` as for buckle; `hole` the shader hole if there is one
   * (its ragged edge is where the tongues start).
   */
  tear(c, n, r, { out = false, thick = 0.02, seed = 0, hole = null, power = 1, core = null, down = [0, -1, 0] } = {}) {
    if (!this.plating || !GPU.marks) return 0;
    const P = this.plating;
    const rnd = rng(seed + 29);
    const [a, b] = basis(n);
    const give = Math.min(1, Math.max(0.15, 1 - (thick - 0.02) * 4.5));
    const edge = (u) => (hole ? ringReach(hole[0], hole[1], hole[2], hole[3], n, u) * LIP : (core != null ? Math.max(0.12, core) : r));
    // The tongues: their widths round the hole, none alike, and how far out
    // each is torn.
    const count = Math.max(3, Math.min(out ? 10 : 8, Math.round((out ? 4 : 3) + r * 1.3 * give + rnd() * 2)));
    const cuts = [];
    let sum = 0;
    for (let i = 0; i < count; i++) { const s = 0.5 + rnd(); cuts.push(s); sum += s; }
    let ang = rnd() * Math.PI * 2;
    const tongues = [];
    for (let i = 0; i < count; i++) {
      const span = (cuts[i] / sum) * Math.PI * 2;
      const wall = (out ? 1.15 : 0.95) * Math.min(1, 0.6 + give * 0.45) * Math.min(1.2, 0.6 + power * 0.4);
      tongues.push({
        from: ang, span,
        reach: 0.9 + rnd() * 0.9 + (out ? 0.3 : 0),   // how far past the hole's edge it tore, in hole radii
        fold: (0.55 + rnd() * 0.9) * wall,
        curl: (0.3 + rnd() * 1.3) * wall * give,
        twist: (rnd() - 0.5) * 1.2 * give,
        sag: 0.25 + rnd() * 0.6,
      });
      ang += span;
    }
    // How far out a tongue tore: a share of the hole, but no further than
    // steel tears, so a big hole's petals are short against it (the photos:
    // a bomb's hole in a deck is ringed by a lip of curled petals, not walls).
    const tearCap = (E) => Math.min(1.8, 0.35 + E * 0.3);
    const rootAt = (tg, E) => E + Math.min(E * tg.reach, tearCap(E));
    const sectorOf = (th) => {
      let d = th - tongues[0].from;
      d -= Math.floor(d / (Math.PI * 2)) * Math.PI * 2;
      let acc = 0;
      for (let i = 0; i < tongues.length; i++) { acc += tongues[i].span; if (d < acc) return i; }
      return tongues.length - 1;
    };
    const T = Math.max(0.9, r * 0.35);
    const Rmax = r * 2.6 * LIP + 1.5;
    const sign = out ? 1 : -1;
    // Where a point lies: across the plate (u, w), its bearing round the hole,
    // how far out it is, and the hole's edge on that bearing.
    const where = (x, y, z) => {
      const dx = x - c[0], dy = y - c[1], dz = z - c[2];
      const off = dx * n[0] + dy * n[1] + dz * n[2];
      const u = dx * a[0] + dy * a[1] + dz * a[2];
      const w = dx * b[0] + dy * b[1] + dz * b[2];
      const d = Math.hypot(u, w);
      const th = Math.atan2(w, u);
      const dir = d > 1e-6 ? [(a[0] * u + b[0] * w) / d, (a[1] * u + b[1] * w) / d, (a[2] * u + b[2] * w) / d] : a;
      return { off, u, w, d, th, dir };
    };
    // A tongue's fold at a point: bent about its root, curled toward its tip.
    const bend = (k, pt, D) => {
      const tg = tongues[k];
      const E = edge(pt.dir);
      const root = rootAt(tg, E);
      if (pt.d >= root || pt.d < E * 0.5 || Math.abs(pt.off) > T) return false;
      const L = Math.max(0.2, root - E);
      const s = (root - pt.d) / L;           // 0 at its root, 1 at its torn end
      // Walked out from the root: along the plate, and off it.
      let along = 0, offp = 0;
      const steps = 6;
      const ds = (root - pt.d) / steps;
      for (let i = 0; i < steps; i++) {
        const t = (i + 0.5) / steps * s;
        const th = tg.fold * Math.min(1, t * 1.6) + tg.curl * t * t;
        along += Math.cos(th) * ds;
        offp += Math.sin(th) * ds;
      }
      // Across it, from its middle line: the twist lifts one side.
      const mid = tg.from + tg.span / 2;
      const across = pt.d * Math.sin(pt.th - mid);
      const lift = tg.twist * across * s;
      // A tongue torn out of her side hangs under its own weight.
      const hang = (down[0] * n[0] + down[1] * n[1] + down[2] * n[2]);
      const sag = tg.sag * s * s * L * 0.35 * (1 - Math.abs(hang));
      const crumple = 0.07 * L * s * crinkle(pt.u * 1.7, pt.w * 1.7, pt.off, seed + k, 1);
      const newD = root - along;           // how far out from the middle it now is
      const dr = newD - pt.d;
      const dn = sign * (offp + lift) + crumple;
      D[0] = pt.dir[0] * dr + n[0] * dn + down[0] * sag;
      D[1] = pt.dir[1] * dr + n[1] * dn + down[1] * sag;
      D[2] = pt.dir[2] * dr + n[2] * dn + down[2] * sag;
      return true;
    };
    // Her plating round the hole, cut fine (buckle has done most of it).
    // Only the plate she was struck on tears: a deck or a bulkhead that runs
    // through it square is bent with it (buckle) but not split into tongues.
    const PAR = 0.6;
    const zoneR = r * 2.4 * LIP;
    const pins = this.fine(c, n, Rmax, Math.max(0.2, Math.min(0.35, r / 6)), T, 14000, zoneR, PAR);
    // The triangles each tongue is made of: those whose middle lies out past
    // the hole's edge and inside how far it tore. (What is inside the edge is
    // the hole: it stays, and the shader keeps it gone.)
    let moved = 0;
    for (const part of P.parts) {
      if (c[2] + Rmax + 2 < part.minZ || c[2] - Rmax - 2 > part.maxZ) continue;
      const geo = part.mesh.geometry;
      const ia = part.idx.array;
      const lo = Math.max(0, Math.floor((c[2] - Rmax - 2 - part.minZ) / BUCKET));
      const hi = Math.min(part.buckets.length - 1, Math.floor((c[2] + Rmax + 2 - part.minZ) / BUCKET));
      const pa0 = geo.attributes.position.array;
      const own = new Map();     // corner -> the tongue it is part of, or -1 (the hole, staying)
      const groups = [];         // [triangle, tongue]
      for (let bk = lo; bk <= hi; bk++) {
        const list = part.buckets[bk];
        if (!list) continue;
        for (const t of list) {
          if (part.dead[t] || this.fitting(part, t)) continue;
          const o = t * 3;
          if (ia[o] === ia[o + 1] && ia[o] === ia[o + 2]) continue;
          const pt = where(part.cent[o], part.cent[o + 1], part.cent[o + 2]);
          if (Math.abs(pt.off) > T || pt.d > Rmax) continue;
          // A deck or bulkhead running through it stays where it is, and
          // the tongue tears away from it along their seam.
          if (Math.abs(this.facing(part, t, n)) < PAR) { groups.push([t, -2]); continue; }
          const E = edge(pt.dir);
          const k = sectorOf(pt.th);
          if (pt.d < E) { groups.push([t, -1]); continue; }
          const root = rootAt(tongues[k], E);
          if (pt.d >= root) continue;
          // A triangle reaching out past where the tear ran is plate it did
          // not reach: it stays, and the tongue tears off it.
          let past = false;
          for (let j = 0; j < 3; j++) {
            const v = ia[o + j] * 3;
            const q = where(pa0[v], pa0[v + 1], pa0[v + 2]);
            if (q.d > root * 1.08 + 0.05) { past = true; break; }
          }
          groups.push([t, past ? -2 : k]);
        }
      }
      if (!groups.some((g) => g[1] >= 0)) continue;
      // Each corner belongs to one tongue (or the hole); a corner two of them
      // share is split, and that is the tear.
      groups.sort((p, q) => p[1] - q[1]);
      const clones = new Map();  // corner * 16 + tongue -> its copy
      const want = [];           // corners to copy
      const fix = [];            // [index slot, corner key]
      for (const [t, k] of groups) {
        for (let j = 0; j < 3; j++) {
          const v = ia[t * 3 + j];
          const had = own.get(v);
          if (had === undefined) { own.set(v, k); continue; }
          if (had === k || (k < 0 && had < 0)) continue;
          // A tongue and the plate that stays share the corners along its
          // root: they hold it on. Only a corner the tongue moves is split.
          if (k >= 0 && had < 0) {
            const q = where(pa0[v * 3], pa0[v * 3 + 1], pa0[v * 3 + 2]);
            if (q.d >= rootAt(tongues[k], edge(q.dir)) * 0.97) continue;
          }
          const key = v * 16 + (k + 1);
          if (!clones.has(key)) { clones.set(key, -1); want.push(v); }
          fix.push(t * 3 + j, key, v);
        }
      }
      // The copies, on the end of her buffer.
      if (want.length) {
        const nv0 = part.vused || geo.attributes.position.count;
        const attrs = [];
        for (const name of Object.keys(geo.attributes)) {
          const A = geo.attributes[name];
          if (A.isInterleavedBufferAttribute) continue;
          const add = [];
          for (const v of want) for (let j = 0; j < A.itemSize; j++) add.push(A.array[v * A.itemSize + j]);
          attrs.push({ name, A, w: A.itemSize, add });
        }
        let i = 0;
        for (const [key] of clones) clones.set(key, nv0 + i++);
        P.grow(part, want.length, 0, attrs);
        P.lock(part, [...want, ...clones.values()]);
      }
      const ia2 = part.idx.array;
      for (let i = 0; i < fix.length; i += 3) {
        const nv = clones.get(fix[i + 1]);
        ia2[fix[i]] = nv;
        own.set(nv, (fix[i + 1] % 16) - 1);
      }
      // Each tongue bent, corner by corner.
      const pa = part.mesh.geometry.attributes.position.array;
      const D = this.D;
      const pinned = pins.get(part);
      const fair = part.mesh.geometry.userData.fair || null;
      let vmin = Infinity, vmax = -1;
      for (const [v, k] of own) {
        if (k < 0 || (pinned && pinned.has(v))) continue;
        const o = v * 3;
        const pt = where(pa[o], pa[o + 1], pa[o + 2]);
        if (!bend(k, pt, D)) continue;
        pa[o] += D[0]; pa[o + 1] += D[1]; pa[o + 2] += D[2];
        if (fair && o + 2 < fair.length) { fair[o] += D[0]; fair[o + 1] += D[1]; fair[o + 2] += D[2]; }
        if (v < vmin) vmin = v;
        if (v > vmax) vmax = v;
        moved++;
      }
      if (vmax < 0) continue;
      // Lit as the bent plate it is now.
      renormal(part, groups.filter((g) => g[1] >= 0).map((g) => g[0]));
      const Pa = part.mesh.geometry.attributes.position;
      Pa.addUpdateRange(vmin * 3, (vmax - vmin + 1) * 3);
      Pa.needsUpdate = true;
      part.mesh.geometry.boundingSphere = null;
      for (const [t] of groups) {
        const o = t * 3;
        const A = ia2[o] * 3, B = ia2[o + 1] * 3, C = ia2[o + 2] * 3;
        part.cent[o] = (pa[A] + pa[B] + pa[C]) / 3;
        part.cent[o + 1] = (pa[A + 1] + pa[B + 1] + pa[C + 1]) / 3;
        part.cent[o + 2] = (pa[A + 2] + pa[B + 2] + pa[C + 2]) / 3;
      }
      flush(part, 0, part.count * 3);
    }
    // The cut faces round the hole: the tongues are bent away from where
    // they stood, so they go (the tongues' own torn edges are the edge now).
    if (P.cut && moved) {
      let reach = 0;
      for (const tg of tongues) reach = Math.max(reach, tg.reach);
      P.cut.hideWhere((x, y, z) => {
        const pt = where(x, y, z);
        const E = edge(pt.dir);
        return Math.abs(pt.off) < T + 0.3 && pt.d < E + Math.min(E * reach, tearCap(E)) + 0.3;
      });
    }
    return moved;
  }

  /**
   * Her bow (`end` 1) or her stern (-1) driven back on itself by `by`
   * metres: shortened, folded, twisted and dropped, over a length of her that
   * is as long as a crush that size crumples -- and, toward the tip, torn up:
   * her plating split along ragged lines into sheets, each wrenched its own
   * way, the mass of torn and twisted steel a stem driven into something
   * leaves. Everything of her there goes the same way -- plating, insides,
   * holes, mountings. Nothing is added to her: every sheet is her own plate.
   */
  crush(end, by, seed = 0) {
    const view = this.view;
    if (!this.plating || by <= 0.05) return 0;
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
    const lam = 2.0 + rnd() * 1.4;
    const ph = rnd() * 6.28;
    const lean = (rnd() - 0.5) * 2;       // twisted to one side
    const droop = 0.2 + rnd() * 0.4;      // and dropped
    // Cut fine enough to fold, finest at the tip.
    const zc = (z0 + tip) / 2;
    const cEdge = Math.max(0.4, Math.min(0.8, by / 7));
    const pins = this.fine([0, (view.deckY || 6) * 0.5, tip], null, L * 1.1 + beam, cEdge, Infinity, 24000, by * 1.2);
    const fn = (x, y, z, D) => {
      const s = (z - z0) * end;
      if (s <= 0) return false;
      const sn = Math.min(1.15, s / L);
      const s2 = sn * sn;
      const side = Math.max(-1, Math.min(1, x / Math.max(1, beam)));
      // Concertina'd: folds across her, out and in, growing toward the tip.
      const fold = Math.sin((s / lam) * 6.2832 + ph + y * 0.25);
      const amp = by * 0.26 * sn * (0.6 + 0.4 * Math.abs(fold));
      // Crushed sheet: sharp ridged folds at three sizes.
      const cn = crinkle(x * 0.5, y * 0.5, z * 0.5, seed, 1);
      const cm = crinkle(x * 1.3, y * 1.3, z * 1.3, seed + 9, 1);
      const rough = by * sn * (0.2 * cn + 0.09 * cm);
      D[0] = amp * fold * side + by * 0.3 * lean * s2 + rough * (0.6 + Math.abs(side));
      D[1] = -by * droop * s2 + amp * 0.35 * Math.cos((s / lam) * 6.2832 + ph) + rough * 0.6;
      D[2] = -end * by * s2 + rough * 0.5;
      return true;
    };
    const zlo = Math.min(z0, tip) - 1, zhi = Math.max(z0, tip) + 1;
    const moved = this.warpPinned(pins, zlo, zhi, fn, true, cEdge * 5);
    // Torn up toward the tip: her plating there split into sheets (cells
    // round scattered points, so the tears run every way), each wrenched
    // about its own middle -- bent back, twisted, splayed -- the more the
    // nearer the tip.
    this.shred(end, z0, tip, L, by, seed, pins, cEdge * 4);
    // Her holes (the shader's) moved with the plate they are in.
    const H = view.holes;
    if (H && H.list.length) {
      const D = this.D;
      for (const h of H.list) if (fn(h[0], h[1], h[2], D)) { h[0] += D[0]; h[1] += D[1]; h[2] += D[2]; }
      const n = Math.min(H.list.length, 24);
      const from = H.list.length - n;
      for (let i = 0; i < n; i++) {
        const h = H.list[from + i];
        H.U.uHoles.value[i].set(h[0], h[1], h[2], h[3]);
      }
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

  /** The tip of a crushed end torn into sheets of her own plate (see crush). */
  shred(end, z0, tip, L, by, seed, pins, longest = 3) {
    const P = this.plating;
    const rnd = rng(seed + 77);
    const tipNow = tip - end * by;
    const zA = tipNow - end * L * 0.55;        // the torn part: the half nearest the tip
    const lo = Math.min(zA, tipNow) - 1, hi = Math.max(zA, tipNow) + 2;
    // Seed points the sheets form round, about 2.5 m apart.
    const cell = Math.max(1.6, Math.min(3.2, by * 0.5));
    const sheetAt = (x, y, z) => {
      const ix = Math.floor(x / cell), iy = Math.floor(y / cell), iz = Math.floor(z / cell);
      let best = Infinity, id = 0;
      for (let dx = -1; dx <= 1; dx++) for (let dy = -1; dy <= 1; dy++) for (let dz = -1; dz <= 1; dz++) {
        const X = ix + dx, Y = iy + dy, Z = iz + dz;
        const px = (X + ihash(X, Y, Z, seed)) * cell, py = (Y + ihash(X, Y, Z, seed + 1)) * cell, pz = (Z + ihash(X, Y, Z, seed + 2)) * cell;
        const d = (x - px) ** 2 + (y - py) ** 2 + (z - pz) ** 2;
        if (d < best) { best = d; id = ((X & 1023) * 1048576 + (Y & 1023) * 1024 + (Z & 1023)); }
      }
      return id;
    };
    const wrench = new Map();
    const spinOf = (id) => {
      let w = wrench.get(id);
      if (!w) {
        const r = rng(id ^ (seed * 7919));
        w = { ax: [r() - 0.5, r() - 0.5, r() - 0.5], ang: (0.35 + r() * 0.9), push: [(r() - 0.5), (r() - 0.6), (r() - 0.5) * 0.6] };
        const l = Math.hypot(...w.ax) || 1;
        w.ax = w.ax.map((q) => q / l);
        wrench.set(id, w);
      }
      return w;
    };
    const D = [0, 0, 0];
    for (const part of P.parts) {
      if (hi < part.minZ || lo > part.maxZ) continue;
      const geo = part.mesh.geometry;
      const ia = part.idx.array;
      const bl = Math.max(0, Math.floor((lo - part.minZ) / BUCKET));
      const bh = Math.min(part.buckets.length - 1, Math.floor((hi - part.minZ) / BUCKET));
      const groups = [];
      const pp = geo.attributes.position.array;
      for (let bk = bl; bk <= bh; bk++) {
        const list = part.buckets[bk];
        if (!list) continue;
        for (const t of list) {
          if (part.dead[t] || this.fitting(part, t)) continue;
          const o = t * 3;
          if (ia[o] === ia[o + 1] && ia[o] === ia[o + 2]) continue;
          const z = part.cent[o + 2];
          if ((z - zA) * end < 0) continue;
          // A long sliver of her is not torn up: the sheets tear off it.
          const A = ia[o] * 3, B = ia[o + 1] * 3, C = ia[o + 2] * 3;
          const e2 = Math.max((pp[A] - pp[B]) ** 2 + (pp[A + 1] - pp[B + 1]) ** 2 + (pp[A + 2] - pp[B + 2]) ** 2,
            (pp[C] - pp[B]) ** 2 + (pp[C + 1] - pp[B + 1]) ** 2 + (pp[C + 2] - pp[B + 2]) ** 2,
            (pp[A] - pp[C]) ** 2 + (pp[A + 1] - pp[C + 1]) ** 2 + (pp[A + 2] - pp[C + 2]) ** 2);
          groups.push([t, e2 > longest * longest ? -2 : sheetAt(part.cent[o], part.cent[o + 1], z)]);
        }
      }
      if (!groups.length) continue;
      groups.sort((p, q) => p[1] - q[1]);
      const own = new Map(), clones = new Map(), want = [], fix = [];
      for (const [t, k] of groups) {
        for (let j = 0; j < 3; j++) {
          const v = ia[t * 3 + j];
          const had = own.get(v);
          if (had === undefined) { own.set(v, k); continue; }
          if (had === k || (k < 0 && had < 0)) continue;
          const key = v + ':' + k;
          if (!clones.has(key)) { clones.set(key, -1); want.push(v); }
          fix.push([t * 3 + j, key, k]);
        }
      }
      if (want.length) {
        const nv0 = part.vused || geo.attributes.position.count;
        const attrs = [];
        for (const name of Object.keys(geo.attributes)) {
          const A = geo.attributes[name];
          if (A.isInterleavedBufferAttribute) continue;
          const add = [];
          for (const v of want) for (let j = 0; j < A.itemSize; j++) add.push(A.array[v * A.itemSize + j]);
          attrs.push({ name, A, w: A.itemSize, add });
        }
        let i = 0;
        for (const [key] of clones) clones.set(key, nv0 + i++);
        P.grow(part, want.length, 0, attrs);
        P.lock(part, [...want, ...clones.values()]);
      }
      const ia2 = part.idx.array;
      for (const [slot, key, k] of fix) { const nv = clones.get(key); ia2[slot] = nv; own.set(nv, k); }
      // Each sheet peeled back off its after edge, where it is still joined
      // to her: its hinge is its corner furthest from the tip, and it is
      // bent about it, the more the further out along it (so it curls, not
      // swings flat), outward off her and back.
      const pa = part.mesh.geometry.attributes.position.array;
      const mid = new Map();
      for (const [v, k] of own) {
        let m = mid.get(k);
        if (!m) mid.set(k, (m = [0, 0, 0, 0, Infinity, 0, 0, 0, -Infinity]));
        const x = pa[v * 3], y = pa[v * 3 + 1], z = pa[v * 3 + 2];
        m[0] += x; m[1] += y; m[2] += z; m[3]++;
        const u = (z - zA) * end;
        if (u < m[4]) { m[4] = u; m[5] = x; m[6] = y; m[7] = z; }
        if (u > m[8]) m[8] = u;
      }
      const midY = (this.view.deckY || 6) * 0.45;
      const pinned = pins.get(part);
      const q = new THREE.Quaternion(), vec = new THREE.Vector3(), ax = new THREE.Vector3();
      let vmin = Infinity, vmax = -1;
      for (const [v, k] of own) {
        if (k < 0 || (pinned && pinned.has(v))) continue;
        const m = mid.get(k);
        const cx = m[0] / m[3], cy = m[1] / m[3], cz = m[2] / m[3];
        // The nearer the tip, the harder it was wrenched; nothing at the
        // edge of the torn part, so the tear dies out into her.
        const s = Math.max(0, Math.min(1, (cz - zA) * end / Math.max(1, (tipNow - zA) * end)));
        const k2 = s * s;
        if (k2 < 1e-3) continue;
        const w = spinOf(k);
        const o = v * 3;
        const len = Math.max(0.5, m[8] - m[4]);
        const u = Math.max(0, Math.min(1, ((pa[o + 2] - zA) * end - m[4]) / len));
        // Out off her: away from her middle line, and up off her keel.
        let ox = cx, oy = (cy - midY) * 0.7;
        const ol = Math.hypot(ox, oy) || 1;
        ox /= ol; oy /= ol;
        // Axis: along her, crossed with out, tipped a little either way.
        ax.set(end * -oy + w.ax[0] * 0.35, end * ox + w.ax[1] * 0.35, w.ax[2] * 0.35).normalize();
        q.setFromAxisAngle(ax, w.ang * k2 * u * 1.6);
        vec.set(pa[o] - m[5], pa[o + 1] - m[6], pa[o + 2] - m[7]).applyQuaternion(q);
        const drop = w.push[1] * by * 0.12 * k2 * u;
        D[0] = m[5] + vec.x - pa[o];
        D[1] = m[6] + vec.y - pa[o + 1] + drop;
        D[2] = m[7] + vec.z - pa[o + 2];
        pa[o] += D[0]; pa[o + 1] += D[1]; pa[o + 2] += D[2];
        if (v < vmin) vmin = v;
        if (v > vmax) vmax = v;
      }
      if (vmax < 0) continue;
      renormal(part, groups.filter((g) => g[1] >= 0).map((g) => g[0]));
      const Pa = part.mesh.geometry.attributes.position;
      Pa.addUpdateRange(vmin * 3, (vmax - vmin + 1) * 3);
      Pa.needsUpdate = true;
      part.mesh.geometry.boundingSphere = null;
      for (const [t] of groups) {
        const o = t * 3;
        const A = ia2[o] * 3, B = ia2[o + 1] * 3, C = ia2[o + 2] * 3;
        part.cent[o] = (pa[A] + pa[B] + pa[C]) / 3;
        part.cent[o + 1] = (pa[A + 1] + pa[B + 1] + pa[C + 1]) / 3;
        part.cent[o + 2] = (pa[A + 2] + pa[B + 2] + pa[C + 2]) / 3;
      }
      flush(part, 0, part.count * 3);
    }
  }

  /** Nothing of her is added here any more: kept so older callers find nothing to throw. */
  loose() { return []; }

  fallOff() { return []; }

  dispose() {}
}

// -------------------------------------------------------------- helpers ----

/** Two ways across a plate facing n. */
function basis(n) {
  let a = Math.abs(n[1]) > 0.8 ? [1, 0, 0] : [0, 1, 0];
  const dt = a[0] * n[0] + a[1] * n[1] + a[2] * n[2];
  a = [a[0] - n[0] * dt, a[1] - n[1] * dt, a[2] - n[2] * dt];
  const al = Math.hypot(...a) || 1;
  a = [a[0] / al, a[1] / al, a[2] / al];
  const b = [n[1] * a[2] - n[2] * a[1], n[2] * a[0] - n[0] * a[2], n[0] * a[1] - n[1] * a[0]];
  return [a, b];
}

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

/** The normals of a buffer's corners on these triangles, off the faces they are on now. */
function renormal(part, tris) {
  const geo = part.mesh.geometry;
  const Na = geo.attributes.normal;
  if (!Na) return;
  const na = Na.array, pa = geo.attributes.position.array, ia = part.idx.array;
  const sum = new Map();
  for (const t of tris) {
    const o = t * 3;
    const A = ia[o], B = ia[o + 1], C = ia[o + 2];
    const ux = pa[B * 3] - pa[A * 3], uy = pa[B * 3 + 1] - pa[A * 3 + 1], uz = pa[B * 3 + 2] - pa[A * 3 + 2];
    const vx = pa[C * 3] - pa[A * 3], vy = pa[C * 3 + 1] - pa[A * 3 + 1], vz = pa[C * 3 + 2] - pa[A * 3 + 2];
    const nx = uy * vz - uz * vy, ny = uz * vx - ux * vz, nz = ux * vy - uy * vx;
    for (const v of [A, B, C]) {
      let s = sum.get(v);
      if (!s) sum.set(v, (s = [0, 0, 0]));
      s[0] += nx; s[1] += ny; s[2] += nz;
    }
  }
  let lo = Infinity, hi = -1;
  for (const [v, s] of sum) {
    const l = Math.hypot(s[0], s[1], s[2]);
    if (l < 1e-9) continue;
    // Keep the way she was modelled to face (her normals may point either
    // way round a face's winding).
    const o = v * 3;
    const k = (s[0] * na[o] + s[1] * na[o + 1] + s[2] * na[o + 2]) < 0 ? -1 : 1;
    na[o] = k * s[0] / l; na[o + 1] = k * s[1] / l; na[o + 2] = k * s[2] / l;
    lo = Math.min(lo, v); hi = Math.max(hi, v);
  }
  if (hi >= 0) {
    Na.addUpdateRange(lo * 3, (hi - lo + 1) * 3);
    Na.needsUpdate = true;
  }
}

/** Her index changed between `from` and `to` (slots): sent up. */
function flush(part, from, to) {
  const idx = part.idx;
  if (idx.addUpdateRange) idx.addUpdateRange(from, to - from);
  idx.needsUpdate = true;
}
