// The lids her missiles go up through, opening and shutting.
//
// Her model draws every one of them -- the ninety hatches of a Mk 41, the
// eight round lids of an S-300F drum, the caps on a Vulcan's tubes -- but as
// part of her deck, one skin with everything round it. So a lid is cut out of
// her own faces when it is told to open: her triangles that cross its edge are
// folded away, what of them lies outside it is drawn as it was, what lies
// inside becomes the lid and swings on its hinge, and under it is the cell.
// When it has shut again her own triangles are put back and the pieces are
// gone, so a ship not firing costs nothing, her model is never changed, and
// what a hit does to her plating (plating.js works by triangle number) goes on
// as if there were no lid there.
//
// A canister's cover is not a lid: it is a thin dome the missile goes through,
// or that is blown off, and it does not come back (`burst`).
//
// Everything here is in her own frame, metres: +x port, +y up, +z ahead.

import * as THREE from '../../../vendor/three.module.js';
import { SHIP_CLASSES } from '../../../shared/ships.js';
import { TRAINED, cellOf } from '../../../shared/launch.js';
import { buildMissile } from './missiles.js';

const wellMat = new THREE.MeshLambertMaterial({ vertexColors: true, side: THREE.DoubleSide });
const underMat = new THREE.MeshLambertMaterial({ color: 0x55585a, side: THREE.DoubleSide });
const armMat = new THREE.MeshLambertMaterial({ color: 0x7d8184 });
const roundMat = new THREE.MeshLambertMaterial({ color: 0xc3c8bd });

const V = (x, y, z) => new THREE.Vector3(x, y, z);
const UP = V(0, 1, 0);
const rect = (hu, hv) => [[-hu, -hv], [hu, -hv], [hu, hv], [-hu, hv]];
// The Nakhimov's Granit lids have their corners cut off.
const NAKH_LID = [[-1.58, -1.13], [-1.18, -1.73], [1.18, -1.73], [1.58, -1.13], [1.58, 1.13], [1.18, 1.73], [-1.18, 1.73], [-1.58, 1.13]];
const disc = (r, n = 16) => Array.from({ length: n }, (_, i) => {
  const a = ((i + 0.5) / n) * Math.PI * 2;
  return [Math.cos(a) * r, Math.sin(a) * r];
});

/**
 * What opens for a round: a list of { key, o, n, a, h, shape, cap, top, deep,
 * open, burst }. `o` is the middle of the lid's top, `n` square to it, `a` the
 * way its tube runs (up out of her), `h` toward its hinge, `shape` its outline
 * across (u, square to `h`) and along `h` (v). `cap` is how thick a slice of
 * her under `o` goes with it, `top` how much over, `deep` how far the cell
 * under it goes down.
 */
