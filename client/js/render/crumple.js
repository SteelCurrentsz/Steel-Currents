// Steel that bends.
//
// A hole used to be the only thing a hit did to her plating: a ragged window
// with her insides behind it, and the plate round it a fair, gentle dish. That
// is not what a shell, a bomb or another ship's stem does to steel. Look at a
// destroyer back in harbour with her bow stove in, or a battleship's side
// where something hit it: the plate is not gone, it is *there*, crumpled --
// buckled into folds between her frames, dished in and creased, torn open in
// the middle and the torn edges peeled back in tongues of bent plate, painted
// on one side and bare, rust-red and black on the other. A bomb that went off
// under a deck has turned the deck up and over like the lid of a tin.
//
// So three things here, all of them on her own model and in her own frame:
//
//   buckle   the plating round a hit pushed in (or blown out) and creased:
//            a dish with folds across it on two families of crease, puckered
//            round the hole, the plate dragged toward it. A function of where
//            each corner is and nothing else, so a corner shared by two of her
//            buffers moves the same in both and she never cracks open at a
//            seam that was not hit.
//
//   petals   the steel that was in the hole: not deleted, torn into tongues
//            and folded back off the edge of it -- in, for a round that came
//            in from outside; up and out and over, for a burst inside her.
//            Each one is a plate with a curl, a twist, a sag under its own
//            weight and creases of its own, painted on its outside, primer and
//            soot inside, bright where it tore. Some of a big burst's are torn
//            off altogether and go into the air as wreckage.
//
//   crush    her bow or her stern driven back on itself by a collision:
//            shortened, folded like a concertina, twisted and dropped -- her
//            plating, her insides, her lining, her holes and her guns all
//            moved by the same field so none of it is left standing in the air
//            where her stem used to be.
//
// Nothing here costs a draw call more than one: the petals of every hole on a
// ship are one batch, grown as she is hit.

import * as THREE from '../../../vendor/three.module.js';
import { paintOf, ringReach, inRing, LIP } from './plating.js';
import { showWhenReady } from './warmgate.js';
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

// --------------------------------------------------------------- petals ----

/** How finely one petal is drawn: along it, and across it. */
const NS = 7;
const NT = 5;
/** Corners a petal needs: its sheet (two faces, flat shaded) and its torn edge. */
const PETAL_VERTS = (NS - 1) * (NT - 1) * 6 + ((NS - 1) * 2 + (NT - 1)) * 6;
const START = 48;
const MOST = 640;

function flapMaterial() {
  const m = new THREE.MeshPhongMaterial({
    vertexColors: true, flatShading: true, side: THREE.DoubleSide,
    shininess: 22, specular: 0x262626,
  });
  // Painted on the side that faced out of her, primer and soot on the back.
  m.onBeforeCompile = (s) => {
    s.vertexShader = 'attribute vec3 back;\nvarying vec3 vBack;\n'
      + s.vertexShader.replace('#include <color_vertex>', '#include <color_vertex>\n  vBack = back;');
    s.fragmentShader = 'varying vec3 vBack;\n'
      + s.fragmentShader.replace('#include <color_fragment>',
        '#if defined( USE_COLOR )\n  diffuseColor.rgb *= gl_FrontFacing ? vColor.rgb : vBack;\n#endif');
  };
  m.customProgramCacheKey = () => 'steel-flaps-1';
  return m;
}

class Flaps {
  constructor(group) {
    this.group = group;
    this.cap = 0;
    this.n = 0;      // petals written
    this.at = 0;     // next slot (wraps when full)
    this.geo = new THREE.BufferGeometry();
    this.mesh = new THREE.Mesh(this.geo, flapMaterial());
    this.mesh.frustumCulled = false;
    this.mesh.castShadow = false;
    this.mesh.renderOrder = 2;
    this.mesh.userData.noSplit = true;
    this.mesh.userData.alwaysDraw = true;
    this.mesh.raycast = () => {};
    this.grow(START);
    group.add(this.mesh);
    showWhenReady(this.mesh);
  }

