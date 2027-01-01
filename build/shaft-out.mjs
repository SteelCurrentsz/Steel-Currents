// The Yamato's, the Shikishima's and the Satsuma's outer shafts carried a little
// lower and further out at their after ends, so screws of their true size (5.0 m
// on the Yamato) turn clear of her plating: node build/shaft-out.mjs [--dry]
//
// Their model drew 4 m screws with hardly room for more. Only the runs of the
// shaft itself and the two arms that carry it are moved: nothing at the bossing
// and at the arms' feet in her side, the whole way at the screw. Her plating and
// everything else is as it was checked. Run once: a file already done is left.
import fs from 'node:fs';
import { readHull, writeHull } from './heal-hull.mjs';

/** How far at the screw, on the Yamato, metres: outboard, and down. */
const OUT = 0.5, DOWN = 0.35;
const GROW = 283 / 263, MARK = '// Outer shafts carried out by build/shaft-out.mjs.\n';
const dry = process.argv.includes('--dry');
// Each file's own metres against the Yamato's: across, up, along, and how far along she was moved.
const FILES = {
  yamatoHull: [1, 1, 1, 0], yamatoSkin: [1, 1, 1, 0], satsumaHull: [GROW, GROW, GROW, 0],
  satsuma2Hull: [44 / 38.9, 11.4 / 10.4, GROW, -12.6], satsuma2Skin: [44 / 38.9, 11.4 / 10.4, GROW, -12.6],
};
const ramp = (v) => { const t = Math.max(0, Math.min(1, v)); return t; };
/** The runs that move, in the Yamato's metres: where each lies, and how much of the way a point of it goes. */
const RUNS = [
  { lo: [7.5, -8.4, -98.1], hi: [9.4, -6.6, -87.3], part: (x, y, z) => ramp((-87.6 - z) / (97.5 - 87.6)) },   // the shaft
  { lo: [7.6, -7.0, -97.1], hi: [8.7, -3.5, -95.2], part: (x, y) => ramp((-3.75 - y) / (6.83 - 3.75)) * 0.82 },   // its upright arm
  { lo: [5.2, -7.3, -97.1], hi: [8.2, -4.9, -95.2], part: (x) => ramp((x - 5.49) / (7.91 - 5.49)) * 0.82 },   // and its level one
];

/** Moves what is to be moved of `pts` ([x, y, z] by point) given its faces, and says which points went. */
function carry(pts, faces, [kx, ky, kz, dz]) {
  const id = new Map(), up = [];
  const root = (a) => { while (up[a] !== a) a = up[a] = up[up[a]]; return a; };
  const of = (p) => { const k = p.map((v) => Math.round(v * 100)).join(); if (!id.has(k)) { id.set(k, up.length); up.push(up.length); } return id.get(k); };
  const near = faces.filter((f) => f.some((v) => pts[v][1] < 1 && pts[v][2] < -60));
  const at = near.map((f) => f.map((v) => of(pts[v])));
  for (const [a, b, c] of at) { up[root(b)] = root(a); up[root(c)] = root(a); }
  const runs = new Map();
  near.forEach((f, i) => { const r = root(at[i][0]); (runs.get(r) || runs.set(r, new Set()).get(r)).add(f[0]).add(f[1]).add(f[2]); });
  const moved = new Map(), found = [];
  for (const set of runs.values()) {
    const own = [...set].map((v) => [v, Math.abs(pts[v][0]) / kx, pts[v][1] / ky, (pts[v][2] - dz) / kz]);
    const run = RUNS.findIndex((r) => own.every(([, ...p]) => p.every((q, k) => q > r.lo[k] && q < r.hi[k])));
    if (run < 0) continue;
    found.push(`${run}${pts[own[0][0]][0] > 0 ? 'p' : 's'}`);
    for (const [v, x, y, z] of own) {
      const w = RUNS[run].part(x, y, z), s = Math.sign(pts[v][0]);
      moved.set(v, [pts[v][0] + s * OUT * w * kx, pts[v][1] - DOWN * w * ky, pts[v][2]]);
    }
  }
  return { moved, found };
}