const LIDS = {
  burke: (kind, at, M) => {
    if (kind === 'harpoon') return [canister(M, at, 0.235)];
    return mk41(M, at);
  },
  cdg: (kind, at, M) => {
    if (kind !== 'aster15') return [];
    // Eight cells to a module, four a side of its uptake: each lid hinged on
    // the outside. The pair forward lies on a slant with her sponson.
    const [x, y, z] = M.tubes[at];
    const row = Math.floor(at / 4);
    const slant = row < 4 ? Math.atan2(0.327, 0.945) : 0;
    const side = row % 2 ? 1 : -1;
    const h = V(Math.sin(slant), 0, Math.cos(slant)).multiplyScalar(side);
    const c = V(0, 0, 0);
    for (let i = 0; i < 8; i++) { const t = M.tubes[(row >> 1) * 8 + i]; c.add(V(t[0], t[1], t[2]).multiplyScalar(1 / 8)); }
    return [
      { key: at, o: V(x, y + 0.02, z), n: UP, a: UP, h, shape: rect(0.29, 0.52), cap: 0.08, top: 0.15, deep: 5.4, open: 1.9 },
      { key: `u${row >> 1}`, o: c, n: UP, a: UP, h, shape: rect(1.2, 0.09), cap: 0.12, top: 0.1, deep: 3, open: 1.6, uptake: true },
    ];
  },
  slava: (kind, at, M) => {
    const [x, y, z] = M.tubes[at] || [];
    if (kind === 'osa') return osaWell(M.rails[at], at);
    if (kind === 'vulcan') return [tubeCap(M, at, { r: 1.12, cap: 0.14, top: 0.4, deep: 2.4 })];
    if (kind !== 's300') return [];
    // One of eight round a drum, hinged on the outside of the ring.
    const i = at % 8, a = ((i + 0.5) * Math.PI) / 4;
    return [{ key: at, o: V(x, y, z), n: UP, a: UP, h: V(Math.sin(a), 0, Math.cos(a)), shape: disc(0.5), cap: 0.18, top: 0.1, deep: 8, open: 1.75 }];
  },
  nakhimov: (kind, at, M) => {
    const [x, y, z] = M.tubes[at];
    if (kind === 'granit') return [{ ...deckHatch(M, at, x > 3 || (x < 0 && x > -3) ? 1 : -1, 1.7, 1.55), shape: NAKH_LID }];
    // One hatch to a drum, each round brought round under it in turn.
    return [{ key: `d${x},${z}`, o: V(x, y, z), n: UP, a: UP, h: V(Math.sign(x) || 1, 0, 0), shape: rect(0.8, 1.12), cap: 0.2, top: 0.12, deep: 8, open: 1.75 }];
  },
  kuznetsov: (kind, at, M) => {
    const [x, y, z] = M.tubes[at];
    if (kind === 'granit') return [deckHatch(M, at, Math.sign(x), 1.03, 1.73)];
    const s = Math.sign(x);
    return [{ key: `d${x},${z}`, o: V(x, y, z), n: UP, a: UP, h: V(s * 0.72, 0, 0.69).normalize(), shape: disc(0.31), cap: 0.1, top: 0.08, deep: 3.6, open: 1.75 }];
  },
  sovremenny: (kind, at, M) => (kind === 'sunburn' ? [tubeCap(M, at, { r: 0.8, cap: 0.22, top: 0.9, deep: 2.4 })] : []),
  missouri: (kind, at, M) => (kind === 'harpoon' ? [canister(M, at, 0.2)] : []),
};

/** A Mk 41's cell and the uptake of its module: two rows of four hatches, back to back, each hinged away from the uptake between them. */
function mk41(M, at) {
  const cells = M.vls.cells;
  const [x, y, z] = cells[at];
  const zs = [...new Set(cells.filter((c) => (c[2] > 0) === (z > 0)).map((c) => c[2]))].sort((a, b) => a - b);
  const i = zs.indexOf(z);
  const side = i % 2 ? 1 : -1;
  const mate = zs[i - side];
  const h = V(0, 0, side);
  const mod = `${x > 0 ? 'p' : 's'}${(zs[Math.min(i, i - side)]).toFixed(1)}`;
  return [
    { key: at, o: V(x, y, z + side * 0.04), n: UP, a: UP, h, shape: rect(0.37, 0.4), cap: 0.07, top: 0.12, deep: 7.4, open: 1.95 },
    { key: `u${mod}`, o: V(x > 0 ? 1.6 : -1.66, y - 0.1, (z + mate) / 2), n: UP, a: UP, h, shape: rect(1.45, 0.06), cap: 0.1, top: 0.12, deep: 3, open: 1.6, uptake: true },
  ];
}

/** Which way a canister points, and the way up across it. */
function tubeFrame(M, at) {
  const [x, y, z, b, e] = M.tubes[at];
  const bear = Number.isFinite(b) ? b : x < 0 ? -Math.PI / 2 : Math.PI / 2;
  const el = Number.isFinite(e) ? e : M.tubeElev;
  const c = Math.cos(el), s = Math.sin(el);
  const sb = Math.sin(bear), cb = Math.cos(bear);
  return { o: V(x, y, z), a: V(sb * c, s, cb * c), h: V(-sb * s, c, -cb * s) };
}
/** The cap on the mouth of a tube, hinged at its top. */
function tubeCap(M, at, { r, cap, top, deep }) {
  const { o, a, h } = tubeFrame(M, at);
  return { key: at, o, n: a, a, h, shape: disc(r), cap, top, deep, open: 1.9 };
}
/** The thin cover on a canister, gone through. */
function canister(M, at, r) {
  const { o, a, h } = tubeFrame(M, at);
  return { key: at, o, n: a, a, h, shape: disc(r, 12), cap: 0.35, top: 0.6, deep: 1.2, burst: true };
}
/** A hatch lying in her deck over a tube that slopes up toward her bow. */
function deckHatch(M, at, side, hw, hl) {
  const { o, a } = tubeFrame(M, at);
  return { key: at, o, n: UP, a, h: V(side, 0, 0), shape: rect(hl, hw), cap: 0.25, top: 0.25, deep: 8, open: 1.8 };
}
/** The two leaves over an OSA-M's well, and the launcher that comes up through them. */
function osaWell(rail, i) {
  const [x, , z] = rail;
  const half = Array.from({ length: 9 }, (_, k) => {
    const a = (k / 8) * Math.PI;
    return [Math.cos(a) * 1.44, Math.sin(a) * 1.44];
  });
  return [1, -1].map((s) => ({
    key: `o${i}${s}`, o: V(x, 6.82, z), n: UP, a: UP, h: V(0, 0, s), shape: half, cap: 0.25, top: 0.12, deep: 3.4, open: 1.65, rise: s > 0 ? rail : null, stay: 9,
  }));
}

