// A sheet of ship's plate, hit.
//
// This is the physics of what crumple.js does to her, with nothing of three.js
// or of any ship in it: a sheet laid on her plating where it was struck, one
// corner every so many centimetres, and the blow worked out on it.
//
// Steel plate hardly stretches. That one fact is what a wrecked ship looks
// like. Pushed in, a sheet that cannot stretch has to find the length from
// somewhere: it draws the plate round it in and rucks it up into folds, it
// creases between the frames that hold it, and where even that is not enough
// it parts -- along a line, from the middle out, the way the pull was
// strongest -- and what lies between two tears is a tongue of plate still
// fast at its root, which the blast then lays right over. So:
//
//   - corners with weight, joined by sides that keep their length. A side
//     pulled past what steel takes yields and stays yielded; one squeezed
//     gives a little and then has to fold. A second set of ties, corner to
//     corner across each side, is the plate's stiffness, and yields too, which
//     is what leaves a crease a crease;
//   - her frames, as lines the sheet is stronger on, so it dishes between them;
//   - the blow, as a push square to the plate as it is now (so a tongue bent
//     over goes on being bent over);
//   - tears, which run along sides between corners. A corner that a tear runs
//     through is parted into one for each side of it. TEARS NEVER CLOSE: a
//     side is only torn if its two ends are not already joined by a tear (or by
//     the edge of the sheet), so nothing can ever be cut out of the sheet.
//     Every scrap of it is still fast to the ship. No piece of her is taken
//     away, none is added, and none is left in the air.
//
// Everything is plain arithmetic on numbers handed in, with chance off a seed,
// so every player's machine bends the same ship the same way.

/** Work that is done a piece at a time, all done now. */
export function through(g) { let q; do q = g.next(); while (!q.done); return q.value; }

/** A run of numbers off a seed, 0..1. */
export function dice(seed) {
  let h = ((seed | 0) * 2654435761 + 0x9e3779b9) >>> 0 || 1;
  return () => {
    h ^= h << 13; h >>>= 0; h ^= h >>> 17; h ^= h << 5; h >>>= 0;
    return (h % 1000003) / 1000003;
  };
}

class Joined {
  constructor(n) { this.p = new Int32Array(n); for (let i = 0; i < n; i++) this.p[i] = i; }

  find(a) { const p = this.p; while (p[a] !== a) { p[a] = p[p[a]]; a = p[a]; } return a; }

  join(a, b) { a = this.find(a); b = this.find(b); if (a === b) return false; this.p[a] = b; return true; }
}

