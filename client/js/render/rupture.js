// A ship blown apart by her own magazine.
//
// Not her plating peeled off a length of her with her insides left standing
// in the gap: a magazine does not take the skin off a ship, it takes the ship
// apart. What is drawn is three pieces of her, each the whole model torn at
// one or both ends along the same wandering tear (see sever.js), so they fit
// tooth for tooth at the moment she goes and then do not:
//
//   the length over the magazine, torn out at both ends and heaved up -- a
//   few feet off a destroyer's handful of five-inch rounds, several metres
//   off a battleship's main magazine -- and falling back, broken, into the
//   sea: a thousand tons of hull does not fly;
//
//   the turrets and mountings that stood on it, not thrown whole like toys
//   but wrecked: the gunhouse crumpled and dented and lifted only a little
//   before it drops back, the barrels bent and the fittings torn off it and
//   thrown higher, tumbling -- and anything small gone altogether, into the
//   shower of scrap that debris.js throws;
//
//   and what is left of her either side, parting, their broken ends dropping
//   into the sea and their far ends coming up, while the battle settles what
//   is left of her the way it already was.
//
// And no length of a hull stands on end and stays in one piece: past
// thirty-five degrees by the head or the stern it is a girder with one end in
// the air, and it snaps. A whole ship going down that steep breaks in two
// (`how.snap`: the battle says where), and so does any piece of one blown apart.
// The end that was in the air falls back into the sea; the other goes on down.
//
// How hard is not a number made up for the effect. It is how much ammunition
// was stowed in that magazine (`tons`, off the wire; see detonate in sim.js),
// and the same tonnage sizes the fireball, the column and the splash.

import * as THREE from '../../../vendor/three.module.js';
import { cutUniforms, cutTree, copyOf, disposeCut, cloneMaterial, trimQueue, trimSome, trimLater, uncut, recopy } from './sever.js';
import { BREAK_TRIM } from '../../../shared/sim.js';
import { inWater, pieceMaterial } from './toss.js';

const G = 9.81;
const TMP = new THREE.Vector3();
const TMPQ = new THREE.Quaternion();
const TMPE = new THREE.Euler();
const TMPM = new THREE.Matrix4();
const TMPN = new THREE.Matrix4();

/** How hard a magazine of `tons` goes: about 0.3 for a destroyer's, 1 for a battleship's. */
export function blastPower(tons) {
  return THREE.MathUtils.clamp(Math.cbrt(Math.max(1, tons || 0)) / 10, 0.18, 1.4);
}

/**
 * The same shape with every triangle its own three corners, straight off the
 * arrays (three's own does it a component at a time).
 */
function unshared(geo) {
  if (!geo.index) {
    const out = geo.clone();
    out.deleteAttribute('normal');
    return out;
  }
  const idx = geo.index.array;
  const out = new THREE.BufferGeometry();
  for (const name of Object.keys(geo.attributes)) {
    const a = geo.attributes[name];
    // Its normals are worked out again once it is bent, so they are not carried.
    if (name === 'normal' || a.isInterleavedBufferAttribute || !a.array) continue;
    const k = a.itemSize, src = a.array;
    const arr = new src.constructor(idx.length * k);
    for (let i = 0; i < idx.length; i++) {
      const s0 = idx[i] * k;
      for (let q = 0; q < k; q++) arr[i * k + q] = src[s0 + q];
    }
    out.setAttribute(name, new THREE.BufferAttribute(arr, k, a.normalized));
  }
  return out;
}

/**
 * A coarser copy of a very fine piece: every corner snapped to a grid a
 * twentieth of its size, and whatever triangles that collapses dropped. A
 * scrap of armour tumbling into the sea does not need the forty thousand
 * triangles its gunhouse was sculpted with, and tearing that many up in one
 * frame was a hitch of its own.
 */
const FINE = 1200;
function coarsen(g) {
  const A = g.attributes.position.array;
  const n = A.length / 9;
  if (n <= FINE) return g;
  const b = boxOf(A);
  const cell = Math.max(b[3] - b[0], b[4] - b[1], b[5] - b[2]) / 20 || 1;
  const keep = new Uint8Array(n);
  let kept = 0;
  const inv = 1 / cell;
  const x0 = b[0], y0 = b[1], z0 = b[2];
  for (let t = 0; t < n; t++) {
    const o = t * 9;
    const ax = Math.round((A[o] - x0) * inv), ay = Math.round((A[o + 1] - y0) * inv), az = Math.round((A[o + 2] - z0) * inv);
    const bx = Math.round((A[o + 3] - x0) * inv), by = Math.round((A[o + 4] - y0) * inv), bz = Math.round((A[o + 5] - z0) * inv);
    const cx = Math.round((A[o + 6] - x0) * inv), cy = Math.round((A[o + 7] - y0) * inv), cz = Math.round((A[o + 8] - z0) * inv);
    A[o] = ax * cell + x0; A[o + 1] = ay * cell + y0; A[o + 2] = az * cell + z0;
    A[o + 3] = bx * cell + x0; A[o + 4] = by * cell + y0; A[o + 5] = bz * cell + z0;
    A[o + 6] = cx * cell + x0; A[o + 7] = cy * cell + y0; A[o + 8] = cz * cell + z0;
    const ab = ax === bx && ay === by && az === bz;
    const bc = bx === cx && by === cy && bz === cz;
    const ac = ax === cx && ay === cy && az === cz;
    if (!ab && !bc && !ac) { keep[t] = 1; kept++; }
  }
  if (kept < 8) return g;
  const out = new THREE.BufferGeometry();
  for (const name of Object.keys(g.attributes)) {
    const a = g.attributes[name];
    const w = a.itemSize * 3, src = a.array;
    const arr = new src.constructor(kept * w);
    let j = 0;
    for (let t = 0; t < n; t++) {
      if (!keep[t]) continue;
      const o = t * w;
      for (let q = 0; q < w; q++) arr[j++] = src[o + q];
    }
    out.setAttribute(name, new THREE.BufferAttribute(arr, a.itemSize, a.normalized));
  }
  g.dispose();
  return out;
}

/** Its box, off the raw positions: [minx, miny, minz, maxx, maxy, maxz]. */
function boxOf(A) {
  let x0 = Infinity, y0 = Infinity, z0 = Infinity, x1 = -Infinity, y1 = -Infinity, z1 = -Infinity;
  for (let i = 0; i < A.length; i += 3) {
    const x = A[i], y = A[i + 1], z = A[i + 2];
    if (x < x0) x0 = x; if (x > x1) x1 = x;
    if (y < y0) y0 = y; if (y > y1) y1 = y;
    if (z < z0) z0 = z; if (z > z1) z1 = z;
  }
  return [x0, y0, z0, x1, y1, z1];
}

/**
 * Flat normals, a facet at a time -- torn steel catches the light plane by
 * plane -- and its bounding sphere, both straight off the arrays.
 */