/**
 * Launcher arms her model draws as part of her: [the middle of its turntable,
 * across, along], the height everything over which goes round, the trunnion its
 * rail is raised on, and what sits on the rail.
 */
const ARMS = {
  sovremenny: [
    { x: 0, z: 34.97, y: 10.56, r: 2.2, trunnion: [12.65, 34.97], half: 0.54, round: 'g', on: 0.68 },
    { x: 0, z: -43.6, y: 7.66, r: 2.2, trunnion: [9.75, -43.6], half: 0.54, round: 'g', on: 0.68 },
  ],
};
const ARM_ELEV = 0.62;

// ------------------------------------------------------------------ cutting --

/** Split a polygon of vertices by a plane: what is on its near side, and what is beyond it. */
function split(poly, nx, ny, nz, d) {
  const near = [], far = [];
  const n = poly.length;
  for (let i = 0; i < n; i++) {
    const a = poly[i], b = poly[(i + 1) % n];
    const da = a[0] * nx + a[1] * ny + a[2] * nz - d;
    const db = b[0] * nx + b[1] * ny + b[2] * nz - d;
    if (da <= 0) near.push(a); else far.push(a);
    if ((da < 0 && db > 0) || (da > 0 && db < 0)) {
      const u = da / (da - db);
      const m = a.map((q, k) => q + (b[k] - q) * u);
      near.push(m); far.push(m);
    }
  }
  return [near.length > 2 ? near : null, far.length > 2 ? far : null];
}

class Lid {
  constructor(hatches, spec) {
    this.at = hatches;
    this.spec = spec;
    const { o, a, h, shape, n } = spec;
    this.s = V(0, 0, 0).crossVectors(h, n).normalize();
    this.pts = shape.map(([u, v]) => o.clone().addScaledVector(this.s, u).addScaledVector(h, v));
    // Its sides, each a plane running down along its tube, looking out.
    const mid = this.pts.reduce((q, p) => q.addScaledVector(p, 1 / this.pts.length), V(0, 0, 0));
    this.planes = this.pts.map((p, i) => {
      const e = this.pts[(i + 1) % this.pts.length].clone().sub(p);
      const q = e.cross(a).normalize();
      if (q.dot(mid.clone().sub(p)) > 0) q.negate();
      return [q.x, q.y, q.z, q.dot(p)];
    });
    this.planes.push([n.x, n.y, n.z, n.dot(o) + spec.top], [-n.x, -n.y, -n.z, -n.dot(o) + spec.deep]);
    this.cut = [n.x, n.y, n.z, n.dot(o) - spec.cap];
    this.box = new THREE.Box3().setFromPoints(this.pts);
    const slant = spec.deep / Math.max(0.2, a.dot(n));
    for (const p of this.pts) {
      this.box.expandByPoint(p.clone().addScaledVector(a, -slant));
      this.box.expandByPoint(p.clone().addScaledVector(a, spec.top / Math.max(0.2, a.dot(n))));
    }
    this.angle = 0;
    this.want = 0;
    this.rate = 1;
    this.wait = 0;
    this.up = null;
    this.folded = [];
  }

