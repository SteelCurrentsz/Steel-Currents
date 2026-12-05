// Turn the owner's HMS Tiger models into what client/js/render/tigerHull.js
// ships: her hull and superstructure as one painted mesh, and her 13.5-inch
// turret and her QF 3-inch as the owner modelled them, cut so they train and
// elevate. In order:
//
//   * read her, already in her own frame (build/tiger-source.mjs): bow +Z,
//     waterline y = 0, metres, her rigging off her;
//   * cut the model's own four turrets off their barbettes, and their
//     barrels with them, and plate over what that leaves open: tiger.js
//     stands the owner's 13.5-inch twin there, on a barbette of its own;
//   * cut the model's two 3-inch off her after deck, for the same reason;
//   * take off the melted sponsons the model drew her 6-inch in, and their
//     barrels, and plate her side again smooth there, a surface fitted to
//     her plating all round the cut; and cut each casemate into it, a
//     square embrasure lined back into her, with a gun in it that trains;
//   * close what the decimation tore, paint her decks, split her normals at
//     every crease, give her single sheets their other face;
//   * read her surface off as a height map and her lines, which is what her
//     interior and her armour are fitted under;
//   * take her guns off the owner's models of them, each in the frame of its
//     mounting with what elevates on a cradle of its own;
//   * bucket the hull into length-wise slices and pack it all, base64'd, into
//     a source file tigerHull.js decodes synchronously.
//
//   node build/prepare-tiger-hull.mjs
//
// Reads assets/models/tiger-*.glb (made by build/tiger-source.mjs), writes
// client/js/render/tigerHull.data.js.
import { writeFileSync } from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import {
  readGlb, bbox, fixWinding, components, recomputeNormals, weld, stations, hardEdges, shadePlating, boxUvs,
  paletteToLinear, paint, heightmap, heightBytes, pack, packPieceCompact, faceNormal,
} from './sculpt.mjs';
import { subMesh, turnInward, thinFaces, creased, measureLines, wires } from './sculpt-parts.mjs';
import { middle, append, splitAlong, closeSmallHoles, twinSheets } from './kgv-mesh.mjs';
import { ShapeUtils, Vector2 } from '../vendor/three.module.js';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const ASSET = (name) => path.join(ROOT, 'assets/models', name);
const OUT_DATA = process.argv[2] || path.join(ROOT, 'client/js/render/tigerHull.data.js');

const REAL_LOA = 214.6;

// Her paints, as build/tiger-source.mjs numbers them.
const GREY = 0, DECK = 1, STEEL = 2, BOOT = 3, RED = 4;

const dump = async (file, mesh) => {
  const { writeGlb } = await import('./sculpt-source.mjs');
  const paintOf = new Float32Array(mesh.P.length / 3);
  for (let t = 0; t < mesh.T.length / 3; t++) for (let j = 0; j < 3; j++) paintOf[mesh.T[t * 3 + j]] = mesh.C[t];
  writeGlb(file, { P: mesh.P, N: mesh.N, T: mesh.T, paint: paintOf }, 'dump');
};

let m = (() => {
  const raw = readGlb(ASSET('tiger-ship.glb'));
  const mesh = { P: Array.from(raw.pos), N: Array.from(raw.nrm), T: Array.from(raw.idx), C: [] };
  for (let t = 0; t < mesh.T.length; t += 3) mesh.C.push(raw.paint ? Math.round(raw.paint[mesh.T[t]]) : GREY);
  return mesh;
})();
{
  const { lo, hi } = bbox(m);
  console.log('her bbox', lo.map((v) => v.toFixed(2)).join(' '), '..', hi.map((v) => v.toFixed(2)).join(' '));
}
// Her breadth. build/tiger-source.mjs took the model in to 0.8 of its
// breadth, which leaves her 29.5 m across her waterline; she was 27.6 m
// (90 ft 6 in). Taken in the rest of the way here, her normals with her.
export const BREADTH = 0.9356;
for (let i = 0; i < m.P.length; i += 3) {
  m.P[i] *= BREADTH;
  const nx = m.N[i] / BREADTH, l = Math.hypot(nx, m.N[i + 1], m.N[i + 2]) || 1;
  m.N[i] = nx / l; m.N[i + 1] /= l; m.N[i + 2] /= l;
}
console.log('winding fixed:', fixWinding(m), 'of', m.T.length / 3, 'triangles were backwards');

// ---- what is left of her rigging ----------------------------------------------------
// build/tiger-source.mjs took her rigging off her while she was fine; what
// the decimation left of it -- a stay's stub on a funnel, a broken shroud
// off her foremast -- is found again here, high over her decks where no rail
// runs, and taken off. And what hung only from her wires -- the spreaders of
// her wireless aerials, a block, a flag -- floats now, joined to nothing of
// her, and goes with them.
{
  const rig = wires(m, { r: 0.22, minLen: 1.6, girth: 1.0, air: 1.4, loose: true, near: 0.35, crowd: 3,
    only: (x, y) => y > 11.0 });
  // And the stays the decimation pressed flat to her funnels and her masts,
  // which no longer stand out over anything: every run of thin faces high
  // over her decks that is long and straight and leans -- a stay leans, where
  // a rail lies level and a ladder or a steam pipe stands upright.
  {
    const thin = thinFaces(m, 0.16);
    const nf = m.T.length / 3;
    const canonR = weld(m);
    const byEdge = new Map();
    const ek = (a, b) => (a < b ? `${a},${b}` : `${b},${a}`);
    for (let t = 0; t < nf; t++) {
      if (!thin[t] || middle(m, t)[1] < 11.0) continue;
      for (let j = 0; j < 3; j++) {
        const k = ek(canonR[m.T[t * 3 + j]], canonR[m.T[t * 3 + (j + 1) % 3]]);
        if (!byEdge.has(k)) byEdge.set(k, []);
        byEdge.get(k).push(t);
      }
    }
    const group = new Int32Array(nf).fill(-1);
    let g = 0, stays = 0, faces = 0;
    for (let t0 = 0; t0 < nf; t0++) {
      if (group[t0] >= 0 || !thin[t0] || middle(m, t0)[1] < 11.0) continue;
      const run = [t0];
      group[t0] = g;
      for (let q = 0; q < run.length; q++) {
        const t = run[q];
        for (let j = 0; j < 3; j++) {
          for (const u of byEdge.get(ek(canonR[m.T[t * 3 + j]], canonR[m.T[t * 3 + (j + 1) % 3]])) || []) {
            if (group[u] < 0) { group[u] = g; run.push(u); }
          }
        }
      }
      g++;
      // Its axis: the principal direction of its points.
      const pts = run.map((t) => middle(m, t));
      const c = [0, 1, 2].map((k) => pts.reduce((a, p) => a + p[k], 0) / pts.length);
      const C3 = [[0, 0, 0], [0, 0, 0], [0, 0, 0]];
      for (const p of pts) for (let i = 0; i < 3; i++) for (let j = 0; j < 3; j++) C3[i][j] += (p[i] - c[i]) * (p[j] - c[j]);
      let v = [0.3, 0.9, 0.3];
      for (let it = 0; it < 30; it++) {
        const w = [0, 1, 2].map((i) => C3[i][0] * v[0] + C3[i][1] * v[1] + C3[i][2] * v[2]);
        const l = Math.hypot(...w) || 1;
        v = w.map((x) => x / l);
      }
      let lo = Infinity, hi = -Infinity, off = 0;
      for (const p of pts) {
        const d = [0, 1, 2].map((k) => p[k] - c[k]);
        const u = d[0] * v[0] + d[1] * v[1] + d[2] * v[2];
        lo = Math.min(lo, u); hi = Math.max(hi, u);
        off += Math.hypot(d[0] - u * v[0], d[1] - u * v[1], d[2] - u * v[2]) ** 2;
      }
      off = Math.sqrt(off / pts.length);
      const lean = Math.asin(Math.min(1, Math.abs(v[1]))) * 180 / Math.PI;
      // High aloft, over her foretop's rails, a wire that hangs plumb or
      // runs level is a wire too, if it is fine and long.
      if ((hi - lo > 1.8 && off < 0.22 && lean > 12 && lean < 80) || (c[1] > 20 && hi - lo > 3 && off < 0.08)) {
        for (const t of run) rig[t] = 1;
        stays++; faces += run.length;
      }
    }
    console.log(`her rigging: ${stays} stays pressed to her funnels and masts, ${faces} faces`);
  }
  if (process.env.SHOW_RIG) { for (let t = 0; t < rig.length; t++) if (rig[t]) m.C[t] = DECK; }
  else {
    const n = rig.reduce((a, v) => a + v, 0);
    m = subMesh(m, (t) => !rig[t]);
    console.log(`her rigging: ${n} faces of wire left by the decimation taken off`);
  }
  // Every piece of her not joined to her hull, nor touching it within a
  // hand, nor touching a piece that does.
  const cs = components(m);
  const cell = 0.25;
  const hash = new Map();
  const comp = new Int32Array(m.P.length / 3).fill(-1);
  cs.forEach((c, ci) => { for (const t of c.tris) for (let j = 0; j < 3; j++) comp[m.T[t * 3 + j]] = ci; });
  const keyOf = (i, j, k) => `${i},${j},${k}`;
  for (let v = 0; v < comp.length; v++) {
    if (comp[v] < 0) continue;
    const k = keyOf(Math.floor(m.P[v * 3] / cell), Math.floor(m.P[v * 3 + 1] / cell), Math.floor(m.P[v * 3 + 2] / cell));
    if (!hash.has(k)) hash.set(k, new Set());
    hash.get(k).add(comp[v]);
  }
  const links = cs.map(() => new Set());
  for (const [k, here] of hash) {
    const [a, b, c] = k.split(',').map(Number);
    for (let dx = -1; dx <= 1; dx++) for (let dy = -1; dy <= 1; dy++) for (let dz = -1; dz <= 1; dz++) {
      const o = hash.get(keyOf(a + dx, b + dy, c + dz));
      if (o) for (const p of here) for (const q of o) if (p !== q) links[p].add(q);
    }
  }
  const held = new Uint8Array(cs.length);
  held[0] = 1;
  const queue = [0];
  while (queue.length) { const c = queue.pop(); for (const o of links[c]) if (!held[o]) { held[o] = 1; queue.push(o); } }
  const drop = new Uint8Array(m.T.length / 3);
  let n = 0, tris = 0;
  cs.forEach((c, ci) => { if (!held[ci]) { n++; tris += c.tris.length; for (const t of c.tris) drop[t] = 1; } });
  m = subMesh(m, (t) => !drop[t]);
  console.log(`her rigging: ${n} pieces hanging from nothing, ${tris} triangles, taken off`);
}

// ---- her paint, where the decimation smeared it ---------------------------------------
// A long triangle of her side that ran down to her bottom took her red with
// it on to her deck here and there. Nothing over her boot topping is red, and
// nothing a metre and a half over her waterline is boot topping.
{
  let n = 0;
  for (let t = 0; t < m.C.length; t++) {
    if (m.C[t] !== BOOT && m.C[t] !== RED) continue;
    const [, cy] = middle(m, t);
    if ((m.C[t] === RED && cy > 0.4) || (m.C[t] === BOOT && cy > 1.4)) { m.C[t] = GREY; n++; }
  }
  console.log(`her paint: ${n} triangles over her boot topping painted grey`);
}

/** A box, positive inside: what splitAlong drops. */
const inBox = (b) => (x, y, z) => Math.min(x - b.x0, b.x1 - x, y - b.y0, b.y1 - y, z - b.z0, b.z1 - z);
/** A cylinder about (cx, cz) from y0 to y1, positive inside. */
const inCyl = (c) => (x, y, z) => Math.min(c.r - Math.hypot(x - c.x, z - c.z), y - c.y0, c.y1 - y);
/** Cut away what is inside `g`, and take off whatever the cut leaves lying loose and small. */
function cutAway(g, label) {
  const before = m.T.length / 3;
  splitAlong(m, g, { drop: true });
  m = subMesh(m, () => true);
  console.log(`${label}: ${before - m.T.length / 3} triangles cut away`);
}

/**
 * Cut away a box -- the inside of every one of `planes`, each a linear
 * function positive inside -- so that its rim lies on its faces exactly:
 * every triangle near the box split along each face in turn, then what is
 * inside all of them taken off. (Split along their least at once, a
 * triangle across two faces would be cut between them, on neither.)
 * `bounds` is a box about it in x, y and z, to keep the splitting near it.
 */
