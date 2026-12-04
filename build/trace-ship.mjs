// A ship traced off a model rather than cut from it: for models whose licence
// lets the game look at them but not carry them (the G3's, the N3's and the
// Elco boat's are non-commercial). Nothing of the model is kept -- not a face,
// not a normal, not a picture. What is taken off it is numbers, as a draughtsman
// would take them off a drawing:
//
//   * her lines: her half-breadth station by station, every half metre of her
//     length and every quarter metre of her height, and her deck edge;
//   * the plan of her upperworks: how high she stands over every half-metre
//     square of her deck, with anything thinner than a metre and a half --
//     wires, rails, stanchions -- left out, and her masts found as poles;
//   * where every one of her mountings stands, which way it faces and how high
//     its seat is (build/kriss-hull.mjs's own measure of the model, `seats`).
//
// and she is built afresh out of those numbers: a hull lofted through her
// lines, her upperworks as blocks of the heights measured, and every mounting
// drawn here out of boxes and cylinders at its real size (MOUNTS below). That
// new ship replaces the model in build/kriss-hull.mjs (as its `reshape`), which
// cuts her for the game as it cuts any other.
//
//   SEATS=1 node build/prepare-<ship>-hull.mjs    measures the seats only

/** Her own pieces are named so the cut finds them: `hull`, `upper`, `gun_<kind>_<n>`. */
const NAME = { hull: 'traced_hull', upper: 'traced_upper', mast: 'traced_mast' };

// ------------------------------------------------------------------ a mesh --