  /** Cut it free of her: her own faces across it put aside, and it, what is round it and the cell under it drawn instead. */
  lift() {
    const { spec, at } = this;
    const g = this.up = new THREE.Group();
    g.userData.dynamic = true;
    const rest = new Map(), lid = new Map();
    const put = (map, src, poly) => {
      let list = map.get(src);
      if (!list) map.set(src, list = []);
      for (let i = 1; i + 1 < poly.length; i++) list.push(poly[0], poly[i], poly[i + 1]);
    };
    const B = this.box;
    for (const mesh of at.meshes()) {
      const geo = mesh.geometry, idx = geo.index, P = geo.attributes.position;
      if (!idx) continue;
      const names = Object.keys(geo.attributes).filter((k) => k !== 'position');
      const read = (i) => {
        const v = [P.getX(i), P.getY(i), P.getZ(i)];
        for (const k of names) { const A = geo.attributes[k]; for (let c = 0; c < A.itemSize; c++) v.push(A.getComponent(i, c)); }
        return v;
      };
      const ia = idx.array;
      let lo = Infinity, hi = -1;
      for (const t of at.near(mesh, this)) {
        const o = t * 3;
        const i0 = ia[o], i1 = ia[o + 1], i2 = ia[o + 2];
        if (i0 === i1 || i1 === i2 || i0 === i2) continue;
        const x0 = P.getX(i0), x1 = P.getX(i1), x2 = P.getX(i2);
        if (Math.min(x0, x1, x2) > B.max.x || Math.max(x0, x1, x2) < B.min.x) continue;
        const z0 = P.getZ(i0), z1 = P.getZ(i1), z2 = P.getZ(i2);
        if (Math.min(z0, z1, z2) > B.max.z || Math.max(z0, z1, z2) < B.min.z) continue;
        const y0 = P.getY(i0), y1 = P.getY(i1), y2 = P.getY(i2);
        if (Math.min(y0, y1, y2) > B.max.y || Math.max(y0, y1, y2) < B.min.y) continue;
        let poly = [read(i0), read(i1), read(i2)];
        const outs = [];
        for (const [nx, ny, nz, d] of this.planes) {
          const [near, far] = split(poly, nx, ny, nz, d);
          if (far) outs.push(far);
          poly = near;
          if (!poly) break;
        }
        if (!poly) continue;
        this.folded.push([mesh, o, i0, i1, i2]);
        ia[o + 1] = i0; ia[o + 2] = i0;
        lo = Math.min(lo, o); hi = Math.max(hi, o + 3);
        for (const p of outs) put(rest, mesh, p);
        const top = split(poly, ...this.cut)[1];
        if (top && !spec.burst) put(lid, mesh, top);
      }
      if (hi > 0) { idx.addUpdateRange?.(lo, hi - lo); idx.needsUpdate = true; }
    }
    const build = (map, into) => {
      for (const [src, verts] of map) {
        const G = new THREE.BufferGeometry();
        G.setAttribute('position', new THREE.BufferAttribute(new Float32Array(verts.flatMap((v) => v.slice(0, 3))), 3));
        let c = 3;
        for (const k of Object.keys(src.geometry.attributes)) {
          if (k === 'position') continue;
          const w = src.geometry.attributes[k].itemSize;
          const from = c;
          G.setAttribute(k, new THREE.BufferAttribute(new Float32Array(verts.flatMap((v) => v.slice(from, from + w))), w));
          c += w;
        }
        const m = new THREE.Mesh(G, src.material);
        m.castShadow = src.castShadow; m.receiveShadow = src.receiveShadow;
        into.add(m);
      }
    };
    build(rest, g);
    // The lid on its hinge, with a plate behind it so it has an inside.
    this.hinge = new THREE.Group();
    const hv = Math.max(...spec.shape.map((p) => p[1]));
    const hp = spec.o.clone().addScaledVector(spec.h, hv);
    this.hinge.position.copy(hp);
    if (!spec.burst) {
      const inner = new THREE.Group();
      inner.position.copy(hp).negate();
      build(lid, inner);
      const mid = this.pts.reduce((q, p) => q.addScaledVector(p, 1 / this.pts.length), V(0, 0, 0));
      const at0 = (p, d, k) => mid.clone().lerp(p, k).addScaledVector(spec.n, -d);
      const inside = [];
      const n = this.pts.length;
      const t0 = Math.min(0.03, spec.cap * 0.5), t1 = Math.max(0.06, spec.cap);
      for (let i = 0; i < n; i++) {
        const p = this.pts[i], q = this.pts[(i + 1) % n];
        const a = at0(p, t0, 0.99), b = at0(q, t0, 0.99), c = at0(q, t1, 0.94), d = at0(p, t1, 0.94), e = mid.clone().addScaledVector(spec.n, -t1);
        for (const v of [a, b, c, a, c, d, d, c, e]) inside.push(v.x, v.y, v.z);
      }
      const G = new THREE.BufferGeometry();
      G.setAttribute('position', new THREE.Float32BufferAttribute(inside, 3));
      G.computeVertexNormals();
      inner.add(new THREE.Mesh(G, underMat));
      this.hinge.add(inner);
    }
    g.add(this.hinge);
    this.well(g);
    if (spec.rise) this.launcher(g, spec.rise);
    at.group.add(g);
  }

