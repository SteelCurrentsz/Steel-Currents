// What comes out of a ship when something big lets go.
//
// Several tons of the ship herself, thrown a couple of hundred feet up and
// out: torn plate, deck beams, frames, pipes, rails. This is all of it that is
// big enough to have a shape; the splinters are shards.js's, and the pieces
// that have names (a funnel, a boat) are wreckage.js's.
//
// What makes it look like steel and not like confetti is that it is flown as
// steel. Each piece is a plate or a bar of a thickness of its own, and the air
// pushes on it square to its face, as hard as the square of how fast that face
// is going through it, over how much it weighs: so a sheet of thin plating
// leaves faster than anything, is stopped in fifty yards, and comes down
// sliding and turning over on the air, while a length of deck beam goes on out
// of the picture. Most of it is small. Nearly all of it is cold: only what was
// nearest the burst leaves with its torn edges red, for a second, and only a
// few pieces, still burning, draw a thread of smoke. Where a piece meets the
// sea it throws up a spout the size it earned, and the sea round a ship that
// has been hit is white with them for a few seconds after; what comes down on
// a deck strikes it, skids and stops.
//
// Seven shapes of steel, each a draw, and every piece its own size, proportions
// and colour. And five of what floats: splintered deck planking, a hatch board,
// a crate, a drum and a raft. The steel goes down where it falls; those lie on
// the sea till they are waterlogged (afloat.js).

import * as THREE from '../../../vendor/three.module.js';
import { SmokeTrails } from './trails.js';
import { sendUsed } from './sent.js';
import { afloat, swim, swimming } from './afloat.js';

const G = 9.81;
const RHO = 1.225, STEEL = 7850;

// ---- the shapes: about two metres long, bent and torn ----------------------

/** A mesh being put together: corners, and what each is (paint 0, back 1, torn edge 2). */
class Bits {
  constructor() { this.p = []; this.c = []; this.e = []; this.i = []; }

  v(p, side) {
    const k = side === 2 ? 0.55 : side ? 0.18 : 0.40, r = side === 1 ? 1.35 : 1, b = side === 1 ? 0.7 : 1.04;
    this.p.push(...p); this.c.push(k * r, k, k * b); this.e.push(side === 2 ? 1 : 0);
    return this.p.length / 3 - 1;
  }

  /** A sheet, `at(u, v)` for u and v from 0 to 1, `th` thick, torn round its edge. */
  sheet(nu, nv, at, th) {
    const P = [], N = [];
    for (let j = 0; j <= nv; j++) for (let i = 0; i <= nu; i++) P.push(at(i / nu, j / nv));
    const g = (i, j) => P[Math.max(0, Math.min(nv, j)) * (nu + 1) + Math.max(0, Math.min(nu, i))];
    for (let j = 0; j <= nv; j++) for (let i = 0; i <= nu; i++) {
      const a = g(i - 1, j), b = g(i + 1, j), c = g(i, j - 1), d = g(i, j + 1);
      const u = [0, 1, 2].map((k) => b[k] - a[k]), v = [0, 1, 2].map((k) => d[k] - c[k]);
      const n = [u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0]], l = Math.hypot(...n) || 1;
      N.push(n.map((q) => q / l * th / 2));
    }
    const side = (s, w) => P.map((p, q) => this.v([0, 1, 2].map((k) => p[k] + N[q][k] * s), w));
    const A = side(1, 0), B = side(-1, 1), W = nu + 1;
    for (let j = 0; j < nv; j++) for (let i = 0; i < nu; i++) {
      const q = j * W + i;
      this.i.push(A[q], A[q + 1], A[q + W + 1], A[q], A[q + W + 1], A[q + W]);
      this.i.push(B[q], B[q + W + 1], B[q + 1], B[q], B[q + W], B[q + W + 1]);
    }
    const rim = [];
    for (let i = 0; i < nu; i++) rim.push(i);
    for (let j = 0; j < nv; j++) rim.push(j * W + nu);
    for (let i = nu; i > 0; i--) rim.push(nv * W + i);
    for (let j = nv; j > 0; j--) rim.push(j * W);
    const R = rim.map((q) => [this.v([0, 1, 2].map((k) => P[q][k] + N[q][k]), 2), this.v([0, 1, 2].map((k) => P[q][k] - N[q][k]), 2)]);
    R.forEach(([a, b], k) => { const [c, d] = R[(k + 1) % R.length]; this.i.push(a, b, d, a, d, c); });
  }

  /** A tube along `at(t)`, `r` across, crushed where `flat(t)` says. */
  tube(n, at, r, sides = 6, flat = () => 1) {
    const rings = [];
    for (let k = 0; k <= n; k++) {
      const p = at(k / n), a = at(Math.max(0, (k - 0.5) / n)), b = at(Math.min(1, (k + 0.5) / n));
      const d = new THREE.Vector3(b[0] - a[0], b[1] - a[1], b[2] - a[2]).normalize();
      const u = new THREE.Vector3(0, 1, 0).cross(d).normalize(), w = d.clone().cross(u), f = flat(k / n);
      rings.push(Array.from({ length: sides }, (_, s) => {
        const th = (s / sides) * Math.PI * 2, c = Math.cos(th) * r * (2 - f), q = Math.sin(th) * r * f;
        return this.v([p[0] + u.x * c + w.x * q, p[1] + u.y * c + w.y * q, p[2] + u.z * c + w.z * q], k === 0 || k === n ? 2 : 0);
      }));
    }
    for (let k = 0; k < n; k++) for (let s = 0; s < sides; s++) {
      const t = (s + 1) % sides;
      this.i.push(rings[k][s], rings[k + 1][s], rings[k + 1][t], rings[k][s], rings[k + 1][t], rings[k][t]);
    }
  }

  geometry() {
    const g = new THREE.BufferGeometry();
    g.setAttribute('position', new THREE.Float32BufferAttribute(this.p, 3));
    g.setAttribute('color', new THREE.Float32BufferAttribute(this.c, 3));
    g.setAttribute('torn', new THREE.Float32BufferAttribute(this.e, 1));
    g.setIndex(this.i);
    g.center();
    g.computeVertexNormals();
    return g;
  }
}

