// The Owari's funnel: the trunked funnel of the owner's model of the Kii-class
// battleship Owari ("KiiOwariSuperstructure", assets/models), cut out of it
// on its own, for build/prepare-owari-hull.mjs to stand on the Ise's hull in
// place of hers.
//
// The model is a single fused mesh -- hull, superstructure, guns, boats and
// rigging all one piece -- so the funnel is cut out of it by where it
// stands: its two raked legs, the trunk they join into and its raked cap,
// from the deckhouse it stands on to the top of the cap. What the model
// fuses to it is left behind: the figure on its cap and the fittings by him,
// the stays off its corners, the boat crane's heel, the gun tubs either side
// and their posts, and the stay that runs down each of its sides lying on its
// plating -- pressed flat into the plating rather than cut away, which would
// leave a slit through it. Anything the cut leaves hanging loose is dropped.
//
// Model units: its bow +x, its waterline about y = -0.33; 1.9 long and 0.5
// across, a stout model whose beam and height are to scale -- sixty-two
// metres to the unit by her beam -- and whose length is not.
import { readFileSync } from 'node:fs';
import path from 'node:path';
import { flatten } from './glb-flatten.mjs';
import { simplifier } from './sculpt-source.mjs';
import { ROOT } from './kriss-hull.mjs';

export const FUNNEL_SRC = 'assets/models/KiiOwariSuperstructure-balanced-compressed.glb';
/** The foot of its legs on the deckhouse, and the top of its raked cap, model y. */
export const FOOT = -0.2505, TOP = 0.0175;

/** The stay down each side, in the model's elevation: [x, y] from abaft to forward. */
const STAY = [[-0.108, -0.065], [0.10, -0.099]];
/** How far a point [x, y] is from the stay, in elevation. */
function fromStay(x, y) {
  const [a, b] = STAY, dx = b[0] - a[0], dy = b[1] - a[1];
  const u = Math.max(0, Math.min(1, ((x - a[0]) * dx + (y - a[1]) * dy) / (dx * dx + dy * dy)));
  return Math.hypot(x - a[0] - u * dx, y - a[1] - u * dy);
}
/** Its breadth, half each side, at height y: the cap's rim, its trunk, its legs. */
const half = (y) => (y > -0.035 ? 0.06 : y > -0.13 ? 0.0525 : 0.064);
/** Whether a face whose middle is at (x, y, z) is the funnel's. */
function funnels(x, y, z) {
  if (y < FOOT || y > 0.02 || x < -0.142 || x > 0.142) return false;
  if (Math.abs(z) > half(y)) return false;
  // The figure standing on its cap, and the fittings by him.
  if (y > -0.0195 && x > -0.037 && x < 0.047) return false;
  // The stay's stub off the top of the raked cap.
  if (x > 0.077 && y > 0.0195 - 0.94 * (x - 0.077)) return false;
  // The stays off the cap's corners, and a stub on the top of the after one.
  if (y > -0.035 && (x < -0.118 || x > 0.122)) return false;
  if (y > -0.019 && x < -0.1) return false;
  // The boat crane's heel and the stays aft of the trunk.
  if (y > -0.13 && y < -0.035 && x < -0.11) return false;
  return true;
}

/**
 * The funnel, `scale` metres to the model unit, turned to a ship's frame --
 * bow +z, port +x -- its middle at `z`, the foot of its legs at `y`, cut down
 * to about `faces` faces. { P, T }: points and faces.
 */