function finishShape(g) {
  const A = g.attributes.position.array;
  const N = new Float32Array(A.length);
  for (let o = 0; o + 8 < A.length; o += 9) {
    const ax = A[o + 3] - A[o], ay = A[o + 4] - A[o + 1], az = A[o + 5] - A[o + 2];
    const bx = A[o + 6] - A[o], by = A[o + 7] - A[o + 1], bz = A[o + 8] - A[o + 2];
    let nx = ay * bz - az * by, ny = az * bx - ax * bz, nz = ax * by - ay * bx;
    const l = Math.sqrt(nx * nx + ny * ny + nz * nz) || 1;
    nx /= l; ny /= l; nz /= l;
    for (let k = 0; k < 9; k += 3) { N[o + k] = nx; N[o + k + 1] = ny; N[o + k + 2] = nz; }
  }
  g.setAttribute('normal', new THREE.BufferAttribute(N, 3));
  const b = boxOf(A);
  const c = new THREE.Vector3((b[0] + b[3]) / 2, (b[1] + b[4]) / 2, (b[2] + b[5]) / 2);
  let r2 = 0;
  for (let i = 0; i < A.length; i += 3) {
    const dx = A[i] - c.x, dy = A[i + 1] - c.y, dz = A[i + 2] - c.z;
    const q = dx * dx + dy * dy + dz * dz;
    if (q > r2) r2 = q;
  }
  g.boundingSphere = new THREE.Sphere(c, Math.sqrt(r2));
  g.boundingBox = new THREE.Box3(new THREE.Vector3(b[0], b[1], b[2]), new THREE.Vector3(b[3], b[4], b[5]));
}

/**
 * A wrecked copy of a piece's shape. A long piece -- a barrel, a mast, a
 * boom -- is bent somewhere along it; anything else is crumpled: dented in
 * hard at one or two places and rippled all over, the way plate looks after
 * a blast has been through it.
 */
export function mangle(geo, rnd) {
  // In place: every caller hands over a geometry of its own.
  const g = geo;
  const pos = g.attributes.position;
  if (!pos) return g;
  const A = pos.array;
  const nv = pos.count;
  const B = boxOf(A);
  const bb = { min: { x: B[0], y: B[1], z: B[2] }, max: { x: B[3], y: B[4], z: B[5] } };
  const sx = B[3] - B[0], sy = B[4] - B[1], sz = B[5] - B[2];
  const mx = (B[3] + B[0]) / 2, my = (B[4] + B[1]) / 2, mz = (B[5] + B[2]) / 2;
  const ax = [sx, sy, sz];
  const order = [0, 1, 2].sort((a, b) => ax[b] - ax[a]);
  const L = Math.max(1e-3, ax[order[0]]);
  if (L > 4 * Math.max(1e-3, ax[order[1]])) {
    // Bent: from somewhere along it, the rest of it goes off to one side.
    const long = order[0], side = order[1 + Math.floor(rnd() * 2)];
    const at = 0.25 + rnd() * 0.5;
    const by = (rnd() < 0.5 ? -1 : 1) * (0.25 + rnd() * 0.6) * L * 0.9;
    const lo = [bb.min.x, bb.min.y, bb.min.z][long];
    for (let i = 0; i < nv; i++) {
      const u = (A[i * 3 + long] - lo) / L - at;
      if (u > 0) A[i * 3 + side] += by * u * u;
    }
  } else {
    // Crumpled: one or two hard dents, and a ripple through all of it.
    const dents = [];
    for (let k = 0; k < 1 + Math.floor(rnd() * 2); k++) {
      const r = L * (0.18 + rnd() * 0.25);
      dents.push([bb.min.x + rnd() * sx, bb.min.y + rnd() * sy, bb.min.z + rnd() * sz,
        1 / (r * r), 6.25 * r * r, L * (0.06 + rnd() * 0.1)]);
    }
    const f0 = rnd() * 6, f1 = rnd() * 6, f2 = rnd() * 6;
    const w = (2 + rnd() * 3) / L;
    const amp = L * 0.025;
    for (let i = 0; i < nv; i++) {
      const o = i * 3;
      let x = A[o], y = A[o + 1], z = A[o + 2];
      for (const d of dents) {
        const qx = x - d[0], qy = y - d[1], qz = z - d[2];
        const q2 = qx * qx + qy * qy + qz * qz;
        if (q2 < d[4]) {
          let ux = x - mx, uy = y - my, uz = z - mz;
          const ul = Math.sqrt(ux * ux + uy * uy + uz * uz) || 1;
          const k = d[5] * Math.exp(-q2 * d[3]) / ul;
          x -= ux * k; y -= uy * k; z -= uz * k;
        }
      }
      A[o] = x + amp * Math.sin(y * w * 6.3 + f0) * Math.cos(z * w * 4.1 + f1);
      A[o + 1] = y + amp * Math.sin(z * w * 5.7 + f2) * Math.cos(x * w * 3.3 + f0);
      A[o + 2] = z + amp * Math.sin(x * w * 4.9 + f1) * Math.cos(y * w * 6.1 + f2);
    }
  }
  pos.needsUpdate = true;
  finishShape(g);
  return g;
}

/**
 * A piece torn in two along a plane through it -- and the halves torn again,
 * `depth` times -- so what comes down is fragments of a mounting and not a
 * mounting. Each fragment is a geometry of its own, centred on itself (so it
 * tumbles about its own middle), with where its middle was.
 */
export function tear(geo, rnd, depth) {
  let parts = [coarsen(unshared(geo))];
  for (let d = 0; d < depth; d++) {
    const next = [];
    for (const g of parts) {
      const pos = g.attributes.position;
      const n = pos.count / 3;
      if (n < 8) { next.push(g); continue; }
      const B = boxOf(pos.array);
      const c = new THREE.Vector3((B[0] + B[3]) / 2, (B[1] + B[4]) / 2, (B[2] + B[5]) / 2);
      const nrm = new THREE.Vector3(rnd() - 0.5, (rnd() - 0.5) * 0.6, rnd() - 0.5).normalize();
      const off = (rnd() - 0.5) * 0.3 * Math.hypot(B[3] - B[0], B[4] - B[1], B[5] - B[2]);
      // Which side of the plane each triangle's middle is on, straight off
      // the arrays: a sculpted gunhouse is tens of thousands of triangles.
      const P = pos.array;
      const side = new Uint8Array(n);
      let ones = 0;
      for (let t = 0; t < n; t++) {
        const o = t * 9;
        const x = (P[o] + P[o + 3] + P[o + 6]) / 3 - c.x;
        const y = (P[o + 1] + P[o + 4] + P[o + 7]) / 3 - c.y;
        const z = (P[o + 2] + P[o + 5] + P[o + 8]) / 3 - c.z;
        if (x * nrm.x + y * nrm.y + z * nrm.z > off) { side[t] = 1; ones++; }
      }
      if (ones < 4 || n - ones < 4) { next.push(g); continue; }
      for (const which of [0, 1]) {
        const count = which ? ones : n - ones;
        const out = new THREE.BufferGeometry();
        for (const name of Object.keys(g.attributes)) {
          const a = g.attributes[name];
          if (a.isInterleavedBufferAttribute || !a.array) continue;
          const w = a.itemSize * 3;
          const src = a.array;
          const arr = new src.constructor(count * w);
          let j = 0;
          for (let t = 0; t < n; t++) {
            if (side[t] !== which) continue;
            const o = t * w;
            for (let q = 0; q < w; q++) arr[j++] = src[o + q];
          }
          out.setAttribute(name, new THREE.BufferAttribute(arr, a.itemSize, a.normalized));
        }
        next.push(out);
      }
      if (g !== geo) g.dispose();
    }
    parts = next;
  }
  return parts.map((g) => {
    const A = g.attributes.position.array;
    const B = boxOf(A);
    const at = new THREE.Vector3((B[0] + B[3]) / 2, (B[1] + B[4]) / 2, (B[2] + B[5]) / 2);
    for (let i = 0; i < A.length; i += 3) { A[i] -= at.x; A[i + 1] -= at.y; A[i + 2] -= at.z; }
    // The old normals go: they are worked out afresh, flat, once it is bent.
    g.deleteAttribute('normal');
    return { geo: g, at };
  });
}