  grow(cap) {
    const old = this.cap ? { p: this.pos, c: this.col, b: this.back } : null;
    this.cap = cap;
    const n = cap * PETAL_VERTS * 3;
    this.pos = new Float32Array(n);
    this.col = new Float32Array(n);
    this.back = new Float32Array(n);
    if (old) { this.pos.set(old.p); this.col.set(old.c); this.back.set(old.b); }
    this.geo.dispose();
    this.geo.setAttribute('position', new THREE.BufferAttribute(this.pos, 3).setUsage(THREE.DynamicDrawUsage));
    this.geo.setAttribute('color', new THREE.BufferAttribute(this.col, 3).setUsage(THREE.DynamicDrawUsage));
    this.geo.setAttribute('back', new THREE.BufferAttribute(this.back, 3).setUsage(THREE.DynamicDrawUsage));
    this.geo.boundingSphere = new THREE.Sphere(new THREE.Vector3(), 1e5);
    this.geo.setDrawRange(0, this.n * PETAL_VERTS);
  }

  /** A slot for one more petal: a new one while there is room, else the oldest. */
  slot() {
    if (this.n >= this.cap && this.cap < MOST) this.grow(Math.min(MOST, this.cap * 2));
    if (this.n < this.cap) { const s = this.n++; this.at = this.n % this.cap; return s; }
    const s = this.at;
    this.at = (this.at + 1) % this.cap;
    return s;
  }

  /** Write a petal's corners (from build()) into a slot. */
  put(slot, P, C, B) {
    const o = slot * PETAL_VERTS * 3;
    this.pos.set(P, o); this.col.set(C, o); this.back.set(B, o);
    for (const k of ['position', 'color', 'back']) {
      const a = this.geo.attributes[k];
      a.addUpdateRange(o, PETAL_VERTS * 3);
      a.needsUpdate = true;
    }
    this.geo.setDrawRange(0, this.n * PETAL_VERTS);
  }

  /**
   * The petals whose root `test(x, y, z)` says go: taken out (their slots
   * left empty) and handed back as one geometry in her frame, to go down
   * with the piece of her they were torn from.
   */
  take(test) {
    const out = [];
    const V = PETAL_VERTS * 3;
    for (let s = 0; s < this.n; s++) {
      const o = s * V;
      const P = this.pos;
      if (P[o] === P[o + 3] && P[o + 1] === P[o + 4] && P[o + 2] === P[o + 5] && P[o] === P[o + 6]) continue;
      if (!test(P[o], P[o + 1], P[o + 2])) continue;
      out.push(s);
    }
    if (!out.length) return null;
    const pos = new Float32Array(out.length * V), col = new Float32Array(out.length * V), back = new Float32Array(out.length * V);
    out.forEach((s, i) => {
      const o = s * V;
      pos.set(this.pos.subarray(o, o + V), i * V);
      col.set(this.col.subarray(o, o + V), i * V);
      back.set(this.back.subarray(o, o + V), i * V);
      // Its slot: every corner on one point, drawn as nothing.
      for (let w = o + 3; w < o + V; w += 3) { this.pos[w] = this.pos[o]; this.pos[w + 1] = this.pos[o + 1]; this.pos[w + 2] = this.pos[o + 2]; }
      const a = this.geo.attributes.position;
      a.addUpdateRange(o, V);
      a.needsUpdate = true;
    });
    const g = new THREE.BufferGeometry();
    g.setAttribute('position', new THREE.BufferAttribute(pos, 3));
    g.setAttribute('color', new THREE.BufferAttribute(col, 3));
    g.setAttribute('back', new THREE.BufferAttribute(back, 3));
    return g;
  }

  /** Every corner moved by `fn` (see warp): a crushed bow carries its petals with it. */
  warp(zlo, zhi, fn, D) {
    const P = this.pos;
    let lo = Infinity, hi = -1;
    for (let w = 0; w < this.n * PETAL_VERTS * 3; w += 3) {
      const z = P[w + 2];
      if (z < zlo || z > zhi) continue;
      if (!fn(P[w], P[w + 1], z, D)) continue;
      P[w] += D[0]; P[w + 1] += D[1]; P[w + 2] += D[2];
      if (w < lo) lo = w;
      hi = w;
    }
    if (hi >= 0) {
      const a = this.geo.attributes.position;
      a.addUpdateRange(lo, hi - lo + 3);
      a.needsUpdate = true;
    }
  }

  dispose() {
    this.mesh.removeFromParent();
    this.geo.dispose();
    this.mesh.material.dispose();
  }
}

