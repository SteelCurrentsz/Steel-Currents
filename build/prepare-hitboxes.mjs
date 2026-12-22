// The shape every ship is hit on, cut from the model she is drawn with.
//
//   node build/prepare-hitboxes.mjs            every ship
//   node build/prepare-hitboxes.mjs iowa hood  those, the rest kept as they are
//
// Run it after any change to a ship's model (or a new ship): what a shell
// meets in the battle (shared/hitbox.js) is read from what this writes,
// client/js/render/hitboxes.data.js, and a test checks the two still agree.
//
// Each ship is built as the renderer builds her and cut into upright columns,
// a fraction of a metre square. Down each column goes the list of heights her
// steel stands at, worked out from every triangle clipped to the column, so a
// height is right to 10 cm and an edge to a column's width. Then the sea of air
// round her is let in from outside, and what it cannot reach -- her inside --
// is solid. Her turrets, secondaries and tubes are cut on their own, body and
// barrels apart, in their own frames, because they train.
//
// Left out: her insides (they are behind her plating), rigging and railings
// drawn as cut-out cards, glass and other see-through things, and the
// aeroplanes and boats' loads that come and go from her decks.

import { writeFileSync, existsSync } from 'node:fs';
import { Worker, isMainThread, parentPort, workerData } from 'node:worker_threads';
import { availableParallelism } from 'node:os';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import * as THREE from '../vendor/three.module.js';
import { buildShip, loadShips } from '../client/js/render/ships.js';
import { SHIP_CLASSES } from '../shared/ships.js';
import { Y_STEP, encodeGrid } from '../shared/hitbox.js';

const OUT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../client/js/render/hitboxes.data.js');

/** How wide a column is: finer on a small ship, never coarser than a heavy shell is thick. */
export const cellFor = (length) => Math.min(0.4, Math.max(0.15, length / 500));

/** What is drawn of her that a shell can strike, as [mesh, mount index or -1, is it barrels]. */
function solids(built, moving) {
  const skip = new Set();
  const g = built.group;
  g.traverse((o) => {
    const u = o.userData || {};
    if (u.wings || u.aero) skip.add(o);
  });
  for (const c of g.userData.catapults || []) if (c.plane) skip.add(c.plane);
  const out = [];
  const walk = (o, at, gun) => {
    if (o.visible === false || skip.has(o)) return;
    const m = moving.findIndex((q) => q.node === o);
    if (m >= 0) { at = m; gun = false; }
    if (at >= 0 && moving[at].gun === o) gun = true;
    if (o.isMesh && o.geometry?.attributes.position && o.userData.mergeKey !== 'in' && o.name !== 'cards') {
      const mats = Array.isArray(o.material) ? o.material : [o.material];
      if (!mats.every((q) => q.transparent || q.alphaTest > 0 || q.visible === false)) out.push([o, at, gun]);
    }
    for (const c of o.children) walk(c, at, gun);
  };
  walk(g, -1, false);
  return out;
}