function cutBox(planes, bounds, label) {
  const before = m.T.length / 3;
  const near = (a, b, c) => {
    const { P } = m;
    for (let k = 0; k < 3; k++) {
      const lo = Math.min(P[a * 3 + k], P[b * 3 + k], P[c * 3 + k]), hi = Math.max(P[a * 3 + k], P[b * 3 + k], P[c * 3 + k]);
      if (hi < bounds[0][k] - 0.01 || lo > bounds[1][k] + 0.01) return false;
    }
    return true;
  };
  for (const g of planes) {
    const { P, N, T, C } = m;
    const gv = new Float64Array(P.length / 3);
    for (let i = 0; i < gv.length; i++) gv[i] = g(P[i * 3], P[i * 3 + 1], P[i * 3 + 2]);
    const made = new Map();
    const at = (a, b) => {
      const k = a < b ? `${a},${b}` : `${b},${a}`;
      let i = made.get(k);
      if (i !== undefined) return i;
      const f = gv[a] / (gv[a] - gv[b]);
      i = P.length / 3;
      for (let j = 0; j < 3; j++) P.push(P[a * 3 + j] + (P[b * 3 + j] - P[a * 3 + j]) * f);
      const n = [0, 1, 2].map((j) => N[a * 3 + j] + (N[b * 3 + j] - N[a * 3 + j]) * f);
      const l = Math.hypot(...n) || 1;
      N.push(n[0] / l, n[1] / l, n[2] / l);
      made.set(k, i);
      return i;
    };
    const T2 = [], C2 = [];
    for (let t = 0; t < T.length / 3; t++) {
      const v = [T[t * 3], T[t * 3 + 1], T[t * 3 + 2]];
      const sd = v.map((i) => gv[i] > 0);
      if ((sd[0] === sd[1] && sd[1] === sd[2]) || !near(...v)) { T2.push(...v); C2.push(C[t]); continue; }
      const j = sd[0] !== sd[1] && sd[0] !== sd[2] ? 0 : sd[1] !== sd[0] && sd[1] !== sd[2] ? 1 : 2;
      const v0 = v[j], v1 = v[(j + 1) % 3], v2 = v[(j + 2) % 3];
      const p = at(v0, v1), q = at(v0, v2);
      T2.push(v0, p, q, p, v1, v2, p, v2, q);
      C2.push(C[t], C[t], C[t]);
    }
    m.T = T2; m.C = C2;
  }
  const inside = (x, y, z) => planes.every((g) => g(x, y, z) > 0);
  m = subMesh(m, (t) => !inside(...middle(m, t)));
  console.log(`${label}: ${before - m.T.length / 3} triangles cut away`);
}

/**
 * Cap what a cut across the plane `axis` = `at` left open: every loop of rim
 * edges lying on that plane is filled, as the polygon it is (ear-clipped),
 * facing `face` (-1 or +1) along the axis, in `paintOf`. Only loops inside
 * `within(x, y, z)` (of their middle).
 */
function capAt(axis, at, face, paintOf, within = () => true, tol = 0.004) {
  const { P, N, T, C } = m;
  const canon = weld(m);
  const nTri = T.length / 3;
  const [ua, va] = axis === 1 ? [0, 2] : axis === 0 ? [2, 1] : [0, 1];
  const on = (v) => Math.abs(P[v * 3 + axis] - at) < tol;
  const key = (a, b) => `${a},${b}`;
  const half = new Set();
  for (let t = 0; t < nTri; t++) for (let e = 0; e < 3; e++) half.add(key(canon[T[t * 3 + e]], canon[T[t * 3 + (e + 1) % 3]]));
  const next = new Map();
  for (let t = 0; t < nTri; t++) {
    for (let e = 0; e < 3; e++) {
      const a = canon[T[t * 3 + e]], b = canon[T[t * 3 + (e + 1) % 3]];
      if (a === b || half.has(key(b, a)) || !on(a) || !on(b)) continue;
      if (!next.has(a)) next.set(a, []);
      next.get(a).push(b);
    }
  }
  const used = new Set();
  let n = 0, tris = 0;
  for (const start of next.keys()) {
    if (used.has(start)) continue;
    const loop = [start];
    used.add(start);
    let v = start, closed = false;
    for (let guard = 0; guard < 20000; guard++) {
      const outs = (next.get(v) || []).filter((w) => w === start || !used.has(w));
      if (!outs.length) break;
      const w = outs.includes(start) && loop.length > 2 ? start : outs[0];
      if (w === start) { closed = true; break; }
      loop.push(w); used.add(w); v = w;
    }
    if (!closed || loop.length < 3) continue;
    const mid = [0, 1, 2].map((k) => loop.reduce((s, u) => s + P[u * 3 + k], 0) / loop.length);
    if (!within(...mid)) continue;
    const pts = loop.map((u) => new Vector2(P[u * 3 + ua], P[u * 3 + va]));
    let area = 0;
    for (let i = 0; i < pts.length; i++) { const p = pts[i], q = pts[(i + 1) % pts.length]; area += p.x * q.y - q.x * p.y; }
    if (Math.abs(area) / 2 < 1e-4) continue;
    const faces = ShapeUtils.triangulateShape(pts, []);
    const base = P.length / 3;
    const nrm = [0, 0, 0]; nrm[axis] = face;
    for (const u of loop) { const p = [P[u * 3], P[u * 3 + 1], P[u * 3 + 2]]; p[axis] = at; P.push(...p); N.push(...nrm); }
    for (const [a, b, c] of faces) {
      const tri = [base + a, base + b, base + c];
      const [nx, ny, nz] = faceNormal({ P }, ...tri);
      const d = [nx, ny, nz][axis];
      if (d * face > 0) T.push(...tri); else T.push(tri[0], tri[2], tri[1]);
      C.push(paintOf);
      tris++;
    }
    n++;
  }
  return { n, tris };
}

/**
 * The lowest face of her that looks up, at (x, z), between heights lo and hi:
 * her deck there, under whatever stands on it.
 */
function deckUnder(x, z, lo, hi) {
  const { P, T } = m;
  let best = Infinity;
  for (let t = 0; t < T.length; t += 3) {
    const a = T[t] * 3, b = T[t + 1] * 3, c = T[t + 2] * 3;
    if (Math.min(P[a], P[b], P[c]) > x || Math.max(P[a], P[b], P[c]) < x) continue;
    if (Math.min(P[a + 2], P[b + 2], P[c + 2]) > z || Math.max(P[a + 2], P[b + 2], P[c + 2]) < z) continue;
    const [nx, ny, nz] = faceNormal(m, T[t], T[t + 1], T[t + 2]);
    if (ny < 0.8 * Math.hypot(nx, ny, nz)) continue;
    const d = (P[b + 2] - P[c + 2]) * (P[a] - P[c]) + (P[c] - P[b]) * (P[a + 2] - P[c + 2]);
    if (Math.abs(d) < 1e-12) continue;
    const l1 = ((P[b + 2] - P[c + 2]) * (x - P[c]) + (P[c] - P[b]) * (z - P[c + 2])) / d;
    const l2 = ((P[c + 2] - P[a + 2]) * (x - P[c]) + (P[a] - P[c]) * (z - P[c + 2])) / d;
    const l3 = 1 - l1 - l2;
    if (l1 < -1e-6 || l2 < -1e-6 || l3 < -1e-6) continue;
    const y = l1 * P[a + 1] + l2 * P[b + 1] + l3 * P[c + 1];
    if (y > lo && y < hi && y < best) best = y;
  }
  return best;
}
/**
 * Her deck round a footprint (`x0..x1` by `z0..z1`), as a plane fitted
 * through it a little outside the footprint all round: y = a + b x + c z.
 * Her deck is cambered and has her sheer, so a mounting cut off level would
 * leave a skirt of it standing at one end and go through her deck at the
 * other.
 */
function deckPlane({ x0, x1, z0, z1 }, lo, hi, out = 0.6) {
  const pts = [];
  const N = 24;
  for (let k = 0; k < N; k++) {
    const u = k / N;
    for (const [x, z] of [[x0 - out, z0 + (z1 - z0) * u], [x1 + out, z0 + (z1 - z0) * u],
      [x0 + (x1 - x0) * u, z0 - out], [x0 + (x1 - x0) * u, z1 + out]]) {
      const y = deckUnder(x, z, lo, hi);
      if (Number.isFinite(y)) pts.push([x, y, z]);
    }
  }
  // Least squares, and again without what stands well off the first fit.
  const fit = (q) => {
    const A = [[0, 0, 0], [0, 0, 0], [0, 0, 0]], R = [0, 0, 0];
    for (const [x, y, z] of q) {
      const r = [1, x, z];
      for (let i = 0; i < 3; i++) { R[i] += r[i] * y; for (let j = 0; j < 3; j++) A[i][j] += r[i] * r[j]; }
    }
    const det = (M) => M[0][0] * (M[1][1] * M[2][2] - M[1][2] * M[2][1]) - M[0][1] * (M[1][0] * M[2][2] - M[1][2] * M[2][0])
      + M[0][2] * (M[1][0] * M[2][1] - M[1][1] * M[2][0]);
    const D = det(A);
    return [0, 1, 2].map((k) => det(A.map((row, i) => row.map((v, j) => (j === k ? R[i] : v)))) / D);
  };
  let c = fit(pts);
  const at = (x, z) => c[0] + c[1] * x + c[2] * z;
  const kept = pts.filter(([x, y, z]) => Math.abs(y - at(x, z)) < 0.12);
  if (kept.length > 12) c = fit(kept);
  return { at: (x, z) => c[0] + c[1] * x + c[2] * z, n: pts.length, kept: kept.length };
}
/**
 * Plate over every hole in her whose rim lies `within(x, y, z)` (each point
 * of it): each closed loop of open edges there, ear-clipped in plan, facing
 * up, in `paintOf`, at the heights its rim has. For a cut along a deck.
 */
function capOn(within, paintOf) {
  const { P, N, T, C } = m;
  const canon = weld(m);
  const nTri = T.length / 3;
  const inside = (v) => within(P[v * 3], P[v * 3 + 1], P[v * 3 + 2]);
  const key = (a, b) => `${a},${b}`;
  const half = new Set();
  for (let t = 0; t < nTri; t++) for (let e = 0; e < 3; e++) half.add(key(canon[T[t * 3 + e]], canon[T[t * 3 + (e + 1) % 3]]));
  const next = new Map();
  for (let t = 0; t < nTri; t++) {
    for (let e = 0; e < 3; e++) {
      const a = canon[T[t * 3 + e]], b = canon[T[t * 3 + (e + 1) % 3]];
      if (a === b || half.has(key(b, a)) || !inside(a) || !inside(b)) continue;
      if (!next.has(a)) next.set(a, []);
      next.get(a).push(b);
    }
  }
  const used = new Set();
  let n = 0, tris = 0, open = 0;
  for (const start of next.keys()) {
    if (used.has(start)) continue;
    const loop = [start];
    used.add(start);
    let v = start, closed = false;
    for (let guard = 0; guard < 20000; guard++) {
      const outs = (next.get(v) || []).filter((w) => w === start || !used.has(w));
      if (!outs.length) break;
      const w = outs.includes(start) && loop.length > 2 ? start : outs[0];
      if (w === start) { closed = true; break; }
      loop.push(w); used.add(w); v = w;
    }
    if (!closed || loop.length < 3) { open++; continue; }
    // The rim runs round the hole the way its faces do, which is clockwise
    // looking down on a hole in a deck; reversed, it is the polygon to fill.
    loop.reverse();
    const pts = loop.map((u) => new Vector2(P[u * 3], P[u * 3 + 2]));
    const faces = ShapeUtils.triangulateShape(pts, []);
    const base = P.length / 3;
    for (const u of loop) { P.push(P[u * 3], P[u * 3 + 1], P[u * 3 + 2]); N.push(0, 1, 0); }
    for (const [a, b, c] of faces) {
      const tri = [base + a, base + b, base + c];
      const [, ny] = faceNormal({ P }, ...tri);
      if (ny > 0) T.push(...tri); else T.push(tri[0], tri[2], tri[1]);
      C.push(paintOf);
      tris++;
    }
    if (faces.length) n++; else open++;
  }
  return { n, tris, open };
}

