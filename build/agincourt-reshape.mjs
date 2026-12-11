// The Agincourt's hull made whole before she is cut (a kriss-hull `reshape`,
// in her own metres, her waterline at y = 0; see build/prepare-agincourt-hull.mjs).
// The model -- "HMS Agincourt (1913)" by kriss50 -- draws an aerial as a
// thick spar across her midships, leaves her midbody without a bottom and a
// hole through her quarterdeck, and leaves out a long stretch of her port
// plating amidships. Each is mended here, as the ship's old build did.
import { faceNormal } from './sculpt.mjs';

const DRAUGHT = 8.2;

export function agincourtReshape(model) {
  const push = (x, y, z, q) => {
    model.P.push(x, y, z);
    if (model.N) model.N.push(0, 1, 0);
    if (model.NS) model.NS.push(0, 1, 0);
    if (model.UV) model.UV.push(q === undefined ? 0 : model.UV[q * 2], q === undefined ? 0 : model.UV[q * 2 + 1]);
  };
// And the aerial strung from her mainmast to her foremast, which the model
// draws as one thick spar slanting up across her whole midships: a run of
// faces of her masts' pieces that hang together and reach more than thirty
// metres along her and ten up.
{
  const SPARRED = new Set([93, 95]);
  const id = new Map(), up = [];
  const find = (a) => { while (up[a] !== a) { up[a] = up[up[a]]; a = up[a]; } return a; };
  const node = (v) => {
    const k = `${model.L[v.t]},${Math.round(model.P[v.i * 3] * 1000)},${Math.round(model.P[v.i * 3 + 1] * 1000)},${Math.round(model.P[v.i * 3 + 2] * 1000)}`;
    let i = id.get(k);
    if (i === undefined) { i = up.length; id.set(k, i); up.push(i); }
    return i;
  };
  const nf = model.T.length / 3, root = new Int32Array(nf).fill(-1);
  for (let t = 0; t < nf; t++) {
    if (!SPARRED.has(model.L[t])) continue;
    const [a, b, c] = [0, 1, 2].map((k) => node({ t, i: model.T[t * 3 + k] }));
    up[find(b)] = find(a); up[find(c)] = find(a);
    root[t] = a;
  }
  const box = new Map();
  for (let t = 0; t < nf; t++) {
    if (root[t] < 0) continue;
    const r = find(root[t]);
    let b = box.get(r);
    if (!b) box.set(r, b = [Infinity, -Infinity, Infinity, -Infinity]);
    for (let k = 0; k < 3; k++) {
      const v = model.T[t * 3 + k] * 3;
      b[0] = Math.min(b[0], model.P[v + 1]); b[1] = Math.max(b[1], model.P[v + 1]);
      b[2] = Math.min(b[2], model.P[v + 2]); b[3] = Math.max(b[3], model.P[v + 2]);
    }
  }
  // In her own metres.
  const unit = 1;
  const T2 = [], G2 = [], L2 = [], M2 = [];
  let dropped = 0;
  for (let t = 0; t < nf; t++) {
    if (root[t] >= 0) {
      const b = box.get(find(root[t]));
      if (b[3] - b[2] > 30 * unit && b[1] - b[0] > 10 * unit) { dropped++; continue; }
    }
    T2.push(model.T[t * 3], model.T[t * 3 + 1], model.T[t * 3 + 2]); G2.push(model.G[t]); L2.push(model.L[t]); M2.push(model.M[t]);
  }
  model.T = T2; model.G = G2; model.L = L2; model.M = M2;
  console.log(`aerial: ${dropped} faces of a spar between her masts dropped`);
}
// ---- what the model leaves out of her hull ----------------------------------------------
// Heights here are off her keel, as the model has them, and brought down to
// her frame by her draught.
{
  const G101 = model.G[model.L.indexOf(101)];
  // Each face turned to look out of her: off her bottom and bilge (`face`
  // -1), up off her deck (+1), or outboard off her side (0).
  let face = -1;
  const put = (a, b, c) => {
    const u = b.map((v, k) => v - a[k]), w = c.map((v, k) => v - a[k]);
    const n = [u[1] * w[2] - u[2] * w[1], u[2] * w[0] - u[0] * w[2], u[0] * w[1] - u[1] * w[0]];
    // Her bottom and bilge face away from a line along her a few metres
    // over her keel, down under her and out at her turn of bilge.
    const cx = (a[0] + b[0] + c[0]) / 3, cy = (a[1] + b[1] + c[1]) / 3;
    const out = face > 0 ? n[1] : face < 0 ? n[0] * cx + n[1] * (cy - 7) : n[0] * Math.sign(cx);
    if (out < 0) [b, c] = [c, b];
    const base = model.P.length / 3;
    for (const [x, y, z] of [a, b, c]) push(x, y - DRAUGHT, z);
    model.T.push(base, base + 1, base + 2); model.G.push(G101); model.L.push(101); model.M.push(0);
  };
  const both = (a, b, c) => { put(a, b, c); put(...[c, b, a].map(([x, y, z]) => [-x, y, z])); };
  const quad = (a, b, c, d) => { both(a, b, c); both(a, c, d); };
  /** A profile of `k` points, evenly along its length. */
  const resample = (pts, k) => {
    const d = [0];
    for (let i = 1; i < pts.length; i++) d.push(d[i - 1] + Math.hypot(...pts[i].map((v, c) => v - pts[i - 1][c])));
    return [...Array(k)].map((_, q) => {
      const s = (d[d.length - 1] * q) / (k - 1);
      let i = 1;
      while (i < pts.length - 1 && d[i] < s) i++;
      const f = (s - d[i - 1]) / (d[i] - d[i - 1] || 1);
      return pts[i].map((v, c) => pts[i - 1][c] + (v - pts[i - 1][c]) * f);
    });
  };
  const loft = (A, B, k) => {
    const a = resample(A, k), b = resample(B, k);
    for (let i = 0; i + 1 < k; i++) quad(a[i], a[i + 1], b[i + 1], b[i]);
  };
  // Her flat bottom, under her midbody: the model's piece there is her side
  // down to her bilge and stops, open underneath from her bilge to her keel.
  // Plated across, from the lower edge of her side as the model drew it to
  // her keel, station by station along the points of that edge.
  const keelAt = (z) => 0.13 + ((0.53 - z) / 54.63) * 0.15;
  const edge = new Map();
  for (let t = 0; t < model.T.length / 3; t++) {
    if (model.L[t] !== 101) continue;
    for (let k = 0; k < 3; k++) {
      const v = model.T[t * 3 + k] * 3, x = model.P[v], y = model.P[v + 1] + DRAUGHT, z = model.P[v + 2];
      if (x > -3 || y > 4 || z < -54.11 || z > 0.54) continue;
      const key = z.toFixed(2);
      if (!edge.has(key) || edge.get(key)[1] > y) edge.set(key, [x, y, z]);
    }
  }
  // Its lower envelope, aft to forward.
  const pts = [...edge.values()].sort((a, b) => a[2] - b[2]);
  const chine = [];
  // (Its last point, where it meets her forebody's piece, is the top of that
  // piece's edge, not her bilge: a point standing well over the edge's run
  // is dropped, and her bilge carried on to the piece's end at its height.)
  for (const p of pts) {
    if (chine.length && p[1] > chine[chine.length - 1][1] + 0.5) continue;
    if (!chine.length || p[2] - chine[chine.length - 1][2] > 0.05) chine.push(p);
  }
  {
    const e = chine[chine.length - 1];
    if (e[2] < 0.5) chine.push([e[0] - 0.03, e[1] - 0.02, 0.54]);
  }
  if (process.env.CHINE) for (const p of chine) console.log("chine", p.map((v) => v.toFixed(2)).join(" "));
  // And her bilge over it: the piece's side plating stops along one straight
  // edge, two to three metres over the line her bottom starts from, open the
  // length of her midbody between the two. A strip of plating from that edge
  // down to her bottom's edge, station by station.
  {
    const A = [-10.34, 3.49, -50.35], B = [-13.47, 3.98, 0.54];
    const edge = (z) => { const f = (z - A[2]) / (B[2] - A[2]); return [A[0] + (B[0] - A[0]) * f, A[1] + (B[1] - A[1]) * f, z]; };
    const run = chine.filter((p) => p[2] >= A[2] - 0.05);
    for (let i = 0; i + 1 < run.length; i++) quad(run[i], run[i + 1], edge(run[i + 1][2]), edge(run[i][2]));
    // And abaft it, back to her run: there the side's plating stops along
    // another edge, rising forward from her waterline to meet the first, and
    // her bilge under it is open as far as the run's section.
    const up = (z) => { const f = (z + 60.55) / (60.55 - 50.35); return [-11.46 - 1.06 * f, 7.97 + 0.82 * f, z]; };
    const at = (z) => {
      for (let i = 0; i + 1 < chine.length; i++) {
        const p = chine[i], q = chine[i + 1];
        if (z >= p[2] && z <= q[2]) { const f = (z - p[2]) / (q[2] - p[2] || 1); return p.map((v, c) => v + (q[c] - v) * f); }
      }
      return chine[0];
    };
    loft([at(-54.1), up(-54.1)], [at(A[2]), A, up(A[2])], 8);
    // And the sliver between this and the run's own section.
    both(at(-54.1), [-12.09, 8.79, -55.45], up(-54.1));
  }
  // And on two metres under her forebody's piece, a hand under its bottom, so
  // that the two overlap and nothing shows between them.
  // Her section is her forebody's, flat across from her keel and turning up
  // only in the last metres to her bilge (a straight line from keel to bilge
  // stood a hand proud of her forebody's flat bottom where the two meet, a
  // step along her bottom), easing to the straight rise of her run's section
  // at its after end (p, the curve's power, 1 there).
  const last = chine[chine.length - 1];
  chine.push([last[0], last[1] - 0.01, last[2] + 0.4]);
  const S = [0, 0.4, 0.6, 0.72, 0.8, 0.86, 0.9, 0.93, 0.96, 0.98, 1];
  const station = (e) => {
    const k = e[2] > 0.6 ? keelAt(0.53) - 0.01 : keelAt(e[2]);
    const p = 1 + 7 * Math.min(1, Math.max(0, (e[2] + 54.1) / 20));
    return S.map((s) => [e[0] * s, k + (e[1] - k) * s ** p, e[2]]);
  };
  for (let i = 0; i + 1 < chine.length; i++) {
    const a = station(chine[i]), b = station(chine[i + 1]);
    for (let q = 0; q + 1 < S.length; q++) quad(a[q], a[q + 1], b[q + 1], b[q]);
  }
  // And her run, where her midbody's piece stops short of her stern's: open
  // under the waterline from her bilge to her keel for six metres. Lofted
  // from the last of her midbody's section to the first of her stern's.
  const fore = [[0, keelAt(-54.1), -54.1], [-9.19, 3.01, -54.1], [-12.09, 8.79, -55.45]];
  const aft = [[0, 0.3, -60.56], [-1.44, 0.37, -60.56], [-3.14, 1.0, -60.56], [-6.87, 2.49, -60.56], [-7.92, 2.99, -60.56],
    [-8.74, 3.49, -60.56], [-9.73, 4.48, -60.56], [-10.7, 5.97, -60.56], [-11.15, 6.97, -60.56], [-11.46, 7.97, -60.56], [-11.61, 8.8, -60.56]];
  const steps = 6, k = 14;
  const fa = resample(fore, k), ab = resample(aft, k);
  const at = (s) => fa.map((p, i) => p.map((v, c) => v + (ab[i][c] - v) * s));
  for (let q = 0; q < steps; q++) loft(at(q / steps), at((q + 1) / steps), k);
  // Her quarterdeck, holed through either side of her aft superfiring
  // turret: a plate just under her deck, which shows only where it is open.
  face = 0;
  // And the side over it, holed where the two pieces meet -- a triangle of
  // it left open between her waterline and her deck -- and a door left open
  // in it just forward, each closed with a plate on its own edges.
  both([-11.71, 13.04, -60.55], [-12.1, 8.79, -55.45], [-11.61, 8.79, -60.55]);
  quad([-12.14, 9.19, -55.08], [-12.21, 9.19, -54.2], [-12.27, 11.38, -54.23], [-12.2, 11.38, -55.04]);
  // And where her midbody's piece meets her forebody's, a hand over her
  // waterline: a sliver of her side four metres long left open between them.
  quad([-13.48, 8.6, -4.5], [-13.48, 8.6, 0.6], [-13.48, 9.8, 0.6], [-13.48, 9.8, -4.5]);
  // And abaft her midships pair, on the line where her side's lower plates
  // stop a hand over her waterline: a triangle of it two metres long open
  // over the edge.
  quad([-12.6, 8.7, -48.2], [-12.6, 8.7, -45], [-12.6, 9.45, -45], [-12.6, 9.45, -48.2]);
  face = 1;
  const deck = 13.26;
  quad([-11.65, deck, -61], [-8.3, deck, -61], [-8.3, deck, -55.8], [-11.65, deck, -55.8]);
  quad([-8.6, deck, -55.8], [-3.2, deck, -55.8], [-3.2, deck, -50], [-8.6, deck, -50]);
  console.log(`patches: her bottom plated along ${chine.length} points of her bilge`);
}
  // Her half-breadth a metre at a time, over the lower part of her side.
  const LOA = 204.7;
  const HULL_PIECES = new Set([99, 101, 103, 107]);
  const deep = new Set();
  for (let t = 0; t < model.T.length / 3; t++) {
    if (model.P[model.T[t * 3] * 3 + 1] < -3 && HULL_PIECES.has(model.L[t])) deep.add(model.L[t]);
  }
  const HB = new Float32Array(Math.ceil(LOA) + 4);
  for (let t = 0; t < model.T.length / 3; t++) {
    if (!deep.has(model.L[t])) continue;
    for (let k = 0; k < 3; k++) {
      const v = model.T[t * 3 + k];
      const y = model.P[v * 3 + 1];
      if (y < -3 || y > 5) continue;
      const i = Math.round(model.P[v * 3 + 2] + LOA / 2);
      if (i >= 0 && i < HB.length) HB[i] = Math.max(HB[i], Math.abs(model.P[v * 3]));
    }
  }
  const hbAt = (z) => HB[Math.max(0, Math.min(HB.length - 1, Math.round(z + LOA / 2)))];
// Her port side amidships. The model's piece for her midbody leaves out a
// long stretch of its port plating -- from her bilge up to her deck in places,
// over her after barbettes -- and draws her starboard side whole. Its port
// side, below her deck, is taken off and her starboard side put there in its
// place, copied across her centreline.
{
  const { P } = model;
  const DECK = 13.6 - DRAUGHT;
  const outer = (t) => {
    if (model.L[t] !== 101) return 0;
    const v = [0, 1, 2].map((k) => model.T[t * 3 + k] * 3);
    const cx = (P[v[0]] + P[v[1]] + P[v[2]]) / 3, cy = (P[v[0] + 1] + P[v[1] + 1] + P[v[2] + 1]) / 3;
    const cz = (P[v[0] + 2] + P[v[1] + 2] + P[v[2] + 2]) / 3;
    if (cy > DECK || Math.abs(cx) < 0.6 * hbAt(cz)) return 0;
    const [nx, ny, nz] = faceNormal(model, model.T[t * 3], model.T[t * 3 + 1], model.T[t * 3 + 2]);
    if (Math.abs(ny) > 0.7 * Math.hypot(nx, ny, nz)) return 0;
    return cx < 0 ? -1 : 1;
  };
  const nf = model.T.length / 3;
  const T2 = [], G2 = [], L2 = [], M2 = [];
  let dropped = 0, copied = 0;
  for (let t = 0; t < nf; t++) {
    const o = outer(t);
    if (o > 0) { dropped++; continue; }
    const v = [model.T[t * 3], model.T[t * 3 + 1], model.T[t * 3 + 2]];
    T2.push(...v); G2.push(model.G[t]); L2.push(model.L[t]); M2.push(model.M[t]);
    if (o < 0) {
      const base = P.length / 3;
      for (const q of [v[0], v[2], v[1]]) {
        push(-P[q * 3], P[q * 3 + 1], P[q * 3 + 2], q);
      }
      T2.push(base, base + 1, base + 2); G2.push(model.G[t]); L2.push(model.L[t]); M2.push(model.M[t]);
      copied++;
    }
  }
  model.T = T2; model.G = G2; model.L = L2; model.M = M2;
  console.log(`port side: ${dropped} faces of her midbody's port plating taken off, ${copied} copied across from starboard`);
}
}
