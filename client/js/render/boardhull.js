// The ship the damage board and the arsenal draw in glass: her own shape, all
// of it one light mesh.
//
// The boards used to build the whole ship again each time a panel was opened:
// her hull unpacked a second time, every plate of hers copied out into lists
// to find hits by, and all of it drawn twice over at full detail in some
// sixteen hundred calls. On the Iowa that was 450 MB of memory asked for in
// one frame and 4.7 million triangles in every frame after it, for a picture
// four hundred pixels wide; an iPad closed the page. Now her shape is read
// once off the ship already standing in the battle (behind the loading screen
// for the captain's own), welded in cubes smaller than a pixel of that picture,
// and kept: a few megabytes, two calls, and nothing to build when a panel is
// opened.
//
// Nothing here holds on to the ship it was read off.

import * as THREE from '../../../vendor/three.module.js';
import { SHIP_CLASSES } from '../../../shared/ships.js';
import { SECTIONS, freeboardOf } from '../../../shared/sim.js';
import { meshSection } from './interior.js';
import { buildShip, shipReady } from './ships.js';

// How finely her lines are measured for the water: stations along her, levels
// up her side. Enough that the sea in her narrows into her bow and follows her
// bilge; few enough that the whole grid is a few thousand samples taken once.
export const STATIONS = 64;
export const LEVELS = 12;
/** Levels between her waterline and her deck, for her bulkheads. */
const UPPER = 5;
/** Places along her at which her sheer is kept. */
const SHEER = 512;

/** What of her a corner belongs to: 0 for none, else one more than its place in SECTIONS. */
const SEC = new Map(SECTIONS.map((s, i) => [s.k, i + 1]));
const KINDS = SECTIONS.length + 1;

/** The cube her plating is welded in: a third of a pixel or so on the board at full length, metres. */
export const cubeOf = (len) => Math.max(0.08, len / 900);

/**
 * What of a ship is drawn, as [corners, index, matrix in her own frame,
 * section]. `stowed`: with her mountings as she carries them when she is not fighting.
 */
function partsOf(root, deck) {
  const out = [];
  const box = new THREE.Box3(), mid = new THREE.Vector3(), eul = new THREE.Euler(), q = new THREE.Quaternion();
  const walk = (o, M, top) => {
    if (!top && !o.visible) return;
    const u = o.userData;
    // Not her lamps' beams, nor the ring round her on the plot, nor what the
    // battle has hung on her since she was built.
    if (u.marker || u.lamp !== undefined) return;
    let L = M;
    if (!top) {
      if (u.stowed) {
        q.setFromEuler(eul.set(u.stowed[0], u.stowed[1], o.rotation.z, o.rotation.order));
        L = new THREE.Matrix4().compose(o.position, q, o.scale);
      } else if (o.matrixAutoUpdate) L = new THREE.Matrix4().compose(o.position, o.quaternion, o.scale);
      else L = o.matrix.clone();
      L.premultiply(M);
    }
    const P = o.isMesh && o.geometry?.attributes?.position;
    // Her insides are drawn as her bulkheads and her rooms instead.
    if (P && P.count && !(u.mergeKey && u.mergeKey.startsWith('in'))) {
      let k = meshSection(o);
      const plate = !!k;
      if (k) {
        // Her upperworks are welded into whichever length of hull they stand
        // over, because that is where they are; but a bridge tower is not part
        // of the compartment under it, and a captain reading the board wants
        // to see the upperworks light up when the upperworks are hit. So
        // anything standing clear above her main deck takes its colour from
        // the superstructure instead of from the deck it is bolted to.
        if (!o.geometry.boundingBox) o.geometry.computeBoundingBox();
        box.copy(o.geometry.boundingBox).getCenter(mid).applyMatrix4(L);
        if (mid.y > deck + 1.5) k = 'works';
      }
      const sec = k ? SEC.get(k) || 0 : 0;
      const I = o.geometry.index;
      const range = o.geometry.drawRange, all = I ? I.count : P.count;
      const n = Math.min(all, Number.isFinite(range.count) ? range.start + range.count : all);
      for (let i = 0; i < (o.isInstancedMesh ? o.count : 1); i++) {
        let m = L;
        if (o.isInstancedMesh) { o.getMatrixAt(i, m = new THREE.Matrix4()); m.premultiply(L); }
        out.push({ P, I, from: range.start, n, m: m.elements, sec, plate });
      }
    }
    for (const c of o.children) if (!top || !root.userData.asBuilt || c.userData.built) walk(c, L, false);
  };
  walk(root, new THREE.Matrix4(), true);
  return out;
}