/**
 * Nothing glowing on it. Its paint is the paint it had: the ship is drawn in
 * her own colours to the end (see NO_MARKS in scene.js), and a piece thrown
 * off her that came down near-black did not read as a piece of her.
 */
function scorched(mat) {
  const one = (q) => {
    const c = cloneMaterial(q);
    if (c.emissive) c.emissive.setHex(0x000000);
    return c;
  };
  return Array.isArray(mat) ? mat.map(one) : one(mat);
}

/** The two tears are seeded apart so they never run parallel. */
const SEED_AFT = 3.7;
const SEED_FORE = 19.3;

/** How far by the head or the stern a hull stands before it snaps: the battle's own figure. */
export const SNAP = BREAK_TRIM;

const BOX = new THREE.Box3();

/**
 * The mountings that stand on a copy of her, each `{ m, z }`: what has to go
 * with one piece of her or another whole, and never be torn, with the place
 * along her it stands. Read before the copy is put on her, in her own frame.
 *
 * Not everything that moves is one: a carrier's parked aircraft or a stern's
 * whole gear can be one group the length of her, set at her middle, and that is
 * torn where she is like the rest of her.
 */
function mountsOn(piece, len) {
  const out = [];
  for (const m of piece.children) {
    if (!m.userData || !(m.userData.mounting || m.userData.dynamic)) continue;
    let z = m.position.z;
    BOX.setFromObject(m);
    if (!BOX.isEmpty()) {
      if (BOX.max.z - BOX.min.z > Math.max(34, len * 0.2)) continue;
      if (z < BOX.min.z - 0.5 || z > BOX.max.z + 0.5) z = (BOX.min.z + BOX.max.z) / 2;
    }
    out.push({ m, z });
  }
  return out;
}

const smooth = (x) => { const u = Math.min(1, Math.max(0, x)); return u * u * (3 - 2 * u); };
/** How far down by the head a thing is, in the world: the slope of its own fore-and-aft line. */
function pitchOf(o) {
  const e = o.matrixWorld.elements;
  return Math.asin(THREE.MathUtils.clamp(-e[9] / Math.hypot(e[8], e[9], e[10]), -1, 1));
}

/**
 * A sheet of her side, torn off: a bent, dished, ragged plate, her paint on
 * one face and scorched on the other, `w` by `h` metres. Drawn with the same
 * material as every piece torn out of a hull (pieceMaterial in toss.js), so
 * it builds no shader of its own.
 */
function sheetGeo(w, h, rnd) {
  const g = new THREE.BoxGeometry(w, h, Math.max(0.12, Math.min(w, h) * 0.05), 4, 3, 1);
  g.deleteAttribute('uv');
  const A = g.attributes.position.array;
  const bend = (rnd() - 0.5) * 0.9;
  const dish = 0.2 + rnd() * 0.5;
  const f0 = rnd() * 6, f1 = rnd() * 6;
  const col = new Float32Array(A.length);
  const paint = 0.30 + rnd() * 0.12;
  for (let i = 0; i < A.length; i += 3) {
    const x = A[i] / (w / 2), y = A[i + 1] / (h / 2);
    A[i + 2] += bend * x * x * w * 0.45 - dish * (1 - x * x) * (1 - y * y) * Math.min(w, h) * 0.35;
    if (Math.max(Math.abs(x), Math.abs(y)) > 0.6) {
      A[i] *= 0.75 + 0.4 * Math.abs(Math.sin(y * 7 + f0));
      A[i + 1] *= 0.75 + 0.4 * Math.abs(Math.sin(x * 9 + f1));
    }
    // Paint on the face that was outboard, charred and bare steel elsewhere.
    const burnt = A[i + 2] < 0 || rnd() < 0.35;
    const c = burnt ? 0.06 + rnd() * 0.06 : paint * (0.8 + rnd() * 0.3);
    col[i] = c; col[i + 1] = c * (burnt ? 0.9 : 1.02); col[i + 2] = c * (burnt ? 0.8 : 1.06);
  }
  g.setAttribute('color', new THREE.BufferAttribute(col, 3));
  g.computeVertexNormals();
  return g;
}

