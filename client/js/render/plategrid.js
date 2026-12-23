// Her plating, filed so that a line or a point finds it at once.
//
// What a shell meets on its way in, what a bomb comes down on, what a loose
// piece of her lands on: each used to be asked of every triangle within a few
// metres along her, tens of thousands of them, and a hit asks some fifty times
// and every piece of wreckage in the air asks every frame. A salvo landing was
// a twentieth of a second of it. So each stretch of her (a bucket of the
// plating's own) is laid out in square cells seen from ahead or from above,
// each cell with the triangles that pass over it, and only the cells the line
// goes through are looked at. The answers are the same ones.
//
// A stretch is laid out the first time it is asked about, and again only once
// her plating has been changed.

/** The side of a cell, metres: this for plate as she was built, and down to LEAST where she is cut up fine. */
const CELL = 2;
const LEAST = 0.4;
/** What a corner may have moved without her buffers saying so, metres. */
const PAD = 0.05;

/**
 * How much of all this is kept, for every ship together, in triangles filed:
 * the stretches laid out longest ago go first, and are laid out again if they
 * are asked about. (Kept for good, a battle's worth came to ninety megabytes.)
 */
const MOST = 4e6;
const laid = [];
let filed = 0;
/** All of it let go: the battle those ships were in is over. */
export function letGoGrids() { laid.length = 0; filed = 0; }
/** One ship's let go: a list of what was laid out kept every ship in it, and all of hers, long after she had gone. */
export function forgetGrids(parts) {
  const hers = new Set(parts);
  let n = 0;
  for (const e of laid) {
    if (hers.has(e[0].part)) filed -= e[2].item.length;
    else laid[n++] = e;
  }
  laid.length = n;
}
function kept(grid, b, g) {
  laid.push([grid, b, g]);
  filed += g.item.length;
  while (filed > MOST && laid.length > 8) {
    const [was, at, old] = laid.shift();
    filed -= old.item.length;
    if (was.cells[at] === old) was.cells[at] = undefined;
  }
  return g;
}

export class PlateGrid {
  /** `up` is the axis laid against x: 1, seen from ahead; 2, from above. */
  constructor(part, up) {
    this.part = part;
    this.up = up;
    this.cells = [];
  }

  /** Whether her buffers are what they were when the cells were laid out. */
  fresh() {
    const pos = this.part.mesh.geometry.attributes.position, idx = this.part.idx;
    if (pos === this.pos && pos.version === this.pv && idx === this.idx && idx.version === this.iv && this.part.count === this.count) return;
    this.pos = pos; this.pv = pos.version; this.idx = idx; this.iv = idx.version; this.count = this.part.count;
    this.cells = [];
  }

  /**
   * Her plate changed by somebody who knows where: only these stretches are
   * laid out afresh when next asked about. (`fresh` before the change was
   * made, so anything else done to her is not lost sight of.)
   */
  changed(buckets) {
    const pos = this.part.mesh.geometry.attributes.position, idx = this.part.idx;
    this.pos = pos; this.pv = pos.version; this.idx = idx; this.iv = idx.version; this.count = this.part.count;
    for (const b of buckets) this.cells[b] = undefined;
  }

  /** One stretch of her, laid out; null where there is none of her. (`fresh` first.) */
  at(b) {
    const have = this.cells[b];
    if (have !== undefined) return have;
    const list = this.part.buckets[b];
    if (!list || !list.length) return (this.cells[b] = null);
    const pa = this.pos.array, ia = this.idx.array, up = this.up, n = list.length;
    const box = new Float32Array(n * 4);
    let x0 = Infinity, x1 = -Infinity, v0 = Infinity, v1 = -Infinity;
    for (let i = 0; i < n; i++) {
      const o = list[i] * 3, A = ia[o] * 3, B = ia[o + 1] * 3, C = ia[o + 2] * 3;
      const ax = pa[A], bx = pa[B], cx = pa[C], av = pa[A + up], bv = pa[B + up], cv = pa[C + up];
      const lx = (ax < bx ? (ax < cx ? ax : cx) : (bx < cx ? bx : cx)) - PAD, hx = (ax > bx ? (ax > cx ? ax : cx) : (bx > cx ? bx : cx)) + PAD;
      const lv = (av < bv ? (av < cv ? av : cv) : (bv < cv ? bv : cv)) - PAD, hv = (av > bv ? (av > cv ? av : cv) : (bv > cv ? bv : cv)) + PAD;
      box[i * 4] = lx; box[i * 4 + 1] = hx; box[i * 4 + 2] = lv; box[i * 4 + 3] = hv;
      if (lx < x0) x0 = lx; if (hx > x1) x1 = hx; if (lv < v0) v0 = lv; if (hv > v1) v1 = hv;
    }
    if (!(x1 >= x0) || !(v1 >= v0)) return (this.cells[b] = null);
    x0 -= 0.01; v0 -= 0.01;
    // About as many cells as there are triangles, so a place cut to powder by
    // a torpedo is as quick to ask about as the rest of her.
    const CELL_ = Math.min(CELL, Math.max(LEAST, Math.sqrt(((x1 - x0) * (v1 - v0) * 4) / n)));
    const nx = Math.floor((x1 - x0) / CELL_) + 1, nv = Math.floor((v1 - v0) / CELL_) + 1;
    const [start, item] = fileIn(list, box, n, x0, v0, nx, nv, CELL_);
    return (this.cells[b] = kept(this, b, { x0, v0, nx, nv, start, item, s: CELL_ }));
  }
}

