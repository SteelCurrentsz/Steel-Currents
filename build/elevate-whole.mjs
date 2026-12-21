// Barrels that elevate, for mountings cut `whole` (Dec 2026).
//
// kriss-hull cuts most light guns, and some secondaries and main turrets,
// `whole`: one piece with no barrels of their own, so in the game they never
// rose off the level, and where the model drew them trained the other way
// round (the Takao's 25 mm triples) they fired out of their breeches. This
// finds a whole piece's barrels off its own faces and makes it a mounting
// like any other: the piece turned about its pivot until its barrels look
// along +Z, and the barrels (with whatever lies round them: jackets, flash
// hiders, blast bags, receivers) split off into a cradle on a trunnion at the
// pitch the model drew them, muzzles at their ends.
//
//   node build/elevate-whole.mjs <ship> [kind ...]     # rewrite her GUNS
//   DRY=1 node build/elevate-whole.mjs <ship>           # only say what it would do
//
// A piece is read as runs of welded faces. A barrel is a run that is long
// and slim; the barrels are the biggest set of such runs lying parallel that
// reaches the front of the piece. A piece in which none is found is left
// whole (and said so).
import { readFileSync, writeFileSync } from 'node:fs';
import path from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const DEG = Math.PI / 180;

/** A compact piece (sculpt.mjs packPieceCompact) as plain arrays, metres. */
export function decode(b64) {
  const b = Buffer.from(b64, 'base64');
  const head = b.readUInt32LE(0);
  if (!(head & 0x40000000)) throw new Error('not a compact piece');
  const nv = head & 0x3fffffff, nt = b.readUInt32LE(4), coloured = (head & 0x80000000) !== 0;
  let p = 8;
  const P = new Float64Array(nv * 3), Q = new Int16Array(nv * 3);
  for (let k = 0; k < nv * 3; k++, p += 2) { Q[k] = b.readInt16LE(p); P[k] = Q[k] / 100; }
  const N = new Float64Array(nv * 3);
  for (let k = 0; k < nv * 3; k++, p += 1) N[k] = b.readInt8(p) / 127;
  let C = null;
  if (coloured) { C = new Uint8Array(nv * 3); for (let k = 0; k < nv * 3; k++, p += 1) C[k] = b[p]; }
  if (p % 2) p += 1;
  const T = new Uint32Array(nt * 3);
  for (let k = 0; k < nt * 3; k++, p += 2) T[k] = b.readUInt16LE(p);
  return { P, Q, N, C, T };
}

/** Plain arrays back to a compact piece. */
export function encode({ P, N, C, T }) {
  const nv = P.length / 3, nt = T.length / 3;
  if (nv >= 65536) throw new Error('piece too big for Uint16 indices');
  const h = Buffer.alloc(8);
  h.writeUInt32LE((nv | 0x40000000 | (C ? 0x80000000 : 0)) >>> 0, 0);
  h.writeUInt32LE(nt, 4);
  const pos = Buffer.alloc(nv * 6);
  for (let k = 0; k < nv * 3; k++) {
    const c = Math.round(P[k] * 100);
    if (c < -32768 || c > 32767) throw new Error(`position ${P[k]} out of range`);
    pos.writeInt16LE(c, k * 2);
  }
  const nrm = Buffer.alloc(nv * 3);
  for (let i = 0; i < nv; i++) {
    const x = N[i * 3], y = N[i * 3 + 1], z = N[i * 3 + 2], l = Math.hypot(x, y, z) || 1;
    for (let k = 0; k < 3; k++) nrm.writeInt8(Math.max(-127, Math.min(127, Math.round((N[i * 3 + k] / l) * 127))), i * 3 + k);
  }
  const parts = [h, pos, nrm];
  if (C) parts.push(Buffer.from(C));
  const at = parts.reduce((s, x) => s + x.length, 0);
  parts.push(Buffer.alloc(at % 2));
  const idx = Buffer.alloc(nt * 6);
  for (let k = 0; k < nt * 3; k++) idx.writeUInt16LE(T[k], k * 2);
  parts.push(idx);
  return Buffer.concat(parts).toString('base64');
}

/** The faces of a piece in runs of welded faces (shared points, to the centimetre). */
function runs(m) {
  const nv = m.P.length / 3, key = new Map(), root = new Int32Array(nv);
  for (let i = 0; i < nv; i++) {
    const k = `${Math.round(m.P[i * 3] * 100)},${Math.round(m.P[i * 3 + 1] * 100)},${Math.round(m.P[i * 3 + 2] * 100)}`;
    if (!key.has(k)) key.set(k, i);
    root[i] = key.get(k);
  }
  const par = Int32Array.from({ length: nv }, (_, i) => i);
  const find = (a) => { while (par[a] !== a) a = par[a] = par[par[a]]; return a; };
  for (let t = 0; t < m.T.length; t += 3) {
    const a = find(root[m.T[t]]);
    par[find(root[m.T[t + 1]])] = a;
    par[find(root[m.T[t + 2]])] = a;
  }
  const by = new Map();
  for (let t = 0; t < m.T.length / 3; t++) {
    const r = find(root[m.T[t * 3]]);
    if (!by.has(r)) by.set(r, []);
    by.get(r).push(t);
  }
  return [...by.values()].map((tris) => {
    const vs = new Set();
    for (const t of tris) for (let k = 0; k < 3; k++) vs.add(m.T[t * 3 + k]);
    return { tris, verts: [...vs] };
  });
}

const dot = (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2];

/** A run's long axis, its length along it, and how far any point lies off it. */
function shape(m, run) {
  const pts = run.verts.map((v) => [m.P[v * 3], m.P[v * 3 + 1], m.P[v * 3 + 2]]);
  const c = [0, 0, 0];
  for (const p of pts) for (let k = 0; k < 3; k++) c[k] += p[k] / pts.length;
  const M = [[0, 0, 0], [0, 0, 0], [0, 0, 0]];
  for (const p of pts) for (let a = 0; a < 3; a++) for (let b = 0; b < 3; b++) M[a][b] += (p[a] - c[a]) * (p[b] - c[b]);
  let v = [0.13, 0.21, 0.97];
  for (let it = 0; it < 80; it++) {
    const w = [0, 1, 2].map((a) => M[a][0] * v[0] + M[a][1] * v[1] + M[a][2] * v[2]);
    const l = Math.hypot(...w) || 1;
    v = w.map((x) => x / l);
  }
  let lo = Infinity, hi = -Infinity, r = 0;
  for (const p of pts) {
    const d = [p[0] - c[0], p[1] - c[1], p[2] - c[2]], s = dot(d, v);
    lo = Math.min(lo, s); hi = Math.max(hi, s);
    r = Math.max(r, Math.hypot(d[0] - s * v[0], d[1] - s * v[1], d[2] - s * v[2]));
  }
  return { ...run, pts, c, v, L: hi - lo, r };
}

/** Distance of p off the line through c along unit u, and how far along it. */
function offLine(p, c, u) {
  const d = [p[0] - c[0], p[1] - c[1], p[2] - c[2]], s = dot(d, u);
  return [Math.hypot(d[0] - s * u[0], d[1] - s * u[1], d[2] - s * u[2]), s];
}