export class Rupture {
  /**
   * `zc` is the middle of the magazine, metres along her in her own frame;
   * `tons` what was in it; `motion` { v, h } the way she had on her.
   */
  constructor(view, zc, tons, motion = { v: 0, h: 0 }, how = {}) {
    this.view = view;
    // The pieces of her still afloat, or going down: see afloat().
    this.parts = [];
    this.trim = trimQueue();
    if (how.shatter) { this.shatterHer(view, how.shatter, motion); return; }
    const cls = view.cls;
    const len = cls.hull.length;
    const beam = cls.hull.beam;
    this.len = len;
    if (how.snap != null) { this.snapHer(view, how.snap, !!how.late); return; }
    this.power = blastPower(tons);
    const P = this.power;
    this.jag = Math.min(9, 1.5 + beam * 0.16);
    // The length of her that goes: about a beam of her off a destroyer's
    // magazine, two off a battleship's. Never so short the two tears cross,
    // and never up to her ends.
    const hw = THREE.MathUtils.clamp(beam * (0.35 + 0.6 * P), this.jag * 1.3, len * 0.16);
    const lim = len / 2 - this.jag - 4;
    zc = THREE.MathUtils.clamp(zc, -lim + hw, lim - hw);
    this.zc = zc;
    this.z0 = zc - hw;
    this.z1 = zc + hw;
    const z0 = this.z0;
    const z1 = this.z1;

    const group = view.group;
    group.updateMatrixWorld(true);
    const world = group.parent;
    // Her own model is not drawn from here on: the three pieces are. It is
    // still posed by the battle, and the two pieces left afloat ride on it.
    this.hidden = group.children.filter((c) => c !== view.marker && c.visible);
    const inBand = (z) => z >= z0 && z <= z1;
    const make = (U, inside, thrown = null) => {
      const piece = this.copy(view);
      // Her mountings are cut whole: a turret is not torn in half by a tear
      // that wanders through its barbette. Each goes with the length of her it
      // stands on and with no other -- left on both of her ends, a second set
      // of her guns hung in the air off each of them as it leaned. The ones
      // over the magazine are thrown.
      const keep = [];
      for (const { m, z } of mountsOn(piece, len)) {
        piece.remove(m);
        if (!inside(z)) continue;
        if (thrown) thrown.push(m); else keep.push({ m, z });
      }
      cutTree(piece, U, inside, null, this.trim);
      for (const { m } of keep) piece.add(m);
      group.add(piece);
      return { piece, U, thrown, mounts: keep };
    };
    const opts = (o) => ({ seed: SEED_AFT, seed2: SEED_FORE, ...o });
    // Her two ends. The fore piece keeps what is forward of the forward tear,
    // the after piece what is abaft the after one.
    this.fore = make(cutUniforms(z1, 1, this.jag, { deck: view.deckY, seed: SEED_FORE }),
      (z) => z > z1);
    this.aft = make(cutUniforms(z0, -1, this.jag, { deck: view.deckY, seed: SEED_AFT }),
      (z) => z < z0);
    // And the length between them.
    const chunk = make(cutUniforms(z0, 0, this.jag, opts({ deck: view.deckY, z2: z1, band: true })),
      inBand, []);
    this.chunk = chunk;
    Object.assign(this.fore, { lo: z1, hi: null, seedLo: SEED_FORE, end: 1, how: 'lean' });
    Object.assign(this.aft, { lo: null, hi: z0, seedHi: SEED_AFT, end: -1, how: 'lean' });
    this.parts.push(this.fore, this.aft);
    for (const c of this.hidden) c.visible = false;

    // The way she had on her, in the world.
    const vx = Math.sin(motion.h || 0) * (motion.v || 0);
    const vz = Math.cos(motion.h || 0) * (motion.v || 0);
    // Her beam, in the world: what is thrown goes mostly up and a little
    // out to one side or the other.
    const side = new THREE.Vector3(1, 0, 0).applyQuaternion(
      group.getWorldQuaternion(TMPQ)).setY(0).normalize();

    // The chunk is thrown in the world, not on her: it turns about its own
    // middle, at the height of her deck.
    const pivot = new THREE.Object3D();
    group.localToWorld(pivot.position.set(0, cls.hull.draft * 0.2, zc));
    group.getWorldQuaternion(pivot.quaternion);
    world.add(pivot);
    pivot.updateMatrixWorld(true);
    pivot.attach(chunk.piece);
    // How hard it goes up: heaved a metre or two by a small magazine and
    // several by a big one. A thousand tons of hull is not light: it lifts,
    // breaks its back and drops into the sea, it does not fly.
    const up = 1.5 + 7 * Math.pow(P, 1.2);
    const out = (Math.random() - 0.5) * 2 * P;
    this.flyers = [{
      obj: pivot, piece: chunk.piece, U: chunk.U, hull: true, lo: z0, hi: z1,
      vx: vx * 0.5 + side.x * out, vy: up, vz: vz * 0.5 + side.z * out,
      // Turning end over end about her beam, mostly, and a little about her
      // length.
      axis: new THREE.Vector3(1, 0, (Math.random() - 0.5) * 0.6)
        .applyQuaternion(pivot.quaternion).normalize(),
      spin: (Math.random() < 0.5 ? -1 : 1) * (0.03 + 0.12 * P * (0.5 + Math.random())),
      size: hw * 2,
      wet: false,
    }];
    // What stood over it, wrecked: every piece of every mounting on that
    // length of her torn off it, mangled, scorched and thrown -- the heavy
    // gunhouse lifted only a little and dropping straight back, the barrels
    // and fittings higher and tumbling. Anything smaller than an arm's length
    // is gone into the scrap that debris.js throws.
    const fwd = new THREE.Vector3(0, 0, 1).applyQuaternion(pivot.quaternion);
    const seed = { s: Math.floor(Math.random() * 1e9) + 1 };
    const rnd = () => ((seed.s = (seed.s * 16807) % 2147483647) / 2147483647);
    const wpos = new THREE.Vector3(), wq = new THREE.Quaternion(), wsc = new THREE.Vector3();
    const inv = new THREE.Matrix4().copy(world.matrixWorld).invert();
    // Torn up a few at a time over the next frames, inside the fireball:
    // done all at once it was most of a second of one frame.
    this.wreck = { rnd, P, vx, vz, side, fwd, world, todo: [] };
    // The turrets standing over the magazine go up whole: lifted clean off
    // their roller paths by the charges under them, turning over at the top of
    // their climb and coming down into the sea as turrets. (A great many small
    // guns over one magazine: the three biggest of them.)
    const whole = new Set(chunk.thrown.filter((m) => m.visible && !m.userData.gone && m.userData.gunNode).map((m) => {
      const b = new THREE.Box3().setFromObject(m);
      return { m, r: b.isEmpty() ? 0 : b.getSize(TMP).length() };
    }).sort((a, b) => b.r - a.r).slice(0, 3).filter((q, i, l) => q.r > l[0].r * 0.7).map((q) => q.m));
    for (const m of chunk.thrown) {
      // Already gone from her -- down through the deck -- and not there to throw.
      if (!m.visible || m.userData.gone) continue;
      // Where it stood: it was taken off the copy before the copy was put on
      // her, so it is placed on her own frame.
      m.updateMatrix();
      m.matrix.premultiply(group.matrixWorld);
      m.matrix.decompose(m.position, m.quaternion, m.scale);
      m.updateMatrixWorld(true);
      if (whole.has(m)) {
        world.add(m);
        this.throwWhole(m, world, vx, vz, side, 12 + 13 * Math.min(1, P) + Math.random() * 6, 3 + 5 * Math.random());
        continue;
      }
      m.traverse((o) => {
        if (!o.isMesh || o.isInstancedMesh || !o.geometry || !o.visible) return;
        if (!o.geometry.boundingSphere) o.geometry.computeBoundingSphere();
        o.matrixWorld.decompose(wpos, wq, wsc);
        const r = o.geometry.boundingSphere.radius * Math.max(wsc.x, wsc.y, wsc.z);
        if (r < 0.45) return;
        this.wreck.todo.push({ o, r, local: new THREE.Matrix4().multiplyMatrices(inv, o.matrixWorld) });
      });
    }
    this.t = 0;
    // How far her two ends go over and how fast they part: a battleship
    // broken by her main magazine stands both ends up out of the sea.
    this.lean = 0.12 + 0.3 * Math.min(1, P);
    this.apart = 1.2 + 6 * P;
  }

  /** A copy of her, square in her own frame and as she was before any tear, to be cut into a piece. */
  copy(view) {
    const piece = copyOf(view);
    piece.position.set(0, 0, 0);
    piece.quaternion.identity();
    piece.scale.set(1, 1, 1);
    uncut(piece);
    piece.updateMatrixWorld(true);
    return piece;
  }