/** The heights a set of triangles stands at in each column of a grid that holds them. */
function columns(tris, cell) {
  let x0 = Infinity, z0 = Infinity, x1 = -Infinity, z1 = -Infinity, y0 = Infinity;
  for (let i = 0; i < tris.length; i += 3) {
    x0 = Math.min(x0, tris[i]); x1 = Math.max(x1, tris[i]);
    y0 = Math.min(y0, tris[i + 1]);
    z0 = Math.min(z0, tris[i + 2]); z1 = Math.max(z1, tris[i + 2]);
  }
  const nx = Math.max(1, Math.ceil((x1 - x0) / cell + 1e-6)), nz = Math.max(1, Math.ceil((z1 - z0) / cell + 1e-6));
  // Middled on her, so port and starboard are cut alike.
  x0 = (x0 + x1) / 2 - (nx * cell) / 2;
  z0 = (z0 + z1) / 2 - (nz * cell) / 2;
  const cols = Array.from({ length: nx * nz }, () => []);
  // A polygon cut at a line x (or z) = v, one side of it kept.
  const cut = (P, ax, v, keepAbove) => {
    const Q = [];
    const n = P.length / 3;
    for (let i = 0; i < n; i++) {
      const a = i * 3, b = ((i + 1) % n) * 3;
      const da = keepAbove ? P[a + ax] - v : v - P[a + ax];
      const db = keepAbove ? P[b + ax] - v : v - P[b + ax];
      if (da >= 0) Q.push(P[a], P[a + 1], P[a + 2]);
      if ((da > 0 && db < 0) || (da < 0 && db > 0)) {
        const t = da / (da - db);
        Q.push(P[a] + (P[b] - P[a]) * t, P[a + 1] + (P[b + 1] - P[a + 1]) * t, P[a + 2] + (P[b + 2] - P[a + 2]) * t);
      }
    }
    return Q;
  };
  const span = (P, ax) => {
    let lo = Infinity, hi = -Infinity;
    for (let i = ax; i < P.length; i += 3) { if (P[i] < lo) lo = P[i]; if (P[i] > hi) hi = P[i]; }
    return [lo, hi];
  };
  const at = (v, o, n) => Math.min(n - 1, Math.max(0, Math.floor((v - o) / cell)));
  for (let t = 0; t < tris.length; t += 9) {
    const T = Array.from(tris.subarray(t, t + 9));
    const [zl, zh] = span(T, 2);
    const k0 = at(zl, z0, nz), k1 = at(zh, z0, nz);
    for (let k = k0; k <= k1; k++) {
      let S = T;
      if (k > k0) S = cut(S, 2, z0 + k * cell, true);
      if (k < k1) S = cut(S, 2, z0 + (k + 1) * cell, false);
      if (S.length < 3) continue;
      const [xl, xh] = span(S, 0);
      const i0 = at(xl, x0, nx), i1 = at(xh, x0, nx);
      for (let i = i0; i <= i1; i++) {
        let C = S;
        if (i > i0) C = cut(C, 0, x0 + i * cell, true);
        if (i < i1) C = cut(C, 0, x0 + (i + 1) * cell, false);
        if (C.length < 3) continue;
        const [lo, hi] = span(C, 1);
        cols[k * nx + i].push(Math.floor((lo - y0) / Y_STEP), Math.max(Math.floor((lo - y0) / Y_STEP) + 1, Math.ceil((hi - y0) / Y_STEP)));
      }
    }
  }
  return { cell, nx, nz, x0, y0, z0, cols: cols.map((c) => merge(c, Math.round(0.2 / Y_STEP))) };
}

/** Runs [lo, hi, lo, hi ...] in order, those that touch or all but touch made one. */
function merge(c, gap) {
  const p = [];
  for (let i = 0; i < c.length; i += 2) p.push([c[i], c[i + 1]]);
  p.sort((a, b) => a[0] - b[0]);
  const out = [];
  for (const [a, b] of p) {
    if (out.length && a <= out[out.length - 1] + gap) out[out.length - 1] = Math.max(out[out.length - 1], b);
    else out.push(a, b);
  }
  return out;
}