// ---- her stern gear -----------------------------------------------------------------
// The model's screws, shafts and brackets came out of its decimation crumpled
// and fused into her bottom: blades folded into one another, a shaft bent
// back on itself. They are cut off her, along her bottom as it runs either
// side of them, and the cut plated over; tiger.js gives her four screws that
// turn, on shafts and A-brackets of their own. Her balanced rudder, which
// came through whole, and her keel are left as the model has them.
//
// Her bottom there: the lowest of her at every point, closed -- the highest
// of that within a hand's span either way, then the lowest of that -- which
// lifts it off anything hanging under her narrower than the span: a shaft, a
// bracket's leg, a screw's disc.
const STERN = { z0: -92.0, z1: -52.0, x0: 0.6, x1: 7.5, step: 0.25, wx: 0.9, wz: 1.75 };
let bottomAt = null;
{
  const { P, T } = m;
  const S = STERN, nx = Math.round((2 * S.x1) / S.step) + 1, nz = Math.round((S.z1 - S.z0) / S.step) + 1;
  const low = new Float32Array(nx * nz).fill(NaN);
  for (let t = 0; t < T.length; t += 3) {
    const a = T[t] * 3, b = T[t + 1] * 3, c = T[t + 2] * 3;
    if (Math.max(P[a + 1], P[b + 1], P[c + 1]) > 1.0) continue;
    const fn = faceNormal(m, T[t], T[t + 1], T[t + 2]);
    if (fn[1] > -0.05 * Math.hypot(...fn)) continue;
    const xs = [P[a], P[b], P[c]], zs = [P[a + 2], P[b + 2], P[c + 2]];
    const d = (zs[1] - zs[2]) * (xs[0] - xs[2]) + (xs[2] - xs[1]) * (zs[0] - zs[2]);
    if (Math.abs(d) < 1e-12) continue;
    const i0 = Math.max(0, Math.ceil((Math.min(...xs) + S.x1) / S.step)), i1 = Math.min(nx - 1, Math.floor((Math.max(...xs) + S.x1) / S.step));
    const k0 = Math.max(0, Math.ceil((Math.min(...zs) - S.z0) / S.step)), k1 = Math.min(nz - 1, Math.floor((Math.max(...zs) - S.z0) / S.step));
    for (let i = i0; i <= i1; i++) for (let k = k0; k <= k1; k++) {
      const x = -S.x1 + i * S.step, z = S.z0 + k * S.step;
      const l1 = ((zs[1] - zs[2]) * (x - xs[2]) + (xs[2] - xs[1]) * (z - zs[2])) / d;
      const l2 = ((zs[2] - zs[0]) * (x - xs[2]) + (xs[0] - xs[2]) * (z - zs[2])) / d;
      const l3 = 1 - l1 - l2;
      if (l1 < -1e-6 || l2 < -1e-6 || l3 < -1e-6) continue;
      const y = l1 * P[a + 1] + l2 * P[b + 1] + l3 * P[c + 1];
      const q = k * nx + i;
      if (!(y <= low[q])) low[q] = y;
    }
  }
  const raw = new Float32Array(nx * nz);
  // Closed, over half a metre either way, which lifts it off the slivers
  // of a bracket's leg left where her plating over it was torn.
  {
    const R = Math.round(0.5 / S.step);
    const filt = (src, pick) => {
      const out = new Float32Array(nx * nz).fill(NaN);
      for (let k = 0; k < nz; k++) for (let i = 0; i < nx; i++) {
        let v = NaN;
        for (let di = -R; di <= R; di++) for (let dk = -R; dk <= R; dk++) {
          const ii = i + di, kk = k + dk;
          if (ii < 0 || ii >= nx || kk < 0 || kk >= nz) continue;
          const q = src[kk * nx + ii];
          if (!Number.isNaN(q) && (Number.isNaN(v) || pick(q, v))) v = q;
        }
        out[k * nx + i] = v;
      }
      return out;
    };
    raw.set(low);
    low.set(filt(filt(low, (q, v) => q > v), (q, v) => q < v));
  }
  // Along her keel, where what the model hung there -- a skeg drawn as a
  // loop of tube -- comes down to her keel's depth, her bottom is taken
  // straight across from either side of it, a little under.
  const KEEL = 0.6;
  const keelAt = (z) => {
    const k = Math.max(0, Math.min(nz - 1, Math.round((z - S.z0) / S.step)));
    const a = raw[k * nx + Math.round((S.x1 - KEEL) / S.step)], b = raw[k * nx + Math.round((S.x1 + KEEL) / S.step)];
    return Math.min(a, b) - 0.02;
  };
  bottomAt = (x, z) => {
    if (Math.abs(x) < KEEL) return keelAt(z);
    const fi = (x + S.x1) / S.step, fk = (z - S.z0) / S.step;
    const i = Math.floor(fi), k = Math.floor(fk);
    if (i < 0 || i >= nx - 1 || k < 0 || k >= nz - 1) return NaN;
    const u = fi - i, w = fk - k, q = (ii, kk) => low[kk * nx + ii];
    return (q(i, k) * (1 - u) + q(i + 1, k) * u) * (1 - w) + (q(i, k + 1) * (1 - u) + q(i + 1, k + 1) * u) * w;
  };
  if (process.env.STERNDBG) {
    for (const z of [-90, -86, -80, -70, -60, -55]) {
      console.log(z, [0.5, 1, 2, 3, 4, 5, 6, 7].map((x) => {
        const i = Math.round((x + S.x1) / S.step), k = Math.round((z - S.z0) / S.step);
        return `${x}:${bottomAt(x, z).toFixed(2)}/${low[k * nx + i].toFixed(2)}`;
      }).join(' '));
    }
  }
  // Cut along it, a few centimetres under, either side of her keel and
  // forward of her rudder.
  const LIP = 0.04;
  const zone = (x, z) => Math.abs(x) > S.x0 && Math.abs(x) < S.x1 - 1 && z > S.z0 + 0.5 && z < S.z1 - 1
    && !(Math.abs(x) < 0.6 && z < -91.1);
  const g = (x, y, z) => {
    if (!zone(x, z)) return -1;
    const b = bottomAt(x, z);
    return Number.isNaN(b) ? -1 : b - LIP - y;
  };
  cutAway(g, 'her stern gear');
  const cap = capOn((x, y, z) => zone(x, z) && Math.abs(y - (bottomAt(x, z) - LIP)) < 0.06, RED);
  console.log(`her stern gear: ${cap.n} cuts plated over, ${cap.tris} triangles, ${cap.open} open`);
  // What the cut left hanging by nothing: a blade's tip beside her keel.
  {
    const drop = new Set();
    for (const c of components(m)) {
      if (c.tris.length > 600 || c.hi[1] > -2 || c.lo[2] < S.z0 - 2 || c.hi[2] > S.z1) continue;
      for (const t of c.tris) drop.add(t);
    }
    m = subMesh(m, (t) => !drop.has(t));
    console.log(`her stern gear: ${drop.size} triangles left loose taken off`);
  }
  // What the cut leaves open in her bottom -- where a shaft or a bracket's
  // leg went into her -- is plated over.
  const aft = (t) => { const [, cy, cz] = middle(m, t); return cz < S.z1 + 2 && cz > S.z0 - 8 && cy < -1; };
  const sternPart = subMesh(m, aft), rest = subMesh(m, (t) => !aft(t));
  const shut = closeSmallHoles(sternPart, 70);
  for (let t = sternPart.C.length - shut.tris; t < sternPart.C.length; t++) sternPart.C[t] = RED;
  append(rest, sternPart);
  m = rest;
  console.log(`her stern gear: ${shut.n} openings in her bottom plated over`);
}
if (process.env.DUMP && process.env.STAGE === 'stern') { await dump(process.env.DUMP, m); process.exit(0); }

// ---- her turrets ----------------------------------------------------------------------
// A and B forward, B superfiring over A from the deck over her forward
// superstructure; Q amidships abaft her third funnel and X aft, both facing
// astern. Each as the model has it: its gunhouse's extent along her, its
// face (the end its barrels leave from), the deck it stands on, and where
// its barrels run to. The model's gunhouse is cut off a hair over her deck
// round it, its barrels with it, and the hole plated over along the cut.
//
// The 13.5-inch is put on its pivot MAIN_FACE metres behind its face, the
// model's gunhouse face where hers is, and seated on her deck there.
// The model's gunhouses are ten metres long and seven across; the owner's
// 13.5-inch is drawn to them.
export const MAIN_SCALE = 10.5;
const MAIN_FACE = (0.185 + 0.17) * MAIN_SCALE;
export const TURRETS = [
  { name: 'A', face: 62.3, z0: 50.6, z1: 62.7, deck: [5.6, 6.9], lift: 0.6, rest: 0, barrel: { z1: 74.5 } },
  { name: 'B', face: 48.0, z0: 37.4, z1: 48.8, deck: [7.9, 9.0], lift: 1.3, rest: 0, barrel: { z1: 59.5 } },
  { name: 'Q', face: -29.0, z0: -29.6, z1: -18.2, deck: [5.6, 6.9], lift: 1.0, rest: Math.PI, barrel: { z0: -40.0 } },
  { name: 'X', face: -70.7, z0: -71.2, z1: -60.0, deck: [3.4, 4.6], lift: 1.2, rest: Math.PI, barrel: { z0: -81.5 } },
].map((t) => ({ ...t, x: 0, z: +(t.face + (t.rest ? MAIN_FACE : -MAIN_FACE)).toFixed(2) }));
for (const t of TURRETS) {
  const foot = { x0: -4.6, x1: 4.6, z0: t.z0, z1: t.z1 };
  const plane = deckPlane(foot, ...t.deck);
  const lift = 0.04;
  const g = (x, y, z) => Math.min(x - foot.x0, foot.x1 - x, z - foot.z0, foot.z1 - z, y - plane.at(x, z) - lift, plane.at(x, z) + 6.5 - y);
  cutAway(g, `turret ${t.name}`);
  // Its barrels: from its face to past its muzzles, from a hand over her
  // deck up, as wide as the gunhouse.
  const b = t.barrel;
  cutAway((x, y, z) => Math.min(x + 2.6, 2.6 - x, z - (b.z0 ?? t.z0 + 0.5), (b.z1 ?? t.z1 - 0.5) - z,
    y - plane.at(x, z) - 0.7, plane.at(x, z) + 6.5 - y), `turret ${t.name}'s barrels`);
  const cap = capOn((x, y, z) => z > t.z0 - 0.8 && z < t.z1 + 0.8 && Math.abs(x) < 5.6
    && Math.abs(y - plane.at(x, z)) < 1.2, STEEL);
  // The model has no deck under its turrets: each stood in a round hole
  // down into her, ragged at its rim and open to her keel. Plate it with a
  // steel disc a hair under her deck, wide enough to run in under the rim
  // all round; her barbette (tiger.js) stands on it.
  {
    const { P, N, T, C } = m;
    const R = 4.7, SEG = 64, base = P.length / 3;
    P.push(t.x, plane.at(t.x, t.z) - 0.06, t.z); N.push(0, 1, 0);
    for (let i = 0; i < SEG; i++) {
      const a = (i / SEG) * 2 * Math.PI, x = t.x + R * Math.sin(a), z = t.z + R * Math.cos(a);
      P.push(x, plane.at(x, z) - 0.06, z); N.push(0, 1, 0);
    }
    for (let i = 0; i < SEG; i++) {
      const tri = [base, base + 1 + i, base + 1 + (i + 1) % SEG];
      const [, ny] = faceNormal({ P }, ...tri);
      if (ny > 0) T.push(...tri); else T.push(tri[0], tri[2], tri[1]);
      C.push(STEEL);
    }
    console.log(`turret ${t.name}: its hole plated with a disc of ${R} m radius`);
  }
  // What the cut left of the deck's fittings about it, small and loose.
  {
    const drop = new Set();
    for (const c of components(m)) {
      if (c.tris.length > 120 || c.hi[0] - c.lo[0] > 8 || c.lo[1] < plane.at(0, t.z) - 0.5 || c.hi[1] > plane.at(0, t.z) + 4
        || c.lo[2] < t.z0 - 3 || c.hi[2] > t.z1 + 1 || c.lo[0] < -6 || c.hi[0] > 6) continue;
      for (const tr of c.tris) drop.add(tr);
    }
    m = subMesh(m, (tr) => !drop.has(tr));
    console.log(`turret ${t.name}: ${drop.size} triangles left loose about it taken off`);
  }
  t.seat = +(plane.at(0, t.z) + lift).toFixed(3);
  t.deckY = t.seat;
  console.log(`turret ${t.name}: pivot at ${t.z}, seat ${t.seat} (deck read at ${plane.kept}/${plane.n}); `
    + `${cap.n} cuts plated over, ${cap.tris} triangles, ${cap.open} open`);
}

// ---- the model's 3-inch ------------------------------------------------------------------
// A pair on her upper deck aft, either side at her deck edge abreast her
// mainmast: cut off down to a hair over the deck, barrel and all.
// tiger.js stands the owner's QF 3-inch there.
export const AA_SEATS = [{ name: '3-inch', x: 8.4, z: -43.8 }];
for (const s of AA_SEATS) {
  for (const sg of [-1, 1]) {
    // Its pedestal down to the deck; its barrel, which reaches out over
    // her rail, from over the rail's top.
    const R = 1.3, REACH = 2.7;
    const foot = { x0: sg * s.x - R, x1: sg * s.x + R, z0: s.z - R, z1: s.z + R };
    const plane = deckPlane(foot, 5.8, 6.6, 0.4);
    const lift = 0.04;
    const g = (x, y, z) => {
      const r = Math.hypot(x - sg * s.x, z - s.z);
      return Math.min(REACH - r, y - plane.at(x, z) - (r < R ? lift : 1.15), plane.at(x, z) + 3.5 - y);
    };
    cutAway(g, `3-inch ${sg > 0 ? 'port' : 'stbd'}`);
    const cap = capOn((x, y, z) => Math.hypot(x - sg * s.x, z - s.z) < R + 0.5 && Math.abs(y - plane.at(x, z)) < 1.2, DECK);
    s[sg > 0 ? 'yPort' : 'yStbd'] = +(plane.at(sg * s.x, s.z) + lift).toFixed(3);
    console.log(`3-inch ${sg > 0 ? 'port' : 'stbd'}: deck at ${s[sg > 0 ? 'yPort' : 'yStbd']}, ${cap.n} plated, ${cap.open} open`);
  }
}