  /**
   * Her back goes at `at`, metres along her: two pieces, each torn along the
   * one tear, from exactly where she lies. `late` when she parted before
   * anybody here was watching, and there is nothing of it to see but the end.
   */
  snapHer(view, at, late) {
    const len = this.len, half = len / 2;
    const S = view.severed;
    // Only what is left of her, if she has lost a piece already.
    const lo = S && S.keep > 0 ? S.z : null, hi = S && S.keep < 0 ? S.z : null;
    const a = lo ?? -half, b = hi ?? half;
    this.jag = Math.min(9, 1.5 + view.cls.hull.beam * 0.16, (b - a) * 0.06);
    this.power = 0;
    this.t = 0;
    this.lean = this.apart = 0;
    this.flyers = [];
    this.seeds = 0;
    at = THREE.MathUtils.clamp(at, a + (b - a) * 0.2, b - (b - a) * 0.2);
    const group = view.group;
    group.updateMatrixWorld(true);
    this.hidden = group.children.filter((c) => c !== view.marker && c.visible);
    const piece = this.copy(view);
    const part = { piece, lo, hi, seedLo: 0, seedHi: 0, end: 0, how: 'lean' };
    part.U = cutUniforms(0, 0, this.jag, { deck: view.deckY });
    this.lay(part);
    const inside = (z) => z >= a && z <= b;
    const mounts = mountsOn(piece, len);
    for (const { m } of mounts) piece.remove(m);
    cutTree(piece, part.U, inside, null, this.trim);
    part.mounts = [];
    for (const { m, z } of mounts) if (inside(z)) { piece.add(m); part.mounts.push({ m, z }); }
    group.add(piece);
    piece.updateMatrixWorld(true);
    this.parts.push(part);
    for (const c of this.hidden) c.visible = false;
    this.snapPart(part, at, late);
    [this.aft, this.fore] = this.parts;
  }

  /** Put a piece's two ends into its tear: the length of her it is. */
  lay(part) {
    const U = part.U, end = this.len / 2 + this.jag + 10;
    U.uCutBand.value = 1;
    U.uCutZ.value = part.lo ?? -end;
    U.uCutZ2.value = part.hi ?? end;
    U.uCutSeed.value = part.seedLo || 0;
    U.uCutSeed2.value = part.seedHi || 0;
  }

  /** Where a piece of her begins and ends, metres along her. */
  reach(part) { return [part.lo ?? -this.len / 2, part.hi ?? this.len / 2]; }

  /**
   * One piece of her becomes two, torn across at `at`. Whichever half of it was
   * up in the air has nothing holding it there now: it falls back into the sea.
   * The other goes on down.
   */
  snapPart(part, at, late = false) {
    const group = this.view.group;
    const [z0, z1] = this.reach(part);
    const seed = 31.7 + 11.3 * (this.seeds = (this.seeds || 0) + 1);
    // Read off it before it is taken in two: how it lies, and where each half's
    // middle is.
    group.updateWorldMatrix(true, false);
    part.piece.updateWorldMatrix(true, false);
    const pitch = pitchOf(part.piece);
    const mid = (a, b) => {
      const p = TMP.set(0, 0, (a + b) / 2).applyMatrix4(part.piece.matrixWorld);
      const g = group.position, h = group.rotation.y;
      return { y: p.y, along: (p.x - g.x) * Math.sin(h) + (p.z - g.z) * Math.cos(h) };
    };
    const aftAt = mid(z0, at), foreAt = mid(at, z1);
    const mounts = part.mounts;
    const U = cutUniforms(0, 0, this.jag, { deck: this.view.deckY });
    U.uCutInv.value.copy(part.U.uCutInv.value);
    const twin = { piece: recopy(part.piece, U), U, lo: at, hi: part.hi, seedLo: seed, seedHi: part.seedHi };
    // The mountings each half has no deck for go; the copy's stand in the same order.
    const index = mounts.map(({ m }) => part.piece.children.indexOf(m));
    const theirs = index.map((i) => twin.piece.children[i]);
    twin.mounts = [];
    part.mounts = [];
    mounts.forEach((q, i) => {
      if (q.z < at) { part.mounts.push(q); twin.piece.remove(theirs[i]); } else {
        twin.mounts.push({ m: theirs[i], z: q.z }); part.piece.remove(q.m);
      }
    });
    Object.assign(part, { hi: at, seedHi: seed });
    trimLater(twin.piece, U, this.trim || (this.trim = trimQueue()));
    group.add(twin.piece);
    this.parts.splice(this.parts.indexOf(part) + 1, 0, twin);
    for (const p of [part, twin]) {
      this.lay(p);
      const [a, b] = this.reach(p);
      const up = p === (pitch > 0 ? part : twin);
      const from = p === part ? aftAt : foreAt;
      const g0 = group.position.y;
      Object.assign(p, {
        how: 'loose', end: p === part ? -1 : 1, up, t: 0, sign: Math.sign(pitch) || 1,
        a, b, y: from.y, y0: from.y, g0, along: from.along, pitch, pitch0: pitch, vy: 0, w: 0,
        roll: part.piece.rotation.z, rollTo: (Math.random() - 0.5) * 0.24, slammed: late,
        z: from.along,
      });
      // What does not take a tear is drawn on the half it stands on.
      p.piece.traverse((o) => {
        if (!o.material || o.userData.cutMat || !o.visible) return;
        for (let q = o; q && q !== p.piece; q = q.parent) if (q.userData.mounting || q.userData.dynamic) return;
        let z = 0;
        for (let q = o; q && q !== p.piece; q = q.parent) z += q.position.z;
        if (z < a || z > b) o.visible = false;
      });
      if (late) for (let i = 0; i < 1500; i++) this.stepLoose(p, 1 / 30, group);
      this.pose(p, group);
    }
    if (late) return;
    const w = TMP.set(0, 2, at).applyMatrix4(part.piece.matrixWorld);
    this.view.throes.push({ kind: 'break', x: w.x, z: w.z, whole: z1 - z0 > this.len * 0.7, size: 0.4 + (z1 - z0) / 320 });
  }

  /**
   * A piece of her on its own: where it is going, and how it gets there. Falling
   * it falls, no faster than things do; in the sea it is held up, or let down, by
   * how much of it the sea has got into.
   */
  stepLoose(p, dt, group) {
    p.t += dt;
    const g = group.position.y, L = p.b - p.a;
    let y, a;
    if (p.up) {
      // Afloat for a while on the air in it, open end lowest; then as deep as
      // what is left of her has gone.
      const afloat = Math.min(g, -1.2 - this.view.cls.hull.draft * 0.3);
      y = afloat + (g - afloat) * smooth((p.t - 6) / 45) - 1.5 * smooth(p.t / 30);
      a = p.sign * (0.05 + 0.26 * smooth((p.t - 8) / 40));
    } else {
      // Filling from the tear and from where she was hit: down it goes.
      y = Math.min(p.y0, p.y0 + (g - p.g0)) - Math.min(L * 0.4, 0.05 * p.t * p.t);
      a = p.sign * (0.5 - 0.12 * smooth(p.t / 25));
      if (this.view.going && this.view.going.rest) y = Math.max(y, g - 4);
    }
    // How hard the sea takes hold of it, and lets go.
    const k = p.up ? 0.9 : 0.5, sink = p.up ? 0.62 : 1;
    p.vy += THREE.MathUtils.clamp(k * k * (y - p.y) - 2 * sink * k * p.vy, -G, G * 0.6) * dt;
    p.y += p.vy * dt;
    p.w += THREE.MathUtils.clamp(k * k * (a - p.pitch) - 2 * sink * k * p.w, -0.6, 0.6) * dt;
    p.pitch = THREE.MathUtils.clamp(p.pitch + p.w * dt, -SNAP, SNAP);
    p.roll += (p.rollTo - p.roll) * (1 - Math.exp(-dt / 12));
    // Lying flatter it reaches further along, so its torn end is kept clear of the other's.
    p.along = p.z + p.end * (L / 2 * (Math.cos(p.pitch) - Math.cos(p.pitch0))
      + Math.min(this.len * 0.05, 2.5 * (1 - Math.exp(-p.t / 1.5)) + p.t * 0.35));
    // Down into the sea with a crash: the far end of it, which came furthest.
    if (p.up && !p.slammed && p.vy < 0 && Math.abs(p.pitch) < 0.16) {
      p.slammed = true;
      const s = p.along + p.end * L * 0.3, h = group.rotation.y;
      this.view.throes.push({ kind: 'slam', x: group.position.x + Math.sin(h) * s, z: group.position.z + Math.cos(h) * s,
        size: 0.25 + L / 160 });
    }
  }

