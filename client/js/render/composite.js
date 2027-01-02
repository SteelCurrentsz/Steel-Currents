// A design off the Modding screen, drawn from the ships its parts came off.
//
// Every part of a design is a part of a real ship in the game (shared/
// modding.js): her hull, another's superstructure, a third's turrets. Each
// ship's model is built whole once (a "donor") and taken apart here:
//
//   * her painted mesh is cut along her own deck line into the hull -- plating,
//     decks, insides, and the barbettes her turrets stand on -- and the
//     superstructure: everything standing above her deck and inboard of her
//     sides, her bridge, funnels, masts and deckhouses;
//   * her turrets, secondary mounts, light guns and torpedo banks are the
//     model's own mountings, each a piece that trains.
//
// A design is the hull of one, with the superstructure of another set down on
// her deck -- scaled as the rules scaled it, following her sheer -- and the
// turrets and mountings of others on her barbettes and along her decks. What
// comes back is what every ship builder hands the renderer, so a design trains
// her turrets, fires and burns as any ship does.

import * as THREE from '../../../vendor/three.module.js';
import { SHIP_CLASSES } from '../../../shared/ships.js';
import { superScale } from '../../../shared/modding.js';

const DONORS = new Map();
const clampT = (t) => Math.max(-1, Math.min(1, t));

/** Whether a node, or anything over it, trains or moves: not part of the weld. */
function moving(o, root) {
  for (let n = o; n && n !== root; n = n.parent) if (n.userData && n.userData.dynamic) return true;
  return false;
}

/**
 * A mounting copied with everything it keeps a hand on: three.js copies a
 * node's userData through JSON, which would turn its hold on its own gun
 * cradle into a description of one, so it is lifted off first and put back
 * on the copy pointing at the copy's own nodes.
 */
function cloneMount(src) {
  const stash = [];
  src.traverse((o) => { stash.push([o, o.userData]); o.userData = {}; });
  const dst = src.clone(true);
  for (const [o, u] of stash) o.userData = u;
  const a = [];
  const b = [];
  src.traverse((o) => a.push(o));
  dst.traverse((o) => b.push(o));
  const map = new Map(a.map((o, i) => [o, b[i]]));
  const fix = (v, d = 0) => {
    if (v && v.isObject3D) return map.get(v) || v;
    if (Array.isArray(v)) return v.map((x) => fix(x, d + 1));
    if (v && typeof v === 'object' && Object.getPrototypeOf(v) === Object.prototype && d < 3) {
      const o = {};
      for (const k in v) o[k] = fix(v[k], d + 1);
      return o;
    }
    return v;
  };
  a.forEach((o, i) => { for (const k in o.userData) b[i].userData[k] = fix(o.userData[k]); });
  return dst;
}

/** The geometry of every welded mesh of a ship, in her own frame, a triangle list each. */
function staticPieces(group) {
  group.updateMatrixWorld(true);
  const out = [];
  group.traverse((o) => {
    if (!o.isMesh || !o.geometry || moving(o, group)) return;
    if (!o.geometry.attributes.position) return;
    let geo = o.geometry.index ? o.geometry.toNonIndexed() : o.geometry.clone();
    geo.applyMatrix4(o.matrixWorld);
    out.push({ geo, material: o.material, userData: { ...o.userData } });
  });
  return out;
}

/**
 * Split welded pieces in two by a test on each triangle's middle: those it
 * keeps, and the rest. Multi-material pieces come out a mesh to a material.
 */
function split(pieces, keep) {
  const yes = [];
  const no = [];
  for (const { geo, material, userData } of pieces) {
    const pos = geo.attributes.position.array;
    const n = pos.length / 9;
    const mi = new Int32Array(n);
    if (geo.groups.length) for (const gr of geo.groups) for (let v = gr.start; v < gr.start + gr.count; v += 3) mi[v / 3] = gr.materialIndex;
    const buckets = new Map();
    for (let t = 0; t < n; t++) {
      const i = t * 9;
      const k = keep((pos[i] + pos[i + 3] + pos[i + 6]) / 3, (pos[i + 1] + pos[i + 4] + pos[i + 7]) / 3, (pos[i + 2] + pos[i + 5] + pos[i + 8]) / 3);
      const key = `${k ? 1 : 0}|${mi[t]}`;
      if (!buckets.has(key)) buckets.set(key, []);
      buckets.get(key).push(t);
    }
    for (const [key, tris] of buckets) {
      const [k, m] = key.split('|').map(Number);
      const g = new THREE.BufferGeometry();
      for (const name of Object.keys(geo.attributes)) {
        const attr = geo.attributes[name];
        const size = attr.itemSize;
        const arr = new attr.array.constructor(tris.length * 3 * size);
        tris.forEach((t, j) => arr.set(attr.array.subarray(t * 3 * size, (t + 1) * 3 * size), j * 3 * size));
        g.setAttribute(name, new THREE.BufferAttribute(arr, size, attr.normalized));
      }
      const mat = Array.isArray(material) ? material[m] || material[0] : material;
      (k ? yes : no).push({ geo: g, material: mat, userData });
    }
  }
  return [yes, no];
}