/** Let the air in from outside; whatever it does not reach is inside her, and solid. */
function fill(G, bottom = false) {
  const { nx, nz, cols } = G;
  const INF = 1e9;
  // The gaps in each column: under the lowest, between, over the highest.
  const gaps = cols.map((c) => {
    const g = [];
    let lo = -INF;
    for (let i = 0; i < c.length; i += 2) { g.push([lo, c[i], false]); lo = c[i + 1]; }
    g.push([lo, INF, false]);
    return g;
  });
  const todo = [];
  const reach = (k, j) => { const g = gaps[k][j]; if (!g[2]) { g[2] = true; todo.push(k, j); } };
  // Under her and over her is open; so is everything at the grid's edge.
  gaps.forEach((g, k) => {
    reach(k, 0); reach(k, g.length - 1);
    const i = k % nx, z = (k - i) / nx;
    if (!i || !z || i === nx - 1 || z === nz - 1) g.forEach((q, j) => reach(k, j));
  });
  const LEAST = Math.max(2, Math.round(G.cell * 0.75 / Y_STEP));
  while (todo.length) {
    const j = todo.pop(), k = todo.pop();
    const [a, b] = gaps[k][j];
    const i = k % nx, z = (k - i) / nx;
    for (const n of [i ? k - 1 : -1, i < nx - 1 ? k + 1 : -1, z ? k - nx : -1, z < nz - 1 ? k + nx : -1]) {
      if (n < 0) continue;
      gaps[n].forEach((q, m) => { if (!q[2] && Math.min(b, q[1]) - Math.max(a, q[0]) >= LEAST) reach(n, m); });
    }
  }
  // Her bottom is met by nothing that falls, and by a fish well up her side:
  // it is kept to the nearest half metre down, which is a third off the file.
  const deep = (-1 - G.y0) / Y_STEP, half = 0.5 / Y_STEP;
  G.cols = cols.map((c, k) => {
    const out = [];
    for (let i = 0; i < c.length; i += 2) {
      if (i && !gaps[k][i / 2][2]) out[out.length - 1] = c[i + 1];
      else out.push(c[i], c[i + 1]);
    }
    if (bottom && out.length && out[0] < deep) out[0] = Math.floor(out[0] / half) * half;
    return out;
  });
  return G;
}

/** Every triangle of a mesh, in the frame `inv` puts the world into. */
function trianglesOf(o, inv, into) {
  const pos = o.geometry.attributes.position, idx = o.geometry.index;
  const v = new THREE.Vector3();
  const one = (M) => {
    const n = idx ? idx.count : pos.count;
    const from = Math.max(0, o.geometry.drawRange.start), to = Math.min(n, from + o.geometry.drawRange.count);
    for (let i = from; i < to; i++) {
      v.fromBufferAttribute(pos, idx ? idx.getX(i) : i).applyMatrix4(M);
      into.push(v.x, v.y, v.z);
    }
  };
  const M = new THREE.Matrix4().multiplyMatrices(inv, o.matrixWorld);
  if (!o.isInstancedMesh) { one(M); return; }
  const I = new THREE.Matrix4();
  for (let i = 0; i < o.count; i++) { o.getMatrixAt(i, I); one(new THREE.Matrix4().multiplyMatrices(M, I)); }
}

const cm = (v) => Math.round(v * 1000) / 1000;

