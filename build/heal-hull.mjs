// node build/heal-hull.mjs <ship data name>... : closes the hairlines in a ship's packed hull.
//
// A model's plates meet on corners of their own: one plate's edge runs past a
// corner of the next that it has no corner for, and packed to the centimetre the two
// edges are no longer one line. The slit between them is a hair wide, and
// from any distance the graphics card finds it, a pixel at a time, and draws
// what is behind: her bulkheads, or the sea on her far side. This works on the
// data as it is shipped (client/js/render/<name>Hull.data.js, HULL_B64), so
// nothing about her is built again: every open edge takes each open corner
// lying within TOL of it as a corner of its own, and open corners within SNAP
// of each other are made one. Nothing moves further than that.
//   TOL=3 SNAP=2 LONG=1500 (centimetres; an edge longer than LONG is left: the
//   Ford's deck sides, 170 m in one face, were cut into a million)  DRY=1 only counts
import fs from 'node:fs';
const TOL = Number(process.env.TOL || 3), SNAP = Number(process.env.SNAP || 2), LONG = Number(process.env.LONG || 1500), DRY = !!process.env.DRY;
const B = 32768, keyOf = (x, y, z) => ((x + B) * 65536 + (y + B)) * 65536 + (z + B);

export function readHull(b64) {
  const b = Buffer.from(b64, 'base64'); let p = 0; const head = b.readUInt32LE(p); p += 4;
  if (!(head & 0x40000000)) return null;
  const surfaced = (head & 0x80000000) !== 0, slices = [];
  for (let i = 0; i < (head & 0x3fffffff); i++) {
    const nv = b.readUInt32LE(p), nt = b.readUInt32LE(p + 4); p += 8; let surface = 0; if (surfaced) { surface = b.readUInt32LE(p); p += 4; }
    const P = [], N = [], C = [], T = [];
    for (let k = 0; k < nv * 3; k++, p += 2) P.push(b.readInt16LE(p));
    for (let k = 0; k < nv * 3; k++, p++) N.push(b.readInt8(p));
    for (let k = 0; k < nv * 3; k++, p++) C.push(b[p]);
    if (p % 2) p++;
    for (let k = 0; k < nt * 3; k++, p += 2) T.push(b.readUInt16LE(p));
    slices.push({ surface, P, N, C, T });
  }
  return { surfaced, slices };
}
export function writeHull({ surfaced, slices }) {
  const out = [], u32 = (v) => { const q = Buffer.alloc(4); q.writeUInt32LE(v >>> 0); out.push(q); }; let at = 4;
  u32((slices.length | 0x40000000 | (surfaced ? 0x80000000 : 0)) >>> 0);
  for (const s of slices) {
    const nv = s.P.length / 3; if (nv > 65535) throw new Error('a slice past 65,535 corners');
    u32(nv); u32(s.T.length / 3); at += 8; if (surfaced) { u32(s.surface); at += 4; }
    out.push(Buffer.from(Int16Array.from(s.P).buffer), Buffer.from(Int8Array.from(s.N).buffer), Buffer.from(Uint8Array.from(s.C).buffer)); at += nv * 12;
    if (at % 2) { out.push(Buffer.alloc(1)); at++; }
    out.push(Buffer.from(Uint16Array.from(s.T).buffer)); at += s.T.length * 2;
  }
  return Buffer.concat(out).toString('base64');
}

