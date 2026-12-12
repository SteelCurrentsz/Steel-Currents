// Every barrel carried on back into its gunhouse.
//
// A model draws a gun at the elevation it was built at: its barrel stops at
// the gunhouse face, or a little inside the slot in it. The barrels elevate
// about their trunnions, which lie behind the face, so a barrel raised lifts
// its root out of the slot and a gap opens under it -- daylight between the
// barrel and the turret it is meant to come out of.
//
// So each barrel is carried on back from its root, a tube of its own
// thickness, through the face and into the gunhouse, as a real gun's is: its
// chase runs back to the breech, inside. Raised or depressed, what passes
// through the face is still barrel. The tube is laid only where it is hidden:
// each point of it, at rest and raised, must have the gunhouse over it, either
// side of it and behind it (an open mounting, which would show a rod running
// back off its breech, gets none). It is built once per kind of mounting and
// shared by every mounting of that kind.

import * as THREE from '../../../vendor/three.module.js';

const RAISE = (35 * Math.PI) / 180;
const DEPRESS = (-5 * Math.PI) / 180;
const REACH = 9; // how far a ray looks for the gunhouse, metres
const CACHE = new Map(); // a kind of mounting's geometries -> the tubes built for it

/** A mesh's matrix in the frame of `top`, one of its ancestors. */
function frameIn(o, top) {
  const m = new THREE.Matrix4();
  for (let n = o; n && n !== top; n = n.parent) {
    n.updateMatrix();
    m.premultiply(n.matrix);
  }
  return m;
}

function under(node, top, skip) {
  const out = [];
  const walk = (n) => {
    if (n === skip) return;
    if (n.isMesh && n.geometry && n.geometry.getAttribute('position') && n.visible !== false) {
      const mats = [].concat(n.material);
      if (!mats.some((m) => m && m.transparent && m.opacity < 0.95) && n.name !== 'gun root') out.push(n);
    }
    for (const c of n.children) walk(c);
  };
  walk(node);
  return out.map((mesh) => ({ mesh, m: frameIn(mesh, top) }));
}

/** The triangles of these meshes in one frame, as flat arrays. */
function triangles(list, toFrame, keep) {
  const tris = [];
  const a = new THREE.Vector3(), b = new THREE.Vector3(), c = new THREE.Vector3();
  for (const { mesh, m } of list) {
    const mm = toFrame ? toFrame.clone().multiply(m) : m;
    const pos = mesh.geometry.getAttribute('position');
    const idx = mesh.geometry.index;
    const n = idx ? idx.count : pos.count;
    for (let i = 0; i + 2 < n; i += 3) {
      const ia = idx ? idx.getX(i) : i, ib = idx ? idx.getX(i + 1) : i + 1, ic = idx ? idx.getX(i + 2) : i + 2;
      a.fromBufferAttribute(pos, ia).applyMatrix4(mm);
      b.fromBufferAttribute(pos, ib).applyMatrix4(mm);
      c.fromBufferAttribute(pos, ic).applyMatrix4(mm);
      if (keep && !keep(a, b, c)) continue;
      tris.push(a.x, a.y, a.z, b.x, b.y, b.z, c.x, c.y, c.z);
    }
  }
  return new Float32Array(tris);
}

/**
 * The house's triangles bucketed for rays along each axis: for a ray along
 * y, by where each triangle lies in x and z, and so on, so a ray tests only
 * the few triangles over its own spot.
 */
const CELL = 0.5;
const AXES = { x: [1, 2], y: [0, 2], z: [0, 1] };
function bucketed(T) {
  const grids = {};
  for (const ax in AXES) {
    const [u, v] = AXES[ax];
    const g = new Map();
    for (let i = 0; i < T.length; i += 9) {
      const u0 = Math.floor(Math.min(T[i + u], T[i + 3 + u], T[i + 6 + u]) / CELL), u1 = Math.floor(Math.max(T[i + u], T[i + 3 + u], T[i + 6 + u]) / CELL);
      const v0 = Math.floor(Math.min(T[i + v], T[i + 3 + v], T[i + 6 + v]) / CELL), v1 = Math.floor(Math.max(T[i + v], T[i + 3 + v], T[i + 6 + v]) / CELL);
      if ((u1 - u0 + 1) * (v1 - v0 + 1) > 4000) continue;
      for (let a = u0; a <= u1; a++) for (let b = v0; b <= v1; b++) {
        const k = a * 100003 + b;
        let l = g.get(k);
        if (!l) g.set(k, (l = []));
        l.push(i);
      }
    }
    grids[ax] = g;
  }
  return { T, grids };
}