/** A mesh with everything behind z = z0 cut off (faces across it cut there). */
function clipBehind(g, z0) {
  const P = [...g.P], N = [...g.N], C = g.C ? [...g.C] : null, T = [];
  const mid = (a, b) => {
    const f = (z0 - P[a * 3 + 2]) / (P[b * 3 + 2] - P[a * 3 + 2]);
    const n = P.length / 3;
    for (let k = 0; k < 3; k++) P.push(P[a * 3 + k] + (P[b * 3 + k] - P[a * 3 + k]) * f);
    for (let k = 0; k < 3; k++) N.push(N[a * 3 + k] + (N[b * 3 + k] - N[a * 3 + k]) * f);
    if (C) for (let k = 0; k < 3; k++) C.push(f < 0.5 ? C[a * 3 + k] : C[b * 3 + k]);
    return n;
  };
  for (let t = 0; t < g.T.length; t += 3) {
    const v = [g.T[t], g.T[t + 1], g.T[t + 2]];
    const inn = v.map((i) => P[i * 3 + 2] >= z0);
    const n = inn.filter(Boolean).length;
    if (n === 3) { T.push(...v); continue; }
    if (n === 0) continue;
    // rotate so the odd one out is first
    let r = 0;
    while (inn[r] === (n === 1 ? false : true)) r++;
    const a = v[r], b = v[(r + 1) % 3], c = v[(r + 2) % 3];
    const ab = mid(a, b), ac = mid(a, c);
    if (n === 1) T.push(a, ab, ac);
    else T.push(ab, b, c, ab, c, ac);
  }
  // drop points no face uses
  const used = new Map(), oP = [], oN = [], oC = C ? [] : null;
  const oT = T.map((i) => {
    if (!used.has(i)) { used.set(i, oP.length / 3); oP.push(P[i * 3], P[i * 3 + 1], P[i * 3 + 2]); oN.push(N[i * 3], N[i * 3 + 1], N[i * 3 + 2]); if (oC) oC.push(C[i * 3], C[i * 3 + 1], C[i * 3 + 2]); }
    return used.get(i);
  });
  return { P: oP, N: oN, C: oC, T: oT };
}

/**
 * Split a whole piece. Returns null when no barrels are found, else
 * { house, guns, trunnion, muzzles, pitch, yaw, lanes, enclosed }.
 * `opts.minL`: shortest barrel (0.35 m); `opts.slim`: thickest a barrel is
 * for its length (0.12); `opts.front`: how far short of the front of the
 * piece its barrels may end (0.35 m).
 */