/** Every edge only one face has, and the corners on them, over all her slices at once. */
function openOf(slices) {
  const id = new Map(), at = [], E = new Map();
  const ids = slices.map((s) => { const r = new Int32Array(s.P.length / 3); for (let v = 0; v < r.length; v++) { const k = keyOf(s.P[v * 3], s.P[v * 3 + 1], s.P[v * 3 + 2]); let i = id.get(k); if (i === undefined) { id.set(k, i = at.length); at.push([s.P[v * 3], s.P[v * 3 + 1], s.P[v * 3 + 2]]); } r[v] = i; } return r; });
  const M = at.length, ek = (a, b) => (a < b ? a * M + b : b * M + a);
  slices.forEach((s, q) => { const r = ids[q]; for (let i = 0; i < s.T.length; i += 3) { const a = r[s.T[i]], b = r[s.T[i + 1]], c = r[s.T[i + 2]]; if (a === b || b === c || a === c) continue; for (const k of [ek(a, b), ek(b, c), ek(c, a)]) E.set(k, (E.get(k) || 0) + 1); } });
  const corners = new Set(); let n = 0;
  for (const [k, c] of E) if (c === 1) { n++; corners.add(Math.floor(k / M)); corners.add(k % M); }
  return { ids, at, corners, n, isOpen: (a, b) => E.get(ek(a, b)) === 1 };
}
const CELL = 20;
function filed(at, corners) {
  const G = new Map(); for (const i of corners) { const k = keyOf(...at[i].map((v) => Math.floor(v / CELL))); let l = G.get(k); if (!l) G.set(k, l = []); l.push(i); }
  return (lo, hi) => { const out = []; for (let x = Math.floor(lo[0] / CELL); x <= Math.floor(hi[0] / CELL); x++) for (let y = Math.floor(lo[1] / CELL); y <= Math.floor(hi[1] / CELL); y++) for (let z = Math.floor(lo[2] / CELL); z <= Math.floor(hi[2] / CELL); z++) { const l = G.get(keyOf(x, y, z)); if (l) for (const i of l) out.push(i); } return out; };
}
/** What is filed within `tol` of a line from p along d, a cell's length at a time. */
function along(near, p, d, L, tol) {
  const n = Math.max(1, Math.ceil(L / CELL)); if (n === 1) return near(p.map((x, c) => Math.min(x, x + d[c]) - tol), p.map((x, c) => Math.max(x, x + d[c]) + tol));
  const out = new Set(); for (let i = 0; i < n; i++) for (const j of near(p.map((x, c) => Math.min(x + d[c] * i / n, x + d[c] * (i + 1) / n) - tol), p.map((x, c) => Math.max(x + d[c] * i / n, x + d[c] * (i + 1) / n) + tol))) out.add(j);
  return out;
}
const cross = (a, b, c) => { const u = [b[0] - a[0], b[1] - a[1], b[2] - a[2]], w = [c[0] - a[0], c[1] - a[1], c[2] - a[2]]; return [u[1] * w[2] - u[2] * w[1], u[2] * w[0] - u[0] * w[2], u[0] * w[1] - u[1] * w[0]]; };

export function heal(slices, { tol = TOL, snap = SNAP } = {}) {
  const stats = { open: 0, merged: 0, shared: 0, left: 0 };
  { // Open corners a hair apart made one.
    const O = openOf(slices), near = filed(O.at, O.corners), to = new Map(), ties = new Set(); stats.open = O.n;
    slices.forEach((s, q) => { for (let i = 0; i < s.T.length; i += 3) for (let k = 0; k < 3; k++) { const a = O.ids[q][s.T[i + k]], b = O.ids[q][s.T[i + (k + 1) % 3]]; if (O.corners.has(a) && O.corners.has(b)) { ties.add(a * O.at.length + b); ties.add(b * O.at.length + a); } } });
    for (const i of O.corners) { if (to.has(i)) continue; const p = O.at[i]; to.set(i, i);
      for (const j of near(p.map((v) => v - snap), p.map((v) => v + snap))) if (j !== i && !to.has(j) && !ties.has(i * O.at.length + j) && Math.hypot(...O.at[j].map((v, c) => v - p[c])) <= snap) { to.set(j, i); stats.merged++; } }
    slices.forEach((s, q) => { const r = O.ids[q]; for (let v = 0; v < r.length; v++) { const t = to.get(r[v]); if (t !== undefined && t !== r[v]) for (let c = 0; c < 3; c++) s.P[v * 3 + c] = O.at[t][c]; } });
  }
  for (let pass = 0; pass < 6; pass++) {
    const O = openOf(slices), near = filed(O.at, O.corners); let here = 0;
    slices.forEach((s, q) => {
      const r = [...O.ids[q]], T = [];
      for (let i = 0; i < s.T.length; i += 3) {
        const v0 = [s.T[i], s.T[i + 1], s.T[i + 2]], w0 = v0.map((v) => r[v]);
        if (w0[0] === w0[1] || w0[1] === w0[2] || w0[0] === w0[2]) continue;
        const todo = [{ v: v0, open: [0, 1, 2].map((k) => O.isOpen(w0[k], w0[(k + 1) % 3])) }];
        while (todo.length) {
          const f = todo.pop(), w = f.v.map((v) => r[v]); let hit = null;
          for (let k = 0; k < 3 && !hit; k++) {
            if (!f.open[k]) continue;
            const p = O.at[w[k]], b = O.at[w[(k + 1) % 3]], o = O.at[w[(k + 2) % 3]], d = b.map((x, c) => x - p[c]), L = Math.hypot(...d); if (L < 3 || L > LONG) continue;
            let bs = 2, best = -1;
            for (const j of along(near, p, d, L, tol)) {
              if (w.includes(j)) continue; const u = O.at[j], t = u.reduce((h, x, c) => h + (x - p[c]) * d[c], 0) / (L * L);
              if (t * L < 1 || (1 - t) * L < 1 || t >= bs || Math.hypot(...u.map((x, c) => x - p[c] - d[c] * t)) > Math.min(tol, t * L, (1 - t) * L)) continue;
              // (Always nearer the far end than the last one was, or it goes round for ever.)
              if (Math.hypot(...u.map((x, c) => x - b[c])) >= L) continue;
              // Not one that would turn a sliver of a face inside out.
              const n = cross(p, b, o), n1 = cross(p, u, o), n2 = cross(u, b, o), g = Math.hypot(...n) || 1, dot = (m) => m.reduce((h, x, c) => h + x * n[c], 0) / g;
              if (dot(n1) < 0.2 * Math.hypot(...n1) || dot(n2) < 0.2 * Math.hypot(...n2)) continue;
              bs = t; best = j;
            }
            if (best >= 0) hit = { k, j: best, t: bs };
          }
          if (!hit) { T.push(...f.v); continue; }
          const { k, j, t } = hit, a = f.v[k], b = f.v[(k + 1) % 3], c = f.v[(k + 2) % 3], n = s.P.length / 3;
          s.P.push(...O.at[j]); r.push(j); const nn = [0, 1, 2].map((h) => s.N[a * 3 + h] * (1 - t) + s.N[b * 3 + h] * t), l = Math.hypot(...nn) || 1;
          s.N.push(...nn.map((x) => Math.round(x / l * 127))); s.C.push(...s.C.slice(a * 3, a * 3 + 3)); here++;
          todo.push({ v: [a, n, c], open: [false, false, f.open[(k + 2) % 3]] }, { v: [n, b, c], open: [true, f.open[(k + 1) % 3], false] });
        }
      }
      s.T = T;
    });
    stats.shared += here; if (!here) break;
  }
  stats.left = openOf(slices).n;
  return stats;
}