export class Sheet {
  /**
   * `rest` corners (x, y, z), `tris` triples of them, wound so that a face
   * looks out of her. `held[i]` 1 where a corner may not move (the edge of the
   * sheet, where it is still ship); `line[i]` how strong a frame it lies on
   * (0 plain plate, 1 a frame); `heavy[i]` how many times its plate it weighs.
   */
  constructor({ rest, tris, held, line = null, heavy = null }) {
    const nv = rest.length / 3, nt = tris.length / 3;
    this.nv = nv; this.nt = nt;
    this.rest = Float64Array.from(rest);
    this.rv = Int32Array.from(tris);         // her corner, as laid
    this.nd = Int32Array.from(tris);         // the one it is now, tears and all
    const cap = nv + nt * 3 + 8;             // no corner can part more often than this
    this.x = new Float64Array(cap * 3); this.x.set(this.rest);
    this.v = new Float64Array(cap * 3);
    this.px = new Float64Array(cap * 3);
    this.w = new Float64Array(cap);
    this.of = new Int32Array(cap);           // which laid corner a corner is a copy of
    this.n = nv;
    for (let i = 0; i < nv; i++) this.of[i] = i;
    this.held = held;
    this.line = line || new Float64Array(nv);
    const area = new Float64Array(nv);
    this.a0 = new Float64Array(nt);
    for (let t = 0; t < nt; t++) {
      const a = this.area(t);
      this.a0[t] = a;
      for (let k = 0; k < 3; k++) area[this.rv[t * 3 + k]] += a / 3;
    }
    this.mass = area;
    for (let i = 0; i < nv; i++) this.w[i] = held[i] ? 0 : 1 / Math.max(1e-6, area[i] * (1 + this.line[i] * 1.6) * (heavy ? heavy[i] : 1));
    // Her sides, each with the faces it has.
    const at = new Map();
    const E = { a: [], b: [], h0: [], h1: [] };
    for (let t = 0; t < nt; t++) for (let k = 0; k < 3; k++) {
      const p = this.rv[t * 3 + k], q = this.rv[t * 3 + (k + 1) % 3];
      const key = p < q ? p * 1048576 + q : q * 1048576 + p;
      const e = at.get(key);
      if (e === undefined) { at.set(key, E.a.length); E.a.push(p); E.b.push(q); E.h0.push(t * 3 + k); E.h1.push(-1); } else E.h1[e] = t * 3 + k;
    }
    const ne = E.a.length;
    this.ne = ne;
    this.ea = Int32Array.from(E.a); this.eb = Int32Array.from(E.b);
    this.h0 = Int32Array.from(E.h0); this.h1 = Int32Array.from(E.h1);
    this.edgeAt = at;
    this.l0 = new Float64Array(ne);
    this.len = new Float64Array(ne * 2);     // as it has yielded, one for each face once parted
    this.bend = new Float64Array(ne);        // across it, corner to corner
    this.torn = new Uint8Array(ne);
    this.frame = new Float64Array(ne);
    this.eOf = new Int32Array(nt * 3);
    for (let e = 0; e < ne; e++) {
      const a = this.ea[e] * 3, b = this.eb[e] * 3, r = this.rest;
      const l = Math.hypot(r[a] - r[b], r[a + 1] - r[b + 1], r[a + 2] - r[b + 2]);
      this.l0[e] = l; this.len[e * 2] = l; this.len[e * 2 + 1] = l;
      this.frame[e] = Math.min(this.line[this.ea[e]], this.line[this.eb[e]]);
      this.eOf[this.h0[e]] = e;
      if (this.h1[e] >= 0) {
        this.eOf[this.h1[e]] = e;
        const o = this.rv[opp(this.h0[e])] * 3, q = this.rv[opp(this.h1[e])] * 3;
        this.bend[e] = Math.hypot(r[o] - r[q], r[o + 1] - r[q + 1], r[o + 2] - r[q + 2]);
      }
    }
    // The faces round each corner.
    const cnt = new Int32Array(nv + 1);
    for (const v of this.rv) cnt[v + 1]++;
    for (let i = 0; i < nv; i++) cnt[i + 1] += cnt[i];
    this.star0 = cnt;
    this.star = new Int32Array(nt * 3);
    const fill = cnt.slice();
    for (let c = 0; c < nt * 3; c++) this.star[fill[this.rv[c]]++] = c;
    // Tears and the edges of the sheet, as what is already joined up: each run
    // of the sheet's own edge is one thing.
    this.runs = new Joined(nv);
    this.rim = new Uint8Array(nv);
    for (let e = 0; e < ne; e++) if (this.h1[e] < 0) { this.runs.join(this.ea[e], this.eb[e]); this.rim[this.ea[e]] = 1; this.rim[this.eb[e]] = 1; }
    this.tears = new Uint8Array(nv);         // how many torn sides meet here
    this.nrm = new Float64Array(cap * 3);
  }

  area(t) {
    const x = this.rest, r = this.rv;
    const a = r[t * 3] * 3, b = r[t * 3 + 1] * 3, c = r[t * 3 + 2] * 3;
    const ux = x[b] - x[a], uy = x[b + 1] - x[a + 1], uz = x[b + 2] - x[a + 2];
    const vx = x[c] - x[a], vy = x[c + 1] - x[a + 1], vz = x[c + 2] - x[a + 2];
    return Math.hypot(uy * vz - uz * vy, uz * vx - ux * vz, ux * vy - uy * vx) / 2;
  }

  /** The side between two laid corners, or -1. */
  side(p, q) {
    const e = this.edgeAt.get(p < q ? p * 1048576 + q : q * 1048576 + p);
    return e === undefined ? -1 : e;
  }

  /** The laid corners next to one. */
  round(v) {
    const out = [];
    for (let s = this.star0[v]; s < this.star0[v + 1]; s++) {
      const c = this.star[s], t = (c / 3) | 0, k = c - t * 3;
      for (const j of [1, 2]) { const q = this.rv[t * 3 + (k + j) % 3]; if (!out.includes(q)) out.push(q); }
    }
    return out;
  }