export function elevate(m, opts = {}) {
  const minL = opts.minL ?? 0.35, slim = opts.slim ?? 0.12;
  const all = runs(m).map((r) => shape(m, r));
  const thin = all.filter((s) => s.L >= minL && s.r <= slim * s.L + 0.004).sort((a, b) => b.L - a.L);
  // The barrels: the set of slim runs lying parallel, longest in all, that
  // reaches the front of the piece and stands out ahead of its pivot.
  let best = null;
  for (const seed of thin) {
    const set = thin.filter((s) => Math.abs(dot(s.v, seed.v)) > Math.cos(4 * DEG));
    // Barrels drawn standing up (stowed at full elevation, as some light
    // guns are) point up; others away from the pivot.
    const upright = Math.abs(seed.v[1]) > Math.sin(70 * DEG);
    let u = seed.v;
    let lo = Infinity, hi = -Infinity;
    for (const s of set) for (const p of s.pts) { const t = dot(p, u); lo = Math.min(lo, t); hi = Math.max(hi, t); }
    if (upright ? u[1] < 0 : -lo > hi) { u = u.map((x) => -x); [lo, hi] = [-hi, -lo]; }
    let front = -Infinity;
    for (let i = 0; i < m.P.length; i += 3) front = Math.max(front, m.P[i] * u[0] + m.P[i + 1] * u[1] + m.P[i + 2] * u[2]);
    if (hi < front - (opts.front ?? 0.35) || hi < 0.25) continue;
    // Guided by the kind's reference reading: its count, pitch and length.
    if (opts.hint) {
      const h = opts.hint;
      const lines = [];
      for (const s of set) {
        if (s.L < 0.55 * set[0].L) continue;
        if (!lines.some((c) => offLine(s.c, c, u)[0] < Math.max(0.04, s.r * 1.2))) lines.push(s.c);
      }
      const pu = upright ? Math.atan2(u[1], Math.abs(u[2]) || 1e-9) : Math.asin(Math.max(-1, Math.min(1, u[1])));
      if (Math.abs(pu - h.pitch) > 5 * DEG || Math.abs(set[0].L - h.L) > 0.35 * h.L + 0.1) continue;
      set.hintLines = lines.length === h.n;
    }
    let score = set.reduce((a, s) => a + s.L, 0);
    if (set.hintLines) score *= 10;
    // As many barrels as her datasheet gives the mounting, where it says.
    if (opts.expect) {
      const lines = [];
      for (const s of set) {
        if (s.L < 0.55 * set[0].L) continue;
        if (!lines.some((c) => offLine(s.c, c, u)[0] < Math.max(0.04, s.r * 1.2))) lines.push(s.c);
      }
      if (opts.expect.includes(lines.length)) score *= 10;
    }
    if (!best || score > best.score) best = { set, u, score };
  }
  if (!best) return null;
  let { u } = best;
  const bars = best.set.map((s) => ({ ...s, v: dot(s.v, u) < 0 ? s.v.map((x) => -x) : s.v }));
  const w = [0, 0, 0];
  for (const b of bars) for (let k = 0; k < 3; k++) w[k] += b.v[k] * b.L;
  const wl = Math.hypot(...w);
  u = w.map((x) => x / wl);
  // Standing up, their bearing is the mounting's own: not turned.
  const upright = Math.hypot(u[0], u[2]) < Math.sin(20 * DEG);
  const yaw = upright ? 0 : Math.atan2(u[0], u[2]);
  const pitch = upright ? Math.atan2(u[1], u[2]) : Math.asin(Math.max(-1, Math.min(1, u[1])));
  if (pitch < -25 * DEG || pitch > 100 * DEG) return null;

  // Turn the piece about its pivot so that its barrels look along +Z.
  const cy = Math.cos(-yaw), sy = Math.sin(-yaw);
  const turn = (x, z) => [x * cy + z * sy, -x * sy + z * cy];
  const P = Float64Array.from(m.P), N = Float64Array.from(m.N);
  if (Math.abs(yaw) > 0.2 * DEG) {
    for (let i = 0; i < P.length; i += 3) {
      [P[i], P[i + 2]] = turn(m.P[i], m.P[i + 2]);
      [N[i], N[i + 2]] = turn(m.N[i], m.N[i + 2]);
    }
  }
  const at = (v) => [P[v * 3], P[v * 3 + 1], P[v * 3 + 2]];
  const U = [0, Math.sin(pitch), Math.cos(pitch)];
  const along = (p) => dot(p, U);
  for (const b of bars) {
    b.pts = b.verts.map(at);
    const c = [0, 0, 0];
    for (const p of b.pts) for (let k = 0; k < 3; k++) c[k] += p[k] / b.pts.length;
    b.c = c;
    b.lo = Infinity; b.hi = -Infinity; b.rr = 0;
    for (const p of b.pts) { const [d, t] = offLine(p, c, U); b.lo = Math.min(b.lo, t); b.hi = Math.max(b.hi, t); b.rr = Math.max(b.rr, d); }
  }
  // Lanes: barrels whose lines lie within a barrel's breadth of each other.
  const lanes = [];
  const addLane = (b) => {
    const lane = lanes.find((l) => offLine(b.c, l.c, U)[0] < Math.max(0.04, Math.min(l.rr, 0.5) * 1.2));
    if (lane) lane.bars.push(b); else lanes.push({ c: b.c, rr: b.rr, bars: [b] });
  };
  for (const b of bars.sort((a, c) => c.L - a.L)) addLane(b);
  const laneEnds = () => {
    for (const l of lanes) {
      l.tip = Math.max(...l.bars.map((b) => along(b.c) + b.hi));
      l.rear = Math.min(...l.bars.map((b) => along(b.c) + b.lo));
      l.r = Math.min(...l.bars.map((b) => b.rr));
    }
  };
  laneEnds();
  const isBar = new Uint8Array(m.T.length / 3);
  for (const b of bars) for (const t of b.tris) isBar[t] = 1;
  let rear = Math.min(...lanes.map((l) => l.rear));
  let tip = Math.max(...lanes.map((l) => l.tip));
  let Lb = tip - rear;
  const rest = all.filter((s) => !best.set.includes(s));
  for (const s of rest) { s.tp = s.verts.map(at); s.lo = Math.min(...s.tp.map(along)); s.hi = Math.max(...s.tp.map(along)); }

  // Barrels welded into the shield or gunhouse (the Stalingrad's lower
  // 45 mm pair): faces well out ahead of the rest of the piece lying in a
  // slim run along the bore.
  {
    // The body's front: the furthest slice across the bore in which some
    // lump of it is broad (two barrels side by side are two slim lumps).
    let bodyFront = -Infinity;
    const bins = new Map();
    for (const s of rest) if (s.lo < rear + 0.1) for (const t of s.tris) {
      // points along each face's edges, so long faces count where they run
      const q = [0, 1, 2].map((k) => at(m.T[t * 3 + k]));
      for (let k = 0; k < 3; k++) {
        const a = q[k], b = q[(k + 1) % 3], n = Math.min(40, Math.ceil(Math.hypot(b[0] - a[0], b[1] - a[1], b[2] - a[2]) / 0.04));
        for (let i = 0; i <= n; i++) {
          const p = [a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n, a[2] + (b[2] - a[2]) * i / n];
          const bi = Math.floor(along(p) / 0.05);
          if (!bins.has(bi)) bins.set(bi, new Set());
          bins.get(bi).add(`${Math.floor(p[0] / 0.05)},${Math.floor((p[1] * U[2] - p[2] * U[1]) / 0.05)}`);
        }
      }
    }
    const broad = Math.max(0.3, 3 * Math.max(...lanes.map((l) => l.r)));
    for (const [bi, cells] of bins) {
      if ((bi + 1) * 0.05 <= bodyFront) continue;
      // flood the cells into lumps; broad if a lump spans more than `broad`
      const seen = new Set();
      let wide = false;
      for (const c0 of cells) {
        if (seen.has(c0) || wide) continue;
        const st = [c0]; seen.add(c0);
        let x0 = Infinity, x1 = -Infinity, y0 = Infinity, y1 = -Infinity;
        while (st.length) {
          const c = st.pop(); const [cx, cy] = c.split(',').map(Number);
          x0 = Math.min(x0, cx); x1 = Math.max(x1, cx); y0 = Math.min(y0, cy); y1 = Math.max(y1, cy);
          for (let dx = -1; dx <= 1; dx++) for (let dy = -1; dy <= 1; dy++) {
            const n = `${cx + dx},${cy + dy}`;
            if (cells.has(n) && !seen.has(n)) { seen.add(n); st.push(n); }
          }
        }
        if (Math.max(x1 - x0, y1 - y0) * 0.05 > broad) wide = true;
      }
      if (wide) bodyFront = Math.max(bodyFront, (bi + 1) * 0.05);
    }
    if (process.env.DBG) console.log("bodyFront", bodyFront);
    if (bodyFront > -Infinity) {
      const ahead = [];
      for (const s of rest) for (const t of s.tris) {
        let hi = -Infinity, ct = 0;
        for (let k = 0; k < 3; k++) { const a = along(at(m.T[t * 3 + k])); hi = Math.max(hi, a); ct += a / 3; }
        if (hi > bodyFront + 0.15) ahead.push(t);
      }
      // runs among those faces alone
      const sub = { P, T: m.T };
      const vk = new Map(), par = new Map();
      const find = (a) => { while (par.get(a) !== a) { par.set(a, par.get(par.get(a))); a = par.get(a); } return a; };
      const key = (v) => `${Math.round(P[v * 3] * 100)},${Math.round(P[v * 3 + 1] * 100)},${Math.round(P[v * 3 + 2] * 100)}`;
      for (const t of ahead) for (let k = 0; k < 3; k++) { const kk = key(m.T[t * 3 + k]); if (!par.has(kk)) par.set(kk, kk); }
      for (const t of ahead) { const a = find(key(m.T[t * 3])); par.set(find(key(m.T[t * 3 + 1])), a); par.set(find(key(m.T[t * 3 + 2])), find(a)); }
      const groups = new Map();
      for (const t of ahead) { const r = find(key(m.T[t * 3])); if (!groups.has(r)) groups.set(r, []); groups.get(r).push(t); }
      void sub; void vk;
      for (const tris of groups.values()) {
        const pts = [];
        for (const t of tris) for (let k = 0; k < 3; k++) pts.push(at(m.T[t * 3 + k]));
        const c = [0, 0, 0];
        for (const p of pts) for (let k = 0; k < 3; k++) c[k] += p[k] / pts.length;
        let lo = Infinity, hi = -Infinity, rr = 0;
        for (const p of pts) { const [d, t] = offLine(p, c, U); lo = Math.min(lo, t); hi = Math.max(hi, t); rr = Math.max(rr, d); }
        const len = hi - lo;
        if (process.env.DBG && len > 0.2) console.log("ahead run", { len: +len.toFixed(2), rr: +rr.toFixed(3), tipAt: +(along(c) + hi).toFixed(2), tip: +tip.toFixed(2), n: tris.length });
        if (len < Math.max(0.3, 0.12 * Lb) || rr > Math.min(Math.max(0.06, 0.1 * len), 0.25) || along(c) + hi < tip - Math.max(0.3, 0.08 * Lb)) continue;
        for (const t of tris) isBar[t] = 1;
        const b = { c, lo, hi, rr, L: len, welded: true };
        addLane(b);
      }
      laneEnds();
      rear = Math.min(...lanes.map((l) => l.rear));
      tip = Math.max(...lanes.map((l) => l.tip));
      Lb = tip - rear;
    }
  }

  // (Barrels found welded into the body ride with the others; the face and
  // trunnion are read off the ones that are runs of their own.)
  const primary = lanes.filter((l) => !l.bars.every((b) => b.welded));
  const pRear = Math.min(...primary.map((l) => l.rear));
  // The face: the front, round the barrels, of what holds them (runs of the
  // piece reaching back past their breeches; not crutches or bags before it).
  let face = -Infinity;
  for (const s of rest) {
    if (s.lo > pRear + 0.1) continue;
    for (const tr of s.tris) {
      if (isBar[tr]) continue;
      for (let k = 0; k < 3; k++) {
        const p = at(m.T[tr * 3 + k]);
        for (const l of primary) {
          const [d, t0] = offLine(p, l.c, U);
          const t = t0 + along(l.c);
          if (d < Math.max(0.12, l.r * 3) && t < l.tip - 0.2) face = Math.max(face, t);
        }
      }
    }
  }
  // Enclosed: the barrels go in through a face well forward of their
  // breeches (a gunhouse, a shield box); their trunnions a little behind it.
  const enclosed = face > pRear + 0.3 * Lb;
  if (process.env.DBG) console.log({ rear, tip, Lb, face, enclosed, lanes: lanes.map((l) => ({ c: l.c.map((x) => +x.toFixed(2)), rear: +l.rear.toFixed(2), tip: +l.tip.toFixed(2), r: +l.r.toFixed(3), w: l.bars.some((b) => b.welded) })) });
  let tt;
  if (enclosed) tt = Math.max(pRear, face - Math.min(0.6, Math.max(0.1, 0.06 * Lb)));
  // What goes up with them: anything lying all round a barrel's line
  // (jackets, flash hiders, bags, sleeves) ahead of the trunnion; on an open
  // mounting also its receivers and feeds, on the line behind the barrels.
  const back = enclosed ? tt - 0.05 : rear - Math.max(0.15, 0.3 * Lb);
  for (const s of rest) {
    if (s.lo < back) continue;
    let ok = true;
    for (const p of s.tp) {
      let hit = false;
      for (const l of lanes) {
        const R = enclosed ? Math.min(1.3, Math.max(0.1, l.r * 2.2)) : Math.max(0.08, l.r * 3.2);
        const [d, t0] = offLine(p, l.c, U);
        if (d < R && t0 + along(l.c) < l.tip + 0.6) { hit = true; break; }
      }
      if (!hit) { ok = false; break; }
    }
    if (ok) for (const t of s.tris) isBar[t] = 2;
  }
  // Small runs out along a barrel's fore half (sights, flash hiders, the
  // tip of a barrel drawn in pieces) go up with it, else they hang in the
  // air where the barrel was drawn.
  {
    const mid = (l) => (l.rear + l.tip) / 2;
    for (const s of rest) {
      if (s.L > 0.5 || s.tris.some((t) => isBar[t])) continue;
      let ok = s.tp.length > 0;
      for (const p of s.tp) {
        if (!ok) break;
        ok = lanes.some((l) => {
          const [d, t0] = offLine(p, l.c, U), t = t0 + along(l.c);
          return d < Math.max(0.3, l.r * 4) && t > mid(l) && t < l.tip + 0.15;
        });
      }
      if (ok) for (const t of s.tris) isBar[t] = 2;
    }
  }
  if (!enclosed) {
    // An open mounting's cradle turns on top of what carries it: the highest
    // of the rest of the piece under the gun, between its breech and muzzle.
    let r0 = rear;
    for (let t = 0; t < isBar.length; t++) if (isBar[t]) for (let k = 0; k < 3; k++) r0 = Math.min(r0, along(at(m.T[t * 3 + k])));
    const xs = primary.map((l) => l.c[0]);
    const x0 = Math.min(...xs) - 0.3, x1 = Math.max(...xs) + 0.3;
    const boreY = (t) => primary.reduce((a, l) => a + l.c[1] + (t - along(l.c)) * U[1], 0) / primary.length;
    let top = -Infinity;
    const cand = [];
    for (let t = 0; t < isBar.length; t++) {
      if (isBar[t]) continue;
      for (let k = 0; k < 3; k++) {
        const p = at(m.T[t * 3 + k]), a = along(p);
        if (p[0] < x0 || p[0] > x1 || a < r0 || a > pRear + 0.6 * Lb || p[1] > boreY(a) - 0.02) continue;
        cand.push([p[1], a]); top = Math.max(top, p[1]);
      }
    }
    const on = cand.filter(([y]) => y > top - 0.04);
    tt = on.length ? on.reduce((a, [, t]) => a + t, 0) / on.length : r0 + (pRear - r0) * 0.5;
    tt = Math.max(r0, Math.min(pRear + 0.5 * Lb, tt));
  }
  // Guided by the kind's reference: its trunnion as far behind the muzzles.
  if (opts.hint && opts.hint.reach) tt = tip - opts.hint.reach;
  // `trunnion: [y, z]` given (the piece turned to its bore): where the
  // model's own cradle turns, where the rules above miss it.
  if (opts.trunnion) tt = along([0, opts.trunnion[0], opts.trunnion[1]]);
  // A barrel welded into the body goes up whole: every face lying round its
  // line ahead of the trunnion.
  for (const l of lanes) {
    if (!l.bars.some((b) => b.welded)) continue;
    const R = l.r * 1.4 + 0.02;
    for (const s of rest) for (const tr of s.tris) {
      if (isBar[tr]) continue;
      let ok = true;
      for (let k = 0; k < 3 && ok; k++) {
        const p = at(m.T[tr * 3 + k]);
        const [d, t0] = offLine(p, l.c, U);
        if (d > R || t0 + along(l.c) < tt - 0.1) ok = false;
      }
      if (ok) isBar[tr] = 1;
    }
  }
  // Trunnion on the bore line, at the lanes' mean height there.
  const ly = primary.reduce((a, l) => a + (l.c[1] + (tt - along(l.c)) * U[1]), 0) / primary.length;
  const lz = primary.reduce((a, l) => a + (l.c[2] + (tt - along(l.c)) * U[2]), 0) / primary.length;
  const trunnion = opts.trunnion ? [0, opts.trunnion[0], opts.trunnion[1]] : [0, ly, lz];
  // Into the cradle's frame: off the trunnion, laid level.
  const cp = Math.cos(pitch), sp = Math.sin(pitch);
  const level = (x, y, z) => [x, y * cp - z * sp, y * sp + z * cp];
  const split = (want) => {
    const map = new Map(), oP = [], oN = [], oC = m.C ? [] : null, oT = [];
    for (let t = 0; t < isBar.length; t++) {
      if ((isBar[t] ? 1 : 0) !== want) continue;
      for (let k = 0; k < 3; k++) {
        const v = m.T[t * 3 + k];
        let n = map.get(v);
        if (n === undefined) {
          n = oP.length / 3; map.set(v, n);
          if (want) {
            oP.push(...level(P[v * 3] - trunnion[0], P[v * 3 + 1] - trunnion[1], P[v * 3 + 2] - trunnion[2]));
            oN.push(...level(N[v * 3], N[v * 3 + 1], N[v * 3 + 2]));
          } else { oP.push(P[v * 3], P[v * 3 + 1], P[v * 3 + 2]); oN.push(N[v * 3], N[v * 3 + 1], N[v * 3 + 2]); }
          if (oC) oC.push(m.C[v * 3], m.C[v * 3 + 1], m.C[v * 3 + 2]);
        }
        oT.push(n);
      }
    }
    return { P: oP, N: oN, C: oC, T: oT };
  };
  const house = split(0);
  let guns = split(1);
  // In a gunhouse or shield the breeches lie behind the trunnion; raised,
  // they would come down out through its floor. Cut off what lies further
  // behind the trunnion than it stands over the floor.
  if (enclosed) {
    let floor = Infinity;
    for (let i = 0; i < house.P.length; i += 3) {
      const t = house.P[i + 2] - trunnion[2];
      if (t < 0 && t > -Lb && lanes.some((l) => Math.abs(house.P[i] - l.c[0]) < 0.6)) floor = Math.min(floor, house.P[i + 1]);
    }
    const k = Math.max(0.05, (floor === Infinity ? 0.3 : trunnion[1] - floor) - 0.08);
    guns = clipBehind(guns, -k);
  }
  // Muzzles at each barrel's end, on its line, in the cradle's frame: only
  // the barrels, as long as the longest and reaching as far (not the rods,
  // sights and feeds lying along them).
  const longest = Math.max(...lanes.map((l) => l.tip - l.rear));
  const real = lanes.filter((l) => l.tip > tip - Math.max(0.15, 0.04 * Lb) && (l.tip - l.rear > 0.55 * longest || l.bars.some((b) => b.welded)));
  if (!real.length) return null;
  if (opts.expect && !opts.expect.includes(real.length)) {
    // More than it has: the longest. One where it has three or more: a rod
    // read for its barrels (a model may draw fewer than the datasheet, a
    // twin for a quadruple, but not one).
    if (real.length === 1 && Math.min(...opts.expect) >= 3) return null;
    if (real.length > Math.max(...opts.expect)) {
      real.sort((a, b) => (b.tip - b.rear) - (a.tip - a.rear));
      real.length = Math.max(...opts.expect);
    }
  }
  const muzzles = real.sort((a, b) => a.c[0] - b.c[0] || a.c[1] - b.c[1]).map((l) => {
    const t = l.tip - along(l.c);
    const p = [l.c[0] + U[0] * t, l.c[1] + U[1] * t, l.c[2] + U[2] * t];
    return level(p[0] - trunnion[0], p[1] - trunnion[1], p[2] - trunnion[2]).map((x) => +x.toFixed(3));
  });
  return {
    house, guns, trunnion: trunnion.map((x) => +x.toFixed(3)), muzzles, pitch: +pitch.toFixed(4), yaw,
    lanes: real.length, enclosed, Lb, barL: best.set[0].L,
  };
}