/** A soup of triangles, built in a mounting's own frame and stood where it goes. */
export class Soup {
  constructor() { this.P = []; this.T = []; }
  v(x, y, z) { this.P.push(x, y, z); return this.P.length / 3 - 1; }
  tri(a, b, c) { this.T.push(a, b, c); }
  quad(a, b, c, d) { this.T.push(a, b, c, a, c, d); }
  /** A box between two corners. */
  box(x0, y0, z0, x1, y1, z1, bottom = true) {
    const v = [];
    for (const [x, y, z] of [[x0, y0, z0], [x1, y0, z0], [x1, y1, z0], [x0, y1, z0], [x0, y0, z1], [x1, y0, z1], [x1, y1, z1], [x0, y1, z1]]) v.push(this.v(x, y, z));
    this.quad(v[0], v[3], v[2], v[1]);       // aft face, -z
    this.quad(v[4], v[5], v[6], v[7]);       // fore face, +z
    this.quad(v[0], v[4], v[7], v[3]);       // -x
    this.quad(v[1], v[2], v[6], v[5]);       // +x
    this.quad(v[3], v[7], v[6], v[2]);       // top
    if (bottom) this.quad(v[0], v[1], v[5], v[4]);
    return this;
  }
  /** A box about a centre, w across, h up, d fore and aft. */
  boxAt(cx, cy, cz, w, h, d) { return this.box(cx - w / 2, cy, cz - d / 2, cx + w / 2, cy + h, cz + d / 2); }
  /** A frustum standing up y, radius r0 at its foot and r1 at its head. */
  post(cx, y0, cz, r0, h, r1 = r0, seg = 16) {
    const a = [], b = [];
    for (let i = 0; i < seg; i++) {
      const t = (i / seg) * Math.PI * 2, c = Math.cos(t), s = Math.sin(t);
      a.push(this.v(cx + c * r0, y0, cz + s * r0)); b.push(this.v(cx + c * r1, y0 + h, cz + s * r1));
    }
    const top = this.v(cx, y0 + h, cz), foot = this.v(cx, y0, cz);
    for (let i = 0; i < seg; i++) {
      const j = (i + 1) % seg;
      this.quad(a[i], b[i], b[j], a[j]);
      this.tri(top, b[j], b[i]);
      this.tri(foot, a[i], a[j]);
    }
    return this;
  }
  /** A tube lying fore and aft from z0 forward, tapering from r0 to r1. */
  barrel(cx, cy, z0, len, r0, r1 = r0, seg = 10) {
    const a = [], b = [];
    for (let i = 0; i < seg; i++) {
      const t = (i / seg) * Math.PI * 2, c = Math.cos(t), s = Math.sin(t);
      a.push(this.v(cx + c * r0, cy + s * r0, z0)); b.push(this.v(cx + c * r1, cy + s * r1, z0 + len));
    }
    const fore = this.v(cx, cy, z0 + len), aft = this.v(cx, cy, z0);
    for (let i = 0; i < seg; i++) {
      const j = (i + 1) % seg;
      this.quad(a[i], a[j], b[j], b[i]);
      this.tri(fore, b[i], b[j]);
      this.tri(aft, a[j], a[i]);
    }
    return this;
  }
  /** A tube lying athwartships, for a rangefinder: centred on (cy, cz), `len` across. */
  across(cy, cz, len, r, seg = 10) {
    const a = [], b = [];
    for (let i = 0; i < seg; i++) {
      const t = (i / seg) * Math.PI * 2, c = Math.cos(t), s = Math.sin(t);
      a.push(this.v(-len / 2, cy + c * r, cz + s * r)); b.push(this.v(len / 2, cy + c * r, cz + s * r));
    }
    const p = this.v(len / 2, cy, cz), q = this.v(-len / 2, cy, cz);
    for (let i = 0; i < seg; i++) {
      const j = (i + 1) % seg;
      this.quad(a[i], b[i], b[j], a[j]);
      this.tri(p, b[j], b[i]);
      this.tri(q, a[i], a[j]);
    }
    return this;
  }
  /**
   * A gunhouse: its side profile -- a flat roof, a face sloped down to the
   * ports, a vertical back -- drawn across its width. `d` long, `h` high, the
   * face sloping back `slope` metres from its foot to the roof.
   */
  house(w, h, d, slope, y0 = 0, zc = 0, rear = 0) {
    const prof = [[-d / 2 + zc, 0], [d / 2 + zc, 0], [d / 2 + zc, h * 0.38], [d / 2 + zc - slope, h], [-d / 2 + zc + rear, h], [-d / 2 + zc, h - rear]];
    const L = prof.map(([z, y]) => this.v(-w / 2, y0 + y, z)), R = prof.map(([z, y]) => this.v(w / 2, y0 + y, z));
    const n = prof.length;
    for (let i = 0; i < n; i++) {
      const j = (i + 1) % n;
      this.quad(L[i], L[j], R[j], R[i]);
    }
    for (let i = 1; i < n - 1; i++) { this.tri(L[0], L[i + 1], L[i]); this.tri(R[0], R[i], R[i + 1]); }
    return this;
  }
  /** Another soup taken into this one. */
  add(o) {
    const base = this.P.length / 3;
    this.P.push(...o.P);
    for (const t of o.T) this.T.push(base + t);
    return this;
  }
  /** Turned `ry` about her height (0: facing her bow) and stood at (x, y, z). */
  placed(x, y, z, ry) {
    const c = Math.cos(ry), s = Math.sin(ry);
    const out = new Soup();
    for (let i = 0; i < this.P.length; i += 3) {
      const px = this.P[i], pz = this.P[i + 2];
      out.P.push(x + px * c + pz * s, y + this.P[i + 1], z - px * s + pz * c);
    }
    out.T = this.T.slice();
    return out;
  }
}

// ------------------------------------------------------------- mountings --
//
// Each at its real size, in its own frame: its seat at y = 0 on its axis of
// training, facing +z.

const range = (n, gap) => Array.from({ length: n }, (_, i) => (i - (n - 1) / 2) * gap);

