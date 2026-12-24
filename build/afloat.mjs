// node build/afloat.mjs [k/n] [ship ...] : pieces of a ship that touch nothing of her.
// Everything she is drawn with is felt over a hand's breadth at a time (CELL,
// 0.25 m) and what joins her hull cell to cell is hers; the rest hangs in the
// air. FIX=1 takes the small ones (UPTO cells, 45) of her hull data off her. A line a piece: how big, how far from her, where, and what it is part of.
import * as THREE from '../vendor/three.module.js';
import { buildShip, loadShips } from '../client/js/render/ships.js';
import { SHIP_CLASSES } from '../shared/ships.js';
import fs from 'node:fs'; import { readHull, writeHull, tidy } from './heal-hull.mjs';
const FIX = !!process.env.FIX, UPTO = Number(process.env.UPTO || 45), ALIAS = { scharnhorst: 'scharnhorst2', bismarck: 'bismarck2', tirpitz: 'bismarck2', baltimore: 'baltimore2', massachusetts: 'massachusetts2', kgv: 'kgv2', grafzeppelin: 'grafzeppelin2', yukikaze: 'yukikaze2', spee: 'scheer', maya: 'takao', salem: 'desmoines' };
const args = process.argv.slice(2), part = /^\d+\/\d+$/.test(args[0] || '') ? args.shift().split('/').map(Number) : [0, 1], CELL = Number(process.env.CELL || 0.25);
const ids = (args.length ? args : Object.keys(SHIP_CLASSES).filter((i) => !SHIP_CLASSES[i].monster)).filter((_, i) => i % part[1] === part[0]);
for (const id of ids) {
  await loadShips([id]); const g = buildShip(id).group; if (g.userData.step) g.userData.step(3); g.updateMatrixWorld(true);
  const cells = new Map(), names = [], a = new THREE.Vector3(), b = new THREE.Vector3(), c = new THREE.Vector3(), key = (x, y, z) => ((x + 4096) * 8192 + (y + 4096)) * 8192 + (z + 4096);
  g.traverse((o) => {
    if (!o.isMesh || !o.geometry?.attributes?.position || o.userData.mergeKey === 'in' || o.isInstancedMesh) return;
    for (let p = o; p; p = p.parent) if (p.userData.inside || p.visible === false) return;
    let what = o.name || o.userData.mergeKey || ''; for (let p = o; p; p = p.parent) { if (p.userData.mounting) { what = `mounting ${p.name || p.userData.mounting}`; break; } if (p.userData.screw) { what = 'screw'; break; } if (p.userData.rudder) { what = 'rudder'; break; } if (p.userData.dynamic && !what) what = `moving ${p.name}`; }
    const w = names.push(what) - 1, P = o.geometry.attributes.position, I = o.geometry.index, n = I ? I.count : P.count;
    for (let i = 0; i + 2 < n; i += 3) {
      a.fromBufferAttribute(P, I ? I.getX(i) : i).applyMatrix4(o.matrixWorld); b.fromBufferAttribute(P, I ? I.getX(i + 1) : i + 1).applyMatrix4(o.matrixWorld); c.fromBufferAttribute(P, I ? I.getX(i + 2) : i + 2).applyMatrix4(o.matrixWorld);
      const m = Math.max(1, Math.min(1200, Math.ceil(Math.max(a.distanceTo(b), b.distanceTo(c), c.distanceTo(a)) / (CELL * 0.8))));
      for (let u = 0; u <= m; u++) for (let v = 0; u + v <= m; v++) { const p = u / m, q = v / m, r = 1 - p - q, k = key(Math.floor((a.x * p + b.x * q + c.x * r) / CELL), Math.floor((a.y * p + b.y * q + c.y * r) / CELL), Math.floor((a.z * p + b.z * q + c.z * r) / CELL)); if (!cells.has(k)) cells.set(k, w); }
    }
  });
  const seen = new Set(), runs = [], un = (k) => { const z = k % 8192, y = Math.floor(k / 8192) % 8192, x = Math.floor(k / 8192 / 8192); return [x - 4096, y - 4096, z - 4096]; };
  for (const k0 of cells.keys()) { if (seen.has(k0)) continue; seen.add(k0); const st = [k0], run = []; while (st.length) { const k = st.pop(); run.push(k); for (let x = -1; x <= 1; x++) for (let y = -1; y <= 1; y++) for (let z = -1; z <= 1; z++) { const q = k + (x * 8192 + y) * 8192 + z; if (cells.has(q) && !seen.has(q)) { seen.add(q); st.push(q); } } } runs.push(run); }
  runs.sort((p, q) => q.length - p.length); const out = [];
  for (const run of runs.slice(1)) {
    const lo = [1e9, 1e9, 1e9], hi = [-1e9, -1e9, -1e9], of = new Map(), mine = new Set(run); for (const k of run) { un(k).forEach((v, j) => { lo[j] = Math.min(lo[j], v); hi[j] = Math.max(hi[j], v); }); const w = names[cells.get(k)]; of.set(w, (of.get(w) || 0) + 1); }
    let gap = 9; for (let r = 2; r < 12 && gap === 9; r++) for (const k of run.length > 400 ? run.filter((_, i) => i % 7 === 0) : run) { const [x, y, z] = un(k); let hit = false; for (let dx = -r; dx <= r && !hit; dx++) for (let dy = -r; dy <= r && !hit; dy++) for (let dz = -r; dz <= r; dz++) { if (Math.max(Math.abs(dx), Math.abs(dy), Math.abs(dz)) !== r) continue; const q = key(x + dx, y + dy, z + dz); if (cells.has(q) && !mine.has(q)) { hit = true; break; } } if (hit) { gap = r * CELL; break; } }
    run.near = gap < 0.75 && run.length > 6; // (a hand off what carries it, it looks held)
    out.push(`   ${run.length} cells, ${lo.map((v, j) => ((hi[j] - v + 1) * CELL).toFixed(1)).join(' x ')} m at ${lo.map((v, j) => ((hi[j] + v + 1) / 2 * CELL).toFixed(1)).join(',')} gap ${gap} m: ${[...of].sort((p, q) => q[1] - p[1]).slice(0, 2).map((e) => e[0]).join(' + ')}`);
  }
  if (FIX) {
    const name = ALIAS[id] || id, file = new URL(`../client/js/render/${name}Hull.data.js`, import.meta.url), src = fs.existsSync(file) && !/^(yamato|satsuma2?)$/.test(name) ? fs.readFileSync(file, 'utf8') : '', m = /(HULL_B64 = ["'`])([A-Za-z0-9+/=]+)/.exec(src), H = m && readHull(m[2]);
    const loose = new Set(); for (const run of runs.slice(1)) if (run.length <= UPTO && run.every((k) => /^out/.test(names[cells.get(k)])) && !run.near) for (const k of run) loose.add(k);
    let n = 0; if (H && loose.size) { for (const s of H.slices) { const T = [], at = (v) => key(Math.floor(s.P[v * 3] / 100 / CELL), Math.floor(s.P[v * 3 + 1] / 100 / CELL), Math.floor(s.P[v * 3 + 2] / 100 / CELL)); for (let i = 0; i < s.T.length; i += 3) { if ([0, 1, 2].every((j) => loose.has(at(s.T[i + j])))) n++; else T.push(s.T[i], s.T[i + 1], s.T[i + 2]); } s.T = T; }
      if (n) { H.slices = tidy(H.slices.filter((s) => s.T.length)); fs.writeFileSync(file, src.slice(0, m.index + m[1].length) + writeHull(H) + src.slice(m.index + m[0].length)); } }
    console.log(`${id}: ${n} faces of small loose pieces off`);
  }
  console.log(`${id}: ${out.length}${out.length ? '\n' : ''}${out.slice(0, 40).join('\n')}`);
}