const E1 = new THREE.Vector3(), E2 = new THREE.Vector3(), HV = new THREE.Vector3(), SV = new THREE.Vector3(), QV = new THREE.Vector3();
/** Whether a ray from p along d (one of the axes) meets the house within `reach`. */
function hits(H, p, d, reach = REACH) {
  const ax = d.x ? 'x' : d.y ? 'y' : 'z';
  const [u, v] = AXES[ax];
  const pc = [p.x, p.y, p.z];
  const list = H.grids[ax].get(Math.floor(pc[u] / CELL) * 100003 + Math.floor(pc[v] / CELL));
  if (!list) return false;
  const T = H.T;
  for (const i of list) {
    E1.set(T[i + 3] - T[i], T[i + 4] - T[i + 1], T[i + 5] - T[i + 2]);
    E2.set(T[i + 6] - T[i], T[i + 7] - T[i + 1], T[i + 8] - T[i + 2]);
    HV.crossVectors(d, E2);
    const det = E1.dot(HV);
    if (Math.abs(det) < 1e-12) continue;
    const f = 1 / det;
    SV.set(p.x - T[i], p.y - T[i + 1], p.z - T[i + 2]);
    const uu = f * SV.dot(HV);
    if (uu < 0 || uu > 1) continue;
    QV.crossVectors(SV, E1);
    const vv = f * d.dot(QV);
    if (vv < 0 || uu + vv > 1) continue;
    const t = f * E2.dot(QV);
    if (t > 0.02 && t < reach) return true;
  }
  return false;
}

const UP = new THREE.Vector3(0, 1, 0), PORT = new THREE.Vector3(1, 0, 0), STBD = new THREE.Vector3(-1, 0, 0), AFT = new THREE.Vector3(0, 0, -1);

/** Whether a point (cradle frame, at rest) is inside the gunhouse with the guns raised by `el`. */
function enclosed(T, p, el) {
  // The house is fixed in the mounting; the cradle turns about its x axis.
  // T is in the cradle's rest frame, so the raised point is turned there.
  const c = Math.cos(el), s = Math.sin(el);
  const q = new THREE.Vector3(p.x, p.y * c + p.z * s, -p.y * s + p.z * c);
  return hits(T, q, UP) && hits(T, q, PORT) && hits(T, q, STBD) && hits(T, q, AFT, 2.5 * REACH);
}

/** Every point of the guns near a bore: [z, distance off it, colour, mesh]. */
function nearBore(gunList, mx, my, mz, cap) {
  const pts = [];
  const v = new THREE.Vector3();
  for (const { mesh, m } of gunList) {
    const pos = mesh.geometry.getAttribute('position');
    const col = mesh.geometry.getAttribute('color');
    for (let i = 0; i < pos.count; i++) {
      v.fromBufferAttribute(pos, i).applyMatrix4(m);
      if (v.z > mz + 0.05) continue;
      const d = Math.hypot(v.x - mx, v.y - my);
      if (d > cap) continue;
      pts.push([v.z, d, col ? [col.getX(i), col.getY(i), col.getZ(i)] : null, mesh]);
    }
  }
  return pts;
}

/**
 * The barrel where it comes out of the face (at zf): where its outside
 * begins, ahead of the face or at it, how thick it is there, its colour.
 */
function rootOf(pts, zf, mz) {
  const ahead = pts.filter((p) => p[0] > zf - 0.15);
  if (ahead.length < 6) return null;
  let z0 = Infinity;
  for (const p of ahead) if (p[0] < z0) z0 = p[0];
  const len = mz - z0;
  if (!(len > 0.3)) return null;
  // Its thickness over the first tenth of it (a bloomer's or a jacket's),
  // the outer points of each little length.
  const band = Math.max(0.12, len * 0.1);
  const near = ahead.filter((p) => p[0] < z0 + band);
  if (near.length < 3) return null;
  const ds = near.map((p) => p[1]).sort((x, y) => x - y);
  let r = ds[Math.floor(ds.length * 0.9)];
  if (!(r > 0.02)) return null;
  // No thicker than the barrel itself, much: what lies round the bore at
  // its root may be a slide or a cradle, not the tube.
  const mid = ahead.filter((p) => p[0] > z0 + len * 0.3 && p[0] < z0 + len * 0.7).map((p) => p[1]).sort((x, y) => x - y);
  const chase = mid.length >= 3 ? mid[Math.floor(mid.length * 0.9)] : r;
  // And where the barrel begins out ahead of the face, the length of
  // tube between is seen whole: no thicker than the barrel there.
  r = Math.min(r, z0 - zf > 0.15 ? chase * 1.15 + 0.01 : chase * 1.2 + 0.015);
  // And never standing proud of the barrel where the two overlap: no
  // thicker than its thinnest length over its first stretch.
  const reach = Math.max(0.15, Math.min(len * 0.25, 2.5 * r));
  for (let k = 0; k < 4; k++) {
    const a = z0 + (reach * k) / 4, b = z0 + (reach * (k + 1)) / 4;
    const ring = ahead.filter((p) => p[0] >= a && p[0] < b);
    if (ring.length >= 3) r = Math.min(r, Math.max(...ring.map((p) => p[1])));
  }
  const outer = near.filter((p) => p[1] > r * 0.6);
  const c = outer.find((p) => p[2]) || near.find((p) => p[2]);
  return { z0, r, len, color: c ? c[2] : null, mesh: (outer[0] || near[0])[3] };
}