/** Every triangle of a list (`box`, what each covers) filed in each cell it passes over: where each cell's begin, and them. */
function fileIn(list, box, n, x0, v0, nx, nv, s) {
  const start = new Int32Array(nx * nv + 1), at = new Int32Array(n * 4);
  for (let i = 0; i < n; i++) {
    const q = i * 4;
    const i0 = Math.max(0, Math.floor((box[q] - x0) / s)), i1 = Math.min(nx - 1, Math.floor((box[q + 1] - x0) / s));
    const j0 = Math.max(0, Math.floor((box[q + 2] - v0) / s)), j1 = Math.min(nv - 1, Math.floor((box[q + 3] - v0) / s));
    at[q] = i0; at[q + 1] = i1; at[q + 2] = j0; at[q + 3] = j1;
    for (let j = j0; j <= j1; j++) for (let k = i0, c = j * nx + i0 + 1; k <= i1; k++, c++) start[c]++;
  }
  for (let c = 0; c < nx * nv; c++) start[c + 1] += start[c];
  const item = new Int32Array(start[nx * nv]), fill = start.slice(0, nx * nv);
  for (let i = 0; i < n; i++) {
    const q = i * 4, t = list[i], i0 = at[q], i1 = at[q + 1], j1 = at[q + 3];
    for (let j = at[q + 2]; j <= j1; j++) for (let k = i0, c = j * nx + i0; k <= i1; k++, c++) item[fill[c]++] = t;
  }
  return [start, item];
}

/**
 * The cells of a stretch a line goes through, called for each with where its
 * triangles are filed: from (x, v) along (dx, dv) a metre, `far` metres.
 */
export function crossed(g, x, v, dx, dv, far, go) {
  // Clipped to what is laid out.
  let a = 0, b = far;
  const X1 = g.x0 + g.nx * g.s, V1 = g.v0 + g.nv * g.s;
  for (let k = 0; k < 2; k++) {
    const p = k ? v : x, d = k ? dv : dx, lo = k ? g.v0 : g.x0, hi = k ? V1 : X1;
    if (Math.abs(d) < 1e-12) { if (p < lo || p > hi) return; continue; }
    let s = (lo - p) / d, e = (hi - p) / d;
    if (s > e) { const q = s; s = e; e = q; }
    if (s > a) a = s;
    if (e < b) b = e;
    if (a > b + 1e-9) return;
  }
  const { nx, nv, start, s: s0 } = g;
  // Column by column across it: in each, the cells from where the line comes
  // in to where it goes out, a hair to spare either way.
  const EPS = 1e-4;
  const xa = x + dx * a, xb = x + dx * b;
  const i0 = Math.max(0, Math.floor((Math.min(xa, xb) - EPS - g.x0) / s0)), i1 = Math.min(nx - 1, Math.floor((Math.max(xa, xb) + EPS - g.x0) / s0));
  for (let i = i0; i <= i1; i++) {
    let s = a, e = b;
    if (Math.abs(dx) > 1e-9) {
      const p = (g.x0 + i * s0 - x) / dx, q = (g.x0 + (i + 1) * s0 - x) / dx;
      s = Math.max(a, Math.min(p, q)); e = Math.min(b, Math.max(p, q));
      if (s > e) { const m = s; s = e; e = m; }
    }
    const va = v + dv * s, vb = v + dv * e;
    const j0 = Math.max(0, Math.floor((Math.min(va, vb) - EPS - g.v0) / s0)), j1 = Math.min(nv - 1, Math.floor((Math.max(va, vb) + EPS - g.v0) / s0));
    for (let j = j0; j <= j1; j++) { const c = j * nx + i; if (start[c + 1] > start[c]) go(start[c], start[c + 1]); }
  }
}

/** The cell over a point, or -1. */
export function cellOver(g, x, v) {
  const i = Math.floor((x - g.x0) / g.s), j = Math.floor((v - g.v0) / g.s);
  return i < 0 || j < 0 || i >= g.nx || j >= g.nv ? -1 : j * g.nx + i;
}