/**
 * A piece whose barrels are welded into what holds them (a casemate gun
 * through its shield, an octuple pom-pom's eight in front of its box): no
 * run of it is a barrel. Sliced across its bore (towards its furthest point,
 * as kriss-hull read it) from the front back, the slices ahead of the first
 * broad one hold only slim lumps: those, tracked slice to slice, are its
 * barrels, hinged just behind that face.
 */
export function elevateWelded(m, opts = {}) {
  const BIN = 0.04;
  // its bore: level, towards the furthest point
  let far = 0, yaw = 0;
  for (let i = 0; i < m.P.length; i += 3) {
    const d = Math.hypot(m.P[i], m.P[i + 2]);
    if (d > far) { far = d; yaw = Math.atan2(m.P[i], m.P[i + 2]); }
  }
  const cy = Math.cos(-yaw), sy = Math.sin(-yaw);
  const P = Float64Array.from(m.P), N = Float64Array.from(m.N);
  for (let i = 0; i < P.length; i += 3) {
    P[i] = m.P[i] * cy + m.P[i + 2] * sy; P[i + 2] = -m.P[i] * sy + m.P[i + 2] * cy;
    N[i] = m.N[i] * cy + m.N[i + 2] * sy; N[i + 2] = -m.N[i] * sy + m.N[i + 2] * cy;
  }
  const at = (v) => [P[v * 3], P[v * 3 + 1], P[v * 3 + 2]];
  // cells (x, y) by slice along z, sampled along every edge
  const bins = new Map();
  let zmin = Infinity, zmax = -Infinity;
  for (let t = 0; t < m.T.length; t += 3) {
    const q = [0, 1, 2].map((k) => at(m.T[t + k]));
    for (let k = 0; k < 3; k++) {
      const a = q[k], b = q[(k + 1) % 3], n = Math.min(60, Math.ceil(Math.hypot(b[0] - a[0], b[1] - a[1], b[2] - a[2]) / 0.02));
      for (let i = 0; i <= n; i++) {
        const p = [a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n, a[2] + (b[2] - a[2]) * i / n];
        const bi = Math.floor(p[2] / BIN);
        zmin = Math.min(zmin, p[2]); zmax = Math.max(zmax, p[2]);
        if (!bins.has(bi)) bins.set(bi, new Map());
        const key = `${Math.floor(p[0] / BIN)},${Math.floor(p[1] / BIN)}`;
        bins.get(bi).set(key, [p[0], p[1]]);
      }
    }
  }
  const lumps = (cells) => {
    const out = [], seen = new Set();
    for (const c0 of cells.keys()) {
      if (seen.has(c0)) continue;
      const st = [c0]; seen.add(c0);
      let x0 = Infinity, x1 = -Infinity, y0 = Infinity, y1 = -Infinity, sx = 0, sy2 = 0, n = 0;
      while (st.length) {
        const c = st.pop(); const [cx, cyy] = c.split(',').map(Number);
        const [px, py] = cells.get(c);
        x0 = Math.min(x0, px); x1 = Math.max(x1, px); y0 = Math.min(y0, py); y1 = Math.max(y1, py); sx += px; sy2 += py; n++;
        for (let dx = -1; dx <= 1; dx++) for (let dy = -1; dy <= 1; dy++) {
          const k = `${cx + dx},${cyy + dy}`;
          if (cells.has(k) && !seen.has(k)) { seen.add(k); st.push(k); }
        }
      }
      out.push({ x: (x0 + x1) / 2, y: (y0 + y1) / 2, w: Math.max(x1 - x0, y1 - y0) + BIN });
    }
    return out;
  };
  const SLIM = opts.slimW ?? 0.42;
  const top = Math.floor(zmax / BIN);
  // from the front back: slices of slim lumps only
  let face = null;
  const slices = [];
  for (let bi = top; bi >= Math.floor(zmin / BIN); bi--) {
    const cells = bins.get(bi);
    if (!cells) { if (slices.length) { face = (bi + 1) * BIN; break; } continue; }
    const ls = lumps(cells);
    if (ls.some((l) => l.w > SLIM)) { face = (bi + 1) * BIN; break; }
    slices.push({ z: (bi + 0.5) * BIN, ls });
  }
  if (face === null || !slices.length) return null;
  const run = zmax - face, depth = zmax - zmin;
  if (run < Math.max(0.5, 0.18 * depth) || face < 0.05 * depth - 0.5) return null;
  // track lumps into lanes, front to back; a lane must run most of the way
  const lanes = [];
  for (const s of slices) {
    for (const l of s.ls) {
      const lane = lanes.find((q) => Math.hypot(q.x - l.x, q.y - l.y) < Math.max(0.06, q.w * 0.8) && q.z1 - s.z < BIN * 3);
      if (lane) { lane.n++; lane.sx += l.x; lane.sy += l.y; lane.x = lane.sx / lane.n; lane.y = lane.sy / lane.n; lane.z1 = s.z; lane.w = Math.max(lane.w, l.w); }
      else lanes.push({ x: l.x, y: l.y, sx: l.x, sy: l.y, n: 1, z0: s.z, z1: s.z, w: l.w });
    }
  }
  const real = lanes.filter((q) => q.z0 - q.z1 > 0.6 * run && q.z0 > zmax - 0.15 && q.z1 < face + 0.2);
  if (!real.length) return null;
  if (opts.hint && (real.length !== opts.hint.n || Math.abs(opts.hint.pitch) > 5 * DEG)) return null;
  if (opts.expect && real.length === 1 && Math.min(...opts.expect) >= 3) return null;
  if (opts.expect && real.length > Math.max(...opts.expect)) return null;
  // trunnion: on the lanes' mean line, a little behind the face
  const ly = real.reduce((a, q) => a + q.y, 0) / real.length;
  const tz = opts.hint && opts.hint.reach ? zmax - opts.hint.reach : face - Math.min(0.35, Math.max(0.08, 0.15 * run));
  const trunnion = [0, ly, tz];
  // what goes up: faces lying round a lane's line ahead of the face
  const isBar = new Uint8Array(m.T.length / 3);
  for (let t = 0; t < m.T.length; t += 3) {
    let ok = true;
    for (let k = 0; k < 3 && ok; k++) {
      const p = at(m.T[t + k]);
      if (p[2] < face - 0.02) { ok = false; break; }
      ok = real.some((q) => Math.hypot(p[0] - q.x, p[1] - q.y) < q.w * 0.75 + 0.03);
    }
    if (ok) isBar[t / 3] = 1;
  }
  const split = (want) => {
    const map = new Map(), oP = [], oN = [], oC = m.C ? [] : null, oT = [];
    for (let t = 0; t < isBar.length; t++) {
      if (!!isBar[t] !== !!want) continue;
      for (let k = 0; k < 3; k++) {
        const v = m.T[t * 3 + k];
        let n = map.get(v);
        if (n === undefined) {
          n = oP.length / 3; map.set(v, n);
          if (want) oP.push(P[v * 3] - trunnion[0], P[v * 3 + 1] - trunnion[1], P[v * 3 + 2] - trunnion[2]);
          else oP.push(P[v * 3], P[v * 3 + 1], P[v * 3 + 2]);
          oN.push(N[v * 3], N[v * 3 + 1], N[v * 3 + 2]);
          if (oC) oC.push(m.C[v * 3], m.C[v * 3 + 1], m.C[v * 3 + 2]);
        }
        oT.push(n);
      }
    }
    return { P: oP, N: oN, C: oC, T: oT };
  };
  const guns = split(1);
  if (guns.T.length < 3) return null;
  const muzzles = real.sort((a, b) => a.x - b.x || a.y - b.y).map((q) => [+q.x.toFixed(3), +(q.y - ly).toFixed(3), +(zmax - tz).toFixed(3)]);
  return {
    house: split(0), guns, trunnion: trunnion.map((x) => +x.toFixed(3)), muzzles, pitch: 0,
    yaw: Math.abs(yaw) > 0.2 * DEG ? yaw : 0, lanes: real.length, enclosed: true, Lb: run, welded: true, barL: run,
  };
}