/**
 * Where a corner of a plate `L` by `W` has gone: its edges torn back by
 * different amounts, the whole curled about one line and folded along others.
 */
function bent(rnd, L, W, { curl = 1, folds = 2, tear = 0.3 } = {}) {
  const seed = rnd() * 100, h = (a, b) => { const s = Math.sin(a * 127.1 + b * 311.7 + seed) * 43758.5453; return s - Math.floor(s); };
  const F = Array.from({ length: folds }, () => { const a = rnd() * Math.PI; return [Math.cos(a), Math.sin(a), (rnd() - 0.5) * 0.6, (rnd() - 0.5) * 1.3]; });
  const ca = rnd() * 0.8 - 0.4, cx = Math.cos(ca), cy = Math.sin(ca), R = 1 / (Math.max(0.05, curl * (0.35 + 0.9 * rnd())));
  return (u, v) => {
    const edge = (q) => Math.max(0, 1 - Math.min(q, 1 - q) * 5);
    const i = Math.round(u * 20), j = Math.round(v * 20);
    let x = (u - 0.5) * L * (1 - tear * edge(u) * h(j, 1 + (u > 0.5)) * 1.1), y = (v - 0.5) * W * (1 - tear * edge(v) * h(i, 5 + (v > 0.5)) * 1.1);
    x += (h(i, j) - 0.5) * 0.10; y += (h(i + 9, j) - 0.5) * 0.07;
    let z = (h(i, j + 9) - 0.5) * 0.05;
    for (const [a, b, d, k] of F) z += Math.max(0, x * a + y * b - d) * k;
    // Curled round a drum of that radius.
    const s = x * cx + y * cy, t = -x * cy + y * cx, th = s / R;
    const s2 = Math.sin(th) * (R - z), z2 = R - Math.cos(th) * (R - z);
    return [s2 * cx - t * cy, z2, s2 * cy + t * cx];
  };
}

