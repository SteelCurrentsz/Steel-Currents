// node build/restick.mjs <nameHull>... : gives a gun back what the cut left on her hull.
// The other way about from strays.mjs. A mounting was cut from her model by a
// box, and what of it stood outside the box (a gunhouse's roof, a tube bank's
// shield, the rails round it) stays where it is when the gun trains. A run
// of welded faces that lies wholly inside the circle the gun turns in, over its
// foot, goes with it when it touches the gun and nothing else of hers, or
// when it stands round the gun's own axis (a gunhouse). FIX=1 does it, else it
// is only told of.  NOT='[[x0,y0,z0,x1,y1,z1]]' boxes left as they are  YES= boxes taken whatever they touch  MIN=0.03 (m2)
import fs from 'node:fs'; import { decode, encode } from './elevate-whole.mjs'; import { readHull, writeHull, tidy } from './heal-hull.mjs';
const DIR = new URL('../client/js/render/', import.meta.url), FIX = !!process.env.FIX, C = 0.1, MIN = Number(process.env.MIN || 0.03), NOT = JSON.parse(process.env.NOT || '[]'), YES = JSON.parse(process.env.YES || '[]');
const names = process.argv.length > 2 ? process.argv.slice(2) : fs.readdirSync(DIR).filter((f) => /Hull\.data\.js$/.test(f)).map((f) => f.slice(0, -8));
const cell = (x, y, z) => ((Math.floor(x / C) + 4096) * 8192 + Math.floor(y / C) + 4096) * 8192 + Math.floor(z / C) + 4096;
function* felt(t) { const m = Math.max(1, Math.min(400, Math.ceil(Math.max(Math.hypot(t[0] - t[3], t[1] - t[4], t[2] - t[5]), Math.hypot(t[3] - t[6], t[4] - t[7], t[5] - t[8]), Math.hypot(t[6] - t[0], t[7] - t[1], t[8] - t[2])) / (C * 0.8)))); for (let u = 0; u <= m; u++) for (let v = 0; u + v <= m; v++) { const p = u / m, q = v / m, r = 1 - p - q; yield cell(t[0] * p + t[3] * q + t[6] * r, t[1] * p + t[4] * q + t[7] * r, t[2] * p + t[5] * q + t[8] * r); } }
const areaOf = (t) => { const u = [t[3] - t[0], t[4] - t[1], t[5] - t[2]], w = [t[6] - t[0], t[7] - t[1], t[8] - t[2]]; return Math.hypot(u[1] * w[2] - u[2] * w[1], u[2] * w[0] - u[0] * w[2], u[0] * w[1] - u[1] * w[0]) / 2; };
const near = (set, t, d = 1) => { for (const k of felt(t)) for (let x = -d; x <= d; x++) for (let y = -d; y <= d; y++) for (let z = -d; z <= d; z++) if (set.has(k + (x * 8192 + y) * 8192 + z)) return true; return false; };
for (const name of names) {
  if (/^(yamato|satsuma2?|soyuz|missouri|higgins)Hull$/.test(name) && FIX) // (The last three draw every gun of a kind as one piece.)
    { console.log(name, 'left alone'); continue; }
  const file = new URL(`${name}.data.js`, DIR); let src = fs.readFileSync(file, 'utf8'); const take = (n) => { const m = new RegExp(`export const ${n} = (.*?);\\n`, 's').exec(src); try { return m && JSON.parse(m[1]); } catch { return null; } };
  const G = take('GUNS'), M = take('MOUNTS'), hm = /(HULL_B64 = ["'`])([A-Za-z0-9+/=]+)/.exec(src), H = hm && readHull(hm[2]); if (!G || !M || !H) { console.log(name, 'no guns or hull to read'); continue; }
  // Every mounting where the model drew it.
  const mounts = [];
  for (const [kind, seats] of Object.entries(M)) seats.forEach((s, i) => { const g = G[kind], p = g && (g.each?.[i] || g); if (!p?.house) return; const yaw = (s.rest || 0) + (p.yaw || 0), c = Math.cos(yaw), d = Math.sin(yaw), T = [], add = (m, up) => { for (let f = 0; f < m.T.length; f += 3) { const t = []; for (let k = 0; k < 3; k++) { const v = m.T[f + k] * 3; let x = m.P[v], y = m.P[v + 1], z = m.P[v + 2]; if (up) { const a = Math.cos(p.pitch || 0), b = Math.sin(p.pitch || 0), y1 = y * a + z * b, z1 = -y * b + z * a; x += p.trunnion[0]; y = y1 + p.trunnion[1]; z = z1 + p.trunnion[2]; } t.push(s.x + x * c + z * d, s.y + y, s.z - x * d + z * c); } T.push(t); } }; const hs = decode(p.house); add(hs, false); const nh = T.length; if (!nh) return; if (p.guns) add(decode(p.guns), true);
    const rs = T.slice(0, nh).map((t) => [Math.max(...[0, 3, 6].map((k) => Math.hypot(t[k] - s.x, t[k + 2] - s.z))), areaOf(t)]).sort((a, b) => a[0] - b[0]), A = rs.reduce((q, r) => q + r[1], 0); let q = 0, r = rs[rs.length - 1][0]; for (const [x, a] of rs) { q += a; if (q > 0.97 * A) { r = x; break; } }
    let y0 = 1e9, y1 = -1e9; for (const t of T) for (const k of [1, 4, 7]) { y0 = Math.min(y0, t[k]); y1 = Math.max(y1, t[k]); }
    mounts.push({ kind, i, s, c, d, T, r: Math.max(r, 0.6) * 1.06, y0, y1, own: !!g.each?.[i] }); });
  // Her hull in runs of welded faces.
  const F = [], id = new Map(), up = []; const find = (i) => { while (up[i] !== i) i = up[i] = up[up[i]]; return i; };
  H.slices.forEach((sl, q) => { for (let i = 0; i < sl.T.length; i += 3) { const t = [], w = []; for (let k = 0; k < 3; k++) { const v = sl.T[i + k] * 3, a = [sl.P[v], sl.P[v + 1], sl.P[v + 2]], kk = a.join(); let n = id.get(kk); if (n === undefined) { id.set(kk, n = up.length); up.push(n); } w.push(n); t.push(a[0] / 100, a[1] / 100, a[2] / 100); } up[find(w[1])] = find(w[0]); up[find(w[2])] = find(w[0]); F.push([q, i, t, w[0]]); } });
  const runs = new Map(); F.forEach((f, n) => { const r = find(f[3]); let b = runs.get(r); if (!b) runs.set(r, b = { f: [], lo: [1e9, 1e9, 1e9], hi: [-1e9, -1e9, -1e9], a: 0 }); b.f.push(n); b.a += areaOf(f[2]); for (let k = 0; k < 9; k++) { b.lo[k % 3] = Math.min(b.lo[k % 3], f[2][k]); b.hi[k % 3] = Math.max(b.hi[k % 3], f[2][k]); } });
  const lines = [], gone = new Set(); let changed = false; const inBox = (B, b) => B.some((q) => b.lo.every((v, c) => v >= q[c]) && b.hi.every((v, c) => v <= q[c + 3]));
  for (const m of mounts) {
    const box = (b, e = 0) => b.lo[0] <= m.s.x + m.r + e && b.hi[0] >= m.s.x - m.r - e && b.lo[2] <= m.s.z + m.r + e && b.hi[2] >= m.s.z - m.r - e && b.hi[1] >= m.y0 - e && b.lo[1] <= m.y1 + 1.6 + e;
    const inside = [], round = []; for (const b of runs.values()) { if (b.taken || !box(b, 0.4)) continue; const yes = inBox(YES, b); if (yes || (!inBox(NOT, b) && b.lo[1] >= m.y0 + 0.02 && b.hi[1] <= m.y1 + 1.6 && b.f.every((n) => [0, 3, 6].every((k) => Math.hypot(F[n][2][k] - m.s.x, F[n][2][k + 2] - m.s.z) <= m.r)))) { b.yes = yes; inside.push(b); } else round.push(b); }
    if (!inside.length) continue;
    const gun = new Set(), rest = new Set(), close = (t) => Math.min(t[0], t[3], t[6]) < m.s.x + m.r + 0.5 && Math.max(t[0], t[3], t[6]) > m.s.x - m.r - 0.5 && Math.min(t[2], t[5], t[8]) < m.s.z + m.r + 0.5 && Math.max(t[2], t[5], t[8]) > m.s.z - m.r - 0.5 && Math.max(t[1], t[4], t[7]) > m.y0 - 0.3;
    for (const t of m.T) for (const k of felt(t)) gun.add(k); // (A gun on this one's roof goes round with it, tub and all: it holds nothing back.)
    const rider = (o) => o.r < 0.6 * m.r && o.y0 > m.y0 + 0.45 * (m.y1 - m.y0) && Math.hypot(o.s.x - m.s.x, o.s.z - m.s.z) < 0.85 * m.r;
    for (const o of mounts) if (o !== m && !rider(o) && Math.hypot(o.s.x - m.s.x, o.s.z - m.s.z) < o.r + m.r + 0.5) for (const t of o.T) if (close(t)) for (const k of felt(t)) rest.add(k); for (const b of round) for (const n of b.f) if (close(F[n][2])) for (const k of felt(F[n][2])) rest.add(k);
    // Runs inside the circle joined to each other go or stay together.
    const mine = []; let left = inside.map((b) => ({ b, cells: new Set(b.f.flatMap((n) => [...felt(F[n][2])])) }));
    for (const q of left) { q.held = [...q.cells].some((k) => { for (let x = -1; x <= 1; x++) for (let y = -1; y <= 1; y++) for (let z = -1; z <= 1; z++) if (rest.has(k + (x * 8192 + y) * 8192 + z)) return true; return false; }); const b = q.b, cx = (b.lo[0] + b.hi[0]) / 2 - m.s.x, cz = (b.lo[2] + b.hi[2]) / 2 - m.s.z, wide = Math.min(b.hi[0] - b.lo[0], b.hi[2] - b.lo[2]);
      q.house = b.yes || (Math.hypot(cx, cz) < 0.45 * m.r && wide > 0.7 * m.r && b.hi[1] - b.lo[1] > 0.3 * (m.y1 - m.y0) && b.a > 2 &&
        // (With something of it over the axis itself: a tub round an open gun has none, and stays.)
        b.f.some((n) => { const t = F[n][2]; if (t[1] + t[4] + t[7] < 3 * (m.y0 + 0.4 * (m.y1 - m.y0))) return false; for (let u = 0; u <= 6; u++) for (let v = 0; u + v <= 6; v++) { const p = u / 6, w = v / 6, r = 1 - p - w; if (Math.hypot(t[0] * p + t[3] * w + t[6] * r - m.s.x, t[2] * p + t[5] * w + t[8] * r - m.s.z) < 0.3 * m.r) return true; } return false; })); }
    // What touches her, and what stands on that, is hers (a deck locker, a post and its lamp).
    const touch = (a, set) => { for (const k of a) for (let x = -1; x <= 1; x++) for (let y = -1; y <= 1; y++) for (let z = -1; z <= 1; z++) if (set.has(k + (x * 8192 + y) * 8192 + z)) return true; return false; };
    for (const q of left) if (q.house) { q.go = true; for (const k of q.cells) gun.add(k); }
    for (let again = true; again;) { again = false; for (const q of left) { if (q.go || q.held) continue; if (touch(q.cells, gun)) { q.go = true; again = true; for (const k of q.cells) gun.add(k); } } }
    // (A house that goes takes what is fixed to it though it lies near the deck too, if it is over half its height.)
    for (const q of left) if (!q.go && q.held && left.some((h) => h.house && q.b.lo[1] > h.b.lo[1] + 0.4 * (h.b.hi[1] - h.b.lo[1])) && touch(q.cells, gun)) q.go = true;
    const go = left.filter((q) => q.go), A = go.reduce((s, q) => s + q.b.a, 0); if (A < MIN) continue;
    const lo = [0, 1, 2].map((c) => Math.min(...go.map((q) => q.b.lo[c]))), hi = [0, 1, 2].map((c) => Math.max(...go.map((q) => q.b.hi[c]))); lines.push(`   ${m.kind}#${m.i} at ${m.s.x.toFixed(1)},${m.s.y.toFixed(1)},${m.s.z.toFixed(1)}: ${go.length} runs ${A.toFixed(2)} m2${go.some((q) => q.house) ? ' HOUSE' : ''} ${lo.map((v, c) => `${v.toFixed(1)}..${hi[c].toFixed(1)}`).join(' ')}`);
    for (const q of go) q.b.taken = true;
    if (!FIX) continue; changed = true;
    const g = G[m.kind], p = g.each?.[m.i] || g, hs = decode(p.house), P = [...hs.P], N = [...hs.N], K = hs.C ? [...hs.C] : null, T = [...hs.T];
    for (const q of go) { const at = new Map(); for (const n of q.b.f) { const [sq, fi] = F[n], sl = H.slices[sq]; gone.add(n); for (let k = 0; k < 3; k++) { const v = sl.T[fi + k], kk = sq * 1e6 + v; let w = at.get(kk); if (w === undefined) { at.set(kk, w = P.length / 3); const x = sl.P[v * 3] / 100 - m.s.x, z = sl.P[v * 3 + 2] / 100 - m.s.z, nx = sl.N[v * 3], nz = sl.N[v * 3 + 2]; P.push(x * m.c - z * m.d, sl.P[v * 3 + 1] / 100 - m.s.y, x * m.d + z * m.c); N.push(nx * m.c - nz * m.d, sl.N[v * 3 + 1], nx * m.d + nz * m.c); if (K) K.push(sl.C[v * 3], sl.C[v * 3 + 1], sl.C[v * 3 + 2]); } T.push(w); } } }
    const { each, ...bare } = p; g.each ||= []; while (g.each.length < M[m.kind].length) g.each.push(null); g.each[m.i] = { ...bare, house: encode({ P, N, C: K && Uint8Array.from(K), T }) };
  }
  console.log(`${name}: ${lines.length}${lines.length ? '\n' : ''}${lines.join('\n')}`);
  if (FIX && changed) {
    H.slices.forEach((sl) => { sl.keep = []; }); F.forEach(([q, i], n) => { if (!gone.has(n)) { const sl = H.slices[q]; sl.keep.push(sl.T[i], sl.T[i + 1], sl.T[i + 2]); } }); H.slices.forEach((sl) => { sl.T = sl.keep; delete sl.keep; }); H.slices = tidy(H.slices.filter((sl) => sl.T.length));
    const gm = /export const GUNS = (.*?);\n/s.exec(src); src = src.slice(0, gm.index) + `export const GUNS = ${JSON.stringify(G)};\n` + src.slice(gm.index + gm[0].length); const m = /(HULL_B64 = ["'`])([A-Za-z0-9+/=]+)/.exec(src); src = src.slice(0, m.index + m[1].length) + writeHull(H) + src.slice(m.index + m[0].length); fs.writeFileSync(file, src);
  }
}