  /**
   * A side torn. Refused if it would close a loop (cut a piece out of her), if
   * it is the sheet's edge already, or if it is where the ship begins.
   */
  tear(e) {
    if (e < 0 || this.torn[e] || this.h1[e] < 0) return false;
    const a = this.ea[e], b = this.eb[e];
    if ((this.held[a] && this.rim[a]) || (this.held[b] && this.rim[b])) return false;
    if (!this.runs.join(a, b)) return false;
    this.torn[e] = 1;
    this.tears[a]++; this.tears[b]++;
    this.part(a); this.part(b);
    return true;
  }

  /** A corner parted into one for each run of faces that tears have left round it. */
  part(v) {
    const s0 = this.star0[v], s1 = this.star0[v + 1], m = s1 - s0;
    const group = new Int32Array(m).fill(-1);
    let g = 0;
    for (let i = 0; i < m; i++) {
      if (group[i] >= 0) continue;
      const stack = [i];
      group[i] = g;
      while (stack.length) {
        const c = this.star[s0 + stack.pop()], t = (c / 3) | 0, k = c - t * 3;
        // The two sides of this face that meet here.
        for (const h of [t * 3 + k, t * 3 + (k + 2) % 3]) {
          const e = this.eOf[h];
          if (this.torn[e] || this.h1[e] < 0) continue;
          const o = this.h0[e] === h ? this.h1[e] : this.h0[e];
          const u = (o / 3) | 0;
          for (let j = 0; j < m; j++) if (group[j] < 0 && ((this.star[s0 + j] / 3) | 0) === u) { group[j] = g; stack.push(j); }
        }
      }
      g++;
    }
    if (g < 2) return;
    const first = new Map();                 // corner in use -> the run that keeps it
    const now = new Map();                   // run -> its corner
    for (let i = 0; i < m; i++) {
      const c = this.star[s0 + i], id = this.nd[c], r = group[i];
      let to = now.get(r);
      if (to === undefined) {
        if (!first.has(id)) { first.set(id, r); to = id; } else {
          to = this.n++;
          for (let j = 0; j < 3; j++) { this.x[to * 3 + j] = this.x[id * 3 + j]; this.v[to * 3 + j] = this.v[id * 3 + j]; this.px[to * 3 + j] = this.px[id * 3 + j]; }
          this.of[to] = v; this.w[to] = this.w[id];
        }
        now.set(r, to);
      }
      this.nd[c] = to;
    }
    // Each carries the plate it has left.
    const M = new Map();
    for (let i = 0; i < m; i++) { const c = this.star[s0 + i]; M.set(this.nd[c], (M.get(this.nd[c]) || 0) + this.a0[(c / 3) | 0] / 3); }
    for (const [id, a] of M) if (this.w[id] > 0) this.w[id] = 1 / Math.max(1e-6, a);
  }

  /** How long a side is now (its first face's, or its second's). */
  span(h) {
    const t = (h / 3) | 0, k = h - t * 3, x = this.x;
    const a = this.nd[h] * 3, b = this.nd[t * 3 + (k + 1) % 3] * 3;
    return Math.hypot(x[a] - x[b], x[a + 1] - x[b + 1], x[a + 2] - x[b + 2]);
  }

  /**
   * The blow. `push(t, time)` is how hard it bears on face t (its way in: along
   * the face's own back), in metres a second a second; `kick(v)` the speed a
   * corner is given at the start, along `into`. Runs `steps` steps of `dt`,
   * and settles with `down` pulling on it for the last of them.
   */
  strike(how) { through(this.striking(how)); }

