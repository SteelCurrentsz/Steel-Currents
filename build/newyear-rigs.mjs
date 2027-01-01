// Where each ship is dressed for the New Year (client/js/newyear/dressing.js):
// the line of flags from her stem over her mastheads to her stern, laid over
// the top of everything she carries, and the edge of her deck, for the lamps.
// Measured off her own model, so a ship given a new one wants this run again:
//   node build/newyear-rigs.mjs            every ship
//   node build/newyear-rigs.mjs bismarck   those named
import { spawn } from 'node:child_process';
import fs from 'node:fs';

const OUT = new URL('../client/js/newyear/rigs.js', import.meta.url);
const r1 = (v) => Math.round(v * 10) / 10;

/** The top of a set of [z, y] going aft to forward: the taut line over it. */
function over(pts) {
  const h = [];
  for (const p of pts) {
    while (h.length > 1) {
      const a = h[h.length - 2], b = h[h.length - 1];
      if ((b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0]) >= 0) h.pop(); else break;
    }
    h.push(p);
  }
  return h;
}

async function measure(ids) {
  const THREE = await import('../vendor/three.module.js');
  const { loadShips, buildShip } = await import('../client/js/render/ships.js');
  const { SHIP_CLASSES } = await import('../shared/ships.js');
  const got = {};
  for (const id of ids) {
    try {
      await loadShips([id]);
      const L = SHIP_CLASSES[id].hull.length, B = SHIP_CLASSES[id].hull.beam;
      const g = buildShip(id).group;
      g.updateMatrixWorld(true);
      const n = Math.ceil(L * 1.1), z0 = -n / 2;
      const top = Array.from({ length: n }, () => null), side = Array.from({ length: n }, () => []);
      const v = new THREE.Vector3(), m4 = new THREE.Matrix4();
      const seen = (o) => { for (let p = o; p; p = p.parent) if (!p.visible) return false; return true; };
      g.traverse((o) => {
        const a = o.isMesh && o.geometry?.attributes.position;
        if (!a || !seen(o)) return;
        const many = o.isInstancedMesh ? o.count : 1;
        for (let k = 0; k < many; k++) {
          if (o.isInstancedMesh) { o.getMatrixAt(k, m4); m4.premultiply(o.matrixWorld); } else m4.copy(o.matrixWorld);
          for (let i = 0; i < a.count; i++) {
            v.fromBufferAttribute(a, i).applyMatrix4(m4);
            const b = Math.floor(v.z - z0);
            if (b < 0 || b >= n || !(v.y > 0.5)) continue;
            if (!top[b] || v.y > top[b][1]) top[b] = [v.z, v.y, v.x];
            if (Math.abs(v.x) > B * 0.12) side[b].push(Math.abs(v.x), v.y);
          }
        }
      });
      const pts = top.filter(Boolean);
      const x = new Map(pts.map((p) => [p[0], p[2]]));
      let h = over(pts.map((p) => [p[0], p[1]]));
      // Corners that hardly bend the line are let go.
      for (let again = true; again;) {
        again = false;
        for (let i = 1; i < h.length - 1; i++) {
          const [a, b, c] = [h[i - 1], h[i], h[i + 1]];
          const at = a[1] + (c[1] - a[1]) * (b[0] - a[0]) / (c[0] - a[0]);
          if (b[1] - at < Math.max(0.35, L * 0.004)) { h.splice(i, 1); again = true; break; }
        }
      }
      const line = h.map((p) => [r1(x.get(p[0])), r1(p[1]), r1(p[0])]);
      // The deck's edge: how broad she is at each length of her, and how high there.
      const step = Math.max(2, Math.round(L / 40)), edge = [];
      for (let b = 0; b < n; b += step) {
        let w = 0;
        const all = [];
        for (let k = b; k < Math.min(n, b + step); k++) for (let q = 0; q < side[k].length; q += 2) { all.push([side[k][q], side[k][q + 1]]); }
        for (const [q] of all) w = Math.max(w, q);
        if (w < B * 0.14) continue;
        let y = 0;
        for (const [q, qy] of all) if (q > w * 0.94) y = Math.max(y, qy);
        edge.push([r1(w), y, r1(z0 + b + step / 2)]);
      }
      // A gun tub or a boom out over the side is not the edge of the deck.
      const mid = (a) => a.slice().sort((p, q) => p - q)[a.length >> 1];
      for (const c of [0, 1]) {
        const was = edge.map((e) => e[c]);
        edge.forEach((e, i) => { e[c] = r1(mid(was.slice(Math.max(0, i - 3), i + 4))); });
      }
      got[id] = { line, edge };
    } catch (e) { console.error(id, e.message); }
  }
  return got;
}

if (process.argv[2] === '--part') {
  const got = await measure(process.argv[3].split(','));
  fs.writeFileSync(process.argv[4], JSON.stringify(got));
  process.exit(0);
}
const { SHIP_CLASSES } = await import('../shared/ships.js');
const want = process.argv.length > 2 ? process.argv.slice(2) : Object.keys(SHIP_CLASSES).filter((id) => !SHIP_CLASSES[id].monster);
const all = fs.existsSync(OUT) ? { ...(await import(OUT)).RIGS } : {};
const parts = [];
for (let i = 0; i < want.length; i += 6) parts.push(want.slice(i, i + 6));
let k = 0;
await Promise.all([0, 1, 2].map(async () => {
  while (k < parts.length) {
    const i = k++, f = `/tmp/newyear-rigs-${process.pid}-${i}.json`;
    await new Promise((r) => { spawn(process.execPath, ['--max-old-space-size=4500', process.argv[1], '--part', parts[i].join(), f], { stdio: ['ignore', 'ignore', 'inherit'] }).on('close', r); });
    if (fs.existsSync(f)) { Object.assign(all, JSON.parse(fs.readFileSync(f, 'utf8'))); fs.unlinkSync(f); } else console.error('lost', parts[i].join());
  }
}));
const rows = Object.keys(all).sort().map((id) => `  ${id}: ${JSON.stringify(all[id])},`);
fs.writeFileSync(OUT, `// Made by build/newyear-rigs.mjs: each ship's dressing line, stern to stem, [x, y, z], and her deck's edge, [out, up, z].\nexport const RIGS = {\n${rows.join('\n')}\n};\n`);
console.log(rows.length, 'ships');