// ---- her funnels ------------------------------------------------------------------------
// The decimation pressed the stubs of her funnel guys into her funnels' plating
// as fins and slivers, and opened holes in them where the guys were made fast.
// Each funnel is cut off her a little over its foot, where it stands clean
// and straight out of its casing, and drawn again to the model's own shape:
// the oval it is at every height, fitted to its plating where that is
// whole, widening a little as it rises. A collar rings it where the new
// meets the old, a band thickens its rim, and it is open at its top, dark
// within, down to its uptakes.
const FUNNEL_CUT = 14.0;
const FUNNELS = [];
{
  const guesses = [{ z: 16.2, a: 2.27, b: 2.95 }, { z: 2.2, a: 2.27, b: 2.95 }, { z: -11.1, a: 2.15, b: 2.95 }];
  const solve4 = (M, v) => {
    const A = M.map((row, i) => [...row, v[i]]);
    for (let i = 0; i < 4; i++) {
      let p = i;
      for (let k = i + 1; k < 4; k++) if (Math.abs(A[k][i]) > Math.abs(A[p][i])) p = k;
      [A[i], A[p]] = [A[p], A[i]];
      for (let k = 0; k < 4; k++) if (k !== i) { const f = A[k][i] / A[i][i]; for (let j = i; j <= 4; j++) A[k][j] -= f * A[i][j]; }
    }
    return A.map((row, i) => row[4] / row[i]);
  };
  const { P, T } = m;
  const V = (i) => [P[i * 3], P[i * 3 + 1], P[i * 3 + 2]];
  // Its plating's oval at the level y: the outward faces cut at y, fitted.
  const ovalAt = (f, y) => {
    let pts = [];
    for (let t = 0; t < T.length; t += 3) {
      const a = V(T[t]), b = V(T[t + 1]), c = V(T[t + 2]);
      if (Math.min(a[1], b[1], c[1]) > y || Math.max(a[1], b[1], c[1]) < y) continue;
      const u = (a[0] + b[0] + c[0]) / 3 / f.a, w = ((a[2] + b[2] + c[2]) / 3 - f.z) / f.b;
      const rho = Math.hypot(u, w);
      if (rho < 0.85 || rho > 1.15) continue;
      const e1 = [b[0] - a[0], b[1] - a[1], b[2] - a[2]], e2 = [c[0] - a[0], c[1] - a[1], c[2] - a[2]];
      const n = [e1[1] * e2[2] - e1[2] * e2[1], e1[2] * e2[0] - e1[0] * e2[2], e1[0] * e2[1] - e1[1] * e2[0]];
      const gx = u / f.a, gz = w / f.b;
      if ((n[0] * gx + n[2] * gz) / Math.hypot(gx, gz) / (Math.hypot(...n) || 1) < 0.85) continue;
      const q = [];
      for (const [p, o] of [[a, b], [b, c], [c, a]]) {
        if ((p[1] - y) * (o[1] - y) < 0) { const s = (y - p[1]) / (o[1] - p[1]); q.push([p[0] + s * (o[0] - p[0]), p[2] + s * (o[2] - p[2])]); }
      }
      if (q.length === 2) for (let s = 0; s <= 1; s += 0.2) pts.push([q[0][0] + s * (q[1][0] - q[0][0]), q[0][1] + s * (q[1][1] - q[0][1])]);
    }
    let fit = null;
    for (let it = 0; it < 5 && pts.length > 30; it++) {
      const M = [[0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]], v = [0, 0, 0, 0];
      for (const [x, z] of pts) { const row = [x * x, z * z, x, z]; for (let i = 0; i < 4; i++) { v[i] += row[i]; for (let j = 0; j < 4; j++) M[i][j] += row[i] * row[j]; } }
      const [A, C, D, E] = solve4(M, v);
      const x0 = -D / (2 * A), z0 = -E / (2 * C), k = 1 + A * x0 * x0 + C * z0 * z0;
      fit = { y, x0, z0, a: Math.sqrt(k / A), b: Math.sqrt(k / C) };
      const res = pts.map(([x, z]) => Math.abs(Math.hypot((x - fit.x0) / fit.a, (z - fit.z0) / fit.b) - 1));
      fit.rms = Math.sqrt(res.reduce((p2, q2) => p2 + q2 * q2, 0) / res.length);
      const s = [...res].sort((p2, q2) => p2 - q2)[Math.floor(res.length * 0.85)];
      pts = pts.filter((_, i) => res[i] <= s + 1e-9);
    }
    return fit;
  };
  for (const g of guesses) {
    // Its shape, as a straight line in height through the fits of its clean
    // plating: from 15 m to 22 m, over its casing's clutter and under its rim.
    const fits = [];
    for (let y = 15; y <= 22.01; y += 0.5) { const f = ovalAt(g, y); if (f && f.rms < 0.006) fits.push(f); }
    const line = (key) => {
      const n = fits.length, my = fits.reduce((s, f) => s + f.y, 0) / n, mv = fits.reduce((s, f) => s + f[key], 0) / n;
      let sxy = 0, sxx = 0;
      for (const f of fits) { sxy += (f.y - my) * (f[key] - mv); sxx += (f.y - my) ** 2; }
      const k = sxy / sxx;
      return (y) => mv + k * (y - my);
    };
    const shape = { x0: line('x0'), z0: line('z0'), a: line('a'), b: line('b') };
    // Its rim: the highest of its plating.
    let top = -Infinity;
    for (let i = 0; i < P.length / 3; i++) {
      const y = P[i * 3 + 1];
      if (y < 20 || y > 26) continue;
      const rho = Math.hypot((P[i * 3] - shape.x0(y)) / shape.a(y), (P[i * 3 + 2] - shape.z0(y)) / shape.b(y));
      if (rho > 0.9 && rho < 1.06) top = Math.max(top, y);
    }
    FUNNELS.push({ ...shape, top, n: fits.length });
    console.log(`funnel at ${shape.z0(18).toFixed(2)}: ${fits.length} levels fitted, ${shape.a(FUNNEL_CUT).toFixed(2)} x ${shape.b(FUNNEL_CUT).toFixed(2)} at its foot, `
      + `${shape.a(top).toFixed(2)} x ${shape.b(top).toFixed(2)} at its rim, ${top.toFixed(2)} m up`);
  }
  // The distance of (x, y, z) out from funnel f's plating, metres (inside < 0),
  // and its plating's outward direction there.
  const outOf = (f, x, y, z) => {
    const a = f.a(y), b = f.b(y), u = (x - f.x0(y)) / a, w = (z - f.z0(y)) / b;
    const rho = Math.hypot(u, w) || 1e-9;
    const gx = u / a / rho, gz = w / b / rho, gl = Math.hypot(gx, gz);
    return { d: (rho - 1) / gl, gx: gx / gl, gz: gz / gl };
  };
  for (const f of FUNNELS) {
    const lo = [f.x0(18) - 4, FUNNEL_CUT - 0.5, f.z0(18) - 5], hi = [f.x0(18) + 4, f.top + 1.5, f.z0(18) + 5];
    cutBox([(x, y) => y - FUNNEL_CUT, (x, y) => f.top + 1 - y, (x, y, z) => 0.12 - outOf(f, x, y, z).d], [lo, hi], `funnel at ${f.z0(18).toFixed(1)}`);
    // The fins left standing off it: faces just off its plating that face
    // neither out of it nor up.
    // And further out, and down its foot, the stubs still standing: long
    // sliver faces that lean, where its steam pipes stand upright.
    let fins = 0;
    m = subMesh(m, (t) => {
      const [cx, cy, cz] = middle(m, t);
      if (cy < FUNNEL_CUT - 2.7 || cy > f.top + 1) return true;
      const o = outOf(f, cx, Math.max(cy, FUNNEL_CUT), cz);
      if (o.d > 1.0) return true;
      const n0 = faceNormal(m, m.T[t * 3], m.T[t * 3 + 1], m.T[t * 3 + 2]);
      const nl = Math.hypot(...n0) || 1;
      if ((cy >= FUNNEL_CUT || Math.abs(o.gz) < 0.8) && o.d < 0.4
        && Math.abs((n0[0] * o.gx + n0[2] * o.gz) / nl) < 0.45 && Math.abs(n0[1] / nl) < 0.6) { fins++; return false; }
      let best = 0, dir = null;
      for (let j = 0; j < 3; j++) {
        const p = m.T[t * 3 + j] * 3, q = m.T[t * 3 + (j + 1) % 3] * 3;
        const e = [m.P[q] - m.P[p], m.P[q + 1] - m.P[p + 1], m.P[q + 2] - m.P[p + 2]];
        const l = Math.hypot(...e);
        if (l > best) { best = l; dir = e.map((v) => v / l); }
      }
      const lean = Math.acos(Math.min(1, Math.abs(dir[1]))) * 180 / Math.PI;
      const thin = nl / 2 / (best * best);
      if (best > 0.8 && thin < 0.04 && lean > 6 && lean < 60) { fins++; return false; }
      // Upright slivers beside it, off its sides: its steam pipes stand only
      // at its ends, fore and aft.
      if (cy >= FUNNEL_CUT && best > 0.8 && thin < 0.025 && o.d < 0.9 && Math.abs(o.gz) < 0.75) { fins++; return false; }
      return true;
    });
    // Drawn again.
    const SEG = 96;
    const mesh = { P: [], N: [], T: [], C: [] };
    const ring = (y, off) => {
      const pts = [];
      for (let j = 0; j < SEG; j++) {
        const th = (j / SEG) * 2 * Math.PI;
        const a = f.a(y), b = f.b(y);
        // Out along its normal by `off`.
        const nx = Math.cos(th) / a, nz = Math.sin(th) / b, nl = Math.hypot(nx, nz);
        pts.push([f.x0(y) + a * Math.cos(th) + off * nx / nl, y, f.z0(y) + b * Math.sin(th) + off * nz / nl, nx / nl, nz / nl]);
      }
      return pts;
    };
    // A strip between two rings, facing `face`: +1 out of the funnel, -1 into
    // it, or {y: +1 | -1} up or down.
    const strip = (r0, r1, face, paintOf) => {
      const base = mesh.P.length / 3;
      for (const r of [r0, r1]) for (const p of r) {
        mesh.P.push(p[0], p[1], p[2]);
        if (typeof face === 'number') mesh.N.push(face * p[3], 0, face * p[4]); else mesh.N.push(0, face.y, 0);
      }
      for (let j = 0; j < SEG; j++) {
        const a = base + j, b = base + (j + 1) % SEG, c = base + SEG + j, d = base + SEG + (j + 1) % SEG;
        // Wound to face where it is meant to.
        const want = typeof face === 'number' ? [face * r0[j][3], 0, face * r0[j][4]] : [0, face.y, 0];
        const n = faceNormal(mesh, a, b, d);
        const n2 = faceNormal(mesh, a, d, c);
        const s = n[0] + n2[0], s1 = n[1] + n2[1], s2 = n[2] + n2[2];
        if (s * want[0] + s1 * want[1] + s2 * want[2] >= 0) mesh.T.push(a, b, d, a, d, c);
        else mesh.T.push(a, d, b, a, c, d);
        mesh.C.push(paintOf, paintOf);
      }
    };
    const y0 = FUNNEL_CUT, top = f.top, WALL = 0.1, COLLAR = 0.07, BAND = 0.06;
    // Its collar over the join, from inside the old plating out and round.
    strip(ring(y0 - 0.22, -0.04), ring(y0 - 0.22, COLLAR), { y: -1 }, GREY);
    strip(ring(y0 - 0.22, COLLAR), ring(y0 + 0.22, COLLAR), 1, GREY);
    strip(ring(y0 + 0.22, COLLAR), ring(y0 + 0.22, 0), { y: 1 }, GREY);
    // Its plating, in lifts of a metre.
    const lifts = [y0 + 0.22];
    for (let y = Math.ceil(y0 + 0.8); y < top - 0.5; y += 1) lifts.push(y);
    lifts.push(top - 0.45);
    for (let i = 0; i + 1 < lifts.length; i++) strip(ring(lifts[i], 0), ring(lifts[i + 1], 0), 1, GREY);
    // The band round its rim, and the rim.
    strip(ring(top - 0.45, 0), ring(top - 0.45, BAND), { y: -1 }, GREY);
    strip(ring(top - 0.45, BAND), ring(top, BAND), 1, GREY);
    strip(ring(top, BAND), ring(top, -WALL), { y: 1 }, GREY);
    // Within: its plating's inside, sooted, down to its uptakes.
    const floor = top - 2.4;
    strip(ring(top, -WALL), ring(floor, -WALL), -1, STEEL);
    {
      const base = mesh.P.length / 3;
      const c = [f.x0(floor), floor, f.z0(floor)];
      mesh.P.push(...c); mesh.N.push(0, 1, 0);
      for (const p of ring(floor, -WALL)) { mesh.P.push(p[0], p[1], p[2]); mesh.N.push(0, 1, 0); }
      for (let j = 0; j < SEG; j++) {
        const a = base + 1 + j, b = base + 1 + (j + 1) % SEG;
        const n = faceNormal(mesh, base, a, b);
        if (n[1] > 0) mesh.T.push(base, a, b); else mesh.T.push(base, b, a);
        mesh.C.push(STEEL);
      }
    }
    append(m, mesh);
    console.log(`funnel at ${f.z0(18).toFixed(1)}: ${fins} faces of guys' stubs taken off it, drawn again in ${mesh.T.length / 3} triangles`);
  }
}