function shapes(rnd) {
  const out = [];
  const make = (fn, area, flat) => { const b = new Bits(); fn(b); out.push({ geo: b.geometry(), area, flat }); };
  // Torn plate, three ways: folded, long and ripped, and rolled up on itself.
  make((b) => b.sheet(6, 5, bent(rnd, 2.0, 1.5, { curl: 0.35, folds: 3, tear: 0.55 }), 0.035), 1, true);
  make((b) => b.sheet(8, 3, bent(rnd, 2.3, 0.7, { curl: 0.7, folds: 2, tear: 0.7 }), 0.035), 1, true);
  make((b) => b.sheet(8, 4, bent(rnd, 2.6, 1.1, { curl: 1.6, folds: 1, tear: 0.6 }), 0.03), 0.8, true);
  // Plate with its frames still on it.
  make((b) => {
    const at = bent(rnd, 2.1, 1.6, { curl: 0.45, folds: 1, tear: 0.5 });
    b.sheet(6, 5, at, 0.035);
    for (const v of [0.3, 0.72]) {
      b.sheet(6, 1, (u, w) => { const p = at(0.06 + u * (0.8 + 0.1 * v), v), q = at(Math.min(1, 0.1 + u * 0.8), v + 0.04); return [p[0] + (q[0] - p[0]) * w * 0.2, p[1] - 0.20 * w, p[2] + 0.02 * w]; }, 0.03);
    }
  }, 1, true);
  // A length of deck beam, bent and twisted.
  make((b) => {
    const k1 = 0.5 + rnd() * 0.5, tw = 0.9;
    const run = (off) => (u, v) => {
      const [a, q] = off(v), th = tw * u, y = a * Math.cos(th) - q * Math.sin(th), z = a * Math.sin(th) + q * Math.cos(th);
      return [(u - 0.5) * 2.4, y + k1 * (u - 0.4) * (u - 0.4), z + 0.25 * u * u * u];
    };
    b.sheet(6, 1, run((v) => [(v - 0.5) * 0.34, 0]), 0.03);
    b.sheet(6, 1, run((v) => [0.17, (v - 0.5) * 0.2]), 0.035);
    b.sheet(6, 1, run((v) => [-0.17, (v - 0.5) * 0.2]), 0.035);
  }, 0.5, false);
  // Pipe, kinked where it was crushed.
  make((b) => b.tube(9, (t) => [(t - 0.5) * 2.4, 0.5 * Math.max(0, t - 0.55) + 0.08 * Math.sin(t * 5), 0.45 * Math.max(0, 0.35 - t)], 0.085, 7,
    (t) => 1 - 0.7 * Math.exp(-(((t - 0.55) / 0.12) ** 2))), 0.5, false);
  // Guard rail: two wires' worth of bar on what is left of its stanchions.
  make((b) => {
    const sag = (t) => 0.35 * Math.sin(t * 3.1) + 0.12 * Math.sin(t * 9);
    for (const y of [0.45, 0.05]) b.tube(8, (t) => [(t - 0.5) * 2.6, y * (1 - 0.5 * t) + 0.1 * Math.sin(t * 7 + y * 5), sag(t)], 0.022, 4);
    for (const t of [0.08, 0.5, 0.86]) b.tube(3, (q) => [(t - 0.5) * 2.6 + 0.12 * q * q, 0.52 * (1 - 0.5 * t) - 0.75 * q, sag(t) + 0.2 * q * q * (t - 0.3)], 0.03, 4);
  }, 0.25, false);
  // And what is not steel. `rho` is what it weighs a cubic metre, as thick as
  // it is; `floats` how high it rides and for how long, and half its thickness.
  const box = (b, x, y, z, l, h, w, skew = 0) => b.sheet(3, 1, (u, v) => [x + (u - 0.5) * l, y + skew * (u - 0.5) + 0.03 * Math.sin(u * 5 + x * 9), z + (v - 0.5) * w * (u < 0.01 || u > 0.99 ? 0.4 + 0.6 * rnd() : 1)], h);
  const add = (fn, more) => { const b = new Bits(); fn(b); out.push({ geo: b.geometry(), area: 0.7, flat: true, ...more }); };
  const WOOD = [0.70, 0.56, 0.40];
  // Deck planking torn up with its ends splintered.
  add((b) => { for (let i = 0; i < 4; i++) box(b, (rnd() - 0.5) * 0.7, (rnd() - 0.5) * 0.04, (i - 1.5) * 0.19, 1.3 + rnd() * 1.1, 0.09, 0.17, (rnd() - 0.5) * 0.1); box(b, -0.2, -0.09, 0, 0.16, 0.10, 0.8); }, { floats: [1.45, 70, 0.10], rho: 620, th: 0.07, tint: WOOD });
  // One plank.
  add((b) => box(b, 0, 0, 0, 2.4, 0.09, 0.2, 0.06), { floats: [1.5, 80, 0.07], rho: 620, th: 0.07, tint: WOOD });
  // A hatch board or a crate broken open.
  add((b) => { box(b, 0, 0.32, 0, 1.0, 0.05, 0.72); box(b, 0, -0.32, 0, 1.0, 0.05, 0.72); for (const s of [-1, 1]) b.sheet(1, 1, (u, v) => [(u - 0.5), (v - 0.5) * 0.66, s * 0.36], 0.05); b.sheet(1, 1, (u, v) => [-0.5, (v - 0.5) * 0.66, (u - 0.5) * 0.72], 0.05); }, { floats: [1.35, 45, 0.3], rho: 300, th: 0.12, tint: [0.62, 0.52, 0.38], least: 0.7 });
  // A drum.
  add((b) => { b.tube(4, (t) => [(t - 0.5) * 1.5, 0, 0], 0.48, 10); for (const s of [-0.75, 0.75]) b.sheet(1, 1, (u, v) => [s, (u - 0.5) * 0.62, (v - 0.5) * 0.62], 0.04); }, { floats: [1.7, 60, 0.42], rho: 260, th: 0.2, tint: [0.42, 0.46, 0.40], least: 0.95, most: 1.25 });
  // A raft: the ring of it, and the grating slung in the middle.
  add((b) => {
    const ring = (t) => { const a = t * Math.PI * 2, c = Math.cos(a), s = Math.sin(a), k = Math.pow(Math.abs(c) ** 3 + Math.abs(s) ** 3, -1 / 3); return [c * k, 0, s * k * 0.62]; };
    b.tube(18, ring, 0.15, 7);
    for (let i = -2; i <= 2; i++) box(b, 0, -0.08, i * 0.19, 1.75, 0.04, 0.10);
    for (const x of [-0.5, 0.5]) box(b, x, -0.11, 0, 0.1, 0.04, 1.05);
  }, { floats: [1.9, 110, 0.16], rho: 190, th: 0.18, tint: [0.62, 0.64, 0.64], least: 2.6, most: 3.4 });
  return out;
}