  /** The same, a step at a time: it stops after each, to be gone on with. */
  *striking({ push, kick, into, steps, dt, settle = 0, down = null, rounds = 3, stretch = 0.14, tearing = true,
    crush = 0.82, stiff = 0.5, crease = 0.02, drag = 1.2, floor = null, seed = 1, spread = 2, grain = null, soft = 1, fastest = Infinity, ease = 70 }) {
    const { x, v, px, w, nd } = this;
    const rnd = dice(seed + 101);
    for (let i = 0; i < this.n; i++) {
      if (!w[i]) continue;
      const k = kick(i);
      v[i * 3] += into[0] * k; v[i * 3 + 1] += into[1] * k; v[i * 3 + 2] += into[2] * k;
    }
    // Every side breaks at its own pull: plate, rivets, a weld, a bad heat.
    const strong = new Float64Array(this.ne);
    for (let e = 0; e < this.ne; e++) strong[e] = stretch * (0.7 + rnd() * 0.7) * (1 + this.frame[e] * 0.4);
    const F = new Float64Array(this.x.length);
    if (!this.fn0) { this.normals(); this.fn0 = this.fn.slice(); }
    const all = steps + settle;
    for (let s = 0; s < all; s++) {
      const time = s * dt, late = s >= steps;
      F.fill(0, 0, this.n * 3);
      if (!late) for (let t = 0; t < this.nt; t++) {
        const p = push(t, time);
        if (!p) continue;
        const a = nd[t * 3] * 3, b = nd[t * 3 + 1] * 3, c = nd[t * 3 + 2] * 3;
        const ux = x[b] - x[a], uy = x[b + 1] - x[a + 1], uz = x[b + 2] - x[a + 2];
        const vx = x[c] - x[a], vy = x[c + 1] - x[a + 1], vz = x[c + 2] - x[a + 2];
        const nx = uy * vz - uz * vy, ny = uz * vx - ux * vz, nz = ux * vy - uy * vx;
        const l = Math.hypot(nx, ny, nz) || 1;
        // Gas gets behind a tongue till it is laid over, and no further: it
        // does not roll it up.
        const lie = (nx * this.fn0[t * 3] + ny * this.fn0[t * 3 + 1] + nz * this.fn0[t * 3 + 2]) / l;
        const k = -p * Math.min(1, Math.max(0, lie + 0.35)) * this.a0[t] / 3 / l;
        for (const q of [a, b, c]) { F[q] += nx * k; F[q + 1] += ny * k; F[q + 2] += nz * k; }
      }
      const damp = Math.exp(-(late ? drag * 3 : drag) * dt);
      for (let i = 0; i < this.n; i++) {
        const o = i * 3;
        px[o] = x[o]; px[o + 1] = x[o + 1]; px[o + 2] = x[o + 2];
        if (!w[i]) { v[o] = v[o + 1] = v[o + 2] = 0; continue; }
        for (let j = 0; j < 3; j++) {
          v[o + j] = (v[o + j] + (F[o + j] * w[i] + (down ? down[j] * (late ? 1 : 0.4) : 0)) * dt) * damp;
          x[o + j] += v[o + j] * dt;
        }
      }
      for (let r = 0; r < rounds; r++) this.hold(stiff, soft, (s + r) & 1);
      if (floor) for (let i = 0; i < this.n; i++) if (w[i]) floor(x, i * 3, this.of[i]);
      for (let i = 0; i < this.n; i++) {
        if (!w[i]) continue;
        const o = i * 3;
        v[o] = (x[o] - px[o]) / dt; v[o + 1] = (x[o + 1] - px[o + 1]) / dt; v[o + 2] = (x[o + 2] - px[o + 2]) / dt;
        const sp = Math.hypot(v[o], v[o + 1], v[o + 2]);
        if (sp > fastest) { const k = fastest / sp; v[o] *= k; v[o + 1] *= k; v[o + 2] *= k; }
      }
      this.yield(crush, crease);
      if (tearing && !late && s % 3 === 2) this.rip(strong, spread, grain);
      yield;
    }
    // Any side still longer than steel goes drawn back to what it can be.
    for (let r = 0; r < ease; r++) {
      this.hold(stiff * 0.4 * (1 - r / ease), 1, r & 1);
      if (floor && r < ease * 0.7) for (let i = 0; i < this.n; i++) if (w[i]) floor(x, i * 3, this.of[i]);
      yield;
    }
  }

  /** Sides kept to their length, and the plate to its lie. */
  hold(stiff, soft, back) {
    const { x, w, nd } = this;
    const pull = (i, j, L, k, only) => {
      const wi = w[i], wj = w[j], sum = wi + wj;
      if (!sum) return;
      const a = i * 3, b = j * 3;
      const dx = x[a] - x[b], dy = x[a + 1] - x[b + 1], dz = x[a + 2] - x[b + 2];
      const l = Math.sqrt(dx * dx + dy * dy + dz * dz);
      if (l < 1e-9 || (only && l >= L)) return;
      const c = (l - L) / l / sum * k;
      x[a] -= dx * c * wi; x[a + 1] -= dy * c * wi; x[a + 2] -= dz * c * wi;
      x[b] += dx * c * wj; x[b + 1] += dy * c * wj; x[b + 2] += dz * c * wj;
    };
    const ne = this.ne;
    for (let q = 0; q < ne; q++) {
      const e = back ? ne - 1 - q : q;
      const h = this.h0[e], t = (h / 3) | 0, k = h - t * 3;
      pull(nd[h], nd[t * 3 + (k + 1) % 3], this.len[e * 2], soft, false);
      const g = this.h1[e];
      if (g < 0) continue;
      if (this.torn[e]) {
        const u = (g / 3) | 0, m = g - u * 3;
        pull(nd[g], nd[u * 3 + (m + 1) % 3], this.len[e * 2 + 1], soft, false);
      } else pull(nd[opp(h)], nd[opp(g)], this.bend[e], stiff * (1 + this.frame[e]), false);
    }
  }