export const MOUNTS = {
  /** A British triple turret: 16-inch (the G3's) or 18-inch (the N3's). */
  triple({ cal = 16 } = {}) {
    const k = cal / 16;
    const s = new Soup();
    s.post(0, -0.6, 0, 6.2 * k, 1.0);                                   // the barbette's crown
    s.house(11.4 * k, 3.4 * k, 13.6 * k, 1.6 * k, 0.4, -0.6 * k, 0.5);  // the gunhouse
    s.across(0.4 + 3.4 * k - 0.4, -5.6 * k, 12.6 * k, 0.55 * k);         // the rangefinder across her back
    for (const x of range(3, 2.75 * k)) {
      s.boxAt(x, 0.4 + 1.0 * k, 6.2 * k, 1.3 * k, 1.5 * k, 1.0 * k);    // the port shield
      s.barrel(x, 0.4 + 1.6 * k, 6.4 * k, (cal === 18 ? 20.6 : 18.3), 0.5 * k, 0.3 * k);
    }
    return s;
  },
  /** A twin gunhouse for 6-inch or 5.25-inch guns. */
  twin({ len = 7.6, w = 5.2, h = 2.7, d = 6.2, r = 0.17, gap = 1.35 } = {}) {
    const s = new Soup();
    s.post(0, -0.3, 0, w * 0.5, 0.5);
    s.house(w, h, d, 0.9, 0.2, -0.3, 0.3);
    for (const x of range(2, gap)) s.barrel(x, 0.2 + h * 0.4, d / 2 - 0.5, len, r, r * 0.75);
    return s;
  },
  /** A shielded single high-angle gun: the 4.7-inch. */
  singleHA({ len = 4.8, r = 0.1 } = {}) {
    const s = new Soup();
    s.post(0, 0, 0, 0.7, 1.1, 0.5);
    s.boxAt(0, 1.0, -0.2, 1.1, 0.8, 2.2);                               // cradle and breech
    s.box(-1.2, 0.5, 0.6, 1.2, 2.6, 0.75);                              // the shield's face
    s.box(-1.2, 0.5, -1.2, -1.1, 2.6, 0.75); s.box(1.1, 0.5, -1.2, 1.2, 2.6, 0.75);
    s.box(-1.2, 2.5, -1.2, 1.2, 2.6, 0.75);
    s.barrel(0, 1.55, 0.6, len, r, r * 0.8);
    return s;
  },
  /** A multiple light gun on a powered mounting: pom-pom, Bofors sextuple, twin. */
  multiple({ rows = 2, cols = 4, gap = 0.42, len = 2.4, r = 0.065, w = 3.0, d = 2.4, h = 1.3, base = 1.4, radar = false } = {}) {
    const s = new Soup();
    s.post(0, 0, 0, base, 0.7, base * 0.9);
    s.boxAt(0, 0.7, -0.3, w, h, d);
    for (let i = 0; i < rows; i++) for (const x of range(cols, gap)) {
      const y = 0.7 + h * 0.5 + (i - (rows - 1) / 2) * 0.42;
      s.barrel(x, y, d / 2 - 0.4, 0.9, r * 2.2, r * 2.0);                // the water jacket, the flash eliminator's housing
      s.barrel(x, y, d / 2 - 0.4, len, r, r);
    }
    if (radar) s.boxAt(0, 0.7 + h, -0.9, 1.4, 1.0, 1.2);
    return s;
  },
  /** A single Bofors or Oerlikon on its pedestal, behind its shield. */
  single({ len = 2.2, r = 0.05, guns = 1, h = 1.3, shield = 1.2 } = {}) {
    const s = new Soup();
    s.post(0, 0, 0, 0.32, h - 0.2, 0.2, 10);
    s.boxAt(0, h - 0.3, -0.2, 0.5 + 0.2 * guns, 0.45, 0.9);
    s.box(-shield / 2, h - 0.55, 0.3, shield / 2, h + 0.55, 0.36);
    for (const x of range(guns, 0.32)) {
      s.barrel(x, h, -0.4, len, r, r * 0.85);
      s.post(x, h + 0.1, -0.2, 0.2, 0.12, 0.2, 10);                     // the drum
    }
    return s;
  },
  /** An open tub with a twin machine gun on a ring: the PT boat's twin .50s. */
  tub({ r = 0.8, h = 0.9 } = {}) {
    const s = new Soup();
    const seg = 18;
    const a = [], b = [], c = [], d = [];
    for (let i = 0; i < seg; i++) {
      const t = (i / seg) * Math.PI * 2, x = Math.cos(t), z = Math.sin(t);
      a.push(s.v(x * r, 0, z * r)); b.push(s.v(x * r, h, z * r));
      c.push(s.v(x * (r - 0.06), 0, z * (r - 0.06))); d.push(s.v(x * (r - 0.06), h, z * (r - 0.06)));
    }
    for (let i = 0; i < seg; i++) {
      const j = (i + 1) % seg;
      s.quad(a[i], b[i], b[j], a[j]); s.quad(c[j], d[j], d[i], c[i]); s.quad(b[i], d[i], d[j], b[j]);
    }
    s.post(0, 0, 0, 0.1, h + 0.35, 0.08, 8);
    for (const x of range(2, 0.36)) s.barrel(x, h + 0.4, -0.5, 1.75, 0.045, 0.035, 8);
    return s;
  },
};