  /** Put a loose piece where it lies: a place in the world, kept on her because she is what is drawn. */
  pose(p, group) {
    const h = group.rotation.y, at = (p.a + p.b) / 2;
    const q = p.piece;
    TMPE.set(p.pitch, h, group.rotation.z + p.roll, 'YXZ');
    TMPM.makeRotationFromEuler(TMPE);
    TMP.set(0, 0, at).applyMatrix4(TMPM);
    TMPM.setPosition(group.position.x + Math.sin(h) * p.along - TMP.x, p.y - TMP.y,
      group.position.z + Math.cos(h) * p.along - TMP.z);
    TMPM.premultiply(TMPN.copy(group.matrix).invert());
    TMPM.decompose(q.position, q.quaternion, q.scale);
    q.updateMatrixWorld(true);
    p.U.uCutInv.value.copy(q.matrixWorld).invert();
  }

  /**
   * The piece of her that a point `z` metres along her is on, to be placed by;
   * null where there is nothing left of her to stand it on.
   */
  pieceAt(z) {
    for (const p of this.parts) {
      const [a, b] = this.reach(p);
      if (z >= a && z <= b) return p.piece;
    }
    const half = this.len / 2;
    for (const f of this.flyers) if (f.U && z >= (f.lo ?? -half) && z <= (f.hi ?? half)) return f.piece;
    return null;
  }

  /** Run `fn` with her drawn as she was built, for finding where things are on her. */
  asBuilt(fn) {
    const own = this.parts.map((p) => p.piece);
    for (const o of own) o.visible = false;
    for (const c of this.hidden) c.visible = true;
    try { return fn(); } finally {
      for (const c of this.hidden) c.visible = false;
      for (const o of own) o.visible = true;
    }
  }

  /**
   * A mounting thrown whole: hung about its own middle in the world and
   * given `up` metres a second upward and `out` over the side along `side`.
   */
  throwWhole(m, world, vx, vz, side, up, out) {
    m.updateMatrixWorld(true);
    const b = new THREE.Box3().setFromObject(m);
    const c = b.isEmpty() ? m.position.clone() : b.getCenter(new THREE.Vector3());
    const r = b.isEmpty() ? 3 : b.getSize(new THREE.Vector3()).length() / 2;
    const pivot = new THREE.Object3D();
    pivot.position.copy(c);
    world.add(pivot);
    pivot.updateMatrixWorld(true);
    pivot.attach(m);
    // Its guns down and askew in the cradle, and its lights out.
    const node = m.userData && m.userData.gunNode;
    if (node && node !== m) {
      node.rotation.x = 0.2 + Math.random() * 0.3;
      node.rotation.z = (Math.random() - 0.5) * 0.3;
    }
    m.traverse((o) => {
      if (!o.isMesh || !o.material) return;
      o.material = scorched(o.material);
      o.userData.cutMat = true;
    });
    const dir = Math.random() < 0.5 ? -1 : 1;
    this.flyers.push({
      obj: pivot, hull: r > 3.5,
      vx: vx * 0.5 + side.x * out * dir,
      vy: up,
      vz: vz * 0.5 + side.z * out * dir,
      axis: new THREE.Vector3(side.x, (Math.random() - 0.5) * 0.5, side.z).normalize(),
      // Turning over slowly, as a thousand tons does.
      spin: (Math.random() < 0.5 ? -1 : 1) * (r > 3.5 ? 0.2 + Math.random() * 0.35 : 0.4 + Math.random() * 0.6),
      size: Math.min(14, 2 + r),
      foot: Math.max(1, r * 0.6),
      // Burning as it goes up: see BattleScene.trailThrown.
      hot: 2.5 + Math.random() * 2,
      wet: false,
    });
  }