/** How many of the shapes are steel; the rest float. */
const STEELS = 7;

const Q = new THREE.Quaternion(), V = new THREE.Vector3(), M = new THREE.Matrix4(), S = new THREE.Vector3(), C = new THREE.Color();

export class Debris {
  constructor(scene, ocean, max = 420, trails = null) {
    this.ocean = ocean;
    this.max = max;
    // The most there may be on the sea at once: the oldest make room.
    this.most = Math.round(max * 0.26);
    this.swimmers = 0;
    // A fixed scatter, so every client tears the same shapes.
    let seed = 90210;
    const rnd = () => ((seed = (seed * 16807) % 2147483647) / 2147483647);
    const mat = new THREE.MeshStandardMaterial({ color: 0xffffff, vertexColors: true, flatShading: true, side: THREE.DoubleSide, roughness: 0.62, metalness: 0.35 });
    // Red where it tore, for as long as it stays hot.
    mat.onBeforeCompile = (s) => {
      s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nattribute float torn;\nattribute float heat;\nvarying float vHot;')
        .replace('#include <begin_vertex>', '#include <begin_vertex>\nvHot = heat * (0.12 + 0.88 * torn);');
      s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\nvarying float vHot;')
        .replace('#include <emissivemap_fragment>', '#include <emissivemap_fragment>\ntotalEmissiveRadiance += vec3(2.2, 0.42, 0.05) * vHot * vHot;');
    };
    mat.customProgramCacheKey = () => 'torn-steel';
    this.mat = mat;
    this.kinds = shapes(rnd);
    this.meshes = this.kinds.map(({ geo }) => {
      const m = new THREE.InstancedMesh(geo, mat, max);
      m.instanceMatrix.setUsage(THREE.DynamicDrawUsage);
      // Scorched, painted, bare: each piece its own shade of what it was.
      m.instanceColor = new THREE.InstancedBufferAttribute(new Float32Array(max * 3), 3);
      m.instanceColor.setUsage(THREE.DynamicDrawUsage);
      geo.setAttribute('heat', new THREE.InstancedBufferAttribute(new Float32Array(max), 1).setUsage(THREE.DynamicDrawUsage));
      m.frustumCulled = false;
      m.count = 0;
      scene.add(m);
      return m;
    });
    this.mesh = this.meshes[0];
    this.trails = trails || new SmokeTrails(scene, Math.round(3000 + max * 10));
    this.ownTrails = !trails;
    this.items = [];
    // What it can come down on: the ships about (a function giving their views).
    this.ships = null;
    this.groundAt = null;
  }

