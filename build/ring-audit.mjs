// node build/ring-audit.mjs <nameHull> [...] : does each mounting turn on the middle of its own ring?
//
// Seen in plan, a turret stands on circles: her barbette, the drum under its gunhouse, the roller path.
// This finds the point the most circles are drawn round (upright faces square to it, all the way about),
// near where the mounting's seat is, and lists the mountings whose seat is off it.
// (Ahead and aside are along the way its piece is drawn: rest and `yaw`.)
//   KINDS=main,sec,dp   OFF=0.3 metres off listed   COV=0.75 how far round a circle must be found   ALL=1 every one
import fs from 'node:fs'; import { readHull } from './heal-hull.mjs'; import { decode } from './elevate-whole.mjs';
const OFF = +process.env.OFF || 0.3, COV = +process.env.COV || 0.75, KINDS = process.env.KINDS?.split(',');
for (const name of process.argv.slice(2)) {
  let src; try { src = fs.readFileSync(new URL(`../client/js/render/${name}.data.js`, import.meta.url), 'utf8'); } catch { continue; }
  const get = (n) => { const m = new RegExp(`export const ${n} = (.*?);\\n`, 's').exec(src); try { return m && JSON.parse(m[1]); } catch { return null; } }, G = get('GUNS'), M = get('MOUNTS'), b64 = /HULL_B64 = ["'`]([A-Za-z0-9+/=]+)/.exec(src); if (!G || !M || !b64) continue;
  const HF = []; for (const s of readHull(b64[1]).slices) for (let t = 0; t < s.T.length; t += 3) HF.push([0, 1, 2].map((k) => { const v = s.T[t + k] * 3; return [s.P[v] / 100, s.P[v + 1] / 100, s.P[v + 2] / 100]; }));
  for (const [kind, seats] of Object.entries(M)) { const g = G[kind]; if (!g?.house || (KINDS && !KINDS.includes(kind)) || /tube|screw/.test(kind)) continue;
    seats.forEach((s, i) => {
      const p = g.each?.[i] || g, h = decode(p.house), own = []; for (let t = 0; t < h.T.length; t += 3) own.push([0, 1, 2].map((k) => { const v = h.T[t + k] * 3; return [h.P[v], h.P[v + 1], h.P[v + 2]]; }));
      const xs = own.flat().map((q) => Math.abs(q[0])).sort((a, b) => a - b), W = xs[Math.floor(xs.length * 0.9)] || 1, ty = p.trunnion?.[1] ?? 1.2, reach = Math.min(6, 1.6 * W), yw = (s.rest || 0) + (p.yaw || 0), c = Math.cos(yw), d = Math.sin(yw), E = [];
      const add = (f, hull) => { const u = f[1].map((x, j) => x - f[0][j]), v = f[2].map((x, j) => x - f[0][j]), n = [u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0]], l = Math.hypot(...n); if (l < 1e-4 || Math.abs(n[1] / l) > 0.4) return; const y = f.map((q) => q[1]); if (Math.min(...y) > ty - 0.2 || Math.max(...y) < ty - (hull ? 2.2 : 3.5) * Math.max(1, W / 2.2)) return;
        const m = Math.hypot(n[0], n[2]); E.push([(f[0][0] + f[1][0] + f[2][0]) / 3, (f[0][2] + f[1][2] + f[2][2]) / 3, n[0] / m, n[2] / m, f]); };
      for (const f of own) add(f, false); const far = W * 2 + reach; for (const w of HF) { if (Math.abs(w[0][0] - s.x) > far || Math.abs(w[0][2] - s.z) > far) continue; add(w.map(([x, y, z]) => [(x - s.x) * c - (z - s.z) * d, y - s.y, (x - s.x) * d + (z - s.z) * c]), true); }
      const N = 24, fit = (x, z) => { const R = new Map(); for (const e of E) { const a = e[0] - x, b = e[1] - z, r = Math.hypot(a, b); if (r < 0.3 * W || r > 1.35 * W || Math.abs((a * e[2] + b * e[3]) / r) < 0.985) continue; const q = e[4].map((o) => Math.hypot(o[0] - x, o[2] - z)), hi = Math.max(...q); if (hi - Math.min(...q) > 0.06 * hi + 0.03) continue; const k = Math.round(hi / 0.08), t = Math.min(N - 1, Math.floor(((Math.atan2(b, a) / Math.PI + 1) * N) / 2)); let w = R.get(k); if (!w) R.set(k, w = new Set()); w.add(t);
          /* a wide facet covers its whole angle */ const as = e[4].map((o) => Math.atan2(o[2] - z, o[0] - x)); for (const o of as) w.add(Math.min(N - 1, Math.floor(((o / Math.PI + 1) * N) / 2))); }
        let best = 0, sum = 0, br = 0; for (const [k, w] of R) { const cov = new Set([...w, ...(R.get(k + 1) || [])]).size / N; if (cov > 0.5) sum += cov ** 3; if (cov > best) { best = cov; br = k * 0.08; } } return [sum, best, br]; };
      let top = [0, 0, 0, 0, 0]; const sx = 0.6; for (let z = -reach; z <= reach; z += 0.1) for (let x = -sx; x <= sx + 1e-6; x += 0.1) { const q = fit(x, z); if (q[0] > top[0]) top = [...q, x, z]; }
      if (!top[0]) { if (process.env.ALL) console.log(`${name} ${kind}#${i} no ring`); return; } const [, , , x0, z0] = top; for (let z = z0 - 0.1; z <= z0 + 0.1; z += 0.02) for (let x = x0 - 0.1; x <= x0 + 0.1; x += 0.02) { const q = fit(x, z); if (q[0] > top[0]) top = [...q, x, z]; }
      const here = fit(0, 0), off = Math.hypot(top[3], top[4]); if (!process.env.ALL && (off < OFF || top[1] < COV)) return;
      if (process.env.JSONL) fs.appendFileSync(process.env.JSONL, JSON.stringify({ name, kind, i, x: +top[3].toFixed(2), z: +top[4].toFixed(2), score: +top[0].toFixed(2), cov: +top[1].toFixed(2), here: +here[0].toFixed(2), hcov: +here[1].toFixed(2), r: +top[2].toFixed(2) }) + "\n");
      console.log(`${name} ${kind}#${i} ${top[4].toFixed(2)} ahead ${top[3].toFixed(2)} aside: rings score ${top[0].toFixed(1)}, ${(top[1] * 100).toFixed(0)}% round at ${top[2].toFixed(2)} m; at the seat ${here[0].toFixed(1)}, ${(here[1] * 100).toFixed(0)}%; half breadth ${W.toFixed(1)}`);
    }); }
}