/**
 * A ship taken apart: her hull and her superstructure, cut along her deck,
 * and her mountings. Built once and kept.
 */
function donor(id, buildWhole) {
  if (DONORS.has(id)) return DONORS.get(id);
  const cls = SHIP_CLASSES[id];
  const built = buildWhole(id);
  const g = built.group;
  const L = cls.hull.length;
  const lines = g.userData.lines;
  const deck = (z) => (lines && lines.sheer ? lines.sheer(clampT((2 * z) / L)) : built.deckY);
  const half = (z, y) => (lines && lines.shellAt ? lines.shellAt(clampT((2 * z) / L), y) : cls.hull.beam / 2);
  // Her barbettes and the houses right under her turrets stay with her hull:
  // the turrets put on her stand on them.
  const seats = cls.turrets.map((t) => [t.x, t.z, Math.max(3, (cls.gun.caliber / 1000) * 9 * 1.8)]);
  const onSeat = (x, z) => seats.some(([sx, sz, r]) => Math.hypot(x - sx, z - sz) < r);
  const above = (x, y, z) => {
    const d = deck(z);
    return y > d + 0.6 && Math.abs(x) < half(z, d) * 0.88;
  };
  const [sup, hull] = split(staticPieces(g), (x, y, z) => above(x, y, z) && !onSeat(x, z));
  const aaOf = (i) => {
    // The model's light mountings of her i'th light gun: nearest where her
    // datasheet stands them.
    const spec = cls.aa?.guns?.[i]?.mounts?.[0];
    const list = built.aaMounts || [];
    if (!spec || !list.length) return null;
    const at = new THREE.Vector3();
    let best = null;
    let bestD = 6;
    for (const m of list) {
      if (!m) continue;
      m.updateWorldMatrix(true, false);
      at.setFromMatrixPosition(m.matrixWorld);
      const d = Math.hypot(at.x - (spec.x || 0), at.z - spec.z);
      if (d < bestD) { bestD = d; best = m; }
    }
    return best;
  };
  const d = {
    id, cls, built, deck, hull, sup, lines,
    turretWith(guns) {
      const i = cls.turrets.findIndex((t) => t.guns === guns);
      return built.turrets?.[i >= 0 ? i : 0] || null;
    },
    sec: (built.secMounts || []).find(Boolean) || null,
    aaOf,
    torp: (built.torpMounts || []).find(Boolean) || null,
  };
  DONORS.set(id, d);
  return d;
}

/** Meshes out of split pieces, each moved by `warp` (x, y, z) => [x, y, z] if given. */
function meshes(pieces, warp = null) {
  const out = [];
  for (const { geo, material, userData } of pieces) {
    let g = geo;
    if (warp) {
      g = geo.clone();
      const p = g.attributes.position.array;
      for (let i = 0; i < p.length; i += 3) {
        const [x, y, z] = warp(p[i], p[i + 1], p[i + 2]);
        p[i] = x; p[i + 1] = y; p[i + 2] = z;
      }
      g.attributes.position.needsUpdate = true;
    }
    g.computeBoundingSphere();
    const m = new THREE.Mesh(g, material);
    m.userData = { ...userData };
    // A warped copy is this design's alone, and freed with her (dock.js).
    if (warp) m.userData.disposable = true;
    m.castShadow = true;
    out.push(m);
  }
  return out;
}

/**
 * A mounting off a donor, stood where `spec` (the design's class) puts it on
 * `hull`. `gunAt` is how high the donor's gun sat over the waterline where its
 * own ship had it. A position of the hull's own is given its own height --
 * unless that was up on a superstructure the design has swapped for another,
 * when it stands on her deck, as a position made for her does.
 */