/**
 * A whole piece turned about its pivot by `a` (radians, as a mounting
 * trains): one its cut stood the wrong way round (`turn` in SHIPS).
 */
export function turnWhole(p, a) {
  const m = decode(p.house), c = Math.cos(a), s = Math.sin(a);
  for (let i = 0; i < m.P.length; i += 3) {
    const [x, z] = [m.P[i], m.P[i + 2]], [nx, nz] = [m.N[i], m.N[i + 2]];
    m.P[i] = x * c + z * s; m.P[i + 2] = -x * s + z * c;
    m.N[i] = nx * c + nz * s; m.N[i + 2] = -nx * s + nz * c;
  }
  // its muzzle: the furthest point ahead on its bore, i.e. the furthest
  // near its middle where it is slim (a barrel or sleeve, under 1.0 m
  // across, at least 0.8 m over its floor, running back level a metre),
  // and not a locker, rail or stanchion its cut took in ahead of it
  const t = p.trunnion || [0, 0, 0];
  const P = m.P, ahead = [];
  let floor = Infinity;
  for (let i = 1; i < P.length; i += 3) floor = Math.min(floor, P[i]);
  for (let i = 0; i < P.length; i += 3) if (P[i + 2] > 0.3 && Math.abs(P[i]) < 0.35 && P[i + 1] > floor + 0.8) ahead.push(i);
  ahead.sort((a, b) => P[b + 2] - P[a + 2]);
  const E = [...P];
  for (let f = 0; f < m.T.length; f += 3) {
    for (const [a, b] of [[0, 1], [1, 2], [2, 0]]) {
      const u = m.T[f + a] * 3, v = m.T[f + b] * 3;
      const L = Math.hypot(P[u] - P[v], P[u + 1] - P[v + 1], P[u + 2] - P[v + 2]);
      for (let k = 1; k < L / 0.1; k++) { const w = (k * 0.1) / L; E.push(P[u] + (P[v] - P[u]) * w, P[u + 1] + (P[v + 1] - P[u + 1]) * w, P[u + 2] + (P[v + 2] - P[u + 2]) * w); }
    }
  }
  let best = null;
  for (const i of ahead) {
    let lo = Infinity, hi = -Infinity;
    for (let k = 0; k < P.length; k += 3) {
      if (Math.abs(P[k + 2] - P[i + 2]) > 0.15 || Math.abs(P[k + 1] - P[i + 1]) > 0.5) continue;
      lo = Math.min(lo, P[k]); hi = Math.max(hi, P[k]);
    }
    if (hi - lo >= 1.0) continue;
    // and runs on back from it a metre, level (a stanchion is slim too);
    // read along its faces' edges, as a plain barrel has points only at its ends
    let on = true;
    for (let d = 0.2; d <= 1.0 && on; d += 0.2) {
      on = false;
      for (let k = 0; k < E.length && !on; k += 3) {
        on = Math.abs(E[k + 2] - (P[i + 2] - d)) < 0.12 && Math.abs(E[k + 1] - P[i + 1]) < 0.2 && Math.abs(E[k] - P[i]) < 0.3;
      }
    }
    if (on) { best = [P[i], P[i + 1], P[i + 2]]; break; }
  }
  if (!best) best = ahead.length ? [P[ahead[0]], P[ahead[0] + 1], P[ahead[0] + 2]] : [0, t[1], 0];
  // drawn turned back by as much, so it idles as the model drew it
  const yaw = wrap((p.yaw || 0) - a);
  const { yaw: _y, ...q } = p;
  return { ...q, ...(Math.abs(yaw) > 0.2 * DEG ? { yaw: +yaw.toFixed(4) } : {}),
    house: encode(m), muzzles: [[+best[0].toFixed(3), +(best[1] - t[1]).toFixed(3), +(best[2] - t[2]).toFixed(3)]] };
}