// -------------------------------------------------------- the measuring --

/** Every point of a face, every `step` metres or so over it. */
function sampleFace(P, a, b, c, step, out) {
  const e = Math.max(Math.hypot(P[a] - P[b], P[a + 1] - P[b + 1], P[a + 2] - P[b + 2]),
    Math.hypot(P[b] - P[c], P[b + 1] - P[c + 1], P[b + 2] - P[c + 2]), Math.hypot(P[c] - P[a], P[c + 1] - P[a + 1], P[c + 2] - P[a + 2]));
  const n = Math.min(60, Math.max(1, Math.ceil(e / step)));
  for (let i = 0; i <= n; i++) for (let j = 0; j <= n - i; j++) {
    const u = i / n, v = j / n, w = 1 - u - v;
    out(P[a] * w + P[b] * u + P[c] * v, P[a + 1] * w + P[b + 1] * u + P[c + 1] * v, P[a + 2] * w + P[b + 2] * u + P[c + 2] * v);
  }
}

/**
 * The reshape that traces her. `cfg`:
 *
 *   seats      { kind: [{ x, z, y, rest }] }: where her mountings stand (kriss-hull's MOUNTS)
 *   build      { kind: (seat, i) => Soup }: each mounting, in its own frame
 *   skip       a pattern of the model's piece names not to trace: her guns, her wires
 *   skipNodes  the same, by number
 *   hullBelow  her hull is the model's pieces that reach this far under her waterline
 *   extra      (add) => void: anything more of hers, built here (her torpedo tubes)
 *   upperStep  the plan's square, metres
 *   open       how many squares thin a thing must be to be left out of her plan
 *   masts      { min }: poles in her plan that stand that far over it
 */