/**
 * One petal of torn plate, as triangles: { P, C, B } (positions, paint,
 * backs), PETAL_VERTS corners long, in her own frame.
 *
 * `h` is the hinge, where it is still joined to her: the middle of its root
 * on the edge of the hole. `d` is the way into the hole along her plate (the
 * way the petal lay before it was torn), `e` across it, `n` out of her. It is
 * walked out from the hinge as a strip bent through `fold` at its root and
 * `curl` more by its tip, its twist turning across it as it goes, sagging
 * toward `down` (her frame's down) by `sag`, and crumpled all over.
 */
function petal({ h, d, e, n, len, w0, w1, fold, curl, twist, sag, down, th, paint, scorch, seed, crumple }) {
  const rnd = rng(seed);
  // Where its tip tore: ragged, never square.
  const tipAt = [];
  for (let j = 0; j < NT; j++) tipAt.push(0.72 + rnd() * 0.28 - (j === 0 || j === NT - 1 ? 0.12 : 0));
  // Width across it at each station: from its root to its tip, narrowing, and
  // pinched here and there where it tore unevenly.
  const pinch = [];
  for (let i = 0; i < NS; i++) pinch.push(1 - rnd() * 0.18);
  // The spine, walked out from the hinge: a frame at each station.
  const spine = [];
  let p = h.slice();
  let fw = d.slice();
  let up = n.slice();
  const ds = len / (NS - 1);
  for (let i = 0; i < NS; i++) {
    const s = i / (NS - 1);
    // Across, turned by the twist about the way it runs.
    const tw = twist * s;
    const cr = [fw[1] * up[2] - fw[2] * up[1], fw[2] * up[0] - fw[0] * up[2], fw[0] * up[1] - fw[1] * up[0]];
    const ct = Math.cos(tw), st = Math.sin(tw);
    // e is roughly cr (or -cr); keep its sense.
    const sense = cr[0] * e[0] + cr[1] * e[1] + cr[2] * e[2] < 0 ? -1 : 1;
    const ex = [(cr[0] * ct + up[0] * st) * sense, (cr[1] * ct + up[1] * st) * sense, (cr[2] * ct + up[2] * st) * sense];
    const nx = [up[0] * ct - cr[0] * st, up[1] * ct - cr[1] * st, up[2] * ct - cr[2] * st];
    spine.push({ p: p.slice(), e: ex, n: nx, s });
    // The next station: bent through this one's share of the fold.
    const bend = (i === 0 ? fold : 0) + curl / (NS - 1) * (0.6 + 0.8 * s);
    // Rotate fw and up about the across axis (cr) by `bend`, toward -n (in)
    // with a positive fold. (fold < 0 bends it out.)
    const cb = Math.cos(bend), sb = Math.sin(bend);
    const nfw = [fw[0] * cb - up[0] * sb, fw[1] * cb - up[1] * sb, fw[2] * cb - up[2] * sb];
    const nup = [up[0] * cb + fw[0] * sb, up[1] * cb + fw[1] * sb, up[2] * cb + fw[2] * sb];
    // And sagging under its own weight: the way it runs drawn toward down.
    const k = sag * s;
    fw = [nfw[0] + down[0] * k, nfw[1] + down[1] * k, nfw[2] + down[2] * k];
    const fl = Math.hypot(fw[0], fw[1], fw[2]) || 1;
    fw = [fw[0] / fl, fw[1] / fl, fw[2] / fl];
    // Keep up square to it.
    const dd = nup[0] * fw[0] + nup[1] * fw[1] + nup[2] * fw[2];
    up = [nup[0] - fw[0] * dd, nup[1] - fw[1] * dd, nup[2] - fw[2] * dd];
    const ul = Math.hypot(up[0], up[1], up[2]) || 1;
    up = [up[0] / ul, up[1] / ul, up[2] / ul];
    p = [p[0] + fw[0] * ds, p[1] + fw[1] * ds, p[2] + fw[2] * ds];
  }
  // The sheet's corners.
  const G = [];
  const tear = [];
  for (let i = 0; i < NS; i++) {
    const S = spine[i];
    const wid = (w0 + (w1 - w0) * S.s) * pinch[i];
    const row = [];
    for (let j = 0; j < NT; j++) {
      const t = j / (NT - 1) * 2 - 1;
      // Past its torn tip, the sheet is drawn back to the tip line.
      const along = Math.min(S.s, tipAt[j]);
      const S2 = spine[Math.min(NS - 1, Math.round(along * (NS - 1)))];
      const base = along < S.s ? S2 : S;
      const off = t * wid;
      // Creased across and along: the plate folded as it was torn back.
      const cr = crumple * len * (0.12 * crumpleNoise(base.p[0] * 1.3 + t * 1.7, base.p[1] * 1.3, base.p[2] * 1.3 + t, seed)
        + 0.06 * tri(t * 1.5 + rnd() * 0.3) * base.s);
      row.push([
        base.p[0] + base.e[0] * off + base.n[0] * cr,
        base.p[1] + base.e[1] * off + base.n[1] * cr,
        base.p[2] + base.e[2] * off + base.n[2] * cr,
      ]);
    }
    G.push(row);
    tear.push(spine[i].n);
  }
  // Paint: her own on the outside, scraped and blackened toward the tear;
  // primer and soot behind.
  const P = new Float32Array(PETAL_VERTS * 3);
  const C = new Float32Array(PETAL_VERTS * 3);
  const B = new Float32Array(PETAL_VERTS * 3);
  let w = 0;
  const put = (q, c, b) => {
    P[w] = q[0]; P[w + 1] = q[1]; P[w + 2] = q[2];
    C[w] = c[0]; C[w + 1] = c[1]; C[w + 2] = c[2];
    B[w] = b[0]; B[w + 1] = b[1]; B[w + 2] = b[2];
    w += 3;
  };
  const face = (i, j) => {
    const s = i / (NS - 1);
    const t = Math.abs(j / (NT - 1) * 2 - 1);
    const q = G[i][j];
    const blot = vnoise(q[0] * 2.1, q[1] * 2.1, q[2] * 2.1, seed + 3);
    const burnt = Math.min(1, scorch * (0.35 + 0.65 * s) + (blot - 0.55) * 0.9 * scorch);
    const scraped = Math.max(0, (blot - 0.78) * 2.5) * (1 - burnt);
    let c = mix(paint, SOOT, Math.max(0, burnt));
    c = mix(c, TORN_DARK, scraped * 0.6);
    // A bright line of torn steel along its edges, where the plate parted.
    if (s > 0.85 || t > 0.9) c = mix(c, TORN, 0.25 * (1 - Math.max(0, burnt)));
    const back = mix(mix(PRIMER, [paint[0] * 0.75, paint[1] * 0.75, paint[2] * 0.75], 0.4 * (1 - blot)), SOOT, Math.min(1, 0.25 + burnt * 0.9 + blot * 0.2));
    return [c, back];
  };
  for (let i = 0; i + 1 < NS; i++) {
    for (let j = 0; j + 1 < NT; j++) {
      const a = G[i][j], b = G[i + 1][j], c = G[i + 1][j + 1], dq = G[i][j + 1];
      const [ca, ba] = face(i, j), [cb, bb] = face(i + 1, j), [cc, bc] = face(i + 1, j + 1), [cd, bd] = face(i, j + 1);
      // Wound so the painted side faces where the plate's outside faced.
      put(a, ca, ba); put(b, cb, bb); put(dq, cd, bd);
      put(b, cb, bb); put(c, cc, bc); put(dq, cd, bd);
    }
  }
  // The torn edge: a band as thick as the plate round its two sides and tip
  // (not its root, which is still part of her), bright steel.
  const edge = [];
  for (let i = 0; i < NS; i++) edge.push([i, 0]);
  for (let j = 1; j < NT; j++) edge.push([NS - 1, j]);
  for (let i = NS - 2; i >= 0; i--) edge.push([i, NT - 1]);
  for (let k = 0; k + 1 < edge.length; k++) {
    const [i0, j0] = edge[k], [i1, j1] = edge[k + 1];
    const a = G[i0][j0], b = G[i1][j1];
    const na = tear[i0], nb = tear[i1];
    const a2 = [a[0] - na[0] * th, a[1] - na[1] * th, a[2] - na[2] * th];
    const b2 = [b[0] - nb[0] * th, b[1] - nb[1] * th, b[2] - nb[2] * th];
    const k0 = 0.75 + 0.25 * vnoise(a[0] * 5, a[1] * 5, a[2] * 5, seed);
    const c0 = mix(TORN_DARK, TORN, k0 * (1 - scorch * 0.6));
    put(a, c0, c0); put(b, c0, c0); put(b2, c0, c0);
    put(a, c0, c0); put(b2, c0, c0); put(a2, c0, c0);
  }
  return { P, C, B };
}