/** Corner `i` of a part in the ship's own frame, into `v`. */
function corner(p, i, v) {
  const P = p.P, e = p.m;
  let x, y, z;
  if (P.isInterleavedBufferAttribute || P.normalized) { x = P.getX(i); y = P.getY(i); z = P.getZ(i); } else {
    const a = P.array, o = i * P.itemSize;
    x = a[o]; y = a[o + 1]; z = a[o + 2];
  }
  v[0] = e[0] * x + e[4] * y + e[8] * z + e[12];
  v[1] = e[1] * x + e[5] * y + e[9] * z + e[13];
  v[2] = e[2] * x + e[6] * y + e[10] * z + e[14];
}

/**
 * Her lines, off her plating.
 *
 * A grid: how far out her plating stands at every station along her and every
 * level up her, so the water inside her can be cut to the inside of the ship
 * instead of to a box. Off the same welded meshes the hull is drawn from, so it
 * is her shape and not a guess at it -- a hull with a fine bow and a transom
 * stern comes out with a fine bow and a transom stern.
 *
 * From her keel up to her waterline, and no further, because that is what the
 * water in her is measured against: a compartment the wire calls full holds
 * the volume the simulation gives it, and that is her underwater box (see
 * sectionVolume). Water standing to her waterline is a compartment pressed
 * full, which is the right thing for the board to draw.
 */
function* linesOf(parts) {
  let minZ = Infinity, maxZ = -Infinity, minY = Infinity, maxY = -Infinity, work = 0;
  const v = [0, 0, 0];
  for (const p of parts) {
    for (let i = 0; i < p.P.count; i++) {
      corner(p, i, v);
      if (v[2] < minZ) minZ = v[2];
      if (v[2] > maxZ) maxZ = v[2];
      if (v[1] < minY) minY = v[1];
      if (v[1] > maxY) maxY = v[1];
      if ((++work & 16383) === 0) yield;
    }
  }
  if (!parts.length) return { minZ: -1, maxZ: 1, keel: -1, wl: 0, top: 1, grid: null };
  const keel = minY;
  const wl = 0;
  const grid = new Float32Array(STATIONS * LEVELS);
  for (const p of parts) {
    for (let i = 0; i < p.P.count; i++) {
      if ((++work & 16383) === 0) yield;
      corner(p, i, v);
      if (v[1] > wl) continue;
      const s = Math.min(STATIONS - 1, Math.max(0, Math.floor((v[2] - minZ) / (maxZ - minZ) * STATIONS)));
      const l = Math.min(LEVELS - 1, Math.max(0, Math.floor((v[1] - keel) / Math.max(0.001, wl - keel) * LEVELS)));
      const a = Math.abs(v[0]);
      if (a > grid[s * LEVELS + l]) grid[s * LEVELS + l] = a;
    }
  }
  // A level with nothing in it -- a station where her plating happens to have
  // no vertex at that height -- takes the one below it, so the section is
  // continuous from the keel up rather than pinching to nothing in the middle.
  // Then downward as well, because the flat of her bottom is drawn with far
  // fewer vertices than her side and the lowest levels are the sparse ones.
  for (let s = 0; s < STATIONS; s++) {
    let last = 0;
    for (let l = 0; l < LEVELS; l++) {
      const at = s * LEVELS + l;
      if (grid[at] <= 0.01) grid[at] = last;
      else last = grid[at];
    }
    last = 0;
    for (let l = LEVELS - 1; l >= 0; l--) {
      const at = s * LEVELS + l;
      if (grid[at] <= 0.01) grid[at] = last * 0.6;
      else last = grid[at];
    }
  }
  return { minZ, maxZ, keel, wl, top: maxY, grid };
}

