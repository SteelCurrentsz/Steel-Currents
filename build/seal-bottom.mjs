// A ship's bottom as one faired skin, joined corner to corner to everything
// round it, for a model whose hull is drawn in sections that don't meet (the
// Iowa's, the Montana's, the Maine's) or whose bottom and side meet on
// outlines of their own (the Midway's). Used as (or in) a kriss-hull `reshape`,
// in her own metres, her waterline at y = 0.
//
// build/loft-bottom.mjs reads her side at even heights and meets her side and
// her ends edge to edge; this reads each section round from her waterline's
// middle (so flat bottom and bilge are read as closely as her side), eases it
// along her, and laces the skin's border to the very corners of the plating it
// meets -- her side's along her waterline, her stern's at `aft`, her bow's at
// `fore` -- so there is no edge without its neighbour.
//
//   aft, fore  the skin's ends (m), each inside a section drawn whole (SEALDBG=1 prints the
//              outline met there)
//   blend      metres in from each end over which the easing comes on (16)
//   sigma      how far along her each reading is eased (m, 5)
//   dz         metres between stations (2)
//   rays       readings a side from waterline to keel (30)
//   xc         her hull's middle, where the model stands off x = 0
//   broad      a run of faces reaching this far out on both sides of her is
//              her hull (6); her bilge keels, shafts, skegs and rudders are not
//   foot       how far into the skin what is fitted to her bottom is let (0.12)
//   also       (lo, hi, node) => true: other runs that are her hull's (a
//              waterline band drawn a side at a time)
export function sealBottom(model, { aft, fore, blend = 16, sigma = 5, dz = 2, rays = 30, xc = 0, broad = 6, foot = 0.12, also = null }) {
  const { P } = model;
  // ---- her hull's own runs of faces --------------------------------------------
  const nf = model.T.length / 3, ids = new Map();
  const key = (v) => `${Math.round(P[v * 3] * 1000)},${Math.round(P[v * 3 + 1] * 1000)},${Math.round(P[v * 3 + 2] * 1000)}`;
  const pid = new Int32Array(P.length / 3);
  for (let v = 0; v < pid.length; v++) { const k = key(v); let q = ids.get(k); if (q === undefined) ids.set(k, q = ids.size); pid[v] = q; }
  const up = Int32Array.from({ length: ids.size }, (_, i) => i);
  const top = (a) => { while (up[a] !== a) { up[a] = up[up[a]]; a = up[a]; } return a; };
  for (let t = 0; t < nf; t++) for (let k = 1; k < 3; k++) up[top(pid[model.T[t * 3 + k]])] = top(pid[model.T[t * 3]]);
  const runs = new Map();
  for (let t = 0; t < nf; t++) {
    const r = top(pid[model.T[t * 3]]);
    let q = runs.get(r);
    if (!q) runs.set(r, q = { lo: [Infinity, Infinity, Infinity], hi: [-Infinity, -Infinity, -Infinity], node: model.L[t] });
    for (let k = 0; k < 3; k++) for (let c = 0; c < 3; c++) { const x = P[model.T[t * 3 + k] * 3 + c]; q.lo[c] = Math.min(q.lo[c], x); q.hi[c] = Math.max(q.hi[c], x); }
  }
  const isHull = (q) => q.lo[1] < -0.05 && ((q.lo[0] < -broad && q.hi[0] > broad) || (also && also(q.lo, q.hi, q.node)));
  let S = Uint8Array.from({ length: nf }, (_, t) => (isHull(runs.get(top(pid[model.T[t * 3]]))) ? 1 : 0));
  // ---- cut along her waterline, down her middle and across her at both ends --------------------------
  const cut = (c, at) => {
    const T = model.T, made = new Map(), T2 = [], G2 = [], L2 = [], M2 = [], S2 = [];
    const cross = (a, b) => {
      // Two faces that share an edge by where it lies, not by number, get one point.
      const ka = key(a), kb = key(b), k = ka < kb ? `${ka}|${kb}` : `${kb}|${ka}`;
      if (made.has(k)) return made.get(k);
      if (ka > kb) [a, b] = [b, a];
      const s = (at - P[a * 3 + c]) / (P[b * 3 + c] - P[a * 3 + c]), w = P.length / 3;
      const mix = (A, n) => { for (let q = 0; q < n; q++) A.push(A[a * n + q] + (A[b * n + q] - A[a * n + q]) * s); };
      mix(P, 3); P[w * 3 + c] = at; mix(model.N, 3); mix(model.NS, 3); mix(model.UV, 2);
      made.set(k, w);
      return w;
    };
    for (let t = 0; t < T.length / 3; t++) {
      const v = [T[t * 3], T[t * 3 + 1], T[t * 3 + 2]];
      const put = (a, b, d) => { T2.push(a, b, d); G2.push(model.G[t]); L2.push(model.L[t]); M2.push(model.M[t]); S2.push(S[t]); };
      const sd = v.map((i) => { const d = P[i * 3 + c] - at; return Math.abs(d) < 1e-6 ? 0 : Math.sign(d); });
      if (!S[t] || !(sd.includes(1) && sd.includes(-1))) { put(...v); continue; }
      const hi = [], lo = [];
      for (let k = 0; k < 3; k++) {
        const n = (k + 1) % 3;
        if (sd[k] >= 0) hi.push(v[k]);
        if (sd[k] <= 0) lo.push(v[k]);
        if (sd[k] * sd[n] < 0) { const w = cross(v[k], v[n]); hi.push(w); lo.push(w); }
      }
      for (const poly of [hi, lo]) for (let k = 1; k + 1 < poly.length; k++) put(poly[0], poly[k], poly[k + 1]);
    }
    model.T = T2; model.G = G2; model.L = L2; model.M = M2; S = Uint8Array.from(S2);
  };
  cut(1, 0); cut(0, xc); cut(2, aft); cut(2, fore);
  // ---- what the skin takes the place of ------------------------------------------------
  const T = model.T, NF = T.length / 3;
  const mid = (t, c) => (P[T[t * 3] * 3 + c] + P[T[t * 3 + 1] * 3 + c] + P[T[t * 3 + 2] * 3 + c]) / 3;
  const old = [], stay = [];
  for (let t = 0; t < NF; t++) (S[t] && mid(t, 1) < 0 && mid(t, 2) > aft && mid(t, 2) < fore ? old : stay).push(t);
  if (!old.length) throw new Error('sealBottom: found none of her hull');
  // ---- her section at z, read round from (xc, 0) ------------------------------------
  const RAY = Array.from({ length: rays + 1 }, (_, k) => (k / rays) * Math.PI / 2);
  const read = (z) => {
    const segs = [];
    for (let t = 0; t < NF; t++) {
      if (!S[t]) continue;
      const pts = [];
      for (let k = 0; k < 3; k++) {
        const a = T[t * 3 + k] * 3, b = T[t * 3 + (k + 1) % 3] * 3;
        if ((P[a + 2] - z) * (P[b + 2] - z) >= 0) continue;
        const s = (z - P[a + 2]) / (P[b + 2] - P[a + 2]);
        pts.push([P[a] + (P[b] - P[a]) * s - xc, P[a + 1] + (P[b + 1] - P[a + 1]) * s]);
      }
      if (pts.length === 2 && Math.min(pts[0][1], pts[1][1]) < 0.5) segs.push(pts);
    }
    return [1, -1].map((side) => RAY.map((th, k) => {
      // A hair off her waterline and her centreline, where the ray would run along an edge.
      const h = Math.min(Math.PI / 2 - 1e-4, Math.max(1e-4, th)), dx = Math.cos(h) * side, dy = -Math.sin(h);
      let r = 0;
      for (const [a, b] of segs) {
        const ex = b[0] - a[0], ey = b[1] - a[1], det = dx * ey - dy * ex;
        if (Math.abs(det) < 1e-12) continue;
        const d = (a[0] * ey - a[1] * ex) / det, u = (a[0] * dy - a[1] * dx) / det;
        if (u >= -1e-6 && u <= 1 + 1e-6 && d > r) r = d;
      }
      return r;
    }));
  };
  // Read every half metre, a crack between sections taking its neighbours'.
  const step = 0.5, n = Math.round((fore - aft) / step), at = [];
  for (let i = 0; i <= n; i++) at.push(read(aft + i * step + (i === 0 ? 1e-3 : i === n ? -1e-3 : 1.3e-3)));
  let bridged = 0;
  for (const s of [0, 1]) for (let k = 0; k <= rays; k++) for (let i = 1; i < n; i++) {
    const m = (at[i - 1][s][k] + at[i + 1][s][k]) / 2;
    if (at[i][s][k] < m - 0.5) { at[i][s][k] = m; bridged++; }
  }
  // Eased along her, by less and less toward the ends and the waterline.
  const W = Math.ceil(3 * sigma / step), smooth = (t) => { t = Math.min(1, Math.max(0, t)); return t * t * (3 - 2 * t); };
  const easedAt = (i, s, k) => {
    let a = 0, w = 0;
    // Mirrored past either end, so an end doesn't pull it in.
    for (let q = -W; q <= W; q++) {
      const j = Math.min(n, Math.max(0, i + q)), g = Math.exp(-0.5 * (q * step / sigma) ** 2);
      a += g * at[j][s][k]; w += g;
    }
    return a / w;
  };
  const value = (i, s, k) => {
    const z = i * step, L = n * step;
    const w = smooth(z / blend) * smooth((L - z) / blend) * smooth(k / (rays * 0.2));
    return at[i][s][k] * (1 - w) + easedAt(i, s, k) * w;
  };
  // ---- the skin ---------------------------------------------------------------------------
  const T2 = [], from = old[0], split = new Set();
  let gap = 0;
  const point = (x, y, z) => { const w = P.length / 3; P.push(x, y, z); model.N.push(0, -1, 0); model.NS.push(NaN, NaN, NaN); model.UV.push(model.UV[T[from * 3] * 2], model.UV[T[from * 3] * 2 + 1]); return w; };
  const d2 = (a, b) => (P[a * 3] - P[b * 3]) ** 2 + (P[a * 3 + 1] - P[b * 3 + 1]) ** 2 + (P[a * 3 + 2] - P[b * 3 + 2]) ** 2;
  // Wound to look out from her middle.
  const face = (a, b, c) => {
    if (key(a) === key(b) || key(b) === key(c) || key(a) === key(c)) return;
    const A = a * 3, B = b * 3, C = c * 3;
    const u = [0, 1, 2].map((q) => P[B + q] - P[A + q]), v = [0, 1, 2].map((q) => P[C + q] - P[A + q]);
    const nx = u[1] * v[2] - u[2] * v[1], ny = u[2] * v[0] - u[0] * v[2];
    T2.push(...(nx * ((P[A] + P[B] + P[C]) / 3 - xc) + ny * ((P[A + 1] + P[B + 1] + P[C + 1]) / 3 + 1) >= 0 ? [a, b, c] : [a, c, b]));
  };
  const stations = [];
  for (let z = dz; z < fore - aft - dz / 2; z += dz) stations.push(Math.round(z / step));
  const keelPt = stations.map((i) => point(xc, -(value(i, 0, rays) + value(i, 1, rays)) / 2, aft + i * step));
  // The border she meets: every edge of the plating that stays lying on the cut.
  const border = (c, atC, keep) => {
    const next = new Map();
    for (const t of stay) {
      if (!S[t] && !split.has(t)) continue;
      for (let k = 0; k < 3; k++) {
        const a = T[t * 3 + k], b = T[t * 3 + (k + 1) % 3];
        if (Math.abs(P[a * 3 + c] - atC) > 1e-5 || Math.abs(P[b * 3 + c] - atC) > 1e-5 || !keep(a) || !keep(b)) continue;
        next.set(`${key(a)}|${key(b)}`, [a, b]);
      }
    }
    return [...next.values()];
  };
  const angle = (v) => Math.atan2(-P[v * 3 + 1], Math.abs(P[v * 3] - xc));
  const breadth = (v) => Math.abs(P[v * 3] - xc);
  /** One line of corners along a border, walked edge by edge in the order of
   *  `u`: joined edges followed, the outermost (`d`) taken where one run ends
   *  and another begins. Where the next run was already under way it is
   *  split there, so the line has a corner of both. `free`: joined edges are
   *  followed whichever way they turn (the walls of a recess in her bottom). */
  const walk = (edges, u, d, free = false) => {
    const E = [];
    for (const [a, b] of edges) if (Math.abs(u(a) - u(b)) > 1e-7) E.push(u(a) < u(b) ? [a, b] : [b, a]);
    const starts = new Map();
    for (const e of E) { const k = key(e[0]); if (!starts.has(k)) starts.set(k, []); starts.get(k).push(e); }
    const over = (e, x) => d(e[0]) + (d(e[1]) - d(e[0])) * ((x - u(e[0])) / (u(e[1]) - u(e[0])));
    const best = (L, x) => L.reduce((m, e) => (over(e, x) > over(m, x) ? e : m));
    const u0 = Math.min(...E.map((e) => u(e[0])));
    let e = best(E.filter((q) => u(q[0]) < u0 + 1e-3), u0);
    const line = [e[0], e[1]];
    let breaks = 0;
    const joined = new Map(), been = new Set(line.map(key));
    if (free) for (const [a, b] of edges) for (const [p, q] of [[a, b], [b, a]]) { if (!joined.has(key(p))) joined.set(key(p), []); joined.get(key(p)).push(q); }
    for (;;) {
      const p = line[line.length - 1], x = u(p), on = starts.get(key(p));
      const to = (joined.get(key(p)) || []).filter((q) => !been.has(key(q)));
      if (to.length) { const q = to.reduce((m, v) => (u(v) > u(m) ? v : m)); been.add(key(q)); line.push(q); continue; }
      if (free && breadth(p) < 2e-3) break;
      if (on) { line.push(best(on, x + 1e-3)[1]); continue; }
      const under = E.filter((q) => u(q[0]) <= x + 1e-6 && u(q[1]) > x + 2e-3);
      if (under.length) {
        e = best(under, x);
        const w = x - u(e[0]) > 0.02 ? splitAt(e[0], e[1], (x - u(e[0])) / (u(e[1]) - u(e[0]))) : e[0];
        if (Math.sqrt(d2(p, w)) > 0.05) { breaks++; console.log(`  a step of ${Math.sqrt(d2(p, w)).toFixed(2)} m at ${[0, 1, 2].map((c) => P[p * 3 + c].toFixed(2))}`); }
        line.push(w, e[1]);
        continue;
      }
      const next = E.filter((q) => u(q[0]) > x);
      if (!next.length) break;
      const x1 = Math.min(...next.map((q) => u(q[0])));
      e = best(next.filter((q) => u(q[0]) < x1 + 1e-3), x1);
      if (Math.sqrt(d2(p, e[0])) > 0.05) { breaks++; console.log(`  a gap of ${Math.sqrt(d2(p, e[0])).toFixed(2)} m at ${[0, 1, 2].map((c) => P[p * 3 + c].toFixed(2))}`); }
      line.push(e[0], e[1]);
    }
    gap += breaks;
    return line;
  };
  /** A corner put in the middle of an edge of the plating that stays. */
  const splitAt = (a, b, s) => {
    const w = P.length / 3, ka = key(a), kb = key(b);
    const mix = (A, n) => { for (let q = 0; q < n; q++) A.push(A[a * n + q] + (A[b * n + q] - A[a * n + q]) * s); };
    mix(P, 3); mix(model.N, 3); mix(model.NS, 3); mix(model.UV, 2);
    for (const t of stay.slice()) for (let k = 0; k < 3; k++) {
      const i = t * 3 + k, j = t * 3 + (k + 1) % 3, o = T[t * 3 + (k + 2) % 3], p = key(T[i]), q = key(T[j]);
      if (!((p === ka && q === kb) || (p === kb && q === ka))) continue;
      const v = T[j], t2 = T.length / 3;
      T[j] = w; T.push(w, v, o);
      model.G.push(model.G[t]); model.L.push(model.L[t]); model.M.push(model.M[t]); split.add(t2); stay.push(t2);
      break;
    }
    return w;
  };
  const mids = [];
  for (const s of [0, 1]) {
    const side = s ? -1 : 1, on = (v) => (P[v * 3] - xc) * side > -1e-4;
    const grid = stations.map((i, q) => RAY.map((th, k) => (k === rays ? keelPt[q] : k === 0 ? -1
      : point(xc + side * Math.cos(th) * value(i, s, k), -Math.sin(th) * value(i, s, k), aft + i * step))));
    for (let i = 0; i + 1 < grid.length; i++) for (let k = 1; k < rays; k++) {
      const a = grid[i][k], b = grid[i + 1][k], c = grid[i + 1][k + 1], d = grid[i][k + 1];
      if (d2(a, c) <= d2(b, d)) { face(a, b, c); face(a, c, d); } else { face(a, b, d); face(b, c, d); }
    }
    const loop = (z) => walk(border(2, z, (v) => on(v) && P[v * 3 + 1] < 1e-5), angle, (v) => Math.hypot(P[v * 3] - xc, P[v * 3 + 1]), true);
    const loops = [loop(aft), loop(fore)];
    if (process.env.SEALDBG) for (const l of loops) console.log('  end', l.map((v) => `${P[v * 3].toFixed(2)},${P[v * 3 + 1].toFixed(2)}`).join(' '));
    // Her waterline.
    const water = walk(border(1, 0, (v) => on(v) && P[v * 3 + 2] > aft - 1e-5 && P[v * 3 + 2] < fore + 1e-5), (v) => P[v * 3 + 2], breadth);
    // One border right round: keel to waterline aft, along her, down to her keel forward.
    const outer = [...loops[0].slice().reverse(), ...water, ...loops[1]].filter((v, i, A) => !i || key(v) !== key(A[i - 1]));
    const inner = [...grid[0].slice(1).reverse(), ...grid.slice(1, -1).map((r) => r[1]), ...grid[grid.length - 1].slice(1)];
    let i = 0, j = 0;
    while (i + 1 < outer.length || j + 1 < inner.length) {
      const a = i + 1 < outer.length ? d2(outer[i + 1], inner[j]) : Infinity, b = j + 1 < inner.length ? d2(outer[i], inner[j + 1]) : Infinity;
      if (a <= b) { face(outer[i], outer[i + 1], inner[j]); i++; } else { face(outer[i], inner[j + 1], inner[j]); j++; }
    }
    // Where the model's two sides stop short of her centreline at an end, across to it.
    for (const [z, q] of [[aft, 0], [fore, keelPt.length - 1]]) { const l = loops[q ? 1 : 0], e = l[l.length - 1]; if (breadth(e) > 2e-3) mids.push([e, keelPt[q], z]); }
  }
  for (const z of [aft, fore]) { const m = mids.filter((x) => x[2] === z); if (m.length === 2) face(m[0][0], m[1][0], m[0][1]); }
  // What is fitted to her bottom (a bilge keel, a skeg, a shaft's bossing)
  // stood on the plating that was there: its open feet are let a hand into the
  // skin, so no light shows between them.
  {
    const edge = new Map(), left = stay.filter((t) => !S[t] && !split.has(t));
    for (const t of left) for (let k = 0; k < 3; k++) {
      const a = T[t * 3 + k], b = T[t * 3 + (k + 1) % 3], A = key(a), B = key(b), e = A < B ? `${A}|${B}` : `${B}|${A}`;
      edge.set(e, edge.has(e) ? null : [A, B]);
    }
    const open = new Set([...edge.values()].filter(Boolean).flat()), seen = new Set();
    let feet = 0;
    for (const t of left) for (let k = 0; k < 3; k++) {
      const v = T[t * 3 + k];
      if (seen.has(v)) continue;
      seen.add(v);
      const x = P[v * 3] - xc, y = P[v * 3 + 1], z = P[v * 3 + 2];
      if (y > -0.3 || z < aft + 1 || z > fore - 1 || !open.has(key(v))) continue;
      const f = (z - aft) / step, i = Math.floor(f), g = Math.atan2(-y, Math.abs(x)) / (Math.PI / 2) * rays, q = Math.min(rays - 1, Math.floor(g)), s = x < 0 ? 1 : 0;
      const R = (value(i, s, q) * (1 - g + q) + value(i, s, q + 1) * (g - q)) * (1 - f + i) + (value(i + 1, s, q) * (1 - g + q) + value(i + 1, s, q + 1) * (g - q)) * (f - i);
      const r = Math.hypot(x, y);
      if (r < R - foot || r > R + 0.6) continue;
      const m = (R - foot) / r;
      P[v * 3] = xc + x * m; P[v * 3 + 1] = y * m; feet++;
    }
    if (feet) console.log(`bottom: ${feet} corners of what is fitted to it let into the skin`);
  }
  const pick = (A) => { const o = stay.map((t) => A[t]); for (let i = 0; i < T2.length / 3; i++) o.push(A[from]); return o; };
  const T3 = []; for (const t of stay) T3.push(T[t * 3], T[t * 3 + 1], T[t * 3 + 2]);
  model.G = pick(model.G); model.L = pick(model.L); model.M = pick(model.M);
  model.T = T3.concat(T2);
  console.log(`bottom: ${old.length} faces under water replaced by one skin of ${T2.length / 3}, z ${aft} to ${fore}, ${bridged} readings bridged, ${gap} breaks in her side`);
}