  /** What was pulled, squeezed or bent past what it takes stays so. */
  yield(crush, crease) {
    for (let e = 0; e < this.ne; e++) {
      const L0 = this.l0[e];
      for (let f = 0; f < 2; f++) {
        const h = f ? this.h1[e] : this.h0[e];
        if (h < 0 || (f && !this.torn[e])) continue;
        const l = this.span(h), L = this.len[e * 2 + f];
        if (l > L * 1.004) this.len[e * 2 + f] = Math.min(L0 * 1.22, L + (l - L * 1.004) * 0.6);
        else if (l < L * 0.99) this.len[e * 2 + f] = Math.max(L0 * crush, L + (l - L * 0.99) * 0.3);
      }
      if (!this.torn[e]) this.len[e * 2 + 1] = this.len[e * 2];
      if (this.bend[e] && !this.torn[e]) {
        const a = this.nd[opp(this.h0[e])] * 3, b = this.nd[opp(this.h1[e])] * 3, x = this.x;
        const l = Math.hypot(x[a] - x[b], x[a + 1] - x[b + 1], x[a + 2] - x[b + 2]);
        const B = this.bend[e], d = l - B, lim = B * crease;
        if (d > lim) this.bend[e] = B + (d - lim) * 0.5; else if (d < -lim) this.bend[e] = B + (d + lim) * 0.5;
      }
    }
  }

  /**
   * Where the plate is pulled hardest it parts, square across the pull, and a
   * tear that has begun runs on sooner than another begins.
   */
  rip(strong, spread, grain) {
    const r = this.rest;
    const want = [];
    for (let v = 0; v < this.nv; v++) {
      if (this.held[v] || (this.rim[v] && this.tears[v])) continue;
      const tip = this.tears[v];
      if (tip > 1 && tip > spread) continue;
      // The pull here: each side by how far it has yielded, and which way.
      let over = 0, ex = 0, ey = 0, ez = 0;
      for (const q of this.round(v)) {
        const e = this.side(v, q);
        if (this.torn[e]) continue;
        const k = (this.len[e * 2] / this.l0[e] - 1) / strong[e];
        if (k > over) { over = k; ex = r[q * 3] - r[v * 3]; ey = r[q * 3 + 1] - r[v * 3 + 1]; ez = r[q * 3 + 2] - r[v * 3 + 2]; }
      }
      const need = tip === 1 ? 0.55 : 1.15;
      if (over > need) want.push([over / need, v, ex, ey, ez]);
    }
    want.sort((a, b) => b[0] - a[0]);
    let left = 4;
    for (const [, v, ex, ey, ez] of want) {
      if (!left) break;
      const l = Math.hypot(ex, ey, ez) || 1;
      // The side that lies most nearly square across the pull (and, for a tip,
      // on from the way it was going rather than back on itself).
      let bx = 0, by = 0, bz = 0;
      if (this.tears[v] === 1) for (const q of this.round(v)) if (this.torn[this.side(v, q)]) { bx = r[v * 3] - r[q * 3]; by = r[v * 3 + 1] - r[q * 3 + 1]; bz = r[v * 3 + 2] - r[q * 3 + 2]; }
      const bl = Math.hypot(bx, by, bz);
      let best = -1, score = 0.35;
      for (const q of this.round(v)) {
        const e = this.side(v, q);
        if (this.torn[e] || this.h1[e] < 0 || this.held[q]) continue;
        const dx = r[q * 3] - r[v * 3], dy = r[q * 3 + 1] - r[v * 3 + 1], dz = r[q * 3 + 2] - r[v * 3 + 2];
        const d = Math.hypot(dx, dy, dz);
        let sc = 1 - Math.abs((dx * ex + dy * ey + dz * ez) / (d * l));
        if (bl) sc = sc * 0.6 + 0.55 * (dx * bx + dy * by + dz * bz) / (d * bl);
        if (grain) sc += grain(dx / d, dy / d, dz / d) * 0.25;
        if (sc > score) { score = sc; best = e; }
      }
      if (this.tear(best)) left--;
    }
  }