/** A tube along the bore from z1 back to z0, open at neither end. */
function tube(mx, my, z0, z1, r, color, uv) {
  const seg = r > 0.15 ? 20 : 12;
  const geo = new THREE.CylinderGeometry(r, r, z1 - z0, seg, 1, false);
  geo.rotateX(Math.PI / 2);
  geo.translate(mx, my, (z0 + z1) / 2);
  if (color) {
    const n = geo.getAttribute('position').count;
    const cs = new Float32Array(n * 3);
    for (let i = 0; i < n; i++) cs.set(color, i * 3);
    geo.setAttribute('color', new THREE.BufferAttribute(cs, 3));
  }
  if (!uv) geo.deleteAttribute('uv');
  return geo;
}

/**
 * Carry every barrel of a mounting back into its gunhouse. Returns how many
 * were carried. Safe to call again: a mounting already done, or whose barrels
 * have not come in yet (a skin still loading), is left for next time.
 */
export function carryRoots(mount) {
  const node = mount.userData.gunNode;
  const muzzles = mount.userData.muzzles;
  if (!node || node === mount || !muzzles || !muzzles.length) return 0;
  if (node.userData.rootsCarried) return 0;
  const name = String(mount.userData.name || '');
  if (/tube/i.test(name)) return 0;
  const gunList = under(node, node, null);
  if (!gunList.length) return 0;
  // A mounting drawn in a model's own textured skin (the Yamato's, the
  // Satsumas') had its bags and sleeves fitted to its face by hand.
  if (gunList.some((g) => String(g.mesh.name).startsWith('skin:'))) return 0;
  const key = gunList.map((g) => g.mesh.geometry.uuid).join('|') + '/' + under(mount, mount, node).map((g) => g.mesh.geometry.uuid).join('|');
  node.userData.rootsCarried = true;
  let made = CACHE.get(key);
  if (made === undefined) {
    made = build(mount, node, muzzles, gunList);
    CACHE.set(key, made);
  }
  for (const { geo, mesh } of made) {
    const out = new THREE.Mesh(geo, [].concat(mesh.material)[0]);
    out.name = 'gun root';
    out.castShadow = mesh.castShadow;
    out.receiveShadow = mesh.receiveShadow;
    node.add(out);
  }
  return made.length;
}

