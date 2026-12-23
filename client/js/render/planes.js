// The squadrons in the air.
//
// A flight used to be one aeroplane made of seven boxes, and the same seven
// boxes whether it was four Wildcats or four Avengers. Now it is the aircraft:
// the same models that sit on the Enterprise's deck, in flight trim with the
// wheels up and the wing spread, and there are as many of them in the air as
// the flight actually has.
//
// Drawing a hundred and eighty separate meshes per aeroplane sixty times over
// is not possible, so each type is built once, welded into a single geometry
// with one group per material, and drawn as an instanced batch. One draw call
// per type, however many are up.
//
// They fly in formation because that is how they went: a section of four is a
// leader and a wingman stepped down and back, and another pair outside them.
// It reads as a squadron rather than as a queue of markers, and it is what
// makes a strike look like a strike coming in.

import { HungStores } from './airStores.js';
import * as THREE from '../../../vendor/three.module.js';
import { sendUsed } from './sent.js';
import { SLOTS, slotAt } from '../../../shared/formation.js';
import { CUT_BITS, sectionGone } from '../../../shared/airframe.js';
import {
  wildcat, arado, kingfisher, besson, loire, walrus, kor1, ro43, cxiw,
  jake, mitchell, f18, e2d, sh60, ka27, seafire, firefly, f35, rafale, nh90, su33, mig29k, su25, ka52, a5m, b4y, val, tenzan, corsair, d373, ln401, pl7, re2001, re2001g, muzzlesOf, dressPlane,
} from './planekit.js';
import {
  ZERO, ZERO_SEGS, zeroGeometries, zeroMaterial, zeroSegOf,
} from './zeroModel.js';
import {
  SUISEI, SUISEI_SEGS, SUISEI_WELLS, suiseiGeometries, suiseiMaterial, suiseiSegOf, suiseiRest, suiseiHinge,
} from './suiseiModel.js';
import {
  B5N, B5N_SEGS, b5nGeometries, b5nMaterial, b5nSegOf, b5nRest, b5nHinge,
} from './b5nModel.js';
import {
  BF109, BF109_SEGS, bf109Geometries, bf109Material, bf109SegOf, bf109Rest, bf109Hinge,
} from './bf109Model.js';
import {
  JU87, JU87_SEGS, ju87Geometries, ju87Material, ju87SegOf, ju87Rest, ju87Hinge,
} from './ju87Model.js';
import {
  HELLCAT, HELLCAT_SEGS, hellcatGeometries, hellcatMaterial, hellcatSegOf, hellcatRest, hellcatHinge,
} from './hellcatModel.js';
import {
  CORSAIR, CORSAIR_SEGS, corsairGeometries, corsairMaterial, corsairSegOf, corsairRest, corsairHinge,
} from './corsairModel.js';
import {
  VAL, VAL_SEGS, valGeometries, valMaterial, valSegOf, valRest, valHinge,
} from './valModel.js';
import {
  DAUNTLESS, DAUNTLESS_SEGS, dauntlessGeometries, dauntlessMaterial, dauntlessSegOf, dauntlessRest,
  dauntlessHinge,
} from './dauntlessModel.js';
import {
  AVENGER, AVENGER_SEGS, avengerGeometries, avengerMaterial, avengerSegOf, avengerRest, avengerHinge,
} from './avengerModel.js';
import {
  DEVASTATOR, DEVASTATOR_SEGS, devastatorGeometries, devastatorMaterial, devastatorSegOf, devastatorRest,
  devastatorHinge,
} from './devastatorModel.js';

/**
 * Flatten a built model into one geometry with a material group per material.
 *
 * The models are written as a few hundred boxes and cylinders because that is
 * how you write a readable aeroplane. This is what makes them affordable.
 */
/**
 * How many holes are cut in the whole sky at once: sixteen in each of five
 * hundred and twelve aeroplanes, which is more machines than a battle puts up.
 */
export const HOLE_MAX = 512 * 16;

/**
 * Unpack a hole report off the wire.
 *
 * Five integers a hole, packed in `protocol.js`: which part, where on it in
 * fiftieths, and how big in twentieths of a metre.
 */
export function unpackHoles(hl) {
  if (!hl || !hl.length) return null;
  const out = [];
  for (let i = 0; i + 4 < hl.length; i += 5) {
    out.push({
      k: HOLE_PARTS[hl[i]] || 'body',
      x: hl[i + 1] / 50, y: hl[i + 2] / 50, z: hl[i + 3] / 50,
      r: hl[i + 4] / 20,
    });
  }
  return out.length ? out : null;
}

/** The part keys in the order the wire packs them; see shared/airframe.js. */
const HOLE_PARTS = ['engine', 'tanks', 'wings', 'tail', 'crew', 'body'];

export function weld(group, about = null) {
  group.updateMatrixWorld(true);
  const mats = [];
  const buckets = new Map();
  const m = new THREE.Matrix4();
  const nm = new THREE.Matrix3();
  const v = new THREE.Vector3();
  // A model that can fold its wings has both states built into it and shows
  // one of them. Welding walks the tree rather than the picture, so without
  // this an Avenger came out of here with two sets of wings -- the spread
  // pair she is flying on and the stowed pair lying along her sides.
  const shown = (o) => {
    for (let n = o; n && n !== group.parent; n = n.parent) if (n.visible === false) return false;
    return true;
  };
  // A model painted at every point (the owner's B-29) keeps its paint: the
  // colours go through with the points. Everything else has none and is
  // welded without them, as it always was.
  let painted = false;
  group.traverse((o) => { if (o.isMesh && o.geometry?.attributes.color && shown(o)) painted = true; });
  // And one drawn with her own texture (the Hosho's A5M and B4Y) keeps her
  // place on it, point by point; anything welded with her that has none is
  // put at the corner of it.
  let textured = false;
  group.traverse((o) => { if (o.isMesh && shown(o) && [].concat(o.material)[0]?.userData?.textured) textured = true; });
  group.traverse((o) => {
    if (!o.isMesh || !o.geometry || !o.geometry.attributes.position) return;
    if (!shown(o)) return;
    const list = Array.isArray(o.material) ? o.material : [o.material];
    const mat = list[0];
    let b = buckets.get(mat);
    if (!b) {
      b = { pos: [], nor: [], col: [], uv: [], idx: [], slot: mats.length };
      mats.push(mat);
      buckets.set(mat, b);
    }
    const geo = o.geometry;
    const pos = geo.attributes.position;
    const nor = geo.attributes.normal;
    if (painted) {
      const col = geo.attributes.color;
      for (let i = 0; i < pos.count; i++) {
        if (col) b.col.push(col.getX(i), col.getY(i), col.getZ(i));
        else b.col.push(1, 1, 1);
      }
    }
    if (textured) {
      const uv = mat?.userData?.textured ? geo.attributes.uv : null;
      for (let i = 0; i < pos.count; i++) {
        if (uv) b.uv.push(uv.getX(i), uv.getY(i));
        else b.uv.push(0, 0);
      }
    }
    m.copy(o.matrixWorld);
    // A moving part is welded about its own hinge rather than about the
    // aeroplane's datum, so the batch that draws it can turn it.
    if (about) m.premultiply(about);
    nm.getNormalMatrix(m);
    const base = b.pos.length / 3;
    for (let i = 0; i < pos.count; i++) {
      v.fromBufferAttribute(pos, i).applyMatrix4(m);
      b.pos.push(v.x, v.y, v.z);
      if (nor) {
        v.fromBufferAttribute(nor, i).applyMatrix3(nm).normalize();
        b.nor.push(v.x, v.y, v.z);
      } else b.nor.push(0, 1, 0);
    }
    const index = geo.getIndex();
    if (index) for (let i = 0; i < index.count; i++) b.idx.push(base + index.getX(i));
    else for (let i = 0; i < pos.count; i++) b.idx.push(base + i);
  });

  const pos = [];
  const nor = [];
  const col = [];
  const uvs = [];
  const idx = [];
  const groups = [];
  for (const b of buckets.values()) {
    const start = idx.length;
    const off = pos.length / 3;
    for (let i = 0; i < b.pos.length; i++) pos.push(b.pos[i]);
    for (let i = 0; i < b.nor.length; i++) nor.push(b.nor[i]);
    for (let i = 0; i < b.col.length; i++) col.push(b.col[i]);
    for (let i = 0; i < b.uv.length; i++) uvs.push(b.uv[i]);
    for (const i of b.idx) idx.push(i + off);
    groups.push([start, idx.length - start, b.slot]);
  }
  const geo = new THREE.BufferGeometry();
  geo.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3));
  geo.setAttribute('normal', new THREE.Float32BufferAttribute(nor, 3));
  if (painted) geo.setAttribute('color', new THREE.Float32BufferAttribute(col, 3));
  if (textured) geo.setAttribute('uv', new THREE.Float32BufferAttribute(uvs, 2));
  geo.setIndex(idx);
  for (const [start, count, slot] of groups) geo.addGroup(start, count, slot);
  return { geo, mats };
}

/**
 * Where each type's forward guns are, in her own frame.
 *
 * Filled in by `flightModels` from the models themselves, so it cannot drift
 * out of step with them. Read with `gunsOf`.
 */
const MUZZLES = {
  // The Me 262s' guns are in their noses, off their models (see
  // build/heavy-source.mjs), from her fuselage's centreline: the A-1a's four
  // MK 108s two over two, the U4's one MK 214 out past the tip.
  me262: [[-0.15, 0.1, 5.0], [0.15, 0.1, 5.0], [-0.15, -0.15, 5.0], [0.15, -0.15, 5.0]],
  me262u4: [[0, -0.05, 6.2]],
  // The P-51D's six fifties, three in each wing, off her model's barrels
  // (build/heavy-source.mjs `muzzles`), from her fuselage's centreline.
  p51: [[-2.243, -0.52, 2.051], [-2.042, -0.538, 2.059], [-1.843, -0.549, 2.074],
    [1.93, -0.549, 2.074], [2.128, -0.538, 2.059], [2.329, -0.52, 2.051]],
  // The A-10's GAU-8: the firing barrel on her centreline under her nose,
  // where the model has it.
  a10: [[0.06, 0.97, 8.15]],
};

/**
 * The muzzles of the guns an aeroplane of this type fires forward.
 *
 * A Wildcat answers with four, two in each wing, and a tracer drawn from them
 * leaves the wings -- which is what a fighter's fire looks like and what a
 * burst from the middle of a nose never did. A Kingfisher answers with the one
 * she had. Nothing answers with an empty list: a machine with no gun modelled
 * falls back to her nose so the game never has nowhere to fire from.
 */
export function gunsOf(kind) {
  const m = MUZZLES[kind];
  return (m && m.length) ? m : [[0, 0, 3.2]];
}

/**
 * The pieces an aeroplane can lose, as bits of a mask.
 *
 * A wing shot off at the root takes its outboard panel and its leg with it; a
 * tail shot off takes the tail wheel. `segGone` says which pieces a mask
 * leaves her without, and everything that draws her goes through it.
 */
export const CUT = CUT_BITS;

/**
 * The pieces every type is drawn in: her tailplane in two halves and her
 * fuselage behind the wing as a piece of its own, so either can be shot off
 * her on its own.
 */
export const SEGS = ['body', 'tail', 'wingInL', 'wingInR', 'wingOutL', 'wingOutR', 'tailL', 'tailR', 'aft'];

/** Whether the piece called `name` is gone from an aeroplane with this mask. */
export function segGone(name, cut) {
  if (!cut) return false;
  switch (name) {
    case 'tail': case 'gearT': return (cut & (CUT.tail | CUT.aft)) !== 0;
    case 'tailL': case 'tailR': case 'aft': return sectionGone(name, cut);
    case 'wingInL': case 'gearL': return (cut & CUT.wingInL) !== 0;
    case 'wingInR': case 'gearR': return (cut & CUT.wingInR) !== 0;
    case 'wingOutL': return (cut & (CUT.wingOutL | CUT.wingInL)) !== 0;
    case 'wingOutR': return (cut & (CUT.wingOutR | CUT.wingInR)) !== 0;
    case 'prop': return (cut & CUT.prop) !== 0;
    default: return false;
  }
}

/**
 * Which piece of a built-up model a point is in.
 *
 * The models in the kit are not built in pieces, so they are cut by where
 * each triangle is: the last quarter of her length is her tail, the panel
 * outboard of about three fifths of her semi-span is the part of a wing a
 * burst clips off, and the rest of each wing outboard of her fuselage is the
 * wing. Good enough to lose a wing or a tail by; the Zero is cut where her
 * own structure breaks (see zeroModel.js).
 */
function boxSegOf(box) {
  const half = Math.max(Math.abs(box.min.x), Math.abs(box.max.x));
  const len = box.max.z - box.min.z;
  const tailZ = box.min.z + len * 0.27;
  const bodyW = half * 0.13;
  const fn = (x, y, z) => {
    const ax = Math.abs(x);
    if (z < tailZ) return 'tail';
    if (ax > half * 0.58) return x > 0 ? 'wingOutR' : 'wingOutL';
    if (ax > bodyW) return x > 0 ? 'wingInR' : 'wingInL';
    return 'body';
  };
  const cy = (box.min.y + box.max.y) / 2;
  const cz = (tailZ + box.max.z) / 2;
  fn.breaks = {
    tail: [0, cy, tailZ],
    wingInL: [-bodyW, cy, cz], wingInR: [bodyW, cy, cz],
    wingOutL: [-half * 0.58, cy, cz], wingOutR: [half * 0.58, cy, cz],
    prop: [0, cy, box.max.z],
  };
  return fn;
}

/**
 * Cut one welded geometry into its pieces. Each piece shares the welded
 * buffers and keeps its own triangles, in the same material groups, so a
 * piece is a draw call and no more memory.
 */
