// The Amagi's bridge for the Yumihari: her pagoda -- its tower, its
// platforms and searchlight decks, its fire-control top, and the deckhouse
// it stands on as far aft as her fore funnel -- cut out of the owner's
// Amagi model ("Japanese Battlecruiser Amagi" by MPonceE, CC BY 4.0, the
// model build/prepare-amagi-hull.mjs cuts her from) for
// build/prepare-yumihari-hull.mjs to stand on her forecastle deck aft of
// No.2, as it stands aft of the Amagi's.
//
// The model draws it in many pieces, none of them the bridge alone (one of
// them runs the length of her), so it is cut out by where it stands: what
// stands on her forecastle deck between No.2's gunhouse and her fore
// funnel. Her guns there (the 25 mm on its platforms, No.2), her deck
// itself and its fittings that run the length of her are left behind, and
// so is her rigging: the long thin faces that run aslant up to it. The
// slice through the deckhouse abaft it, where it runs on to her funnel, is
// plated over.
import { readFileSync } from 'node:fs';
import path from 'node:path';
import { flatten } from './glb-flatten.mjs';
import { simplifier } from './sculpt-source.mjs';
import { ROOT } from './kriss-hull.mjs';
import { closeHoles } from './owari-funnel.mjs';

export const AMAGI_SRC = 'assets/models/ImageToStl.com_japanese-battlecruiser-amagi-maximum-compressed.glb';
/** The Amagi as prepare-amagi-hull.mjs floats her: 252 m over all, 9.5 m draught. */
const LOA = 252, DRAUGHT = 9.5;
/** Her forecastle deck under the bridge, in her frame (metres over her waterline). */
export const AMAGI_DECK = 8.1;
/** What is cut, in her frame: from abaft her No.2's gunhouse to her fore funnel. */
const CUT = { z: [27.2, 45.6], x: 11, y: AMAGI_DECK + 0.05 };
/** The model's pieces that are not the bridge's: her hull, her deck planking and the fittings along it, her screws, and every gun (her bridge's and after superstructure's 25 mm among them). */
const NOT = new Set([1, 8, 10, 11, 51, 15, 16, 17, 18, 19, 20, 21, 28, 29, 30, 32, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 52, 59]);

/**
 * The 25 mm on her bridge (the model's node 32) and on her after
 * superstructure (node 52), left out of the cut for the Yumihari to stand
 * her own trainable 25 mm on their seats: each starboard gun of a pair, in
 * the Amagi's frame -- [kind, x, seat y, z, rest in degrees off her bow] --
 * found by the foot of each mounting and the way its barrels lie (the port
 * gun is its mirror). `aa` the triple, `aa2` the single, as the Amagi's own
 * pieces are named.
 */
export const AMAGI_LIGHT_AA = {
  bridge: [
    ['aa2', 2.28, 15.84, 27.94, 90], ['aa2', 2.94, 19.89, 29.33, 90], ['aa2', 2.93, 27.10, 29.74, 120],
    ['aa', 9.21, 11.20, 30.05, 90], ['aa2', 3.31, 23.61, 29.99, 120], ['aa2', 3.97, 15.93, 30.12, 150],
    ['aa2', 5.47, 15.93, 30.79, 155], ['aa', 5.45, 19.88, 31.54, 90], ['aa2', 4.32, 23.61, 31.90, 120],
    ['aa2', 4.07, 27.00, 31.96, 120], ['aa', 7.23, 15.84, 32.29, 90], ['aa2', 4.80, 23.61, 34.08, 90],
    ['aa2', 4.53, 27.10, 34.15, 90], ['aa2', 6.36, 15.84, 35.29, 55], ['aa2', 8.86, 11.25, 35.62, 60],
    ['aa2', 4.59, 19.91, 35.79, 55], ['aa2', 3.61, 19.91, 37.23, 55], ['aa2', 4.66, 15.84, 37.58, 55],
    ['aa2', 7.33, 11.25, 38.52, 60], ['aa', 4.78, 11.26, 41.41, 0],
  ],
  aft: [
    ['aa', 4.06, 10.32, -17.79, 90], ['aa2', 2.75, 13.06, -17.40, 90], ['aa2', 3.89, 13.06, -13.94, 90],
    ['aa2', 3.89, 13.06, -12.41, 90], ['aa', 3.48, 15.80, -9.67, 90],
  ],
};

/**
 * The bridge in the Yumihari's frame: moved `dz` along her and `dy` up,
 * thinned to about `faces` faces. { P, T }.
 */
export async function amagiBridge({ dz = 0, dy = 0, faces = 80000 } = {}) {
  return amagiCut({ cut: CUT, deck: AMAGI_DECK, what: 'bridge', dz, dy, faces,
    // The slice abaft it, where the deckhouse ran on to her funnel, plated over.
    close: (l, h) => h[2] - l[2] < 0.3 && l[2] < CUT.z[0] + 0.6 });
}

/** Her deck under her mainmast's superstructure, in her frame. */
export const AMAGI_AFT_DECK = 7.42;
/** Her after superstructure, round her mainmast between her after funnel's boats and No.3: its house, its platforms, its tripod and its top. */
const AFT_CUT = { z: [-19.6, -7.7], x: 9, y: AMAGI_AFT_DECK + 0.05 };

/**
 * The Amagi's after superstructure -- the house round her mainmast, its
 * platforms, its tripod and its top -- off the same model, without her twin
 * 100 mm on its platforms (they are guns, and left with her), moved `dz`
 * along and `dy` up. { P, T }.
 */
