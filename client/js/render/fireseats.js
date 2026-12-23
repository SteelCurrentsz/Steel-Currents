// Where a fire aboard a ship actually burns.
//
// The simulation says which compartment is alight and how hard; it does not
// know what the ship looks like. A fire used to be stood on her centreline at
// a height picked for every ship at once -- nine metres for a compartment,
// twenty for her superstructure -- which put it in the air over a destroyer's
// deck and inside a battleship's hull, and left it there however she heeled.
//
// So the seats of each fire are found on her model: a ray is let down onto her
// at a few places over the burning compartment, spread along it and across
// her, and the fire stands on what it meets -- her deck over a compartment
// below, her decks and platforms for her superstructure. They are kept in her
// own frame, so the fire goes with her as she rolls, settles and steams.
// Where she has been torn open over it, it burns out of the hole (holeSeats).

import * as THREE from '../../../vendor/three.module.js';

const ray = new THREE.Raycaster();
const ORIGIN = new THREE.Vector3();
const DOWN = new THREE.Vector3();
const INV = new THREE.Matrix4();
const M = new THREE.Matrix4();
const BOX = new THREE.Box3();

/** Whether this mesh is part of her, and solid: not a marker, a lamp's beam or an effect. */
function solid(o, root) {
  if (!o.isMesh) return false;
  const m = o.material;
  if (!m || m.transparent || m.isShaderMaterial || m.visible === false) return false;
  for (let p = o; p && p !== root; p = p.parent) {
    if (!p.visible) return false;
    if (p.userData && (p.userData.lamp !== undefined || p.userData.marker)) return false;
  }
  return true;
}

/** Every height of a thing no plain mesh, under (x, z) in her own frame. */
function oddAt(g, mesh, x, z, out) {
  INV.copy(g.matrixWorld).invert();
  ORIGIN.set(x, 200, z).applyMatrix4(g.matrixWorld);
  DOWN.set(0, -1, 0).transformDirection(g.matrixWorld);
  ray.set(ORIGIN, DOWN);
  ray.far = 400;
  for (const h of ray.intersectObject(mesh, false)) out.push(h.point.applyMatrix4(INV).y);
}

/** Faces `from` to `to` of a mesh that lies in her frame by `e`: which of the lines `near` ([x, z, heights]) meet them. */
function met(a, n, ia, e, from, to, face, near) {
  const e0 = e[0], e2 = e[2], e4 = e[4], e6 = e[6], e8 = e[8], e10 = e[10], e12 = e[12], e14 = e[14];
  for (let i = from; i + 2 < to; i += 3) {
    const A = (ia ? ia[i] : i) * n, B = (ia ? ia[i + 1] : i + 1) * n, C = (ia ? ia[i + 2] : i + 2) * n;
    const ax = e0 * a[A] + e4 * a[A + 1] + e8 * a[A + 2] + e12, az = e2 * a[A] + e6 * a[A + 1] + e10 * a[A + 2] + e14;
    const bx = e0 * a[B] + e4 * a[B + 1] + e8 * a[B + 2] + e12, bz = e2 * a[B] + e6 * a[B + 1] + e10 * a[B + 2] + e14;
    const cx = e0 * a[C] + e4 * a[C + 1] + e8 * a[C + 2] + e12, cz = e2 * a[C] + e6 * a[C + 1] + e10 * a[C + 2] + e14;
    // Twice its area seen from above: more than nothing where it faces up.
    const area = (bz - az) * (cx - ax) - (bx - ax) * (cz - az);
    if (area === 0 || area * face < 0) continue;
    for (let k = 0; k < near.length; k++) {
      const x = near[k][0], z = near[k][1];
      const u = ((z - az) * (cx - ax) - (x - ax) * (cz - az)) / area;
      if (u < 0 || u > 1) continue;
      const v = ((bz - az) * (x - ax) - (bx - ax) * (z - az)) / area;
      if (v < 0 || u + v > 1) continue;
      const h = e[13] + (e[1] * a[A] + e[5] * a[A + 1] + e[9] * a[A + 2]) * (1 - u - v)
        + (e[1] * a[B] + e[5] * a[B + 1] + e[9] * a[B + 2]) * u + (e[1] * a[C] + e[5] * a[C + 1] + e[9] * a[C + 2]) * v;
      if (h <= 200 && h >= -200) near[k][2].push(h);
    }
  }
}

/**
 * Every height of her under each of `at` ([x, z] in her own frame), highest
 * first: the faces a line let straight down there meets from the side they are
 * drawn on. All the lines at once, in her own frame, and set down every few
 * thousand faces: a battleship is a million of them, and a ray let down
 * through her three times over stopped the picture for a twentieth of a second.
 */
