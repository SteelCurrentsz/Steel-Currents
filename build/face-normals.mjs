// node build/face-normals.mjs nameHull ... : plates whose shading does not go with the way they face (a flat wall drawn with dark triangles across it).
// Lists area by ship; FIX=1 gives each such plate its own face's direction. OFF=45 degrees off, LEAST=0.25 m2 the smallest plate looked at.
import fs from 'node:fs'; import { readHull, writeHull, tidy } from './heal-hull.mjs';
const E = process.env, C = Math.cos((Number(E.OFF || 45) * Math.PI) / 180), LEAST = Number(E.LEAST || 0.25), RX = /HULL_B64 = ["'`]([A-Za-z0-9+/=]+)/;
for (const name of process.argv.slice(2)) {
  const file = new URL(`../client/js/render/${name}.data.js`, import.meta.url).pathname, src = fs.readFileSync(file, 'utf8'), m = RX.exec(src); if (!m) { console.log(name, 'no hull'); continue; }
  const H = readHull(m[1]); let n = 0, a = 0, back = 0, worst = [];
  for (const s of H.slices) { const P = Array.from(s.P), N = Array.from(s.N), K = Array.from(s.C), T = Array.from(s.T); let hit = false;
    for (let t = 0; t < T.length; t += 3) { const v = [T[t], T[t + 1], T[t + 2]], p = v.map((i) => [P[i * 3], P[i * 3 + 1], P[i * 3 + 2]]), u = p[1].map((e, c) => e - p[0][c]), w = p[2].map((e, c) => e - p[0][c]), f = [u[1] * w[2] - u[2] * w[1], u[2] * w[0] - u[0] * w[2], u[0] * w[1] - u[1] * w[0]], l = Math.hypot(...f), A = l / 2e4; if (A < LEAST) continue; f.forEach((e, c) => { f[c] = e / l; });
      const d = v.map((i) => { const q = [N[i * 3], N[i * 3 + 1], N[i * 3 + 2]], k = Math.hypot(...q) || 1; return (q[0] * f[0] + q[1] * f[1] + q[2] * f[2]) / k; }); if (Math.min(...d) >= C) continue;
      const flip = d.every((e) => e < -0.3) && s.surface === 2; if (flip && Math.max(...d) <= -C) continue; n++; a += A; if (d.every((e) => e < 0)) back++; worst.push([A, p[0].map((e) => Math.round(e / 10) / 10).join()]);
      if (E.FIX) { hit = true; const g = f.map((e) => Math.round((flip ? -e : e) * 127)); v.forEach((i, k) => { T[t + k] = P.length / 3; for (let c = 0; c < 3; c++) { P.push(P[i * 3 + c]); N.push(g[c]); K.push(K[i * 3 + c]); } }); } }
    if (hit) Object.assign(s, { P, N, C: K, T }); }
  if (E.FIX && n) { H.slices = tidy(H.slices); fs.writeFileSync(file, src.replace(m[1], () => writeHull(H))); }
  if (n) console.log(`${name}: ${n} plates, ${a.toFixed(0)} m2 (${back} facing away) ${worst.sort((x, y) => y[0] - x[0]).slice(0, 4).map((x) => `${x[0].toFixed(1)}@${x[1]}`).join(' ')}`);
}