  /**
   * Throw wreckage out of a point.
   *
   * `power` is roughly how big the explosion was in ship terms: 1 is a shell
   * bursting inside her, 3 a torpedo, 6 a compartment coming apart, 10 a
   * magazine. It sets how many pieces there are, how big they are and how far
   * they go -- all of which a magazine does more of than a shell, and none of
   * which is a different effect.
   *
   * `burn` is how much of it is hot: none of it, for steel torn by steel in a
   * collision, which throws plating and no fire.
   */
  burst(x, y, z, power = 1, up = 1, burn = 1, { n = null, speed = null, vx = 0, vy = 0, vz = 0, size = null, least = 0.34, wood = 0.17 } = {}) {
    if (!Number.isFinite(x) || !Number.isFinite(y) || !Number.isFinite(z)) return;
    const want = n ?? Math.min(170, Math.round((14 + power * 15) * Math.min(1.2, this.max / 420)));
    const fast = speed ?? 22 + Math.min(20, power) * 6.5;
    const most = size ?? Math.min(5.5, 1.3 + power * 0.28);
    // Ashore there is no ship for hatch boards and rafts to come off.
    if (wood > 0 && this.groundAt && this.groundAt(x, z) > 0.5) wood = 0;
    for (let i = 0; i < want; i++) {
      if (this.items.length >= this.max) {
        // Room made, if it has to be, by what is lying about already.
        const k = this.items.findIndex((q) => q.on || q.wet);
        if (k < 0) break;
        this.items.splice(k, 1);
      }
      // Thrown out in every direction, but weighted upward: a burst inside a
      // hull vents through the deck, because the deck is the thinnest thing
      // over it.
      const a = Math.random() * Math.PI * 2;
      const climb = Math.min(0.98, (0.12 + Math.random() * 0.86) * up);
      const out = Math.sqrt(Math.max(0.03, 1 - climb * climb));
      // Mostly scraps, a few the size of a hatch: each half the size of
      // another is five times as common.
      let s = Math.min(most, least * Math.pow(Math.random() + 1e-3, -1 / 2.3));
      if (Math.random() < wood) {
        // Of what floats, mostly planking; now and then a raft or a drum.
        const r = Math.random(), k = STEELS + (r < 0.42 ? 0 : r < 0.74 ? 1 : r < 0.86 ? 2 : r < 0.94 ? 3 : 4), a2 = Math.random() * Math.PI * 2;
        const v = fast * (0.15 + 0.6 * Math.random()), c = 0.2 + 0.7 * Math.random() * up;
        this.floating(k, Math.min(3.2, s * 1.7), x, y, z, Math.sin(a2) * v + vx, c * v * 1.1 + vy, Math.cos(a2) * v + vz, 0.45 * burn);
        continue;
      }
      const kind = Math.random() < 0.74 ? Math.floor(Math.random() * 3) : 3 + Math.floor(Math.random() * 4);
      const K = this.kinds[kind];
      // Deck plating and bulkheads mostly; a little of it armour-thick.
      const th = (0.005 + 0.013 * Math.random() + (Math.random() < 0.12 ? 0.03 : 0)) * (K.flat ? 1 : 1.6);
      // The same push on less weight: the thin of it leaves fastest.
      const v = fast * (0.15 + 1.2 * Math.pow(Math.random(), 1.5)) * Math.min(1.7, Math.sqrt(0.012 / th)) * Math.min(1.35, Math.pow(0.9 / s, 0.3));
      const hot = Math.random() < 0.45 * burn ? 0.4 + Math.random() * 0.6 : 0;
      const shade = 0.35 + Math.random() * 0.75, warm = Math.random() * 0.12;
      const near = 0.4 * Math.sqrt(power);
      this.items.push({
        x: x + (Math.random() - 0.5) * near * 2, y: y + Math.random() * near, z: z + (Math.random() - 0.5) * near * 2,
        vx: Math.sin(a) * out * v + vx, vy: climb * v * 1.1 + vy, vz: Math.cos(a) * out * v + vz,
        q: new THREE.Quaternion(Math.random() - 0.5, Math.random() - 0.5, Math.random() - 0.5, Math.random() - 0.5).normalize(),
        // Its own tumble: the smaller, the faster.
        wx: (Math.random() - 0.5) * 22 / (0.5 + s), wy: (Math.random() - 0.5) * 22 / (0.5 + s), wz: (Math.random() - 0.5) * 22 / (0.5 + s),
        size: s,
        // Torn unevenly: never the same proportions twice.
        sx: 0.75 + Math.random() * 0.6, sy: 0.6 + Math.random() * 0.8, sz: K.flat ? 0.55 + Math.random() * 0.8 : 0.8 + Math.random() * 0.4,
        shape: kind,
        // The air on it square to its face, and along it, for its weight.
        kn: (0.6 * RHO * K.area) / (STEEL * th), kt: (0.6 * RHO * (K.flat ? 0.05 : 0.45 * K.area)) / (STEEL * th),
        r: shade * (1 + warm), g: shade, b: shade * (1 - warm),
        life: 0, ttl: 26, hot, cool: 0.5 + Math.random() * 0.9,
        // The few still burning draw a thread of smoke, till they are out.
        smoke: Math.random() < (s > 1.4 ? 0.4 : 0.12) * burn ? 0.6 + Math.random() * 1.6 : 0,
        lay: 0, tone: 0.07 + Math.random() * 0.12, wet: false, on: null, still: 0, dim: 1,
      });
    }
  }