  /**
   * A tear begun: from corner `v`, `far` metres out along (dx, dy, dz), as
   * raggedly as the plate's own corners make it. Returns how many sides went.
   */
  run(v, d, far, rnd, wander = 0.5) {
    const r = this.rest;
    let n = 0, gone = 0, dir = d.slice();
    const o = [r[v * 3], r[v * 3 + 1], r[v * 3 + 2]];
    for (let guard = 0; guard < 80 && gone < far; guard++) {
      let best = -1, to = -1, score = 0.2;
      for (const q of this.round(v)) {
        const e = this.side(v, q);
        if (this.torn[e] || this.h1[e] < 0 || this.held[q]) continue;
        const dx = r[q * 3] - r[v * 3], dy = r[q * 3 + 1] - r[v * 3 + 1], dz = r[q * 3 + 2] - r[v * 3 + 2];
        const l = Math.hypot(dx, dy, dz);
        const sc = (dx * dir[0] + dy * dir[1] + dz * dir[2]) / l + (rnd() - 0.5) * wander;
        if (sc > score && this.runs.find(v) !== this.runs.find(q)) { score = sc; best = e; to = q; }
      }
      if (best < 0 || !this.tear(best)) break;
      n++;
      v = to;
      gone = Math.hypot(r[v * 3] - o[0], r[v * 3 + 1] - o[1], r[v * 3 + 2] - o[2]);
      for (let j = 0; j < 3; j++) dir[j] += (rnd() - 0.5) * wander * 0.5;
    }
    return n;
  }

  /** Each corner's own normal, off the faces round it as they lie now. */
  normals() {
    const { x, nd, nrm } = this;
    nrm.fill(0);
    const fn = this.fn || (this.fn = new Float64Array(this.nt * 3));
    for (let t = 0; t < this.nt; t++) {
      const a = nd[t * 3] * 3, b = nd[t * 3 + 1] * 3, c = nd[t * 3 + 2] * 3;
      const ux = x[b] - x[a], uy = x[b + 1] - x[a + 1], uz = x[b + 2] - x[a + 2];
      const vx = x[c] - x[a], vy = x[c + 1] - x[a + 1], vz = x[c + 2] - x[a + 2];
      const nx = uy * vz - uz * vy, ny = uz * vx - ux * vz, nz = ux * vy - uy * vx;
      const l = Math.hypot(nx, ny, nz) || 1;
      fn[t * 3] = nx / l; fn[t * 3 + 1] = ny / l; fn[t * 3 + 2] = nz / l;
      for (const q of [a, b, c]) { nrm[q] += nx; nrm[q + 1] += ny; nrm[q + 2] += nz; }
    }
    for (let i = 0; i < this.n; i++) {
      const o = i * 3, l = Math.hypot(nrm[o], nrm[o + 1], nrm[o + 2]) || 1;
      nrm[o] /= l; nrm[o + 1] /= l; nrm[o + 2] /= l;
    }
    return nrm;
  }