function wrap(a) {
  while (a > Math.PI) a -= Math.PI * 2;
  while (a < -Math.PI) a += Math.PI * 2;
  return a;
}

/** Rewrite one ship's whole mountings in her hull data module. */
export async function elevateShip(file, { kinds = null, dry = false, opts = {}, log = console.log } = {}) {
  let src = readFileSync(file, 'utf8');
  const re = /^export const ((?:[A-Z0-9]+_)?GUNS) = (.*);$/m;
  const mm = src.match(re);
  if (!mm) throw new Error(`${file} has no GUNS`);
  const GUNS = JSON.parse(mm[2]);
  const mo = src.match(/^export const ((?:[A-Z0-9]+_)?MOUNTS) = (.*);$/m);
  const MOUNTS = mo ? JSON.parse(mo[2]) : null;
  const report = [];
  // One mounting's piece split, or null where no barrels were read (or read
  // turned a way a turret can't be: see below).
  const read1 = (kind, piece, hint) => {
    const ko = { ...opts, ...((opts.kinds && opts.kinds[kind]) || {}) };
    const own = (opts.kinds && opts.kinds[kind]) || {};
    const ex = { ...ko, hint, expect: own.expect ?? (opts.expect && opts.expect[kind]) ?? null };
    // Guided, its barrels may end well short of the front of the piece (a
    // tub or rail its cut took in reaching past them).
    if (hint) ex.front = Math.max(ko.front ?? 0.35, 1.5);
    const m = decode(piece.house);
    const r = elevate(m, ex) || (hint ? elevate(m, { ...ex, front: 3, minL: 0.25, slim: 0.2 }) : null)
      || (ko.noWelded ? null : elevateWelded(m, ex));
    if (!r) return null;
    // A turret is laid by the game on its bearing: turned to look along its
    // barrels it points them there. Only a clear reading turns one (a few
    // degrees, or drawn backwards: the Tenryu's 14 cm); a quarter turn is
    // more likely a rod read for its barrels.
    if (ko.noTurn ?? /^main/.test(kind)) {
      const a = Math.abs(r.yaw);
      if (a > 6 * DEG && a < 150 * DEG) return { off: r.yaw };
    }
    return r;
  };
  // (a piece turned before it was read keeps that turn in its yaw)
  const piece1 = ({ yaw: y0 = 0, ...piece }, r) => {
    const yaw = wrap(r.yaw + y0);
    return {
      ...piece, house: encode(r.house), guns: encode(r.guns), trunnion: r.trunnion,
      muzzles: r.muzzles, pitch: r.pitch, elevated: 1,
      ...(Math.abs(yaw) > 0.2 * DEG ? { yaw: +yaw.toFixed(4) } : {}),
    };
  };
  const say = (label, r) => report.push(r.off !== undefined
    ? `${label}: barrels drawn ${(r.off / DEG).toFixed(1)} deg off, left whole`
    : `${label}: ${r.lanes} barrel(s), pitch ${(r.pitch / DEG).toFixed(1)}, turned ${(r.yaw / DEG).toFixed(1)} deg, trunnion ${r.trunnion.join(',')}, ${r.guns.T.length / 3} faces up`);
  // The gun as read, apart from where its cut stands: barrels, drawn pitch,
  // how far its muzzles stand ahead of its trunnion and apart.
  const reach = (r) => Math.max(...r.muzzles.map((q) => q[2]));
  const span = (r) => Math.max(...r.muzzles.map((q) => q[0])) - Math.min(...r.muzzles.map((q) => q[0]));
  const agrees = (r, ref) => r.muzzles.length === ref.muzzles.length && Math.abs(r.pitch - ref.pitch) < 4 * DEG
    && Math.abs(span(r) - span(ref)) < 0.15 && Math.abs((r.barL || 0) - (ref.barL || 0)) < 0.25 * (ref.barL || 0) + 0.1
    // and lifting about as much of her: the Nagato's casemates read from
    // the breech lifted three times what the rest did
    && lifts(r) < 2.2 * lifts(ref) + 60 && lifts(ref) < 2.2 * lifts(r) + 60;
  const lifts = (r) => (r.guns && r.guns.T ? r.guns.T.length / 3 : 0);
  for (const [kind, g] of Object.entries(GUNS)) {
    if (kinds && !kinds.includes(kind)) continue;
    const own = (opts.kinds && opts.kinds[kind]) || {};
    if (own.skip || /tube|torp/i.test(kind)) continue;
    const turret = own.noTurn ?? /^main/.test(kind);
    const expect = own.expect ?? (opts.expect && opts.expect[kind]);
    const { each, ...base } = g;
    // Every distinct piece: the template (-1) and each mounting's own.
    const pieces = [[-1, base], ...(each || []).map((e, i) => [i, e])].filter(([, p]) => p && !p.guns && p.house)
      .map(([i, p]) => [i, own.turn && own.turn[i] ? turnWhole(p, own.turn[i] * DEG) : p]);
    if (!pieces.length) continue;
    const got = new Map();
    for (const [i, p] of pieces) {
      const r = own.bad && own.bad.includes(i) ? null : read1(kind, p);
      if (r) { got.set(i, r); say(i < 0 ? kind : `${kind} ${i}`, r); }
      else report.push(`${i < 0 ? kind : `${kind} ${i}`}: no barrels found`);
    }
    let read = [...got].filter(([, r]) => r.off === undefined);
    // Barrels drawn near upright give no forward to read: such a reading
    // only stands where nothing better was read, and not at all past 60 deg.
    const steep = ([, r]) => Math.abs(r.pitch) > 35 * DEG;
    if (own.ref === undefined) {
      if (read.some((c) => !steep(c))) read = read.filter((c) => !steep(c));
      else if (read.length && read.every(([, r]) => Math.abs(r.pitch) > 60 * DEG)) {
        report.push(`${kind}: barrels drawn upright on every mounting, left whole`);
        continue;
      }
    }
    if (!read.length) { report.push(`${kind}: left whole`); continue; }
    // The reference: the reading most of them agree on (as many barrels as
    // her datasheet gives the mounting, where it says).
    let cands = read;
    if (expect) {
      const top = Math.max(...read.map(([, r]) => (expect.includes(r.muzzles.length) ? r.muzzles.length : 0)));
      if (top) cands = read.filter(([, r]) => r.muzzles.length === top);
    }
    const votes = (c) => cands.filter((d) => agrees(d[1], c[1])).length;
    const rank = (c) => votes(c) * 100 + c[1].muzzles.length;
    let ref = cands.reduce((b, c) => (rank(c) > rank(b) ? c : b), cands[0]);
    if (own.ref !== undefined) ref = read.find(([i]) => i === own.ref) || ref;
    const R = ref[1];
    // Each piece split by its own reading where it agrees with the
    // reference; read again, guided by the reference, where it doesn't; else
    // left as it was.
    const out = new Map();
    let nOwn = 0, nGuided = 0, nWhole = 0;
    const hint = { n: R.muzzles.length, pitch: R.pitch, L: R.barL, reach: reach(R) };
    // A reading two or more mountings share (the model may draw a kind two
    // ways: the Shokaku's 25 mm triples, long and short barrelled) stands
    // on its own.
    // So does one finding two or more barrels side by side (a rod or rail
    // read for a barrel is one): the Baltimore's Bofors, drawn trained
    // every way, some near astern.
    const pair = (r) => r && r.off === undefined && Math.abs(r.pitch) <= 35 * DEG
      && (read.filter(([, q]) => q !== r && agrees(q, r)).length >= 1 || r.muzzles.length >= 2)
      && (!expect || expect.includes(r.muzzles.length) || r.muzzles.length >= Math.min(2, R.muzzles.length));
    for (const [i, p] of pieces) {
      let r = got.get(i);
      if (r !== R && pair(r) && !agrees(r, R)) { out.set(i, piece1(p, r)); nOwn++; continue; }
      if (r !== R) {
        const was = r && r.off === undefined && agrees(r, R);
        const g2 = read1(kind, p, hint);
        if (g2 && g2.off === undefined && (agrees(g2, R) || (R.muzzles.length >= 3 && g2.muzzles.length === R.muzzles.length - 1
          && agrees({ ...g2, muzzles: R.muzzles }, R)))) { r = g2; if (was) nOwn++; else { nGuided++; say(`${i < 0 ? kind : `${kind} ${i}`} (guided)`, r); } }
        else if (was) nOwn++;
        else r = null;
      } else nOwn++;
      if (r) out.set(i, piece1(p, r)); else { nWhole++; if (own.turn && own.turn[i]) out.set(i, p); }
    }
    // A piece no reading splits, standing on the same foot as one that split
    // (as tall, its bottom 0.3 m as broad: the Essex's Oerlikons drawn with
    // their barrels straight up), takes that one's piece, set down to its
    // own foot.
    const shape = (p) => {
      const m = decode(p.house);
      let y0 = Infinity, y1 = -Infinity;
      for (let j = 1; j < m.P.length; j += 3) { y0 = Math.min(y0, m.P[j]); y1 = Math.max(y1, m.P[j]); }
      const r = [];
      for (let j = 0; j < m.P.length; j += 3) if (m.P[j + 1] < y0 + 0.3) r.push(Math.hypot(m.P[j], m.P[j + 2]));
      r.sort((a, b) => a - b);
      return { y0, h: y1 - y0, foot: r.length ? r[Math.floor(r.length * 0.95)] : 0 };
    };
    const split = [...out].filter(([, q]) => q.elevated);
    const shapes = new Map();
    const shapeOf = (i, p) => { if (!shapes.has(i)) shapes.set(i, shape(p)); return shapes.get(i); };
    const orig = new Map(pieces);
    if (split.length) for (const [i, p] of pieces) {
      if (out.has(i)) continue;
      const a = shapeOf(`w${i}`, p);
      const twin = split.find(([j]) => {
        const b = shapeOf(`o${j}`, orig.get(j));
        return Math.abs(a.h - b.h) < 0.15 && Math.abs(a.foot - b.foot) < 0.12;
      });
      if (!twin) continue;
      const [j, q] = twin, dy = a.y0 - shapeOf(`o${j}`, orig.get(j)).y0;
      const hm = decode(q.house);
      for (let k = 1; k < hm.P.length; k += 3) hm.P[k] += dy;
      const { yaw: _y, ...qq } = q;
      out.set(i, { ...qq, house: encode(hm), trunnion: [q.trunnion[0], +(q.trunnion[1] + dy).toFixed(3), q.trunnion[2]] });
      nWhole--; nGuided++;
      report.push(`${i < 0 ? kind : `${kind} ${i}`}: drawn as ${j < 0 ? 'the template' : `mounting ${j}`}, ${dy.toFixed(2)} m down to its own foot`);
    }
    const fix = (p) => {
      if (!p || !turret || !p.yaw) return p;
      const { yaw: _y, ...rest } = p;
      return rest; // a turret idles on its class's stow, whatever way the model drew it
    };
    GUNS[kind] = each !== undefined
      ? { ...fix(out.get(-1) || base), each: each.map((e, i) => (e ? fix(out.get(i) || e) : e)) }
      : fix(out.get(-1) || base);
    report.push(`${kind}: ${nOwn} read alike, ${nGuided} read again guided by ${ref[0] < 0 ? 'the template' : `mounting ${ref[0]}`}, ${nWhole} left whole`);
  }
  // A whole piece drawn with its barrel straight up had its muzzle set at
  // its foot (its furthest point out): put it at the barrel's top.
  const footed = (p) => {
    if (!p || p.guns || !p.house || !p.muzzles || !p.muzzles.length) return p;
    const m = decode(p.house), t = p.trunnion || [0, 0, 0];
    let y0 = Infinity, top = null;
    for (let j = 0; j < m.P.length; j += 3) {
      y0 = Math.min(y0, m.P[j + 1]);
      if (!top || m.P[j + 1] > top[1]) top = [m.P[j], m.P[j + 1], m.P[j + 2]];
    }
    if (!p.muzzles.every((q) => q[1] + t[1] < y0 + 0.25 * (top[1] - y0))) return p;
    return { ...p, muzzles: [[+(top[0] - t[0]).toFixed(3), +(top[1] - t[1]).toFixed(3), +(top[2] - t[2]).toFixed(3)]] };
  };
  for (const [kind, g] of Object.entries(GUNS)) {
    if ((kinds && !kinds.includes(kind)) || /tube|torp/i.test(kind) || /^main/.test(kind)) continue;
    const { each, ...base } = g;
    const nb = footed(base), ne = each && each.map((e) => footed(e));
    const moved = (nb !== base ? 1 : 0) + (ne ? ne.filter((e, i) => e !== each[i]).length : 0);
    if (moved) { report.push(`${kind}: ${moved} drawn standing up, muzzle moved from its foot to its top`); GUNS[kind] = each !== undefined ? { ...nb, each: ne } : nb; }
  }
  for (const r of report) log(r);
  if (!dry) {
    src = src.replace(re, () => `export const ${mm[1]} = ${JSON.stringify(GUNS)};`);
    writeFileSync(file, src);
  }
  return report;
}

