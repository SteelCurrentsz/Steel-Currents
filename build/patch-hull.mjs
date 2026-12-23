// node build/patch-hull.mjs <scan dir> <ship> [<ship>...] : plates the gaps a scan saw through.
//
// build/deepscan.mjs keeps sight lines that got past a ship's plating: into her
// insides, or right through her. For each that her hull still does not stop,
// this finds the smallest face that would, between edges her plates leave
// open on either side of the gap, and adds it, drawn from both sides, in the
// colour of the plate it carries on. Nothing of hers is moved or taken off.
//   WIDE=0.35  the widest gap plated (metres)   OVER=0.6 how far over her deck edge gaps are plated
//   BOX='[[x0,y0,z0,x1,y1,z1],...]'  only sight lines ending in one of these   NOT= the same, never those
//   KINDS=in,sky   DRY=1
import fs from 'node:fs';
import { readHull, writeHull, tidy } from './heal-hull.mjs';
const E = process.env, WIDE = Number(E.WIDE || 0.35) * 100, OVER = Number(E.OVER || 0.6), KINDS = (E.KINDS || 'in,sky').split(','), BOX = E.BOX && JSON.parse(E.BOX), NOT = JSON.parse(E.NOT || '[]');
const [, , dir, ...ships] = process.argv, sub = (a, b) => [a[0] - b[0], a[1] - b[1], a[2] - b[2]], X = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]], dot = (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2], len = (a) => Math.hypot(...a);
const within = (b, p) => p.every((v, c) => v >= b[c] && v <= b[c + 3]);
const files = Object.fromEntries(fs.readdirSync(new URL('../client/js/render/', import.meta.url)).filter((f) => f.endsWith('Hull.data.js')).map((f) => [f.slice(0, -12), f]));
const DATA = JSON.parse(E.DATA || '{}'), alias = { ...{ hood: 'hood', scharnhorst: 'scharnhorst2', bismarck: 'bismarck2', tirpitz: 'bismarck2', baltimore: 'baltimore2', massachusetts: 'massachusetts2', kgv: 'kgv2', grafzeppelin: 'grafzeppelin2', yukikaze: 'yukikaze2', spee: 'scheer', maya: 'takao' }, ...DATA };
// Whether the line from o along d (as far as 1) goes through a face, and how far along.
const through = (o, d, a, b, c) => { const e = sub(b, a), f = sub(c, a), p = X(d, f), k = dot(e, p); if (Math.abs(k) < 1e-9) return -1; const t = sub(o, a), u = dot(t, p) / k; if (u < -1e-6 || u > 1.000001) return -1; const q = X(t, e), v = dot(d, q) / k; if (v < -1e-6 || u + v > 1.000001) return -1; const s = dot(f, q) / k; return s > 0 && s < 1 ? s : -1; };
for (const id of ships) {
  const name = alias[id] || id, file = new URL(`../client/js/render/${files[name]}`, import.meta.url);
  if (!files[name] || /^(yamato|satsuma2?)$/.test(name)) { console.log(id, 'no hull of her own to patch'); continue; }
  const src = fs.readFileSync(file, 'utf8'), m = /(HULL_B64 = ["'`])([A-Za-z0-9+/=]+)/.exec(src), H = readHull(m[2]), scan = JSON.parse(fs.readFileSync(`${dir}/${id}.json`));
  let rays = [];
  for (const k of KINDS) for (const c of scan[k].list) { if (!(c.over <= OVER) && !BOX) continue; for (const r of c.rays) { const at = r.slice(3).map((v, j) => (k === 'sky' ? c.at[j] : v)); if ((BOX && !BOX.some((b) => within(b, at))) || NOT.some((b) => within(b, at))) continue; rays.push([r.slice(0, 3).map((v) => v * 100), r.slice(3).map((v) => v * 100)]); } }
  if (rays.length > 1500) { const s = rays.length / 1500; rays = Array.from({ length: 1500 }, (_, i) => rays[Math.floor(i * s)]); }
  // Her faces, and every edge only one of them has.
  const F = [], EDGE = new Map(), key = (p) => p.join(), put = (p, col) => { for (let k = 0; k < 3; k++) { const a = p[k], b = p[(k + 1) % 3], A = key(a), B = key(b), kk = A < B ? `${A}|${B}` : `${B}|${A}`, e = EDGE.get(kk); if (e) e.n++; else EDGE.set(kk, { n: 1, a, b, col, o: p[(k + 2) % 3] }); } };
  for (const s of H.slices) for (let i = 0; i < s.T.length; i += 3) { const p = [0, 1, 2].map((k) => { const v = s.T[i + k] * 3; return [s.P[v], s.P[v + 1], s.P[v + 2]]; }); F.push(p); put(p, s.C.slice(s.T[i] * 3, s.T[i] * 3 + 3)); }
  const FF = new Float64Array(F.length * 9); F.forEach((p, i) => FF.set(p.flat(), i * 9));
  const stopped = (o, to) => { const d = sub(to, o), lo = o.map((v, c) => Math.min(v, to[c])), hi = o.map((v, c) => Math.max(v, to[c])), e0 = d[0], e1 = d[1], e2 = d[2];
    for (let i = 0; i < FF.length; i += 9) {
      const az = FF[i + 2], bz = FF[i + 5], cz = FF[i + 8]; if ((az < lo[2] && bz < lo[2] && cz < lo[2]) || (az > hi[2] && bz > hi[2] && cz > hi[2])) continue;
      const ay = FF[i + 1], by = FF[i + 4], cy = FF[i + 7]; if ((ay < lo[1] && by < lo[1] && cy < lo[1]) || (ay > hi[1] && by > hi[1] && cy > hi[1])) continue;
      const ax = FF[i], bx = FF[i + 3], cx = FF[i + 6]; const ux = bx - ax, uy = by - ay, uz = bz - az, vx = cx - ax, vy = cy - ay, vz = cz - az, px = e1 * vz - e2 * vy, py = e2 * vx - e0 * vz, pz = e0 * vy - e1 * vx, k = ux * px + uy * py + uz * pz; if (k < 1e-9 && k > -1e-9) continue;
      const tx = o[0] - ax, ty = o[1] - ay, tz = o[2] - az, u = (tx * px + ty * py + tz * pz) / k; if (u < 0 || u > 1) continue; const qx = ty * uz - tz * uy, qy = tz * ux - tx * uz, qz = tx * uy - ty * ux, v = (e0 * qx + e1 * qy + e2 * qz) / k; if (v < 0 || u + v > 1) continue; const s = (vx * qx + vy * qy + vz * qz) / k; if (s > 0 && s < 1) return true; }
    return false; };
  const open = rays.filter(([o, to]) => !stopped(o, to));
  // Open edges filed by half metre.
  const C = 50, G = new Map(), cell = (p) => p.map((v) => Math.floor(v / C)).join(), add = (e) => { const L = len(sub(e.b, e.a)), n = Math.max(1, Math.ceil(L / (C * 0.7))), had = new Set(); for (let i = 0; i <= n; i++) { const k = cell(e.a.map((v, c) => v + (e.b[c] - v) * i / n)); if (had.has(k)) continue; had.add(k); if (!G.has(k)) G.set(k, new Set()); G.get(k).add(e); } };
  for (const e of EDGE.values()) if (e.n === 1) add(e);
  const patch = [], news = { P: [], N: [], C: [], T: [], surface: 2 }; let left = 0, widest = 0;
  for (const [o, to] of open) {
    const d = sub(to, o); if (patch.some((p) => through(o, d, ...p) >= 0)) continue;
    const L = len(d), near = new Set(), R = Math.ceil(WIDE / C), dirn = d.map((v) => v / L);
    for (let s = Math.max(0, L - 4200); s <= L; s += C * 0.8) { const q = o.map((v, c) => Math.floor((v + dirn[c] * s) / C)); for (let x = -R; x <= R; x++) for (let y = -R; y <= R; y++) for (let z = -R; z <= R; z++) { const g = G.get(`${q[0] + x},${q[1] + y},${q[2] + z}`); if (g) for (const e of g) if (e.n === 1) near.add(e); } }
    let best = null, cost = WIDE; const ends = new Map(); for (const e of near) { ends.set(key(e.a), e.a); ends.set(key(e.b), e.b); }
    for (const e of near) { const ab = sub(e.b, e.a), l = len(ab); if (l < 1) continue;
      for (const c of ends.values()) { const h = len(X(ab, sub(c, e.a))) / l; if (h >= cost || h < 0.5) continue; const t = through(o, d, e.a, e.b, c); if (t < 0) continue;
        // Not back over the plate the edge belongs to: that is no gap.
        const n = X(ab, sub(c, e.a)), n2 = X(ab, sub(e.o, e.a)); if (dot(n, n2) > 0.94 * len(n) * len(n2)) continue;
        best = [e, c]; cost = h; } }
    if (!best) { left++; continue; }
    const [e, c] = best; let p = [e.a, e.b, c], n = X(sub(p[1], p[0]), sub(p[2], p[0])); if (dot(n, d) > 0) { p = [e.b, e.a, c]; n = n.map((v) => -v); }
    patch.push(p); widest = Math.max(widest, cost); const l = len(n), at = news.P.length / 3; for (const q of p) { news.P.push(...q); news.N.push(...n.map((v) => Math.round(v / l * 127))); news.C.push(...e.col); } news.T.push(at, at + 1, at + 2);
    put(p, e.col); for (let k = 0; k < 3; k++) { const A = key(p[k]), B = key(p[(k + 1) % 3]), q = EDGE.get(A < B ? `${A}|${B}` : `${B}|${A}`); if (q.n === 1) add(q); }
  }
  console.log(`${id}: ${rays.length} sight lines, ${open.length} still open; ${patch.length} faces laid, widest gap ${(widest / 100).toFixed(2)} m; ${left} left`);
  if (patch.length && !E.DRY) { H.slices.push(news); if (!H.surfaced) news.surface = 0; H.slices = tidy(H.slices); fs.writeFileSync(file, src.slice(0, m.index + m[1].length) + writeHull(H) + src.slice(m.index + m[0].length)); }
}