export async function cutShip(id) {
  await loadShips([id]);
  const cls = SHIP_CLASSES[id];
  const built = buildShip(id);
  const g = built.group;
  g.updateMatrixWorld(true);
  // What the battle trains, and so knows the lay of. One that rides on
  // another mounting, or is not stood upright, stays where it is stowed.
  const moving = [];
  for (const [k, list] of [['main', built.turrets], ['sec', built.secMounts], ['torp', built.torpMounts], ['aa', built.aaMounts]]) {
    (list || []).forEach((node, i) => {
      if (!node || node.userData.ride || moving.some((q) => q.node === node)) return;
      const up = new THREE.Vector3(0, 1, 0).transformDirection(node.matrixWorld);
      if (up.y < 0.9999) return;
      const gun = node.userData.gunNode && node.userData.gunNode !== node ? node.userData.gunNode : null;
      moving.push({ k, i, node, gun });
    });
  }
  const cell = cellFor(cls.hull.length);
  const bins = new Map();
  for (const [o, at, gun] of solids(built, moving)) {
    const key = `${at}|${gun ? 1 : 0}`;
    if (!bins.has(key)) bins.set(key, []);
    const frame = at < 0 ? g : gun ? moving[at].gun : moving[at].node;
    // A gun cradle's frame at rest is the mounting's, laid at its stowed
    // elevation: taken off, so the barrels are cut level.
    trianglesOf(o, frame.matrixWorld.clone().invert(), bins.get(key));
  }
  const grids = [];
  const known = new Map();
  const cutOf = (key) => {
    const t = bins.get(key);
    if (!t || !t.length) return -1;
    const s = encodeGrid(fill(columns(Float64Array.from(t), cell), key === '-1|0'));
    if (!known.has(s)) { known.set(s, grids.length); grids.push(s); }
    return known.get(s);
  };
  const hull = cutOf('-1|0');
  const mounts = moving.map((m, at) => {
    const p = new THREE.Vector3().setFromMatrixPosition(m.node.matrixWorld);
    const q = m.gun ? m.gun.getWorldPosition(new THREE.Vector3()) : null;
    if (q) m.node.worldToLocal(q);
    return [m.k, m.i, cm(p.x), cm(p.y), cm(p.z), cm(m.node.rotation.y), cutOf(`${at}|0`),
      ...(m.gun ? [cutOf(`${at}|1`), cm(q.x), cm(q.y), cm(q.z), cm(-m.gun.rotation.x)] : [])];
  }).filter((m) => m[6] >= 0 || m[7] >= 0);
  // Her deck line and her half-breadth along it, stern to stem, which is where
  // a design off the Modding screen is cut (see composite.js).
  const lines = g.userData.lines;
  const N = 40;
  const deck = [], half = [];
  for (let i = 0; i <= N; i++) {
    const u = (i / N) * 2 - 1;
    deck.push(cm(lines && lines.sheer ? lines.sheer(u) : built.deckY));
    half.push(cm(lines && lines.shellAt ? lines.shellAt(u, deck[i]) : cls.hull.beam / 2));
  }
  return { hull, mounts, deck, half, grids };
}

if (!isMainThread) {
  parentPort.on('message', async (id) => {
    try { parentPort.postMessage({ id, box: await cutShip(id) }); } catch (e) { parentPort.postMessage({ id, err: e.stack }); }
  });
} else if (process.argv[1] && path.resolve(process.argv[1]) === fileURLToPath(import.meta.url)) {
  const all = Object.keys(SHIP_CLASSES).filter((id) => !SHIP_CLASSES[id].monster);
  const only = process.argv.slice(2);
  const had = only.length && existsSync(OUT) ? { ...(await import(OUT)).HITBOXES } : {};
  const todo = (only.length ? only : all).slice();
  let bad = 0;
  await Promise.all(Array.from({ length: Math.min(4, availableParallelism(), todo.length) }, () => new Promise((done) => {
    // A thread keeps every hull it has read, so it is given a dozen and let go.
    let w = null, n = 0;
    const next = () => {
      const id = todo.shift();
      if (w && (!id || n >= 12)) { w.terminate(); w = null; }
      if (!id) { done(); return; }
      if (!w) {
        n = 0;
        w = new Worker(fileURLToPath(import.meta.url), { workerData });
        w.on('message', (r) => {
          if (r.err) { bad++; console.error(`${r.id}: ${r.err}`); } else {
            had[r.id] = r.box;
            console.log(`${r.id}: ${r.box.mounts.length} mountings, ${(r.box.grids.reduce((a, s) => a + s.length, 0) / 1024).toFixed(0)} KB`);
          }
          next();
        });
        w.on('error', (e) => { bad++; console.error(e); w = null; next(); });
      }
      n++;
      w.postMessage(id);
    };
    next();
  })));
  if (bad) process.exit(1);
  const lines = all.filter((id) => had[id]).map((id) => `  ${JSON.stringify(id)}: ${JSON.stringify(had[id])},\n`);
  writeFileSync(OUT, '// Generated by build/prepare-hitboxes.mjs from the ships\' own models. Do not\n'
    + '// hand-edit: run it again after a model changes. Read by shared/hitbox.js.\n'
    + `export const HITBOXES = {\n${lines.join('')}};\n`);
  console.log(`${lines.length} ships, ${(lines.reduce((a, s) => a + s.length, 0) / 1048576).toFixed(2)} MB`);
}
