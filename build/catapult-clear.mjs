// What has to go from each ship so her catapult is clear, and the boxes it is
// cut away by. A model's girder, the scout it was drawn with, a crane's jib
// lying across the track, a locker under a wing: each goes whole, piece by
// piece (a run of plating joined corner to corner), with whatever would be
// left hanging in the air once it has gone.
//
//   node build/catapult-clear.mjs iowa kgv        work them out again
//   LIST=x0,x1,y0,y1,z0,z1 node build/catapult-clear.mjs iowa
//                                                 the model's pieces in a box
//   then  node build/catapult-clear.mjs --join <dir>   with OUT=<dir> above, to
//                                                 work ships apart and join them
//
// What goes is in CLEAR below: what the audit (catapult-audit.mjs) finds her
// scout, car or girder touch, if it is a small thing, and whatever is named.
// It is written as boxes of her frame (client/js/render/seaplaneCuts.js):
// only a triangle all of whose corners lie in them is cut (cutModel), and
// they are drawn here so that no triangle of anything else does.

import { writeFileSync, readFileSync, readdirSync, mkdirSync } from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import * as THREE from '../vendor/three.module.js';
import { auditCatapults, triangles, pieces } from './catapult-audit.mjs';
import { buildShip, loadShips } from '../client/js/render/ships.js';
import { SEAPLANE_FITS } from '../client/js/render/seaplaneFits.js';
import { SEAPLANE_CUTS } from '../client/js/render/seaplaneCuts.js';
import { SHIP_CLASSES } from '../shared/ships.js';
import { CLEAR } from './catapult-clear-config.mjs';

const OUT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../client/js/render/seaplaneCuts.js');

const HEAD = `// What is cut away from each ship's model so her catapult is clear: the old
// girder and the scout drawn with it, and whatever lay in the way of hers.
// Boxes [x0, x1, y0, y1, z0, z1] of her own frame, read by cutModel
// (seaplaneFit.js). Written by build/catapult-clear.mjs: don't edit by hand.

export const SEAPLANE_CUTS = {
`;

function write(all) {
  const rows = Object.keys(all).sort().filter((k) => all[k].length)
    .map((k) => `  ${k}: ${JSON.stringify(all[k])},`);
  writeFileSync(OUT, `${HEAD}${rows.join('\n')}\n};\n`);
}

const within = (b, q, slack = 0) => q[0] >= b[0] - slack && q[1] <= b[1] + slack && q[2] >= b[2] - slack
  && q[3] <= b[3] + slack && q[4] >= b[4] - slack && q[5] <= b[5] + slack;

/** Her model's fixed pieces near her catapult: `{ tris, id, box, n }`. */
function piecesOf(g, roof = null, part = []) {
  g.updateMatrixWorld(true);
  const inv = new THREE.Matrix4().copy(g.matrixWorld).invert();
  const own = new Set((g.userData.deck?.cats || []).map((c) => c.group));
  const { tris, from } = triangles(g, inv, (o) => own.has(o) || (o.userData?.dynamic && o !== roof && !(roof && roof.getObjectById(o.id))));
  // A railing's wire runs half her length: only its lengths in a box of `part`
  // are taken for a piece of their own.
  const joined = pieces(tris);
  const cutOff = tris.map((q) => part.findIndex((b) => [0, 3, 6].every((k) => q[k] >= b[0] && q[k] <= b[1]
    && q[k + 1] >= b[2] && q[k + 1] <= b[3] && q[k + 2] >= b[4] && q[k + 2] <= b[5])));
  const run = (t) => (cutOff[t] < 0 ? joined(t) : `part ${cutOff[t]} of ${joined(t)}`);
  const all = new Map();
  tris.forEach((q, t) => {
    const id = run(t);
    let p = all.get(id);
    if (!p) all.set(id, p = { id, box: [Infinity, -Infinity, Infinity, -Infinity, Infinity, -Infinity], tris: [], name: from[t].name || '' });
    p.tris.push(t);
    for (let k = 0; k < 9; k++) {
      const a = k % 3;
      if (q[k] < p.box[a * 2]) p.box[a * 2] = q[k];
      if (q[k] > p.box[a * 2 + 1]) p.box[a * 2 + 1] = q[k];
    }
  });
  return { tris, all };
}