/** Her lines off a built ship, as she stands in the world: see linesOf. */
export function measureLines(hull) {
  const parts = [];
  hull.traverse((o) => {
    const P = o.isMesh && o.geometry?.attributes?.position;
    if (P && meshSection(o)) parts.push({ P, m: o.matrixWorld.elements });
  });
  return run(linesOf(parts));
}

/** How far out her plating stands at a station and a height. */
export function halfBeamAt(lines, z, y) {
  if (!lines.grid) return 1;
  const s = Math.min(STATIONS - 1, Math.max(0,
    Math.floor((z - lines.minZ) / (lines.maxZ - lines.minZ) * STATIONS)));
  const l = Math.min(LEVELS - 1, Math.max(0,
    Math.floor((y - lines.keel) / Math.max(0.001, lines.wl - lines.keel) * LEVELS)));
  return lines.grid[s * LEVELS + l];
}

/** How wide she is above her waterline, up to her deck: what `lines` leaves out, measured the same way. */
function* upperOf(parts, lines, deckAt, beam) {
  const levels = UPPER;
  const grid = new Float32Array(STATIONS * levels);
  const { minZ, maxZ, wl } = lines;
  const tops = Array.from({ length: STATIONS }, (_, s) => deckAt(minZ + ((s + 0.5) / STATIONS) * (maxZ - minZ)));
  const v = [0, 0, 0];
  let work = 0;
  for (const p of parts) {
    for (let i = 0; i < p.P.count; i++) {
      if ((++work & 16383) === 0) yield;
      corner(p, i, v);
      if (v[1] <= wl) continue;
      const s = Math.min(STATIONS - 1, Math.max(0, Math.floor((v[2] - minZ) / (maxZ - minZ) * STATIONS)));
      if (v[1] > tops[s] + 0.2) continue;
      const l = Math.min(levels - 1, Math.floor(((v[1] - wl) / Math.max(0.5, tops[s] - wl)) * levels));
      const a = Math.min(Math.abs(v[0]), beam * 0.62);
      if (a > grid[s * levels + l]) grid[s * levels + l] = a;
    }
  }
  for (let s = 0; s < STATIONS; s++) {
    let last = halfBeamAt(lines, minZ + ((s + 0.5) / STATIONS) * (maxZ - minZ), wl);
    for (let l = 0; l < levels; l++) {
      const at = s * levels + l;
      // A level with no corner of hers in it, or only a fitting's, stands on the one under it.
      if (grid[at] < last * 0.7) grid[at] = last;
      else last = grid[at];
    }
  }
  return { levels, grid };
}

const run = (it) => { let r = it.next(); while (!r.done) r = it.next(); return r.value; };
const grown = (a, n) => { const b = new a.constructor(n); b.set(a); return b; };

