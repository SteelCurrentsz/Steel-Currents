// node build/barrels-left.mjs [nameHull ...] : lengths of barrel the cut left on her hull.
// A model draws some barrels in lengths; one the box missed hangs in the air
// when the gun trains or lifts. Every run of welded faces of her hull that
// lies along a gun's bore, slim and out ahead of its trunnions, is that gun's.
// FIX=1 gives it back, on the part that lifts, and puts the muzzle on its end.
//   GROW='["sec#0"]' guns whose barrels may come out longer for it (a rail lying along a bore looks the same: look first)
//   NOT='["main#1",...]' guns left alone
import fs from 'node:fs'; import { decode, encode } from './elevate-whole.mjs'; import { readHull, writeHull, tidy } from './heal-hull.mjs';
const DIR = new URL('../client/js/render/', import.meta.url), FIX = !!process.env.FIX, NOT = JSON.parse(process.env.NOT || '[]'), GROW = JSON.parse(process.env.GROW || '[]'), names = process.argv.length > 2 ? process.argv.slice(2) : fs.readdirSync(DIR).filter((f) => /Hull\.data\.js$/.test(f)).map((f) => f.slice(0, -8));
for (const name of names) {
  if (/^(yamato|satsuma2?)Hull$/.test(name) && FIX) continue;
  const file = new URL(`${name}.data.js`, DIR); let src = fs.readFileSync(file, 'utf8'); const take = (n) => { const m = new RegExp(`export const ${n} = (.*?);\\n`, 's').exec(src); try { return m && JSON.parse(m[1]); } catch { return null; } };
  const G = take('GUNS'), M = take('MOUNTS'), hm = /(HULL_B64 = ["'`])([A-Za-z0-9+/=]+)/.exec(src), H = hm && readHull(hm[2]); if (!G || !M || !H) continue;
  // First what one gun's cut took of another's barrels goes back on her hull, for its own gun to find.
  let changed = false; const lent = [];
  { const lanes = []; for (const [kind, seats] of Object.entries(M)) seats.forEach((s, i) => { const g = G[kind], p = g && (g.each?.[i] || g); if (!p?.muzzles?.length || !p.trunnion || !p.guns) return; const yaw = (s.rest || 0) + (p.yaw || 0); lanes.push({ kind, i, s, p, c: Math.cos(yaw), d: Math.sin(yaw) }); });
    for (const [kind, seats] of Object.entries(M)) seats.forEach((s, i) => {
      const g = G[kind], p = g && (g.each?.[i] || (seats.length === 1 ? g : null)); if (!p?.house) return; const near = lanes.filter((l) => (l.kind !== kind || l.i !== i) && Math.hypot(l.s.x - s.x, l.s.z - s.z) < 26); if (!near.length) return;
      const hs = decode(p.house), yaw = (s.rest || 0) + (p.yaw || 0), c = Math.cos(yaw), d = Math.sin(yaw), U = [], at = new Map(), V = [], fd = (x) => { while (U[x] !== x) x = U[x] = U[U[x]]; return x; };
      for (let v = 0; v < hs.P.length / 3; v++) { const k = [0, 1, 2].map((q) => Math.round(hs.P[v * 3 + q] * 200)).join(); let n = at.get(k); if (n === undefined) { at.set(k, n = U.length); U.push(n); } V.push(n); } for (let t = 0; t < hs.T.length; t += 3) { const q = fd(V[hs.T[t]]); U[fd(V[hs.T[t + 1]])] = q; U[fd(V[hs.T[t + 2]])] = q; }
      const R2 = new Map(); for (let t = 0; t < hs.T.length; t += 3) { const r = fd(V[hs.T[t]]); let b = R2.get(r); if (!b) R2.set(r, b = []); b.push(t); }
      const world = (v) => [s.x + hs.P[v * 3] * c + hs.P[v * 3 + 2] * d, s.y + hs.P[v * 3 + 1], s.z - hs.P[v * 3] * d + hs.P[v * 3 + 2] * c], off = new Set();
      for (const b of R2.values()) { if (b.length > 1500) continue; const vs = [...new Set(b.flatMap((t) => [hs.T[t], hs.T[t + 1], hs.T[t + 2]]))].map(world);
        for (const l of near) { const a = Math.cos(l.p.pitch || 0), e = Math.sin(l.p.pitch || 0), lo = [1e9, 1e9, 1e9], hi = [-1e9, -1e9, -1e9]; for (const w of vs) { const x = w[0] - l.s.x, z = w[2] - l.s.z, y1 = w[1] - l.s.y - l.p.trunnion[1], z1 = x * l.d + z * l.c - l.p.trunnion[2]; [x * l.c - z * l.d - l.p.trunnion[0], y1 * a - z1 * e, y1 * e + z1 * a].forEach((q, j) => { lo[j] = Math.min(lo[j], q); hi[j] = Math.max(hi[j], q); }); }
          const L = hi[2] - lo[2], W = Math.max(hi[0] - lo[0], hi[1] - lo[1]), far = Math.max(...l.p.muzzles.map((m) => m[2])); if (L < 0.5 || W > 0.9 || L < 2.5 * W || lo[2] < 0.3 || lo[2] > far + 0.6) continue; if (!l.p.muzzles.some((q) => Math.abs((lo[0] + hi[0]) / 2 - q[0]) < 0.12 + W / 3 && Math.abs((lo[1] + hi[1]) / 2 - q[1]) < 0.12 + W / 3)) continue; b.forEach((t) => off.add(t)); lent.push(`   ${kind}#${i} had ${L.toFixed(1)} m of ${l.kind}#${l.i}'s barrel`); break; } }
      if (!off.size) return; changed = true; const q = { surface: 2, P: [], N: [], C: [], T: [] }, k = { P: [], N: [], C: hs.C ? [] : null, T: [] }, ka = new Map();
      for (let t = 0; t < hs.T.length; t += 3) for (let j = 0; j < 3; j++) { const v = hs.T[t + j]; if (off.has(t)) { q.P.push(...world(v).map((x) => Math.round(x * 100))); const n = [hs.N[v * 3], hs.N[v * 3 + 1], hs.N[v * 3 + 2]], sc = Math.max(...n.map(Math.abs)) > 1.5 ? 1 : 127; q.N.push(...[n[0] * c + n[2] * d, n[1], -n[0] * d + n[2] * c].map((x) => Math.max(-127, Math.min(127, Math.round(x * sc))))); q.C.push(...(hs.C ? [hs.C[v * 3], hs.C[v * 3 + 1], hs.C[v * 3 + 2]] : [0x25, 0x27, 0x2c])); q.T.push(q.T.length); } else { let w = ka.get(v); if (w === undefined) { ka.set(v, w = k.P.length / 3); for (let x = 0; x < 3; x++) { k.P.push(hs.P[v * 3 + x]); k.N.push(hs.N[v * 3 + x]); if (k.C) k.C.push(hs.C[v * 3 + x]); } } k.T.push(w); } }
      if (!k.T.length) return; H.slices.push(q); p.house = encode({ P: k.P, N: k.N, C: k.C && Uint8Array.from(k.C), T: k.T });
    }); }
  const F = [], id = new Map(), up = [], find = (i) => { while (up[i] !== i) i = up[i] = up[up[i]]; return i; };
  H.slices.forEach((sl, q) => { for (let i = 0; i < sl.T.length; i += 3) { const t = [], w = []; for (let k = 0; k < 3; k++) { const v = sl.T[i + k] * 3, kk = ((sl.P[v] + 32768) * 65536 + sl.P[v + 1] + 32768) * 65536 + sl.P[v + 2] + 32768; let n = id.get(kk); if (n === undefined) { id.set(kk, n = up.length); up.push(n); } w.push(n); t.push(sl.P[v] / 100, sl.P[v + 1] / 100, sl.P[v + 2] / 100); } up[find(w[1])] = find(w[0]); up[find(w[2])] = find(w[0]); F.push([q, i, t, w[0]]); } });
  const runs = new Map(); F.forEach((f, n) => { const r = find(f[3]); let b = runs.get(r); if (!b) runs.set(r, b = { f: [], lo: [1e9, 1e9, 1e9], hi: [-1e9, -1e9, -1e9] }); b.f.push(n); for (let k = 0; k < 9; k++) { b.lo[k % 3] = Math.min(b.lo[k % 3], f[2][k]); b.hi[k % 3] = Math.max(b.hi[k % 3], f[2][k]); } });
  const lines = [...lent], gone = new Set();
  for (const [kind, seats] of Object.entries(M)) seats.forEach((s, i) => {
    const g = G[kind], p = g && (g.each?.[i] || g); if (!p?.muzzles?.length || !p.trunnion || !p.guns || NOT.includes(`${kind}#${i}`)) return;
    const yaw = (s.rest || 0) + (p.yaw || 0), c = Math.cos(yaw), d = Math.sin(yaw), a = Math.cos(p.pitch || 0), b0 = Math.sin(p.pitch || 0);
    // A point of hers in the lifting part's own frame.
    const own = (x, y, z) => { x -= s.x; y -= s.y; z -= s.z; const X = x * c - z * d, Z = x * d + z * c, x1 = X - p.trunnion[0], y1 = y - p.trunnion[1], z1 = Z - p.trunnion[2]; return [x1, y1 * a - z1 * b0, y1 * b0 + z1 * a]; };
    const far = Math.max(...p.muzzles.map((m) => m[2])), R = Math.hypot(...p.trunnion) + far + 14, mine = [];
    for (const b of runs.values()) {
      if (b.gone || b.lo[0] > s.x + R || b.hi[0] < s.x - R || b.lo[2] > s.z + R || b.hi[2] < s.z - R || b.f.length > 4000 || b.lo[1] > s.y + 12 || b.hi[1] < s.y - 3) continue;
      const lo = [1e9, 1e9, 1e9], hi = [-1e9, -1e9, -1e9]; for (const n of b.f) for (let k = 0; k < 9; k += 3) own(F[n][2][k], F[n][2][k + 1], F[n][2][k + 2]).forEach((v, j) => { lo[j] = Math.min(lo[j], v); hi[j] = Math.max(hi[j], v); });
      const L = hi[2] - lo[2], W = Math.max(hi[0] - lo[0], hi[1] - lo[1]), cx = (lo[0] + hi[0]) / 2, cy = (lo[1] + hi[1]) / 2; if (L < 0.5 || W > 0.9 || L < 2.5 * W || lo[2] < 0.3) continue;
      const m = p.muzzles.findIndex((q) => Math.abs(cx - q[0]) < 0.16 + W / 2 && Math.abs(cy - q[1]) < 0.16 + W / 2); if (m < 0) continue; mine.push({ b, m, lo, hi, L, W });
    }
    // And of her gunhouse, whose barrel lengths would stay level as the rest rose.
    const hs = decode(p.house); { const U = [], at = new Map(), fd = (i) => { while (U[i] !== i) i = U[i] = U[U[i]]; return i; }, V = []; for (let v = 0; v < hs.P.length / 3; v++) { const k = [0, 1, 2].map((q) => Math.round(hs.P[v * 3 + q] * 200)).join(); let n = at.get(k); if (n === undefined) { at.set(k, n = U.length); U.push(n); } V.push(n); } for (let t = 0; t < hs.T.length; t += 3) { const q = fd(V[hs.T[t]]); U[fd(V[hs.T[t + 1]])] = q; U[fd(V[hs.T[t + 2]])] = q; }
      const R2 = new Map(); for (let t = 0; t < hs.T.length; t += 3) { const r = fd(V[hs.T[t]]); let b = R2.get(r); if (!b) R2.set(r, b = { h: [], lo: [1e9, 1e9, 1e9], hi: [-1e9, -1e9, -1e9] }); b.h.push(t); for (let k = 0; k < 3; k++) { const v = hs.T[t + k] * 3, y1 = hs.P[v + 1] - p.trunnion[1], z1 = hs.P[v + 2] - p.trunnion[2]; [hs.P[v] - p.trunnion[0], y1 * a - z1 * b0, y1 * b0 + z1 * a].forEach((w, j) => { b.lo[j] = Math.min(b.lo[j], w); b.hi[j] = Math.max(b.hi[j], w); }); } }
      for (const b of R2.values()) { const { lo, hi } = b, L = hi[2] - lo[2], W = Math.max(hi[0] - lo[0], hi[1] - lo[1]), cx = (lo[0] + hi[0]) / 2, cy = (lo[1] + hi[1]) / 2; if (L < 0.5 || W > 0.9 || L < 2.5 * W || lo[2] < 0.3) continue; const m = p.muzzles.findIndex((q) => Math.abs(cx - q[0]) < 0.12 + W / 3 && Math.abs(cy - q[1]) < 0.12 + W / 3); if (m >= 0) mine.push({ b, m, lo, hi, L, W, own: true }); } }
    // In lengths end to end from the gun on out.
    const end = p.muzzles.map((q) => q[2]); const go = []; for (let again = true; again;) { again = false; for (const q of mine) if (!q.go && q.lo[2] < end[q.m] + 0.6 && (q.hi[2] < end[q.m] + 0.12 || GROW.includes(`${kind}#${i}`))) { q.go = true; go.push(q); if (q.hi[2] > end[q.m]) end[q.m] = q.hi[2]; again = true; } }
    if (!go.length) return; const grown = Math.max(...end.map((e, j) => e - p.muzzles[j][2]));
    lines.push(`   ${kind}#${i} at ${s.x.toFixed(1)},${s.y.toFixed(1)},${s.z.toFixed(1)}: ${go.filter((q) => !q.own).length} runs of hers and ${go.filter((q) => q.own).length} of the gunhouse on ${p.muzzles.length} barrels, longest ${Math.max(...go.map((q) => q.L)).toFixed(1)} m, ${Math.max(...go.map((q) => q.W)).toFixed(2)} m across, muzzle ${grown > 0.05 ? `${grown.toFixed(1)} m further out (reach ${s.reach} -> ${(+s.reach + grown).toFixed(2)})` : 'as it was'}`);
    if (!FIX) return; changed = true;
    const m = decode(p.guns), P = [...m.P], N = [...m.N], K = m.C ? [...m.C] : null, T = [...m.T];
    const level = new Set();
    for (const q of go) if (q.own) { const at = new Map(); for (const t of q.b.h) { level.add(t); for (let k = 0; k < 3; k++) { const v = hs.T[t + k]; let w = at.get(v); if (w === undefined) { at.set(v, w = P.length / 3); const y1 = hs.P[v * 3 + 1] - p.trunnion[1], z1 = hs.P[v * 3 + 2] - p.trunnion[2], ny = hs.N[v * 3 + 1], nz = hs.N[v * 3 + 2]; P.push(hs.P[v * 3] - p.trunnion[0], y1 * a - z1 * b0, y1 * b0 + z1 * a); N.push(hs.N[v * 3], ny * a - nz * b0, ny * b0 + nz * a); if (K) K.push(hs.C[v * 3], hs.C[v * 3 + 1], hs.C[v * 3 + 2]); } T.push(w); } } }
    for (const q of go) if (!q.own) { q.b.gone = true; const at = new Map(); for (const n of q.b.f) { const [sq, fi] = F[n], sl = H.slices[sq]; gone.add(n); for (let k = 0; k < 3; k++) { const v = sl.T[fi + k], kk = sq * 1e6 + v; let w = at.get(kk); if (w === undefined) { at.set(kk, w = P.length / 3); P.push(...own(sl.P[v * 3] / 100, sl.P[v * 3 + 1] / 100, sl.P[v * 3 + 2] / 100)); const nx = sl.N[v * 3], ny = sl.N[v * 3 + 1], nz = sl.N[v * 3 + 2], X = nx * c - nz * d, Z = nx * d + nz * c; N.push(X, ny * a - Z * b0, ny * b0 + Z * a); if (K) K.push(sl.C[v * 3], sl.C[v * 3 + 1], sl.C[v * 3 + 2]); } T.push(w); } } }
    const { each, ...bare } = p; if (level.size) { const at = new Map(), q = { P: [], N: [], C: hs.C ? [] : null, T: [] }; for (let t = 0; t < hs.T.length; t += 3) if (!level.has(t)) for (let k = 0; k < 3; k++) { const v = hs.T[t + k]; let w = at.get(v); if (w === undefined) { at.set(v, w = q.P.length / 3); for (let j = 0; j < 3; j++) { q.P.push(hs.P[v * 3 + j]); q.N.push(hs.N[v * 3 + j]); if (q.C) q.C.push(hs.C[v * 3 + j]); } } q.T.push(w); } bare.house = encode({ P: q.P, N: q.N, C: q.C && Uint8Array.from(q.C), T: q.T }); }
    const top = Math.max(...end), muzzles = p.muzzles.map((q, j) => [q[0], q[1], +(top - end[j] < 0.6 ? end[j] : top).toFixed(3)]); g.each ||= []; while (g.each.length < seats.length) g.each.push(null); g.each[i] = { ...bare, muzzles, guns: encode({ P, N, C: K && Uint8Array.from(K), T }) }; if (grown > 0.05) s.reach = +(+s.reach + grown).toFixed(2);
  });
  if (lines.length) console.log(`${name}: ${lines.length}\n${lines.join('\n')}`);
  if (FIX && changed) {
    H.slices.forEach((sl) => { sl.keep = []; }); F.forEach(([q, i], n) => { if (!gone.has(n)) { const sl = H.slices[q]; sl.keep.push(sl.T[i], sl.T[i + 1], sl.T[i + 2]); } }); H.slices.forEach((sl) => { sl.T = sl.keep; delete sl.keep; }); H.slices = tidy(H.slices.filter((sl) => sl.T.length));
    for (const [n, v] of [['GUNS', G], ['MOUNTS', M]]) { const gm = new RegExp(`export const ${n} = (.*?);\\n`, 's').exec(src); src = src.slice(0, gm.index) + `export const ${n} = ${JSON.stringify(v)};\n` + src.slice(gm.index + gm[0].length); }
    const m = /(HULL_B64 = ["'`])([A-Za-z0-9+/=]+)/.exec(src); src = src.slice(0, m.index + m[1].length) + writeHull(H) + src.slice(m.index + m[0].length); fs.writeFileSync(file, src);
  }
}