const fmt = (b) => `x ${b[0].toFixed(2)}..${b[1].toFixed(2)}  y ${b[2].toFixed(2)}..${b[3].toFixed(2)}  z ${b[4].toFixed(2)}..${b[5].toFixed(2)}`;
const size = (p) => Math.hypot(p.box[1] - p.box[0], p.box[3] - p.box[2], p.box[5] - p.box[4]);

/**
 * Which pieces near `region` stand joined, a hand apart, to her: the rest hang
 * in the air. A piece that reaches out of the region is taken to be held.
 */
function held(tris, all, gone, touch, region) {
  const cell = touch;
  const [x0, x1, y0, y1, z0, z1] = region.map((v, i) => v + (i % 2 ? 2.5 : -2.5));
  const nx = Math.ceil((x1 - x0) / cell) + 3, ny = Math.ceil((y1 - y0) / cell) + 3;
  const at = new Map();
  const near = new Map();
  const ok = new Set();
  const todo = [];
  for (const p of all.values()) {
    if (gone.has(p.id)) continue;
    const b = p.box;
    if (b[1] < x0 || b[0] > x1 || b[3] < y0 || b[2] > y1 || b[5] < z0 || b[4] > z1) { ok.add(p.id); continue; }
    if (b[0] < x0 || b[1] > x1 || b[2] < y0 || b[3] > y1 || b[4] < z0 || b[5] > z1) { ok.add(p.id); todo.push(p.id); }
    const seen = new Set();
    for (const t of p.tris) {
      const q = tris[t];
      if (Math.max(q[0], q[3], q[6]) < x0 || Math.min(q[0], q[3], q[6]) > x1 || Math.max(q[1], q[4], q[7]) < y0 || Math.min(q[1], q[4], q[7]) > y1
        || Math.max(q[2], q[5], q[8]) < z0 || Math.min(q[2], q[5], q[8]) > z1) continue;
      const e = Math.max(Math.hypot(q[3] - q[0], q[4] - q[1], q[5] - q[2]), Math.hypot(q[6] - q[0], q[7] - q[1], q[8] - q[2]),
        Math.hypot(q[6] - q[3], q[7] - q[4], q[8] - q[5]));
      const n = Math.min(240, Math.ceil(e / cell));
      for (let a = 0; a <= n; a++) {
        for (let c = 0; a + c <= n; c++) {
          const u = n ? a / n : 0, w = n ? c / n : 0, r = 1 - u - w;
          const x = q[0] * r + q[3] * u + q[6] * w, y = q[1] * r + q[4] * u + q[7] * w, z = q[2] * r + q[5] * u + q[8] * w;
          if (x < x0 || x > x1 || y < y0 || y > y1 || z < z0 || z > z1) continue;
          seen.add((Math.floor((z - z0) / cell) + 1) * nx * ny + (Math.floor((y - y0) / cell) + 1) * nx + Math.floor((x - x0) / cell) + 1);
        }
      }
    }
    for (const k of seen) { const l = at.get(k); if (l) l.push(p.id); else at.set(k, [p.id]); }
    near.set(p.id, seen);
  }
  while (todo.length) {
    for (const k of near.get(todo.pop())) {
      for (let a = -1; a <= 1; a++) {
        for (let b = -nx; b <= nx; b += nx) {
          for (let c = -nx * ny; c <= nx * ny; c += nx * ny) {
            const l = at.get(k + a + b + c);
            if (l) for (const id of l) if (!ok.has(id)) { ok.add(id); todo.push(id); }
          }
        }
      }
    }
  }
  return ok;
}