// ---- the last of her wires --------------------------------------------------------------
// What the decimation left of a wire is a blade: a long sliver of a face, open
// along its length or folded back on its twin, standing off whatever it was
// made fast to. A rail, a ladder's side, a mast's leg or a pipe is a tube --
// its long faces turn into their neighbours, round it -- and stays.
{
  const nf = m.T.length / 3;
  const canonW = weld(m);
  const ek = (a, b) => (a < b ? `${a},${b}` : `${b},${a}`);
  const byEdge = new Map();
  for (let t = 0; t < nf; t++) {
    for (let j = 0; j < 3; j++) {
      const k = ek(canonW[m.T[t * 3 + j]], canonW[m.T[t * 3 + (j + 1) % 3]]);
      if (!byEdge.has(k)) byEdge.set(k, []);
      byEdge.get(k).push(t);
    }
  }
  const unit = (t) => { const n = faceNormal(m, m.T[t * 3], m.T[t * 3 + 1], m.T[t * 3 + 2]); const l = Math.hypot(...n) || 1; return n.map((v) => v / l); };
  const blade = new Uint8Array(nf);
  let n = 0;
  for (let t = 0; t < nf; t++) {
    const [, cy] = middle(m, t);
    if (cy < 11.0) continue;
    let best = 0, bj = 0;
    for (let j = 0; j < 3; j++) {
      const p = m.T[t * 3 + j] * 3, q = m.T[t * 3 + (j + 1) % 3] * 3;
      const l = Math.hypot(m.P[q] - m.P[p], m.P[q + 1] - m.P[p + 1], m.P[q + 2] - m.P[p + 2]);
      if (l > best) { best = l; bj = j; }
    }
    const area = Math.hypot(...faceNormal(m, m.T[t * 3], m.T[t * 3 + 1], m.T[t * 3 + 2])) / 2;
    if (best < 0.8 || area / (best * best) > 0.03) continue;
    // Both its long edges: each open, or folded back on to its neighbour.
    const nt = unit(t);
    let open = 0;
    for (const j of [bj, (bj + 2) % 3]) {
      const others = (byEdge.get(ek(canonW[m.T[t * 3 + j]], canonW[m.T[t * 3 + (j + 1) % 3]])) || []).filter((u) => u !== t);
      if (!others.length || others.every((u) => { const nu = unit(u); return nu[0] * nt[0] + nu[1] * nt[1] + nu[2] * nt[2] < -0.8; })) open++;
    }
    if (open === 2) { blade[t] = 1; n++; }
  }
  // And off her funnels' sides, where nothing stands but what is left of
  // their guys -- their steam pipes stand at their ends, and the platforms
  // that stand by them are broad: every scrap there of less than a square
  // metre, all told, goes.
  const zone = new Uint8Array(nf);
  for (let t = 0; t < nf; t++) {
    if (blade[t]) continue;
    const [cx, cy, cz] = middle(m, t);
    if (cy < FUNNEL_CUT - 2.7) continue;
    for (const f of FUNNELS) {
      if (cy > f.top + 0.5) continue;
      const ya = Math.max(cy, FUNNEL_CUT);
      const a = f.a(ya), b = f.b(ya), u = (cx - f.x0(ya)) / a, w = (cz - f.z0(ya)) / b;
      const rho = Math.hypot(u, w);
      const gx = u / a, gz = w / b, gl = Math.hypot(gx, gz);
      const d = (rho - 1) / (gl / rho);
      if (d > 0.1 && d < 1.3 && Math.abs(gz / gl) < 0.8) zone[t] = 1;
    }
  }
  const seen = new Uint8Array(nf);
  let scraps = 0;
  for (let t0 = 0; t0 < nf; t0++) {
    if (!zone[t0] || seen[t0]) continue;
    const run = [t0];
    seen[t0] = 1;
    for (let q = 0; q < run.length; q++) {
      const t = run[q];
      for (let j = 0; j < 3; j++) {
        for (const u of byEdge.get(ek(canonW[m.T[t * 3 + j]], canonW[m.T[t * 3 + (j + 1) % 3]])) || []) {
          if (zone[u] && !seen[u]) { seen[u] = 1; run.push(u); }
        }
      }
    }
    const area = run.reduce((s, t) => s + Math.hypot(...faceNormal(m, m.T[t * 3], m.T[t * 3 + 1], m.T[t * 3 + 2])) / 2, 0);
    const lo = [Infinity, Infinity, Infinity], hi = [-Infinity, -Infinity, -Infinity];
    for (const t of run) for (let j = 0; j < 3; j++) for (let k = 0; k < 3; k++) {
      const v = m.P[m.T[t * 3 + j] * 3 + k];
      lo[k] = Math.min(lo[k], v); hi[k] = Math.max(hi[k], v);
    }
    const L = Math.hypot(hi[0] - lo[0], hi[1] - lo[1], hi[2] - lo[2]);
    // Off the new plating, any scrap; down its old foot, only one long and
    // thin -- a scrap of wire, not a patch of plating.
    if (lo[1] > FUNNEL_CUT + 0.25 ? area < 1.0 : area < 0.5 && area < 0.1 * L * L) { for (const t of run) blade[t] = 1; n += run.length; scraps++; }
  }
  console.log(`her rigging: ${scraps} scraps of guys off her funnels' sides`);
  if (process.env.SHOW_RIG) { for (let t = 0; t < nf; t++) if (blade[t]) m.C[t] = RED; }
  else m = subMesh(m, (t) => !blade[t]);
  console.log(`her rigging: ${n} blades of wire taken off`);
}

if (process.env.DUMP && process.env.STAGE === 'cuts') { await dump(process.env.DUMP, m); process.exit(0); }

// ---- her 6-inch casemates ------------------------------------------------------------
// The model drew her ten 6-inch as melted blisters on her side, barrels and
// all, in a battery set in her side under her deck edge. Her side is cut
// away there, the length of the battery, from under the blisters to a hand
// under her deck edge, and made again: a wall standing straight up under her
// deck edge as the model has it -- its curve in plan is the sponson's at
// each gun, which her rails follow round -- flared in at its foot into her
// side below, and eased into her side as it was at either end. Into the
// wall at each gun a square embrasure is cut and lined back into her, and
// tiger.js stands a 6-inch in it whose barrel trains.
//
// Each run of her side cut: from z0 to z1, outboard of xin, and the guns in it.
const EMB = { W: 2.4, H: 0.95, D: 1.0, y: 5.0 };
export const CASEMATES = [];
const BATTERY = [
  // Her battery, five a side, one run from abaft her after gun to forward
  // of her fore one, where the model set her side in over a ledge: her side
  // made one again from under the ledge to under her deck edge.
  { z0: -42.0, z1: 50.0, xin: 8.8, ylo: 2.9, yb: 4.3, guns: [23.6, 12.9, 1.5, -9.2, -36.5], straight: true, track: true,
    deck: [5.6, 6.8], deckX: [12.3, 12.0, 11.7, 12.6, 11.4, 11.0, 10.5, 10.0, 9.5, 9.0] },
];

/** Linear interpolation through (t, value) pairs sorted by t, held flat past either end. */
function lerpTable(tab) {
  return (t) => {
    if (t <= tab[0][0]) return tab[0][1];
    for (let i = 1; i < tab.length; i++) {
      if (t <= tab[i][0]) {
        const [t0, a] = tab[i - 1], [t1, b] = tab[i];
        return t1 - t0 < 1e-9 ? b : a + (b - a) * (t - t0) / (t1 - t0);
      }
    }
    return tab[tab.length - 1][1];
  };
}
/** `f` sampled every `step` from a to b and smoothed over `w` either way, as a table. */
function smoothTable(f, a, b, step, w) {
  const raw = [];
  for (let t = a; t <= b + 1e-9; t += step) raw.push([t, f(t)]);
  const k = Math.round(w / step);
  return lerpTable(raw.map(([t], i) => {
    let s = 0, n = 0;
    for (let j = Math.max(0, i - k); j <= Math.min(raw.length - 1, i + k); j++) { s += raw[j][1]; n++; }
    return [t, s / n];
  }));
}
/** Grid lines from a to b about `step` apart, through each of `through`. */
function gridLines(a, b, step, through = []) {
  const keys = [a, ...through.filter((t) => t > a + 1e-6 && t < b - 1e-6).sort((p, q) => p - q), b];
  const out = [a];
  for (let i = 1; i < keys.length; i++) {
    const n = Math.max(1, Math.round((keys[i] - keys[i - 1]) / step));
    for (let k = 1; k <= n; k++) out.push(keys[i - 1] + (keys[i] - keys[i - 1]) * k / n);
  }
  return out;
}
const smooth01 = (t) => (t <= 0 ? 0 : t >= 1 ? 1 : t * t * (3 - 2 * t));