function build(mount, node, muzzles, gunList) {
  // The house in the cradle's own (rest) frame.
  node.updateMatrix();
  const toCradle = node.matrix.clone().invert();
  const xs = muzzles.map((m) => m.x);
  const lo = Math.min(...xs) - 6, hi = Math.max(...xs) + 6;
  const T = triangles(under(mount, mount, node), toCradle, (a, b, c) => Math.max(a.x, b.x, c.x) > lo && Math.min(a.x, b.x, c.x) < hi);
  if (!T.length) return [];
  const H = bucketed(T);
  const out = [];
  const p = new THREE.Vector3();
  for (let i = 0; i < muzzles.length; i++) {
    const mz = muzzles[i];
    // How far round the bore its own barrel reaches: short of the next one.
    let gap = Infinity;
    for (let j = 0; j < muzzles.length; j++) if (j !== i) gap = Math.min(gap, Math.hypot(muzzles[j].x - mz.x, muzzles[j].y - mz.y));
    const cap = Math.min(gap * 0.48, 0.05 + 0.06 * Math.max(1, mz.z));
    const dbg = globalThis.ROOT_DEBUG ? (...a) => console.log('[roots]', mount.userData.name || '', i, ...a) : null;
    // The barrel's own line: the middle of its muzzle as drawn, which may
    // be a hand off the muzzle the mounting was armed with.
    let bx = mz.x, by = mz.y;
    {
      const ring = nearBore(gunList, mz.x, mz.y, mz.z, cap).filter((q) => q[0] > mz.z - Math.max(0.3, 0.06 * mz.z));
      const v = new THREE.Vector3();
      let x0 = Infinity, x1 = -Infinity, y0 = Infinity, y1 = -Infinity;
      for (const { mesh, m } of gunList) {
        const pos = mesh.geometry.getAttribute('position');
        for (let k = 0; k < pos.count; k++) {
          v.fromBufferAttribute(pos, k).applyMatrix4(m);
          if (v.z > mz.z + 0.05 || v.z < mz.z - Math.max(0.3, 0.06 * mz.z) || Math.hypot(v.x - mz.x, v.y - mz.y) > cap) continue;
          x0 = Math.min(x0, v.x); x1 = Math.max(x1, v.x); y0 = Math.min(y0, v.y); y1 = Math.max(y1, v.y);
        }
      }
      if (ring.length >= 4 && x1 > x0) { bx = (x0 + x1) / 2; by = (y0 + y1) / 2; }
    }
    const pts = nearBore(gunList, bx, by, mz.z, cap);
    // The face: the first point back along the bore with the gunhouse over
    // it, either side of it and behind it.
    const fine = Math.max(0.04, Math.min(0.12, cap * 0.3));
    let zf = null;
    for (let z = mz.z - 0.3; z > -Math.max(3, mz.z * 0.3); z -= fine) {
      p.set(bx, by, z);
      if (enclosed(H, p, 0)) { zf = z; break; }
    }
    if (zf === null) { if (dbg) dbg('no face', cap.toFixed(2), mz.z.toFixed(2)); continue; }
    const root = rootOf(pts, zf, mz.z);
    if (!root) { if (dbg) dbg('no root', cap.toFixed(2), zf.toFixed(2), mz.z.toFixed(2)); continue; }
    const r = Math.min(root.r, cap) * 0.97;
    // A barrel the model already carries on back inside (a canvas bag
    // drawn bending into the face, a sleeve run back to the breech) needs
    // nothing: a tube laid over it would only stand out of its bag.
    const behind = pts.filter((q) => q[0] < zf - 0.12 && q[0] > zf - 0.12 - Math.max(0.5, 3 * r) && q[1] > r * 0.55).length;
    if (behind >= 4) { if (dbg) dbg('carried on already', zf.toFixed(2), behind); continue; }
    // A barrel that begins well out ahead of the face is some other kind
    // of gun (an open mounting behind a shield): left as drawn.
    if (root.z0 - zf > 0.3 + 1.5 * r) { if (dbg) dbg('root far out', zf.toFixed(2), root.z0.toFixed(2)); continue; }
    // Back from the face inside the house as far as it stays hidden,
    // raised and depressed, to a little behind the trunnion.
    const step = Math.max(0.04, Math.min(0.15, r * 0.6));
    const end = Math.min(zf, 0) - Math.max(2 * r, 0.15);
    // Just behind a sloped face a point raised with the barrel comes out
    // through the face, but there it is where the barrel is: that is the
    // gap being filled. Deeper in, it must stay hidden.
    const lead = 0.3 + 2 * r;
    let last = null;
    for (let z = zf; z >= end; z -= step) {
      p.set(bx, by, z);
      if (enclosed(H, p, 0) && enclosed(H, p, RAISE) && enclosed(H, p, DEPRESS)) last = z;
      else if (zf - z > lead || !enclosed(H, p, 0)) break;
    }
    if (last === null) { if (dbg) dbg('not inside', zf.toFixed(2), root.z0.toFixed(2), root.r.toFixed(2)); continue; }
    if (dbg) dbg('ok', zf.toFixed(2), root.z0.toFixed(2), r.toFixed(2), last.toFixed(2));
    const z0 = last - step * 0.5;
    const z1 = root.z0 + Math.min(0.25 * root.len, Math.max(0.05, r));
    const uv = !!(root.mesh.geometry.getAttribute('uv') && [].concat(root.mesh.material).some((m) => m && m.map));
    out.push({ geo: tube(bx, by, z0, z1, r, root.mesh.geometry.getAttribute('color') ? root.color || [0.15, 0.15, 0.16] : null, uv), mesh: root.mesh });
  }
  return out;
}

/** Every mounting of a ship. */
export function carryAllRoots(group) {
  let n = 0;
  group.traverse((o) => { if (o.userData && o.userData.gunNode && o.userData.muzzles) n += carryRoots(o); });
  return n;
}
