// node build/seams-audit.mjs [nameHull ...] : guns torn out of her.
// Where a mounting was cut out of her model through a plate, its edge and hers
// are still one edge: trained, the plate comes apart along it in teeth. This
// adds up the length of edge each mounting shares with her hull (metres), and
// says at what heights, in her frame, it lies.
import fs from 'node:fs'; import { decode } from './elevate-whole.mjs'; import { readHull } from './heal-hull.mjs';
const DIR = new URL('../client/js/render/', import.meta.url), names = process.argv.length > 2 ? process.argv.slice(2) : fs.readdirSync(DIR).filter((f) => /Hull\.data\.js$/.test(f)).map((f) => f.slice(0, -8)), MIN = Number(process.env.MIN || 1.5);
for (const name of names) {
  const src = fs.readFileSync(new URL(`${name}.data.js`, DIR), 'utf8'), take = (n) => { const m = new RegExp(`export const ${n} = (.*?);\\n`, 's').exec(src); try { return m && JSON.parse(m[1]); } catch { return null; } }, G = take('GUNS'), M = take('MOUNTS'), hm = /HULL_B64 = ["'`]([A-Za-z0-9+/=]+)/.exec(src), H = hm && readHull(hm[1]); if (!G || !M || !H) continue;
  // Her edges' corners, filed by 2 cm.
  const C = 3, near = new Map(), k3 = (x, y, z) => ((x + 20000) * 40000 + y + 20000) * 40000 + z + 20000, put = (p) => { const k = k3(...p.map((v) => Math.floor(v / C))); let l = near.get(k); if (!l) near.set(k, l = []); l.push(p); };
  const E = new Map(); for (const s of H.slices) for (let i = 0; i < s.T.length; i += 3) for (let j = 0; j < 3; j++) { const a = s.T[i + j] * 3, b = s.T[i + (j + 1) % 3] * 3, A = [s.P[a], s.P[a + 1], s.P[a + 2]], B = [s.P[b], s.P[b + 1], s.P[b + 2]], kk = k3(...A) < k3(...B) ? A.join() + '|' + B.join() : B.join() + '|' + A.join(); const e = E.get(kk); if (e) e.n++; else E.set(kk, { n: 1, A, B }); }
  const mid = new Map(); for (const e of E.values()) { if (e.n !== 1) continue; const m = e.A.map((v, c) => (v + e.B[c]) / 2), k = k3(...m.map((v) => Math.floor(v / C))); let l = mid.get(k); if (!l) mid.set(k, l = []); l.push(e); }
  const lines = [];
  for (const [kind, g] of Object.entries(G)) (M[kind] || []).forEach((s, i) => {
    const p = (g.each && g.each[i]) || g, yaw = (s.rest || 0) + (p.yaw || 0), c = Math.cos(yaw), d = Math.sin(yaw); let len = 0, lo = 1e9, hi = -1e9, n = 0;
    for (const [part, b] of [['house', p.house], ['guns', p.guns]]) { if (!b) continue; const m = decode(b), cp = Math.cos(p.pitch || 0), sp = Math.sin(p.pitch || 0), seen = new Map(), P = (v) => { let x = m.P[v * 3], y = m.P[v * 3 + 1], z = m.P[v * 3 + 2]; if (part === 'guns') { const y2 = y * cp + z * sp, z2 = -y * sp + z * cp; x += p.trunnion[0]; y = y2 + p.trunnion[1]; z = z2 + p.trunnion[2]; } return [(s.x + x * c + z * d) * 100, (s.y + y) * 100, (s.z - x * d + z * c) * 100]; };
      for (let t = 0; t < m.T.length; t += 3) for (let j = 0; j < 3; j++) { const A = P(m.T[t + j]), B = P(m.T[t + (j + 1) % 3]), r = (q) => q.map((v) => Math.round(v / 2)).join(), a = r(A), bb = r(B), kk = a < bb ? a + bb : bb + a; const e = seen.get(kk); if (e) e.n++; else seen.set(kk, { n: 1, A, B }); }
      for (const e of seen.values()) { if (e.n !== 1) continue; const q = e.A.map((v, x) => (v + e.B[x]) / 2), L = Math.hypot(...e.A.map((v, x) => v - e.B[x])); if (L < 8) continue; let hit = false; for (let x = -1; x <= 1 && !hit; x++) for (let y = -1; y <= 1 && !hit; y++) for (let z = -1; z <= 1 && !hit; z++) for (const o of mid.get(k3(Math.floor(q[0] / C) + x, Math.floor(q[1] / C) + y, Math.floor(q[2] / C) + z)) || []) { const f = (u, v) => Math.hypot(...u.map((w, x2) => w - v[x2])); if (Math.min(f(e.A, o.A) + f(e.B, o.B), f(e.A, o.B) + f(e.B, o.A)) < 6) { hit = true; break; } } if (hit) { len += L / 100; n++; lo = Math.min(lo, e.A[1], e.B[1]); hi = Math.max(hi, e.A[1], e.B[1]); } } }
    if (len >= MIN) lines.push([len, `   ${kind}#${i} at ${s.x.toFixed(1)},${s.y.toFixed(1)},${s.z.toFixed(1)}: ${len.toFixed(1)} m in ${n} edges, y ${(lo / 100 - s.y).toFixed(1)}..${(hi / 100 - s.y).toFixed(1)} off its seat`]);
  });
  lines.sort((a, b) => b[0] - a[0]); console.log(`${name}: ${lines.length}${lines.length ? '\n' : ''}${lines.slice(0, 40).map((l) => l[1]).join('\n')}`);
}