function battery(run, sg) {
  const { z0, z1, xin } = run;
  const side = sg > 0 ? 'port' : 'stbd';
  // Her deck edge over the run, read at each gun and at either end, and the
  // top of the cut a hand under it.
  const deckAt = (z) => {
    for (const x of run.deckX) {
      const y = deckUnder(sg * x, z, ...run.deck);
      if (Number.isFinite(y)) return y;
    }
    return null;
  };
  const gunDecks = run.guns.map((z) => [z, deckAt(z)]);
  for (const [z, y] of gunDecks) if (y === null) throw new Error(`no deck over her ${side} gun at ${z}`);
  const mean = gunDecks.reduce((a, [, y]) => a + y, 0) / gunDecks.length;
  // Her deck at either end too, where it is the same deck.
  const deckTab = [...gunDecks, ...[z0, z1].map((z) => [z, deckAt(z)]).filter(([, y]) => y !== null && Math.abs(y - mean) < 0.4)]
    .sort((a, b) => a[0] - b[0]);
  // The top of the cut, straight along her: her deck edge fitted, a hand under.
  const fit = (() => {
    const n = deckTab.length, mz = deckTab.reduce((a, [z]) => a + z, 0) / n, my = deckTab.reduce((a, [, y]) => a + y, 0) / n;
    let sxy = 0, sxx = 0;
    for (const [z, y] of deckTab) { sxy += (z - mz) * (y - my); sxx += (z - mz) ** 2; }
    const k = sxx ? sxy / sxx : 0;
    return (z) => my + k * (z - mz);
  })();
  // Or, over a run long enough that her deck edge sheers along it, her deck
  // edge read every 2 m, the lowest within 4 m of each kept (so it is under
  // a step in her deck before it comes to it), and smoothed.
  const track = run.track && (() => {
    const zs = [];
    for (let z = z0; z <= z1 + 1e-9; z += 2) zs.push(z);
    const ys = zs.map((z) => deckAt(z));
    const tab = zs.map((z, i) => {
      const near = ys.slice(Math.max(0, i - 2), i + 3).filter((y) => y !== null && Math.abs(y - fit(z)) < 1.5);
      return [z, near.length ? Math.min(...near) : fit(z)];
    });
    return smoothTable(lerpTable(tab), z0, z1, 0.5, 1.5);
  })();
  const ytop = (z) => (track ? track(z) : fit(z)) - 0.3;
  const ylo = run.ylo, yb = run.flat ? ylo + 0.5 : run.yb;
  const W = run.W ?? EMB.W, H = run.H ?? EMB.H, gunY = run.gunY ?? EMB.y;
  const planes = [(x) => sg * x - xin, (x, y) => y - ylo, (x, y, z) => ytop(z) - y, (x, y, z) => z - z0, (x, y, z) => z1 - z];
  const g = (x, y, z) => Math.min(...planes.map((f) => f(x, y, z)));
  const xs = sg > 0 ? [xin, 30] : [-30, -xin];
  let yhi = -Infinity;
  for (let z = z0; z <= z1 + 1e-9; z += 0.5) yhi = Math.max(yhi, ytop(z));
  cutBox(planes, [[xs[0], ylo, z0], [xs[1], yhi, z1]], `her ${side} battery ${z0}..${z1}`);
  if (run.loose) {
    // What is left of the model's gun outside the cut, hanging loose now.
    const b = run.loose;
    const drop = new Set();
    for (const c of components(m)) {
      if (c.tris.length > 400) continue;
      if (sg * c.lo[0] > b.xin - 30 && Math.min(sg * c.lo[0], sg * c.hi[0]) > b.xin && c.lo[1] > b.y0 && c.hi[1] < b.y1
        && c.lo[2] > b.z0 && c.hi[2] < b.z1) for (const t of c.tris) drop.add(t);
    }
    m = subMesh(m, (t) => !drop.has(t));
    console.log(`  ${drop.size} triangles of the model's gun left loose taken off`);
  }
  const { P, N, T, C } = m;
  // Her rim round the cut: the open edges on the box, as a loop.
  const canon = weld(m);
  const key = (a, b) => `${a},${b}`;
  const half = new Set();
  for (let t = 0; t < T.length / 3; t++) for (let e = 0; e < 3; e++) half.add(key(canon[T[t * 3 + e]], canon[T[t * 3 + (e + 1) % 3]]));
  const onBox = (v) => Math.abs(g(P[v * 3], P[v * 3 + 1], P[v * 3 + 2])) < 2e-4;
  // Every edge lying in the face of the cut is its rim: whatever was across
  // it is gone. Where her side was drawn as two sheets back to back, each
  // leaves the edge, one each way; the outer one's is kept.
  const rimEdge = new Map();
  for (let t = 0; t < T.length / 3; t++) {
    for (let e = 0; e < 3; e++) {
      const a = canon[T[t * 3 + e]], b = canon[T[t * 3 + (e + 1) % 3]];
      if (a === b || !onBox(a) || !onBox(b)) continue;
      const [nx, ny, nz] = faceNormal(m, T[t * 3], T[t * 3 + 1], T[t * 3 + 2]);
      const outward = sg * nx / (Math.hypot(nx, ny, nz) || 1);
      const k = a < b ? key(a, b) : key(b, a);
      const had = rimEdge.get(k);
      if (!had || outward > had.outward) rimEdge.set(k, { a, b, outward, n: (had?.n || 0) + 1 });
      else had.n++;
    }
  }
  const next = new Map();
  for (const { a, b, n } of rimEdge.values()) {
    if (n > 2) continue;
    if (!next.has(a)) next.set(a, []);
    next.get(a).push(b);
  }
  void half;
  // The rim comes in pieces where the cut crosses a crack the model already
  // had: each piece walked from its start, then whatever closes on itself.
  const into = new Map();
  for (const [, os] of next) for (const w of os) into.set(w, (into.get(w) || 0) + 1);
  const pieces = [];
  const used = new Set();
  const walk = (start) => {
    const path = [start];
    used.add(start);
    let v = start;
    for (let guard = 0; guard < 100000; guard++) {
      const outs = (next.get(v) || []).filter((w) => !used.has(w));
      if (!outs.length) break;
      v = outs[0]; path.push(v); used.add(v);
    }
    return path;
  };
  for (const v of next.keys()) if (!into.has(v) && !used.has(v)) pieces.push(walk(v));
  for (const v of next.keys()) if (!used.has(v)) pieces.push(walk(v));
  // Perimeter coordinate round the face of the cut, seen from outboard: along
  // its foot forward 0..1, up its fore end 1..2, aft along its top 2..3, down
  // its after end 3..4.
  const perim = (y, z) => {
    const u = (z - z0) / (z1 - z0), v = (y - ylo) / (ytop(z) - ylo);
    const d = [v, 1 - u, 1 - v, u];
    const k = d.indexOf(Math.min(...d));
    return [u, 1 + v, 3 - u, 4 - v][k];
  };
  const sv = (v) => perim(P[v * 3 + 1], P[v * 3 + 2]);
  // Which way round the faces run them, from the longest piece; every piece
  // is put that way, and they are laid end to end in order round the cut.
  pieces.sort((p, q) => q.length - p.length);
  let up = 0;
  for (let i = 0; i + 1 < pieces[0].length; i++) {
    const d = sv(pieces[0][i + 1]) - sv(pieces[0][i]);
    if (Math.abs(d) < 2) up += Math.sign(d);
  }
  // A loop of its own on a face of the cut, beside her rim, is the section
  // of something the cut went through (a fitting inside her side): it is
  // plated over flat where it lies, and is no part of her rim.
  const closes = (pc) => pc.length > 2 && (next.get(pc[pc.length - 1]) || []).includes(pc[0]);
  let sections = 0;
  if (closes(pieces[0])) {
    for (const pc of pieces.slice(1)) {
      if (!closes(pc)) continue;
      const pts = pc.map((v) => [P[v * 3], P[v * 3 + 1], P[v * 3 + 2]]);
      const spread = [0, 1, 2].map((k) => Math.max(...pts.map((q) => q[k])) - Math.min(...pts.map((q) => q[k])));
      const flatAxis = spread.indexOf(Math.min(...spread));
      const [ua, va] = [0, 1, 2].filter((k) => k !== flatAxis);
      const faces = ShapeUtils.triangulateShape(pts.map((q) => new Vector2(q[ua], q[va])), []);
      // Wound against the rim, as the faces round it run.
      for (const [a, b, c] of faces) { T.push(pc[a], pc[c], pc[b]); C.push(GREY); }
      sections++;
    }
  }
  const runs = (closes(pieces[0]) ? [pieces[0]] : pieces.filter((pc) => pc.length > 1 || pieces.length === 1))
    .map((pc) => (up < 0 ? pc.slice().reverse() : pc));
  if (sections) console.log(`  ${sections} sections through fittings plated over`);
  // A piece that runs across the start of the perimeter is split there.
  const flat = [];
  for (const pc of runs) {
    let cur = [];
    for (let i = 0; i < pc.length; i++) {
      if (i && sv(pc[i]) < sv(pc[i - 1]) - 2) { flat.push(cur); cur = []; }
      cur.push(pc[i]);
    }
    flat.push(cur);
  }
  flat.sort((p, q) => sv(p[0]) - sv(q[0]));
  let rimLoop = flat.flat();
  let sOf = rimLoop.map(sv);
  for (let i = 1; i < sOf.length; i++) sOf[i] = Math.max(sOf[i], sOf[i - 1]);
  const loops = flat;
  const rim = rimLoop.map((v, i) => ({ v, s: sOf[i] }));
  if (process.env.RIMDBG) {
    const byk = [0, 0, 0, 0];
    for (const v of next.keys()) byk[Math.min(3, Math.floor(sv(v)))]++;
    const inLoop = [0, 0, 0, 0];
    for (const r of rim) inLoop[Math.min(3, Math.floor(sv(r.v)))]++;
    console.log('  rim by side (foot, fore, top, aft):', byk.join(' '), 'kept', inLoop.join(' '), 'pieces', pieces.map((p) => p.length).join(' '));
  }
  // Her side along the foot and the top of the cut, outermost where it folds,
  // smoothed; and at either end.
  const edgeAt = (lo, hi, by) => {
    const pts = rim.filter((r) => { const q = sv(r.v); return q >= lo && q <= hi; }).map((r) => [P[r.v * 3 + by], sg * P[r.v * 3]]);
    pts.sort((a, b) => a[0] - b[0]);
    if (!pts.length) console.log(`  (no rim along ${lo}..${hi})`);
    return pts.length ? lerpTable(pts) : null;
  };
  const bottom = smoothTable(edgeAt(0, 1, 2), z0, z1, 0.25, 0.5);
  // Her side at the top of the cut swells a metre out round each of the
  // model's own casemates; her real side ran straight past them. Over each
  // swell her side is bridged straight from either side of it, where the cut
  // runs far enough past it to (the after one is all swell, end to end).
  const topRaw = smoothTable(edgeAt(2, 3, 2), z0, z1, 0.25, 0.5);
  const SWELL = 5.5;
  const top = !run.straight ? topRaw : smoothTable((z) => {
    for (const g of run.guns) {
      const a = Math.max(z0, g - SWELL), b = Math.min(z1, g + SWELL);
      if (z > a && z < b) return topRaw(a) + (topRaw(b) - topRaw(a)) * (z - a) / (b - a);
    }
    return topRaw(z);
  }, z0, z1, 0.25, 1.5);
  const aft = edgeAt(3, 4, 1), fore = edgeAt(1, 2, 1);
  // The wall: upright from yb to its top, flared in under it to her side.
  const flare = run.flat ? (y, z) => Math.min(1, Math.max(0, (y - ylo) / (ytop(z) - ylo)))
    // Eased at both ends, so it leaves her side below and meets the wall above
    // with no crease to catch the light.
    : (y) => smooth01((y - ylo) / (yb - ylo));
  const design = (y, z) => bottom(z) + (top(z) - bottom(z)) * flare(y, z);
  const RAMP = 4;
  const out = (y, z) => design(y, z)
    + (aft ? (1 - smooth01((z - z0) / RAMP)) * (aft(y) - design(y, z0)) : 0)
    + (fore ? (1 - smooth01((z1 - z) / RAMP)) * (fore(y) - design(y, z1)) : 0);
  // The embrasures.
  const embs = run.guns.map((z) => ({ z, z0: z - W / 2, z1: z + W / 2 }));
  const M = 0.2;
  const zs = gridLines(z0 + M, z1 - M, 0.35, embs.flatMap((e) => [e.z0, e.z1]));
  const I = zs.length - 1;
  // Rows: the same count in every column, so the grid runs along her: on
  // her foot, the top of the flare, the embrasures' sills and heads, and
  // her top, with the rest spread about 0.3 m between.
  const sill = gunY - H / 2, head = gunY + H / 2;
  const topMid = ytop((z0 + z1) / 2) - M;
  const spans = [[ylo + M, yb], [yb, sill], [sill, head], [head, topMid]].map(([a, b]) => Math.max(1, Math.round((b - a) / 0.3)));
  const rowsAt = (z) => {
    const ks = [ylo + M, yb, sill, head, ytop(z) - M];
    const rows = [ks[0]];
    for (let k = 0; k < 4; k++) for (let q = 1; q <= spans[k]; q++) rows.push(ks[k] + (ks[k + 1] - ks[k]) * q / spans[k]);
    return rows;
  };
  const J = spans.reduce((a, b) => a + b, 0);
  const jSill = spans[0] + spans[1], jHead = jSill + spans[2];
  const base = P.length / 3;
  const node = (i, j) => base + i * (J + 1) + j;
  for (const z of zs) for (const y of rowsAt(z)) { P.push(sg * out(y, z), y, z); N.push(sg, 0, 0); }
  const tri = (a, b, c, want, paintOf) => {
    const [nx, ny, nz] = faceNormal({ P }, a, b, c);
    if (nx * want[0] + ny * want[1] + nz * want[2] >= 0) T.push(a, b, c); else T.push(a, c, b);
    C.push(paintOf);
  };
  const OUT = [sg, 0, 0];
  const colOf = (z) => zs.findIndex((t) => Math.abs(t - z) < 1e-6);
  const openings = embs.map((e) => ({ ...e, i0: colOf(e.z0), i1: colOf(e.z1) }));
  const inOpening = (i, j) => j >= jSill && j < jHead && openings.some((e) => i >= e.i0 && i < e.i1);
  for (let i = 0; i < I; i++) {
    for (let j = 0; j < J; j++) {
      if (inOpening(i, j)) continue;
      tri(node(i, j), node(i + 1, j), node(i + 1, j + 1), OUT, GREY);
      tri(node(i, j), node(i + 1, j + 1), node(i, j + 1), OUT, GREY);
    }
  }
  // Zip the grid's edge to her rim, both run round the same way.
  const ring = [], ringS = [];
  const ringPush = (i, j, s) => { ring.push(node(i, j)); ringS.push(s); };
  for (let i = 0; i < I; i++) ringPush(i, 0, i / I);
  for (let j = 0; j < J; j++) ringPush(I, j, 1 + j / J);
  for (let i = I; i > 0; i--) ringPush(i, J, 3 - i / I);
  for (let j = J; j > 0; j--) ringPush(0, j, 4 - j / J);
  {
    const nA = rim.length, nB = ring.length;
    const sA = (k) => (k >= nA ? rim[k - nA].s + 4 : rim[k].s);
    const sB = (k) => (k >= nB ? ringS[k - nB] + 4 : ringS[k]);
    let a = 0, b = 0;
    // Start the ring at its point nearest the rim's first.
    let b0 = 0;
    for (let k = 1; k < nB; k++) if (Math.abs(ringS[k] - rim[0].s) < Math.abs(ringS[b0] - rim[0].s)) b0 = k;
    const R = (k) => ring[(b0 + k) % nB];
    const RS = (k) => { const q = b0 + k; return q >= nB ? ringS[q - nB] + 4 : ringS[q]; };
    while (a < nA || b < nB) {
      const va = rim[a % nA].v, vb = R(b);
      if (b >= nB || (a < nA && sA(a + 1) <= RS(b + 1))) { tri(va, rim[(a + 1) % nA].v, vb, OUT, GREY); a++; }
      else { tri(va, R(b + 1), vb, OUT, GREY); b++; }
    }
    void sB;
  }
  // Line each embrasure back into her to a flat back.
  for (const e of openings) {
    let front = Infinity;
    for (let i = e.i0; i <= e.i1; i++) for (let j = jSill; j <= jHead; j++) front = Math.min(front, sg * P[node(i, j) * 3]);
    const xback = front - (run.flat ? 1.0 : EMB.D);
    const bb = P.length / 3;
    const back = (i, j) => bb + (i - e.i0) * (jHead - jSill + 1) + (j - jSill);
    for (let i = e.i0; i <= e.i1; i++) for (let j = jSill; j <= jHead; j++) P.push(sg * xback, P[node(i, j) * 3 + 1], zs[i]), N.push(sg, 0, 0);
    for (let i = e.i0; i < e.i1; i++) {
      for (let j = jSill; j < jHead; j++) {
        tri(back(i, j), back(i + 1, j), back(i + 1, j + 1), OUT, STEEL);
        tri(back(i, j), back(i + 1, j + 1), back(i, j + 1), OUT, STEEL);
      }
    }
    const wall = (p, q, bp, bq, want, paintOf) => { tri(p, q, bq, want, paintOf); tri(p, bq, bp, want, paintOf); };
    for (let i = e.i0; i < e.i1; i++) {
      wall(node(i, jSill), node(i + 1, jSill), back(i, jSill), back(i + 1, jSill), [0, 1, 0], STEEL);
      wall(node(i, jHead), node(i + 1, jHead), back(i, jHead), back(i + 1, jHead), [0, -1, 0], GREY);
    }
    for (let j = jSill; j < jHead; j++) {
      wall(node(e.i0, j), node(e.i0, j + 1), back(e.i0, j), back(e.i0, j + 1), [0, 0, 1], GREY);
      wall(node(e.i1, j), node(e.i1, j + 1), back(e.i1, j), back(e.i1, j + 1), [0, 0, -1], GREY);
    }
    // Which way the wall faces there, in plan: the gun lies trained that way.
    const slope = (out(gunY, e.z + 0.5) - out(gunY, e.z - 0.5));
    const bearing = Math.atan2(-slope, 1);
    CASEMATES.push({ x: +(sg * (xback + 0.4)).toFixed(3), y: +gunY.toFixed(3), z: e.z, side: sg, face: +(sg * front).toFixed(3),
      rest: +(sg > 0 ? Math.PI / 2 - bearing : -Math.PI / 2 + bearing).toFixed(4), halfW: W / 2, depth: +(front - xback).toFixed(3) });
    console.log(`  casemate ${e.z} ${side}: face ${front.toFixed(2)}, back ${xback.toFixed(2)}`);
  }
  console.log(`her ${side} battery ${z0}..${z1}: deck ${deckTab.map(([, y]) => y.toFixed(2)).join(' ')}; `
    + `rim ${rim.length} points in ${loops.length} loops (${loops.slice(1).map((l) => l.length).join(' ')}), grid ${zs.length}x${J + 1}`);
}
for (const run of BATTERY) for (const sg of [1, -1]) battery(run, sg);