/** Boxes round every corner of the pieces `gone`, with no triangle of any other piece wholly in them. */
function boxesFor(tris, all, gone, region) {
  const mine = [];
  for (const id of gone) for (const t of all.get(id).tris) for (let k = 0; k < 9; k += 3) mine.push([tris[t][k], tris[t][k + 1], tris[t][k + 2]]);
  const others = [];
  for (const p of all.values()) if (!gone.has(p.id)) for (const t of p.tris) {
    const q = tris[t];
    if (Math.max(q[0], q[3], q[6]) < region[0] || Math.min(q[0], q[3], q[6]) > region[1]
      || Math.max(q[2], q[5], q[8]) < region[4] || Math.min(q[2], q[5], q[8]) > region[5]) continue;
    others.push(q);
  }
  const r2 = (v) => +v.toFixed(3);
  const wrap = (pts, pad = 0.004) => {
    const b = [Infinity, -Infinity, Infinity, -Infinity, Infinity, -Infinity];
    for (const p of pts) for (let a = 0; a < 3; a++) { b[a * 2] = Math.min(b[a * 2], p[a]); b[a * 2 + 1] = Math.max(b[a * 2 + 1], p[a]); }
    return b.map((v, i) => r2(v + (i % 2 ? pad : -pad)));
  };
  const has = (b, x, y, z) => x >= b[0] && x <= b[1] && y >= b[2] && y <= b[3] && z >= b[4] && z <= b[5];
  // A box is no good if a corner of anything else that could be cut lies in it...
  const foreign = (b, set) => set.filter((q) => has(b, q[0], q[1], q[2]) || has(b, q[3], q[4], q[5]) || has(b, q[6], q[7], q[8]));
  const out = [];
  const seen = new Set();
  const uniq = mine.filter((p) => { const k = p.map((v) => Math.round(v * 500)).join(); if (seen.has(k)) return false; seen.add(k); return true; });
  const split = (pts, set, depth) => {
    const b = wrap(pts);
    const f = foreign(b, set);
    // ...but a triangle only goes with all three of its corners.
    const bad = f.filter((q) => has(b, q[0], q[1], q[2]) && has(b, q[3], q[4], q[5]) && has(b, q[6], q[7], q[8]));
    if (!bad.length || pts.length < 2 || depth > 40) { out.push({ b, pts }); return; }
    // Halved where it leaves the least of others' in the two.
    let best = null;
    for (let a = 0; a < 3; a++) {
      const s = [...pts].sort((p, q) => p[a] - q[a]);
      if (s[s.length - 1][a] - s[0][a] < 0.01) continue;
      for (const f0 of [0.15, 0.3, 0.5, 0.7, 0.85]) {
        let m = Math.max(1, Math.min(s.length - 1, Math.floor(s.length * f0)));
        while (m < s.length - 1 && s[m][a] - s[m - 1][a] < 0.002) m++;
        const A = s.slice(0, m), B = s.slice(m);
        if (!B.length) continue;
        const ba = wrap(A), bb = wrap(B);
        const count = (bx) => bad.reduce((n, q) => n + (has(bx, q[0], q[1], q[2]) && has(bx, q[3], q[4], q[5]) && has(bx, q[6], q[7], q[8]) ? 1 : 0), 0);
        const c = count(ba) + count(bb);
        if (!best || c < best.c) best = { c, A, B };
      }
    }
    if (!best) { out.push({ b, pts }); return; }
    split(best.A, f, depth + 1);
    split(best.B, f, depth + 1);
  };
  split(uniq, others, 0);
  // What the boxes between them would take that is not to go: the box one of
  // its corners lies in is parted either side of that corner.
  const inn = (x, y, z) => out.some((o) => has(o.b, x, y, z));
  const close = others.filter((q) => inn(q[0], q[1], q[2]) && inn(q[3], q[4], q[5]) && inn(q[6], q[7], q[8]));
  let wrong = 0;
  for (let round = 0; round < 60; round++) {
    wrong = 0;
    for (const q of close) {
      if (![0, 3, 6].every((k) => inn(q[k], q[k + 1], q[k + 2]))) continue;
      // The corner furthest from anything that goes.
      let best = null;
      for (const k of [0, 3, 6]) {
        let d = Infinity;
        for (const o of out) if (has(o.b, q[k], q[k + 1], q[k + 2])) for (const p of o.pts) d = Math.min(d, Math.max(Math.abs(p[0] - q[k]), Math.abs(p[1] - q[k + 1]), Math.abs(p[2] - q[k + 2])));
        if (!best || d > best.d) best = { d, k };
      }
      if (best.d < 0.0045) { wrong++; continue; }
      const c = [q[best.k], q[best.k + 1], q[best.k + 2]];
      for (let i = out.length - 1; i >= 0; i--) {
        const todo = [out[i]];
        if (!has(out[i].b, ...c)) continue;
        out.splice(i, 1);
        while (todo.length) {
          const o = todo.pop();
          if (!has(o.b, ...c)) { out.push(o); continue; }
          let cut = null;
          for (let a = 0; a < 3; a++) {
            const A = o.pts.filter((p) => p[a] < c[a]), B = o.pts.filter((p) => p[a] >= c[a]);
            const free = (P) => (P.length && !has(wrap(P), ...c) ? P.length : 0);
            const score = free(A) + free(B);
            if ((A.length && B.length || score) && (!cut || score > cut.score)) cut = { score, A, B };
          }
          if (!cut || !cut.score) { out.push({ b: wrap(o.pts, 0.0005), pts: o.pts }); continue; }
          for (const P of [cut.A, cut.B]) if (P.length) {
            todo.push({ b: wrap(P), pts: P });
          }
        }
      }
      wrong++;
    }
    if (!wrong) break;
  }
  const bx = out.map((o) => o.b);
  return { boxes: bx, wrong };
}

