// node build/seat-fittings.mjs [k/n] [ship ...] : a fitting of her hull's that hangs a hand or two off what carries it (a mast's box, an aerial, a yard) is moved
// over that gap till it touches. LO..HI (0.28..0.9 m) is the gap it takes on, SIZE (6 m) the biggest piece; under water, inside her and by a mounting nothing is moved.
// WRITE=1 does it; otherwise it only tells. Finished hulls (donotredo) are left alone.
import * as THREE from '../vendor/three.module.js';
import { buildShip, loadShips } from '../client/js/render/ships.js';
import { SHIP_CLASSES } from '../shared/ships.js';
import fs from 'node:fs'; import { readHull, writeHull, tidy } from './heal-hull.mjs';
const WRITE = !!process.env.WRITE, LO = Number(process.env.LO || 0.28), HI = Number(process.env.HI || 0.9), SIZE = Number(process.env.SIZE || 6), ALIAS = { scharnhorst: 'scharnhorst2', bismarck: 'bismarck2', tirpitz: 'bismarck2', baltimore: 'baltimore2', massachusetts: 'massachusetts2', kgv: 'kgv2', grafzeppelin: 'grafzeppelin2', yukikaze: 'yukikaze2', spee: 'scheer', maya: 'takao', salem: 'desmoines' };
const args = process.argv.slice(2), part = /^\d+\/\d+$/.test(args[0] || '') ? args.shift().split('/').map(Number) : [0, 1], CELL = Number(process.env.CELL || 0.1);
const ids = (args.length ? args : Object.keys(SHIP_CLASSES).filter((i) => !SHIP_CLASSES[i].monster)).filter((_, i) => i % part[1] === part[0]);
for (const id of ids) {
  await loadShips([id]); const g = buildShip(id).group; if (g.userData.step) g.userData.step(3); g.updateMatrixWorld(true);
  const cells = new Map(), pts = new Map(), names = [], a = new THREE.Vector3(), b = new THREE.Vector3(), c = new THREE.Vector3(), key = (x, y, z) => ((x + 4096) * 8192 + (y + 4096)) * 8192 + (z + 4096);
  g.traverse((o) => {
    if (!o.isMesh || !o.geometry?.attributes?.position || o.userData.mergeKey === 'in' || o.isInstancedMesh) return;
    for (let p = o; p; p = p.parent) if (p.userData.inside || p.visible === false) return;
    let what = o.name || o.userData.mergeKey || ''; for (let p = o; p; p = p.parent) { if (p.userData.mounting) { what = `mounting ${p.name || p.userData.mounting}`; break; } if (p.userData.screw) { what = 'screw'; break; } if (p.userData.rudder) { what = 'rudder'; break; } if (p.userData.dynamic && !what) what = `moving ${p.name}`; }
    const w = names.push(what) - 1, P = o.geometry.attributes.position, I = o.geometry.index, n = I ? I.count : P.count;
    for (let i = 0; i + 2 < n; i += 3) {
      a.fromBufferAttribute(P, I ? I.getX(i) : i).applyMatrix4(o.matrixWorld); b.fromBufferAttribute(P, I ? I.getX(i + 1) : i + 1).applyMatrix4(o.matrixWorld); c.fromBufferAttribute(P, I ? I.getX(i + 2) : i + 2).applyMatrix4(o.matrixWorld);
      const m = Math.max(1, Math.min(1200, Math.ceil(Math.max(a.distanceTo(b), b.distanceTo(c), c.distanceTo(a)) / (CELL * 0.8))));
      for (let u = 0; u <= m; u++) for (let v = 0; u + v <= m; v++) { const p = u / m, q = v / m, r = 1 - p - q, k = key(Math.floor((a.x * p + b.x * q + c.x * r) / CELL), Math.floor((a.y * p + b.y * q + c.y * r) / CELL), Math.floor((a.z * p + b.z * q + c.z * r) / CELL)); if (!cells.has(k)) { cells.set(k, w); pts.set(k, [a.x * p + b.x * q + c.x * r, a.y * p + b.y * q + c.y * r, a.z * p + b.z * q + c.z * r]); } }
    }
  });
  const seen = new Set(), runs = [], un = (k) => { const z = k % 8192, y = Math.floor(k / 8192) % 8192, x = Math.floor(k / 8192 / 8192); return [x - 4096, y - 4096, z - 4096]; };
  for (const k0 of cells.keys()) { if (seen.has(k0)) continue; seen.add(k0); const st = [k0], run = []; while (st.length) { const k = st.pop(); run.push(k); for (let x = -1; x <= 1; x++) for (let y = -1; y <= 1; y++) for (let z = -1; z <= 1; z++) { const q = k + (x * 8192 + y) * 8192 + z; if (cells.has(q) && !seen.has(q)) { seen.add(q); st.push(q); } } } runs.push(run); }
  runs.sort((p, q) => q.length - p.length); const big = new Set(runs[0]), R = Math.ceil(HI / CELL) + 1; let moved = 0, faces = 0;
  const name = ALIAS[id] || id, file = new URL(`../client/js/render/${name}Hull.data.js`, import.meta.url), src = fs.existsSync(file) && !/^(yamato|satsuma2?)$/.test(name) ? fs.readFileSync(file, 'utf8') : '', hb = /(HULL_B64 = ["'`])([A-Za-z0-9+/=]+)/.exec(src), H = hb && readHull(hb[2]);
  if (!H) { console.log(`${id}: no hull of its own kind`); continue; }
  const shift = new Map();
  for (const run of runs.slice(1)) { if (run.length < 8 || !run.every((k) => /^out/.test(names[cells.get(k)]))) continue; const V = run.map((k) => pts.get(k)), lo = [0, 1, 2].map((j) => Math.min(...V.map((v) => v[j]))), hi = [0, 1, 2].map((j) => Math.max(...V.map((v) => v[j])));
    if (lo[1] < 3 || Math.max(...hi.map((v, j) => v - lo[j])) > SIZE) continue;
    let best = null; for (const k of run.length > 600 ? run.filter((_, i) => i % 3 === 0) : run) { const [x, y, z] = un(k), v = pts.get(k); for (let dx = -R; dx <= R; dx++) for (let dy = -R; dy <= R; dy++) for (let dz = -R; dz <= R; dz++) { const q = key(x + dx, y + dy, z + dz); if (!big.has(q)) continue; const w = pts.get(q), d = Math.hypot(w[0] - v[0], w[1] - v[1], w[2] - v[2]); if (!best || d < best.d) best = { d, q, t: w.map((e, j) => e - v[j]) }; } }
    if (!best || best.d < LO || best.d > HI || /mounting|moving/.test(names[cells.get(best.q)])) continue;
    const s = (best.d + 0.02) / best.d; moved++; for (const k of run) shift.set(k, best.t.map((v) => Math.round(v * s * 100)));
    console.log(`   ${hi.map((v, j) => (v - lo[j]).toFixed(1)).join(' x ')} m at ${hi.map((v, j) => ((v + lo[j]) / 2).toFixed(1)).join(',')}: ${best.d.toFixed(2)} m, by ${best.t.map((v) => v.toFixed(2)).join(',')}`); }
  if (shift.size) for (const s of H.slices) { const go = new Map(), at = (v) => key(Math.floor(s.P[v * 3] / 100 / CELL + 1e-6), Math.floor(s.P[v * 3 + 1] / 100 / CELL + 1e-6), Math.floor(s.P[v * 3 + 2] / 100 / CELL + 1e-6)), near = (v) => { const k = at(v); if (shift.has(k)) return shift.get(k); for (let x = -1; x <= 1; x++) for (let y = -1; y <= 1; y++) for (let z = -1; z <= 1; z++) { const q = shift.get(k + (x * 8192 + y) * 8192 + z); if (q) return q; } };
    for (let i = 0; i < s.T.length; i += 3) { const w = [0, 1, 2].map((j) => near(s.T[i + j])); if (w.every(Boolean)) { faces++; for (let j = 0; j < 3; j++) go.set(s.T[i + j], w[0]); } }
    for (const [v, d] of go) for (let j = 0; j < 3; j++) s.P[v * 3 + j] += d[j]; }
  if (WRITE && faces) fs.writeFileSync(file, src.slice(0, hb.index + hb[1].length) + writeHull(H) + src.slice(hb.index + hb[0].length));
  console.log(`${id}: ${moved} fittings${WRITE ? ' seated' : ' to seat'}, ${faces} faces`);
}