  /** The cell under it: its walls, dark to black as they go down. */
  well(g) {
    const { spec } = this;
    const run = spec.deep / Math.max(0.2, spec.a.dot(spec.n));
    const pos = [], col = [];
    const n = this.pts.length;
    const push = (p, k) => { pos.push(p.x, p.y, p.z); col.push(k, k, k * 1.02); };
    const down = (p, s) => p.clone().addScaledVector(spec.a, -s).addScaledVector(spec.n, -0.015);
    for (let i = 0; i < n; i++) {
      const p = this.pts[i], q = this.pts[(i + 1) % n];
      for (const [s0, s1, k0, k1] of [[0, run * 0.12, 0.2, 0.09], [run * 0.12, run, 0.09, 0.008]]) {
        const a = down(p, s0), b = down(q, s0), c = down(q, s1), d = down(p, s1);
        push(a, k0); push(c, k1); push(b, k0); push(a, k0); push(d, k1); push(c, k1);
      }
    }
    for (let i = 1; i + 1 < n; i++) for (const p of [this.pts[0], this.pts[i], this.pts[i + 1]]) push(down(p, run), 0.006);
    const G = new THREE.BufferGeometry();
    G.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3));
    G.setAttribute('color', new THREE.Float32BufferAttribute(col, 3));
    G.computeVertexNormals();
    g.add(new THREE.Mesh(G, wellMat));
  }

  /** The OSA-M's twin-armed launcher, stowed under her deck: a post, a head and a round on each arm. */
  launcher(g, [x, y, z]) {
    const L = this.riser = new THREE.Group();
    L.position.set(x, 7.7 - 3.2, z);
    const add = (geo, mat, px, py, pz, rx = 0) => { const m = new THREE.Mesh(geo, mat); m.position.set(px, py, pz); m.rotation.x = rx; return m; };
    L.add(add(new THREE.CylinderGeometry(0.42, 0.55, 3.2, 14), armMat, 0, 0, 0));
    L.add(add(new THREE.CylinderGeometry(0.6, 0.6, 0.25, 14), armMat, 0, 1.55, 0));
    const head = this.head = new THREE.Group();
    head.position.y = y - 7.7 + 0;
    head.add(add(new THREE.BoxGeometry(0.62, 0.7, 0.9), armMat, 0, -0.1, 0));
    const arms = this.arms = new THREE.Group();
    this.rounds = [];
    for (const s of [1, -1]) {
      arms.add(add(new THREE.BoxGeometry(0.16, 0.16, 2.5), armMat, s * 0.55, 0.12, 0));
      arms.add(add(new THREE.BoxGeometry(0.5, 0.2, 0.4), armMat, s * 0.35, 0, 0));
      const r = new THREE.Group();
      const b = new THREE.CylinderGeometry(0.105, 0.105, 2.7, 12); b.rotateX(Math.PI / 2);
      const c = new THREE.ConeGeometry(0.105, 0.46, 12); c.rotateX(Math.PI / 2); c.translate(0, 0, 1.58);
      r.add(new THREE.Mesh(b, roundMat), new THREE.Mesh(c, roundMat));
      r.position.set(s * 0.55, -0.12, 0.1);
      arms.add(r);
      this.rounds.push(r);
    }
    head.add(arms);
    L.add(head);
    g.add(L);
    this.rise = 0;
  }

  /** Put her own faces back and take the pieces away. */
  drop() {
    const by = new Map();
    for (const [mesh, o, i0, i1, i2] of this.folded) {
      const ia = mesh.geometry.index?.array;
      // Only where it is still as this left it: whatever has been shot out of
      // her or cut up in the meantime stays so.
      if (!ia || ia[o] !== i0 || ia[o + 1] !== i0 || ia[o + 2] !== i0) continue;
      ia[o + 1] = i1; ia[o + 2] = i2;
      const r = by.get(mesh) || [o, o + 3];
      r[0] = Math.min(r[0], o); r[1] = Math.max(r[1], o + 3);
      by.set(mesh, r);
    }
    for (const [mesh, [a, b]] of by) { const idx = mesh.geometry.index; idx.addUpdateRange?.(a, b - a); idx.needsUpdate = true; }
    this.folded.length = 0;
    this.up.traverse((m) => { if (m.isMesh) m.geometry.dispose(); });
    this.up.removeFromParent();
    this.up = this.riser = null;
  }
}

