// node build/paintline.mjs nameHull ... : her paint read along her side as it is seen, at set heights either side of her boot topping.
// At each height the outermost plate every 10 cm of her length gives its paint (grey, boot, red); stretches that differ from
// the most of that height are listed (metres of them, and where the longest lie). TELL=1 lists every stretch.
// FIX=1 cuts every plate painted wrong along her own two lines (the heights most of her boot topping ends at) and paints each piece by where it lies.
//   Z=a,b only between those stations   LINES=low,high her lines given by hand   BOOT=1.6 how far either side of them a plate is looked at
import fs from 'node:fs'; import { readHull, writeHull, tidy } from './heal-hull.mjs';
const LV = process.env.FIX ? [...Array.from({ length: 14 }, (_, i) => -1.6 + i * 0.1 + 0.013), ...Array.from({ length: 48 }, (_, i) => -0.2 + i * 0.02 + 0.007), 0.95, 1.2, 1.5] : [-1.5, -0.8, -0.3, 0.12, 0.3, 0.45, 0.9, 1.4], CELL = 0.1, E = process.env;
const kind = (r, g, b) => (r + g + b < 16 ? 'boot' : r > g * 1.8 && r > b * 1.8 ? 'red' : r > b * 1.15 ? 'teak' : 'grey');
for (const name of process.argv.slice(2)) {
  const file = new URL(`../client/js/render/${name}.data.js`, import.meta.url).pathname, src = fs.readFileSync(file, 'utf8'), m = /HULL_B64 = ["'`]([A-Za-z0-9+/=]+)/.exec(src); if (!m) { console.log(name, 'no hull'); continue; }
  const H = readHull(m[1]), lines = LV.map(() => [new Map(), new Map()]);
  for (const s of H.slices) for (let t = 0; t < s.T.length; t += 3) {
    const v = [0, 1, 2].map((k) => s.T[t + k] * 3), y = v.map((i) => s.P[i + 1] / 100), lo = Math.min(...y), hi = Math.max(...y); if (hi < LV[0] || lo > LV[LV.length - 1]) continue;
    const c = kind(s.C[v[0]], s.C[v[0] + 1], s.C[v[0] + 2]);
    LV.forEach((L, li) => { if (L <= lo || L >= hi) return; const q = [];
      for (let k = 0; k < 3; k++) { const a = v[k], b = v[(k + 1) % 3], ya = s.P[a + 1] / 100, yb = s.P[b + 1] / 100; if ((ya < L) === (yb < L)) continue; const f = (L - ya) / (yb - ya); q.push([(s.P[a] + (s.P[b] - s.P[a]) * f) / 100, (s.P[a + 2] + (s.P[b + 2] - s.P[a + 2]) * f) / 100]); }
      if (q.length < 2) return; const [p, r] = q[0][1] < q[1][1] ? q : [q[1], q[0]];
      for (let i = Math.ceil(p[1] / CELL); i <= r[1] / CELL; i++) { const f = r[1] > p[1] ? (i * CELL - p[1]) / (r[1] - p[1]) : 0, x = p[0] + (r[0] - p[0]) * f, M = lines[li][x < 0 ? 1 : 0], o = M.get(i); if (!o || Math.abs(x) > o[0]) M.set(i, [Math.abs(x), c, s, t]); } });
  }
  if (E.FIX) {
    if (/^(yamato|satsuma2?)Hull$/.test(name)) continue;
    // Her lines: the heights most of her boot paint begins and ends at; her paints: the commonest of each kind.
    const lo = {}, hi = {}, cols = { grey: {}, boot: {}, red: {} }, shell = new Set(), Z = E.Z ? E.Z.split(',').map(Number) : [-1e9, 1e9];
    for (const M2 of lines) for (const M of M2) for (const [, c, s, t] of M.values()) { shell.add(s); (s.shell ||= new Set()).add(t); if (cols[c]) { const i = s.T[t] * 3, k = [s.C[i], s.C[i + 1], s.C[i + 2]].join(); cols[c][k] = (cols[c][k] || 0) + 1; } }
    for (const s of shell) for (const t of s.shell) { const v = [0, 1, 2].map((k) => s.T[t + k] * 3); if (kind(s.C[v[0]], s.C[v[0] + 1], s.C[v[0] + 2]) !== 'boot') continue; const y = v.map((i) => s.P[i + 1]), z = v.map((i) => s.P[i + 2]), a = Math.min(...y), b = Math.max(...y), w = Math.max(...z) - Math.min(...z); lo[a] = (lo[a] || 0) + w; hi[b] = (hi[b] || 0) + w; }
    const top = (o) => Object.keys(o).sort((p, q) => o[q] - o[p])[0], Y = E.LINES ? E.LINES.split(',').map((v) => v * 100) : [Number(top(lo)), Number(top(hi))], P3 = Object.fromEntries(Object.entries(cols).map(([k, o]) => [k, top(o).split(',').map(Number)]));
    const want = (y) => (y < Y[0] ? 'red' : y < Y[1] ? 'boot' : 'grey'); let n = 0, made = 0;
    for (const s of shell) { const T = [], A = { P: Array.from(s.P), N: Array.from(s.N), C: Array.from(s.C) };
      for (let t = 0; t < s.T.length; t += 3) { const v = [s.T[t], s.T[t + 1], s.T[t + 2]], y = v.map((i) => s.P[i * 3 + 1]), c = kind(s.C[v[0] * 3], s.C[v[0] * 3 + 1], s.C[v[0] * 3 + 2]), z = v.map((i) => s.P[i * 3 + 2] / 100), l = Math.min(...y), h = Math.max(...y);
        if (!s.shell.has(t) || Math.max(...z) < Z[0] || Math.min(...z) > Z[1] || c === 'teak' || (want(l + 1.01) === c && want(h - 1.01) === c) || (h - l < 3 && want((l + h) / 2) === c)) { T.push(...v); continue; }
        n++; let polys = [v.map((i) => [0, 1, 2].map((e) => s.P[i * 3 + e]).concat([0, 1, 2].map((e) => s.N[i * 3 + e])))];
        for (const L of Y) polys = polys.flatMap((q) => { const up = [], dn = []; q.forEach((a, i) => { const b = q[(i + 1) % q.length]; if (a[1] >= L) up.push(a); if (a[1] <= L) dn.push(a); if ((a[1] - L) * (b[1] - L) < 0) { const f = (L - a[1]) / (b[1] - a[1]), m = a.map((e, k) => Math.round(e + (b[k] - e) * f)); m[1] = L; up.push(m); dn.push(m); } }); const flat = (r) => r.every((e) => e[1] === L); if (flat(q)) return [q]; return [dn, up].filter((r) => r.length > 2 && !flat(r)); });
        for (const q of polys) { const ys = q.map((a) => a[1]), k = P3[want((Math.min(...ys) + Math.max(...ys)) / 2)], o = A.P.length / 3; for (const a of q) { A.P.push(a[0], a[1], a[2]); A.N.push(a[3], a[4], a[5]); A.C.push(...k); } for (let i = 1; i + 1 < q.length; i++) { T.push(o, o + i, o + i + 1); made++; } } }
      Object.assign(s, { P: A.P, N: A.N, C: A.C, T }); }
    console.log(`${name}: lines ${Y.map((v) => v / 100).join(' / ')} m, ${n} plates painted wrong, cut into ${made}`, JSON.stringify(P3)); if (n && !E.DRY) { H.slices = tidy(H.slices); fs.writeFileSync(file, src.replace(m[1], () => writeHull(H))); } continue;
  }
  const out = [];
  LV.forEach((L, li) => { const n = {}; for (const M of lines[li]) for (const [, c] of M.values()) n[c] = (n[c] || 0) + 1; const main = Object.keys(n).sort((a, b) => n[b] - n[a])[0];
    lines[li].forEach((M, side) => { const z = [...M.keys()].sort((a, b) => a - b), runs = []; let cur = null; for (const i of z) { const c = M.get(i)[1]; if (c === main || (main === 'grey' && c === 'teak')) { cur = null; continue; } if (cur && i - cur.b <= 2 && cur.c === c) cur.b = i; else runs.push(cur = { a: i, b: i, c }); }
      const tot = runs.reduce((q, r) => q + r.b - r.a + 1, 0) * CELL; if (tot > 0.6) { runs.sort((p, q) => q.b - q.a - p.b + p.a); out.push(`${side ? 'S' : 'P'}@${L} ${main}: ${tot.toFixed(1)}m ${runs.slice(0, E.TELL ? 99 : 3).map((r) => `${r.c} ${(r.a * CELL).toFixed(1)}..${(r.b * CELL).toFixed(1)}`).join(' ')}`); } }); });
  console.log(name, out.length ? '\n  ' + out.join('\n  ') : 'clean');
}
