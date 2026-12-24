// node build/lost-bars.mjs <dir of old hull data> [nameHull ...] : slim round lengths (barrels, posts, davits) an older build of her had, on her hull or a mounting, that are nowhere on her now.
// JSONL=file appends each with its faces, for mend-hull or a hand mend. L=0.8 the least length, R=9 how near a mounting.
import fs from 'node:fs'; import { decode } from './elevate-whole.mjs'; import { readHull } from './heal-hull.mjs'; import { axis } from './bores.mjs';
const D = new URL('../client/js/render/', import.meta.url).pathname, OLD = process.argv[2], names = process.argv.slice(3), L = +(process.env.L || 0.8), R = +(process.env.R || 9);
function world(dir, name) { const src = fs.readFileSync(`${dir}/${name}.data.js`, 'utf8'), J = (q) => { const m = new RegExp(`export const ${q} = (.*?);\\n`, 's').exec(src); return m ? JSON.parse(m[1]) : {}; };
  const G = J('GUNS'), M = J('MOUNTS'), F = [], H = readHull(/HULL_B64 = ["'`]([A-Za-z0-9+/=]*)/.exec(src)?.[1]);
  for (const s of H.slices) for (let t = 0; t < s.T.length; t += 3) F.push({ c: s.C?.slice?.(s.T[t] * 3, s.T[t] * 3 + 3), f: [0, 1, 2].map((q) => { const v = s.T[t + q] * 3; return [s.P[v] / 100, s.P[v + 1] / 100, s.P[v + 2] / 100]; }) });
  const seats = []; for (const k of Object.keys(M)) M[k].forEach((s, i) => { seats.push({ k, i, s }); const g = G[k]; if (!g) return; const p = g.each?.[i] || g, T = p.trunnion || [0, 0, 0], a = Math.cos(p.pitch || 0), b = Math.sin(p.pitch || 0), w = (s.rest || 0) + (p.yaw || 0), c = Math.cos(w), d = Math.sin(w);
    for (const h of ['house', 'guns']) if (p[h]) { const m = decode(p[h]); for (let t = 0; t < m.T.length; t += 3) F.push({ gun: 1, f: [0, 1, 2].map((q) => { const v = m.T[t + q] * 3; let x = m.P[v], y = m.P[v + 1], z = m.P[v + 2];
      if (h === 'guns') { x += T[0]; const y2 = y * a + z * b + T[1], z2 = -y * b + z * a + T[2]; y = y2; z = z2; } return [s.x + x * c + z * d, s.y + y, s.z - x * d + z * c]; }) }); } });
  return { F, seats }; }
const mid = (f) => [0, 1, 2].map((c) => (f[0][c] + f[1][c] + f[2][c]) / 3);
for (const name of names.length ? names : fs.readdirSync(OLD).filter((f) => f.endsWith('Hull.data.js') && fs.existsSync(D + f)).map((f) => f.replace('.data.js', ''))) try {
  const o = world(OLD, name), n = world(D, name), cell = new Set(), k = (p, e = [0, 0, 0]) => p.map((x, i) => Math.floor(x / 0.12) + e[i]).join();
  // Where there is steel now, sampled along every face.
  for (const { f } of n.F) { const l = Math.max(...[0, 1, 2].map((i) => Math.hypot(...[0, 1, 2].map((c) => f[i][c] - f[(i + 1) % 3][c])))), m = Math.min(60, Math.ceil(l / 0.1)); for (let i = 0; i <= m; i++) for (const [p, q, r] of [[0, 1, 2], [1, 2, 0], [2, 0, 1]]) { const t = i / m; cell.add(k([0, 1, 2].map((c) => f[p][c] + (f[q][c] - f[p][c]) * t))); cell.add(k([0, 1, 2].map((c) => (f[p][c] + f[q][c]) / 2 * (1 - t) + f[r][c] * t))); } }
  const near = (p) => { for (let x = -1; x < 2; x++) for (let y = -1; y < 2; y++) for (let z = -1; z < 2; z++) if (cell.has(k(p, [x, y, z]))) return true; return false; };
  const U = [], at = new Map(), fd = (i) => { while (U[i] !== i) i = U[i] = U[U[i]]; return i; }; for (const q of o.F) { const w = q.f.map((v) => { const s = v.map((x) => Math.round(x * 100)).join(); let i = at.get(s); if (i === undefined) { at.set(s, i = U.length); U.push(i); } return i; }); q.w = w[0]; U[fd(w[0])] = fd(w[1]); U[fd(w[1])] = fd(w[2]); }
  const runs = new Map(); for (const q of o.F) { const r = fd(q.w); if (!runs.has(r)) runs.set(r, []); runs.get(r).push(q); }
  for (const r of runs.values()) { if (r.length < 8 || r.length > 900) continue; const x = axis(r); if (!x || x.L < L || x.r > 0.45 || x.r < 0.03 || x.L < 5 * x.r) continue;
    const ds = [0.1, 0.3, 0.5, 0.7, 0.9].map((t) => near([0, 1, 2].map((c) => x.near[c] + (x.far[c] - x.near[c]) * t)) || r.some((q) => { const m = mid(q.f); return Math.abs([0, 1, 2].reduce((v, c) => v + (m[c] - x.near[c]) * x.u[c], 0) - t * x.L) < 0.4 && near(m); })), gone = ds.filter((v) => !v).length; if (gone < 2) continue;
    let b = null; for (const s of o.seats) { const d = Math.min(...[x.near, x.far].map((p) => Math.hypot(p[0] - s.s.x, p[2] - s.s.z))); if (d < R && (!b || d < b.d)) b = { d, ...s }; } if (!b) continue;
    console.log(`${name} by ${b.k}#${b.i} (${b.d.toFixed(1)} m): ${r.length} faces ${r[0].gun ? 'gun' : 'hull'}, L ${x.L.toFixed(2)} r ${x.r.toFixed(2)}, ${x.near.map((v) => v.toFixed(2))} -> ${x.far.map((v) => v.toFixed(2))}, ${gone}/5 gone`); }
} catch (e) { console.log(name, 'FAILED', e.message); }
