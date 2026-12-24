// Is every catapult clear? Each ship that has one is built as the renderer
// builds her, and each of her scouts is trained out, shot off and flown away
// over her: whatever of the ship her scout, its car or its girder comes
// within a hand of on the way is listed, with the piece of the model it is
// part of, so it can be cut away (`cut` in seaplaneFits.js) or the catapult
// moved clear of it.
//
//   node build/catapult-audit.mjs              every ship with a catapult
//   node build/catapult-audit.mjs iowa kgv     those
//   PIECES=1 ...                               and the whole piece each thing hit belongs to
//   RUN=1 ...                                  and where the shot leaves her (`run` in FITTED_SCOUTS)
//
// Also exported for the tests: `auditCatapults(group, opts)`.

import path from 'node:path';
import { fileURLToPath } from 'node:url';
import * as THREE from '../vendor/three.module.js';
import { CATAPULT } from '../client/js/render/catapultModel.js';

// The side of a block of the ship's steel as it is filed here, and how close
// a sample of the aeroplane may come to steel in the same block.
const CELL = 0.25;
const NEAR = 0.03;
// The turntable's radius, and a little: what is under a girder there carries it.
const FOOT = CATAPULT.radius * 1.15;

const key = (i, j, k) => (i + 2048) * 16777216 + (j + 1024) * 4096 + (k + 2048);

/** Every drawn triangle under `root` as nine numbers in `to`'s frame; `skip` leaves a node and all under it out. */
export function triangles(root, to, skip = () => false) {
  const tris = [];
  const from = [];
  const m = new THREE.Matrix4();
  const v = new THREE.Vector3();
  const walk = (o) => {
    if (o.visible === false || skip(o)) return;
    if (o.isMesh && !o.isInstancedMesh && o.geometry?.attributes.position && o.userData.mergeKey !== 'in') {
      const { index, attributes: { position: P } } = o.geometry;
      m.multiplyMatrices(to, o.matrixWorld);
      const n = index ? index.count : P.count;
      for (let i = 0; i + 2 < n; i += 3) {
        const q = [];
        for (let k = 0; k < 3; k++) {
          v.fromBufferAttribute(P, index ? index.getX(i + k) : i + k).applyMatrix4(m);
          q.push(v.x, v.y, v.z);
        }
        tris.push(q);
        from.push(o);
      }
    } else if (o.isInstancedMesh) {
      const one = new THREE.Matrix4();
      const { index, attributes: { position: P } } = o.geometry;
      const n = index ? index.count : P.count;
      for (let c = 0; c < o.count; c++) {
        o.getMatrixAt(c, one);
        m.multiplyMatrices(to, o.matrixWorld).multiply(one);
        for (let i = 0; i + 2 < n; i += 3) {
          const q = [];
          for (let k = 0; k < 3; k++) { v.fromBufferAttribute(P, index ? index.getX(i + k) : i + k).applyMatrix4(m); q.push(v.x, v.y, v.z); }
          tris.push(q); from.push(o);
        }
      }
    }
    for (const c of o.children) walk(c);
  };
  walk(root);
  return { tris, from };
}

/** Points over the triangles, `step` apart, one kept to a block of `step`. */
function samples(tris, step) {
  const seen = new Set();
  const out = [];
  for (const q of tris) {
    const e = Math.max(Math.hypot(q[3] - q[0], q[4] - q[1], q[5] - q[2]), Math.hypot(q[6] - q[0], q[7] - q[1], q[8] - q[2]),
      Math.hypot(q[6] - q[3], q[7] - q[4], q[8] - q[5]));
    const n = Math.min(80, Math.ceil(e / step));
    for (let a = 0; a <= n; a++) {
      for (let b = 0; a + b <= n; b++) {
        const u = n ? a / n : 0, w = n ? b / n : 0, r = 1 - u - w;
        const x = q[0] * r + q[3] * u + q[6] * w, y = q[1] * r + q[4] * u + q[7] * w, z = q[2] * r + q[5] * u + q[8] * w;
        const k = key(Math.round(x / step), Math.round(y / step), Math.round(z / step));
        if (seen.has(k)) continue;
        seen.add(k);
        out.push(x, y, z);
      }
    }
  }
  return out;
}