/**
 * An arm that turns: the same trick as a lid, of whole pieces. Her own faces
 * are folded away while it is off its stowed bearing and put back when it is
 * on it again.
 */
class Arm {
  constructor(hatches, spec, rest) {
    this.at = hatches; this.spec = spec; this.rest = rest;
    this.turn = 0; this.want = 0; this.elev = 0; this.hold = 0; this.up = null; this.folded = [];
    this.box = new THREE.Box3(V(spec.x - spec.r, spec.y, spec.z - spec.r), V(spec.x + spec.r, spec.y + 4, spec.z + spec.r));
    this.spec.o = V(spec.x, spec.y + 1, spec.z);
  }

  lift() {
    const { spec, at } = this;
    const g = this.up = new THREE.Group();
    g.userData.dynamic = true;
    g.position.set(spec.x, 0, spec.z);
    const beam = this.beam = new THREE.Group();
    const [ty, tz] = spec.trunnion;
    beam.position.set(0, ty, tz - spec.z);
    g.add(beam);
    for (const mesh of at.meshes()) {
      const geo = mesh.geometry, idx = geo.index, P = geo.attributes.position, ia = idx.array;
      const kept = [[], []];
      let lo = Infinity, hi = -1;
      for (const t of at.near(mesh, this)) {
        const o = t * 3, is = [ia[o], ia[o + 1], ia[o + 2]];
        if (is[0] === is[1] || is[1] === is[2] || is[0] === is[2]) continue;
        if (!is.every((i) => P.getY(i) > spec.y && Math.hypot(P.getX(i) - spec.x, P.getZ(i) - spec.z) < spec.r)) continue;
        const inBeam = is.every((i) => Math.abs(P.getX(i) - spec.x) < spec.half && P.getY(i) > ty - 0.6 && P.getY(i) < ty + 0.52);
        // The posts' own inner faces run the height of them; the rail is slim.
        kept[inBeam ? 1 : 0].push(...is);
        this.folded.push([mesh, o, ...is]);
        ia[o + 1] = is[0]; ia[o + 2] = is[0];
        lo = Math.min(lo, o); hi = Math.max(hi, o + 3);
      }
      if (hi < 0) continue;
      idx.addUpdateRange?.(lo, hi - lo); idx.needsUpdate = true;
      kept.forEach((list, b) => {
        if (!list.length) return;
        const G = new THREE.BufferGeometry();
        for (const [k, A] of Object.entries(geo.attributes)) {
          const w = A.itemSize, out = new Float32Array(list.length * w);
          for (let i = 0; i < list.length; i++) for (let c = 0; c < w; c++) out[i * w + c] = A.getComponent(list[i], c);
          G.setAttribute(k, new THREE.BufferAttribute(out, w));
        }
        if (b) G.translate(-spec.x, -ty, -tz); else G.translate(-spec.x, 0, -spec.z);
        const m = new THREE.Mesh(G, mesh.material);
        m.castShadow = mesh.castShadow; m.receiveShadow = mesh.receiveShadow;
        (b ? beam : g).add(m);
      });
    }
    this.round = buildMissile(spec.round);
    this.round.position.set(0, spec.on, spec.z - tz);
    if (Math.abs(this.rest) > 1) this.round.rotation.y = Math.PI;
    beam.add(this.round);
    at.group.add(g);
  }

  lay(bearing, hold) {
    if (!this.up) this.lift();
    let w = bearing - this.rest;
    while (w > Math.PI) w -= Math.PI * 2;
    while (w < -Math.PI) w += Math.PI * 2;
    this.want = w;
    this.hold = hold + 5;
    this.rate = Math.max(1.6, Math.abs(w - this.turn) / Math.max(0.3, hold * 0.8));
    this.round.visible = true;
  }

  update(dt) {
    if (!this.up) return;
    this.hold -= dt;
    const back = this.hold <= 0;
    const want = back ? 0 : this.want;
    const rate = back ? 0.9 : this.rate;
    this.turn += Math.max(-rate * dt, Math.min(rate * dt, want - this.turn));
    const e = back ? 0 : ARM_ELEV;
    this.elev += Math.max(-1.6 * dt, Math.min(1.6 * dt, e - this.elev));
    this.up.rotation.y = this.turn;
    this.beam.rotation.x = Math.abs(this.rest) > 1 ? this.elev : -this.elev;
    if (back && this.turn === 0 && this.elev === 0) Lid.prototype.drop.call(this);
  }
}

