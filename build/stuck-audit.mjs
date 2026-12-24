// node build/stuck-audit.mjs [k/n] [ship ...] : what of a gun stays behind when it trains.
// Faces of her hull standing on a mounting's own axis, over its foot: a gunhouse
// the cut missed, a rangefinder or a ventilator on its roof. A line a mounting
// with more than AREA (0.4 m2) of them within REACH (0.75) of its own radius.
import * as THREE from '../vendor/three.module.js';
import { buildShip, loadShips } from '../client/js/render/ships.js';
import { SHIP_CLASSES } from '../shared/ships.js';
const args = process.argv.slice(2), part = /^\d+\/\d+$/.test(args[0] || '') ? args.shift().split('/').map(Number) : [0, 1], AREA = Number(process.env.AREA || 0.4), REACH = Number(process.env.REACH || 0.75);
const ids = (args.length ? args : Object.keys(SHIP_CLASSES).filter((i) => !SHIP_CLASSES[i].monster)).filter((_, i) => i % part[1] === part[0]);
for (const id of ids) {
  await loadShips([id]); const g = buildShip(id).group; if (g.userData.step) g.userData.step(3); g.updateMatrixWorld(true);
  const v = [0, 1, 2].map(() => new THREE.Vector3()), top = (o) => { let m = null; for (let p = o; p && p !== g; p = p.parent) if (p.userData.mounting) m = p; return m; }, M = new Map(), hull = [];
  g.traverse((o) => {
    if (o.userData.mounting && top(o) === o) M.set(o, { p: o.getWorldPosition(new THREE.Vector3()), pts: [], left: 0, lo: [1e9, 1e9, 1e9], hi: [-1e9, -1e9, -1e9] });
    if (!o.isMesh || !o.geometry?.attributes?.position || o.isInstancedMesh || o.name === 'cards') return; for (let p = o; p; p = p.parent) if (p.userData.inside || p.visible === false) return;
    const P = o.geometry.attributes.position, I = o.geometry.index, n = I ? I.count : P.count, m = top(o), into = m ? M.get(m)?.pts : hull; if (!into) return;
    for (let i = 0; i + 2 < n; i += 3) { for (let k = 0; k < 3; k++) v[k].fromBufferAttribute(P, I ? I.getX(i + k) : i + k).applyMatrix4(o.matrixWorld); const a = v[0].distanceTo(v[1]), b = v[1].distanceTo(v[2]), c = v[2].distanceTo(v[0]), s = (a + b + c) / 2; into.push([v[0].toArray(), v[1].toArray(), v[2].toArray(), Math.sqrt(Math.max(0, s * (s - a) * (s - b) * (s - c)))]); }
  });
  const list = [...M.values()].filter((m) => m.pts.length); for (const m of list) { let y0 = 1e9, y1 = -1e9; const rs = []; for (const t of m.pts) for (let k = 0; k < 3; k++) { y0 = Math.min(y0, t[k][1]); y1 = Math.max(y1, t[k][1]); } let A = 0; for (const t of m.pts) { rs.push([Math.max(...[0, 1, 2].map((k) => Math.hypot(t[k][0] - m.p.x, t[k][2] - m.p.z))), t[3]]); A += t[3]; } rs.sort((a, b) => a[0] - b[0]); let s = 0; m.r = rs[rs.length - 1][0]; for (const [r, a] of rs) { s += a; if (s > A * 0.6) { m.r = r; break; } } m.y0 = y0; m.y1 = y1; }
  for (const t of hull) for (const m of list) { const c = [0, 1, 2].map((k) => (t[0][k] + t[1][k] + t[2][k]) / 3); if (c[1] < Math.max(m.y0 + 0.45 * (m.y1 - m.y0), m.y0 + 0.5) || c[1] > m.y1 + 1.5) continue; if (Math.max(...[0, 1, 2].map((k) => Math.hypot(t[k][0] - m.p.x, t[k][2] - m.p.z))) > m.r * REACH) continue; m.left += t[3]; for (let k = 0; k < 9; k++) { const q = t[Math.floor(k / 3)][k % 3]; m.lo[k % 3] = Math.min(m.lo[k % 3], q); m.hi[k % 3] = Math.max(m.hi[k % 3], q); } }
  const bad = list.filter((m) => m.left > AREA); console.log(`${id}: ${bad.length} of ${list.length}${bad.map((m) => `\n   at ${m.p.toArray().map((q) => q.toFixed(1)).join()} r ${m.r.toFixed(1)} y ${m.y0.toFixed(1)}..${m.y1.toFixed(1)}: ${m.left.toFixed(1)} m2 of her stays, ${m.lo.map((q, k) => `${q.toFixed(1)}..${m.hi[k].toFixed(1)}`).join(' ')}`).join('')}`);
}