async function clear(id) {
  delete SEAPLANE_CUTS[id];
  await loadShips([id]);
  const cls = SHIP_CLASSES[id];
  if (!cls.planes) cls.planes = { ...SHIP_CLASSES.bismarck.planes };
  const c = CLEAR[id] || {};
  const built = buildShip(id);
  const g = built.group;
  const on = SEAPLANE_FITS[id]?.on;
  const roof = on == null ? null : built.turrets[on];
  const { tris, all } = piecesOf(g, roof, c.part);
  if (process.env.LIST) {
    const b = process.env.LIST.split(',').map(Number);
    const min = +(process.env.MIN || 0);
    const inside = [...all.values()].filter((p) => (process.env.TOUCH ? p.tris.some((t) => [0, 3, 6].some((k) => tris[t][k] > b[0] && tris[t][k] < b[1] && tris[t][k + 1] > b[2] && tris[t][k + 1] < b[3] && tris[t][k + 2] > b[4] && tris[t][k + 2] < b[5])) : within(b, p.box)));
    const u = [0, 1, 2, 3, 4, 5].map((k) => Math[k % 2 ? 'max' : 'min'](...inside.map((p) => p.box[k])));
    console.log(`${id}: ${inside.length} pieces, ${inside.reduce((n, p) => n + p.tris.length, 0)} faces, in all ${fmt(u)}`);
    for (const p of inside.sort((p, q) => size(q) - size(p)).filter((p) => size(p) >= min).slice(0, +(process.env.MOST || 30))) console.log(`   ${String(p.tris.length).padStart(5)}  ${fmt(p.box)} ${p.name}`);
    return;
  }
  const gone = new Set();
  // Whatever is named: every piece wholly in a box of `take`, less `keep`.
  const spared = (p) => (c.keep || []).some((b) => within(b, p.box));
  for (const p of all.values()) if (!spared(p) && [...(c.take || []), ...(c.part || [])].some((b) => within(b, p.box))) gone.add(p.id);
  // And whatever small thing is met on the way.
  const most = c.most ?? 6;
  const left = [];
  if (g.userData.deck?.cats && c.auto !== false) {
    const byTri = new Map();
    const { hits } = auditCatapults(g, { wantPieces: false });
    // (The audit's triangles are its own list: match them by the piece's corners.)
    const where = new Map();
    tris.forEach((q, t) => where.set(q.map((v) => Math.round(v * 1000)).join(), t));
    const idOf = new Map();
    for (const p of all.values()) for (const t of p.tris) idOf.set(t, p.id);
    for (const h of hits) {
      if (!h.quads) continue;
      for (const q of h.quads) {
        const t = where.get(q.map((v) => Math.round(v * 1000)).join());
        if (t === undefined) { byTri.set(h.name || 'moves', h); continue; }
        const p = all.get(idOf.get(t));
        if (size(p) <= most && !spared(p)) gone.add(p.id); else left.push(p.id);
      }
    }
  }
  for (const i of new Set(left)) if (!gone.has(i)) console.log(`   stays though met: ${fmt(all.get(i).box)} (${all.get(i).tris.length})`);
  const cuts = SEAPLANE_FITS[id]?.cut || [];
  const around = () => [0, 1, 2, 3, 4, 5].map((k) => Math[k % 2 ? 'max' : 'min'](...[...gone].map((i) => all.get(i).box[k]), ...cuts.map((b) => b[k])));
  if (!gone.size && !cuts.length) { console.log(`${id}: nothing to clear`); return []; }
  // What only hung on that goes with it.
  const touch = 0.12;
  const first = around();
  const was = held(tris, all, new Set(), touch, first);
  const now = held(tris, all, gone, touch, first);
  for (const p of all.values()) if (!gone.has(p.id) && was.has(p.id) && !now.has(p.id) && !spared(p)) { gone.add(p.id); p.hung = true; }
  // And what the cuts left in the air beside them: bits of the old scout and
  // her car, a rail with nothing under it.
  for (const p of all.values()) {
    if (gone.has(p.id) || now.has(p.id) || spared(p) || size(p) > most) continue;
    if (![...cuts, ...(c.take || [])].some((b) => within(b, p.box, 1))) continue;
    gone.add(p.id); p.hung = p.loose = true;
  }
  const loose = [...gone].map((i) => all.get(i)).filter((p) => p.loose);
  if (loose.length) {
    console.log(`   ${loose.length} left hanging go too`);
    if (process.env.LOOSE) for (const p of loose.sort((p, q) => size(q) - size(p)).slice(0, 12)) console.log(`   loose ${String(p.tris.length).padStart(5)}  ${fmt(p.box)}`);
  }
  if (!gone.size) { console.log(`${id}: nothing to clear`); return []; }
  const region = [0, 1, 2, 3, 4, 5].map((k) => Math[k % 2 ? 'max' : 'min'](...[...gone].map((i) => all.get(i).box[k])));
  const { boxes, wrong } = boxesFor(tris, all, gone, region);
  console.log(`${id}: ${gone.size} pieces go (${[...gone].reduce((n, i) => n + all.get(i).tris.length, 0)} faces) in ${boxes.length} boxes${wrong ? `, WRONG ${wrong}` : ''}`);
  if (process.env.SHOW) for (const p of [...gone].map((i) => all.get(i)).sort((p, q) => size(q) - size(p)).slice(0, 25)) console.log(`   goes ${p.hung ? '(hung) ' : ''}${String(p.tris.length).padStart(5)}  ${fmt(p.box)}`);
  return boxes;
}

const args = process.argv.slice(2);
if (args[0] === '--join') {
  const all = { ...SEAPLANE_CUTS };
  for (const f of readdirSync(args[1]).filter((n) => n.endsWith('.json'))) all[f.slice(0, -5)] = JSON.parse(readFileSync(path.join(args[1], f)));
  write(all);
} else {
  const all = { ...SEAPLANE_CUTS };
  for (const id of args) {
    const b = await clear(id);
    if (!b) continue;
    if (process.env.OUT) { mkdirSync(process.env.OUT, { recursive: true }); writeFileSync(path.join(process.env.OUT, `${id}.json`), JSON.stringify(b)); } else all[id] = b;
  }
  if (!process.env.LIST && !process.env.OUT) write(all);
}