/**
 * Which piece each triangle of a welded model goes with, so nothing is left
 * floating when a piece comes off and nothing comes off with a hole in it.
 *
 * Cut triangle by triangle, a part that is its own bit of mesh -- an engine
 * nacelle, the tip of a tailplane, a turret, an aerial, a gun barrel -- was
 * split down whatever line ran through it, and when the piece on one side of
 * the line went the rest of it hung in the air where it had been. So:
 *
 *   - a bit of mesh not joined to anything else (and not big: not the whole
 *     skin) goes whole, with the piece its middle is in;
 *   - in the big joined skin, the cut is by triangle, and then any sliver of
 *     one piece left as an island inside another (a few triangles across the
 *     line) is given to the piece round it.
 *
 * Joined means sharing a corner, by position (a welded model has split its
 * corners for normals and texture seams).
 */
function pieceAssign(geo, segOf) {
  const pos = geo.attributes.position;
  const idx = geo.index;
  const nt = Math.floor(idx.count / 3);
  const box = geo.boundingBox;
  const span = Math.max(1e-3, box.max.x - box.min.x, box.max.z - box.min.z);
  // One id per corner position.
  const ids = new Map();
  const vid = new Int32Array(pos.count);
  for (let v = 0; v < pos.count; v++) {
    const k = `${Math.round(pos.getX(v) * 500)},${Math.round(pos.getY(v) * 500)},${Math.round(pos.getZ(v) * 500)}`;
    let id = ids.get(k);
    if (id === undefined) { id = ids.size; ids.set(k, id); }
    vid[v] = id;
  }
  const nv = ids.size;
  const up = new Int32Array(nv);
  for (let i = 0; i < nv; i++) up[i] = i;
  const find = (x) => { while (up[x] !== x) { up[x] = up[up[x]]; x = up[x]; } return x; };
  const join = (a, b) => { a = find(a); b = find(b); if (a !== b) up[a] = b; };
  const tv = new Int32Array(nt * 3);
  for (let t = 0; t < nt; t++) {
    for (let j = 0; j < 3; j++) tv[t * 3 + j] = vid[idx.getX(t * 3 + j)];
    join(tv[t * 3], tv[t * 3 + 1]);
    join(tv[t * 3], tv[t * 3 + 2]);
  }
  // Each triangle's own piece, area and middle; each bit of mesh's extent.
  const seg = new Uint8Array(nt);
  const comp = new Int32Array(nt);
  const area = new Float32Array(nt);
  const cs = new Map();
  const segIndex = new Map(SEGS.map((n, i) => [n, i]));
  const A = new THREE.Vector3(), B = new THREE.Vector3(), C = new THREE.Vector3();
  for (let t = 0; t < nt; t++) {
    A.fromBufferAttribute(pos, idx.getX(t * 3));
    B.fromBufferAttribute(pos, idx.getX(t * 3 + 1));
    C.fromBufferAttribute(pos, idx.getX(t * 3 + 2));
    const mx = (A.x + B.x + C.x) / 3, my = (A.y + B.y + C.y) / 3, mz = (A.z + B.z + C.z) / 3;
    seg[t] = segIndex.get(segOf(mx, my, mz)) ?? 0;
    B.sub(A); C.sub(A);
    const ar = B.cross(C).length() * 0.5 + 1e-9;
    area[t] = ar;
    const r = find(tv[t * 3]);
    comp[t] = r;
    let c = cs.get(r);
    if (!c) {
      c = { a: 0, x: 0, y: 0, z: 0, lo: [mx, my, mz], hi: [mx, my, mz], mixed: false, s0: seg[t], tris: [] };
      cs.set(r, c);
    }
    c.a += ar; c.x += mx * ar; c.y += my * ar; c.z += mz * ar;
    c.lo[0] = Math.min(c.lo[0], mx); c.lo[1] = Math.min(c.lo[1], my); c.lo[2] = Math.min(c.lo[2], mz);
    c.hi[0] = Math.max(c.hi[0], mx); c.hi[1] = Math.max(c.hi[1], my); c.hi[2] = Math.max(c.hi[2], mz);
    if (seg[t] !== c.s0) c.mixed = true;
    c.tris.push(t);
  }
  // Corner -> triangles, for the slivers below.
  let byV = null;
  const near = (t) => {
    if (!byV) {
      byV = Array.from({ length: nv }, () => []);
      for (let q = 0; q < nt; q++) for (let j = 0; j < 3; j++) byV[tv[q * 3 + j]].push(q);
    }
    const out = new Set();
    for (let j = 0; j < 3; j++) for (const q of byV[tv[t * 3 + j]]) if (q !== t) out.add(q);
    return out;
  };
  const small = [];
  for (const [r, c] of cs) {
    c.size = Math.hypot(c.hi[0] - c.lo[0], c.hi[1] - c.lo[1], c.hi[2] - c.lo[2]);
    if (c.size < span * 0.3) {
      // A bit of mesh of its own: whole, with the piece its middle is in
      // (and then with the piece it is fixed to: see below).
      const s = segIndex.get(segOf(c.x / c.a, c.y / c.a, c.z / c.a)) ?? 0;
      for (const t of c.tris) seg[t] = s;
      c.root = r;
      small.push(c);
      continue;
    }
    if (!c.mixed) continue;
    // The big skin: islands of one piece inside another go to what is round
    // them, twice over (an island's neighbours can themselves be an island).
    for (let pass = 0; pass < 2; pass++) {
      const seen = new Uint8Array(nt);
      const islands = [];
      const best = new Float32Array(SEGS.length);
      for (const t0 of c.tris) {
        if (seen[t0]) continue;
        const s = seg[t0];
        const list = [t0];
        seen[t0] = 1;
        let a = 0;
        for (let k = 0; k < list.length; k++) {
          const t = list[k];
          a += area[t];
          for (const q of near(t)) if (!seen[q] && seg[q] === s && comp[q] === comp[t]) { seen[q] = 1; list.push(q); }
        }
        islands.push({ s, list, a });
        best[s] = Math.max(best[s], a);
      }
      let moved = false;
      for (const isl of islands) {
        if (isl.a >= best[isl.s] * 0.2) continue;
        const votes = new Float32Array(SEGS.length);
        for (const t of isl.list) for (const q of near(t)) if (seg[q] !== isl.s) votes[seg[q]] += area[q];
        let w = -1, wv = 0;
        for (let k = 0; k < votes.length; k++) if (votes[k] > wv) { wv = votes[k]; w = k; }
        if (w < 0) continue;
        for (const t of isl.list) seg[t] = w;
        moved = true;
      }
      if (!moved) break;
    }
  }
  const segArea = new Float64Array(SEGS.length);
  for (let t = 0; t < nt; t++) segArea[seg[t]] += area[t];
  // A bit that is most of its own piece (a tailplane modelled on its own) is
  // that piece, and stays it.
  anchorBits(pos, idx, nt, seg, comp, small.filter((c) => c.a < 0.3 * segArea[seg[c.tris[0]]]), span);
  return seg;
}

/**
 * Her skin with every long triangle cut down until no edge is over `L`: a
 * wing drawn in strips root to tip (the B-29's, the B-52's) had each strip
 * given whole to the inner or the outer panel by its middle, so a panel shot
 * off came away as a comb of strips. Every long edge is halved at its middle,
 * whichever triangle it is in, so neighbours split it alike and no crack
 * opens between them. Returns `geo` itself when nothing is long.
 */
export function splitLong(geo, L) {
  const pos = geo.attributes.position;
  const idx = geo.index;
  if (!idx) return geo;
  const L2 = L * L;
  const d2 = (a, b) => {
    const x = pos.getX(a) - pos.getX(b), y = pos.getY(a) - pos.getY(b), z = pos.getZ(a) - pos.getZ(b);
    return x * x + y * y + z * z;
  };
  let any = false;
  for (let i = 0; i < idx.count && !any; i += 3) {
    const a = idx.getX(i), b = idx.getX(i + 1), c = idx.getX(i + 2);
    if (d2(a, b) > L2 || d2(b, c) > L2 || d2(c, a) > L2) any = true;
  }
  if (!any) return geo;
  const names = Object.keys(geo.attributes);
  const data = {};
  for (const k of names) data[k] = Array.from(geo.attributes[k].array);
  const sizes = Object.fromEntries(names.map((k) => [k, geo.attributes[k].itemSize]));
  const P = data.position;
  let nv = pos.count;
  const mids = new Map();
  const mid = (a, b) => {
    const key = a < b ? a * 4194304 + b : b * 4194304 + a;
    let m = mids.get(key);
    if (m !== undefined) return m;
    m = nv++;
    for (const k of names) {
      const s = sizes[k], arr = data[k];
      for (let j = 0; j < s; j++) arr.push((arr[a * s + j] + arr[b * s + j]) * 0.5);
      if (k === 'normal') {
        const o = m * 3, l = Math.hypot(arr[o], arr[o + 1], arr[o + 2]) || 1;
        arr[o] /= l; arr[o + 1] /= l; arr[o + 2] /= l;
      }
    }
    mids.set(key, m);
    return m;
  };
  const len2 = (a, b) => {
    const x = P[a * 3] - P[b * 3], y = P[a * 3 + 1] - P[b * 3 + 1], z = P[a * 3 + 2] - P[b * 3 + 2];
    return x * x + y * y + z * z;
  };
  const groups = geo.groups.length ? geo.groups : [{ start: 0, count: idx.count, materialIndex: 0 }];
  const out = [];
  const g = new THREE.BufferGeometry();
  for (const gr of groups) {
    const start = out.length;
    for (let i = gr.start; i < gr.start + gr.count; i += 3) {
      const stack = [[idx.getX(i), idx.getX(i + 1), idx.getX(i + 2), 0]];
      while (stack.length) {
        const [a, b, c, depth] = stack.pop();
        const ab = len2(a, b), bc = len2(b, c), ca = len2(c, a);
        const top = Math.max(ab, bc, ca);
        if (top <= L2 || depth > 12) { out.push(a, b, c); continue; }
        // Halve the longest edge (ties broken the same way every time).
        if (ab === top) { const m = mid(a, b); stack.push([a, m, c, depth + 1], [m, b, c, depth + 1]); }
        else if (bc === top) { const m = mid(b, c); stack.push([a, b, m, depth + 1], [a, m, c, depth + 1]); }
        else { const m = mid(c, a); stack.push([a, b, m, depth + 1], [m, b, c, depth + 1]); }
      }
    }
    g.addGroup(start, out.length - start, gr.materialIndex);
  }
  for (const k of names) {
    const src = geo.attributes[k];
    const Arr = src.array.constructor;
    const a = new THREE.BufferAttribute(new Arr(data[k]), sizes[k], src.normalized);
    g.setAttribute(k, a);
  }
  g.setIndex(nv > 65535 ? new THREE.Uint32BufferAttribute(out, 1) : new THREE.Uint16BufferAttribute(out, 1));
  g.computeBoundingBox();
  g.computeBoundingSphere();
  return g;
}

/**
 * Each separate bit of mesh goes with the piece it is fixed to: whatever
 * other mesh its corners touch (within a few centimetres), by how much of it
 * touches each piece. A turret on her fuselage goes with her fuselage, the
 * tip of a tailplane modelled on its own with her tail, a nacelle with the
 * wing it hangs from -- so when that piece comes off it takes them with it,
 * and nothing is left hanging in the air where it was. Twice over, for a bit
 * fixed to another bit (an aerial on a turret).
 */
function anchorBits(pos, idx, nt, seg, comp, small, span) {
  if (!small.length) return;
  const cell = Math.max(0.12, span * 0.006);
  const key = (x, y, z) => `${Math.floor(x / cell)},${Math.floor(y / cell)},${Math.floor(z / cell)}`;
  // Every corner, with the bit it belongs to and a triangle it is in.
  const grid = new Map();
  const P = new THREE.Vector3();
  for (let t = 0; t < nt; t++) {
    for (let j = 0; j < 3; j++) {
      P.fromBufferAttribute(pos, idx.getX(t * 3 + j));
      const k = key(P.x, P.y, P.z);
      let l = grid.get(k);
      if (!l) { l = []; grid.set(k, l); }
      if (l.length < 24) l.push(t);
    }
  }
  const votes = new Float32Array(SEGS.length);
  for (let pass = 0; pass < 2; pass++) {
    for (const c of small) {
      votes.fill(0);
      for (const t of c.tris) {
        for (let j = 0; j < 3; j++) {
          P.fromBufferAttribute(pos, idx.getX(t * 3 + j));
          const cx = Math.floor(P.x / cell), cy = Math.floor(P.y / cell), cz = Math.floor(P.z / cell);
          for (let dx = -1; dx <= 1; dx++) for (let dy = -1; dy <= 1; dy++) for (let dz = -1; dz <= 1; dz++) {
            const l = grid.get(`${cx + dx},${cy + dy},${cz + dz}`);
            if (!l) continue;
            for (const q of l) if (comp[q] !== c.root) votes[seg[q]] += 1;
          }
        }
      }
      let w = -1, wv = 0;
      for (let k = 0; k < votes.length; k++) if (votes[k] > wv) { wv = votes[k]; w = k; }
      if (w >= 0 && w !== seg[c.tris[0]]) for (const t of c.tris) seg[t] = w;
    }
  }
}

/**
 * Any model's own cut, split finer: the halves of her tailplane off her fin,
 * and her fuselage behind the wing off the rest of it. One rule for every
 * model, whoever cut her first, by where each triangle is in her box.
 */
export function refineSegs(segOf, box) {
  const half = Math.max(Math.abs(box.min.x), Math.abs(box.max.x)) || 1;
  const len = (box.max.z - box.min.z) || 1;
  const aftZ = box.min.z + len * 0.42;
  const finW = half * 0.09;
  return (x, y, z) => {
    const k = segOf(x, y, z);
    if (k === 'tail' && Math.abs(x) > finW) return x > 0 ? 'tailR' : 'tailL';
    if (k === 'body' && z < aftZ) return 'aft';
    return k;
  };
}