/** Corners no face stands on any more let go, and a slice grown past what its indices can count cut in two. */
export function tidy(slices) {
  const out = [];
  for (const s of slices) {
    const parts = []; let q = null;
    for (let i = 0; i < s.T.length; i += 3) {
      if (!q || q.P.length / 3 > 65000) parts.push(q = { surface: s.surface, P: [], N: [], C: [], T: [], at: new Map() });
      for (let k = 0; k < 3; k++) { const v = s.T[i + k]; let n = q.at.get(v); if (n === undefined) { q.at.set(v, n = q.P.length / 3); for (let c = 0; c < 3; c++) { q.P.push(s.P[v * 3 + c]); q.N.push(s.N[v * 3 + c]); q.C.push(s.C[v * 3 + c]); } } q.T.push(n); }
    }
    out.push(...parts.map(({ at, ...r }) => r));
  }
  return out;
}

if (process.argv[1]?.endsWith('heal-hull.mjs')) for (const name of process.argv.slice(2)) {
  const file = new URL(`../client/js/render/${name}.data.js`, import.meta.url), src = fs.readFileSync(file, 'utf8');
  if (/donotredo/.test(src.slice(0, 2000)) || /^(yamato|satsuma2?)Hull$/.test(name)) { console.log(name, 'left alone'); continue; }
  const m = /(HULL_B64 = ["'`])([A-Za-z0-9+/=]+)/.exec(src); if (!m) { console.log(name, 'no HULL_B64'); continue; }
  const H = readHull(m[2]); if (!H) { console.log(name, 'not compact'); continue; }
  if (writeHull(H) !== m[2]) { console.log(name, 'does not write back as read'); continue; }
  const n0 = H.slices.reduce((s, q) => s + q.T.length / 3, 0), st = heal(H.slices), n1 = H.slices.reduce((s, q) => s + q.T.length / 3, 0);
  console.log(name, `${n0} faces -> ${n1}; open edges ${st.open} -> ${st.left}; ${st.merged} corners made one, ${st.shared} shared`);
  H.slices = tidy(H.slices);
  if (!DRY) fs.writeFileSync(file, src.slice(0, m.index + m[1].length) + writeHull(H) + src.slice(m.index + m[0].length));
}