  /**
   * The sheet cut finer where it is folded (a side whose curve stands more than
   * `sag` metres off it; Infinity for nowhere), each new corner put where a
   * curve through its two neighbours would have it, so a bent plate is bent
   * and not faceted.
   * Returns plain arrays: laid corners `p0`, where they are now `p1`, their
   * normals then and now `n0`, `n1` (`s1` for the light, broken along a
   * crease), how badly each was used `hurt`, whether on a torn edge `edge`,
   * the faces, and which laid face each came `from`.
   */
  finer(sag = 0.02, crease = 0.72) {
    const n1 = this.normals().slice(0, this.n * 3);
    const { x, nd, rest, rv, nt } = this;
    // As laid.
    const n0 = new Float64Array(this.nv * 3);
    for (let t = 0; t < nt; t++) {
      const a = rv[t * 3] * 3, b = rv[t * 3 + 1] * 3, c = rv[t * 3 + 2] * 3;
      const ux = rest[b] - rest[a], uy = rest[b + 1] - rest[a + 1], uz = rest[b + 2] - rest[a + 2];
      const vx = rest[c] - rest[a], vy = rest[c + 1] - rest[a + 1], vz = rest[c + 2] - rest[a + 2];
      const nx = uy * vz - uz * vy, ny = uz * vx - ux * vz, nz = ux * vy - uy * vx;
      for (const q of [a, b, c]) { n0[q] += nx; n0[q + 1] += ny; n0[q + 2] += nz; }
    }
    for (let i = 0; i < this.nv; i++) { const o = i * 3, l = Math.hypot(n0[o], n0[o + 1], n0[o + 2]) || 1; n0[o] /= l; n0[o + 1] /= l; n0[o + 2] /= l; }
    const hurtOf = new Float64Array(this.n), seen = new Float64Array(this.n);
    for (let e = 0; e < this.ne; e++) {
      const s = Math.abs(this.len[e * 2] / this.l0[e] - 1) * 4 + (this.bend[e] ? 0.8 * Math.max(0, 1 - this.span2(e)) : 0);
      const h = this.h0[e], t = (h / 3) | 0, k = h - t * 3;
      for (const q of [nd[h], nd[t * 3 + (k + 1) % 3]]) { hurtOf[q] += s; seen[q]++; }
    }
    const P0 = [], P1 = [], N0 = [], N1 = [], H = [], E = [];
    const put = (a0, a1, m0, m1, h, e) => { P0.push(a0[0], a0[1], a0[2]); P1.push(a1[0], a1[1], a1[2]); N0.push(m0[0], m0[1], m0[2]); N1.push(m1[0], m1[1], m1[2]); H.push(h); E.push(e); return H.length - 1; };
    const get = (A, i) => [A[i * 3], A[i * 3 + 1], A[i * 3 + 2]];
    const corner = new Int32Array(this.n).fill(-1);
    const cornerOf = (c) => {
      const id = nd[c];
      if (corner[id] < 0) corner[id] = put(get(rest, rv[c]), get(x, id), get(n0, rv[c]), get(n1, id), Math.min(1, hurtOf[id] / Math.max(1, seen[id])), this.tears[rv[c]] ? 1 : 0);
      return corner[id];
    };
    const mids = new Map();
    const mid = (h) => {
      const e = this.eOf[h];
      const key = this.torn[e] && this.h1[e] === h ? e * 2 + 1 : e * 2;
      const had = mids.get(key);
      if (had !== undefined) return had;
      const t = (h / 3) | 0, k = h - t * 3, g = t * 3 + (k + 1) % 3;
      const i = cornerOf(h), j = cornerOf(g);
      const A = get(P1, i), B = get(P1, j), na = get(N1, i), nb = get(N1, j);
      const da = (B[0] - A[0]) * na[0] + (B[1] - A[1]) * na[1] + (B[2] - A[2]) * na[2];
      const db = (A[0] - B[0]) * nb[0] + (A[1] - B[1]) * nb[1] + (A[2] - B[2]) * nb[2];
      const L = Math.hypot(B[0] - A[0], B[1] - A[1], B[2] - A[2]);
      const lim = L * 0.16;
      const q = [0, 1, 2].map((m) => (A[m] + B[m]) / 2);
      const off = [0, 1, 2].map((m) => -(da * na[m] + db * nb[m]) / 8);
      const ol = Math.hypot(...off), s = ol > lim ? lim / ol : 1;
      if (Math.abs(da) + Math.abs(db) < sag * 8) { mids.set(key, -1); return -1; }
      const m1 = unit([na[0] + nb[0], na[1] + nb[1], na[2] + nb[2]], na);
      const r = put([0, 1, 2].map((m) => (P0[i * 3 + m] + P0[j * 3 + m]) / 2), q.map((c, m) => c + off[m] * s),
        unit([0, 1, 2].map((m) => N0[i * 3 + m] + N0[j * 3 + m]), get(N0, i)), m1, (H[i] + H[j]) / 2, this.torn[e] ? 1 : 0);
      mids.set(key, r);
      return r;
    };
    const F = [], from = [];
    for (let t = 0; t < nt; t++) {
      const a = cornerOf(t * 3), b = cornerOf(t * 3 + 1), c = cornerOf(t * 3 + 2);
      const ab = mid(t * 3), bc = mid(t * 3 + 1), ca = mid(t * 3 + 2);
      const k = (ab >= 0) + (bc >= 0) + (ca >= 0);
      if (k === 3) F.push(a, ab, ca, ab, b, bc, ca, bc, c, ab, bc, ca);
      else if (!k) F.push(a, b, c);
      else if (k === 1) {
        if (ab >= 0) F.push(a, ab, c, ab, b, c); else if (bc >= 0) F.push(b, bc, a, bc, c, a); else F.push(c, ca, b, ca, a, b);
      } else if (ca < 0) F.push(ab, b, bc, a, ab, bc, a, bc, c);
      else if (ab < 0) F.push(bc, c, ca, b, bc, ca, b, ca, a);
      else F.push(ca, a, ab, c, ca, ab, c, ab, b);
      while (from.length < F.length / 3) from.push(t);
    }
    // The light: a corner's faces share a normal as far as they lie together,
    // and a fold sharper than that shows as an edge.
    const nf = F.length / 3, face = new Float64Array(nf * 3), ar = new Float64Array(nf);
    const around = Array.from({ length: H.length }, () => []);
    for (let f = 0; f < nf; f++) {
      const a = F[f * 3] * 3, b = F[f * 3 + 1] * 3, c = F[f * 3 + 2] * 3;
      const ux = P1[b] - P1[a], uy = P1[b + 1] - P1[a + 1], uz = P1[b + 2] - P1[a + 2];
      const vx = P1[c] - P1[a], vy = P1[c + 1] - P1[a + 1], vz = P1[c + 2] - P1[a + 2];
      const nx = uy * vz - uz * vy, ny = uz * vx - ux * vz, nz = ux * vy - uy * vx, l = Math.hypot(nx, ny, nz) || 1;
      face[f * 3] = nx / l; face[f * 3 + 1] = ny / l; face[f * 3 + 2] = nz / l; ar[f] = l;
      for (let k = 0; k < 3; k++) around[F[f * 3 + k]].push(f);
    }
    const S1 = new Float64Array(nf * 9);
    for (let f = 0; f < nf; f++) for (let k = 0; k < 3; k++) {
      let sx = 0, sy = 0, sz = 0;
      for (const g of around[F[f * 3 + k]]) {
        const d = face[f * 3] * face[g * 3] + face[f * 3 + 1] * face[g * 3 + 1] + face[f * 3 + 2] * face[g * 3 + 2];
        if (d < crease) continue;
        sx += face[g * 3] * ar[g]; sy += face[g * 3 + 1] * ar[g]; sz += face[g * 3 + 2] * ar[g];
      }
      const l = Math.hypot(sx, sy, sz) || 1;
      S1[f * 9 + k * 3] = sx / l; S1[f * 9 + k * 3 + 1] = sy / l; S1[f * 9 + k * 3 + 2] = sz / l;
    }
    return { p0: P0, p1: P1, n0: N0, n1: N1, s1: S1, hurt: H, edge: E, tris: F, from };
  }

