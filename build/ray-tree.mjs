// Every plate of a ship filed in one tree, for asking whether a line meets
// any of them: the same answer as three.js's own raycast against each mesh
// (a plate drawn from one side only is met from that side only), many times
// sooner.
//
//   const tree = rayTree(meshes);           // as they stand now
//   tree.meets(from, dir, far, skip);       // skip[i]: not meshes[i]

import * as THREE from '../vendor/three.module.js';

const LEAF = 6;

export function rayTree(meshes) {
  let n = 0;
  for (const o of meshes) n += Math.floor((o.geometry.index || o.geometry.attributes.position).count / 3);
  const P = new Float64Array(n * 9), of = new Uint16Array(n), face = new Int8Array(n);   // 1 front only, -1 back only, 0 both
  const v = new THREE.Vector3();
  let t = 0;
  meshes.forEach((o, m) => {
    const g = o.geometry, pos = g.attributes.position, ix = g.index;
    const total = (ix || pos).count, lo = Math.max(0, g.drawRange.start), hi = Math.min(total, lo + g.drawRange.count);
    const flip = o.matrixWorld.determinant() < 0 ? -1 : 1;
    const put = (a, b, mat) => {
      if (!mat) return;
      const s = mat.side === THREE.DoubleSide ? 0 : mat.side === THREE.BackSide ? -flip : flip;
      for (let k = a; k + 2 < b; k += 3) {
        for (let q = 0; q < 3; q++) v.fromBufferAttribute(pos, ix ? ix.getX(k + q) : k + q).applyMatrix4(o.matrixWorld).toArray(P, t * 9 + q * 3);
        of[t] = m; face[t] = s; t++;
      }
    };
    if (Array.isArray(o.material)) for (const r of g.groups) put(Math.max(lo, r.start), Math.min(hi, r.start + r.count), o.material[r.materialIndex]);
    else put(lo, hi, o.material);
  });
  n = t;
  const order = new Uint32Array(n), C = new Float32Array(n * 3);
  for (let i = 0; i < n; i++) { order[i] = i; for (let k = 0; k < 3; k++) C[i * 3 + k] = (P[i * 9 + k] + P[i * 9 + 3 + k] + P[i * 9 + 6 + k]) / 3; }
  // Nodes: a box, and either two children or a run of plates.
  const box = [], kid = [], run = [];
  const build = (a, b) => {
    const me = kid.length;
    const B = [Infinity, Infinity, Infinity, -Infinity, -Infinity, -Infinity], M = [Infinity, Infinity, Infinity, -Infinity, -Infinity, -Infinity];
    for (let i = a; i < b; i++) {
      const p = order[i] * 9, c = order[i] * 3;
      for (let k = 0; k < 3; k++) {
        const x = P[p + k], y = P[p + 3 + k], z = P[p + 6 + k], w = C[c + k];
        B[k] = Math.min(B[k], x, y, z); B[k + 3] = Math.max(B[k + 3], x, y, z);
        M[k] = Math.min(M[k], w); M[k + 3] = Math.max(M[k + 3], w);
      }
    }
    for (let k = 0; k < 6; k++) box.push(B[k] + (k < 3 ? -1e-6 : 1e-6));
    kid.push(0); run.push(a, b);
    if (b - a <= LEAF) return me;
    let ax = 0;
    for (let k = 1; k < 3; k++) if (M[k + 3] - M[k] > M[ax + 3] - M[ax]) ax = k;
    const mid = (M[ax] + M[ax + 3]) / 2;
    let i = a, j = b - 1;
    while (i <= j) { if (C[order[i] * 3 + ax] < mid) i++; else { const h = order[i]; order[i] = order[j]; order[j--] = h; } }
    if (i === a || i === b) i = (a + b) >> 1;
    build(a, i);
    kid[me] = build(i, b);
    return me;
  };
  if (n) build(0, n);
  const box_ = Float64Array.from(box), kid_ = Int32Array.from(kid), run_ = Int32Array.from(run), stack = new Int32Array(256);

  function meets(from, dir, far, skip) {
    if (!n) return false;
    const ox = from.x, oy = from.y, oz = from.z, dx = dir.x, dy = dir.y, dz = dir.z;
    const ix = 1 / (dx || 1e-300), iy = 1 / (dy || 1e-300), iz = 1 / (dz || 1e-300);
    let top = 0;
    stack[top++] = 0;
    while (top) {
      const me = stack[--top], q = me * 6;
      const x0 = (box_[q] - ox) * ix, x1 = (box_[q + 3] - ox) * ix, y0 = (box_[q + 1] - oy) * iy, y1 = (box_[q + 4] - oy) * iy, z0 = (box_[q + 2] - oz) * iz, z1 = (box_[q + 5] - oz) * iz;
      if (Math.max(Math.min(x0, x1), Math.min(y0, y1), Math.min(z0, z1), 0) > Math.min(Math.max(x0, x1), Math.max(y0, y1), Math.max(z0, z1), far)) continue;
      if (kid_[me]) { stack[top++] = kid_[me]; stack[top++] = me + 1; continue; }
      for (let i = run_[me * 2]; i < run_[me * 2 + 1]; i++) {
        const f = order[i];
        if (skip && skip[of[f]]) continue;
        const p = f * 9;
        const ax = P[p], ay = P[p + 1], az = P[p + 2];
        const ux = P[p + 3] - ax, uy = P[p + 4] - ay, uz = P[p + 5] - az, wx = P[p + 6] - ax, wy = P[p + 7] - ay, wz = P[p + 8] - az;
        const hx = dy * wz - dz * wy, hy = dz * wx - dx * wz, hz = dx * wy - dy * wx;
        const det = ux * hx + uy * hy + uz * hz;      // above nothing: met from its front
        if (det === 0 || (face[f] && det * face[f] < 0)) continue;
        const inv = 1 / det, sx = ox - ax, sy = oy - ay, sz = oz - az;
        const u = (sx * hx + sy * hy + sz * hz) * inv;
        if (u < 0 || u > 1) continue;
        const kx = sy * uz - sz * uy, ky = sz * ux - sx * uz, kz = sx * uy - sy * ux;
        const w = (dx * kx + dy * ky + dz * kz) * inv;
        if (w < 0 || u + w > 1) continue;
        const d = (wx * kx + wy * ky + wz * kz) * inv;
        if (d >= 0 && d <= far) return true;
      }
    }
    return false;
  }
  return { meets, count: n };
}