/** Everything of her welded in cubes `c` on a side into one list of triangles. */
function* weld(parts, c) {
  const v = [0, 0, 0];
  let x0 = Infinity, y0 = Infinity, z0 = Infinity, work = 0;
  for (const p of parts) {
    for (let i = 0; i < p.P.count; i++) {
      corner(p, i, v);
      if (v[0] < x0) x0 = v[0];
      if (v[1] < y0) y0 = v[1];
      if (v[2] < z0) z0 = v[2];
      if ((++work & 16383) === 0) yield;
    }
  }
  // Which cube each corner is in, in an open-addressed table, and which
  // one stands for all of a cube: the furthest out from her middle, up or down.
  // Their mean put a flat deck with beams close under it in waves.
  let cap = 1 << 17, mask = cap - 1, keys = new Float64Array(cap).fill(-1), vals = new Int32Array(cap);
  let cells = 0, spot = new Float64Array(1 << 18);
  const slot = (ix, iy, iz, key) => {
    let h = (Math.imul(ix, 73856093) ^ Math.imul(iy, 19349663) ^ Math.imul(iz, 83492791)) & mask;
    while (keys[h] !== -1 && keys[h] !== key) h = (h + 1) & mask;
    return h;
  };
  const S = 8192;   // more cubes than any ship is long, high or broad
  const cube = (x, y, z) => {
    const ix = Math.floor((x - x0) / c), iy = Math.floor((y - y0) / c), iz = Math.floor((z - z0) / c);
    const key = (ix * S + iy) * S + iz;
    let h = slot(ix, iy, iz, key);
    if (keys[h] === -1) {
      if (cells * 2 >= cap) {
        const was = keys, had = vals;
        cap *= 2; mask = cap - 1; keys = new Float64Array(cap).fill(-1); vals = new Int32Array(cap);
        for (let i = 0; i < was.length; i++) {
          if (was[i] === -1) continue;
          const k = was[i], kz = k % S, ky = ((k - kz) / S) % S, kx = Math.floor(k / (S * S));
          const at = slot(kx, ky, kz, k);
          keys[at] = k; vals[at] = had[i];
        }
        h = slot(ix, iy, iz, key);
      }
      if ((cells + 1) * 4 > spot.length) spot = grown(spot, spot.length * 2);
      keys[h] = key;
      spot[cells * 4 + 3] = -1;
      vals[h] = cells++;
    }
    const i = vals[h] * 4, out = Math.abs(x) + Math.abs(y);
    if (out > spot[i + 3]) { spot[i] = x; spot[i + 1] = y; spot[i + 2] = z; spot[i + 3] = out; }
    return vals[h];
  };
  // Each part's triangles as cubes, less those welded down to nothing and
  // those standing on another already (the two sides of a plate thinner than
  // a cube).
  let tri = new Int32Array(1 << 20), t = 0;
  let seenCap = 1 << 18, seen = new Int32Array(seenCap).fill(-1);
  const find = (a, b, d) => {
    let h = (Math.imul(a, 73856093) ^ Math.imul(b, 19349663) ^ Math.imul(d, 83492791)) & (seenCap - 1);
    for (;;) {
      const s = seen[h];
      if (s < 0) return h;
      let p = tri[s * 4], q = tri[s * 4 + 1], r = tri[s * 4 + 2], w;
      if (p > q) { w = p; p = q; q = w; }
      if (q > r) { w = q; q = r; r = w; }
      if (p > q) { w = p; p = q; q = w; }
      if (p === a && q === b && r === d) return -1;
      h = (h + 1) & (seenCap - 1);
    }
  };
  const sorted = (a, b, d) => {
    let w;
    if (a > b) { w = a; a = b; b = w; }
    if (b > d) { w = b; b = d; d = w; }
    if (a > b) { w = a; a = b; b = w; }
    return find(a, b, d);
  };
  for (const p of parts) {
    const of = new Int32Array(p.P.count);
    for (let i = 0; i < of.length; i++) {
      corner(p, i, v);
      of[i] = cube(v[0], v[1], v[2]);
      if ((++work & 8191) === 0) yield;
    }
    const I = p.I ? p.I.array : null;
    // (Which plates are hers, for finding hits by, beside the length they are in.)
    const tag = p.sec + (p.plate ? KINDS : 0);
    for (let f = p.from; f + 2 < p.n; f += 3) {
      if ((++work & 16383) === 0) yield;
      const a = of[I ? I[f] : f], b = of[I ? I[f + 1] : f + 1], d = of[I ? I[f + 2] : f + 2];
      if (a === b || b === d || a === d) continue;
      const h = sorted(a, b, d);
      if (h < 0) continue;
      if ((t + 1) * 4 > tri.length) tri = grown(tri, tri.length * 2);
      tri[t * 4] = a; tri[t * 4 + 1] = b; tri[t * 4 + 2] = d; tri[t * 4 + 3] = tag;
      seen[h] = t++;
      if (t * 2 > seenCap) {
        seenCap *= 2;
        seen = new Int32Array(seenCap).fill(-1);
        for (let i = 0; i < t; i++) seen[sorted(tri[i * 4], tri[i * 4 + 1], tri[i * 4 + 2])] = i;
      }
    }
  }
  yield;
  // One corner for each cube and each part of her in it, eight bytes: where
  // in her box it is, in sixteen bits each way (a few millimetres), and what
  // of her it belongs to.
  const lo = [Infinity, Infinity, Infinity], hi = [-Infinity, -Infinity, -Infinity];
  for (let i = 0; i < cells; i++) {
    for (let j = 0; j < 3; j++) {
      const a = spot[i * 4 + j];
      if (a < lo[j]) lo[j] = a;
      if (a > hi[j]) hi[j] = a;
    }
  }
  const size = lo.map((a, j) => Math.max(0.01, hi[j] - a));
  const at = new Int32Array(cells * KINDS).fill(-1);
  let n = 0;
  for (let f = 0; f < t; f++) {
    const sec = tri[f * 4 + 3] % KINDS;
    for (let j = 0; j < 3; j++) { const k = tri[f * 4 + j] * KINDS + sec; if (at[k] < 0) at[k] = n++; }
  }
  yield;
  const pos = new Uint16Array(n * 4);
  for (let k = 0; k < at.length; k++) {
    if (at[k] < 0) continue;
    const i = Math.floor(k / KINDS) * 4, o = at[k] * 4;
    for (let j = 0; j < 3; j++) pos[o + j] = Math.round(((spot[i + j] - lo[j]) / size[j]) * 65535);
    pos[o + 3] = k % KINDS;
  }
  yield;
  // Her plating first, filed by where it is along her, so what is near a hit is
  // found without going through every plate in the ship.
  const BIN = 4;
  const mid = (f) => ((spot[tri[f * 4] * 4 + 2] + spot[tri[f * 4 + 1] * 4 + 2] + spot[tri[f * 4 + 2] * 4 + 2]) / 3 - lo[2]) / BIN;
  const nb = Math.floor(size[2] / BIN) + 1;
  const starts = new Uint32Array(nb + 2);
  const bin = (f) => (tri[f * 4 + 3] >= KINDS ? Math.min(nb - 1, Math.floor(mid(f))) : nb);
  for (let f = 0; f < t; f++) starts[bin(f) + 1]++;
  for (let b = 0; b <= nb; b++) starts[b + 1] += starts[b];
  const put = starts.slice();
  const index = n < 65536 ? new Uint16Array(t * 3) : new Uint32Array(t * 3);
  for (let f = 0; f < t; f++) {
    const sec = tri[f * 4 + 3] % KINDS, o = put[bin(f)]++ * 3;
    for (let j = 0; j < 3; j++) index[o + j] = at[tri[f * 4 + j] * KINDS + sec];
  }
  return { pos, index, lo, size, bin: BIN, starts };
}