export function segment(geo, segOf) {
  if (!geo.boundingBox) geo.computeBoundingBox();
  segOf = refineSegs(segOf, geo.boundingBox);
  {
    const b = geo.boundingBox;
    geo = splitLong(geo, Math.max(0.4, Math.max(b.max.x - b.min.x, b.max.z - b.min.z) * 0.03));
  }
  const idx = geo.index;
  const groups = geo.groups.length ? geo.groups : [{ start: 0, count: idx.count, materialIndex: 0 }];
  const seg = pieceAssign(geo, segOf);
  const lists = {};
  for (const name of SEGS) lists[name] = [];
  for (const gr of groups) {
    for (const name of SEGS) lists[name].push({ slot: gr.materialIndex, idx: [] });
    const at = lists.body.length - 1;
    for (let i = gr.start; i < gr.start + gr.count; i += 3) {
      lists[SEGS[seg[i / 3]]][at].idx.push(idx.getX(i), idx.getX(i + 1), idx.getX(i + 2));
    }
  }
  const out = {};
  for (const name of SEGS) {
    const all = [];
    const g = new THREE.BufferGeometry();
    for (const k of Object.keys(geo.attributes)) g.setAttribute(k, geo.attributes[k]);
    for (const { slot, idx: list } of lists[name]) {
      if (!list.length) continue;
      g.addGroup(all.length, list.length, slot);
      for (const v of list) all.push(v);
    }
    if (!all.length) continue;
    g.setIndex(all);
    g.computeBoundingSphere();
    out[name] = g;
  }
  return out;
}

/**
 * Her wingtips, the furthest point of her out each side, and her nose: where
 * her vapour trails and her contrail come off.
 */
function tipsOf(key, geo) {
  if (key === 'zero') return { tips: ZERO.tips, nose: [0, ZERO.prop[1] - 0.2, ZERO.prop[2] - 1.2] };
  if (key === 'suisei') return { tips: SUISEI.tips, nose: [0, SUISEI.prop[1] - 0.2, SUISEI.prop[2] - 1.2] };
  if (key === 'b5n') return { tips: B5N.tips, nose: [0, B5N.prop[1] - 0.2, B5N.prop[2] - 1.2] };
  if (key === 'bf109') return { tips: BF109.tips, nose: [0, BF109.prop[1] - 0.2, BF109.prop[2] - 1.2] };
  if (key === 'ju87c' || key === 'ju87d') return { tips: JU87.tips, nose: [0, JU87.prop[1] - 0.2, JU87.prop[2] - 1.2] };
  if (key === 'hellcat') return { tips: HELLCAT.tips, nose: [0, HELLCAT.prop[1] - 0.2, HELLCAT.prop[2] - 1.2] };
  if (key === 'corsair') return { tips: CORSAIR.tips, nose: [0, CORSAIR.prop[1] - 0.2, CORSAIR.prop[2] - 1.2] };
  if (key === 'val') return { tips: VAL.tips, nose: [0, VAL.prop[1] - 0.2, VAL.prop[2] - 1.2] };
  if (key === 'avenger') return { tips: AVENGER.tips, nose: [0, AVENGER.prop[1] - 0.2, AVENGER.prop[2] - 1.2] };
  if (key === 'dauntless') return { tips: DAUNTLESS.tips, nose: [0, DAUNTLESS.prop[1] - 0.2, DAUNTLESS.prop[2] - 1.2] };
  if (key === 'devastator') return { tips: DEVASTATOR.tips, nose: [0, DEVASTATOR.prop[1] - 0.2, DEVASTATOR.prop[2] - 1.2] };
  const pos = geo.attributes.position;
  let l = null, r = null, front = -Infinity, fy = 0;
  for (let i = 0; i < pos.count; i++) {
    const x = pos.getX(i), y = pos.getY(i), z = pos.getZ(i);
    if (!l || x < l[0]) l = [x, y, z];
    if (!r || x > r[0]) r = [x, y, z];
    if (Math.abs(x) < 0.5 && z > front) { front = z; fy = y; }
  }
  return { tips: [l || [-5, 0, 0], r || [5, 0, 0]], nose: [0, fy, front - 1] };
}

/** The middle of the triangles a geometry actually draws, in its own frame. */
export function centroidOf(geo) {
  const pos = geo.attributes.position;
  const idx = geo.index;
  const c = new THREE.Vector3();
  if (!idx || !idx.count) return c;
  for (let i = 0; i < idx.count; i++) {
    const v = idx.getX(i);
    c.x += pos.getX(v); c.y += pos.getY(v); c.z += pos.getZ(v);
  }
  return c.multiplyScalar(1 / idx.count);
}

/** The faint smoky ring a turning airscrew is past a few hundred yards. */
function discMaterial() {
  return new THREE.MeshBasicMaterial({
    color: 0x6f7a86, transparent: true, opacity: 0.085,
    side: THREE.DoubleSide, depthWrite: false,
  });
}

/**
 * A sculpt's airscrew, about its own hub, with the disc a turning one is past
 * a few hundred yards welded into it as its own group -- the same as every
 * other type's (see flightModels below).
 */
function withDisc(blades, radius) {
  const ring = new THREE.RingGeometry(radius * 0.3, radius * 0.99, 28, 1).translate(0, 0, 0.12);
  const prop = new THREE.BufferGeometry();
  const bp = blades.attributes.position, bn = blades.attributes.normal, bc = blades.attributes.color;
  const rp = ring.attributes.position;
  const nb = bp.count, nr = rp.count;
  const pos = new Float32Array((nb + nr) * 3);
  const nor = new Float32Array((nb + nr) * 3);
  const col = new Uint8Array((nb + nr) * 3);
  pos.set(bp.array, 0); nor.set(bn.array, 0); col.set(bc.array, 0);
  pos.set(rp.array, nb * 3);
  for (let i = 0; i < nr; i++) nor[(nb + i) * 3 + 2] = 1;
  // A textured airscrew keeps her pictures; the disc has none (green 255).
  if (blades.attributes.uv) {
    const uv = new Float32Array((nb + nr) * 2);
    uv.set(blades.attributes.uv.array, 0);
    for (let i = 0; i < nr; i++) col[(nb + i) * 3 + 1] = 255;
    prop.setAttribute('uv', new THREE.BufferAttribute(uv, 2));
  }
  const idx = Array.from(blades.index.array);
  const bi = idx.length;
  for (let i = 0; i < ring.index.count; i++) idx.push(nb + ring.index.getX(i));
  prop.setAttribute('position', new THREE.BufferAttribute(pos, 3));
  prop.setAttribute('normal', new THREE.BufferAttribute(nor, 3));
  prop.setAttribute('color', new THREE.BufferAttribute(col, 3, true));
  prop.setIndex(idx);
  prop.addGroup(0, bi, 0);
  prop.addGroup(bi, idx.length - bi, 1);
  return prop;
}

/** Every piece of a sculpt that is skin, in one: what a hole is snapped onto. */
function probeOf(geos, names) {
  const pos = [];
  const idx = [];
  for (const k of names) {
    const g = geos[k];
    const base = pos.length / 3;
    const p = g.attributes.position;
    for (let i = 0; i < p.count; i++) pos.push(p.getX(i), p.getY(i), p.getZ(i));
    for (let i = 0; i < g.index.count; i++) idx.push(base + g.index.getX(i));
  }
  const probe = new THREE.BufferGeometry();
  probe.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3));
  probe.setIndex(idx);
  return probe;
}

/** The Zero: the owner's sculpt, already in her pieces. */
function zeroFlightModel() {
  const geos = zeroGeometries();
  const mat = zeroMaterial();
  const segs = {};
  for (const k of ZERO_SEGS) segs[k] = { geo: geos[k], mats: [mat] };
  // What a hole is snapped onto: every piece of her that is skin, in one.
  const probe = probeOf(geos, ZERO_SEGS);
  // Her airscrew and her legs, each about its own hinge, as the kit's moving
  // parts are.
  const local = (g, at) => {
    const c = g.clone();
    c.translate(-at[0], -at[1], -at[2]);
    return c;
  };
  const parts = [];
  const rot = new THREE.Quaternion();
  // Her airscrew, with the faint disc a turning one is past a few hundred
  // yards welded into it as its own group -- the same as every other type's
  // (see flightModels below).
  parts.push({
    name: 'prop', axis: 'z', open: 0, spin: true,
    at: new THREE.Vector3().fromArray(ZERO.prop), rot,
    geo: withDisc(local(geos.prop, ZERO.prop), ZERO.propR), mats: [mat, discMaterial()],
  });
  for (const k of ['gearL', 'gearR', 'gearT']) {
    const spec = ZERO[k];
    parts.push({
      name: k, axis: spec.axis, open: spec.up, gear: true, tuck: spec.tuck || 0,
      slide: spec.slide || 0,
      at: new THREE.Vector3().fromArray(spec.at), rot,
      geo: local(geos[k], spec.at), mats: [mat],
    });
  }
  const segOf = zeroSegOf;
  segOf.breaks = ZERO.breaks;
  return { segs, parts, probe, segOf, cy: 1.65, geo: probe, mats: [mat] };
}

/**
 * The Suisei, in her pieces, with everything of her that moves on its own
 * hinge -- her airscrew, her bomb doors, the bomb on its crutch, the gunner's
 * gun, her three legs (and the wells they leave open) and her dive brakes.
 */
function suiseiFlightModel() {
  const geos = suiseiGeometries();
  const mat = suiseiMaterial();
  const segs = {};
  for (const k of SUISEI_SEGS) segs[k] = { geo: geos[k], mats: [mat] };
  const probe = probeOf(geos, SUISEI_SEGS);
  const at = (k) => new THREE.Vector3().fromArray(suiseiHinge(k));
  const parts = [{
    name: 'prop', axis: 'z', open: 0, spin: true, at: at('prop'), rot: suiseiRest('prop'),
    geo: withDisc(geos.prop, SUISEI.propR), mats: [mat, discMaterial()],
  }];
  for (const k of ['bayPort', 'bayStbd']) {
    parts.push({
      name: k, axis: 'z', open: SUISEI[k].open, at: at(k), rot: suiseiRest(k),
      geo: geos[k], mats: [mat],
    });
  }
  parts.push({ name: 'store', axis: 'z', open: 0, fall: true, at: at('store'), rot: suiseiRest('store'),
    geo: geos.store, mats: [mat] });
  parts.push({ name: 'gun', axis: 'y', open: 0, turret: true, at: at('gun'), rot: suiseiRest('gun'),
    geo: geos.gun, mats: [mat] });
  for (const k of ['gearL', 'gearR', 'gearT']) {
    const spec = SUISEI[k];
    parts.push({
      name: k, axis: spec.axis, axisV: new THREE.Vector3().fromArray(spec.dir).normalize(), open: spec.up, gear: true,
      at: at(k), rot: suiseiRest(k), geo: geos[k], mats: [mat],
    });
  }
  for (const k of SUISEI_WELLS) {
    parts.push({ name: k, seg: k === 'wellL' ? 'wingInL' : 'wingInR', well: true, gear: true, axis: 'z', open: 0,
      at: new THREE.Vector3(), rot: new THREE.Quaternion(), geo: geos[k], mats: [mat] });
  }
  for (const [k, seg] of [['brakeL', 'wingInL'], ['brakeR', 'wingInR']]) {
    const spec = SUISEI[k];
    const pivot = new THREE.Vector3().fromArray(spec.at);
    const geo = geos[k].clone();
    geo.translate(-pivot.x, -pivot.y, -pivot.z);
    parts.push({
      name: k, seg, brake: true, always: true, axis: 'x', axisV: new THREE.Vector3().fromArray(spec.axis).normalize(),
      open: spec.open, at: pivot, rot: new THREE.Quaternion(), geo, mats: [mat],
    });
  }
  const segOf = suiseiSegOf;
  segOf.breaks = SUISEI.breaks;
  return { segs, parts, probe, segOf, cy: SUISEI.cy, geo: probe, mats: [mat] };
}

/**
 * The B5N: the owner's sculpt, in her pieces, with everything of her that
 * moves on its own hinge -- her airscrew, the fish on its crutch, the
 * gunner's gun and her three legs. The fish hangs outside her, so there are
 * no doors to open: it simply goes.
 */
function b5nFlightModel() {
  const geos = b5nGeometries();
  const mat = b5nMaterial();
  const segs = {};
  for (const k of B5N_SEGS) segs[k] = { geo: geos[k], mats: [mat] };
  const probe = probeOf(geos, B5N_SEGS);
  const at = (k) => new THREE.Vector3().fromArray(b5nHinge(k));
  const parts = [{
    name: 'prop', axis: 'z', open: 0, spin: true, at: at('prop'), rot: b5nRest('prop'),
    geo: withDisc(geos.prop, B5N.propR), mats: [mat, discMaterial()],
  }];
  parts.push({ name: 'store', axis: 'z', open: 0, fall: true, at: at('store'), rot: b5nRest('store'),
    geo: geos.store, mats: [mat] });
  parts.push({ name: 'gun', axis: 'y', open: 0, turret: true, at: at('gun'), rot: b5nRest('gun'),
    geo: geos.gun, mats: [mat] });
  for (const k of ['gearL', 'gearR', 'gearT']) {
    const spec = B5N[k];
    parts.push({
      name: k, axis: spec.axis, open: spec.up, gear: true, tuck: spec.tuck || 0,
      slide: spec.slide || 0,
      at: at(k), rot: b5nRest(k), geo: geos[k], mats: [mat],
    });
  }
  const segOf = b5nSegOf;
  segOf.breaks = B5N.breaks;
  return { segs, parts, probe, segOf, cy: B5N.cy, geo: probe, mats: [mat] };
}

/**
 * The Bf 109T: the owner's sculpt, in her pieces, with her airscrew and her
 * two main legs on their own hinges. Her tail wheel never came up.
 */
function bf109FlightModel() {
  const geos = bf109Geometries();
  const mat = bf109Material();
  const segs = {};
  for (const k of BF109_SEGS) segs[k] = { geo: geos[k], mats: [mat] };
  const probe = probeOf(geos, BF109_SEGS);
  const at = (k) => new THREE.Vector3().fromArray(bf109Hinge(k));
  const parts = [{
    name: 'prop', axis: 'z', open: 0, spin: true, at: at('prop'), rot: bf109Rest('prop'),
    geo: withDisc(geos.prop, BF109.propR), mats: [mat, discMaterial()],
  }];
  for (const k of ['gearL', 'gearR']) {
    const spec = BF109[k];
    parts.push({
      name: k, axis: spec.axis, open: spec.up, gear: true, tuck: spec.tuck || 0, slide: 0,
      at: at(k), rot: bf109Rest(k), geo: geos[k], mats: [mat],
    });
  }
  const segOf = bf109SegOf;
  segOf.breaks = BF109.breaks;
  return { segs, parts, probe, segOf, cy: BF109.cy, geo: probe, mats: [mat] };
}