const A = new THREE.Vector3(), B = new THREE.Vector3(), C = new THREE.Vector3(), Q = new THREE.Vector3(), P = new THREE.Vector3();
const TRI = new THREE.Triangle(A, B, C);

/** The ship's steel, filed in blocks, asked how near a point it comes. */
class Steel {
  constructor({ tris, from }, near) {
    this.tris = tris;
    this.from = from;
    this.cells = new Map();
    for (let t = 0; t < tris.length; t++) {
      const q = tris[t];
      const lo = [0, 1, 2].map((a) => Math.min(q[a], q[a + 3], q[a + 6]) - NEAR);
      const hi = [0, 1, 2].map((a) => Math.max(q[a], q[a + 3], q[a + 6]) + NEAR);
      if (near && !near(lo, hi)) continue;
      const i = lo.map((v) => Math.floor(v / CELL)), j = hi.map((v) => Math.floor(v / CELL));
      const nx = q.length && [
        (q[4] - q[1]) * (q[8] - q[2]) - (q[5] - q[2]) * (q[7] - q[1]),
        (q[5] - q[2]) * (q[6] - q[0]) - (q[3] - q[0]) * (q[8] - q[2]),
        (q[3] - q[0]) * (q[7] - q[1]) - (q[4] - q[1]) * (q[6] - q[0])];
      const l = Math.hypot(...nx) || 1;
      for (let a = i[0]; a <= j[0]; a++) {
        for (let b = i[1]; b <= j[1]; b++) {
          for (let c = i[2]; c <= j[2]; c++) {
            // Big flat plates: only the blocks their plane goes through.
            const d = ((a + 0.5) * CELL - q[0]) * nx[0] + ((b + 0.5) * CELL - q[1]) * nx[1] + ((c + 0.5) * CELL - q[2]) * nx[2];
            if (Math.abs(d) / l > CELL * 0.87 + NEAR) continue;
            const k = key(a, b, c);
            const list = this.cells.get(k);
            if (list) list.push(t); else this.cells.set(k, [t]);
          }
        }
      }
    }
  }

  /** The triangle within NEAR of (x, y, z), or -1. */
  at(x, y, z) {
    const list = this.cells.get(key(Math.floor(x / CELL), Math.floor(y / CELL), Math.floor(z / CELL)));
    if (!list) return -1;
    P.set(x, y, z);
    for (const t of list) {
      const q = this.tris[t];
      A.set(q[0], q[1], q[2]); B.set(q[3], q[4], q[5]); C.set(q[6], q[7], q[8]);
      TRI.closestPointToPoint(P, Q);
      if (Q.distanceToSquared(P) < NEAR * NEAR) return t;
    }
    return -1;
  }
}

/** Runs of `tris` joined corner to corner (a centimetre), as a piece number each. */
export function pieces(tris) {
  const up = [];
  const find = (i) => { while (up[i] !== i) { up[i] = up[up[i]]; i = up[i]; } return i; };
  const corner = new Map();
  for (let t = 0; t < tris.length; t++) {
    up.push(t);
    for (let k = 0; k < 9; k += 3) {
      const c = `${Math.round(tris[t][k] * 100)},${Math.round(tris[t][k + 1] * 100)},${Math.round(tris[t][k + 2] * 100)}`;
      const o = corner.get(c);
      if (o === undefined) corner.set(c, t); else { const a = find(t), b = find(o); if (a !== b) up[a] = b; }
    }
  }
  return (t) => find(t);
}

/** What a mesh is part of, if that trains or elevates: nothing of that can be cut away. */
export function moving(o) {
  for (let n = o; n; n = n.parent) if (n.userData?.dynamic) return `MOVES ${n.name || n.userData.name || n.parent?.name || 'mounting'}`;
  return '';
}

const boxOf = () => [Infinity, -Infinity, Infinity, -Infinity, Infinity, -Infinity];
const grow = (b, x, y, z) => {
  b[0] = Math.min(b[0], x); b[1] = Math.max(b[1], x);
  b[2] = Math.min(b[2], y); b[3] = Math.max(b[3], y);
  b[4] = Math.min(b[4], z); b[5] = Math.max(b[5], z);
};