  /** One thing that floats, of shape `kind`, thrown. */
  floating(kind, size, x, y, z, vx, vy, vz, scorched = 0) {
    const K = this.kinds[kind], s = Math.max(K.least || 0.7, Math.min(K.most || 3.4, size)), shade = (0.45 + Math.random() * 0.55) * (Math.random() < scorched ? 0.3 : 1);
    const m = K.rho * K.th;
    const p = {
      x, y, z, vx, vy, vz,
      q: new THREE.Quaternion(Math.random() - 0.5, Math.random() - 0.5, Math.random() - 0.5, Math.random() - 0.5).normalize(),
      wx: (Math.random() - 0.5) * 9 / s, wy: (Math.random() - 0.5) * 9 / s, wz: (Math.random() - 0.5) * 9 / s,
      size: s, sx: K.most ? 1 : 0.8 + Math.random() * 0.5, sy: 1, sz: K.most ? 1 : 0.7 + Math.random() * 0.6, shape: kind,
      kn: (0.6 * RHO * K.area) / m, kt: (0.6 * RHO * 0.12) / m,
      r: K.tint[0] * shade, g: K.tint[1] * shade, b: K.tint[2] * shade,
      life: 0, ttl: 30, hot: 0, cool: 1, smoke: 0, lay: 0, tone: 0.1, wet: false, on: null, still: 0, dim: 1,
    };
    this.items.push(p);
    return p;
  }

  /**
   * What comes up off a ship that has gone under: planking, rafts, drums and
   * boards, breaking the surface over her for as long as they are let go.
   */
  flotsam(x, z, len, heading, n = 12) {
    for (let i = 0; i < n; i++) {
      if (this.items.length >= this.max && !this.makeRoom()) return;
      const r = Math.random(), k = STEELS + (r < 0.38 ? 0 : r < 0.68 ? 1 : r < 0.8 ? 2 : r < 0.9 ? 3 : 4), a = (Math.random() - 0.5) * len, b = (Math.random() - 0.5) * len * 0.22;
      const p = this.floating(k, 0.8 + Math.random() * 1.6, x + Math.sin(heading) * a + Math.cos(heading) * b, -3 - Math.random() * 7, z + Math.cos(heading) * a - Math.sin(heading) * b, 0, 1, 0, 0.3);
      this.wetted(p, 1);
    }
  }

  /** An atomic burst's front going over what lies on the sea or the ground between `r0` and `r1` of it: driven on, away from it. */
  gale(x, z, r0, r1, v) {
    for (const p of this.items) {
      const dx = p.x - x, dz = p.z - z, d = Math.hypot(dx, dz);
      if (d < r0 || d >= r1 || (p.wet && !(p.fl && swimming(p.fl)))) continue;
      const k = v * (0.4 + Math.random() * 0.8) * (p.wet ? 0.5 : 1);
      p.vx += (dx / (d || 1)) * k; p.vz += (dz / (d || 1)) * k; p.vy += k * 0.25;
      p.wx += (Math.random() - 0.5) * 6; p.wz += (Math.random() - 0.5) * 6;
    }
  }

  /** Room made by what has been lying about longest. */
  makeRoom() {
    const k = this.items.findIndex((q) => q.on || q.wet);
    if (k < 0) return false;
    this.items.splice(k, 1);
    return true;
  }

  /** It is on the sea now, and stays there a while. */
  wetted(p, longer = 1) {
    const K = this.kinds[p.shape], k = p.size / 2;
    if (++this.swimmers > this.most) {
      // The one that has been there longest fills, and goes.
      const old = this.items.find((q) => q.fl && swimming(q.fl));
      if (old) old.fl.lift = 0.96;
    }
    p.wet = true;
    p.fl = afloat({ lift: K.floats[0], keeps: K.floats[1] * longer * (0.45 + Math.random() * 1.1), h: K.floats[2] * k, r: p.size * 0.5 });
    p.ttl = 1e9;
  }