/**
 * Dive brakes, hung on a sculpt's own wing.
 *
 * The sculpts have their wings in one skin with nothing cut out of it, so the
 * brakes are made here: a thin plate per panel per surface, laid along the
 * trailing edge or under the wing where the type had them, found off the
 * panel's own points so they sit on the wing she actually has -- its taper,
 * its dihedral and its sweep. Each swings on a hinge along its own edge, which
 * is not quite square to her centreline once the wing has dihedral and taper,
 * so the hinge carries its own axis.
 *
 * `plates` says where each plate goes, as fractions of the local chord
 * forward of the trailing edge: from `a` to `b`, on the `lo` or `hi` surface
 * and `drop` below it, hinged at `h`, and swung `open` radians when the
 * brakes are all the way out, in `color` if it is not the colour of the
 * underside. `always` is a brake that is part of her shape
 * shut as well as open -- a Stuka's slats hang under her wing all the time.
 */
function brakeParts(geos, panels, plates, mat) {
  // The trailing and leading edges of a panel at a station across it, and
  // the height of its skin above and below at a point on its chord -- found
  // by putting a line straight down through the panel, because a sculpt's
  // points are where her curves are and not on any grid.
  const edges = (geo, x) => {
    const p = geo.attributes.position;
    let te = Infinity, le = -Infinity, y = 0;
    for (let i = 0; i < p.count; i++) {
      if (Math.abs(p.getX(i) - x) > 0.14) continue;
      const z = p.getZ(i);
      if (z < te) { te = z; y = p.getY(i); }
      if (z > le) le = z;
    }
    return Number.isFinite(te) ? { te, le, y } : null;
  };
  const ray = new THREE.Raycaster();
  const down = new THREE.Vector3(0, -1, 0);
  const probe = new Map();
  const skin = (geo, x, z, side, fallback) => {
    let mesh = probe.get(geo);
    if (!mesh) {
      mesh = new THREE.Mesh(geo, new THREE.MeshBasicMaterial({ side: THREE.DoubleSide }));
      probe.set(geo, mesh);
    }
    // A little in from the very edge, where a line can miss the skin.
    for (const dz of [0, 0.04, -0.04, 0.1]) {
      ray.set(new THREE.Vector3(x, 60, z + dz), down);
      const hits = ray.intersectObject(mesh);
      if (hits.length) return side === 'hi' ? hits[0].point.y : hits[hits.length - 1].point.y;
    }
    return fallback;
  };
  const parts = [];
  for (const panel of panels) {
    for (const side of [-1, 1]) {
      const seg = `${panel.seg}${side < 0 ? 'L' : 'R'}`;
      const geo = geos[seg];
      if (!geo) continue;
      const xs = [panel.x[0] * side, panel.x[1] * side].sort((u, v) => u - v);
      const st = xs.map((x) => ({ x, e: edges(geo, x) }));
      if (st.some((q) => !q.e)) continue;
      for (const pl of plates) {
        // The plate's four corners, inboard and outboard, fore and aft, and
        // its hinge line, all on her own skin.
        const at = (q, f) => {
          const c = q.e.le - q.e.te;
          const z = q.e.te + f * c;
          return new THREE.Vector3(q.x, skin(geo, q.x, z, pl.side, q.e.y) - (pl.drop || 0), z);
        };
        const A = st.map((q) => at(q, pl.a));
        const B = st.map((q) => at(q, pl.b));
        const H = st.map((q) => at(q, pl.h));
        const pivot = H[0].clone();
        const axis = H[1].clone().sub(H[0]).normalize();
        // Thickness, off the plate's own face.
        const n = new THREE.Vector3().crossVectors(axis, B[0].clone().sub(A[0])).normalize()
          .multiplyScalar(pl.side === 'hi' ? 0.022 : -0.022);
        const c = [A[0], A[1], B[1], B[0]].map((v) => v.clone().sub(pivot));
        const d = c.map((v) => v.clone().add(n));
        const quads = [[0, 1, 2, 3], [7, 6, 5, 4], [0, 4, 5, 1], [1, 5, 6, 2], [2, 6, 7, 3], [3, 7, 4, 0]];
        const v = [...c, ...d];
        const pos = [];
        for (const [i, j, k, l] of quads) {
          for (const w of [i, j, k, i, k, l]) pos.push(v[w].x, v[w].y, v[w].z);
        }
        const g = new THREE.BufferGeometry();
        g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3));
        g.computeVertexNormals();
        parts.push({
          name: `brake${parts.length}`, seg, brake: true, always: !!pl.always,
          axis: 'x', axisV: axis, open: pl.open,
          at: pivot, rot: new THREE.Quaternion(), geo: g, mats: [pl.color ? brakeMaterial(pl.color) : mat],
        });
      }
    }
  }
  return parts;
}

/** The metal a dive brake is made of, painted the colour of the wing under it. */
function brakeMaterial(color) {
  return new THREE.MeshStandardMaterial({
    color, roughness: 0.62, metalness: 0.25, side: THREE.DoubleSide,
  });
}

/**
 * Each dive bomber's brakes, as brakeParts lays them out.
 *
 * The SBD's are her split flaps: perforated plates along the trailing edge
 * of her centre section and her outer panels as far as the ailerons, one
 * opening up and one down, which is the shape everybody knows her by. The
 * Suisei's are plates under the wing ahead of her flaps. (The Stuka's are her
 * model's own bars: see ju87FlightModel.)
 */
const BRAKES = {
  dauntless: {
    color: 0x9fa6a9,
    panels: [{ seg: 'wingIn', x: [0.9, 2.3] }, { seg: 'wingOut', x: [2.45, 4.3] }],
    plates: [
      { side: 'lo', a: 0.02, b: 0.24, h: 0.24, open: -1.05 },
      { side: 'hi', a: 0.02, b: 0.24, h: 0.24, open: 1.05, color: 0x55687e },
    ],
  },
};

/**
 * A carrier Stuka: the owner's model, in her pieces, with everything of her
 * that moves on its own hinge -- her airscrew, the gunner's guns, her dive
 * brakes (the model's own slatted bars under her outer wings, turning square
 * to the air), and for the C the SC 500 under her belly and an SC 250 under
 * each wing, which all go together; for the D the torpedo under her keel. Her
 * legs are fixed, and go with her inner panels.
 */
function ju87FlightModel(variant) {
  const geos = ju87Geometries(variant);
  const mat = ju87Material();
  const segs = {};
  for (const k of JU87_SEGS) segs[k] = { geo: geos[k], mats: [mat] };
  const probe = probeOf(geos, JU87_SEGS);
  const at = (k) => new THREE.Vector3().fromArray(ju87Hinge(k));
  const parts = [{
    name: 'prop', axis: 'z', open: 0, spin: true, at: at('prop'), rot: ju87Rest('prop'),
    geo: withDisc(geos.prop, JU87.propR), mats: [mat, discMaterial()],
  }];
  if (variant === 'c') {
    // The bomb under her belly first: it is the one the simulation's bomb is.
    parts.push({ name: 'store', axis: 'z', open: 0, fall: true, at: at('store'), rot: ju87Rest('store'),
      geo: geos.store, mats: [mat] });
    for (const k of ['bombL', 'bombR']) {
      parts.push({ name: k, axis: 'z', open: 0, fall: true, at: at(k), rot: ju87Rest(k), geo: geos[k], mats: [mat] });
    }
  } else {
    parts.push({ name: 'store', axis: 'z', open: 0, fall: true, at: at('fish'), rot: ju87Rest('fish'),
      geo: geos.fish, mats: [mat] });
  }
  parts.push({ name: 'gun', axis: 'y', open: 0, turret: true, at: at('gun'), rot: ju87Rest('gun'),
    geo: geos.gun, mats: [mat] });
  // Her brake bars, each about its own length.
  for (const [k, seg] of [['brakeL', 'wingOutL'], ['brakeR', 'wingOutR']]) {
    const spec = JU87[k];
    const pivot = new THREE.Vector3().fromArray(spec.at);
    const geo = geos[k].clone();
    geo.translate(-pivot.x, -pivot.y, -pivot.z);
    parts.push({
      name: k, seg, brake: true, always: true, axis: 'x', axisV: new THREE.Vector3().fromArray(spec.axis).normalize(),
      open: spec.open, at: pivot, rot: new THREE.Quaternion(), geo, mats: [mat],
    });
  }
  const segOf = ju87SegOf;
  segOf.breaks = JU87.breaks;
  return { segs, parts, probe, segOf, cy: JU87.cy, geo: probe, mats: [mat] };
}

/**
 * The F6F Hellcat: the owner's sculpt, in her pieces, with her airscrew and
 * the three legs built for her on their own hinges -- the mains swinging aft
 * into her wings, the tail wheel up into her.
 */
function hellcatFlightModel() {
  const geos = hellcatGeometries();
  const mat = hellcatMaterial();
  const segs = {};
  for (const k of HELLCAT_SEGS) segs[k] = { geo: geos[k], mats: [mat] };
  const probe = probeOf(geos, HELLCAT_SEGS);
  const at = (k) => new THREE.Vector3().fromArray(hellcatHinge(k));
  const parts = [{
    name: 'prop', axis: 'z', open: 0, spin: true, at: at('prop'), rot: hellcatRest('prop'),
    geo: withDisc(geos.prop, HELLCAT.propR), mats: [mat, discMaterial()],
  }];
  for (const k of ['gearL', 'gearR', 'gearT']) {
    const spec = HELLCAT[k];
    // Her own legs turn about a slant (an axis given as a vector): down off
    // the deck, back up to where the model stows them, and stay drawn there.
    const slant = Array.isArray(spec.axis);
    parts.push({
      name: k, axis: slant ? 'x' : spec.axis, axisV: slant ? new THREE.Vector3().fromArray(spec.axis).normalize() : null,
      open: spec.up, gear: true, stow: !!spec.stow, tuck: spec.tuck || 0, slide: 0,
      at: at(k), rot: hellcatRest(k), geo: geos[k], mats: [mat],
    });
  }
  const segOf = hellcatSegOf;
  segOf.breaks = HELLCAT.breaks;
  return { segs, parts, probe, segOf, cy: HELLCAT.cy, geo: probe, mats: [mat] };
}

/** The F4U Corsair, off the owner's model, in her pieces, her own legs on their hinges. */
function corsairFlightModel() {
  const geos = corsairGeometries();
  const mat = corsairMaterial();
  const segs = {};
  for (const k of CORSAIR_SEGS) segs[k] = { geo: geos[k], mats: [mat] };
  const probe = probeOf(geos, CORSAIR_SEGS);
  const at = (k) => new THREE.Vector3().fromArray(corsairHinge(k));
  const parts = [{
    name: 'prop', axis: 'z', open: 0, spin: true, at: at('prop'), rot: corsairRest('prop'),
    geo: withDisc(geos.prop, CORSAIR.propR), mats: [mat, discMaterial()],
  }];
  for (const k of ['gearL', 'gearR', 'gearT']) {
    const spec = CORSAIR[k];
    // Her own legs turn about a slant (an axis given as a vector): down off
    // the deck, back up to where the model stows them, and stay drawn there.
    const slant = Array.isArray(spec.axis);
    parts.push({
      name: k, axis: slant ? 'x' : spec.axis, axisV: slant ? new THREE.Vector3().fromArray(spec.axis).normalize() : null,
      open: spec.up, gear: true, stow: !!spec.stow, tuck: spec.tuck || 0, slide: 0,
      at: at(k), rot: corsairRest(k), geo: geos[k], mats: [mat],
    });
  }
  const segOf = corsairSegOf;
  segOf.breaks = CORSAIR.breaks;
  return { segs, parts, probe, segOf, cy: CORSAIR.cy, geo: probe, mats: [mat] };
}

/**
 * The D3A1 Val, off mgg8's model, in her pieces: her airscrew, her 250 kg bomb
 * and a 60 kg under each wing (the first the simulation's bomb), the gunner's
 * Type 92 and the dive brake under each outer wing. Her legs are fixed.
 */
function valFlightModel() {
  const geos = valGeometries();
  const mat = valMaterial();
  const segs = {};
  for (const k of VAL_SEGS) segs[k] = { geo: geos[k], mats: [mat] };
  const probe = probeOf(geos, VAL_SEGS);
  const at = (k) => new THREE.Vector3().fromArray(valHinge(k));
  const parts = [{
    name: 'prop', axis: 'z', open: 0, spin: true, at: at('prop'), rot: valRest('prop'),
    geo: withDisc(geos.prop, VAL.propR), mats: [mat, discMaterial()],
  }];
  for (const k of ['store', 'bombL', 'bombR']) {
    parts.push({ name: k, axis: 'z', open: 0, fall: true, at: at(k), rot: valRest(k), geo: geos[k], mats: [mat] });
  }
  parts.push({ name: 'gun', axis: 'y', open: 0, turret: true, at: at('gun'), rot: valRest('gun'),
    geo: geos.gun, mats: [mat] });
  for (const [k, seg] of [['brakeL', 'wingOutL'], ['brakeR', 'wingOutR']]) {
    const spec = VAL[k];
    const pivot = new THREE.Vector3().fromArray(spec.at);
    const geo = geos[k].clone();
    geo.translate(-pivot.x, -pivot.y, -pivot.z);
    parts.push({
      name: k, seg, brake: true, always: true, axis: 'x', axisV: new THREE.Vector3().fromArray(spec.axis).normalize(),
      open: spec.open, at: pivot, rot: new THREE.Quaternion(), geo, mats: [mat],
    });
  }
  const segOf = valSegOf;
  segOf.breaks = VAL.breaks;
  return { segs, parts, probe, segOf, cy: VAL.cy, geo: probe, mats: [mat] };
}

/**
 * The SBD Dauntless: the owner's sculpt, in her pieces, with everything of
 * her that moves on its own hinge -- her airscrew, the displacing trapeze and
 * the thousand-pounder on it, which swing down together as she dives and the
 * bomb goes from the bottom of the swing, a hundred-pounder under each wing
 * which goes with it, the gunner's twin thirties, and her two main legs. Her
 * tail wheel is fixed, and goes with her tail.
 */
