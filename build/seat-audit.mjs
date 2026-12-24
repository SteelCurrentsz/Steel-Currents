// node build/seat-audit.mjs [k/n] [ship ...] : what each mounting stands on.
// Under the middle of every mounting's foot (its faces' lowest hand's breadth)
// the drawn ship is felt straight down and up: `gap` is the clear air between
// the foot and the first thing under it, least over the foot; `sunk` how far
// under the topmost deck its foot goes. GAP=0.12 is what is told of.
import * as THREE from '../vendor/three.module.js';
import { buildShip, loadShips } from '../client/js/render/ships.js';
import { SHIP_CLASSES } from '../shared/ships.js';
const args = process.argv.slice(2), part = /^\d+\/\d+$/.test(args[0] || '') ? args.shift().split('/').map(Number) : [0, 1], GAP = Number(process.env.GAP || 0.12);
const ids = (args.length ? args : Object.keys(SHIP_CLASSES).filter((i) => !SHIP_CLASSES[i].monster)).filter((_, i) => i % part[1] === part[0]), C = 0.5;
for (const id of ids) {
  await loadShips([id]); const g = buildShip(id).group; if (g.userData.step) g.userData.step(3); g.updateMatrixWorld(true);
  const mounts = [], F = new Map(), tris = [];
  const top = (o) => { let m = null; for (let p = o; p && p !== g; p = p.parent) if (p.userData.mounting) m = p; return m; };
  g.traverse((o) => {
    if (o.userData.mounting && top(o) === o) mounts.push(o);
    if (!o.isMesh || !o.geometry?.attributes?.position || o.isInstancedMesh) return; for (let p = o; p; p = p.parent) if (p.userData.inside || p.visible === false) return;
    const P = o.geometry.attributes.position, I = o.geometry.index, n = I ? I.count : P.count, m = top(o), v = [0, 1, 2].map(() => new THREE.Vector3());
    for (let i = 0; i + 2 < n; i += 3) {
      for (let k = 0; k < 3; k++) v[k].fromBufferAttribute(P, I ? I.getX(i + k) : i + k).applyMatrix4(o.matrixWorld);
      const t = [...v[0].toArray(), ...v[1].toArray(), ...v[2].toArray()], q = tris.push([t, m]) - 1; if (m) (m.userData._t ||= []).push(q);
      const x0 = Math.min(t[0], t[3], t[6]), x1 = Math.max(t[0], t[3], t[6]), z0 = Math.min(t[2], t[5], t[8]), z1 = Math.max(t[2], t[5], t[8]);
      for (let x = Math.floor(x0 / C); x <= Math.floor(x1 / C); x++) for (let z = Math.floor(z0 / C); z <= Math.floor(z1 / C); z++) { const k = x * 4096 + z; const l = F.get(k); if (l) l.push(q); else F.set(k, [q]); }
    }
  });
  const under = (x, z, y, not) => { let b = -1e9; for (const q of F.get(Math.floor(x / C) * 4096 + Math.floor(z / C)) || []) { const [t, m] = tris[q]; if (m === not) continue; const d = (t[5] - t[8]) * (t[0] - t[6]) + (t[6] - t[3]) * (t[2] - t[8]); if (Math.abs(d) < 1e-9) continue; const a = ((t[5] - t[8]) * (x - t[6]) + (t[6] - t[3]) * (z - t[8])) / d, e = ((t[8] - t[2]) * (x - t[6]) + (t[0] - t[6]) * (z - t[8])) / d; if (a < -1e-3 || e < -1e-3 || a + e > 1.001) continue; const h = a * t[1] + e * t[4] + (1 - a - e) * t[7]; if (h <= y && h > b) b = h; } return b; };
  const out = [];
  for (const m of mounts) {
    let lo = 1e9; for (const q of m.userData._t || []) { const t = tris[q][0]; lo = Math.min(lo, t[1], t[4], t[7]); } if (lo > 1e8) continue;
    // Her main foot: the lowest slab with some spread to it, not a single hanging rod.
    let gap = 1e9, n = 0; const pts = []; for (const q of m.userData._t) { const t = tris[q][0]; for (let k = 0; k < 9; k += 3) if (t[k + 1] < lo + 0.25) pts.push([t[k], t[k + 1], t[k + 2]]); const c = [0, 1, 2].map((j) => (t[j] + t[j + 3] + t[j + 6]) / 3); if (c[1] < lo + 0.25) pts.push(c); }
    const step = Math.max(1, Math.floor(pts.length / 300)); for (let i = 0; i < pts.length; i += step) { const [x, y, z] = pts[i], h = under(x, z, y + 0.35, m); n++; gap = Math.min(gap, y - h); }
    if (gap > GAP) { const p = m.getWorldPosition(new THREE.Vector3()); out.push(`   ${m.userData.what || m.name || 'mounting'} at ${p.toArray().map((v) => v.toFixed(2)).join(',')} foot ${lo.toFixed(2)} gap ${gap > 100 ? 'over nothing' : gap.toFixed(2)}`); }
  }
  console.log(`${id}: ${mounts.length} mountings, ${out.length} clear of her${out.length ? '\n' : ''}${out.join('\n')}`);
}