export async function amagiAft({ dz = 0, dy = 0, faces = 80000 } = {}) {
  return amagiCut({ cut: AFT_CUT, deck: AMAGI_AFT_DECK, what: 'after superstructure', dz, dy, faces, close: null });
}

/** What of her stands in `cut`, on `deck`; `close` picks the holes to plate. */
async function amagiCut({ cut: CUT, deck: DECK, what, dz, dy, faces, close }) {
  const m = await flatten(readFileSync(path.join(ROOT, AMAGI_SRC)), 3);
  const P0 = m.P;
  const lo = [Infinity, Infinity, Infinity], hi = [-Infinity, -Infinity, -Infinity];
  for (const v of m.T) for (let k = 0; k < 3; k++) { lo[k] = Math.min(lo[k], P0[v * 3 + k]); hi[k] = Math.max(hi[k], P0[v * 3 + k]); }
  const S = LOA / (hi[2] - lo[2]), XC = (lo[0] + hi[0]) / 2, ZC = (lo[2] + hi[2]) / 2, SINK = DRAUGHT + lo[1] * S;
  const nv = P0.length / 3, P = new Float64Array(nv * 3);
  for (let v = 0; v < nv; v++) { P[v * 3] = (P0[v * 3] - XC) * S; P[v * 3 + 1] = P0[v * 3 + 1] * S - SINK; P[v * 3 + 2] = (P0[v * 3 + 2] - ZC) * S; }
  // The same point wherever the model repeats one.
  const weld = new Map(), id = new Int32Array(nv);
  for (let v = 0; v < nv; v++) {
    const k = `${Math.round(P[v * 3] * 1e3)},${Math.round(P[v * 3 + 1] * 1e3)},${Math.round(P[v * 3 + 2] * 1e3)}`;
    if (!weld.has(k)) weld.set(k, v);
    id[v] = weld.get(k);
  }
  let T = [], rigging = 0;
  for (let t = 0; t < m.T.length / 3; t++) {
    if (NOT.has(m.L[t])) continue;
    const vs = [m.T[t * 3], m.T[t * 3 + 1], m.T[t * 3 + 2]];
    const c = [0, 1, 2].map((k) => (P[vs[0] * 3 + k] + P[vs[1] * 3 + k] + P[vs[2] * 3 + k]) / 3);
    if (c[2] < CUT.z[0] || c[2] > CUT.z[1] || Math.abs(c[0]) > CUT.x || c[1] < CUT.y) continue;
    // Her rigging: long thin faces running aslant.
    let len = 0, dir = [0, 0, 0];
    for (let e = 0; e < 3; e++) {
      const a = vs[e] * 3, b = vs[(e + 1) % 3] * 3;
      const d = [P[b] - P[a], P[b + 1] - P[a + 1], P[b + 2] - P[a + 2]], l = Math.hypot(...d);
      if (l > len) { len = l; dir = d; }
    }
    const u = [0, 1, 2].map((k) => P[vs[1] * 3 + k] - P[vs[0] * 3 + k]), w = [0, 1, 2].map((k) => P[vs[2] * 3 + k] - P[vs[0] * 3 + k]);
    const area2 = Math.hypot(u[1] * w[2] - u[2] * w[1], u[2] * w[0] - u[0] * w[2], u[0] * w[1] - u[1] * w[0]);
    const slant = len ? Math.abs(dir[1]) / len : 0;
    if (len > 2 && area2 / len < 0.08 && slant > 0.12 && slant < 0.97) { rigging++; continue; }
    T.push(id[vs[0]], id[vs[1]], id[vs[2]]);
  }
  // Only what hangs together in pieces of some size: scraps the cut left.
  {
    const up = new Map();
    const find = (a) => { while (up.get(a) !== a) { up.set(a, up.get(up.get(a))); a = up.get(a); } return a; };
    for (const v of T) if (!up.has(v)) up.set(v, v);
    for (let t = 0; t < T.length; t += 3) { const a = find(T[t]); up.set(find(T[t + 1]), a); up.set(find(T[t + 2]), a); }
    const size = new Map();
    for (let t = 0; t < T.length; t += 3) { const r = find(T[t]); size.set(r, (size.get(r) || 0) + 1); }
    const T2 = [];
    for (let t = 0; t < T.length; t += 3) if (size.get(find(T[t])) >= 12) T2.push(T[t], T[t + 1], T[t + 2]);
    T = T2;
  }
  const n0 = T.length / 3;
  const PA = Array.from(P);
  if (close) T = closeHoles(T, PA, close);
  // Packed and thinned, its outline kept.
  const at = new Map(), Q = [];
  const idx = Uint32Array.from(T, (v) => {
    if (!at.has(v)) { at.set(v, Q.length / 3); Q.push(PA[v * 3], PA[v * 3 + 1], PA[v * 3 + 2]); }
    return at.get(v);
  });
  const simp = await simplifier();
  const [cut] = simp.simplify(idx, Float32Array.from(Q), 3, Math.min(idx.length, faces * 3), 0.0004, ['LockBorder']);
  const out = { P: [], T: [] }, used = new Map();
  for (const v of cut) {
    if (!used.has(v)) {
      used.set(v, out.P.length / 3);
      let y = Q[v * 3 + 1];
      // Its foot set down a hand into the deck it stands on.
      if (y < DECK + 0.2) y = DECK - 0.05;
      out.P.push(Q[v * 3], y + dy, Q[v * 3 + 2] + dz);
    }
    out.T.push(used.get(v));
  }
  console.log(`the Amagi's ${what}: ${n0} faces cut out of her model (${rigging} of rigging left), ${out.T.length / 3} kept`);
  return out;
}