function dauntlessFlightModel() {
  const geos = dauntlessGeometries();
  const mat = dauntlessMaterial();
  const segs = {};
  for (const k of DAUNTLESS_SEGS) segs[k] = { geo: geos[k], mats: [mat] };
  const probe = probeOf(geos, DAUNTLESS_SEGS);
  const at = (k) => new THREE.Vector3().fromArray(dauntlessHinge(k));
  const parts = [{
    name: 'prop', axis: 'z', open: 0, spin: true, at: at('prop'), rot: dauntlessRest('prop'),
    geo: withDisc(geos.prop, DAUNTLESS.propR), mats: [mat, discMaterial()],
  }];
  parts.push({ name: 'trapeze', axis: 'x', open: DAUNTLESS.trapeze.open, at: at('trapeze'),
    rot: dauntlessRest('trapeze'), geo: geos.trapeze, mats: [mat] });
  // The bomb on the yoke first: it is the one the simulation's bomb is.
  parts.push({ name: 'store', axis: 'x', open: DAUNTLESS.store.open, fall: true, at: at('store'),
    rot: dauntlessRest('store'), geo: geos.store, mats: [mat] });
  for (const k of ['bombL', 'bombR']) {
    parts.push({ name: k, axis: 'z', open: 0, fall: true, at: at(k), rot: dauntlessRest(k), geo: geos[k], mats: [mat] });
  }
  parts.push({ name: 'gun', axis: 'y', open: 0, turret: true, at: at('gun'), rot: dauntlessRest('gun'),
    geo: geos.gun, mats: [mat] });
  for (const k of ['gearL', 'gearR']) {
    const spec = DAUNTLESS[k];
    parts.push({
      name: k, axis: spec.axis, open: spec.up, gear: true, tuck: spec.tuck || 0, slide: 0,
      at: at(k), rot: dauntlessRest(k), geo: geos[k], mats: [mat],
    });
  }
  const br = BRAKES.dauntless;
  parts.push(...brakeParts(geos, br.panels, br.plates, brakeMaterial(br.color)));
  const segOf = dauntlessSegOf;
  segOf.breaks = DAUNTLESS.breaks;
  return { segs, parts, probe, segOf, cy: DAUNTLESS.cy, geo: probe, mats: [mat] };
}

/**
 * The TBF Avenger: the owner's sculpt, in her pieces, with everything of her
 * that moves on its own hinge -- her airscrew, the two doors of her bomb bay
 * and the Mark 13 behind them, the ball turret with its fifty, and the three
 * legs built for her, the mains swinging outboard into her wings.
 */
function avengerFlightModel() {
  const geos = avengerGeometries();
  const mat = avengerMaterial();
  const segs = {};
  for (const k of AVENGER_SEGS) segs[k] = { geo: geos[k], mats: [mat] };
  const probe = probeOf(geos, AVENGER_SEGS);
  const at = (k) => new THREE.Vector3().fromArray(avengerHinge(k));
  const parts = [{
    name: 'prop', axis: 'z', open: 0, spin: true, at: at('prop'), rot: avengerRest('prop'),
    geo: withDisc(geos.prop, AVENGER.propR), mats: [mat, discMaterial()],
  }];
  for (const k of ['bayPort', 'bayStbd']) {
    parts.push({ name: k, axis: 'z', open: AVENGER[k].open, at: at(k), rot: avengerRest(k), geo: geos[k], mats: [mat] });
  }
  parts.push({ name: 'store', axis: 'z', open: 0, fall: true, at: at('store'), rot: avengerRest('store'),
    geo: geos.store, mats: [mat] });
  parts.push({ name: 'gun', axis: 'y', open: 0, turret: true, at: at('gun'), rot: avengerRest('gun'),
    geo: geos.gun, mats: [mat] });
  for (const k of ['gearL', 'gearR', 'gearT']) {
    const spec = AVENGER[k];
    parts.push({
      name: k, axis: spec.axis, open: spec.up, gear: true, tuck: spec.tuck || 0, slide: 0,
      at: at(k), rot: avengerRest(k), geo: geos[k], mats: [mat],
    });
  }
  const segOf = avengerSegOf;
  segOf.breaks = AVENGER.breaks;
  return { segs, parts, probe, segOf, cy: AVENGER.cy, geo: probe, mats: [mat] };
}

/**
 * The TBD Devastator: the owner's sculpt, in her pieces, with her airscrew,
 * the Mark 13 slung under her belly, the gunner's thirty and her two main
 * legs, which swing aft and leave the wheels half out of the wing. Her tail
 * wheel is fixed, and goes with her tail.
 */
function devastatorFlightModel() {
  const geos = devastatorGeometries();
  const mat = devastatorMaterial();
  const segs = {};
  for (const k of DEVASTATOR_SEGS) segs[k] = { geo: geos[k], mats: [mat] };
  const probe = probeOf(geos, DEVASTATOR_SEGS);
  const at = (k) => new THREE.Vector3().fromArray(devastatorHinge(k));
  const parts = [{
    name: 'prop', axis: 'z', open: 0, spin: true, at: at('prop'), rot: devastatorRest('prop'),
    geo: withDisc(geos.prop, DEVASTATOR.propR), mats: [mat, discMaterial()],
  }];
  parts.push({ name: 'store', axis: 'z', open: 0, fall: true, at: at('store'), rot: devastatorRest('store'),
    geo: geos.store, mats: [mat] });
  parts.push({ name: 'gun', axis: 'y', open: 0, turret: true, at: at('gun'), rot: devastatorRest('gun'),
    geo: geos.gun, mats: [mat] });
  for (const k of ['gearL', 'gearR']) {
    const spec = DEVASTATOR[k];
    parts.push({
      name: k, axis: spec.axis, open: spec.up, gear: true, stow: true, tuck: spec.tuck || 0, slide: 0,
      at: at(k), rot: devastatorRest(k), geo: geos[k], mats: [mat],
    });
  }
  const segOf = devastatorSegOf;
  segOf.breaks = DEVASTATOR.breaks;
  return { segs, parts, probe, segOf, cy: DEVASTATOR.cy, geo: probe, mats: [mat] };
}

/**
 * The gun on a mounting of a type built off the kit rather than a sculpt --
 * the Avenger's ball turret -- read off her model when she is welded (see
 * flightModels), in the shape rearGunOf answers with.
 */
const KIT_GUNS = {};

/**
 * Where the gunner's gun is on a type that has one, in her own frame: its
 * pivot, the rotation it sits at, and its muzzle about the pivot laid aft.
 * Null for a type with nobody facing aft.
 */
export function rearGunOf(kind) {
  if (kind === 'suisei') {
    return { at: SUISEI.gun.at, rot: suiseiRest('gun'), muzzle: SUISEI.gun.muzzle };
  }
  if (kind === 'b5n') {
    return { at: B5N.gun.at, rot: b5nRest('gun'), muzzle: B5N.gun.muzzle };
  }
  if (kind === 'ju87c' || kind === 'ju87d') {
    return { at: JU87.gun.at, rot: ju87Rest('gun'), muzzle: JU87.gun.muzzle };
  }
  if (kind === 'avenger') {
    return { at: AVENGER.gun.at, rot: avengerRest('gun'), muzzle: AVENGER.gun.muzzle };
  }
  if (kind === 'dauntless') {
    return { at: DAUNTLESS.gun.at, rot: dauntlessRest('gun'), muzzle: DAUNTLESS.gun.muzzle };
  }
  if (kind === 'devastator') {
    return { at: DEVASTATOR.gun.at, rot: devastatorRest('gun'), muzzle: DEVASTATOR.gun.muzzle };
  }
  if (kind === 'val') {
    return { at: VAL.gun.at, rot: valRest('gun'), muzzle: VAL.gun.muzzle };
  }
  return KIT_GUNS[kind] || null;
}

/**
 * Where a carrier bomber's gunner sits and what he has, for somebody going to
 * sit there: his eye in her own frame, just over the ring his gun swings on,
 * and the cone it swings through -- everything abaft her wing and over her
 * tail, which is the arc the simulation gives him (see stepRearGunners). The
 * Avenger's is her ball turret, with her fifty in it.
 */
// Functions, because the Suisei's, the B5N's and the Stuka's are read off their sculpts,
// which are fetched after this module is loaded (see loadShips).
const REAR_SEATS = {
  // The SBD's gunner, behind the pilot under the after end of the greenhouse,
  // with his twin thirties.
  dauntless: () => (DAUNTLESS.eye ? { x: 0, y: DAUNTLESS.eye[1], z: DAUNTLESS.eye[2], cal: 0.0077, guns: 2 }
    : { x: 0, y: DAUNTLESS.gun.at[1] + 0.45, z: DAUNTLESS.gun.at[2] + 0.4, cal: 0.0077, guns: 2 }),
  suisei: () => ({ x: 0, y: SUISEI.gun.at[1] + 0.5, z: SUISEI.gun.at[2] - 0.25, cal: 0.0077, guns: 1 }),
  // The Avenger's turret gunner, in the ball on her back with his fifty.
  avenger: () => ({ x: 0, y: AVENGER.gun.at[1] + 0.4, z: AVENGER.gun.at[2], cal: 0.0127, guns: 1 }),
  // The Devastator's gunner, at the back of her long greenhouse with his thirty.
  devastator: () => ({ x: 0, y: DEVASTATOR.gun.at[1] + 0.45, z: DEVASTATOR.gun.at[2] + 0.35, cal: 0.0077, guns: 1 }),
  b5n: () => ({ x: 0, y: B5N.gun.at[1] + 0.5, z: B5N.gun.at[2] + 0.35, cal: 0.0077, guns: 1 }),
  // The B4Y's observer-gunner, in her after cockpit behind his Type 92.
  b4y: () => ({ x: 0, y: 3.15, z: -0.55, cal: 0.0077, guns: 1 }),
  // The Val's, at the back of her long glasshouse behind his Type 92.
  val: () => ({ x: 0, y: VAL.gun.at[1] + 0.45, z: VAL.gun.at[2] + 0.35, cal: 0.0077, guns: 1 }),
  // The Tenzan's, at the back of her glasshouse behind his Type 92.
  tenzan: () => ({ x: 0, y: 3.4, z: -1.0, cal: 0.0077, guns: 1 }),
  // A Stuka's gunner, under the aft end of her greenhouse with his twin MG 81Z.
  ju87c: () => ({ x: 0, y: JU87.gun.at[1] + 0.45, z: JU87.gun.at[2] + 0.35, cal: 0.0079, guns: 2 }),
  ju87d: () => ({ x: 0, y: JU87.gun.at[1] + 0.45, z: JU87.gun.at[2] + 0.35, cal: 0.0079, guns: 2 }),
};

/** A carrier bomber's rear gun, in the shape a heavy's turrets are; or null. */
export function rearSeatOf(kind) {
  const s = REAR_SEATS[kind]?.();
  return s ? { name: 'rear', arc: 110, up: 70, down: 25, ...s } : null;
}

/**
 * Where each type's weapon hangs, in her own frame, with the bay open: filled
 * in by `flightModels` off the part that falls, so it cannot drift out of step
 * with the model. Read with `storeOf`.
 */
const STORES = {};

/**
 * Where a type's bomb is when it is let go -- the middle of it, in her own
 * frame, with her bay open and her crutch swung out -- the way it is lying,
 * and how long and how fat it is. Null for a type with nothing on a rack.
 *
 * A type that lets more than one weapon go at once -- the Ju 87C's SC 500
 * out of her bay and an SC 250 off each wing -- has the first as itself and
 * the rest in `extra`, each the same shape and with its own `name`.
 */
export function storeOf(kind, load = null) {
  return (load && STORES[`${kind}:${load}`]) || STORES[kind] || null;
}

function storeSpec(sp) {
  sp.geo.computeBoundingBox();
  const bb = sp.geo.boundingBox;
  const c = bb.getCenter(new THREE.Vector3());
  const size = bb.getSize(new THREE.Vector3());
  const axis = new THREE.Vector3(sp.axis === 'x' ? 1 : 0, sp.axis === 'y' ? 1 : 0, sp.axis === 'z' ? 1 : 0);
  const swing = new THREE.Quaternion().setFromAxisAngle(axis, sp.open || 0);
  const q = sp.rot.clone().multiply(swing);
  return {
    name: sp.name,
    at: c.applyQuaternion(q).add(sp.at).toArray(),
    q, len: size.z, r: Math.max(size.x, size.y) * 0.5,
    // The type's own weapon: what falls is what hung in her.
    geo: sp.geo, mats: sp.mats, mid: bb.getCenter(new THREE.Vector3()),
  };
}

function readStore(key, parts) {
  const falls = parts.filter((q) => q.fall);
  if (!falls.length) return;
  STORES[key] = storeSpec(falls[0]);
  if (falls.length > 1) STORES[key].extra = falls.slice(1).map(storeSpec);
  // A type with a choice of loads (a B4Y's torpedo or her two bombs) has what
  // falls for each of them as well, one at a time: storeOf(kind, load).
  const loads = new Set(falls.map((q) => q.load).filter(Boolean));
  if (loads.size > 1) for (const load of loads) STORES[`${key}:${load}`] = storeSpec(falls.find((q) => q.load === load));
}