/**
 * Each ship's own options, by kind: `skip` (left whole: the rules read it
 * wrong), `trunnion: [y, z]`, `minL`, `slim`, `front`, `noTurn`.
 */
export const SHIPS = {
  // SM-20-ZIF: two pairs one over the other, the lower welded into the
  // shield; one cradle turning between them, inside the shield.
  stalingrad: { aa45: { trunnion: [1.76, 0.6] } },
  // Read wrong on every mounting (sheets of 20 Dec 2026): left whole.
  algerie: { sec: { skip: true } },
  frithjof: { aa30: { skip: true } },
  // No.1 and No.3 were cut standing backwards (No.1 reads so); No.3 (the
  // model draws her sleeve and no barrel) is turned, and its own reading,
  // turned, took her breech end for her muzzle; No.4 (360) only has her
  // muzzle put back on her sleeve's tip
  tenryu: { main: { ref: -1, turn: { 2: 180, 3: 360 }, bad: [2] } },
  kgv2: { pom: { skip: true } },
  shinano: { rk: { skip: true } },
  // her first two 100 mm: turned onto their barrels, which a deck rail hid
  kirov: { sec: { turn: { '-1': -11.5, 1: 5.4 }, bad: [-1, 1] } },
  yukikaze2: { aa3: { skip: true } },
  // casemates 4 and 13: barrels drawn 25 deg off and read from the breech
  nagato: { sec: { turn: { 4: -25, 13: 25 }, bad: [4, 13] } },
  // `bad`: mountings whose own reading took a rail for barrels
  baltimore2: { quad: { bad: [1] } },
};