/**
 * The mesh itself, and how to ask it things: `at(i, out)` a corner in metres,
 * `plates(z0, z1)` the triangles of her plating between two stations.
 */
class Hologram {
  constructor(made, lines, upper, sheer) {
    Object.assign(this, made);
    this.lines = lines;
    this.upper = upper;
    this.sheer = sheer;
    this.tris = made.index.length / 3;
    const g = this.geometry = new THREE.BufferGeometry();
    g.setAttribute('aAt', new THREE.BufferAttribute(made.pos, 4));
    g.setIndex(new THREE.BufferAttribute(made.index, 1));
    this.at0 = new THREE.Vector3(...made.lo);
    this.span = new THREE.Vector3(...made.size).divideScalar(65535);
  }

  get bytes() { return this.pos.byteLength + this.index.byteLength; }

  /** Triangle `f`, nine numbers into `out` from `o`. */
  triangle(f, out, o = 0) {
    for (let j = 0; j < 3; j++) {
      const i = this.index[f * 3 + j] * 4;
      out[o + j * 3] = this.at0.x + this.pos[i] * this.span.x;
      out[o + j * 3 + 1] = this.at0.y + this.pos[i + 1] * this.span.y;
      out[o + j * 3 + 2] = this.at0.z + this.pos[i + 2] * this.span.z;
    }
  }