if (process.env.DUMP && process.env.STAGE === 'casemates') { await dump(process.env.DUMP, m); process.exit(0); }

// ---- the faces that face in, and her normals split at her creases --------------------
// Holes the decimation tore in her that the cuts did not make -- a pinhole in
// a funnel, a seam opened along a wall -- are closed first.
{
  const { n, tris } = closeSmallHoles(m, 4.0, { thinRim: 12 });
  console.log(`her plating: ${n} pinholes and slits closed, ${tris} triangles`);
}
console.log(`faces facing in: ${turnInward(m)} turned`);
recomputeNormals(m);
const st = stations(m, { length: REAL_LOA, beamCap: 6.8, edgeCap: 10.0, slice: true, beamFloor: 0 });

// Her weather deck, station by station: the open deck at her side, a few
// metres in from her edge, where nothing stands on it; and her breadth there.
const HM = { x0: -17.5, z0: -108, step: 0.5, nx: 71, nz: 433 };
let hm = heightmap(m, HM);
const topAt = (x, z) => {
  const i = Math.round((x - HM.x0) / HM.step), k = Math.round((z - HM.z0) / HM.step);
  if (i < 0 || i >= HM.nx || k < 0 || k >= HM.nz) return -99;
  return hm[k * HM.nx + i];
};
const edgeOf = new Float32Array(HM.nz), deckOf = new Float32Array(HM.nz);
for (let k = 0; k < HM.nz; k++) {
  let e = 0;
  for (let i = 0; i < HM.nx; i++) if (hm[k * HM.nx + i] > 2) e = Math.max(e, Math.abs(HM.x0 + i * HM.step));
  edgeOf[k] = e;
  // The commonest height of her surface between 1.5 and 4.5 m in from her
  // edge, either side: her deck there.
  const hs = [];
  for (let i = 0; i < HM.nx; i++) {
    const x = Math.abs(HM.x0 + i * HM.step);
    if (x > e - 4.5 && x < e - 1.5) hs.push(hm[k * HM.nx + i]);
  }
  hs.sort((a, b) => a - b);
  deckOf[k] = hs.length ? hs[Math.floor(hs.length * 0.3)] : 0;
}
// Smoothed along her, low: a deckhouse at her edge is not her deck.
const deckSide = (() => {
  const out = new Float32Array(HM.nz);
  for (let k = 0; k < HM.nz; k++) {
    let v = Infinity;
    for (let d = -5; d <= 5; d++) { const q = deckOf[k + d]; if (q !== undefined) v = Math.min(v, q); }
    out[k] = v;
  }
  return out;
})();
const kOf = (z) => Math.max(0, Math.min(HM.nz - 1, Math.round((z - HM.z0) / HM.step)));
/** Her weather deck at (x, z): at her side, and cambered up a little to her centreline. */
const deckY = (x, z) => deckSide[kOf(z)] + 0.25 * Math.max(0, 1 - Math.abs(x) / Math.max(1, edgeOf[kOf(z)]));
const halfBreadth = (z) => edgeOf[kOf(z)];
console.log('her weather deck:', [-100, -80, -60, -40, -20, 0, 20, 40, 60, 80, 100].map((z) => `${z}:${deckY(0, z).toFixed(2)}`).join(' '));

// ---- her decks' paint ---------------------------------------------------------------
// Her weather decks planked, as far as her surface there is the open deck;
// the roofs and flats of her superstructure steel; her walls her grey.
{
  const { T, C } = m;
  let planked = 0, steel = 0;
  for (let t = 0; t < T.length / 3; t++) {
    if (C[t] !== GREY && C[t] !== DECK) continue;
    const [nx, ny, nz] = faceNormal(m, T[t * 3], T[t * 3 + 1], T[t * 3 + 2]);
    if (ny < 0.85 * Math.hypot(nx, ny, nz)) { if (C[t] === DECK) C[t] = GREY; continue; }
    const [cx, cy, cz] = middle(m, t);
    const open = topAt(cx, cz) < cy + 0.15;
    if (Math.abs(cy - deckY(cx, cz)) < 0.45 && Math.abs(cx) < halfBreadth(cz) - 0.25) { C[t] = DECK; planked++; }
    else if (open && cy > deckY(cx, cz) + 0.45) { C[t] = STEEL; steel++; }
    else if (C[t] === DECK) C[t] = GREY;
  }
  console.log(`decks: ${planked} faces of her weather decks planked, ${steel} of her superstructure's flats steel`);
}

const canon = weld(m);
const thin = thinFaces(m, 0.5);
// Everything of her over her deck -- her superstructure, her funnels, her
// masts -- is shaded across the pleats its decimation left, split only at its
// corners, and drawn from both sides.
const soft = new Uint8Array(m.T.length / 3);
for (let t = 0; t < soft.length; t++) {
  const [cx, cy, cz] = middle(m, t);
  soft[t] = cy > deckY(cx, cz) + 0.4 && Math.abs(cx) < halfBreadth(cz) - 0.6 ? 1 : 0;
}
const plating = hardEdges(m, canon, st, {
  crease: 44 * Math.PI / 180, plateTilt: 35 * Math.PI / 180, foot: -4.0, smooth: thin,
  soft, softCrease: 75 * Math.PI / 180,
});
shadePlating(m, plating, { along: 3.0, up: 0.5 });

// ---- her single sheets, given their other face ----------------------------------
// Her bulwarks, her rails, the rims of her flats: single sheets of plate, of
// which the inside is in view (see twinSheets).
{
  const nf = m.T.length / 3;
  const twins = twinSheets(m, { rays: 7, reach: 60, only: (t) => t < nf && !soft[t] && middle(m, t)[1] > 1.5 });
  console.log(`her single sheets: ${twins} faces given a twin`);
}
if (process.env.DUMP_FINAL) await dump(process.env.DUMP_FINAL, m);

// ---- her surface, as a height map --------------------------------------------------
hm = heightmap(m, HM);
/** Where a mounting stands at (x, z): the median of her surface within r of it. */
const seatAt = (x, z, r = 1.0) => {
  const hs = [];
  for (let dz = -r; dz <= r + 1e-6; dz += HM.step) for (let dx = -r; dx <= r + 1e-6; dx += HM.step) {
    if (dx * dx + dz * dz > r * r + 1e-6) continue;
    const y = topAt(x + dx, z + dz);
    if (y > -50) hs.push(y);
  }
  hs.sort((a, b) => a - b);
  return hs.length ? hs[hs.length >> 1] : -99;
};

// ---- paint -----------------------------------------------------------------------------
// The Grand Fleet's dark grey, her teak decks, the dark of her steel flats,
// her black boot topping and her red bottom.
const PALETTE = [
  [0x6c, 0x73, 0x7a],
  [0x9a, 0x8a, 0x6c],
  [0x4f, 0x55, 0x5c],
  [0x19, 0x1c, 0x20],
  [0x8c, 0x3a, 0x2c],
].map(paletteToLinear);
const paintOfVertex = new Uint8Array(m.P.length / 3);
for (let t = 0; t < m.T.length / 3; t++) for (let j = 0; j < 3; j++) paintOfVertex[m.T[t * 3 + j]] = m.C[t];
const uvArr = boxUvs(m);
const col = paint(m, (i) => PALETTE[paintOfVertex[i]]);
function packPiece(mesh) {
  const byV = new Uint8Array(mesh.P.length / 3);
  for (let t = 0; t < mesh.T.length / 3; t++) for (let j = 0; j < 3; j++) byV[mesh.T[t * 3 + j]] = mesh.C[t];
  return packPieceCompact(mesh, (i) => PALETTE[byV[i]]);
}

// ---- her guns, as the owner modelled them ------------------------------------------
// Each is put in the frame of its mounting: the pivot at the origin, the foot
// of what trains at y = 0, the bore along +z. What elevates -- the barrels and
// what carries them -- is lifted off on to a cradle about its trunnions,
// turned down level if it was modelled laid up; what is left trains.
function gunPiece(file, { map, turn, trunnion, elev = 0, cradle = () => false, muzzles, holes = 0.5 }) {
  const raw = readGlb(ASSET(file));
  const P = [], N = [], src = [];
  for (let i = 0; i < raw.pos.length; i += 3) {
    P.push(...map(raw.pos[i], raw.pos[i + 1], raw.pos[i + 2]));
    N.push(...turn(raw.nrm[i], raw.nrm[i + 1], raw.nrm[i + 2]));
    src.push(raw.pos[i], raw.pos[i + 1], raw.pos[i + 2]);
  }
  const mesh = { P, N, T: Array.from(raw.idx), C: new Array(raw.idx.length / 3).fill(GREY) };
  fixWinding(mesh);
  const lifts = new Uint8Array(mesh.T.length / 3);
  for (let t = 0; t < lifts.length; t++) {
    const c = [0, 1, 2].map((k) => (src[mesh.T[t * 3] * 3 + k] + src[mesh.T[t * 3 + 1] * 3 + k] + src[mesh.T[t * 3 + 2] * 3 + k]) / 3);
    lifts[t] = cradle(...c) ? 1 : 0;
  }
  // Off square at its foot: nothing under it.
  const house = subMesh(mesh, (t) => !lifts[t]);
  splitAlong(house, (x, y) => -y, { drop: true });
  const shut = closeSmallHoles(house, holes);
  for (let t = 0; t < house.T.length / 3; t++) {
    const [nx, ny, nz] = faceNormal(house, house.T[t * 3], house.T[t * 3 + 1], house.T[t * 3 + 2]);
    house.C[t] = ny > 0.9 * Math.hypot(nx, ny, nz) && middle(house, t)[1] < 0.6 ? STEEL : GREY;
  }
  creased(house, 40);
  const guns = subMesh(mesh, (t) => lifts[t] === 1);
  const c = Math.cos(elev), s = Math.sin(elev);
  const [ty, tz] = trunnion;
  for (let i = 0; i < guns.P.length; i += 3) {
    const y = guns.P[i + 1] - ty, z = guns.P[i + 2] - tz;
    guns.P[i + 1] = y * c - z * s; guns.P[i + 2] = y * s + z * c;
    const ny = guns.N[i + 1], nz = guns.N[i + 2];
    guns.N[i + 1] = ny * c - nz * s; guns.N[i + 2] = ny * s + nz * c;
  }
  if (guns.T.length) { closeSmallHoles(guns, holes); creased(guns, 40); }
  let roof = 0;
  for (let i = 1; i < house.P.length; i += 3) roof = Math.max(roof, house.P[i]);
  // Each muzzle at the far end of its barrel.
  const muz = muzzles.map(([x, y]) => {
    let tip = 0;
    for (let i = 0; i < guns.P.length; i += 3) {
      if (Math.hypot(guns.P[i] - x, guns.P[i + 1] - y) < 0.6) tip = Math.max(tip, guns.P[i + 2]);
    }
    return [+x.toFixed(3), +y.toFixed(3), +tip.toFixed(3)];
  });
  console.log(`${file}: ${shut.n} holes closed; house ${house.T.length / 3} triangles, ${roof.toFixed(2)} m high; cradle ${guns.T.length / 3} `
    + `triangles about trunnions ${ty.toFixed(2)} m up, ${tz.toFixed(2)} m ahead; muzzles ${muz.map((q) => q.join(',')).join(' ')}`);
  return { house, guns, trunnion: [0, +ty.toFixed(3), +tz.toFixed(3)], roof: +roof.toFixed(3), muzzles: muz };
}