/**
 * Work every catapult of a built ship and list what is in its way.
 * `g` her group with `userData.deck`. Returns `{ hits, shots }`: each hit is
 * `{ cat, what, when, n, box, tri, others }`, each shot where she left.
 */
export function auditCatapults(g, { step = 0.12, dt = 0.04, wantPieces = false } = {}) {
  const deck = g.userData.deck;
  g.updateMatrixWorld(true);
  const inv = new THREE.Matrix4().copy(g.matrixWorld).invert();
  const own = new Set(deck.cats.map((c) => c.group));
  const railY = new THREE.Vector3().setFromMatrixPosition(deck.cats[0].group.matrixWorld).applyMatrix4(inv).y + 1;
  // Her steel near enough any catapult to matter.
  const near = (lo, hi) => hi[1] > railY - 2.5 && lo[1] < railY + 16
    && deck.cats.some((c) => {
      const p = P.setFromMatrixPosition(c.group.matrixWorld).applyMatrix4(inv);
      return lo[0] < p.x + 48 && hi[0] > p.x - 48 && lo[2] < p.z + 48 && hi[2] > p.z - 48;
    });
  const ship = triangles(g, inv, (o) => own.has(o));
  const steel = new Steel(ship, near);
  const rel = new THREE.Matrix4();
  const parts = (c) => {
    // Each in its own node's frame: the aeroplane (her airscrew's whole
    // disc), the car, and the girder.
    const of = (node, skip, s = step) => {
      const t = triangles(node, new THREE.Matrix4().copy(node.matrixWorld).invert(), skip);
      return { node, pts: samples(t.tris, s), tris: t.tris };
    };
    const plane = of(c.plane, (o) => o === c.prop);
    if (c.prop) {
      const pr = of(c.prop, undefined, step * 1.5);
      const at = new THREE.Matrix4().copy(c.plane.matrixWorld).invert().multiply(c.prop.matrixWorld);
      const v = new THREE.Vector3(), r = new THREE.Matrix4();
      for (let a = 0; a < 12; a++) {
        r.makeRotationZ(a * Math.PI / 6);
        for (let i = 0; i < pr.pts.length; i += 3) {
          v.set(pr.pts[i], pr.pts[i + 1], pr.pts[i + 2]).applyMatrix4(r).applyMatrix4(at);
          plane.pts.push(v.x, v.y, v.z);
        }
      }
    }
    return { plane, car: of(c.car, (o) => o === c.plane), girder: of(c.group, (o) => o === c.car || o.name === 'catapult turntable') };
  };
  const all = new Map(deck.cats.map((c) => [c, parts(c)]));
  const hits = [];
  const shots = [];
  deck.cats.forEach((c, ci) => {
    const byKind = new Map();
    const t0 = 1000 * (ci + 1);
    const side = Math.sign(Math.sin((c.base || 0) + c.sgn * deck.rig.OUT)) || 1;
    g.userData.launch(t0, null, deck.run, 0, 0, 0, deck.cats.length > 1 ? side : undefined);
    if (deck.live !== c) { hits.push({ cat: ci, what: 'launch', when: 'never', n: 1, box: boxOf(), note: 'another catapult fired' }); return; }
    let last = [];
    const v = new THREE.Vector3();
    const tested = new Map();
    const test = (part, when) => {
      const { node, pts } = part;
      rel.multiplyMatrices(inv, node.matrixWorld);
      const e = rel.elements;
      const was = tested.get(part);
      // Not again where it has hardly moved.
      if (was) {
        let d = Math.hypot(e[12] - was[12], e[13] - was[13], e[14] - was[14]);
        for (const a of [0, 4, 8]) d += 6 * Math.hypot(e[a] - was[a], e[a + 1] - was[a + 1], e[a + 2] - was[a + 2]);
        if (d < 0.1) return;
      }
      tested.set(part, Float64Array.from(e));
      const what = part.what;
      for (let i = 0; i < pts.length; i += 3) {
        const x = pts[i], y = pts[i + 1], z = pts[i + 2];
        const sx = e[0] * x + e[4] * y + e[8] * z + e[12];
        const sy = e[1] * x + e[5] * y + e[9] * z + e[13];
        const sz = e[2] * x + e[6] * y + e[10] * z + e[14];
        // About its pivot, under the rails, is what it stands and turns on; the
        // rest of it swings out over her deck, and a railing in its way counts.
        if (what === 'girder' && sy < railY - 0.35 && x * x + z * z < FOOT * FOOT) continue;
        // And the car runs on its rails.
        if (what === 'car' && sy < railY + 0.12) continue;
        const t = steel.at(sx, sy, sz);
        if (t < 0) continue;
        const kk = `${what}|${when}`;
        if (!byKind.has(kk)) byKind.set(kk, new Map());
        const m = byKind.get(kk);
        const h = m.get(t) || { n: 0, box: boxOf() };
        h.n++; grow(h.box, sx, sy, sz);
        m.set(t, h);
      }
    };
    const P0 = all.get(c);
    P0.plane.what = 'scout'; P0.car.what = 'car'; P0.girder.what = 'girder';
    // The other scouts, each found by her own sphere of points.
    const others = deck.cats.filter((q) => q !== c).map((q) => all.get(q).plane);
    let lap = 0, lapAt = null;
    for (let t = t0; t < t0 + deck.run + 9 && !(deck.airborne && t > t0 + deck.run + 5); t += dt) {
      g.userData.step(t);
      g.updateMatrixWorld(true);
      const u = t - t0;
      const pace = (deck.rig.RUNUP + deck.profile.rows.length * deck.profile.dt) / deck.run;
      const when = u === 0 ? 'stowed' : u * pace < deck.rig.TRAIN ? 'training' : u * pace < deck.rig.RUNUP ? 'trained' : 'shot';
      if (!c.gone) test(P0.plane, when);
      test(P0.car, when);
      test(P0.girder, when);
      if (!c.gone && Math.round(u / dt) % 5 === 0) {
        // Against the other scouts, in blocks of 25 cm.
        for (const o of others) {
          const cells = new Set();
          rel.multiplyMatrices(inv, o.node.matrixWorld);
          for (let i = 0; i < o.pts.length; i += 3) {
            v.set(o.pts[i], o.pts[i + 1], o.pts[i + 2]).applyMatrix4(rel);
            cells.add(key(Math.floor(v.x / CELL), Math.floor(v.y / CELL), Math.floor(v.z / CELL)));
          }
          rel.multiplyMatrices(inv, P0.plane.node.matrixWorld);
          let n = 0;
          for (let i = 0; i < P0.plane.pts.length; i += 3) {
            v.set(P0.plane.pts[i], P0.plane.pts[i + 1], P0.plane.pts[i + 2]).applyMatrix4(rel);
            if (cells.has(key(Math.floor(v.x / CELL), Math.floor(v.y / CELL), Math.floor(v.z / CELL)))) n++;
          }
          if (n > lap) { lap = n; lapAt = when; }
        }
      }
    }
    if (lap > 2) hits.push({ cat: ci, what: 'scout', when: lapAt, n: lap, box: null, note: 'the other scout' });
    for (const [kk, m] of byKind) {
      const [what, when] = kk.split('|');
      hits.push({ cat: ci, what, when, tris: m });
    }
    if (deck.endMatrix) {
      const m = new THREE.Matrix4().multiplyMatrices(inv, deck.endMatrix);
      const e = new THREE.Vector3().setFromMatrixPosition(m);
      const f = new THREE.Vector3(0, 0, 1).transformDirection(m);
      shots.push({ cat: ci, out: Math.hypot(e.x, e.z), bearing: Math.atan2(e.x, e.z), heading: Math.atan2(f.x, f.z), height: e.y });
    }
    g.userData.recover();
    g.userData.step(t0 + 500);
    g.updateMatrixWorld(true);
  });
  // What was hit, gathered into things: hits a metre apart are one.
  const out = [];
  let run = null;
  if (wantPieces) run = pieces(ship.tris);
  for (const h of hits) {
    if (!h.tris) { out.push(h); continue; }
    const groups = [];
    for (const [t, r] of h.tris) {
      const id = run ? run(t) : null;
      const s = groups.find((q) => (run ? q.piece === id : [0, 2, 4].every((a) => r.box[a] < q.box[a + 1] + 0.6 && r.box[a + 1] > q.box[a] - 0.6)));
      if (s) { s.n += r.n; for (const a of [0, 2, 4]) { s.box[a] = Math.min(s.box[a], r.box[a]); s.box[a + 1] = Math.max(s.box[a + 1], r.box[a + 1]); } s.tri.push(t); }
      else groups.push({ cat: h.cat, what: h.what, when: h.when, n: r.n, box: [...r.box], piece: id, tri: [t], name: moving(ship.from[t]) });
    }
    out.push(...groups);
  }
  // The same thing met at another moment of the evolution is told once.
  for (let i = out.length - 1; i > 0; i--) {
    const h = out[i];
    if (!h.tri) continue;
    const s = out.slice(0, i).find((q) => q.tri && q.cat === h.cat && q.what === h.what && (run ? q.piece === h.piece
      : [0, 2, 4].every((a) => h.box[a] < q.box[a + 1] + 0.3 && h.box[a + 1] > q.box[a] - 0.3)));
    if (!s) continue;
    s.n += h.n; s.tri.push(...h.tri);
    if (!s.when.includes(h.when)) s.when += `+${h.when}`;
    for (const a of [0, 2, 4]) { s.box[a] = Math.min(s.box[a], h.box[a]); s.box[a + 1] = Math.max(s.box[a + 1], h.box[a + 1]); }
    out.splice(i, 1);
  }
  const whole = new Map();
  if (run) {
    const want = new Set(out.map((h) => h.piece).filter((p) => p != null));
    for (let t = 0; t < ship.tris.length; t++) {
      const id = run(t);
      if (!want.has(id)) continue;
      const w = whole.get(id) || { box: boxOf(), n: 0 };
      const q = ship.tris[t];
      for (let k = 0; k < 9; k += 3) grow(w.box, q[k], q[k + 1], q[k + 2]);
      w.n++;
      whole.set(id, w);
    }
  }
  for (const h of out) if (h.tri) h.quads = [...new Set(h.tri)].map((t) => ship.tris[t]);
  return { hits: out, shots, whole };
}

