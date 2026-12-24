// node build/prune-gaps.mjs <ship>... : keeps in client/js/render/insideGaps.js only
// the cells where something of her insides really can be seen from outside.
// hide-insides.mjs marks half a metre round every sight, and nearly all of
// that is behind plating: what stood there was left off for nothing. Here every
// marked piece is looked at along 200 lines, and a cell stays if at least two
// of them (`LEAST`) get out of her.
//   DRY=1 only counts   OUT=<dir> writes each list there, for running side by side
import fs from 'node:fs';
import * as THREE from '../vendor/three.module.js';
import { rayTree } from './ray-tree.mjs';
import { buildShip, loadShips } from '../client/js/render/ships.js';
import { INSIDE_GAPS as G } from '../client/js/render/insideGaps.js';

const LINES = 200, LEAST = Number(process.env.LEAST || 2), done = {};
const way = Array.from({ length: LINES }, (_, i) => {
  const y = 1 - 2 * (i + 0.5) / LINES, r = Math.sqrt(1 - y * y), a = i * 2.39996;
  return new THREE.Vector3(r * Math.cos(a), y, r * Math.sin(a));
});
let at = null;
globalThis.__insideCut = (o, P, idx, behind, shown) => {
  if (!shown || !at) return;
  const n = idx ? idx.count : P.length / 3, [A, B, C, p] = [0, 1, 2, 3].map(() => new THREE.Vector3());
  for (let i = 0; i + 2 < n; i += 3) {
    [A, B, C].forEach((q, k) => q.fromArray(P, 3 * (idx ? idx.getX(i + k) : i + k)));
    const area = B.clone().sub(A).cross(C.clone().sub(A)).length() / 2;
    for (let j = 0, m = Math.max(3, Math.ceil(area / 0.05)); j < m; j++) {
      let u = (j * 0.754877 + 0.31) % 1, v = (j * 0.56984 + 0.17) % 1;
      if (u + v > 1) { u = 1 - u; v = 1 - v; }
      p.copy(A).multiplyScalar(1 - u - v).addScaledVector(B, u).addScaledVector(C, v);
      if (!shown(p.x, p.y, p.z) || !behind(p.x, p.y, p.z)) continue;
      const cell = [p.x, p.y, p.z].map((w) => Math.floor(w * 2)).join(','), had = at.get(cell);
      if (!had) at.set(cell, [p.clone()]); else if (had.length < 3) had.push(p.clone());
    }
  }
};
for (const id of process.argv.slice(2)) {
  if (!G[id]) continue;
  at = new Map();
  await loadShips([id]);
  const g = buildShip(id).group, outside = [];
  g.updateMatrixWorld(true);
  const walk = (o, hers) => {
    if (o.userData.inside || o.userData.held) return;
    const ms = [].concat(o.material || []);
    if (o.isMesh && !o.isInstancedMesh && o.geometry?.attributes?.position && !ms.some((m) => m.transparent || m.alphaTest > 0)) {
      const side = { side: THREE.DoubleSide };
      outside.push({ geometry: o.geometry, matrixWorld: o.matrixWorld, material: Array.isArray(o.material) ? ms.map(() => side) : side });
    }
    for (const c of o.children) walk(c);
  };
  walk(g);
  const tree = rayTree(outside), keep = [];
  for (const [cell, points] of at) {
    if (points.some((p) => {
      const w = p.clone().applyMatrix4(g.matrixWorld);
      let out = 0;
      for (const d of way) if (!tree.meets(w, d, 600) && ++out >= LEAST) return true;
      return false;
    })) keep.push(cell);
  }
  const had = G[id].split(' ').length;
  done[id] = keep.sort().join(' ');
  if (process.env.OUT) fs.writeFileSync(`${process.env.OUT}/${id}.json`, JSON.stringify(done[id]));
  console.log(`${id}: ${had} cells marked, ${at.size} with something in them, ${keep.length} really in sight`);
}
if (process.env.OUT) process.exit();
if (!process.env.DRY) {
  for (const [id, cells] of Object.entries(done)) if (cells) G[id] = cells; else delete G[id];
  const file = new URL('../client/js/render/insideGaps.js', import.meta.url), src = fs.readFileSync(file, 'utf8');
  fs.writeFileSync(file, `${src.slice(0, src.indexOf('export const'))}export const INSIDE_GAPS = {\n${Object.keys(G).sort().map((k) => `  ${k}: '${G[k]}',\n`).join('')}};\n`);
}