  /** [first, end) of her plating in the `k`th four metres of her. */
  binAt(z) { return Math.floor((z - this.at0.z) / this.bin); }

  range(b) { return b < 0 || b > this.starts.length - 3 ? null : [this.starts[b], this.starts[b + 1]]; }
}

/** The whole of the work, a little at a time. `root` is a built ship's group. */
function* making(root, cls) {
  const deck = freeboardOf(cls);
  const parts = partsOf(root, deck);
  const plates = parts.filter((p) => p.plate);
  // Her own sheer, kept as so many heights along her.
  const L = root.userData.lines;
  let sheer = null;
  if (L && L.sheer) sheer = Float32Array.from({ length: SHEER + 1 }, (_, i) => { const y = L.sheer((i / SHEER) * 2 - 1); return Number.isFinite(y) ? y : NaN; });
  yield;
  const lines = yield* linesOf(plates);
  const upper = yield* upperOf(plates, lines, (z) => deckAt(sheer, lines, deck, cls.hull.length, z), cls.hull.beam);
  const made = yield* weld(parts, cubeOf(cls.hull.length));
  return new Hologram(made, lines, upper, sheer);
}

/** How high her deck is at a station: her own sheer where her insides were built to it. */
export function deckAt(sheer, lines, deck, len, z) {
  const y = sheer ? sheer[Math.round((Math.max(-1, Math.min(1, z / (len / 2))) + 1) / 2 * SHEER)] : NaN;
  return Number.isFinite(y) ? Math.max(lines.wl + 0.5, Math.min(y, deck + 6)) : deck;
}

// Made once each and kept, the last few looked at. `job` is the one in hand.
const KEEP = 4;
const made = new Map();
let job = null;

/** Let them all go: another battle's ships. The one of `keep`'s class stays. */
export function forgetHolograms(keep = null) {
  job = null;
  for (const [id, h] of [...made]) if (id !== keep) { h.geometry.dispose(); made.delete(id); }
}

/** Is she made already? */
export const hologramReady = (classId) => made.has(classId);

/**
 * Her hologram, or null while it is being made: `ms` of the work is done each
 * time it is asked for (all of it, with none given). It is read off `view`,
 * the ship as she stands in the battle; only where there is none is she built
 * for it.
 */
export function hologram(classId, view = null, ms = Infinity) {
  const have = made.get(classId);
  if (have) { made.delete(classId); made.set(classId, have); return have; }
  if (!job || job.id !== classId) {
    const cls = SHIP_CLASSES[classId];
    const live = view && !view.standIn && view.cls?.id === classId ? view.group : null;
    if (!live && ms !== Infinity && !shipReady(classId)) return null;
    job = { id: classId, it: making(live || buildShip(classId).group, cls) };
  }
  const until = performance.now() + ms;
  let r;
  do r = job.it.next(); while (!r.done && performance.now() < until);
  if (!r.done) return null;
  job = null;
  made.set(classId, r.value);
  for (const [id, h] of made) { if (made.size <= KEEP) break; h.geometry.dispose(); made.delete(id); }
  return r.value;
}