  /** How open the fold on a side is: 1 flat. */
  span2(e) {
    if (this.h1[e] < 0 || this.torn[e]) return 1;
    const f = this.fn, a = ((this.h0[e] / 3) | 0) * 3, b = ((this.h1[e] / 3) | 0) * 3;
    return f[a] * f[b] + f[a + 1] * f[b + 1] + f[a + 2] * f[b + 2];
  }

  /** Whether every face of it is still fast to a corner the ship holds, by sides that are whole. */
  whole() {
    const J = new Joined(this.nt);
    for (let e = 0; e < this.ne; e++) if (this.h1[e] >= 0 && !this.torn[e]) J.join((this.h0[e] / 3) | 0, (this.h1[e] / 3) | 0);
    const fast = new Set();
    for (let c = 0; c < this.nt * 3; c++) if (this.held[this.rv[c]]) fast.add(J.find((c / 3) | 0));
    for (let t = 0; t < this.nt; t++) if (!fast.has(J.find(t))) return false;
    return true;
  }
}

/** The corner across from a side of a face. */
function opp(h) { const t = (h / 3) | 0; return t * 3 + (h - t * 3 + 2) % 3; }

function unit(a, or) { const l = Math.hypot(a[0], a[1], a[2]); return l > 1e-6 ? [a[0] / l, a[1] / l, a[2] / l] : or; }