/** One of each type, in flight trim, welded, cut into her pieces and ready to instance. */
export function flightModels() {
  const out = {};
  const make = (key, build) => {
    const g = new THREE.Group();
    const p = build(g);
    g.updateMatrixWorld(true);
    // Her guns, off the model, before anything else is hung on it: reading
    // them here rather than after welding is the point, because welding throws
    // the tree away.
    MUZZLES[key] = muzzlesOf(p);
    // A turning airscrew is a disc as much as it is blades: past a few hundred
    // yards the blades smear and what is left is a faint smoky ring. It goes
    // on the hub the model actually has, at the radius her own blades actually
    // reach, so it turns with them and sits on the thrust line. Hung off the
    // model's bounding box instead -- which is what it used to be -- it came
    // out low and behind the spinner, and read as a pale white plate under the
    // nose that no propeller has.
    // Every airscrew she has: the Hawkeye has two, and the blur used to go on
    // the first of them only.
    const named = (p.userData.parts || []).filter((q) => /^prop\d*$/.test(q.name)).map((q) => q.node);
    for (const hub of (named.length ? named : [p.userData.prop].filter(Boolean))) {
      hub.updateMatrixWorld(true);
      const at = new THREE.Vector3().setFromMatrixPosition(hub.matrixWorld);
      const v = new THREE.Vector3();
      let rad = 0;
      hub.traverse((n) => {
        if (!n.isMesh || !n.geometry || !n.geometry.attributes.position) return;
        const pos = n.geometry.attributes.position;
        for (let i = 0; i < pos.count; i++) {
          v.fromBufferAttribute(pos, i).applyMatrix4(n.matrixWorld).sub(at);
          rad = Math.max(rad, Math.hypot(v.x, v.y));
        }
      });
      if (rad > 0.2) {
        // A ring, not a plate. The middle of a propeller disc is spinner and
        // crankcase -- solid metal you can see -- and a filled circle laid
        // over it is exactly the white thing that had no business being there.
        const blur = new THREE.Mesh(
          new THREE.RingGeometry(rad * 0.34, rad * 0.99, 28, 1),
          new THREE.MeshBasicMaterial({
            color: 0x6f7a86, transparent: true, opacity: 0.085,
            side: THREE.DoubleSide, depthWrite: false,
          }),
        );
        blur.position.set(0, 0, 0.03);
        hub.add(blur);
      }
    }
    // Her skin, before the weld: flush-riveted alloy under paint, with the
    // panel joints and the streaking that go with it. After the weld there is
    // no tree left to walk. See dressPlane.
    dressPlane(g);
    // The pieces of her that move -- bay doors, a displacing trapeze, the
    // weapon on the rack -- come out of the body before it is welded and are
    // welded on their own about their hinges. Welded into the body they would
    // be as fixed as the wings. See planekit's animPart.
    const parts = [];
    for (const spec of (p.userData.parts || [])) {
      const node = spec.node;
      node.updateMatrixWorld(true);
      // Her hinge and its rotation, without the scale she was put to her true
      // size with: that goes into the part's own geometry instead, so a part
      // welded about its hinge is the same size as the aeroplane it is on.
      const at = new THREE.Vector3();
      const rot = new THREE.Quaternion();
      node.matrixWorld.decompose(at, rot, new THREE.Vector3());
      const base = new THREE.Matrix4().compose(at, rot, new THREE.Vector3(1, 1, 1)).invert();
      const { geo, mats } = weld(node, base);
      node.parent.remove(node);
      parts.push({
        name: spec.name, axis: spec.axis, open: spec.open, fall: spec.fall,
        spin: spec.spin, rate: spec.rate, gear: spec.gear, tuck: spec.tuck, slide: spec.slide,
        turret: spec.turret, load: spec.load, loads: spec.loads, fired: spec.fired, at, rot, geo, mats,
      });
      if (spec.turret) KIT_GUNS[key] = { at: at.toArray(), rot: rot.clone(), muzzle: spec.muzzle };
    }
    const { geo, mats } = weld(g);
    geo.computeBoundingBox();
    const segOf = boxSegOf(geo.boundingBox);
    const segs = {};
    for (const [name, sg] of Object.entries(segment(geo, segOf))) segs[name] = { geo: sg, mats };
    out[key] = { segs, parts, probe: geo, segOf, cy: 0, geo, mats };
    readStore(key, parts);
  };
  make('wildcat', (g) => wildcat(g, 0, 0, 0, 0, false, { gear: false }));
  // The Avenger, off the owner's sculpt, with her fish in her belly.
  out.avenger = avengerFlightModel();
  MUZZLES.avenger = AVENGER.guns.slice().sort((a, b) => a[0] - b[0]);
  readStore('avenger', out.avenger.parts);
  // The American carrier's fighter and dive bomber, off the owner's sculpts:
  // the Hellcat that took over from the Wildcat, and the Dauntless.
  out.hellcat = hellcatFlightModel();
  MUZZLES.hellcat = HELLCAT.guns.slice().sort((a, b) => a[0] - b[0]);
  out.dauntless = dauntlessFlightModel();
  MUZZLES.dauntless = DAUNTLESS.guns.slice().sort((a, b) => a[0] - b[0]);
  readStore('dauntless', out.dauntless.parts);
  // And the B-25 the Hornet carried to Japan on her deck, off the owner's
  // model of her. Built and welded like the kit's machines, but in her own
  // paint, which goes through the weld with her points.
  make('mitchell', (g) => mitchell(g, 0, 0, 0, 0, false, { gear: false, solidGlass: true }));
  // And the Nimitz's air wing, off the owner's models of them: the Hornet,
  // the Hawkeye with her rotodome turning over her back, and the Seahawk.
  make('f18', (g) => f18(g, 0, 0, 0, 0, false, { gear: false, solidGlass: true }));
  make('e2d', (g) => e2d(g, 0, 0, 0, 0, false, { gear: false, solidGlass: true }));
  make('sh60', (g) => sh60(g, 0, 0, 0, 0, false, { gear: false, solidGlass: true }));
  // And the Ford's F-35C.
  make('f35', (g) => f35(g, 0, 0, 0, 0, false, { gear: false, solidGlass: true }));
  // And the Charles de Gaulle's Rafale M and NH90 Caiman.
  make('rafale', (g) => rafale(g, 0, 0, 0, 0, false, { gear: false, solidGlass: true }));
  make('nh90', (g) => nh90(g, 0, 0, 0, 0, false, { gear: false, solidGlass: true }));
  // And the Admiral Kuznetsov's Su-33, MiG-29K, Su-25 and Ka-52K.
  make('su33', (g) => su33(g, 0, 0, 0, 0, false, { gear: false, solidGlass: true }));
  make('mig29k', (g) => mig29k(g, 0, 0, 0, 0, false, { gear: false, solidGlass: true }));
  make('su25', (g) => su25(g, 0, 0, 0, 0, false, { gear: false, solidGlass: true }));
  make('ka52', (g) => ka52(g, 0, 0, 0, 0, false, { gear: false, solidGlass: true }));
  // And the Ka-27 off the Sovremenny's and the Slava's pads.
  make('ka27', (g) => ka27(g, 0, 0, 0, 0, false, { gear: false, solidGlass: true }));
  // And the Implacable's Seafires and Fireflies.
  make('seafire', (g) => seafire(g, 0, 0, 0, 0, false, { gear: false, solidGlass: true }));
  make('firefly', (g) => firefly(g, 0, 0, 0, 0, false, { gear: false, solidGlass: true }));
  // And the Hosho's A5Ms and B4Ys.
  make('a5m', (g) => a5m(g, 0, 0, 0, 0, false, { gear: false, solidGlass: true }));
  make('b4y', (g) => b4y(g, 0, 0, 0, 0, false, { gear: false, solidGlass: true }));
  // And the Akagi's and the Soryu's Vals.
  out.val = valFlightModel();
  readStore('val', out.val.parts);
  MUZZLES.val = VAL.guns.slice().sort((a, b) => a[0] - b[0]);
  // And the Taiho's Tenzans.
  make('tenzan', (g) => tenzan(g, 0, 0, 0, 0, false, { gear: false, solidGlass: true }));
  // And the Illustrious's Corsairs.
  out.corsair = corsairFlightModel();
  MUZZLES.corsair = CORSAIR.guns.slice().sort((a, b) => a[0] - b[0]);
  // And the Bearn's and the Aquila's plain stand-ins (see plainKit).
  make('d373', (g) => d373(g, 0, 0, 0, 0, false, { gear: false }));
  make('ln401', (g) => ln401(g, 0, 0, 0, 0, false, { gear: false }));
  make('pl7', (g) => pl7(g, 0, 0, 0, 0, false, { gear: false }));
  make('re2001', (g) => re2001(g, 0, 0, 0, 0, false, { gear: false }));
  make('re2001g', (g) => re2001g(g, 0, 0, 0, 0, false, { gear: false }));
  // And the Devastator the Hornet's torpedo squadron flew at Midway.
  out.devastator = devastatorFlightModel();
  MUZZLES.devastator = DEVASTATOR.guns.slice().sort((a, b) => a[0] - b[0]);
  readStore('devastator', out.devastator.parts);
  // The two float planes fly as themselves. A cruiser's scout used to be
  // drawn as whatever the carrier had in the same role -- which is `dive` --
  // so a Dauntless dive bomber came off a battleship's quarterdeck, and the
  // Arado and the Kingfisher existed only as models sitting on a catapult.
  make('arado', (g) => arado(g, 0, 0, 0, 0, false, {}));
  make('kingfisher', (g) => kingfisher(g, 0, 0, 0, 0, {}));
  // And the Besson, which flies off one boat and nothing else.
  make('besson', (g) => besson(g, 0, 0, 0, 0, {}));
  // And the Loire 130 the Richelieu works off her quarterdeck.
  make('loire', (g) => loire(g, 0, 0, 0, 0, {}));
  // And the Walrus the King George V throws off her cross-deck catapult.
  make('walrus', (g) => walrus(g, 0, 0, 0, 0, {}));
  // And the KOR-1 the Sovetsky Soyuz throws off her stern catapult.
  make('kor1', (g) => kor1(g, 0, 0, 0, 0, {}));
  // And the Ro.43 the Morosini throws off her stern catapult.
  make('ro43', (g) => ro43(g, 0, 0, 0, 0, {}));
  // And the Fokker C.XI-W the De Ruyter throws off hers.
  make('cxiw', (g) => cxiw(g, 0, 0, 0, 0, {}));
  // And the Japanese four: a Zero, a Suisei, a B5N and the Jake the
  // battleships and the cruisers work off their catapults. The Zero is the
  // owner's sculpt of her, in the pieces she is built to come apart in.
  out.zero = zeroFlightModel();
  MUZZLES.zero = ZERO.guns.slice().sort((a, b) => a[0] - b[0]);
  out.suisei = suiseiFlightModel();
  MUZZLES.suisei = SUISEI.guns.slice().sort((a, b) => a[0] - b[0]);
  readStore('suisei', out.suisei.parts);
  // The B5N is the owner's sculpt too, with the fish she carries her own.
  out.b5n = b5nFlightModel();
  MUZZLES.b5n = [];
  readStore('b5n', out.b5n.parts);
  make('jake', (g) => jake(g, 0, 0, 0, 0, false, {}));
  // And the Graf Zeppelin's three, off the owner's sculpts: the Messerschmitt,
  // and the two Stukas -- the C with her bombs and the D with her torpedo,
  // which are the one airframe.
  out.bf109 = bf109FlightModel();
  MUZZLES.bf109 = BF109.guns.slice().sort((a, b) => a[0] - b[0]);
  for (const v of ['c', 'd']) {
    const key = 'ju87' + v;
    out[key] = ju87FlightModel(v);
    MUZZLES[key] = JU87.guns.slice().sort((a, b) => a[0] - b[0]);
    readStore(key, out[key].parts);
  }
  return out;
}

/** Where on her each piece breaks away, in her own frame. */
export function breaksOf(models, kind) {
  const m = models[kind];
  return (m && m.segOf && m.segOf.breaks) || null;
}

/**
 * Which machine flies which job, for a ship that flies more than one.
 *
 * A carrier's group is three types and the role says which; a cruiser flies
 * one type whatever the job is, and says so on the wire instead -- see
 * `typeOf`.
 */
export const ROLE_TYPE = {
  fighter: 'hellcat', dive: 'dauntless', torpedo: 'avenger', scout: 'dauntless',
};

const TYPES = new Set(['hellcat', 'wildcat', 'dauntless', 'avenger', 'devastator', 'mitchell', 'f18', 'f35', 'rafale', 'nh90', 'su33', 'mig29k', 'su25', 'ka52', 'e2d', 'sh60', 'ka27', 'seafire', 'firefly', 'a5m', 'b4y', 'val', 'tenzan', 'corsair', 'd373', 'ln401', 'pl7', 're2001', 're2001g', 'arado', 'kingfisher',
  'besson', 'loire', 'walrus', 'kor1', 'ro43', 'cxiw', 'zero', 'suisei', 'b5n', 'jake', 'bf109', 'ju87c', 'ju87d']);

/** The machine a flight is: what her ship flies, or what her job takes. */
export function typeOf(type, role) {
  if (type && TYPES.has(type)) return type;
  return ROLE_TYPE[role] || 'avenger';
}

// Where each aeroplane of a flight sits relative to her leader. The table
// lives in shared/formation.js now, where the simulation can read it too.
export { slotAt };

/**
 * How many holes one aeroplane carries into the shader, and how many
 * aeroplanes a frame can draw holed.
 */
const HOLES_PER = 16;
const HOLE_ROWS = 512;

/**
 * Cut an aeroplane's skin where she has been hit.
 *
 * A hole is not drawn on her. It is a place where she is not: every fragment
 * of her skin inside it is thrown away, so what shows through is whatever is
 * behind it -- the inside of her other side, painted in the primer she was
 * finished in inside, or for a round through a wing, which is two skins a
 * hand's breadth apart, the sky. Round the edge the paint is burned and torn
 * off back to bare metal, and the edge itself is ragged, because a round does
 * not punch a clean circle.
 *
 * It used to be a disc of near-black laid on the skin with a ring of grey
 * petals round it. That is a sticker: it reads as a hole from a long way off
 * and as a black patch close to, and nothing went through it.
 *
 * Patches a material so that it reads which holes to cut from `field`'s
 * texture, by the row each instance carries in its `holeRow` attribute.
 * Returns a clone; the original -- on the deck models and everywhere else
 * that draws an unbroken aeroplane -- is left alone.
 */