/** A ship's hatches: which are open, and how far. */
export class Hatches {
  constructor(group, classId) {
    this.group = group;
    this.of = LIDS[classId] || null;
    this.M = SHIP_CLASSES[classId]?.missiles || null;
    this.lids = new Map();
    this.index = new Map();
    /** The bearing each launcher was last ordered onto, by kind and place. */
    this.bear = new Map();
    /** And which of its cells the round is in. */
    this.cell = new Map();
    this.arms = (ARMS[classId] || []).map((a, i) => new Arm(this, { ...a }, this.M.rails[i][3]));
  }

  /** Every buffer of hers a lid could be part of: whatever is welded and stands still. */
  meshes() {
    if (!this.list) {
      this.list = this.group.children.filter((o) => o.isMesh && !o.isInstancedMesh && o.geometry?.index
        && o.userData.mergeKey !== undefined && !o.userData.dynamic);
    }
    return this.list;
  }

  /**
   * The triangles of `mesh` that may lie across `lid`: her deck is looked
   * through once for each launcher -- the lids within a dozen metres of one
   * another -- rather than whole for every round of a salvo.
   */
  near(mesh, lid) {
    const c = lid.spec.o;
    const cell = `${Math.floor(c.x / 14)},${Math.floor(c.z / 14)}`;
    let per = this.index.get(mesh);
    if (!per) this.index.set(mesh, per = new Map());
    let list = per.get(cell);
    const geo = mesh.geometry;
    if (list && list.n === geo.index.count) return list.t;
    const x0 = Math.floor(c.x / 14) * 14 - 3, z0 = Math.floor(c.z / 14) * 14 - 11;
    const x1 = x0 + 20, z1 = z0 + 36, y0 = c.y - 10, y1 = c.y + 3;
    const P = geo.attributes.position, ia = geo.index.array, t = [];
    geo.boundingBox || geo.computeBoundingBox();
    const b = geo.boundingBox;
    if (!(b.min.x > x1 || b.max.x < x0 || b.min.z > z1 || b.max.z < z0 || b.min.y > y1 || b.max.y < y0)) {
      for (let o = 0; o < geo.index.count; o += 3) {
        const i = ia[o], j = ia[o + 1], k = ia[o + 2];
        const ax = P.getX(i), bx = P.getX(j), cx = P.getX(k);
        if ((ax < x0 && bx < x0 && cx < x0) || (ax > x1 && bx > x1 && cx > x1)) continue;
        const az = P.getZ(i), bz = P.getZ(j), cz = P.getZ(k);
        if ((az < z0 && bz < z0 && cz < z0) || (az > z1 && bz > z1 && cz > z1)) continue;
        const ay = P.getY(i), by = P.getY(j), cy = P.getY(k);
        if ((ay < y0 && by < y0 && cy < y0) || (ay > y1 && by > y1 && cy > y1)) continue;
        t.push(o / 3);
      }
    }
    per.set(cell, list = { n: geo.index.count, t });
    return t;
  }

  /** Open whatever has to open for round `at` of `kind`, inside `hold` seconds. `bearing` is the way it is to go, in her frame. */
  open(kind, at, hold = 1, bearing = 0) {
    if (!this.of || !this.M) return false;
    if (this.arms[at] && this.M.kinds[kind]?.launch === 'rail') { this.arms[at].lay(bearing, hold); return true; }
    const specs = this.of(kind, at, this.M);
    for (const spec of specs) {
      const id = `${kind === 'osa' ? 'r' : ''}${spec.key}`;
      let L = this.lids.get(id);
      if (!L) this.lids.set(id, L = new Lid(this, spec));
      if (!L.up) L.lift();
      L.want = spec.burst ? 0 : spec.open;
      L.rate = Math.max(1.2, (spec.open || 0) / Math.max(0.25, hold * (spec.rise ? 0.4 : 0.85)));
      // Left open until it is told the round has gone, or it is plain it never will.
      L.wait = hold + 6;
      L.bearing = bearing;
      if (L.rounds) for (const r of L.rounds) r.visible = true;
    }
    return specs.length > 0;
  }