  update(dt) {
    if (this.ownTrails) this.trails.update(dt);
    if (!this.items.length) { for (const m of this.meshes) m.count = 0; return; }
    const counts = new Array(this.meshes.length).fill(0);
    let live = 0, swimmers = 0;
    const sea = this.sea || (this.sea = (x, z) => (this.ocean ? this.ocean.heightAt(x, z) : 0));
    const steps = Math.max(1, Math.min(4, Math.ceil(dt / 0.017))), h = dt / steps;
    for (let i = 0; i < this.items.length; i++) {
      const p = this.items[i];
      p.life += dt;
      if (p.fl) {
        if (!swim(p, p.fl, dt, sea)) p.ttl = 0;
        else if (swimming(p.fl)) swimmers++;
      } else for (let k = 0; k < steps; k++) this.fly(p, h);
      if (p.life >= p.ttl) continue;
      const s = p.shape, n = counts[s]++, m = this.meshes[s];
      const k = p.size / 2;
      M.compose(V.set(p.x, p.y, p.z), p.q, S.set(k * p.sx, k * p.sy, k * p.sz));
      m.setMatrixAt(n, M);
      m.setColorAt(n, C.setRGB(p.r, p.g, p.b));
      m.geometry.attributes.heat.setX(n, p.hot * Math.exp(-p.life / p.cool));
      this.items[live++] = p;
    }
    this.items.length = live;
    this.swimmers = swimmers;
    this.meshes.forEach((m, s) => {
      m.count = counts[s];
      if (!counts[s]) return;
      sendUsed(m.instanceMatrix, counts[s]);
      sendUsed(m.instanceColor, counts[s]);
      sendUsed(m.geometry.attributes.heat, counts[s]);
    });
  }

  fly(p, dt) {
    if (p.on) { this.lie(p, dt); return; }
    const sp = Math.hypot(p.vx, p.vy, p.vz);
    // Which way its face looks.
    const { x: a, y: b, z: c, w } = p.q;
    const nx = 2 * (a * b - w * c), ny = 1 - 2 * (a * a + c * c), nz = 2 * (b * c + w * a);
    const vn = p.vx * nx + p.vy * ny + p.vz * nz;
    // Square to its face, taken off as much as there is and never more.
    const kn = p.wet ? p.kn * 60 : p.kn, kt = p.wet ? p.kt * 200 : p.kt;
    const dn = vn * (1 - 1 / (1 + kn * Math.abs(vn) * dt)), t = 1 / (1 + kt * sp * dt);
    p.vx = (p.vx - dn * nx) * t; p.vy = (p.vy - dn * ny) * t - (p.wet ? 7 : G) * dt; p.vz = (p.vz - dn * nz) * t;
    // The air turning it: a plate flown edge on is thrown broadside, and goes
    // on over. More of it on what is light for its size.
    if (sp > 1) {
      const push = Math.min(9, p.kn * sp * 14) * dt * (vn / sp);
      p.wx += (ny * p.vz - nz * p.vy) / sp * push * 8; p.wy += (nz * p.vx - nx * p.vz) / sp * push * 8; p.wz += (nx * p.vy - ny * p.vx) / sp * push * 8;
    }
    const wd = Math.exp(-dt * (p.wet ? 3 : 0.12 + p.kn * 9));
    p.wx *= wd; p.wy *= wd; p.wz *= wd;
    turn(p, p.wx, p.wy, p.wz, dt);
    p.x += p.vx * dt; p.y += p.vy * dt; p.z += p.vz * dt;
    if (p.wet) return;
    if (p.smoke > 0) this.trail(p, sp, dt);
    const sea = this.ocean ? this.ocean.heightAt(p.x, p.z) : 0;
    const floor = this.groundAt ? this.groundAt(p.x, p.z) : -1e9;
    if (floor > sea && p.y <= floor) { this.strike(p, null, [floor, 0, 1, 0], 0); return; }
    if (p.y <= sea) {
      p.wet = true;
      p.y = sea;
      p.ttl = Math.min(p.ttl, p.life + 3.2);
      if (this.onSplash) this.onSplash(p.x, p.z, p.size, sp);
      p.vx *= 0.25; p.vz *= 0.25; p.vy *= 0.25; p.smoke = 0; p.hot = 0;
      if (this.kinds[p.shape].floats) this.wetted(p);
      return;
    }
    if (p.vy < 0 && this.ships) this.deck(p);
  }