export function holedMaterial(mat, field) {
  const made = field.mats.get(mat);
  if (made) return made;
  const m = mat.clone();
  const inner = mat.onBeforeCompile && mat.onBeforeCompile !== THREE.Material.prototype.onBeforeCompile
    ? mat.onBeforeCompile : null;
  // Both faces: through a hole in one side of her the inside of the other
  // side is what you see, and it has to be there to be seen.
  m.side = THREE.DoubleSide;
  m.onBeforeCompile = (sh, r) => {
    if (inner) inner.call(mat, sh, r);
    sh.uniforms.holeTex = field.uniform;
    sh.vertexShader = sh.vertexShader
      .replace('#include <common>', `#include <common>
attribute float holeRow;
varying vec3 vHoleP;
flat varying float vHoleRow;`)
      .replace('#include <begin_vertex>', `#include <begin_vertex>
vHoleP = position;
vHoleRow = holeRow;`);
    sh.fragmentShader = sh.fragmentShader
      .replace('#include <common>', `#include <common>
uniform sampler2D holeTex;
varying vec3 vHoleP;
flat varying float vHoleRow;
float holeHash(vec3 p) { return fract(sin(dot(p, vec3(12.9898, 78.233, 37.719))) * 43758.5453); }`)
      .replace('#include <clipping_planes_fragment>', `#include <clipping_planes_fragment>
float holeRim = 0.0;
if (vHoleRow >= 0.0) {
  int row = int(vHoleRow + 0.5);
  for (int i = 0; i < ${HOLES_PER}; i++) {
    vec4 h = texelFetch(holeTex, ivec2(i, row), 0);
    if (h.w <= 0.0) break;
    vec3 d = vHoleP - h.xyz;
    float dist = length(d);
    // Torn, not punched: the radius goes in and out round the edge.
    vec3 dir = d / max(dist, 1e-4);
    float tear = holeHash(floor(dir * 3.5) + h.xyz) * 0.6 + holeHash(floor(dir * 9.0) + h.xyz) * 0.4;
    float rr = h.w * (0.72 + 0.5 * tear);
    if (dist < rr) discard;
    holeRim = max(holeRim, 1.0 - smoothstep(rr, rr * 1.22, dist));
  }
}`)
      .replace('#include <emissivemap_fragment>', `#include <emissivemap_fragment>
// The inside of her, seen through a hole: zinc-chromate primer, in her own
// shadow.
if (!gl_FrontFacing) diffuseColor.rgb = vec3(0.24, 0.27, 0.16);
// And the paint burned and torn back off the metal round the edge.
diffuseColor.rgb = mix(diffuseColor.rgb, vec3(0.42, 0.43, 0.44), holeRim * 0.7);`);
  };
  const key = mat.customProgramCacheKey ? mat.customProgramCacheKey.call(mat) : '';
  m.customProgramCacheKey = () => `${key}|holes`;
  field.mats.set(mat, m);
  return m;
}

/**
 * Every hole in every aeroplane a renderer is drawing.
 *
 * Holes are cut in the shader (see holedMaterial), so what this keeps is a
 * texture: a row per aeroplane drawn this frame, each texel a hole -- where it
 * is in her own frame and how big. A renderer clears it at the top of the
 * frame, asks for a row for each machine that has been hit, and hands the row
 * to the instance it draws her as.
 */
export class HoleField {
  constructor(scene = null, rows = HOLE_ROWS) {
    this.rows = rows;
    // Where each hole actually sits on each aeroplane, worked out once.
    //
    // The part boxes the simulation records a hole in are boxes: a wing runs
    // from wingtip to wingtip and a fuselage is a tube, and a point taken
    // inside one of those is very often not on the aeroplane at all. So the
    // box says roughly where, and the model itself says exactly where: a ray
    // is cast in at the point from outside her, and the hole is put on the
    // first piece of aeroplane it finds. A ray that finds nothing is a hole
    // in fresh air and is not cut.
    //
    // Cached, because a hole does not move about on the aeroplane it is in and
    // the numbers come off the wire as fixed integers.
    this.snapped = new Map();
    this.probe = new THREE.Raycaster();
    this.probeMesh = new Map();
    this.from = new THREE.Vector3();
    this.dir = new THREE.Vector3();
    this.data = new Float32Array(HOLES_PER * rows * 4);
    this.tex = new THREE.DataTexture(this.data, HOLES_PER, rows, THREE.RGBAFormat, THREE.FloatType);
    this.tex.minFilter = THREE.NearestFilter;
    this.tex.magFilter = THREE.NearestFilter;
    this.tex.needsUpdate = true;
    this.uniform = { value: this.tex };
    this.mats = new Map();
    this.n = 0;
    this.count = 0;
    this.dirty = false;
  }

  begin() { this.n = 0; this.count = 0; }

  /** A material that cuts this field's holes; see holedMaterial. */
  material(mat) {
    if (Array.isArray(mat)) return mat.map((q) => holedMaterial(q, this));
    return holedMaterial(mat, this);
  }

  /** Where hole `i` of row `row` is and how big, for anything that wants to look. */
  hole(row, i) {
    const o = (row * HOLES_PER + i) * 4;
    if (row < 0 || i >= HOLES_PER || this.data[o + 3] <= 0) return null;
    return { x: this.data[o], y: this.data[o + 1], z: this.data[o + 2], r: this.data[o + 3] };
  }

  /**
   * Where a hole really is on this model, and which way that piece of her
   * faces. Null when the ray finds no aeroplane there.
   */
  snap(key, geo, h, span, cy = 0) {
    if (!geo) return null;
    const id = `${key}|${h.k}|${h.x}|${h.y}|${h.z}`;
    if (this.snapped.has(id)) return this.snapped.get(id);
    let probe = this.probeMesh.get(geo);
    if (!probe) {
      // Never added to the scene and never drawn: it exists to be cast at.
      probe = new THREE.Mesh(geo, new THREE.MeshBasicMaterial());
      probe.updateMatrixWorld(true);
      this.probeMesh.set(geo, probe);
    }
    const len = span * 0.72;
    const px = h.x * span * 0.5;
    const py = cy + h.y * span * 0.30;
    const pz = h.z * len * 0.5;
    // In at her from outside. A wing and a tailplane are found from above or
    // below, a fuselage from the side -- which is also the direction the round
    // came from, so the hole ends up on the side it went in.
    //
    // A tank is in the wing, so it is found the way the wing is -- from below,
    // which is where a holed tank drains. Found from the side, the way the
    // fuselage is, the ray stopped at the first thing out on the wing it came
    // to: a tank hole four metres out from her fuselage went on the outboard
    // engine ten metres out, and the fuel poured out of that.
    const flat = h.k === 'wings' || h.k === 'tail' || h.k === 'tanks';
    const above = h.k !== 'tanks' && py >= cy;
    const reach = span * 1.2;
    if (flat) this.dir.set(0, above ? -1 : 1, 0);
    else this.dir.set(px >= 0 ? -1 : 1, 0, 0);
    this.probe.far = reach * 2.4;
    // The point itself first, and then round about it.
    //
    // A part box is a box: the wing box runs the whole span and a good deal of
    // the length, and most of a box is not aeroplane -- a ray straight down at
    // a point taken in one found nothing about four times in five, so four
    // holes in five were thrown away and a machine that had been shot to
    // pieces came out of the flak with two marks on her. Searching out from
    // the intended point instead puts the hole on the nearest piece of her
    // there actually is, which is what the box was always trying to say.
    // Out to about a quarter of her span and no further. Past that the nearest
    // piece of aeroplane is not the piece the round went through, and a hole
    // half a span from where it belongs is worse than no hole at all.
    const RINGS = [0, 0.05, 0.11, 0.18, 0.26];
    for (const ring of RINGS) {
      const tries = ring === 0 ? 1 : 8;
      for (let t = 0; t < tries; t++) {
        const a = (t / Math.max(1, tries)) * Math.PI * 2;
        const ox = ring * span * Math.cos(a);
        const oz = ring * span * Math.sin(a);
        // Offset across the two axes the ray is not travelling along.
        if (flat) this.from.set(px + ox, above ? cy + reach : cy - reach, pz + oz);
        else this.from.set(px >= 0 ? reach : -reach, py + ox * 0.5, pz + oz);
        this.probe.set(this.from, this.dir);
        const hits = this.probe.intersectObject(probe, false);
        const hit = hits[0];
        if (hit && hit.face) {
          const out = {
            p: hit.point.clone(), n: hit.face.normal.clone(), mid: hit.point.clone(), through: 0,
          };
          // A wing or a tailplane is two skins a hand's breadth apart, and a
          // round goes through both. The hole is cut about a point between
          // them and is at least deep enough to open each: you see sky
          // through it.
          const far = hits.find((q) => q.distance > hit.distance + 0.01);
          if (flat && far && far.distance - hit.distance < 0.9) {
            out.mid.lerp(far.point, 0.5);
            out.through = (far.distance - hit.distance) * 0.5;
          }
          this.snapped.set(id, out);
          return out;
        }
      }
    }
    this.snapped.set(id, null);
    return null;
  }

  /**
   * Put one aeroplane's holes in the field, and say which row they are in --
   * or -1 when she has none to cut.
   *
   * `holes` is the unpacked list off the wire: which part, where on it, and how
   * big. `turn` rotates the list, so the second machine of a formation carries
   * a different set from the leader's rather than the same aeroplane drawn
   * twice. `body` is not needed to cut a hole -- the hole is in her own frame
   * and goes where she goes -- and is kept so callers need not change.
   */
  on(body, holes, span, turn = 0, geo = null, key = '', segOf = null, cut = 0, cy = 0) {
    if (!holes || !holes.length || this.n >= this.rows) return -1;
    const row = this.n;
    let k = 0;
    for (let i = 0; i < holes.length && k < HOLES_PER; i++) {
      const h = holes[(i + turn) % holes.length];
      const at = this.snap(key, geo, h, span, cy);
      // No aeroplane there. A hole in fresh air is worse than no hole.
      if (!at) continue;
      // Nor in a piece of her that is not there any more.
      if (cut && segOf && segGone(segOf(at.p.x, at.p.y, at.p.z), cut)) continue;
      // About the size of what made it, torn a little round the edge -- a
      // hole, not a crater: drawn at twice the size of the round they read as
      // pieces missing from her, and the camera is close enough now to see
      // the difference. Through a wing it is still just deep enough to open
      // both skins, so there is sky through it.
      const r = Math.max(0.07, h.r * 0.6, at.through * 1.4);
      const o = (row * HOLES_PER + k) * 4;
      this.data[o] = at.mid.x;
      this.data[o + 1] = at.mid.y;
      this.data[o + 2] = at.mid.z;
      this.data[o + 3] = r;
      k++;
    }
    if (!k) return -1;
    if (k < HOLES_PER) this.data[(row * HOLES_PER + k) * 4 + 3] = 0;
    this.n++;
    this.count += k;
    this.dirty = true;
    return row;
  }

  end() {
    if (this.dirty) this.tex.needsUpdate = true;
    this.dirty = false;
  }
}

/** Give an instanced batch the attribute that says which row of holes each instance cuts. */
export function holeRows(mesh, max) {
  const attr = new THREE.InstancedBufferAttribute(new Float32Array(max).fill(-1), 1);
  attr.setUsage(THREE.DynamicDrawUsage);
  mesh.geometry.setAttribute('holeRow', attr);
  return attr;
}

/**
 * A geometry of its own that shares another's buffers: so an instanced batch
 * can carry an attribute of its own without it landing on every other mesh
 * drawn from the same pieces.
 */
function shareGeometry(geo) {
  const g = new THREE.BufferGeometry();
  for (const [k, v] of Object.entries(geo.attributes)) g.setAttribute(k, v);
  g.setIndex(geo.index);
  for (const gr of geo.groups) g.addGroup(gr.start, gr.count, gr.materialIndex);
  if (!geo.boundingSphere) geo.computeBoundingSphere();
  g.boundingSphere = geo.boundingSphere;
  return g;
}

export class Flights {
  constructor(scene, max = 72) {
    this.max = max;
    this.models = flightModels();
    this.batches = {};
    // Every hole in every aeroplane in the sky, cut out of her skin.
    this.holes = new HoleField(scene);
    // And what hangs under them (see airStores.js).
    this.stores = new HungStores(scene);
    const batch = (geo, mats, holed = false) => {
      // A list of materials is drawn group by group, and a geometry with no
      // groups under a list is drawn as nothing at all.
      let mat = Array.isArray(mats) && !geo.groups.length ? mats[0] : mats;
      // Her skin is cut where she has been hit; her moving parts are not.
      if (holed) {
        geo = shareGeometry(geo);
        mat = this.holes.material(mat);
      }
      const mesh = new THREE.InstancedMesh(geo, mat, max);
      if (holed) mesh.userData.holeRow = holeRows(mesh, max);
      mesh.instanceMatrix.setUsage(THREE.DynamicDrawUsage);
      mesh.frustumCulled = false;
      // Nothing in the air yet. An instanced mesh is born with identity
      // matrices -- every aeroplane it can hold stacked at the origin at full
      // size -- so the count goes to nought before it is ever drawn.
      mesh.count = 0;
      mesh.visible = false;
      scene.add(mesh);
      return mesh;
    };
    for (const [key, model] of Object.entries(this.models)) {
      // One batch per piece of her: a squadron with a wing shot off one of its
      // machines is the same handful of draw calls as a whole one, the piece
      // simply left out of that machine.
      const segs = {};
      for (const [name, { geo, mats }] of Object.entries(model.segs)) {
        segs[name] = { mesh: batch(geo, mats, true), n: 0, center: centroidOf(geo) };
      }
      // One batch per moving part as well, drawn at whatever angle that part
      // is at on each aeroplane: a squadron with her bays open is the same
      // number of draw calls as a squadron with them shut.
      const moving = (model.parts || []).map((sp) => ({ spec: sp, mesh: batch(sp.geo, sp.mats), n: 0 }));
      this.batches[key] = {
        // The body is the batch every machine of the type is in, whatever she
        // has lost: what anything asking for "her batch" is given.
        mesh: segs.body.mesh,
        segs, parts: moving, probe: model.probe, segOf: model.segOf, cy: model.cy || 0,
        ...tipsOf(key, model.probe),
      };
    }
    this.part = new THREE.Matrix4();
    this.hinge = new THREE.Matrix4();
    this.slide = new THREE.Matrix4();
    this.spin = new THREE.Quaternion();
    this.turret = new THREE.Euler();
    this.axis = new THREE.Vector3();
    this.dummy = new THREE.Object3D();
    // Yaw, then pitch, then roll -- which is how an aeroplane's attitude is
    // built and the only order in which it means anything.
    //
    // Left at the default, the pitch was applied about the world's own X axis
    // *before* the heading, so it only did anything at all to an aeroplane
    // flying due north or due south. On any other heading it went into the
    // yaw and vanished: a dive bomber going down at fifty degrees on an
    // easterly heading was drawn dead level, and so was everything else in
    // the game that was not pointed at the top of the chart.
    this.dummy.rotation.order = 'YXZ';
    // The world matrix of each machine the last `add` or `one` put up, for
    // what is drawn on them afterwards: trails off their tips, flashes at
    // their guns.
    this.slotM = SLOTS.map(() => new THREE.Matrix4());
    // Which station of the formation each of those is.
    this.slotI = SLOTS.map(() => 0);
    this.slotN = 0;
  }