// --------------------------------------------------------------- crumple ----

export class Crumple {
  /**
   * `view` is the ship's view: her plating (and its walls), her shader holes,
   * her group. Everything here is in her own frame.
   */
  constructor(view) {
    this.view = view;
    this.flaps = null;
    this.D = [0, 0, 0];
  }

  get plating() { return this.view.plating; }

  /** The batch of petals, made when first wanted. */
  get petals() {
    if (!this.flaps) this.flaps = new Flaps(this.view.group);
    return this.flaps;
  }

  /**
   * Move every corner of her plating between `zlo` and `zhi` by `fn(x, y, z,
   * D)`, which writes the move into D and says whether there is one. Her
   * normals are turned with the plate, the centres her hits are looked up by
   * are moved, the cut faces of her holes and the petals already torn go
   * with it, and the fair shape her fittings measure their dents from is
   * moved too -- so a later dent dents the crumpled plate, and does not pull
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
    for (const part of P.parts) {
      if (zhi < part.minZ - 3 || zlo > part.maxZ + 3) continue;
      moved += this.warpPart(part, zlo, zhi, fn, D);
    }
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
    if (this.flaps) this.flaps.warp(zlo, zhi, fn, D);
    return moved;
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
    const stampArr = part.warpSeen || (part.warpSeen = new Uint32Array(Pa.count));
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

  /**
   * The plate round a hit buckled: pushed in (`out` false) or blown out, and
   * creased. (c, n) is the point struck and the way the plate faces there;
   * `r` the hole; `limit` the furthest any corner may move off the plate,
   * which for a hole cut in her shader is inside the slab it cuts (else the
   * plate that ought to be gone comes back out of the hole).
   */
  buckle(c, n, r, { out = false, thick = 0.02, seed = 0, limit = Infinity, power = 1 } = {}) {
    if (!this.plating || !GPU.marks) return 0;
    const rnd = rng(seed + 11);
    // Armour bends less than plating, and a belt hardly at all.
    const give = Math.min(1, Math.max(0.18, 1 - (thick - 0.02) * 4.5));
    const R = r * (out ? 2.6 : 2.2 + rnd() * 0.7) + 0.8;
    let depth = (out ? 0.32 + r * 0.3 : 0.16 + r * 0.24) * give * power;
    depth = Math.min(depth, limit / 1.45, out ? 1.9 : 1.5);
    if (depth < 0.02) return 0;
    // Two ways across the plate.
    let a = Math.abs(n[1]) > 0.8 ? [1, 0, 0] : [0, 1, 0];
    const dt = a[0] * n[0] + a[1] * n[1] + a[2] * n[2];
    a = [a[0] - n[0] * dt, a[1] - n[1] * dt, a[2] - n[2] * dt];
    const al = Math.hypot(...a) || 1;
    a = [a[0] / al, a[1] / al, a[2] / al];
    const b = [n[1] * a[2] - n[2] * a[1], n[2] * a[0] - n[0] * a[2], n[0] * a[1] - n[1] * a[0]];
    // The creases: two families at angles of their own, as long as the
    // frames are apart or the hole is big, and the puckers round the hole.
    const f1 = rnd() * Math.PI, f2 = f1 + 0.9 + rnd() * 1.2;
    const lam = Math.min(4.2, Math.max(1.5, R * 0.42));
    const k1 = [Math.cos(f1) / lam, Math.sin(f1) / lam], k2 = [Math.cos(f2) / (lam * 0.62), Math.sin(f2) / (lam * 0.62)];
    const s1 = rnd(), s2 = rnd(), s3 = rnd() * 6.28;
    const lobes = 4 + Math.floor(rnd() * 4);
    // How far from the plate, either side, is the plate: a deck's beams and a
    // side's frames go with it, the other side of her does not.
    const T = Math.max(1.2, r * 0.45);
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
      const g = Math.exp(-(off / T) * (off / T));
      const k = F * g;
      if (k < 1e-4) return false;
      const crease = 0.55 * tri(u * k1[0] + w * k1[1] + s1) + 0.35 * tri(u * k2[0] + w * k2[1] + s2);
      const th = Math.atan2(w, u);
      const puck = Math.sin(th * lobes + s3) * Math.max(0, 1 - Math.abs(q - 0.4) * 2);
      const cn = crumpleNoise(x * 0.8, y * 0.8, z * 0.8, seed);
      let dn = depth * k * (sign + 0.32 * crease + 0.22 * puck + 0.18 * cn);
      if (dn > limit) dn = limit; else if (dn < -limit) dn = -limit;
      // And the plate dragged toward the hole (in) or away from the burst (out).
      const pull = depth * 0.28 * k * q * (out ? -0.6 : 1);
      const ql = Math.sqrt(rr) || 1;
      const du = -u / ql * pull, dw = -w / ql * pull;
      D[0] = n[0] * dn + a[0] * du + b[0] * dw;
      D[1] = n[1] * dn + a[1] * du + b[1] * dw;
      D[2] = n[2] * dn + a[2] * du + b[2] * dw;
      return true;
    };
    return this.warp(c[2] - R - T, c[2] + R + T, fn);
  }

  /**
   * The steel that was in a hole, torn and folded back off its edge.
   *
   * `c`, `n`, `r` as for buckle; `hole` the shader hole if there is one
   * (its ragged edge is where they are torn from), `out` a burst inside her
   * (they go up and out and over), `power` how hard. Returns the petals torn
   * off altogether, as wreckage cuts, for the caller to throw.
   */
  tear(c, n, r, { out = false, thick = 0.02, seed = 0, hole = null, power = 1, paint = null, down = [0, -1, 0] } = {}) {
    if (!this.plating || !GPU.marks) return [];
    const P = this.plating;
    const rnd = rng(seed + 29);
    let a = Math.abs(n[1]) > 0.8 ? [1, 0, 0] : [0, 1, 0];
    const dt = a[0] * n[0] + a[1] * n[1] + a[2] * n[2];
    a = [a[0] - n[0] * dt, a[1] - n[1] * dt, a[2] - n[2] * dt];
    const al = Math.hypot(...a) || 1;
    a = [a[0] / al, a[1] / al, a[2] / al];
    const b = [n[1] * a[2] - n[2] * a[1], n[2] * a[0] - n[0] * a[2], n[0] * a[1] - n[1] * a[0]];
    // Armour tears in a few stiff tongues; plating in more and floppier ones.
    const give = Math.min(1, Math.max(0.15, 1 - (thick - 0.02) * 4.5));
    const count = Math.max(3, Math.min(out ? 12 : 9, Math.round((out ? 5 : 4) + r * (out ? 1.5 : 1.1) * give + rnd() * 2)));
    // Their widths round the hole, none alike, a gap here and there where a
    // piece went altogether.
    const shares = [];
    let sum = 0;
    for (let i = 0; i < count; i++) { const s = 0.6 + rnd(); shares.push(s); sum += s; }
    const th = Math.max(0.025, Math.min(0.09, thick * 0.9 + 0.015));
    const wall = (out ? 1.15 : 0.95) * Math.min(1, 0.65 + give * 0.4);
    let ang = rnd() * Math.PI * 2;
    const thrown = [];
    const vertical = Math.abs(n[1]) < 0.55;
    for (let i = 0; i < count; i++) {
      const span = (shares[i] / sum) * Math.PI * 2;
      const mid = ang + span / 2;
      ang += span;
      if (rnd() < 0.12) continue;
      const u = [a[0] * Math.cos(mid) + b[0] * Math.sin(mid), a[1] * Math.cos(mid) + b[1] * Math.sin(mid), a[2] * Math.cos(mid) + b[2] * Math.sin(mid)];
      // Its root on the edge of the hole as it is drawn: the shader's ragged
      // line, or the plating's own edge where it was cut out of her.
      const reach = hole ? ringReach(hole[0], hole[1], hole[2], hole[3], n, u) * (0.98 + (LIP - 1) * 0.3) : r * (0.95 + rnd() * 0.2);
      let hx = c[0] + u[0] * reach, hy = c[1] + u[1] * reach, hz = c[2] + u[2] * reach;
      const at = P.nearest(hx, hy, hz, Math.max(1.2, r * 0.6));
      let colour = paint;
      if (at) {
        // On her plate as it is now (buckled), a hair inside it.
        const k = (hx - at[0]) * at[3] + (hy - at[1]) * at[4] + (hz - at[2]) * at[5];
        if (Math.abs(k) < 1.6) { hx -= at[3] * k; hy -= at[4] * k; hz -= at[5] * k; }
        if (!colour) colour = paintOf(P.parts[at[6]], at[7]);
      } else if (!hole) {
        continue;
      }
      colour = colour || [0.36, 0.38, 0.4];
      const e = [-(n[1] * u[2] - n[2] * u[1]), -(n[2] * u[0] - n[0] * u[2]), -(n[0] * u[1] - n[1] * u[0])];
      const half = Math.tan(span / 2) * reach;
      const w0 = Math.max(0.12, Math.min(half * 0.95, reach * 0.9));
      const len = Math.max(0.25, reach * (out ? 0.7 + rnd() * 0.6 : 0.55 + rnd() * 0.5));
      // Folded in (a shell through her from outside) or up and back over
      // (a burst inside her): through more for thin plate.
      const fold = (out ? -1 : 1) * (out ? 0.6 + rnd() * 1.0 : 0.3 + rnd() * 0.7) * wall;
      const curl = (out ? -1 : 1) * (out ? 0.5 + rnd() * 1.7 : 0.2 + rnd() * 1.0) * wall * give;
      const p = petal({
        h: [hx - n[0] * 0.01, hy - n[1] * 0.01, hz - n[2] * 0.01],
        d: [-u[0], -u[1], -u[2]], e, n,
        len, w0, w1: w0 * (0.15 + rnd() * 0.35),
        fold, curl, twist: (rnd() - 0.5) * 1.4 * give,
        // A tongue torn from her side hangs: its own weight pulls it down.
        sag: vertical ? (0.35 + rnd() * 0.6) * give : 0.15 * give,
        down, th,
        paint: colour, scorch: Math.min(1, 0.35 + power * 0.25 + rnd() * 0.3),
        seed: seed * 31 + i * 7 + 1, crumple: 0.6 + 0.6 * give,
      });
      // A big burst tears some of them off altogether.
      if (out && power > 0.9 && rnd() < 0.1 + 0.06 * power) {
        thrown.push(cutOf(p, [hx, hy, hz], [c[0] + n[0] * 0.5, c[1] + n[1] * 0.5, c[2] + n[2] * 0.5], power));
        continue;
      }
      this.petals.put(this.petals.slot(), p.P, p.C, p.B);
    }
    return thrown;
  }

  /**
   * A new hole `h` (holes.list's form) where older petals hung: the plate
   * they hung off is gone, so they come off and fall, as wreckage cuts.
   */
  loose(h, power = 0.3) {
    if (!h) return [];
    return this.fallOff((x, y, z) => inRing(h, x, y, z), power, h);
  }

  /** The petals whose root `test` says hangs off nothing now, as wreckage cuts thrown from `at`. */
  fallOff(test, power = 0.2, at = null) {
    const F = this.flaps;
    if (!F) return [];
    const g = F.take(test);
    if (!g) return [];
    const h = at || [0, 0, 0];
    const P = g.attributes.position.array, C = g.attributes.color.array, B = g.attributes.back.array;
    const V = PETAL_VERTS * 3;
    const out = [];
    for (let o = 0; o < P.length; o += V) {
      out.push(cutOf({ P: P.subarray(o, o + V), C: C.subarray(o, o + V), B: B.subarray(o, o + V) },
        [h[0], h[1], h[2]], at ? [h[0], h[1], h[2]] : [P[o], P[o + 1] + 1, P[o + 2]], power));
    }
    g.dispose();
    return out;
  }

  /**
   * Her bow (`end` 1) or her stern (-1) driven back on itself by `by`
   * metres: shortened, folded, twisted and dropped, over a length of her that
   * is as long as a crush that size crumples. Everything of her there goes
   * the same way -- plating, insides, holes, mountings.
   */
  crush(end, by, seed = 0) {
    const view = this.view;
    if (!this.plating || by <= 0.05) return 0;
    const half = view.cls.hull.length / 2;
    const beam = view.cls.hull.beam / 2;
    const rnd = rng(seed + 5);
    // The crumple zone: three or four times as long as she is shortened, and
    // never more than a third of her.
    const L = Math.min(half * 0.66, Math.max(6, by * (3 + rnd())));
    const tip = end * half * 1.05;
    const z0 = tip - end * L;
    by = Math.min(by, L * 0.45);
    const lam = 2.2 + rnd() * 1.4;
    const ph = rnd() * 6.28;
    const lean = (rnd() - 0.5) * 2;       // twisted to one side
    const droop = 0.2 + rnd() * 0.4;      // and dropped
    const fn = (x, y, z, D) => {
      const s = (z - z0) * end;
      if (s <= 0) return false;
      const sn = Math.min(1.15, s / L);
      const s2 = sn * sn;
      const side = Math.max(-1, Math.min(1, x / Math.max(1, beam)));
      // Concertina'd: folds across her, out and in, growing toward the tip.
      const fold = Math.sin((s / lam) * 6.2832 + ph + y * 0.25);
      const amp = by * 0.26 * sn * (0.6 + 0.4 * Math.abs(fold));
      const cn = crumpleNoise(x * 0.45, y * 0.45, z * 0.45, seed);
      D[0] = amp * fold * side + by * 0.3 * lean * s2 + by * 0.12 * cn * sn;
      D[1] = -by * droop * s2 + amp * 0.35 * Math.cos((s / lam) * 6.2832 + ph) + by * 0.1 * cn * sn;
      D[2] = -end * by * s2 + by * 0.08 * cn * sn;
      return true;
    };
    const zlo = Math.min(z0, tip) - 1, zhi = Math.max(z0, tip) + 1;
    const moved = this.warp(zlo, zhi, fn, true);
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
      // `at` in the world; where it goes, put back into its parent's frame.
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
          // Anything of her drawn on its own (wires, cards, lamps): moved
          // whole, by where its middle is.
          if (!ch.geometry.boundingSphere) ch.geometry.computeBoundingSphere();
          sph.copy(ch.geometry.boundingSphere.center).applyMatrix4(ch.matrixWorld);
          move(ch, sph);
          continue;
        }
        walk(ch);
      }
    };
    walk(g);
    // And the torn steel at her stem: big sheets of her side hanging off
    // the front of the wreck.
    const tipNow = tip - end * by;
    const fb = view.deckY || 6;
    for (let k = 0; k < 2 + Math.floor(rnd() * 3); k++) {
      const sx = (rnd() < 0.5 ? -1 : 1) * beam * (0.05 + rnd() * 0.25);
      const y = fb * (0.1 + rnd() * 0.7);
      const at = this.plating.nearest(sx, y, tipNow - end * rnd() * by, 6);
      if (!at) continue;
      this.tear([at[0], at[1], at[2]], [at[3], at[4], at[5]], 0.6 + by * 0.18, {
        out: rnd() < 0.4, seed: seed + k * 101, power: 0.8,
      });
    }
    return moved;
  }

  dispose() {
    if (this.flaps) this.flaps.dispose();
    this.flaps = null;
  }
}

/** A petal torn off altogether, as wreckage.js takes a piece: centred on itself. */
function cutOf(p, at, from, power) {
  const n = p.P.length / 3;
  let cx = 0, cy = 0, cz = 0;
  for (let i = 0; i < n; i++) { cx += p.P[i * 3]; cy += p.P[i * 3 + 1]; cz += p.P[i * 3 + 2]; }
  cx /= n; cy /= n; cz /= n;
  const pos = new Float32Array(p.P.length);
  for (let i = 0; i < n; i++) {
    pos[i * 3] = p.P[i * 3] - cx; pos[i * 3 + 1] = p.P[i * 3 + 1] - cy; pos[i * 3 + 2] = p.P[i * 3 + 2] - cz;
  }
  const idx = new Uint16Array(n);
  for (let i = 0; i < n; i++) idx[i] = i;
  return { pos, col: p.C.slice(), idx, x: cx, y: cy, z: cz, from: { x: from[0], y: from[1], z: from[2] }, force: 0.8 + power * 0.6 };
}
