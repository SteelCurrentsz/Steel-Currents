// node build/strays.mjs [nameHull ...] : bits cut in with a gun that aren't its own.
// A mounting is cut out of her model by a box, and what else stood in the box
// (a scuttle off the deckhouse behind it, a rail end) goes round with the gun
// when it trains. This finds the pieces of every cut mounting that touch
// nothing of it (NEAR, 0.2 m). FIX=1 takes them off the gun
// and stands them back on her where the model had them, if they touch her
// there or stand low or well clear of it; what would hang in the air is let go.
import fs from 'node:fs'; import { decode, encode } from './elevate-whole.mjs'; import { readHull, writeHull, tidy } from './heal-hull.mjs';
const DIR = new URL('../client/js/render/', import.meta.url), NEAR = Number(process.env.NEAR || 0.2), FIX = !!process.env.FIX, C = NEAR / 2;
const names = process.argv.length > 2 ? process.argv.slice(2) : fs.readdirSync(DIR).filter((f) => /Hull\.data\.js$/.test(f)).map((f) => f.slice(0, -8));
const cell = (x, y, z) => ((Math.floor(x / C) + 4096) * 8192 + Math.floor(y / C) + 4096) * 8192 + Math.floor(z / C) + 4096;
function* felt(t) { const m = Math.max(1, Math.min(300, Math.ceil(Math.max(Math.hypot(t[0] - t[3], t[1] - t[4], t[2] - t[5]), Math.hypot(t[3] - t[6], t[4] - t[7], t[5] - t[8]), Math.hypot(t[6] - t[0], t[7] - t[1], t[8] - t[2])) / (C * 0.8)))); for (let u = 0; u <= m; u++) for (let v = 0; u + v <= m; v++) { const p = u / m, q = v / m, r = 1 - p - q; yield cell(t[0] * p + t[3] * q + t[6] * r, t[1] * p + t[4] * q + t[7] * r, t[2] * p + t[5] * q + t[8] * r); } }
const tri = (m, i) => { const t = []; for (let k = 0; k < 3; k++) for (let c = 0; c < 3; c++) t.push(m.P[m.T[i * 3 + k] * 3 + c]); return t; };
// A length of barrel drawn apart from the rest of it (the Hyuga's muzzle halves) is no stray.
const onBore = (b, p) => { const a = Math.cos(p.pitch || 0), d = Math.sin(p.pitch || 0), x = (b.lo[0] + b.hi[0]) / 2, y = (b.lo[1] + b.hi[1]) / 2 - p.trunnion[1], z = (b.lo[2] + b.hi[2]) / 2 - p.trunnion[2]; return z > 0 && p.muzzles.some((m) => Math.hypot(x - p.trunnion[0] - m[0], y * a - z * d - m[1]) < 0.3 && y * d + z * a < m[2] + 0.5); };
export function strays(house, guns, trunnion, pitch) {
  const cells = new Map(), parts = [[house, 'house']]; if (guns) parts.push([guns, 'guns']); const faces = [];
  const ca = Math.cos(pitch || 0), sa = Math.sin(pitch || 0);
  for (const [m, n] of parts) for (let i = 0; i < m.T.length / 3; i++) { let t = tri(m, i); if (n === 'guns') { const q = []; for (let k = 0; k < 9; k += 3) { const y = t[k + 1], z = t[k + 2]; q.push(t[k] + trunnion[0], y * ca + z * sa + trunnion[1], -y * sa + z * ca + trunnion[2]); } t = q; } const f = faces.push({ n, i, t }) - 1; for (const k of felt(t)) { const l = cells.get(k); if (l === undefined) cells.set(k, [f]); else if (l[l.length - 1] !== f) l.push(f); } }
  const up = faces.map((_, i) => i), find = (i) => { while (up[i] !== i) i = up[i] = up[up[i]]; return i; };
  for (const [k, l] of cells) { for (const f of l) up[find(f)] = find(l[0]); for (let x = -1; x <= 1; x++) for (let y = -1; y <= 1; y++) for (let z = -1; z <= 1; z++) { const q = cells.get(k + (x * 8192 + y) * 8192 + z); if (q) up[find(q[0])] = find(l[0]); } }
  const by = new Map(); faces.forEach((f, i) => { const r = find(i); let b = by.get(r); if (!b) by.set(r, b = { f: [], area: 0, lo: [1e9, 1e9, 1e9], hi: [-1e9, -1e9, -1e9] }); b.f.push(i); const t = f.t, u = [t[3] - t[0], t[4] - t[1], t[5] - t[2]], w = [t[6] - t[0], t[7] - t[1], t[8] - t[2]]; b.area += Math.hypot(u[1] * w[2] - u[2] * w[1], u[2] * w[0] - u[0] * w[2], u[0] * w[1] - u[1] * w[0]) / 2; for (let k = 0; k < 9; k++) { b.lo[k % 3] = Math.min(b.lo[k % 3], t[k]); b.hi[k % 3] = Math.max(b.hi[k % 3], t[k]); } });
  const L = [...by.values()].sort((a, b) => b.area - a.area), body = L[0], plan = new Set(), flat = (k) => Math.floor(k / 8192 / 8192) * 8192 + (k % 8192);
  // Beside the gun, not over or under some part of it: looked at from above, clear of everything else it is made of.
  // (What stands low under her barrels, out ahead of the gunhouse, is under no part that would carry it: for that the barrels don't count.)
  const planH = new Set(), top = (trunnion?.[1] ?? 1e9) - 0.45;
  if (L.length > 1) for (const b of L) if (b === body || b.area > 0.1 * body.area) for (const f of b.f) for (const k of felt(faces[f].t)) { const q = flat(k); plan.add(q); if (faces[f].n === 'house') planH.add(q); }
  let reach = 0; for (const f of body.f) if (faces[f].n === 'house') { const t = faces[f].t; for (let k = 0; k < 9; k += 3) reach = Math.max(reach, Math.hypot(t[k], t[k + 2])); }
  for (const b of L.slice(1)) { b.out = Math.hypot((b.lo[0] + b.hi[0]) / 2, (b.lo[2] + b.hi[2]) / 2) > 1.15 * reach; const pl = b.hi[1] < top ? planH : plan; b.beside = b.area <= 0.1 * body.area && !b.f.some((f) => { for (const k of felt(faces[f].t)) { const q = flat(k); for (let x = -2; x <= 2; x++) for (let z = -2; z <= 2; z++) if (pl.has(q + x * 8192 + z)) return true; } return false; }); }
  for (const b of L) b.f = b.f.map((i) => faces[i]);
  return L.slice(1).filter((b) => b.beside);
}
if (process.argv[1]?.endsWith('strays.mjs')) for (const name of names) {
  if (/^(yamato|satsuma2?)Hull$/.test(name) && FIX) { console.log(name, 'left alone'); continue; }
  const file = new URL(`${name}.data.js`, DIR); let src = fs.readFileSync(file, 'utf8'); const take = (n) => { const m = new RegExp(`export const ${n} = (.*?);\\n`, 's').exec(src); try { return m && JSON.parse(m[1]); } catch { return null; } };
  const G = take('GUNS'), M = take('MOUNTS'); if (!G || !M) { console.log(name, 'no guns to read'); continue; }
  const hm = /(HULL_B64 = ["'`])([A-Za-z0-9+/=]+)/.exec(src), H = hm && readHull(hm[2]); let on = null; const lines = []; let changed = false;
  const hers = () => { if (on) return on; on = new Set(); for (const s of H?.slices || []) for (let i = 0; i < s.T.length; i += 3) { const t = []; for (let k = 0; k < 3; k++) for (let c = 0; c < 3; c++) t.push(s.P[s.T[i + k] * 3 + c] / 100); for (const k of felt(t)) on.add(k); } return on; };
  for (const [kind, g] of Object.entries(G)) for (let e = -1; e < (g.each?.length || 0); e++) {
    const p = e < 0 ? g : g.each[e]; if (!p?.house) continue; const house = decode(p.house), guns = p.guns ? decode(p.guns) : null, L = strays(house, guns, p.trunnion || [0, 0, 0], p.pitch || 0).filter((b) => !(p.muzzles && p.guns && p.trunnion && onBore(b, p))); if (!L.length) continue;
    const seats = (M[kind] || []).filter((_, i) => (e < 0 ? !g.each?.[i] : i === e)), away = { house: new Set(), guns: new Set() };
    // The seat the piece was cut from: the one where most of its strays touch her.
    const stand = (s) => { const yaw = (s.rest || 0) + (p.yaw || 0), c = Math.cos(yaw), d = Math.sin(yaw); return { c, d, put: (t) => { const q = []; for (let k = 0; k < 9; k += 3) q.push(s.x + t[k] * c + t[k + 2] * d, s.y + t[k + 1], s.z - t[k] * d + t[k + 2] * c); return q; } }; };
    const touches = (b, s) => b.f.some((f) => { for (const k of felt(stand(s).put(f.t))) for (let x = -1; x <= 1; x++) for (let y = -1; y <= 1; y++) for (let z = -1; z <= 1; z++) if (hers().has(k + (x * 8192 + y) * 8192 + z)) return true; return false; });
    let s = null, most = -1; if (H) for (const q of seats) { const n = L.filter((b) => touches(b, q)).length; if (n > most) { most = n; s = q; } }
    for (const b of L) {
      const size = Math.max(...b.hi.map((v, c) => v - b.lo[c])), near = s && (touches(b, s) || (size > 0.45 && seats.length === 1 && (b.lo[1] < 0.8 || b.out))), fate = near ? 'hers' : size <= 0.45 ? 'loose' : 'stays';
      if (FIX && (fate === 'hers' || fate === 'loose')) {
        for (const f of b.f) away[f.n].add(f.i); changed = true;
        if (fate === 'hers') { const { c, d, put } = stand(s), q = { surface: 2, P: [], N: [], C: [], T: [] }; for (const f of b.f) { const m = f.n === 'house' ? house : guns, t = put(f.t); for (let k = 0; k < 3; k++) { const v = m.T[f.i * 3 + k]; q.P.push(...t.slice(k * 3, k * 3 + 3).map((x) => Math.round(x * 100))); const n = [m.N[v * 3], m.N[v * 3 + 1], m.N[v * 3 + 2]]; q.N.push(...[n[0] * c + n[2] * d, n[1], -n[0] * d + n[2] * c].map((x) => Math.round(x * 127))); q.C.push(...(m.C ? [m.C[v * 3], m.C[v * 3 + 1], m.C[v * 3 + 2]] : [0x25, 0x27, 0x2c])); q.T.push(q.T.length); } } let into = H.slices.findLast((x) => x.surface === 2 && x.P.length / 3 + q.P.length / 3 < 65000 && x.mine); if (!into) H.slices.push(into = { surface: 2, P: [], N: [], C: [], T: [], mine: 1 }); const at = into.P.length / 3; into.P.push(...q.P); into.N.push(...q.N); into.C.push(...q.C); into.T.push(...q.T.map((v) => v + at)); }
      }
      lines.push(`   ${fate}: ${kind}${e < 0 ? '' : `#${e}`} ${b.f.length} faces ${size.toFixed(2)} m at ${b.lo.map((v, c) => ((v + b.hi[c]) / 2).toFixed(1)).join(',')} of ${seats.length} seats${s ? ` (${s.x.toFixed(1)},${s.y.toFixed(1)},${s.z.toFixed(1)})` : ''}`);
    }
    if (FIX) for (const [n, m] of [['house', house], ['guns', guns]]) if (m && away[n].size) { const T = [], P = [], N = [], K = m.C ? [] : null, at = new Map(); for (let i = 0; i < m.T.length / 3; i++) if (!away[n].has(i)) for (let k = 0; k < 3; k++) { const v = m.T[i * 3 + k]; let q = at.get(v); if (q === undefined) { at.set(v, q = P.length / 3); for (let c = 0; c < 3; c++) { P.push(m.P[v * 3 + c]); N.push(m.N[v * 3 + c]); if (K) K.push(m.C[v * 3 + c]); } } T.push(q); } if (T.length) p[n] = encode({ P, N, C: K && Uint8Array.from(K), T }); }
  }
  console.log(`${name}: ${lines.length}${lines.length ? '\n' : ''}${lines.slice(0, 200).join('\n')}`);
  if (FIX && changed) { const gm = /export const GUNS = (.*?);\n/s.exec(src); src = src.slice(0, gm.index) + `export const GUNS = ${JSON.stringify(G)};\n` + src.slice(gm.index + gm[0].length); H.slices = tidy(H.slices); const m = /(HULL_B64 = ["'`])([A-Za-z0-9+/=]+)/.exec(src); src = src.slice(0, m.index + m[1].length) + writeHull(H) + src.slice(m.index + m[0].length); fs.writeFileSync(file, src); }
}
