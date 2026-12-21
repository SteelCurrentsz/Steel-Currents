// A ship's bottom made whole, for a model that draws her hull in sections
// (bow, amidships, stern), each closed off on its own, whose bottoms do not
// meet under her waterline: where one ends and the next begins there is a
// step and a crack, open to her insides. Used as (or in) a kriss-hull
// `reshape`, in her own metres, her waterline at y = 0.
//
// Under her waterline, from `aft` to her forefoot, the sections' plating is
// taken off and she is plated again in one skin lofted through her own
// sections: at every station, how far out the outermost of them stands at
// each height and how deep the deepest goes, eased along her length so the
// steps between them are faired out. At her waterline the skin meets her side
// exactly where the model has it; aft of `aft`, her stern's own plating.
//
//   hull      RegExp naming the model's hull sections (node or group name), or
//             an array of their node numbers where the names don't tell them
//             apart (a model whose every piece is "Material2")
//   aft       where the new skin starts, forward of her skegs and screws (m)
//   levels    heights her side is read at, keel to waterline (24)
//   fair      stations either side her sides are eased over (7)
//   forefoot  metres over which her keel sweeps up to her stem (18)
//   fineBow   metres abaft her stem over which the skin follows her own
//             sections (both sides alike) and not the eased ones: easing
//             there swelled her fine entry into a blunt nose (0, off)
//   fore      where the new skin ends, when her bow is to keep its own plating
//             (the Revenge's, whose bow was drawn true and only her midbody
//             lopsided): forward of it her own plating, met as at `aft`
//   keelEase  metres either side her keel is eased over (3): a model whose
//             sections' bottoms stand a metre apart (the Aki's) wants tens,
//             so her keel slopes gently from one depth to the next; held at
//             her own depth at `aft` and `fore`, eased into it over keelEase/2
//   deepen    true: where her eased keel runs under a section's own bottom,
//             her side is read at that bottom instead of where it is not,
//             so the skin carries the bottom's breadth down to her keel and
//             is not pinched to a ridge there (default off)
//   aftBlend  metres forward of `aft` over which the skin goes over from her
//             own section, as the model draws it, to the lofted one (0, off).
//             At `aft` her bottom is then read across as it stands (a tunnel
//             stern's twin skegs and the tunnels between them, her two sides
//             as they are), so the skin meets her stern's plating with no
//             slot; and her sections are cut at `aft` first, so no face of
//             hers runs on forward of it through the skin. (The Tillman's and
//             the Oregon's: started where the tunnels were, it filled them
//             and left their roofs open to her insides.)
//   across    points the bottom is read at across each side with aftBlend (48)
//   corners   true: her side is also read at each height where her own
//             section at `aft` turns a corner (a hair over and under it), as
//             well as at the `levels` even heights; read only at those, the
//             Revenge's skeg meeting her bottom (y -5.18, between two of
//             them) was cut across, and the triangle left between the skin's
//             last ring and her stern's own plating stood open (default off)
export function loftBottom(model, { hull, aft, fore = Infinity, levels = 24, fair = 7, forefoot = 18, fineBow = 0, dz = 1, keelEase = 3, deepen = false, aftBlend = 0, across = 48, corners = false }) {
  const { P, UV, j } = model;
  const WATERLINE = 0;
  const nameOf = (t) => `${j.nodes[model.L[t]]?.name || ''}|${j.nodes[model.G[t]]?.name || ''}`;
  const nodes = Array.isArray(hull) ? new Set(hull) : null;
  const isHull = nodes ? (t) => nodes.has(model.L[t]) || nodes.has(model.G[t]) : (t) => nameOf(t).split('|').some((n) => hull.test(n));
  // Her sections cut along her waterline first, so every face of theirs is
  // wholly over it or wholly under it, and none hangs down past the new skin
  // (and, with aftBlend, across her at `aft`).
  const cutAlong = (c, at, what) => {
    const T = model.T, nf = T.length / 3, made = new Map();
    const cross = (a, b) => {
      const key = a < b ? `${a},${b}` : `${b},${a}`;
      if (made.has(key)) return made.get(key);
      const s = (at - P[a * 3 + c]) / (P[b * 3 + c] - P[a * 3 + c]);
      const w = P.length / 3;
      P.push(...[0, 1, 2].map((q) => (q === c ? at : P[a * 3 + q] + (P[b * 3 + q] - P[a * 3 + q]) * s)));
      if (c === 1) model.N.push(0, 1, 0);
      else model.N.push(...[0, 1, 2].map((q) => model.N[a * 3 + q] + (model.N[b * 3 + q] - model.N[a * 3 + q]) * s));
      model.NS.push(...[0, 1, 2].map((q) => model.NS[a * 3 + q] + (model.NS[b * 3 + q] - model.NS[a * 3 + q]) * s));
      UV.push(UV[a * 2] + (UV[b * 2] - UV[a * 2]) * s, UV[a * 2 + 1] + (UV[b * 2 + 1] - UV[a * 2 + 1]) * s);
      made.set(key, w);
      return w;
    };
    const T2 = [], G2 = [], L2 = [], M2 = [];
    let split = 0;
    for (let t = 0; t < nf; t++) {
      const v = [T[t * 3], T[t * 3 + 1], T[t * 3 + 2]];
      const sd = v.map((i) => Math.sign(P[i * 3 + c] - at));
      const keep = (a, b, d) => { T2.push(a, b, d); G2.push(model.G[t]); L2.push(model.L[t]); M2.push(model.M[t]); };
      if (!isHull(t) || !(sd.includes(1) && sd.includes(-1))) { keep(...v); continue; }
      split++;
      const up = [], down = [];
      for (let k = 0; k < 3; k++) {
        const a = v[k];
        if (sd[k] >= 0) up.push(a);
        if (sd[k] <= 0) down.push(a);
        if (sd[k] * sd[(k + 1) % 3] < 0) { const w = cross(a, v[(k + 1) % 3]); up.push(w); down.push(w); }
      }
      for (const poly of [up, down]) for (let k = 1; k + 1 < poly.length; k++) keep(poly[0], poly[k], poly[k + 1]);
    }
    model.T = T2; model.G = G2; model.L = L2; model.M = M2;
    console.log(`bottom: ${split} faces of her sections cut along ${what}`);
  };
  cutAlong(1, WATERLINE, 'her waterline');
  if (aftBlend > 0) cutAlong(2, aft, `z ${aft}`);
  const hullT = [];
  for (let t = 0; t < model.T.length / 3; t++) if (isHull(t)) hullT.push(t);
  if (!hullT.length) throw new Error('loftBottom: none of her model matches ' + hull);
  const bins = new Map();
  for (const t of hullT) {
    let z0 = Infinity, z1 = -Infinity;
    for (let k = 0; k < 3; k++) { const z = P[model.T[t * 3 + k] * 3 + 2]; z0 = Math.min(z0, z); z1 = Math.max(z1, z); }
    for (let b = Math.floor(z0); b <= Math.floor(z1); b++) { if (!bins.has(b)) bins.set(b, []); bins.get(b).push(t); }
  }
  /** Her section at z: the segments every hull piece cuts it in, (x, y). */
  const section = (z) => {
    const segs = [];
    for (const t of bins.get(Math.floor(z)) || []) {
      const pts = [];
      for (let k = 0; k < 3; k++) {
        const a = model.T[t * 3 + k], b = model.T[t * 3 + (k + 1) % 3];
        const za = P[a * 3 + 2], zb = P[b * 3 + 2];
        if ((za - z) * (zb - z) < 0) {
          const s = (z - za) / (zb - za);
          pts.push([P[a * 3] + (P[b * 3] - P[a * 3]) * s, P[a * 3 + 1] + (P[b * 3 + 1] - P[a * 3 + 1]) * s]);
        }
      }
      if (pts.length === 2) segs.push(pts);
    }
    return segs;
  };
  /** How far out to one side (+1 starboard, -1 port) her section reaches at y. */
  const reach = (segs, y, side) => {
    let m = 0;
    for (const [a, b] of segs) {
      if ((a[1] - y) * (b[1] - y) > 0 || a[1] === b[1]) continue;
      const x = a[0] + (b[0] - a[0]) * ((y - a[1]) / (b[1] - a[1]));
      if (x * side > m) m = x * side;
    }
    return m;
  };
  const st = [];
  for (let z = aft; z <= fore; z += dz) {
    const segs = section(z + 1e-3);
    let keel = 0;
    for (const s of segs) for (const p of s) if (p[1] < keel) keel = p[1];
    if (keel > -0.5) break;
    st.push({ z, keel, segs });
  }
  const ease = (arr, r) => arr.map((_, i) => {
    let s = 0, n = 0;
    for (let k = Math.max(0, i - r); k <= Math.min(arr.length - 1, i + r); k++) { s += arr[k]; n++; }
    return s / n;
  });
  const own = st.map((s) => s.keel);
  const keel = ease(own, Math.max(1, Math.round(keelEase / dz)));
  // Aft it is held where she meets her stern's plating; forward, the model's
  // square foot under her stem is swept up to it instead.
  keel[0] = st[0].keel;
  const capped = Number.isFinite(fore);
  if (capped) keel[st.length - 1] = st[st.length - 1].keel;
  // A long easing is brought back to her own depth toward either end, so the
  // skin meets her stern's (and her bow's) plating where it is.
  if (keelEase > 3) {
    const n = Math.max(1, Math.round(keelEase / 2 / dz));
    for (let i = 0; i < st.length; i++) {
      const toEnd = Math.min(i, capped ? st.length - 1 - i : Infinity);
      if (toEnd >= n) continue;
      const s = 0.5 - 0.5 * Math.cos(Math.PI * toEnd / n);
      keel[i] = own[i] * (1 - s) + keel[i] * s;
    }
  }
  const zStem = st[st.length - 1].z + dz;
  if (!capped) for (let i = 0; i < st.length; i++) {
    const s = (st[i].z - (zStem - forefoot)) / forefoot;
    if (s > 0) keel[i] *= Math.sqrt(1 - Math.min(1, s) ** 2) * 0.85 + 0.15 * (1 - s);
  }
  // A little rise of floor out to her bilge: the first height her side is
  // read at is a hand over her keel, or the rise reads as the bilge.
  // The heights, as parts of her depth from keel (0) to waterline (1).
  const EVEN = levels, F = Array.from({ length: levels + 1 }, (_, k) => k / levels);
  if (corners) {
    // Each side of her own section at `aft` read every centimetre up from
    // her keel; a corner is where it turns by more than 30 degrees.
    const K = st[0].keel, STEP = 0.01, EPS = 0.004, found = [];
    for (const side of [1, -1]) {
      const xs = [];
      for (let y = K + STEP; y < -STEP; y += STEP) xs.push([reach(st[0].segs, y, side), y]);
      const ang = (p, q) => Math.atan2(q[1] - p[1], q[0] - p[0]);
      for (let k = 1; k + 1 < xs.length; k++) {
        let turn = Math.abs(ang(xs[k], xs[k + 1]) - ang(xs[k - 1], xs[k]));
        if (turn > Math.PI) turn = 2 * Math.PI - turn;
        if (turn > Math.PI / 6) found.push(xs[k][1]);
      }
    }
    found.sort((a, b) => a - b);
    const ys = found.filter((y, k) => k === 0 || y - found[k - 1] > 0.05);
    for (const y of ys) for (const e of [-EPS, EPS]) {
      const f = 1 - (y + e) / K;
      if (f > F[1] && f < 1) F.push(f);
    }
    F.sort((a, b) => a - b);
    levels = F.length - 1;
    console.log(`bottom: her side read at ${ys.length} corners of her section at ${aft} too: y ${ys.map((y) => y.toFixed(2)).join(' ')}`);
  }
  const lv = (i, k) => (k ? keel[i] * (1 - F[k]) : keel[i] + Math.min(0.35, -keel[i] / EVEN * 0.6));
  // Under water she is given the outer of her two sides at every height,
  // both sides alike: a bottom drawn tilted let her insides out through it.
  // (`deepen`: read no deeper than a hand over the section's own bottom.)
  const at = (i, k) => (deepen ? Math.max(lv(i, k), st[i].keel + 0.05) : lv(i, k));
  const raws = [1, -1].map((side) => st.map((s, i) => Array.from({ length: levels + 1 }, (_, k) => reach(s.segs, at(i, k), side))));
  const sym = raws[0].map((r, i) => r.map((v, k) => Math.max(v, raws[1][i][k])));
  // A crack between two sections reads as nothing: each station takes the
  // outermost of itself and the one either side, which bridges it.
  const full = sym.map((r, i) => r.map((v, k) => Math.max(v, sym[i - 1]?.[k] ?? 0, sym[i + 1]?.[k] ?? 0)));
  for (let i = 0; i < 2; i++) full[i] = sym[i].slice();
  if (capped) for (let i = st.length - 2; i < st.length; i++) full[i] = sym[i].slice();
  const eased = [];
  for (let k = 0; k < levels; k++) eased[k] = ease(full.map((r) => r[k]), fair);
  const half = raws.map((raw) => {
    const out = raw.map((r) => r.slice());
    for (let k = 0; k < levels; k++) {
      const w = Math.min(1, (levels - k) / 3);
      for (let i = 1; i < st.length - (capped ? 1 : 0); i++) {
        const t = fineBow > 0 ? Math.min(1, Math.max(0, (zStem - st[i].z) / fineBow)) : 1;
        out[i][k] = raw[i][k] * (1 - w) + (eased[k][i] * t + sym[i][k] * (1 - t)) * w;
      }
    }
    return out;
  });
  // `aftBlend`: from her own section at `aft` to the lofted skin, eased
  // (a cosine) over that many metres: how far her own section at `aft` stands
  // off the lofted one, at each height and across her bottom, is carried
  // forward and dies away (read again at each station, it copied her
  // sections' own steps into the skin).
  const blend = st.map((s) => (aftBlend > 0 ? 0.5 + 0.5 * Math.cos(Math.PI * Math.min(1, (s.z - aft) / aftBlend)) : 0));
  const bottomAt = (segs, x) => {
    let m = Infinity;
    for (const [a, b] of segs) {
      if ((a[0] - x) * (b[0] - x) > 0 || a[0] === b[0]) continue;
      m = Math.min(m, a[1] + (b[1] - a[1]) * ((x - a[0]) / (b[0] - a[0])));
    }
    return m;
  };
  if (aftBlend > 0) for (let s = 0; s < 2; s++) for (let k = 0; k <= levels; k++) {
    // Lofted at `aft`, as at any other station.
    const w = Math.min(1, (levels - k) / 3);
    const L0 = k < levels ? raws[s][0][k] * (1 - w) + eased[k][0] * w : raws[s][0][k];
    const d = raws[s][0][k] - L0;
    for (let i = 1; i < st.length; i++) half[s][i][k] += d * blend[i];
  }
  /** Her bottom across one side (+1 starboard, -1 port) at station i, centreline out to her first height:
   *  read at the same distances out at every station (so a tunnel's walls run straight along her),
   *  those past her first height's breadth drawn in onto it. */
  const dxB = Math.max(...half.map((h) => Math.max(...h.map((r) => r[0])))) / across;
  const own0 = (x) => { const y = bottomAt(st[0].segs, x); return Number.isFinite(y) && y < 0 ? y : null; };
  const lofted = (i, side, ax) => keel[i] + (lv(i, 0) - keel[i]) * (ax / half[side > 0 ? 0 : 1][i][0]);
  const strip = (i, side) => {
    const X0 = half[side > 0 ? 0 : 1][i][0], out = [];
    for (let j = 1; j < across; j++) {
      const ax = Math.min(j * dxB, X0 * (1 - (across - j) * 1e-4));
      const y0 = ax < half[side > 0 ? 0 : 1][0][0] ? own0(side * ax) : null;
      const d = y0 === null ? 0 : y0 - lofted(0, side, ax);
      out.push([side * ax, lofted(i, side, ax) + d * blend[i]]);
    }
    return out;
  };
  // The old plating: every face of her sections wholly under her waterline
  // and forward of `aft`.
  const T2 = [], G2 = [], L2 = [], M2 = [];
  let dropped = 0, tri0 = -1;
  for (let t = 0; t < model.T.length / 3; t++) {
    let under = isHull(t);
    for (let k = 0; under && k < 3; k++) {
      const v = model.T[t * 3 + k];
      // (At `fore` her own plating is kept over the skin's last metre: met
      // edge to edge, thinning opened a crack along the seam.)
      if (P[v * 3 + 1] > WATERLINE + 1e-4 || P[v * 3 + 2] < aft || P[v * 3 + 2] > fore - 1) under = false;
    }
    if (under) { dropped++; if (tri0 < 0) tri0 = t; continue; }
    T2.push(model.T[t * 3], model.T[t * 3 + 1], model.T[t * 3 + 2]); G2.push(model.G[t]); L2.push(model.L[t]); M2.push(model.M[t]);
  }
  if (tri0 < 0) tri0 = hullT[0];
  const g = model.G[tri0], l = model.L[tri0], m = model.M[tri0];
  const u0 = UV[model.T[tri0 * 3] * 2], v0 = UV[model.T[tri0 * 3] * 2 + 1];
  const point = (x, y, z) => {
    const w = P.length / 3;
    P.push(x, y, z); model.N.push(0, -1, 0); model.NS.push(NaN, NaN, NaN); UV.push(u0, v0);
    return w;
  };
  const ring = [];
  for (let i = 0; i < st.length; i++) {
    const r = [];
    for (let k = levels; k >= 0; k--) r.push(point(-half[1][i][k], lv(i, k), st[i].z));
    if (aftBlend > 0) {
      for (const [x, y] of strip(i, -1).reverse()) r.push(point(x, y, st[i].z));
      const y0 = own0(0.02);
      r.push(point(0, keel[i] + (y0 === null ? 0 : y0 - keel[0]) * blend[i], st[i].z));
      for (const [x, y] of strip(i, 1)) r.push(point(x, y, st[i].z));
    } else r.push(point(0, keel[i], st[i].z));
    for (let k = 0; k <= levels; k++) r.push(point(half[0][i][k], lv(i, k), st[i].z));
    ring.push(r);
  }
  const face = (a, b, c) => { T2.push(a, b, c); G2.push(g); L2.push(l); M2.push(m); };
  for (let i = 0; i + 1 < ring.length; i++) {
    const A = ring[i], B = ring[i + 1];
    for (let k = 0; k + 1 < A.length; k++) { face(A[k], B[k + 1], B[k]); face(A[k], A[k + 1], B[k + 1]); }
  }
  if (!capped) {
    const A = ring[ring.length - 1];
    const stem = A.map((v) => point(0, P[v * 3 + 1], zStem));
    for (let k = 0; k + 1 < A.length; k++) { face(A[k], stem[k + 1], stem[k]); face(A[k], A[k + 1], stem[k + 1]); }
  }
  model.T = T2; model.G = G2; model.L = L2; model.M = M2;
  console.log(`bottom: ${dropped} faces of her sections' plating under water replaced by one skin, ${st.length} stations from ${aft} to ${capped ? st[st.length - 1].z : zStem} m`);
}