/** How many barrels her datasheet gives each kind of mounting, where its name says. */
export async function expected(ship) {
  const { SHIP_CLASSES } = await import(pathToFileURL(path.join(ROOT, 'shared/ships.js')).href);
  const C = SHIP_CLASSES[ship] || SHIP_CLASSES[ship.replace(/\d+$/, '')];
  if (!C) return {};
  const count = (name) => {
    const n = name.toLowerCase();
    if (/octuple|eight/.test(n)) return 8;
    if (/sextuple/.test(n)) return 6;
    if (/quad|vierling/.test(n)) return 4;
    if (/triple/.test(n)) return 3;
    if (/twin|zwilling|double/.test(n)) return 2;
    if (/single/.test(n)) return 1;
    return null;
  };
  const out = {}, unknown = new Set();
  const add = (piece, name) => {
    if (!piece) return;
    const c = count(name || '');
    if (c === null) { unknown.add(piece); return; }
    (out[piece] = out[piece] || []).includes(c) || out[piece].push(c);
  };
  for (const g of (C.aa && C.aa.guns) || []) { add(g.piece, g.name); for (const m of g.mounts || []) if (m.piece) add(m.piece, g.name); }
  if (C.secondary) { add(C.secondary.piece, C.secondary.name); for (const m of C.secondary.mounts || []) if (m.piece) add(m.piece, C.secondary.name); }
  for (const k of unknown) delete out[k];
  return out;
}

/**
 * Breeches and strays behind the trunnion of a gun in a gunhouse: raised,
 * they swing down out through its floor (the Nagato's, the Lion's) or carry
 * a stray rod far behind it (the Nevada's, the Musashi's). In a gunhouse
 * (its roof over the trunnion) whatever of the cradle lies further behind
 * the trunnion than it stands over the house's floor is cut off: it is
 * inside the house at rest.
 */
export function clipTails(file, { dry = false, log = console.log } = {}) {
  let src = readFileSync(file, 'utf8');
  const re = /^export const ((?:[A-Z0-9]+_)?GUNS) = (.*);$/m;
  const mm = src.match(re);
  const GUNS = JSON.parse(mm[2]);
  const one = (label, p) => {
    if (!p || !p.guns || !p.house || /tube|torp/i.test(label)) return p;
    const h = decode(p.house), g = decode(p.guns), [tx, ty, tz] = p.trunnion;
    let roof = -Infinity, floor = Infinity;
    for (let i = 0; i < h.P.length; i += 3) {
      const x = h.P[i], y = h.P[i + 1], z = h.P[i + 2];
      if (Math.abs(x - tx) < 1.5 && z < tz && z > tz - 4) { roof = Math.max(roof, y); if (y < ty) floor = Math.min(floor, y); }
    }
    if (!(roof > ty + 0.3)) return p;
    const k = Math.max(0.05, (floor === Infinity ? 0.3 : ty - floor) - 0.08);
    let minz = 0;
    for (let i = 0; i < g.P.length; i += 3) minz = Math.min(minz, g.P[i + 2]);
    if (minz > -k - 0.1) return p;
    const c = clipBehind(g, -k);
    log(`${label}: cradle cut ${k.toFixed(2)} m behind its trunnion (reached ${(-minz).toFixed(2)}), ${(g.T.length - c.T.length) / 3} faces off`);
    return { ...p, guns: encode(c) };
  };
  for (const [kind, gp] of Object.entries(GUNS)) {
    const { each, ...base } = gp;
    const nb = one(kind, base);
    GUNS[kind] = each !== undefined ? { ...nb, each: each.map((e, i) => (e ? one(`${kind} ${i}`, e) : e)) } : nb;
  }
  if (!dry) writeFileSync(file, src.replace(re, () => `export const ${mm[1]} = ${JSON.stringify(GUNS)};`));
}

if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) {
  if (process.argv[2] === '--tails') {
    for (const ship of process.argv.slice(3)) {
      console.log(`== ${ship}`);
      clipTails(path.join(ROOT, `client/js/render/${ship}Hull.data.js`), { dry: !!process.env.DRY });
    }
    process.exit(0);
  }
  const [ship, ...kinds] = process.argv.slice(2);
  if (!ship) { console.log('node build/elevate-whole.mjs <ship> [kind ...]'); process.exit(1); }
  const file = path.join(ROOT, `client/js/render/${ship}Hull.data.js`);
  await elevateShip(file, { kinds: kinds.length ? kinds : null, dry: !!process.env.DRY, opts: { kinds: SHIPS[ship] || {}, expect: await expected(ship) } });
}