export async function owariFunnel({ scale = 62, z = 0, y = 0, faces = 60000 } = {}) {
  const model = await flatten(readFileSync(path.join(ROOT, FUNNEL_SRC)), 3);
  const P = model.P, T0 = model.T, nv = P.length / 3;
  // The stay down each side, pressed into the plating: each point of it
  // further out than the plating a hand's breadth either side of it is
  // brought in to that plating, side by side and a centimetre at a time
  // along it.
  {
    const bins = new Map();
    const bin = (x, z) => `${Math.sign(z)}:${Math.round(Math.max(-0.1, Math.min(0.09, x)) / 0.01)}`;
    for (let v = 0; v < nv; v++) {
      const x = P[v * 3], y = P[v * 3 + 1], z = P[v * 3 + 2], d = fromStay(x, y), az = Math.abs(z);
      if (d > 0.0055 && d < 0.01 && az > 0.04 && az < 0.0525 && x > -0.11 && x < 0.1) {
        const k = bin(x, z);
        if (!bins.has(k)) bins.set(k, []);
        bins.get(k).push(az);
      }
    }
    const plating = new Map([...bins].map(([k, a]) => { a.sort((p, q) => p - q); return [k, a[a.length >> 1]]; }));
    for (let v = 0; v < nv; v++) {
      const x = P[v * 3], y = P[v * 3 + 1], z = P[v * 3 + 2];
      if (fromStay(x, y) >= 0.0048 || x < -0.112 || x > 0.104) continue;
      const fz = plating.get(bin(x, z));
      if (fz !== undefined && Math.abs(z) > fz && Math.abs(z) < 0.056) P[v * 3 + 2] = Math.sign(z) * fz;
    }
  }
  // Its faces, the same point wherever the model repeats one.
  const weld = new Map(), id = new Int32Array(nv);
  for (let v = 0; v < nv; v++) {
    const k = `${Math.round(P[v * 3] * 1e5)},${Math.round(P[v * 3 + 1] * 1e5)},${Math.round(P[v * 3 + 2] * 1e5)}`;
    if (!weld.has(k)) weld.set(k, v);
    id[v] = weld.get(k);
  }
  let T = [];
  for (let t = 0; t < T0.length; t += 3) {
    let x = 0, yy = 0, zz = 0;
    for (let k = 0; k < 3; k++) { const v = T0[t + k] * 3; x += P[v]; yy += P[v + 1]; zz += P[v + 2]; }
    if (funnels(x / 3, yy / 3, zz / 3)) T.push(id[T0[t]], id[T0[t + 1]], id[T0[t + 2]]);
  }
  // Only what hangs together with the funnel itself: the bits the cut left
  // loose -- a bollard, a scrap of a tub -- are not its.
  {
    const up = new Map();
    const find = (a) => { while (up.get(a) !== a) { up.set(a, up.get(up.get(a))); a = up.get(a); } return a; };
    for (const v of T) if (!up.has(v)) up.set(v, v);
    for (let t = 0; t < T.length; t += 3) { const a = find(T[t]); up.set(find(T[t + 1]), a); up.set(find(T[t + 2]), a); }
    const size = new Map();
    for (let t = 0; t < T.length; t += 3) { const r = find(T[t]); size.set(r, (size.get(r) || 0) + 1); }
    const T2 = [];
    for (let t = 0; t < T.length; t += 3) if (size.get(find(T[t])) >= 2000) T2.push(T[t], T[t + 1], T[t + 2]);
    T = T2;
  }
  // Its points, packed.
  const at = new Map(), Q = [];
  const idx = Uint32Array.from(T, (v) => {
    if (!at.has(v)) { at.set(v, Q.length / 3); Q.push(P[v * 3], P[v * 3 + 1], P[v * 3 + 2]); }
    return at.get(v);
  });
  // Cut down, its outline kept.
  const S = await simplifier();
  const [cut] = S.simplify(idx, Float32Array.from(Q), 3, Math.min(idx.length, faces * 3), 0.002, ['LockBorder']);
  // Into her frame: the model's bow +x her bow +z, its port side hers.
  const out = { P: [], T: [] }, used = new Map();
  for (const v of cut) {
    if (!used.has(v)) {
      used.set(v, out.P.length / 3);
      const mx = Q[v * 3], my = Q[v * 3 + 1], mz = Q[v * 3 + 2];
      out.P.push(-mz * scale, (my - FOOT) * scale + y, mx * scale + z);
    }
    out.T.push(used.get(v));
  }
  console.log(`the Owari's funnel: ${idx.length / 3} faces cut out of her model, ${out.T.length / 3} kept`);
  return out;
}