  /**
   * Taken apart by an atomic burst at `from` ({ x, z } in the world).
   *
   * Her whole length is the chunk: torn across in two to four places along
   * the same wandering tear the magazine uses, each piece of her its own copy
   * of her model and each thrown in the world -- away from the burst, rolled
   * over by it, and dropping into the sea to go down on its own. Every
   * mounting on her is torn off: her main turrets whole, everything else in
   * fragments with the scrap.
   */
  shatterHer(view, from, motion) {
    const cls = view.cls;
    const len = cls.hull.length;
    const beam = cls.hull.beam;
    const half = len / 2;
    this.len = len;
    // How close in she was, 0 at the edge of what takes a ship apart and 1
    // inside the fireball (see shatter in scene.js). Out at the edge she is
    // broken and pushed bodily away; in close she is blown to pieces -- torn
    // across in more places, her pieces thrown up and over, her guns hurled
    // off her and her plating stripped off her in sheets.
    const F = THREE.MathUtils.clamp(from.force ?? 0, 0, 1);
    this.power = 1.4 + 1.1 * F;
    const P = this.power;
    this.jag = Math.min(9, 1.5 + beam * 0.16);
    this.fore = null;
    this.aft = null;
    this.flyers = [];
    this.t = 0;
    this.lean = this.apart = 0;
    const group = view.group;
    group.updateMatrixWorld(true);
    const world = group.parent;
    this.hidden = group.children.filter((c) => c !== view.marker && c.visible);

    // Where she is torn across: evenly along her, give or take.
    const n = (len > 200 ? 4 : len > 120 ? 3 : len > 60 ? 2 : 1) + Math.round(F * (len > 60 ? 2 : 1));
    const cuts = [];
    for (let k = 1; k <= n; k++) {
      const z = -half + (len * k) / (n + 1) + (Math.random() - 0.5) * len / (n + 1) * 0.5;
      cuts.push(THREE.MathUtils.clamp(z, -half + this.jag + 4, half - this.jag - 4));
    }
    cuts.sort((a, b) => a - b);
    const seeds = cuts.map((_, k) => 3.7 + k * 11.3);

    // Away from the burst, in the world.
    group.getWorldPosition(TMP);
    const away = new THREE.Vector3(TMP.x - from.x, 0, TMP.z - from.z);
    if (away.lengthSq() < 1) away.set(Math.random() - 0.5, 0, Math.random() - 0.5);
    away.normalize();
    const along = new THREE.Vector3(-away.z, 0, away.x);
    const vx = Math.sin(motion.h || 0) * (motion.v || 0);
    const vz = Math.cos(motion.h || 0) * (motion.v || 0);

    const mounts = [];
    // Each piece of her drawn with only its own length of her model (see
    // trimToCut), worked out a little a frame from the next one on.
    const trim = this.trim;
    for (let k = 0; k <= n; k++) {
      const lo = k === 0 ? null : cuts[k - 1];
      const hi = k === n ? null : cuts[k];
      let U, inside;
      if (lo === null) { U = cutUniforms(hi, -1, this.jag, { deck: view.deckY, seed: seeds[k] }); inside = (z) => z <= hi; }
      else if (hi === null) { U = cutUniforms(lo, 1, this.jag, { deck: view.deckY, seed: seeds[k - 1] }); inside = (z) => z >= lo; }
      else {
        U = cutUniforms(lo, 0, this.jag, { deck: view.deckY, seed: seeds[k - 1], z2: hi, seed2: seeds[k], band: true });
        inside = (z) => z >= lo && z <= hi;
      }
      const piece = this.copy(view);
      for (const { m, z } of mountsOn(piece, len)) {
        piece.remove(m);
        // Each mounting is taken once, off the piece of her it stood on.
        if (inside(z) && m.visible && !m.userData.gone) mounts.push(m);
      }
      cutTree(piece, U, inside, null, trim);
      group.add(piece);
      const zc = ((lo === null ? -half : lo) + (hi === null ? half : hi)) / 2;
      const pivot = new THREE.Object3D();
      group.localToWorld(pivot.position.set(0, cls.hull.draft * 0.2, zc));
      group.getWorldQuaternion(pivot.quaternion);
      world.add(pivot);
      pivot.updateMatrixWorld(true);
      pivot.attach(piece);
      // Thrown away from it, the nearer end of her harder; up a little, not
      // much -- a thousand tons of hull is heaved, not flown -- and rolled
      // over away from it, end over end a little.
      // Pushed bodily away by the wave of the burst, not thrown: a few metres
      // a second, and the water takes it off them.
      // Close in, the fireball's own shock: the pieces of her are thrown up
      // and out, end over end.
      const out = (2 + Math.random() * 4) * (1 + F * 5);
      const slide = (Math.random() - 0.5) * 2 * (1 + F * 4);
      const axis = new THREE.Vector3(along.x, 0, along.z)
        .add(new THREE.Vector3((Math.random() - 0.5) * (0.8 + F), (Math.random() - 0.5) * (0.4 + F), (Math.random() - 0.5) * (0.8 + F)))
        .normalize();
      this.flyers.push({
        obj: pivot, piece, U, hull: true, lo, hi,
        vx: vx * 0.3 + away.x * out + along.x * slide,
        vy: (0.8 + Math.random() * 2.2) * (1 + F * 5),
        vz: vz * 0.3 + away.z * out + along.z * slide,
        axis,
        // Rolled over away from it, slowly, and going on rolling as she fills.
        spin: (Math.random() < 0.5 ? -1 : 1) * (0.05 + Math.random() * 0.12) * (1 + F * 6),
        size: Math.max(8, (hi === null ? half : hi) - (lo === null ? -half : lo)),
        sink: 0.9 + Math.random() * 0.8,
        wet: false,
      });
    }
    for (const c of this.hidden) c.visible = false;

    // Her mountings: the main turrets thrown whole, the rest torn up.
    const seed = { s: Math.floor(Math.random() * 1e9) + 1 };
    const rnd = () => ((seed.s = (seed.s * 16807) % 2147483647) / 2147483647);
    const wpos = new THREE.Vector3(), wq = new THREE.Quaternion(), wsc = new THREE.Vector3();
    const inv = new THREE.Matrix4().copy(world.matrixWorld).invert();
    this.wreck = { rnd, P, vx, vz, side: away, fwd: along, world, todo: [] };
    const mains = new Set(view.turrets.map((t) => `${t.position.x.toFixed(2)},${t.position.z.toFixed(2)}`));
    for (const m of mounts) {
      // Still in her own frame here, where her turrets stand.
      const main = mains.has(`${m.position.x.toFixed(2)},${m.position.z.toFixed(2)}`);
      m.updateMatrix();
      m.matrix.premultiply(group.matrixWorld);
      m.matrix.decompose(m.position, m.quaternion, m.scale);
      m.updateMatrixWorld(true);
      if (main || (m.userData.gunNode && rnd() < 0.35)) {
        world.add(m);
        this.throwWhole(m, world, vx, vz, away, (6 + rnd() * 8) * (1 + F * 1.5), (4 + rnd() * 8) * (rnd() < 0.8 ? 1 : -1) * (1 + F));
        continue;
      }
      m.traverse((o) => {
        if (!o.isMesh || o.isInstancedMesh || !o.geometry || !o.visible) return;
        if (!o.geometry.boundingSphere) o.geometry.computeBoundingSphere();
        o.matrixWorld.decompose(wpos, wq, wsc);
        const r = o.geometry.boundingSphere.radius * Math.max(wsc.x, wsc.y, wsc.z);
        if (r < 0.45) return;
        this.wreck.todo.push({ o, r, local: new THREE.Matrix4().multiplyMatrices(inv, o.matrixWorld) });
      });
    }
    // And her plating, stripped off her in sheets and flung: the nearer the
    // burst, the more of her.
    const sheets = Math.min(70, Math.round((6 + len * 0.16) * F * F + (F > 0 ? 4 : 0)));
    const deck = from.deck || beam * 0.35;
    for (let i = 0; i < sheets; i++) {
      const w = 1.2 + rnd() * (2 + beam * 0.12);
      const h = 0.8 + rnd() * (1.5 + beam * 0.08);
      const mesh = new THREE.Mesh(sheetGeo(w, h, rnd), pieceMaterial());
      mesh.userData.ownGeo = true;
      const side = rnd() < 0.5 ? -1 : 1;
      group.localToWorld(mesh.position.set(side * beam * 0.5 * rnd(), deck * rnd(), (rnd() - 0.5) * len * 0.95));
      mesh.quaternion.setFromEuler(new THREE.Euler(rnd() * 6.3, rnd() * 6.3, rnd() * 6.3));
      world.add(mesh);
      const up = 6 + rnd() * (10 + 26 * F);
      const outv = (4 + rnd() * (8 + 26 * F));
      const lat = (rnd() - 0.5) * (6 + 18 * F);
      this.flyers.push({
        obj: mesh, hull: false,
        vx: vx * 0.5 + away.x * outv + along.x * lat,
        vy: up,
        vz: vz * 0.5 + away.z * outv + along.z * lat,
        axis: new THREE.Vector3(rnd() - 0.5, rnd() - 0.5, rnd() - 0.5).normalize(),
        spin: 1.2 + rnd() * 4,
        size: Math.min(8, 1 + Math.max(w, h)),
        foot: 0.3,
        wet: false,
      });
    }
  }

