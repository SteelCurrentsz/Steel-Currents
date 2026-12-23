// node build/bore-round.mjs [nameHull ...] : is every barrel round? Rays out from each bore's own line, 16 a slice, along its
// outer half: a line a barrel with more than OPEN (0.12) of them meeting nothing within three calibres (its sides are missing,
// or it is a flat slab), and how far steel lies from the bore the narrow way against the broad (flat under 0.45).
import fs from 'node:fs'; import { decode } from './elevate-whole.mjs';
const DIR = new URL('../client/js/render/', import.meta.url), OPEN = +process.env.OPEN || 0.12, names = process.argv.slice(2).length ? process.argv.slice(2) : fs.readdirSync(DIR).filter((f) => /Hull\.data\.js$/.test(f)).map((f) => f.slice(0, -8));
for (const n of names) {
  const src = fs.readFileSync(new URL(n + '.data.js', DIR), 'utf8'), J = (k) => { const m = new RegExp(`export const ${k} = (.*?);\\n`, 's').exec(src); return m && JSON.parse(m[1]); }; const G = J('GUNS'), M = J('MOUNTS'); if (!G || !M) continue;
  for (const [k, g] of Object.entries(G)) { if (/tubes|crew|car|screw/.test(k)) continue; const all = g.each && g.each.length >= (M[k] || []).length && g.each.every(Boolean), list = [all ? null : g, ...(g.each || [])], bad = [];
    list.forEach((p, i) => { const part = p && (p.guns || p.house); if (!part) return; const { P, T } = decode(part);
      for (const [bi, [bx, by, bz]] of (p.muzzles || []).entries()) { if (!(bz > 1)) continue; const R = Math.max(0.1, bz * 0.05); let miss = 0, all = 0; const near = [];
        const F = []; for (let t = 0; t < T.length; t += 3) { const v = [0, 1, 2].map((j) => [P[T[t + j] * 3] - bx, P[T[t + j] * 3 + 1] - by, P[T[t + j] * 3 + 2]]); if (v.every((q) => q[0] > R) || v.every((q) => q[0] < -R) || v.every((q) => q[1] > R) || v.every((q) => q[1] < -R)) continue; F.push(v); }
        for (let s = 0; s < 14; s++) { const z = bz * (0.5 + 0.46 * (s + 0.37) / 14), seg = []; for (const v of F) { const pts = []; for (let e = 0; e < 3; e++) { const a = v[e], b = v[(e + 1) % 3]; if ((a[2] < z) !== (b[2] < z)) { const w = (z - a[2]) / (b[2] - a[2]); pts.push([a[0] + (b[0] - a[0]) * w, a[1] + (b[1] - a[1]) * w]); } } if (pts.length === 2) seg.push(pts); }
          let cx = 0, cy = 0, L = 0; for (const [a, b] of seg) { const l = Math.hypot(a[0] - b[0], a[1] - b[1]); if (Math.hypot((a[0] + b[0]) / 2, (a[1] + b[1]) / 2) > R) continue; cx += (a[0] + b[0]) / 2 * l; cy += (a[1] + b[1]) / 2 * l; L += l; } if (L) { cx /= L; cy /= L; }
          for (let q = 0; q < 16; q++) { all++; const a = (q + 0.31) / 16 * 2 * Math.PI, dx = Math.cos(a), dy = Math.sin(a); let d = 9; for (const [u, w] of seg) { const ex = w[0] - u[0], ey = w[1] - u[1], D = dx * ey - dy * ex; if (Math.abs(D) < 1e-9) continue; const px = u[0] - cx, py = u[1] - cy, t = (px * ey - py * ex) / D, r = (px * dy - py * dx) / D; if (t > 0 && r >= -0.02 && r <= 1.02) d = Math.min(d, t); } if (d > R) miss++; else near.push([q, d]); } }
        const by8 = Array.from({ length: 8 }, (_, q) => { const l = near.filter((e) => e[0] % 8 === q).map((e) => e[1]).sort((a, b) => a - b); return l[l.length >> 1] || 0; }), flat = Math.min(...by8) / (Math.max(...by8) || 1);
        if (miss / all > OPEN || flat < 0.45) bad.push(`${i ? '#' + (i - 1) : ''}b${bi} open ${(100 * miss / all).toFixed(0)}% flat ${flat.toFixed(2)}`); } });
    if (bad.length) console.log(`${n} ${k} (${bad.length}): ${bad.slice(0, 3).join('; ')}`); }
}