  /** The round has gone: shut again behind it. */
  gone(kind, at) {
    if (!this.of || !this.M) return;
    if (this.arms[at] && this.M.kinds[kind]?.launch === 'rail') {
      const a = this.arms[at];
      if (a.up) { a.round.visible = false; a.hold = 2.5; }
      return;
    }
    for (const spec of this.of(kind, at, this.M)) {
      const L = this.lids.get(`${kind === 'osa' ? 'r' : ''}${spec.key}`);
      if (!L) continue;
      L.wait = spec.stay || 1.8;
      if (L.rounds) { const r = L.rounds.find((q) => q.visible); if (r) r.visible = false; }
    }
  }

  /**
   * Where a round comes out and which way, in the world, and where its
   * exhaust does: { o, d, uptake, len } for Missiles.launch, or null for one
   * her datasheet does not place.
   */
  exit(kind, at, bearing = 0) {
    const M = this.M, how = M?.kinds?.[kind]?.launch;
    let o = null, d = UP.clone(), len = 0, uptake = null;
    if (how === 'vls' && M.vls?.cells[at]) o = V(...M.vls.cells[at]);
    else if (how === 'tube' && M.tubes?.[at]) {
      const f = tubeFrame(M, at);
      o = f.o; d = f.a;
      if (d.y < 0.95) len = M.kinds[kind].length * 1.05;
    } else if (how === 'rail' && TRAINED[kind] && M.rails?.[at]) {
      const C = cellOf(kind, M.rails[at], bearing, this.cell.get(`${kind}${at}`) || 0);
      o = V(C.mouth.x, C.mouth.y, C.mouth.z); d = V(C.d.x, C.d.y, C.d.z);
      len = C.len;
    } else if (how === 'rail' && M.rails?.[at]) {
      const r = M.rails[at];
      o = V(r[0], r[1] + 0.4, r[2]);
      d = V(Math.sin(bearing) * Math.cos(ARM_ELEV), Math.sin(ARM_ELEV), Math.cos(bearing) * Math.cos(ARM_ELEV));
      len = M.kinds[kind].length * 0.5;
    }
    if (!o) return null;
    const G = this.group;
    G.updateWorldMatrix(true, false);
    const u = this.of && how !== 'rail' ? this.of(kind, at, M).find((q) => q.uptake) : null;
    if (u) {
      const ax = V(0, 0, 0).crossVectors(u.h, u.n).transformDirection(G.matrixWorld);
      const p = G.localToWorld(u.o.clone());
      uptake = { x: p.x, y: p.y, z: p.z, ax: ax.x, az: ax.z, len: 2 * u.shape[1][0] };
    }
    return { o: G.localToWorld(o), d: d.transformDirection(G.matrixWorld), uptake, len };
  }

  update(dt) {
    for (const a of this.arms) a.update(dt);
    for (const L of this.lids.values()) {
      if (!L.up || L.spec.burst) continue;
      L.wait -= dt;
      if (L.wait <= 0) { L.want = 0; L.rate = 1.7; }
      // An arm that is up goes down before its leaves can shut over it.
      const held = L.want === 0 && L.at.lifted(L);
      if (!held) L.angle += Math.max(-L.rate * dt, Math.min(L.rate * dt, L.want - L.angle));
      L.hinge.quaternion.setFromAxisAngle(L.s, -L.angle);
      if (L.riser) {
        const up = L.want > 0 && L.angle > L.spec.open * 0.8 ? 1 : 0;
        L.rise += Math.max(-dt * 1.1, Math.min(dt * 1.6, up - L.rise));
        L.riser.position.y = 7.7 - 3.2 - 1.6 + (3.2 + 1.55) * L.rise * L.rise * (3 - 2 * L.rise) - 0.2;
        const out = Math.max(0, L.rise * 3 - 2);
        L.head.rotation.y = L.bearing * out;
        L.arms.rotation.x = -0.62 * out;
      }
      if (L.angle <= 0 && L.want === 0 && !(L.rise > 0)) L.drop();
    }
  }

  /** Whether the launcher under these leaves is still up. */
  lifted(L) {
    if (typeof L.spec.key !== 'string' || L.spec.key[0] !== 'o') return false;
    const other = this.lids.get(`ro${L.spec.key[1]}1`);
    return !!other && other.rise > 0.02;
  }

  dispose() {
    for (const L of this.lids.values()) if (L.up && !L.spec.burst) L.drop();
    for (const a of this.arms) if (a.up) Lid.prototype.drop.call(a);
    this.lids.clear();
  }
}