  /**
   * Tear up what is waiting, until `budget` milliseconds have gone (or
   * `atMost` pieces): each mounting part torn into fragments, mangled,
   * scorched and thrown -- the heavy part of a mounting (a gunhouse, a
   * shield) torn in two and barely lifted, what was fixed to it torn smaller
   * and thrown higher, spinning.
   */
  tearSome(budget, atMost = Infinity) {
    const W = this.wreck;
    if (!W || !W.todo.length) return;
    const t0 = performance.now();
    const { rnd, P, vx, vz, side, fwd, world } = W;
    let n = 0;
    while (W.todo.length && n < atMost && performance.now() - t0 < budget) {
      const { o, r, local } = W.todo.shift();
      n++;
      const heavy = r > 2.5;
      for (const fr of tear(o.geometry, rnd, heavy ? 1 : r > 1.2 ? 2 : 1)) {
        const geo = mangle(fr.geo, rnd);
        const piece = new THREE.Mesh(geo, scorched(o.material));
        piece.userData.cutMat = true;
        piece.userData.ownGeo = true;
        local.decompose(piece.position, piece.quaternion, piece.scale);
        // Placed where its own middle was.
        piece.position.add(fr.at.clone().multiply(piece.scale).applyQuaternion(piece.quaternion));
        world.add(piece);
        const tup = heavy ? 1.5 + (3 + 6 * P) * rnd() : 4 + (6 + 14 * P) * rnd();
        const tout = (rnd() - 0.5) * (heavy ? 3 + 4 * P : 6 + 14 * P);
        const along = (rnd() - 0.5) * (heavy ? 2 : 4 + 10 * P);
        this.flyers.push({
          obj: piece, hull: false,
          vx: vx * 0.5 + side.x * tout + fwd.x * along,
          vy: tup,
          vz: vz * 0.5 + side.z * tout + fwd.z * along,
          axis: new THREE.Vector3(rnd() - 0.5, rnd() - 0.5, rnd() - 0.5).normalize(),
          spin: heavy ? 0.2 + rnd() * 0.5 : 0.8 + rnd() * 2,
          size: Math.min(12, 1.5 + r),
          foot: Math.max(0.4, r * 0.5),
          wet: false,
        });
      }
    }
  }

  /**
   * Once a frame, after she is posed. Returns the splashes made this frame,
   * in the world -- { x, z, size, hull } -- for the battle to make water of.
   */
  step(dt) {
    this.t += dt;
    this.tearSome(6);
    if (this.trim && !trimSome(this.trim, 1.5)) this.trim = null;
    const t = this.t;
    const splashes = [];
    // Her two ends, hinged at their broken ends: the broken end goes down
    // into the sea and the far end comes up, and the two of them part. Too far
    // up, and that end of her snaps in its turn.
    const group = this.view.group;
    group.updateWorldMatrix(true, false);
    const lean = this.lean * smooth(t / 9) + Math.min(0.25, t * 0.004);
    const gap = this.apart * (1 - Math.exp(-t / 3)) + t * 0.15;
    for (const part of [...this.parts]) {
      if (part.how === 'loose') { this.stepLoose(part, dt, group); this.pose(part, group); continue; }
      const { end } = part, at = end > 0 ? part.lo : part.hi;
      const p = part.piece;
      // Rotation about her beam at the broken end: positive puts +z down, so
      // the fore piece turns the other way to lift its stem.
      const set = (a) => {
        p.rotation.set(a, 0, end * 0.04 * smooth(t / 12));
        // Put back so the broken end stays where it was, parting from the other.
        TMP.set(0, 0, at).applyEuler(p.rotation);
        p.position.set(0, -smooth(t / 6) * 1.5, at + end * gap - TMP.z);
        p.position.y -= TMP.y;
        p.updateMatrixWorld(true);
        return pitchOf(p);
      };
      const tilt = set(-end * lean), over = Math.abs(tilt) - SNAP;
      if (over > 0) {
        const [a, b] = this.reach(part);
        // A stub of her is all one lump: it stays where a hull would snap.
        if (b - a < Math.max(14, this.len * 0.16)) set(-end * lean - Math.sign(tilt) * over * (Math.cos(group.rotation.z) < 0 ? -1 : 1));
        else if (t > 1.5) { this.snapPart(part, a + (b - a) * (0.42 + 0.16 * Math.random())); continue; }
      }
      part.U.uCutInv.value.copy(p.matrixWorld).invert();
    }
    // What was thrown.
    for (let i = this.flyers.length - 1; i >= 0; i--) {
      const f = this.flyers[i];
      const o = f.obj;
      if (!f.wet) {
        f.vy -= G * dt;
        // Air does not slow a turret much, but it slows the scraps round it.
        f.vx *= Math.exp(-dt * 0.08);
        f.vz *= Math.exp(-dt * 0.08);
      } else {
        // In the water: going on in at the pace it hit it, the sea taking
        // its way off it, and down at the pace that much steel sinks (see
        // toss.js). A hull piece fills and goes slowly, still rolling.
        if (f.U) {
          const k = Math.exp(-dt * 0.9);
          f.vx *= k; f.vz *= k;
          f.vy += (-(f.sink ?? 1.4) - f.vy) * (1 - Math.exp(-dt * 0.8));
          f.spin *= Math.exp(-dt * 0.35);
        } else inWater(f, dt, f.sink ?? (2.5 + (f.hull ? 1.5 : 3)));
      }
      o.position.x += f.vx * dt;
      o.position.y += f.vy * dt;
      o.position.z += f.vz * dt;
      o.quaternion.premultiply(TMPQ.setFromAxisAngle(f.axis, f.spin * dt));
      // In the water when its lowest point is, not its middle: a turret
      // does not hang above the sea with its keel in it.
      if (!f.wet && f.vy < 0 && o.position.y - (f.U ? 0 : (f.foot ?? 0.5)) < 0.5) {
        f.wet = true;
        splashes.push({ x: o.position.x, z: o.position.z, size: f.size, hull: f.hull, fall: -f.vy });
      }
      o.updateMatrixWorld(true);
      if (f.U) f.U.uCutInv.value.copy(f.piece.matrixWorld).invert();
      if (f.wet && o.position.y < -(f.hull ? 40 + this.len * 0.1 : 30)) {
        this.drop(f);
        this.flyers.splice(i, 1);
      }
    }
    return splashes;
  }

  drop(f) {
    if (f.obj.parent) f.obj.parent.remove(f.obj);
    disposeCut(f.obj);
    // A wrecked piece has its own mangled shape to give back.
    if (f.obj.userData.ownGeo && f.obj.geometry) f.obj.geometry.dispose();
  }

  dispose() {
    this.trim = null;
    for (const f of this.flyers) this.drop(f);
    this.flyers.length = 0;
    for (const part of this.parts) {
      if (part.piece.parent) part.piece.parent.remove(part.piece);
      disposeCut(part.piece);
    }
    this.parts.length = 0;
    this.fore = this.aft = null;
  }
}