  /** Whether it has come down on somebody. */
  deck(p) {
    for (const v of this.ships()) {
      const g = v.group, H = v.cls?.hull;
      if (!g || !g.visible || !H || !v.surfaceUnder) continue;
      const dx = p.x - g.position.x, dz = p.z - g.position.z;
      if (dx * dx + dz * dz > H.length * H.length * 0.27 || p.y > g.position.y + 45) continue;
      const l = g.worldToLocal(V.set(p.x, p.y, p.z));
      if (Math.abs(l.x) > H.beam * 0.6 || Math.abs(l.z) > H.length * 0.52) continue;
      const f = v.surfaceUnder(l.x, l.y - 0.1, l.z, 0.1 - p.vy * 0.034);
      if (f && f[0] > 0.5 && l.y <= f[0] + 0.1) { this.strike(p, v, f, l); return; }
    }
  }

  /** Down on something hard: a bounce, a skid, and it lies there. */
  strike(p, v, f) {
    const g = v && v.group;
    const n = S.set(f[1], f[2], f[3]);
    if (g) n.transformDirection(g.matrixWorld);
    const vn = p.vx * n.x + p.vy * n.y + p.vz * n.z;
    if (vn > 0) return;
    const hit = -vn;
    // Half of what it had along the deck, and a fifth of what it had into it.
    p.vx = (p.vx - vn * n.x) * 0.5 - vn * n.x * 0.2; p.vy = (p.vy - vn * n.y) * 0.5 - vn * n.y * 0.2; p.vz = (p.vz - vn * n.z) * 0.5 - vn * n.z * 0.2;
    p.wx *= -0.4; p.wy *= 0.4; p.wz *= -0.4;
    if (g) { const w = g.localToWorld(V.set(V.x, f[0] + 0.06, V.z)); p.x = w.x; p.y = w.y; p.z = w.z; } else p.y = f[0] + 0.06;
    if (hit > 12 && this.onStrike) this.onStrike(p.x, p.y, p.z, p.size);
    if (hit > 2.2) return;
    // Lying flat, on whatever it is lying on.
    p.on = g || 'ground';
    p.smoke = 0;
    p.ttl = p.life + 7 + Math.random() * 5;
    const up = V.set(0, 1, 0).applyQuaternion(p.q);
    if (up.dot(n) < 0) n.negate();
    p.q.premultiply(Q.setFromUnitVectors(up, n));
    if (g) { p.lp = g.worldToLocal(new THREE.Vector3(p.x, p.y, p.z)); p.lq = g.getWorldQuaternion(new THREE.Quaternion()).invert().multiply(p.q); }
  }

  lie(p, dt) {
    // Cleared away at the last by going down into what it lies on.
    const going = Math.max(0, 1 - (p.ttl - p.life) / 2) * 0.5 * p.size;
    if (p.on === 'ground') { p.y -= going * dt; return; }
    const g = p.on;
    if (!g.parent || !g.visible) { p.ttl = 0; return; }
    p.lp.y -= going * dt;
    const w = g.localToWorld(V.copy(p.lp));
    p.x = w.x; p.y = w.y; p.z = w.z;
    p.q.copy(g.getWorldQuaternion(Q)).multiply(p.lq);
  }

  /** A thread of smoke, laid by how far it has gone. */
  trail(p, sp, dt) {
    p.smoke -= dt;
    p.lay -= sp * dt;
    if (p.lay > 0) return;
    // Thinner as it cools.
    const f = Math.min(1, p.smoke / 0.9), w = (0.30 + 0.32 * p.size) * (0.45 + 0.55 * f);
    p.lay = w * 0.8;
    this.trails.puff(p.x, p.y, p.z, p.vx * 0.03 + (Math.random() - 0.5) * 0.7, 0.2 + Math.random() * 0.5, p.vz * 0.03 + (Math.random() - 0.5) * 0.7, {
      life: (0.8 + Math.random() * 1.1) * (0.5 + 0.5 * f), size: w, grow: w * (1.0 + Math.random() * 0.9), burn: 0, tone: p.tone + 0.1 * (1 - f),
    });
  }

  dispose() {
    for (const m of this.meshes) { m.removeFromParent(); m.geometry.dispose(); m.dispose(); }
    this.mat.dispose();
  }
}

/** Turned by (wx, wy, wz) radians a second for dt. */
function turn(p, wx, wy, wz, dt) {
  const w = Math.hypot(wx, wy, wz), a = w * dt * 0.5;
  if (a < 1e-6) return;
  const s = Math.sin(a) / w;
  Q.set(wx * s, wy * s, wz * s, Math.cos(a));
  p.q.premultiply(Q);
  p.q.normalize();
}