  /** Her wingtips and her engine, in her own frame: where her trails come off. */
  tips(kind) {
    const b = this.batches[kind];
    return b ? { tips: b.tips, nose: b.nose } : null;
  }

  /**
   * Where a hole at `h` -- a part and a point in the airframe's normalised
   * frame, as the simulation records one -- is in the world, on the machine
   * at `station` of the flight just drawn. The same ray the hole itself is
   * cut by finds it, so anything coming out of the hole comes out of the
   * hole that can be seen. Null when that machine is not being drawn.
   */
  pointOn(kind, station, h, span, out) {
    const b = this.batches[kind];
    if (!b) return null;
    const k = this.slotI.indexOf(station);
    if (k < 0 || k >= this.slotN) return null;
    const at = this.holes.snap(kind, b.probe, h, span, b.cy);
    if (at) out.copy(at.p);
    else out.set(h.x * span * 0.5, b.cy + h.y * span * 0.30, h.z * span * 0.36);
    return out.applyMatrix4(this.slotM[k]);
  }

  /** Where on her each piece of this type breaks away, in her own frame. */
  breaks(kind) { return breaksOf(this.models, kind); }

  /** The middle of one piece of this type, in her own frame: what it tumbles about. */
  centerOf(kind, name) {
    const b = this.batches[kind];
    if (!b) return null;
    if (b.segs[name]) return b.segs[name].center;
    const q = b.parts.find((p) => p.spec.name === name);
    return q ? q.spec.at : null;
  }

  /**
   * Draw one aeroplane's moving parts at the attitude her trim says they are
   * in: `bay` is how far the doors are open, 0 shut to 1 wide; `fall` is how
   * far the weapon has dropped clear of her, or null while it is still on the
   * rack; `gear` is her legs, 0 down to 1 up, and up unless she says;
   * `brake` is how far her dive brakes are out, 0 in to 1 out.
   */
  trimParts(b, body, trim, cut = 0) {
    if (!b.parts.length) return;
    const bay = trim && trim.bay ? Math.max(0, Math.min(1, trim.bay)) : 0;
    const fall = trim && trim.fall !== undefined && trim.fall !== null ? trim.fall : null;
    const turn = trim && trim.prop ? trim.prop : 0;
    const gear = trim && trim.gear !== undefined ? Math.max(0, Math.min(1, trim.gear)) : 1;
    const brake = trim && trim.brake ? Math.max(0, Math.min(1, trim.brake)) : 0;
    for (const q of b.parts) {
      if (q.n >= this.max) continue;
      // A dive brake goes with the wing panel it is hung on.
      if (segGone(q.spec.seg || q.spec.name, cut)) continue;
      // And one shut away inside the wing is not drawn at all.
      if (q.spec.brake && !q.spec.always && brake < 0.02) continue;
      // What hangs under her for one load and not another: a Firefly's
      // bombs, or her rockets on their rails. Drawn for the load she went
      // out with -- and for a load nobody has said, the first of them.
      if (q.spec.load && q.spec.load !== ((trim && trim.load) || q.spec.loads[0])) continue;
      // Rockets once they have gone: not drawn. The shell pipeline has them.
      if (q.spec.fired && trim && trim.gone) continue;
      // A weapon that has gone is not drawn at all, and once it is clear of
      // her the simulation's own bomb or torpedo has taken it over.
      if (q.spec.fall && fall !== null && fall > 3.5) continue;
      // And a bomb that has been handed to the bombs in the air is the one
      // falling: the one on the rack goes the same instant, or she is drawn
      // twice -- once leaving and once still hanging in the bay.
      if (q.spec.fall && trim && trim.handed) continue;
      if (q.spec.axisV) this.axis.copy(q.spec.axisV);
      else {
        this.axis.set(q.spec.axis === 'x' ? 1 : 0, q.spec.axis === 'y' ? 1 : 0,
          q.spec.axis === 'z' ? 1 : 0);
      }
      // An airscrew is wound on rather than swung open: the angle is where it
      // has got to, and it goes round faster the faster she is going. A leg
      // is swung up on its hinge as far as it has got.
      let ang = q.spec.open * bay;
      let tuck = 0;
      let slide = 0;
      if (q.spec.spin) ang = turn * (q.spec.rate ?? 1);
      else if (q.spec.brake) ang = q.spec.open * brake * brake * (3 - 2 * brake);
      else if (q.spec.gear) {
        // Up, with the doors shut over it: not drawn. See planekit's gearRig.
        // (A leg that carries its own door, folded into her wing, stays.)
        if (gear >= 0.985 && !q.spec.stow) continue;
        const e = gear * gear * (3 - 2 * gear);
        ang = q.spec.open * e;
        tuck = (q.spec.tuck || 0) * e;
        slide = (q.spec.slide || 0) * e;
      }
      if (q.spec.turret) {
        // A gun on a mounting: round in azimuth about her vertical, then up
        // in elevation, at whatever the gunner has it laid on.
        this.turret.set(trim && trim.gunPitch !== undefined ? trim.gunPitch : 0.25,
          trim && trim.gunYaw ? trim.gunYaw : 0, 0, 'YXZ');
        this.spin.setFromEuler(this.turret);
      } else this.spin.setFromAxisAngle(this.axis, ang);
      this.hinge.makeRotationFromQuaternion(this.spin);
      this.part.makeRotationFromQuaternion(q.spec.rot).multiply(this.hinge);
      this.part.setPosition(q.spec.at);
      if (tuck) this.part.elements[13] += tuck;
      if (slide) this.part.elements[q.spec.axis === 'z' ? 12 : 14] += slide;
      if (q.spec.fall && fall !== null) {
        // Straight down and a little astern, the way a weapon leaves.
        this.slide.makeTranslation(0, -fall, -fall * 0.18);
        this.part.premultiply(this.slide);
      }
      this.part.premultiply(body);
      q.mesh.setMatrixAt(q.n++, this.part);
    }
  }

  /**
   * Put one aeroplane's pieces in at `matrix`, less what she has lost, cut
   * with the holes in `row` of the hole field (-1 for none).
   */
  body(b, matrix, cut = 0, row = -1) {
    for (const [name, sg] of Object.entries(b.segs)) {
      if (sg.n >= this.max) continue;
      if (segGone(name, cut)) continue;
      const rows = sg.mesh.userData.holeRow;
      if (rows) rows.array[sg.n] = row;
      sg.mesh.setMatrixAt(sg.n++, matrix);
    }
  }

  begin() {
    this.stores.begin();
    for (const b of Object.values(this.batches)) {
      for (const sg of Object.values(b.segs)) sg.n = 0;
      for (const q of b.parts) q.n = 0;
    }
    this.holes.begin();
  }

  /** Put one aeroplane's holes in the field, and say which row; see HoleField. */
  holesOn(body, holes, span, turn = 0, b = null, key = '', cut = 0) {
    if (!b) return -1;
    return this.holes.on(body, holes, span, turn, b.probe, key, b.segOf, cut, b.cy);
  }

  /**
   * Put one flight in the air: `count` aircraft of her type, in formation on
   * the leader's position and course, banked into whatever turn she is in.
   *
   * `cut` is what one of them has lost -- the machine in slot `cutSlot` --
   * and `att`, when it is given, is the leader's whole attitude as a
   * quaternion: the aeroplane under the player's hands, which goes over the
   * top and round in a roll in a way three angles cannot say smoothly.
   *
   * `mask`, when it is given, is which stations are flying, a bit each: a
   * machine lost out of the middle of a formation leaves a gap there, rather
   * than the rest closing up over her while she falls out of the same place.
   */
  add(role, x, y, z, heading, bank, pitch, count, skip = -1, type = null, trim = null,
    holes = null, span = 12, cut = 0, cutSlot = 0, att = null, mask = 0) {
    const key = type && this.batches[type] ? type : (ROLE_TYPE[role] || 'avenger');
    const b = this.batches[key];
    if (!b) return;
    const d = this.dummy;
    const sn = Math.sin(heading);
    const cs = Math.cos(heading);
    // The formation is pitched with her leader. Laid out on the level whatever
    // she was doing, a flight going down a seventy degree dive was a flat
    // sheet of aeroplanes falling together with every nose pointed at the sea;
    // pitched with her, the wingmen are strung out up the line she is diving
    // down, the way a flight follows its leader into a dive.
    const pp = att ? 0 : Math.max(-1.45, Math.min(1.45, pitch));
    const cp = Math.cos(pp), sp = Math.sin(pp);
    this.slotN = 0;
    for (let i = 0; i < SLOTS.length; i++) {
      if (mask ? !((mask >> i) & 1) : i >= count) continue;
      if (i === skip) continue;
      const [sx, sy, sz0] = SLOTS[i];
      // The slot is in her own frame: across, down, astern -- the along and
      // the down of it turned through her pitch.
      const sz = sz0 * cp - sy * sp;
      const up = sz0 * sp + sy * cp;
      d.position.set(
        x + sn * sz + cs * sx,
        y + up,
        z + cs * sz - sn * sx,
      );
      if (att && i === 0) d.quaternion.copy(att);
      // Nose up is a negative rotation about her own X axis, the same way a
      // gun's muzzle is raised: passed straight through, every aeroplane in
      // the game was drawn climbing when she was diving and diving when she
      // was climbing.
      else d.rotation.set(-pitch, heading, -bank);
      d.scale.setScalar(1);
      d.updateMatrix();
      // Kept in the order drawn, gaps left out, for whatever wants each
      // machine that is actually there: the bombs off her racks, her trails.
      this.slotI[this.slotN] = i;
      this.slotM[this.slotN++].copy(d.matrix);
      // A list is each machine's own (off the wire); a number is the one
      // machine at `cutSlot`.
      const c = Array.isArray(cut) ? (cut[i] || 0) : i === cutSlot ? cut : 0;
      // What has been shot through her, cut out of her. The list is turned
      // one place for each machine, so the wingman is not the leader's holes
      // drawn twice.
      const row = this.holesOn(d.matrix, holes, span, i, b, key, c);
      this.body(b, d.matrix, c, row);
      this.trimParts(b, d.matrix, trim, c);
      this.stores.hang(key, d.matrix, trim, c && b.segOf ? (sx, sy, sz) => segGone(b.segOf(sx, sy, sz), c) : null);
    }
  }

  /**
   * One aeroplane on her own, at whatever attitude she is in.
   *
   * A formation is a formation; a wreck is an aeroplane going down by herself,
   * end over end, and she needs the whole attitude rather than a slot in
   * somebody's division. Drawn out of the same batch, so she costs nothing.
   */
  one(role, x, y, z, heading, bank, pitch, roll = 0, type = null, trim = null,
    holes = null, span = 12, cut = 0, att = null) {
    const key = type && this.batches[type] ? type : (ROLE_TYPE[role] || 'avenger');
    const b = this.batches[key];
    if (!b) return;
    const d = this.dummy;
    d.position.set(x, y, z);
    if (att) d.quaternion.copy(att);
    else d.rotation.set(-pitch, heading, -bank + roll);
    d.scale.setScalar(1);
    d.updateMatrix();
    this.slotM[0].copy(d.matrix);
    this.slotI[0] = 0;
    this.slotN = 1;
    const row = this.holesOn(d.matrix, holes, span, 0, b, key, cut);
    this.body(b, d.matrix, cut, row);
    this.trimParts(b, d.matrix, trim, cut);
    this.stores.hang(key, d.matrix, trim, cut && b.segOf ? (sx, sy, sz) => segGone(b.segOf(sx, sy, sz), cut) : null);
  }

  /**
   * One piece that has come off an aeroplane -- a wing, a tail, an airscrew --
   * on its own way down, at `matrix`, which places it the way it sat on her.
   */
  piece(type, name, matrix) {
    const b = this.batches[type];
    if (!b) return;
    const sg = b.segs[name];
    if (sg) {
      if (sg.n < this.max) {
        const rows = sg.mesh.userData.holeRow;
        if (rows) rows.array[sg.n] = -1;
        sg.mesh.setMatrixAt(sg.n++, matrix);
      }
      return;
    }
    // A moving part, at its hinge.
    for (const q of b.parts) {
      if (q.spec.name !== name || q.n >= this.max) continue;
      this.part.makeRotationFromQuaternion(q.spec.rot);
      this.part.setPosition(q.spec.at);
      this.part.premultiply(matrix);
      q.mesh.setMatrixAt(q.n++, this.part);
    }
  }

  /**
   * Close the frame: draw the aeroplanes that are in the air and no others.
   *
   * An instanced batch draws every instance it is told it has, whatever is in
   * the matrix -- so a batch built to hold ninety-six machines drew ninety-six
   * of them every frame for the whole action, ninety of them parked twenty
   * kilometres under the sea at a thousandth of their size where nobody could
   * see them and nothing could cull them. `count` is the instanced mesh's own
   * word for how many are real, and it stops the batch at the last aeroplane
   * actually flying.
   */
  end() {
    this.holes.end();
    this.stores.end();
    const close = (q) => {
      q.mesh.count = q.n;
      q.mesh.visible = q.n > 0;
      if (!q.n) return;
      sendUsed(q.mesh.instanceMatrix, q.n);
      sendUsed(q.mesh.userData.holeRow, q.n);
    };
    for (const b of Object.values(this.batches)) {
      for (const sg of Object.values(b.segs)) close(sg);
      for (const q of b.parts) close(q);
    }
  }
}
