// A ship cut across: the outline of her model where a plane athwartships at a
// given station passes through it.
//
// Her triangles are read straight out of the buffers she is drawn from, at the
// moment she is struck, and only the ones that cross the plane are worked out:
// a few milliseconds, once, for a shell the camera follows in. (A copy of every
// ship's triangles used to be made ready for this at the start of a battle and
// kept to the end of it: ninety megabytes in a fleet action, most of it never
// looked at.) The penetration camera draws from this (see pencam.js).

import * as THREE from '../../../vendor/three.module.js';

/** Whether a piece of her is a weapon, by the mountings her view keeps. */
function weaponSet(view) {
  const out = new Set();
  for (const list of [view.turrets, view.secMounts, view.aaMounts, view.torpMounts]) {
    for (const m of list || []) if (m) out.add(m);
  }
  return out;
}

const M = new THREE.Matrix4(), IM = new THREE.Matrix4(), S = new THREE.Vector3();

/** The segments where the plane z cuts a mesh's triangles (`m` takes it to her frame), onto `segs`. */
function cut(pos, idx, m, z, kind, segs) {
  const e = m.elements, p = pos.array, w = pos.itemSize, plain = !pos.isInterleavedBufferAttribute && !pos.normalized;
  const X = plain ? null : (i) => pos.getX(i), Y = plain ? null : (i) => pos.getY(i), Z = plain ? null : (i) => pos.getZ(i);
  const I = idx ? idx.array : null, n = (I ? idx.count : pos.count) - 2;
  const c2 = e[2], c6 = e[6], c10 = e[10], c14 = e[14] - z;
  const at = [0, 0, 0], d = [0, 0, 0];
  for (let i = 0; i < n; i += 3) {
    const a = I ? I[i] : i, b = I ? I[i + 1] : i + 1, c = I ? I[i + 2] : i + 2;
    let da, db, dc;
    if (plain) {
      const A = a * w, B = b * w, C = c * w;
      da = c2 * p[A] + c6 * p[A + 1] + c10 * p[A + 2] + c14;
      db = c2 * p[B] + c6 * p[B + 1] + c10 * p[B + 2] + c14;
      dc = c2 * p[C] + c6 * p[C + 1] + c10 * p[C + 2] + c14;
    } else {
      da = c2 * X(a) + c6 * Y(a) + c10 * Z(a) + c14;
      db = c2 * X(b) + c6 * Y(b) + c10 * Z(b) + c14;
      dc = c2 * X(c) + c6 * Y(c) + c10 * Z(c) + c14;
    }
    if ((da < 0) === (db < 0) && (db < 0) === (dc < 0)) continue;
    at[0] = a; at[1] = b; at[2] = c; d[0] = da; d[1] = db; d[2] = dc;
    const P = [];
    for (let k = 0; k < 3; k++) {
      const q = (k + 1) % 3;
      if ((d[k] < 0) === (d[q] < 0)) continue;
      const f = d[k] / (d[k] - d[q]), u = at[k], v = at[q];
      const x = pos.getX(u) + (pos.getX(v) - pos.getX(u)) * f, y = pos.getY(u) + (pos.getY(v) - pos.getY(u)) * f, zz = pos.getZ(u) + (pos.getZ(v) - pos.getZ(u)) * f;
      P.push(e[0] * x + e[4] * y + e[8] * zz + e[12], e[1] * x + e[5] * y + e[9] * zz + e[13]);
    }
    if (P.length >= 4 && P.every(Number.isFinite)) segs.push([P[0], P[1], P[2], P[3], kind]);
  }
}

/**
 * Her section at station z: segments [x0, y0, x1, y1, kind], kind 0 for her
 * and 1 for a weapon.
 */
export function sectionAt(view, z) {
  const g = view.group;
  if (!g) return null;
  g.updateMatrixWorld(true);
  const inv = new THREE.Matrix4().copy(g.matrixWorld).invert();
  const weapons = weaponSet(view);
  const segs = [];
  g.traverse((o) => {
    if (!o.isMesh || !o.geometry?.attributes?.position) return;
    if (o.material && (o.material.isShaderMaterial || o.material.transparent)) return;
    // Nothing that is not her: lamps' beams, anything flagged as an effect,
    // a piece of her that has come down.
    let kind = 0;
    for (let p = o; p && p !== g; p = p.parent) {
      if (p.userData && (p.userData.lamp !== undefined || p.userData.fallen)) return;
      if (weapons.has(p)) kind = 1;
    }
    const geo = o.geometry, count = o.isInstancedMesh ? o.count : 1;
    if (!geo.boundingSphere) geo.computeBoundingSphere();
    const base = M.multiplyMatrices(inv, o.matrixWorld);
    for (let k = 0; k < count; k++) {
      let m = base;
      if (o.isInstancedMesh) { o.getMatrixAt(k, IM); m = IM.premultiply(base); }
      // Nowhere near the plane: nothing of it to read. (A little over, for
      // what a hit has bent since it was measured.)
      const r = geo.boundingSphere.radius * m.getMaxScaleOnAxis() * 1.05 + 1;
      if (Math.abs(S.copy(geo.boundingSphere.center).applyMatrix4(m).z - z) > r) continue;
      cut(geo.attributes.position, geo.index, m, z, kind, segs);
    }
  });
  return segs;
}

/**
 * How wide she is at each height of a section: for each step of `dy` metres
 * from her keel up, the least and greatest x of her (not her weapons) there.
 * NaN where there is nothing of her at that height.
 */
export function extents(segs, dy = 0.25) {
  let y0 = Infinity, y1 = -Infinity;
  for (const s of segs) {
    if (s[4]) continue;
    y0 = Math.min(y0, s[1], s[3]);
    y1 = Math.max(y1, s[1], s[3]);
  }
  if (!Number.isFinite(y0)) return null;
  const n = Math.max(1, Math.ceil((y1 - y0) / dy) + 1);
  const lo = new Float32Array(n).fill(NaN);
  const hi = new Float32Array(n).fill(NaN);
  for (const s of segs) {
    if (s[4]) continue;
    const ya = Math.min(s[1], s[3]), yb = Math.max(s[1], s[3]);
    for (let i = Math.max(0, Math.floor((ya - y0) / dy)); i <= Math.min(n - 1, Math.ceil((yb - y0) / dy)); i++) {
      const y = y0 + i * dy;
      let x;
      if (yb - ya < 1e-4) x = null;
      else {
        if (y < ya || y > yb) continue;
        const f = (y - s[1]) / (s[3] - s[1]);
        x = s[0] + (s[2] - s[0]) * f;
      }
      const xs = x === null ? [s[0], s[2]] : [x];
      for (const v of xs) {
        if (!(lo[i] <= v)) lo[i] = Number.isNaN(lo[i]) ? v : Math.min(lo[i], v);
        if (!(hi[i] >= v)) hi[i] = Number.isNaN(hi[i]) ? v : Math.max(hi[i], v);
      }
    }
  }
  return { y0, y1, dy, lo, hi };
}

/** Her half-breadth at a height, off a set of extents: the wider of her two sides. */
export function halfAt(ext, y) {
  if (!ext) return NaN;
  const i = Math.round((y - ext.y0) / ext.dy);
  if (i < 0 || i >= ext.lo.length) return NaN;
  return Math.max(Math.abs(ext.lo[i]), Math.abs(ext.hi[i]));
}