for (const [name, k] of Object.entries(FILES)) {
  const file = new URL(`../client/js/render/${name}.data.js`, import.meta.url).pathname;
  let src = fs.readFileSync(file, 'utf8');
  if (src.includes(MARK)) { console.log(name, 'is done'); continue; }
  let found;
  if (/Hull$/.test(name)) {
    const b64 = /HULL_B64 = ["'`]([A-Za-z0-9+/=]+)/.exec(src)[1], H = readHull(b64);
    const pts = [], faces = [], from = [];
    H.slices.forEach((s) => { from.push(pts.length); const n = pts.length; for (let v = 0; v < s.P.length; v += 3) pts.push([s.P[v] / 100, s.P[v + 1] / 100, s.P[v + 2] / 100]); for (let t = 0; t < s.T.length; t += 3) faces.push([s.T[t] + n, s.T[t + 1] + n, s.T[t + 2] + n]); });
    const r = carry(pts, faces, k); found = r.found;
    H.slices.forEach((s, i) => { for (let v = 0; v < s.P.length / 3; v++) { const p = r.moved.get(from[i] + v); if (p) for (let q = 0; q < 3; q++) s.P[v * 3 + q] = Math.round(p[q] * 100); } });
    src = src.replace(b64, () => writeHull(H));
    // Her own old screws go with the shaft, so they are still found and taken off (sternGear.js).
    src = src.replace(/(SCREWS = )(\[.*?\]);/, (_, a, js) => a + JSON.stringify(JSON.parse(js).map((c) => (Math.abs(c.x) > 6 * k[0] ? { ...c, x: +(c.x + Math.sign(c.x) * OUT * k[0]).toFixed(3), y: +(c.y - DOWN * k[1]).toFixed(3) } : c))) + ';');
  } else {
    const S = await import(file), hull = S.GROUPS.findIndex((g) => g.key === 'hull');
    const pts = [], faces = [], parts = [];
    S.CHUNKS.forEach((c) => {
      if (c.g !== hull) return;
      const buf = Uint8Array.from(Buffer.from(c.b64, 'base64')), q = new Uint16Array(buf.buffer, 0, c.nv * 3);
      const ix = c.nv > 65535 ? new Uint32Array(buf.buffer, c.nv * 14, c.ni) : new Uint16Array(buf.buffer, c.nv * 14, c.ni), n = pts.length;
      for (let v = 0; v < c.nv; v++) pts.push([0, 1, 2].map((a) => c.lo[a] + (q[v * 3 + a] / 65535) * (c.hi[a] - c.lo[a])));
      for (let t = 0; t < c.ni; t += 3) faces.push([ix[t] + n, ix[t + 1] + n, ix[t + 2] + n]);
      parts.push({ c, buf, q, n });
    });
    const r = carry(pts, faces, k); found = r.found;
    for (const { c, buf, q, n } of parts) {
      let hit = false;
      for (let v = 0; v < c.nv; v++) {
        const p = r.moved.get(n + v);
        if (!p) continue;
        hit = true;
        for (let a = 0; a < 3; a++) {
          const u = Math.round(((p[a] - c.lo[a]) / (c.hi[a] - c.lo[a])) * 65535);
          if (u < 0 || u > 65535) throw new Error(`${name}: a point goes out of its piece`);
          q[v * 3 + a] = u;
        }
      }
      if (hit) src = src.replace(c.b64, () => Buffer.from(buf).toString('base64'));
    }
  }
  console.log(name, 'runs carried:', found.sort().join(' '));
  if (found.sort().join() !== '0p,0s,1p,1s,2p,2s') throw new Error(`${name}: not the runs looked for`);
  if (!dry) fs.writeFileSync(file, src.replace(/^(\/\/.*\n)+/, (h) => h + MARK));
}