export function traced(cfg) {
  return (model) => {
    const { P, T, L, j } = model;
    const names = j.nodes.map((n) => n?.name || '');
    const skip = new Set();
    names.forEach((n, i) => { if ((cfg.skip && cfg.skip.test(n)) || (cfg.skipNodes || []).includes(i)) skip.add(i); });
    // Her hull: the pieces that reach under her waterline.
    const reach = new Map();
    for (let t = 0; t < T.length / 3; t++) {
      const l = L[t];
      let m = reach.get(l) ?? Infinity;
      for (let k = 0; k < 3; k++) m = Math.min(m, P[T[t * 3 + k] * 3 + 1]);
      reach.set(l, m);
    }
    const hullNodes = new Set([...reach].filter(([l, m]) => m < -(cfg.hullBelow ?? 1) && !skip.has(l)).map(([l]) => l));
    let z0 = Infinity, z1 = -Infinity, xMax = 0, yKeel = Infinity;
    for (let i = 0; i < P.length; i += 3) { z0 = Math.min(z0, P[i + 2]); z1 = Math.max(z1, P[i + 2]); yKeel = Math.min(yKeel, P[i + 1]); }

    // ---- her lines ----
    const DZ = 0.5, DY = 0.25;
    const NZ = Math.ceil((z1 - z0) / DZ) + 1;
    const Y0 = Math.floor(yKeel / DY) * DY;
    let NY = 0;
    const hb = [];            // hb[zi][yi]: her half-breadth, or -1 where none of her is
    const upperPts = [];
    const hullTop = new Float64Array(NZ).fill(-Infinity);
    const grow = (zi, yi, x) => {
      if (!hb[zi]) hb[zi] = [];
      while (hb[zi].length <= yi) hb[zi].push(-1);
      if (x > hb[zi][yi]) hb[zi][yi] = x;
      NY = Math.max(NY, yi + 1);
    };
    for (let t = 0; t < T.length / 3; t++) {
      const l = L[t];
      if (skip.has(l)) continue;
      const isHull = hullNodes.has(l);
      sampleFace(P, T[t * 3] * 3, T[t * 3 + 1] * 3, T[t * 3 + 2] * 3, isHull ? 0.2 : (cfg.upperStep ? cfg.upperStep / 2 : 0.25), (x, y, z) => {
        if (isHull) {
          const zi = Math.round((z - z0) / DZ), yi = Math.round((y - Y0) / DY);
          grow(zi, yi, Math.abs(x));
          if (y > hullTop[zi]) hullTop[zi] = y;
        } else upperPts.push(x, y, z);
      });
    }
    // Her deck edge at each station: the highest of her shell that is still
    // most of her breadth there, carried through her ends.
    const maxHb = hb.map((r) => (r ? Math.max(...r) : 0));
    let deck = new Float64Array(NZ).fill(NaN);
    for (let zi = 0; zi < NZ; zi++) {
      const r = hb[zi];
      if (!r) continue;
      for (let yi = r.length - 1; yi >= 0; yi--) if (r[yi] >= 0.7 * maxHb[zi]) { deck[zi] = Y0 + yi * DY; break; }
    }
    const median = (a, w) => a.map((_, i) => {
      const v = []; for (let k = -w; k <= w; k++) if (i + k >= 0 && i + k < a.length && !Number.isNaN(a[i + k])) v.push(a[i + k]);
      v.sort((p, q) => p - q); return v.length ? v[v.length >> 1] : NaN;
    });
    deck = Float64Array.from(median(Array.from(deck), 4));
    // What of her hull pieces stands over her deck -- a barbette, a boat's
    // cabin -- is her upperworks.
    for (let t = 0; t < T.length / 3; t++) {
      if (!hullNodes.has(L[t])) continue;
      sampleFace(P, T[t * 3] * 3, T[t * 3 + 1] * 3, T[t * 3 + 2] * 3, cfg.upperStep ? cfg.upperStep / 2 : 0.25, (x, y, z) => {
        const zi = Math.round((z - z0) / DZ);
        if (zi >= 0 && zi < NZ && y > deck[zi] + 0.3) upperPts.push(x, y, z);
      });
    }
    // Her half-breadth from her keel up to her deck edge, every station, gaps
    // filled from the heights either side and smoothed along her length.
    const K = 28;
    const rings = [];
    for (let zi = 0; zi < NZ; zi++) {
      const r = hb[zi];
      if (!r || Number.isNaN(deck[zi])) continue;
      const top = Math.round((deck[zi] - Y0) / DY);
      // Her keel: the lowest of her that is more than a fin -- her rudder and
      // her skeg are not her bottom.
      let bot = r.findIndex((v) => v >= (cfg.keelHalf ?? 0.45));
      if (bot < 0 || bot >= top) continue;
      const col = [];
      for (let yi = bot; yi <= top; yi++) {
        let v = r[yi] ?? -1;
        if (v < 0) {
          let a = yi - 1, b = yi + 1;
          while (a > bot && (r[a] ?? -1) < 0) a--;
          while (b < top && (r[b] ?? -1) < 0) b++;
          const va = r[a] ?? 0, vb = (r[b] ?? -1) >= 0 ? r[b] : va;
          v = va + ((vb - va) * (yi - a)) / Math.max(1, b - a);
        }
        col.push(v);
      }
      // Under her widest she only narrows going down: her screws' shafts and
      // their brackets, her rudder and her bilge keels stand out of her lines
      // and are not them.
      const widest = col.indexOf(Math.max(...col));
      for (let i = widest - 1; i >= 0; i--) col[i] = Math.min(col[i], col[i + 1]);
      const yb = Y0 + bot * DY, yt = deck[zi];
      const pts = [];
      for (let k = 0; k <= K; k++) {
        const y = yb + (yt - yb) * (k / K);
        const q = (y - yb) / DY;
        const i0 = Math.min(col.length - 1, Math.floor(q)), i1 = Math.min(col.length - 1, i0 + 1);
        pts.push([col[i0] + (col[i1] - col[i0]) * (q - i0), y]);
      }
      rings.push({ z: z0 + zi * DZ, pts, deck: yt });
    }
    // Smoothed station to station: a hull is fair, sampling is not.
    const fair = rings.map((r, i) => ({
      z: r.z, deck: r.deck,
      pts: r.pts.map(([, y], k) => {
        let sx = 0, sy = 0, n = 0;
        for (let d = -2; d <= 2; d++) {
          const q = rings[i + d];
          if (!q || Math.abs(q.z - r.z) > 2.6) continue;
          const wgt = 3 - Math.abs(d);
          sx += q.pts[k][0] * wgt; sy += q.pts[k][1] * wgt; n += wgt;
        }
        return [sx / n, i === 0 || i === rings.length - 1 ? y : sy / n];
      }),
    }));
    // ---- her hull, lofted ----
    const hull = new Soup();
    const ringV = fair.map((r) => {
      const ids = [];
      // starboard (-x) from her keel up, across her deck, port down to her keel
      for (const [x, y] of r.pts) ids.push(hull.v(-x, y, r.z));
      const camber = Math.min(0.3, r.pts[K][0] * 0.02);
      ids.push(hull.v(0, r.deck + camber, r.z));
      for (let k = K; k >= 0; k--) ids.push(hull.v(r.pts[k][0], r.pts[k][1], r.z));
      return ids;
    });
    for (let i = 0; i + 1 < ringV.length; i++) {
      const a = ringV[i], b = ringV[i + 1];
      for (let k = 0; k + 1 < a.length; k++) hull.quad(a[k], b[k], b[k + 1], a[k + 1]);
      // her flat of keel: the two bottom points closed
      hull.quad(a[a.length - 1], b[b.length - 1], b[0], a[0]);
    }
    // her transom and her stem, closed flat
    for (const [ids, flip] of [[ringV[0], true], [ringV[ringV.length - 1], false]]) {
      const c = hull.v(0, (hull.P[ids[0] * 3 + 1] + hull.P[ids[K + 1] * 3 + 1]) / 2, hull.P[ids[0] * 3 + 2]);
      for (let k = 0; k < ids.length; k++) {
        const p = ids[k], q = ids[(k + 1) % ids.length];
        if (flip) hull.tri(c, p, q); else hull.tri(c, q, p);
      }
    }
    const deckAtZ = (z) => {
      const i = Math.max(0, Math.min(fair.length - 1, Math.round((z - fair[0].z) / DZ)));
      return fair[i].deck;
    };
    const breadthAt = (z, y) => {
      const i = Math.max(0, Math.min(fair.length - 1, Math.round((z - fair[0].z) / DZ)));
      const r = fair[i];
      let best = 0;
      for (const [x, yy] of r.pts) if (Math.abs(yy - y) < 1) best = Math.max(best, x);
      return best || r.pts[K][0];
    };

    // ---- her upperworks, as a plan of heights ----
    const S = cfg.upperStep ?? 0.5;
    const BX = Math.ceil(Math.max(...fair.map((r) => r.pts[K][0])) / S) + 2;
    const GX = BX * 2 + 1, GZ = Math.ceil((z1 - z0) / S) + 1;
    const top = new Float64Array(GX * GZ).fill(-Infinity);
    const cell = (x, z) => {
      const gx = Math.round(x / S) + BX, gz = Math.round((z - z0) / S);
      return gx >= 0 && gx < GX && gz >= 0 && gz < GZ ? gz * GX + gx : -1;
    };
    for (let i = 0; i < upperPts.length; i += 3) {
      const [x, y, z] = [upperPts[i], upperPts[i + 1], upperPts[i + 2]];
      if (y < deckAtZ(z) + 0.25) continue;
      if (Math.abs(x) > breadthAt(z, deckAtZ(z)) + 0.3) continue;     // nothing hung out past her side
      const c = cell(x, z);
      if (c >= 0 && y > top[c]) top[c] = y;
    }
    const raw = Float64Array.from(top);
    // Opened: eroded then dilated, so whatever is thinner than `open` squares
    // -- a wire, a rail, a stanchion, a mast -- is not hers.
    const morph = (src, op, r) => {
      const out = new Float64Array(src.length);
      for (let gz = 0; gz < GZ; gz++) for (let gx = 0; gx < GX; gx++) {
        let v = op === 'min' ? Infinity : -Infinity;
        for (let dz = -r; dz <= r; dz++) for (let dx = -r; dx <= r; dx++) {
          const a = gx + dx, b = gz + dz;
          const w = a < 0 || a >= GX || b < 0 || b >= GZ ? -Infinity : src[b * GX + a];
          v = op === 'min' ? Math.min(v, w) : Math.max(v, w);
        }
        out[gz * GX + gx] = v;
      }
      return out;
    };
    const R = cfg.open ?? 1;
    const plan = morph(morph(top, 'min', R), 'max', R);
    for (let i = 0; i < plan.length; i++) plan[i] = Math.min(plan[i], raw[i]);
    // ---- her mountings ----
    const pieces = [];
    for (const [kind, seats] of Object.entries(cfg.seats)) {
      seats.forEach((s, i) => {
        const g = cfg.build[kind](s, i);
        pieces.push([`gun_${kind}_${i}`, g.placed(s.x, s.y, s.z, s.rest)]);
      });
    }
    // Nothing of her upperworks stands where a mounting does or its barrels
    // reach: there she is cut down to its seat, so it is never built into a
    // block an overhang over it was measured as.
    for (const [name, g] of pieces) {
      const seatY = Math.min(...g.P.filter((_, k) => k % 3 === 1));
      for (let t = 0; t < g.T.length; t += 3) {
        sampleFace(g.P, g.T[t] * 3, g.T[t + 1] * 3, g.T[t + 2] * 3, 0.25, (x, y, z) => {
          for (const [dx, dz] of [[0, 0], [S / 2, 0], [-S / 2, 0], [0, S / 2], [0, -S / 2]]) {
            const c = cell(x + dx, z + dz);
            if (c >= 0) plan[c] = Math.min(plan[c], seatY);
          }
        });
      }
      void name;
    }
    // In blocks: each run of squares of one height, grown into the largest
    // rectangle it makes, stood on her deck.
    const upper = new Soup();
    const Q = 0.25;
    const lvl = Int32Array.from(plan, (h, i) => {
      if (!Number.isFinite(h)) return 0;
      const z = z0 + Math.floor(i / GX) * S;
      return h > deckAtZ(z) + 0.4 ? Math.round(h / Q) : 0;
    });
    const used = new Uint8Array(lvl.length);
    let blocks = 0;
    for (let gz = 0; gz < GZ; gz++) for (let gx = 0; gx < GX; gx++) {
      const i0 = gz * GX + gx, h = lvl[i0];
      if (!h || used[i0]) continue;
      let w = 1;
      while (gx + w < GX && lvl[i0 + w] === h && !used[i0 + w]) w++;
      let d = 1;
      grow: while (gz + d < GZ) {
        for (let k = 0; k < w; k++) { const q = (gz + d) * GX + gx + k; if (lvl[q] !== h || used[q]) break grow; }
        d++;
      }
      for (let a = 0; a < d; a++) for (let k = 0; k < w; k++) used[(gz + a) * GX + gx + k] = 1;
      const xa = (gx - BX - 0.5) * S, xb = (gx + w - BX - 0.5) * S;
      const za = z0 + (gz - 0.5) * S, zb = z0 + (gz + d - 0.5) * S;
      const foot = Math.min(deckAtZ(za), deckAtZ(zb), deckAtZ((za + zb) / 2)) - 0.1;
      upper.box(xa, foot, za, xb, h * Q, zb, false);
      blocks++;
    }
    // Her masts: what the opening took that stands well over the plan, and
    // stands there all the way up -- not a crane's jib or a wire hung over it.
    const mast = new Soup();
    const minMast = cfg.masts?.min ?? 6;
    const tall = new Map();
    for (let i = 0; i < raw.length; i++) {
      if (!Number.isFinite(raw[i])) continue;
      const z = z0 + Math.floor(i / GX) * S;
      const base = Number.isFinite(plan[i]) ? Math.max(plan[i], deckAtZ(z)) : deckAtZ(z);
      if (raw[i] - base >= minMast) tall.set(i, { base, bins: new Set() });
    }
    for (let i = 0; i < upperPts.length; i += 3) {
      const c = cell(upperPts[i], upperPts[i + 2]);
      const t = tall.get(c);
      if (t && upperPts[i + 1] >= t.base) t.bins.add(Math.floor(upperPts[i + 1] - t.base));
    }
    const poles = [];
    for (const [i, t] of tall) {
      const x = ((i % GX) - BX) * S, z = z0 + Math.floor(i / GX) * S;
      if (t.bins.size < 0.8 * (raw[i] - t.base)) continue;
      const near = poles.find((p) => Math.hypot(p.x - x, p.z - z) < 3);
      if (near) { if (raw[i] > near.top) Object.assign(near, { x, z, top: raw[i], base: t.base }); continue; }
      poles.push({ x, z, top: raw[i], base: t.base });
    }
    for (const p of poles) mast.post(p.x, p.base - 0.2, p.z, cfg.masts?.r ?? 0.45, p.top - p.base + 0.2, (cfg.masts?.r ?? 0.45) * 0.45, 10);

    pieces.unshift([NAME.hull, hull], [NAME.upper, upper]);
    if (poles.length) pieces.splice(2, 0, [NAME.mast, mast]);
    if (cfg.extra) cfg.extra((name, soup) => pieces.push([name, soup]), { deckAtZ, breadthAt });
    console.log(`traced: ${fair.length} stations, ${blocks} blocks of upperworks, ${poles.length} masts, ${pieces.length - 2 - (poles.length ? 1 : 0)} mountings and fittings of her own`);

    // ---- she replaces the model ----
    const nP = [], nT = [], nL = [], nG = [], nM = [], nN = [], nNS = [], nUV = [];
    j.nodes = j.nodes.slice();
    for (const [name, soup] of pieces) {
      const node = j.nodes.length;
      j.nodes.push({ name });
      const base = nP.length / 3;
      for (let i = 0; i < soup.P.length; i += 3) { nP.push(soup.P[i], soup.P[i + 1], soup.P[i + 2]); nN.push(0, 1, 0); nNS.push(NaN, NaN, NaN); nUV.push(0, 0); }
      for (let t = 0; t < soup.T.length; t += 3) { nT.push(base + soup.T[t], base + soup.T[t + 1], base + soup.T[t + 2]); nL.push(node); nG.push(node); nM.push(-1); }
    }
    model.P = nP; model.T = nT; model.L = nL; model.G = nG; model.M = nM; model.N = nN; model.NS = nNS; model.UV = nUV;
    model.O = Array.from({ length: nT.length / 3 }, (_, i) => i);
  };
}

/** Her mountings as build/kriss-hull.mjs measured them off the model, out of the data module it wrote. */
export async function seatsOf(file) {
  const { MOUNTS: M } = await import(`${file}?t=${Date.now()}`);
  const out = {};
  for (const [k, list] of Object.entries(M)) out[k] = list.map((m) => ({ x: m.x, z: m.z, y: m.y, rest: m.rest }));
  return out;
}