const fmt = (b) => (b ? `x ${b[0].toFixed(1)}..${b[1].toFixed(1)}  y ${b[2].toFixed(1)}..${b[3].toFixed(1)}  z ${b[4].toFixed(1)}..${b[5].toFixed(1)}` : '');

if (process.argv[1] && path.resolve(process.argv[1]) === fileURLToPath(import.meta.url)) {
  const { buildShip, loadShips } = await import('../client/js/render/ships.js');
  const { SEAPLANE_FITS } = await import('../client/js/render/seaplaneFits.js');
  const { SHIP_CLASSES } = await import('../shared/ships.js');
  const ids = process.argv.slice(2).length ? process.argv.slice(2) : [...Object.keys(SEAPLANE_FITS), 'soyuz'];
  for (const id of ids) {
    await loadShips([id]);
    const cls = SHIP_CLASSES[id];
    // A ship not yet given her aircraft is audited all the same.
    if (!cls.planes) cls.planes = { ...SHIP_CLASSES.bismarck.planes };
    const g = buildShip(id).group;
    if (!g.userData.deck?.cats) { console.log(`${id}: no working catapult`); continue; }
    const { hits, shots, whole } = auditCatapults(g, { wantPieces: !!process.env.PIECES });
    const lines = hits.filter((h) => h.n > 2).sort((a, b) => b.n - a.n);
    console.log(`${id}: ${lines.length ? `${lines.length} in the way` : 'clear'}`);
    for (const h of lines.slice(0, +(process.env.MOST || 14))) {
      const w = h.piece != null && whole.get(h.piece);
      console.log(`   cat ${h.cat} ${h.what.padEnd(6)} ${h.when.padEnd(20)} n ${String(h.n).padEnd(5)} ${fmt(h.box)} ${h.note || h.name || ''}${w ? `\n        piece ${fmt(w.box)} (${w.n})` : ''}`);
    }
    if (process.env.RUN) for (const s of shots) console.log(`   run: [${s.out.toFixed(1)}, ${s.bearing.toFixed(3)}, ${s.heading.toFixed(3)}, ${s.height.toFixed(1)}] cat ${s.cat}`);
  }
}