function stand(group, piece, gunAt, spec, hull, rest, swapped) {
  if (!piece) return null;
  const m = cloneMount(piece);
  piece.updateWorldMatrix(true, false);
  const base = new THREE.Vector3().setFromMatrixPosition(piece.matrixWorld).y;
  const deck = hull.deck(spec.z);
  const own = Number.isFinite(spec.my) && Number.isFinite(gunAt) ? spec.my - (gunAt - base) : deck;
  const y = spec.deck || (swapped && own - deck > 2.5) ? deck : Math.max(deck - 0.5, own);
  m.position.set(spec.x || 0, y, spec.z);
  m.rotation.set(0, rest, 0);
  m.userData.rest = 0;
  m.userData.dynamic = true;
  group.add(m);
  return m;
}

/**
 * The design `cls` built off her donors. `buildWhole(id)` builds a ship of the
 * game's whole, as the renderer would; every donor must be loaded.
 */
export function composeDesign(cls, buildWhole) {
  const bp = cls.custom.blueprint;
  const A = donor(bp.hull, buildWhole);
  const B = donor(bp.superstructure, buildWhole);
  const s = superScale(bp.hull, bp.superstructure);
  const root = new THREE.Group();

  // Her hull, without whatever superstructure she was built with.
  for (const m of meshes(A.hull)) root.add(m);
  // Another's superstructure, scaled and set down on her deck along its length.
  for (const m of meshes(B.sup, (x, y, z) => {
    const z2 = z * s;
    return [x * s, A.deck(z2) + (y - B.deck(z)) * s, z2];
  })) root.add(m);

  // Turrets on her own barbettes.
  const G = donor(bp.main.gun, buildWhole);
  const seats = A.built.turrets || [];
  const turrets = [];
  SHIP_CLASSES[bp.hull].turrets.forEach((t, i) => {
    const guns = bp.main.slots[i];
    if (!guns) return;
    const piece = G.turretWith(guns);
    if (!piece) return;
    const m = cloneMount(piece);
    const seat = seats[i];
    if (seat) {
      seat.updateWorldMatrix(true, false);
      m.position.setFromMatrixPosition(seat.matrixWorld);
    } else {
      m.position.set(t.x, A.deck(t.z) + 1, t.z);
    }
    m.rotation.set(0, t.rest ?? t.angle, 0);
    m.userData.rest = 0;
    m.userData.dynamic = true;
    root.add(m);
    turrets.push(m);
  });

  // Secondaries, light guns and torpedo banks where her class stands them.
  const swapped = bp.superstructure !== bp.hull;
  const secMounts = [];
  if (cls.secondary && bp.sec.gun) {
    const S = donor(bp.sec.gun, buildWhole);
    const at = S.cls.secondary?.mounts?.[0]?.my;
    for (const spec of cls.secondary.mounts) secMounts.push(stand(root, S.sec, at, spec, A, spec.rest ?? spec.angle, swapped));
  }
  const aaMounts = [];
  (cls.aa?.guns || []).forEach((gun, k) => {
    const [id, i] = bp.aa[k].gun.split(':');
    const D = donor(id, buildWhole);
    const piece = D.aaOf(Number(i));
    const at = D.cls.aa?.guns?.[Number(i)]?.mounts?.[0]?.my;
    for (const spec of gun.mounts) aaMounts.push(stand(root, piece, at, spec, A, spec.rest ?? spec.angle, swapped));
  });
  const torpMounts = [];
  if (cls.torpedoes && bp.torp.gun) {
    const T = donor(bp.torp.gun, buildWhole);
    const at = T.cls.torpedoes?.mounts?.[0]?.my;
    for (const spec of cls.torpedoes.mounts) torpMounts.push(stand(root, T.torp, at, spec, A, spec.rest ?? spec.angle, swapped));
  }

  const deckY = A.deck(0);
  Object.assign(root.userData, {
    classId: cls.id, length: cls.hull.length, beam: cls.hull.beam, deckY,
    // Where a point of the ship her upperworks came off is on this one.
    superAt: { id: bp.superstructure, s, y: (y, z) => A.deck(z * s) + (y - B.deck(z)) * s },
    lines: A.lines, turrets, secMounts, aaMounts, torpMounts, rbuMounts: [],
    // Her torpedo banks came off another ship already fitted with their fish.
    fireTubes: !!torpMounts.length,
  });
  return {
    group: root, turrets, length: cls.hull.length, beam: cls.hull.beam, deckY,
    secMounts, aaMounts, torpMounts, rbuMounts: [],
  };
}

/** Every ship a design is built from, for loading them first. */
export function donorsOf(cls) {
  const bp = cls?.custom?.blueprint;
  if (!bp) return [];
  return [...new Set([bp.hull, bp.superstructure, bp.main.gun, bp.sec.gun, bp.torp.gun, ...bp.aa.map((a) => a.gun.split(':')[0])].filter(Boolean))];
}