// Her 13.5-inch Mk V twin: the owner's model, barrels along -x laid level at
// z = +-0.0942 and y = 0.1035, the gunhouse's face at x = -0.17, its pivot
// x = 0.185, its foot at y = 0.035 (the drum under it is her barbette, built
// in tiger.js); at MAIN_SCALE.
const S = MAIN_SCALE;
const MAIN = gunPiece('tiger-135.glb', {
  map: (x, y, z) => [z * S, (y - 0.035) * S, -(x - 0.185) * S],
  turn: (x, y, z) => [z, y, -x],
  trunnion: [(0.1035 - 0.035) * S, -(-0.12 - 0.185) * S],
  cradle: (x, y, z) => x < -0.165 && [-1, 1].some((sz) => Math.hypot(z - sz * 0.0942, y - 0.1035) < 0.05),
  muzzles: [-1, 1].map((sz) => [sz * 0.0942 * S, 0]),
});

// Her QF 3-inch 20 cwt on its pedestal: the owner's model, at 2.5 m a unit,
// its barrel laid up 44.8 degrees along -x about trunnions at (0.27, -0.09),
// its pivot x = 0.285, its foot y = -0.95.
const AS = 2.5, AEL = 0.782;
const AA = gunPiece('tiger-3in.glb', {
  map: (x, y, z) => [z * AS, (y + 0.95) * AS, -(x - 0.285) * AS],
  turn: (x, y, z) => [z, y, -x],
  trunnion: [(-0.09 + 0.95) * AS, -(0.27 - 0.285) * AS],
  elev: AEL,
  cradle: (x, y, z) => {
    // Along the bore from the trunnions, and off it.
    const dx = -Math.cos(AEL), dy = Math.sin(AEL);
    const u = (x - 0.27) * dx + (y + 0.09) * dy;
    // The model's bore drifts a few hundredths off straight towards its
    // muzzle; the axis is bent with it.
    const c = 0.019 - 0.033 * Math.max(0, u);
    const off = Math.hypot((x - 0.27) - u * dx - c, (y + 0.09) - u * dy - c, z);
    return u > -0.4 && off < (u > 0.4 ? 0.115 : 0.09);
  },
  muzzles: [[0, 0]],
});

// Her 6-inch Mk VII, which the model drew only as a barrel out of a blister:
// made here. What trains is its mantlet, a ball in the back of the
// embrasure, and the barrel out of it -- 45 calibres, tapering, with the
// swell at its muzzle; the casemate is her own side.
const CASEMATE_GUN = (() => {
  const P = [], N = [], T = [], C = [];
  const trunnion = [0, 0.5, 0];
  // The mantlet: a ball of plate.
  const R = 0.42, NU = 16, NV = 10;
  const base = 0;
  for (let j = 0; j <= NV; j++) {
    const v = (j / NV) * Math.PI;
    for (let i = 0; i < NU; i++) {
      const u = (i / NU) * Math.PI * 2;
      const nx = Math.sin(v) * Math.cos(u), ny = Math.cos(v), nz = Math.sin(v) * Math.sin(u);
      P.push(nx * R, trunnion[1] + ny * R, nz * R); N.push(nx, ny, nz);
    }
  }
  for (let j = 0; j < NV; j++) for (let i = 0; i < NU; i++) {
    const a = base + j * NU + i, b = base + j * NU + (i + 1) % NU, c = a + NU, d = b + NU;
    T.push(a, b, c, b, d, c); C.push(GREY, GREY);
  }
  const house = { P, N, T, C };
  fixWinding(house);
  // The barrel, in the cradle's frame: its breech in the mantlet.
  const bP = [], bN = [], bT = [], bC = [];
  const ring = 14;
  const prof = [[-0.3, 0.2], [0.35, 0.2], [0.4, 0.165], [4.6, 0.125], [5.9, 0.115], [6.1, 0.14], [6.55, 0.14], [6.6, 0.1]];
  for (const [z, r] of prof) {
    for (let i = 0; i < ring; i++) {
      const a = (i / ring) * Math.PI * 2;
      bP.push(Math.cos(a) * r, Math.sin(a) * r, z); bN.push(Math.cos(a), Math.sin(a), 0);
    }
  }
  for (let k = 0; k + 1 < prof.length; k++) for (let i = 0; i < ring; i++) {
    const a = k * ring + i, b = k * ring + (i + 1) % ring, c = a + ring, d = b + ring;
    bT.push(a, c, b, b, c, d); bC.push(GREY, GREY);
  }
  // Its bore, dark, and its breech closed.
  for (const [k, z, dark] of [[0, prof[0][0], false], [prof.length - 1, prof[prof.length - 1][0], true]]) {
    const ctr = bP.length / 3;
    bP.push(0, 0, z); bN.push(0, 0, k ? 1 : -1);
    for (let i = 0; i < ring; i++) {
      const a = k * ring + i, b = k * ring + (i + 1) % ring;
      if (k) bT.push(ctr, a, b); else bT.push(ctr, b, a);
      bC.push(dark ? BOOT : GREY);
    }
  }
  const guns = { P: bP, N: bN, T: bT, C: bC };
  fixWinding(guns);
  creased(guns, 40);
  return { house, guns, trunnion, roof: trunnion[1] + R, muzzles: [[0, 0, 6.6]] };
})();

if (process.env.STAGE === 'guns') {
  const { writeGlb } = await import('./sculpt-source.mjs');
  const dir = process.env.PIECES || '.';
  for (const [name, g] of Object.entries({ main: MAIN, aa: AA, cas: CASEMATE_GUN })) {
    const all = { P: [...g.house.P], N: [...g.house.N], T: [...g.house.T], C: [...g.house.C] };
    if (g.guns.T.length) append(all, { P: g.guns.P.map((v, i) => v + g.trunnion[i % 3]), N: g.guns.N, T: g.guns.T, C: g.guns.C });
    await dump(path.join(dir, `${name}-all.glb`), all);
  }
  process.exit(0);
}

// ---- where her guns stand ----------------------------------------------------------
// Each turret on a barbette of its own, standing over her deck round it as
// the model's does -- A's low, so B's barrels clear its roof; its barbette's
// radius the gun's drum's.
const BARBETTE_R = +(0.36 * S).toFixed(2);
for (const t of TURRETS) {
  t.deck = t.seat;
  t.seat = +(t.deck + t.lift).toFixed(3);
  t.r = BARBETTE_R;
}
// B superfires over A: her barrels must clear A's roof trained fore and aft.
{
  const A = TURRETS.find((t) => t.name === 'A'), B = TURRETS.find((t) => t.name === 'B');
  const clear = B.seat + MAIN.trunnion[1] - 0.6 - (A.seat + MAIN.roof);
  console.log(`B's barrels ${clear.toFixed(2)} m over A's roof`);
  if (clear < 0.2) throw new Error('B does not clear A');
}
export const AA_MOUNTS = AA_SEATS.flatMap((s) => [
  { name: s.name, x: s.x, z: s.z, y: s.yPort },
  { name: s.name, x: -s.x, z: s.z, y: s.yStbd },
]);

// Her four submerged 21-inch tubes, a pair either beam: forward of A's
// barbette and abaft X's, each to a sluice door in her side under her
// waterline.
export const TUBES = [
  { z: 80.0, y: -3.0 },
  { z: -80.0, y: -3.0 },
].flatMap(({ z, y }) => [1, -1].map((sg) => ({ x: sg * 1.5, y, z, angle: sg * Math.PI / 2 })));

// ---- her lines, as the model has them --------------------------------------------
const LINES = measureLines(m, st, { z0: -106.9963, dz: 1, nz: 214, y0: -10.5, dy: 0.5, ny: 56 }, deckY(0, 0));

// Her four screws, which turn (tiger.js): two wing, forward, and two inner
// abaft them, each on a shaft run forward and up into her bottom and carried
// by an A-bracket just forward of its boss, its legs to her bottom either
// side. Clear of her skeg and of her rudder, and of each other.
const shaftEntry = (x, y, z) => {
  // Up along the shaft, rising forward, until it is inside her.
  const RISE = 0.025;
  for (let d = 0; d < 40; d += 0.25) {
    const zz = z + d, yy = y + d * RISE, b = bottomAt(x, zz);
    if (!Number.isNaN(b) && yy > b + 0.35) return { z: +zz.toFixed(2), y: +yy.toFixed(2) };
  }
  throw new Error(`the shaft from ${x}, ${z} never meets her`);
};
export const SCREWS = [
  { x: 3.0, y: -7.95, z: -85.9, r: 2.0, wing: true },
  { x: 2.2, y: -7.3, z: -89.0, r: 1.6 },
].flatMap((s) => [1, -1].map((sg) => {
  const x = sg * s.x;
  const into = shaftEntry(x, s.y, s.z);
  // The A-bracket, 1.6 m forward of the boss: a leg up and in, a leg up and
  // out, each to her bottom.
  const bz = s.z + 1.6, by = s.y + 1.6 * 0.025;
  const legs = [-0.55, 0.55].map((lean) => {
    let lx = x, ly = by;
    for (let k = 0; k < 80; k++) {
      lx += Math.sin(lean) * 0.1 * sg; ly += Math.cos(lean) * 0.1;
      if (ly > bottomAt(lx, bz) + 0.3) break;
    }
    return [+x.toFixed(3), +by.toFixed(3), +bz.toFixed(3), +lx.toFixed(3), +ly.toFixed(3), +bz.toFixed(3)];
  });
  return { ...s, x, into, legs };
}));
console.log('her screws:', SCREWS.map((s) => `${s.x}/${s.z}@${s.y} shaft to ${s.into.z}`).join(' '));

// ---- slice, pack and write ------------------------------------------------------------
// Her plating (0), her planked decks (1), and what stands on her deck (2),
// which is drawn from both sides.
const surfaceOf = (t) => (m.C[t] === DECK ? 1 : t < soft.length && soft[t] ? 2 : 0);
const packed = pack(m, col, uvArr, { buckets: 64, length: REAL_LOA, surfaceOf, compact: true, kinds: 3 });
console.log('buckets', packed.buckets, 'tris', packed.tris);
const b64 = packed.blob.toString('base64');
console.log('packed hull', packed.blob.length, 'bytes ->', b64.length, 'base64 chars');
const piece = (g) => ({
  trunnion: g.trunnion, muzzles: g.muzzles, roof: g.roof,
  house: packPiece(g.house).toString('base64'), guns: g.guns.T.length ? packPiece(g.guns).toString('base64') : null,
});
const r6 = (v) => +v.toFixed(6);
const mounts = {
  turrets: TURRETS.map(({ name, x, z, rest, seat, deck: d, r }) => ({ name, x, z, rest: r6(rest), seat, deck: d, r })),
  casemates: CASEMATES,
  aa: AA_MOUNTS,
  tubes: TUBES,
};
writeFileSync(OUT_DATA,
  `// Generated by build/prepare-tiger-hull.mjs from the owner's models of HMS Tiger.\n`
  + `// Do not hand-edit -- regenerate from the source assets instead.\n`
  + `export const TIGER_HULL_B64 = ${JSON.stringify(b64)};\n`
  + `// Her surface height, in centimetres, every ${HM.step} m: see tigerSurfaceY.\n`
  + `export const TIGER_SURFACE = ${JSON.stringify({ ...HM, b64: heightBytes(hm).toString('base64') })};\n`
  + `// Her 13.5-inch twin, her QF 3-inch and her 6-inch, each in the frame of its\n`
  + `// mounting.\n`
  + `export const TIGER_GUNS = ${JSON.stringify({ main: piece(MAIN), aa: piece(AA), cas: piece(CASEMATE_GUN) })};\n`
  + `// Where her turrets, her casemates, her 3-inch and her tubes are.\n`
  + `export const TIGER_MOUNTS = ${JSON.stringify(mounts)};\n`
  + `// Her four screws, on the ends of her shafts.\n`
  + `export const TIGER_SCREWS = ${JSON.stringify(SCREWS)};\n`
  + `// Her lines as the model has them: keel, the deck over her insides, and\n`
  + `// her half-breadth at every half metre of height, a metre at a time.\n`
  + `export const TIGER_LINES = ${JSON.stringify(LINES)};\n`);
console.log('wrote', OUT_DATA);
