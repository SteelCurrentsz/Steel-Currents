// node build/bore-gaps.mjs [nameHull ...] : is every barrel whole? Along each bore, from the face of the gunhouse (or a
// quarter of the way out) to the muzzle, some steel of the gun must stand round it at every 4 cm. A line a barrel with a
// gap of more than GAP (0.12 m): how long, and where along it.
import fs from 'node:fs'; import { decode } from './elevate-whole.mjs';
const DIR = new URL('../client/js/render/', import.meta.url), GAP = +process.env.GAP || 0.12, names = process.argv.slice(2).length ? process.argv.slice(2) : fs.readdirSync(DIR).filter((f) => /Hull\.data\.js$/.test(f)).map((f) => f.slice(0, -8));
for (const n of names) {
  const src = fs.readFileSync(new URL(n + '.data.js', DIR), 'utf8'), J = (k) => { const m = new RegExp(`export const ${k} = (.*?);\\n`, 's').exec(src); return m && JSON.parse(m[1]); }; const G = J('GUNS'), M = J('MOUNTS'); if (!G || !M) continue;
  for (const [k, g] of Object.entries(G)) { if (/tubes|crew|car|screw/.test(k)) continue; const list = g.each ? [g, ...g.each] : [g]; list.forEach((p, i) => {
    if (!p || (i && !p.house) || (g.each && !i && g.each.length >= (M[k] || []).length && g.each.every(Boolean))) return; const part = p.guns || p.house; if (!part) return; const m = decode(part), P = m.P, T = m.T, bad = [];
    for (const [bi, q] of (p.muzzles || []).entries()) { const [bx, by, bz] = q; if (!(bz > 0.8)) continue; const R = Math.max(0.09, Math.min(0.6, bz * 0.045)), z0 = p.guns ? Math.max(0.25 * bz, 0.3) : 0.55 * bz, N = Math.ceil((bz - z0) / 0.04), on = new Uint8Array(N);
      for (let t = 0; t < T.length; t += 3) { const v = [0, 1, 2].map((j) => T[t + j] * 3), X = v.map((e) => P[e] - bx), Y = v.map((e) => P[e + 1] - by), Z = v.map((e) => P[e + 2]); if (Math.min(...X) > R || Math.max(...X) < -R || Math.min(...Y) > R || Math.max(...Y) < -R) continue; if (Math.max(...X.map(Math.abs)) > 4 * R || Math.max(...Y.map(Math.abs)) > 4 * R) continue; const a = Math.max(0, Math.floor((Math.min(...Z) - z0) / 0.04)), b = Math.min(N - 1, Math.floor((Math.max(...Z) - z0) / 0.04)); for (let e = a; e <= b; e++) on[e] = 1; }
      let run = 0; for (let e = 0; e <= N; e++) { if (e < N && !on[e]) run++; else { if (run * 0.04 > GAP && e < N) bad.push(`b${bi} ${(run * 0.04).toFixed(2)}m at ${(z0 + (e - run) * 0.04).toFixed(1)}`); else if (run * 0.04 > GAP) bad.push(`b${bi} ends ${(run * 0.04).toFixed(2)}m short`); run = 0; } } }
    if (bad.length) console.log(`${n} ${k}${i ? '#' + (i - 1) : ''}: ${bad.join('; ')}`); }); }
}
