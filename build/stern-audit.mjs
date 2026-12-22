// What the stern gear fit (client/js/render/sternGear.js) left or missed:
//   node build/stern-audit.mjs [k/n] [ship ...]
// A line per fault: old blades still standing round a new screw, a screw with
// no shaft running to it (or one off its line), a rudder with nothing in it or
// with some of it left in her hull, a rudder that strikes a screw or her hull
// when it is put hard over.
import * as THREE from '../vendor/three.module.js';
import { buildShip, loadShips } from '../client/js/render/ships.js';
import { gearOf, RUDDER_MAX } from '../client/js/render/sternGear.js';
import { SHIP_CLASSES } from '../shared/ships.js';
const args = process.argv.slice(2), part = /^\d+\/\d+$/.test(args[0] || '') ? args.shift().split('/').map(Number) : [0, 1];
const f2 = (v) => v.toFixed(2);
let n = 0;
for (const id of Object.keys(SHIP_CLASSES)) {
  if (SHIP_CLASSES[id].monster || (args.length && !args.includes(id)) || n++ % part[1] !== part[0]) continue;
  await loadShips([id]);
  const g = buildShip(id).group; g.updateMatrixWorld(true);
  const gear = gearOf(id), out = [];
  if (!gear || !gear.screws.length || !gear.rudders.length) out.push(`has ${gear?.screws.length || 0} screws, ${gear?.rudders.length || 0} rudders`);
  if (!gear) { console.log(id, out.join('; ')); continue; }
  const still = [], ruds = [], v = new THREE.Vector3();
  const zf = Math.max(...gear.screws.map((s) => s.z + 3 * s.r), ...gear.rudders.map((r) => r.z1 + 3));
  g.traverse((o) => {
    if (!o.isMesh || o.name === 'cards' || o.isInstancedMesh || o.userData.mergeKey === 'in') return;
    let k = null; for (let p = o; p; p = p.parent) { if (p.userData.mounting || p.userData.inside || p.userData.screw) return; if (p.userData.rudder) k = p; }
    const P = o.geometry.attributes.position, I = o.geometry.index, N = I ? I.count : P.count;
    const W = []; for (let i = 0; i < P.count; i++) W.push(v.fromBufferAttribute(P, i).applyMatrix4(o.matrixWorld).toArray());
    for (let i = 0; i < N; i += 3) {
      const t = [0, 1, 2].map((j) => (I ? I.getX(i + j) : i + j));
      if (t[0] === t[1] || t.every((q) => W[q][2] > zf || W[q][1] > 1.5)) continue;
      const w = t.map((q) => W[q]);
      if (k) ruds.push([k, w]); else still.push(w);
    }
  });
  const mid = (w) => [0, 1, 2].map((j) => (w[0][j] + w[1][j] + w[2][j]) / 3);
  // Points spread over a face, a quarter of a metre apart at most.
  const spread = (w, d) => { const m = Math.min(14, Math.max(1, Math.ceil(Math.max(...[0, 1, 2].map((j) => Math.hypot(...[0, 1, 2].map((c) => w[j][c] - w[(j + 1) % 3][c])))) / d))), q = []; for (let a = 0; a <= m; a++) for (let b = 0; a + b <= m; b++) q.push([0, 1, 2].map((c) => (w[0][c] * a + w[1][c] * b + w[2][c] * (m - a - b)) / m)); return q; };
  gear.screws.forEach((s, i) => {
    let left = 0; const ax = [];
    for (const w of still) {
      if (!w.some((p) => Math.abs(p[2] - s.z) < 2 * s.r)) continue;
      let hit = false;
      for (const p of spread(w, s.r / 4)) { const r = Math.hypot(p[0] - s.x, p[1] - s.y), z = (p[2] - s.z) / s.r; if (r > 0.34 * s.r && r < 0.97 * s.r && Math.abs(z) < 0.17) hit = true; if (r < 0.45 * s.r && z > 0.3 && z < 1.1) ax.push([p[0] - s.x, p[1] - s.y, z]); }
      if (hit) left++;
    }
    if (left) out.push(`screw ${i} (${f2(s.x)}, ${f2(s.y)}, ${f2(s.z)}): ${left} faces in its way`);
    if (!ax.length) out.push(`screw ${i} (${f2(s.x)}, ${f2(s.y)}, ${f2(s.z)}): no shaft`);
    else { const m = [0, 1].map((j) => (Math.min(...ax.map((p) => p[j])) + Math.max(...ax.map((p) => p[j]))) / 2); if (Math.hypot(...m) > 0.13 * s.r) out.push(`screw ${i} (${f2(s.x)}, ${f2(s.y)}, ${f2(s.z)}): shaft off its line by ${m.map(f2).join(', ')}, from ${f2(Math.min(...ax.map((p) => p[2])))} r`); }
  });
  const nodes = []; g.traverse((o) => { if (o.userData.rudder) nodes.push(o); });
  nodes.forEach((k, i) => {
    const R = gear.rudders[i], own = ruds.filter((q) => q[0] === k).map((q) => q[1]);
    if (own.length < 8) { out.push(`rudder ${i}: ${own.length} faces of it found`); return; }
    const lo = [9, 9, 9e9], hi = [-9e9, -9e9, -9e9]; for (const w of own) for (const p of w) for (let j = 0; j < 3; j++) { lo[j] = Math.min(lo[j], p[j]); hi[j] = Math.max(hi[j], p[j]); }
    if (hi[2] - lo[2] < 0.7 * (R.z1 - R.z0) || hi[1] - lo[1] < 0.7 * (R.y1 - R.y0)) out.push(`rudder ${i}: only ${f2(hi[1] - lo[1])} x ${f2(hi[2] - lo[2])} m of it`);
    const inn = still.filter((w) => { const m = mid(w); return Math.abs(m[0] - R.x) < R.w / 2 + 0.05 && m[1] > R.y0 && m[1] < R.y1 - 0.1 && m[2] > R.z0 + 0.1 && m[2] < R.z1 - 0.1; }).length;
    if (inn) out.push(`rudder ${i}: ${inn} faces left in her hull`);
    // Hard over either way: her blade against the disc each screw sweeps.
    const was = [];
    for (const a of [-RUDDER_MAX, 0, RUDDER_MAX]) {
      k.rotation.y = a; k.updateMatrixWorld(true);
      k.traverse((o) => { if (!o.isMesh) return; const P = o.geometry.attributes.position, I = o.geometry.index, N = I ? I.count : P.count; for (let q = 0; q < N; q += 3) was.push([0, 1, 2].map((j) => v.fromBufferAttribute(P, I ? I.getX(q + j) : q + j).applyMatrix4(o.matrixWorld).toArray())); });
    }
    k.rotation.y = 0;
    for (const s of gear.screws) {
      let hits = 0;
      for (const w of was) if (w.some((p) => Math.abs(p[2] - s.z) < s.r) && spread(w, s.r / 6).some((p) => { const q = Math.hypot(p[0] - s.x, p[1] - s.y); return q < 1.02 * s.r && Math.abs(p[2] - s.z) < 0.2 * s.r; })) hits++;
      if (hits) out.push(`rudder ${i} strikes the screw at (${f2(s.x)}, ${f2(s.z)})`);
    }
  });
  if (out.length) console.log(`${id}: ${out.join('; ')}`);
}