function* heightsAt(g, meshes, at) {
  const out = at.map(() => []);
  let count = 0;
  for (const mesh of meshes) {
    const geo = mesh.geometry, pos = geo && geo.attributes.position;
    if (!pos || !pos.array.length) continue;
    if ((count += 200) >= 12000) { count = 0; yield; }
    if (mesh.isSkinnedMesh || pos.isInterleavedBufferAttribute || geo.morphAttributes.position) {
      at.forEach(([x, z], k) => oddAt(g, mesh, x, z, out[k]));
      yield;
      continue;
    }
    if (!geo.boundingBox) { geo.computeBoundingBox(); count += pos.count / 8; }
    const dr = geo.drawRange, all = geo.index ? geo.index.count : pos.count;
    const runs = Array.isArray(mesh.material)
      ? geo.groups.map((q) => [q.start, q.start + q.count, mesh.material[q.materialIndex]]) : [[0, all, mesh.material]];
    // One of it, or as many as it is drawn.
    const many = mesh.isInstancedMesh ? mesh.count : 1;
    for (let one = 0; one < many; one++) {
      // From its own frame to hers, by way of whatever it hangs on.
      M.identity();
      if (mesh.isInstancedMesh) { mesh.getMatrixAt(one, M); count += 30; }
      for (let o = mesh; o && o !== g; o = o.parent) M.premultiply(o.matrix);
      BOX.copy(geo.boundingBox).applyMatrix4(M);
      // (A hair over: she may have been bent since she was measured.)
      const near = [];
      at.forEach(([x, z], k) => { if (x > BOX.min.x - 3 && x < BOX.max.x + 3 && z > BOX.min.z - 3 && z < BOX.max.z + 3) near.push([x, z, out[k]]); });
      if (!near.length) continue;
      const e = M.elements.slice(), flip = M.determinant() < 0;
      for (const [from, to, mat] of runs) {
        if (!mat) continue;
        const face = mat.side === THREE.DoubleSide ? 0 : (mat.side === THREE.BackSide) !== flip ? -1 : 1;
        const end = Math.min(all, to, dr.start + dr.count);
        for (let i = Math.max(from, dr.start); i < end;) {
          const till = Math.min(end, i + Math.max(300, 12000 - Math.floor(count)) * 3);
          met(pos.array, pos.itemSize, geo.index ? geo.index.array : null, e, i, till, face, near);
          count += (till - i) / 3;
          i = till;
          if (count >= 12000) { count = 0; yield; }
        }
      }
    }
  }
  return out.map((l) => l.sort((p, q) => q - p));
}

/**
 * The seats of a fire in compartment `sec` of her (see SECTIONS in sim.js):
 * a few points in her own frame, each with how much of her it covers.
 * `fb` is her freeboard -- where her weather deck is, near enough.
 * (`findSeats` a little at a time, for a battle; its last word is the seats.)
 */
export function fireSeats(view, cls, sec, fb) {
  const it = findSeats(view, cls, sec, fb);
  for (;;) { const r = it.next(); if (r.done) return r.value; }
}
export function* findSeats(view, cls, sec, fb) {
  const g = view.group;
  g.updateMatrixWorld(true);
  const meshes = [];
  g.traverse((o) => { if (o !== view.marker && solid(o, g)) meshes.push(o); });
  const L = cls.hull.length / 2;
  const B = cls.hull.beam;
  const seats = [];
  const works = sec.from === null;
  // Along the compartment and across her: three seats, staggered, so the
  // fire runs the length of it and is not one column on her centreline.
  const zs = works ? [-0.06, 0.05, 0.16] : [0.22, 0.5, 0.78].map((f) => sec.from + (sec.to - sec.from) * f);
  const narrow = !works && (sec.k === 'bow' || sec.k === 'stern');
  const across = works ? [B * 0.24, 0, -B * 0.24] : [-B * (narrow ? 0.1 : 0.2), 0, B * (narrow ? 0.1 : 0.2)];
  const span = works ? Math.max(6, B * 0.5) : Math.max(6, (sec.to - sec.from) * L * 0.55);
  // Clear of the end of her: a bow compartment runs out to her stem.
  const at = zs.map((f, i) => [across[i], THREE.MathUtils.clamp(f, -0.94, 0.94) * L]);
  const heights = yield* heightsAt(g, meshes, at);
  for (let i = 0; i < zs.length; i++) {
    const [x, z] = at[i];
    const hs = heights[i];
    if (!hs.length) continue;
    let y;
    if (works) {
      // On her superstructure: the highest deck or platform of it that a
      // fire can stand on, not the top of her mast.
      y = hs.find((h) => h > fb + 1.5 && h < fb + 16);
      if (y === undefined) y = hs.find((h) => h <= fb + 16);
    } else {
      // On the deck over the compartment: the first thing under her
      // weather deck's height, which is the deck or a turret roof on it.
      y = hs.find((h) => h <= fb + 4);
    }
    if (y === undefined) y = hs[hs.length - 1];
    seats.push({ x, y: y - 0.3, z, span });
  }
  return seats;
}

/**
 * And where she was hit: fire comes out of the holes in her before it comes
 * through her decks. The mouths of the biggest two torn open over compartment
 * `sec` and clear of the sea, each no wider than the hole feeds it.
 */
export function holeSeats(view, cls, sec, fb) {
  const list = view.holes ? view.holes.list : [];
  const half = cls.hull.length / 2, works = sec.from === null;
  const out = [];
  for (const [x, y, z, r, nx, ny, nz] of list) {
    if (!(r > 0.6) || y - r * 0.5 < 1.8) continue;
    if (works ? y < fb + 1.5 : y >= fb + 1.5 || z < sec.from * half || z > sec.to * half) continue;
    // (Two shells into one place are one fire.)
    if (out.some((s) => Math.hypot(s.x - x, s.y - y, s.z - z) < 4 + r)) continue;
    // Out of the mouth of it, from the foot of the hole up.
    const o = Math.min(0.8, r * 0.3);
    out.push({ x: x + nx * o, y: y + ny * o - (1 - Math.abs(ny)) * r * 0.45, z: z + nz * o, span: Math.max(3, Math.min(14, r * 3.4)), r });
  }
  return out.sort((a, b) => b.r - a.r).slice(0, 2);
}
