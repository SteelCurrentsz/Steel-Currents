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
// And the deckhouse that stands against the funnel's forward leg, between
// it and the bridge: its two 25 mm tubs side by side on a braced frame, and
// forward of them a lower house carrying two cylinders (owariTower). The
// guns the model draws in the tubs are left behind -- the game stands its
// own triple 25 mm in them -- and it is made the same each side: its port
// half, and that half again to starboard (the model's two tubs are not
// quite the same distance out).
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
/** The deckhouse forward of it: its after and forward ends (model x), its half breadth, its top. */
const TOWER = { x0: 0.1425, x1: 0.28, half: 0.069, top: -0.115 };
/** The two tubs on it, model x and z (the port one, mirrored), their radius and the height of their floor; the game's guns stand on their floor (TUB_SEAT). */
export const TUB = { x: 0.1828, z: -0.0396, r: 0.0314, floor: -0.1400 };
/** Whether a face whose middle is at (x, y, z) is the deckhouse's: the port half, the deck under it and the tubs' guns left out. */
/** Where the guns stand in her tubs, in the frame owariTower is given: { x, z, y } off its `scale`, `z` and `y` (the port tub; starboard is -x). */
export const tubSeat = ({ scale = 62, z = 0, y = 0 } = {}) => ({ x: +(-TUB.z * scale).toFixed(3), z: +(TUB.x * scale + z).toFixed(3), y: +((TUB.floor - FOOT) * scale + y + 0.07).toFixed(3) });
function towers(x, y, z) {
  // A hand past the middle, so the two halves overlap and leave no slit.
  if (x < TOWER.x0 || x > TOWER.x1 || z > 0.002 || z < -TOWER.half) return false;
  if (y < FOOT + 0.002 || y > TOWER.top) return false;
  // The guns and their crews in its tub, over its floor.
  if (y > TUB.floor + 0.0015 && Math.hypot(x - TUB.x, z - TUB.z) < TUB.r - 0.004) return false;
  return true;
}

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
function funnels(x, y, z, heel = -0.11) {
  if (y < FOOT || y > 0.02 || x < -0.142 || x > 0.142) return false;
  if (Math.abs(z) > half(y)) return false;
  // The figure standing on its cap, and the fittings by him.
  if (y > -0.009 && x > -0.037 && x < 0.047) return false;
  // The stay's stub off the top of the raked cap.
  if (x > 0.077 && y > 0.0195 - 0.94 * (x - 0.077)) return false;
  // The stays off the cap's corners, and a stub on the top of the after one.
  if (y > -0.035 && (x < -0.118 || x > 0.122)) return false;
  if (y > -0.019 && x < -0.1) return false;
  // The boat crane's heel and the stays aft of the trunk.
  if (y > -0.13 && y < -0.035 && x < heel) return false;
  return true;
}

/**
 * The funnel, `scale` metres to the model unit, turned to a ship's frame --
 * bow +z, port +x -- its middle at `z`, the foot of its legs at `y`, cut down
 * to about `faces` faces; `heel`, how far aft (model x) of its trunk the boat
 * crane's heel is cut away from (the Owari's own build cuts it flush with the
 * plating and cases the patch over). { P, T }: points and faces.
 */
export async function owariFunnel({ scale = 62, z = 0, y = 0, faces = 60000, heel } = {}) {
  const model = await flatten(readFileSync(path.join(ROOT, FUNNEL_SRC)), 3);
  const P = model.P, nv = P.length / 3;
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
  return cut(model, (x, y, z) => funnels(x, y, z, heel), { scale, z, y, faces, min: 2000, name: 'funnel', fill: (lo, hi, n) => !(lo[1] < FOOT + 0.003 && n > 300) });
}

/**
 * The deckhouse forward of the funnel, in the same frame as owariFunnel
 * puts the funnel (the same `scale`, `z` and `y`): its foot on the deck the
 * funnel's legs stand on, its after end against the funnel's forward leg.
 */
export async function owariTower({ scale = 62, z = 0, y = 0, faces = 30000 } = {}) {
  const model = await flatten(readFileSync(path.join(ROOT, FUNNEL_SRC)), 3);
  const half = await cut(model, towers, { scale, z, y, faces: faces / 2, min: 300, name: 'deckhouse forward of the funnel, half' });
  // And its starboard half: the port half again, across her middle.
  // The tub's floor, whole where the model's guns stood on it: a disc a
  // hand over the model's floor, out to the tub's wall.
  {
    const cx = -TUB.z * scale, cz = TUB.x * scale + z, cy = (TUB.floor - FOOT) * scale + y + 0.07, r = (TUB.r - 0.004) * scale;
    const o = half.P.length / 3, N = 32;
    half.P.push(cx, cy, cz);
    for (let k = 0; k < N; k++) half.P.push(cx + r * Math.cos((2 * Math.PI * k) / N), cy, cz + r * Math.sin((2 * Math.PI * k) / N));
    for (let k = 0; k < N; k++) half.T.push(o, o + 1 + ((k + 1) % N), o + 1 + k);
  }
  const n = half.P.length / 3, P = half.P.slice(), T = half.T.slice();
  for (let i = 0; i < n * 3; i += 3) P.push(-half.P[i], half.P[i + 1], half.P[i + 2]);
  for (let t = 0; t < half.T.length; t += 3) T.push(half.T[t] + n, half.T[t + 2] + n, half.T[t + 1] + n);
  return { P, T };
}

/**
 * The holes the cut left in it closed: each loop of edges that only one of
 * its faces has, that `fill(lo, hi)` (the loop's bounds) says to close, is
 * closed with a fan of faces from its middle. The faces `T` with those added.
 */
export function closeHoles(T, P, fill) {
  const count = new Map(), key = (a, b) => (a < b ? `${a},${b}` : `${b},${a}`);
  for (let t = 0; t < T.length; t += 3) for (let k = 0; k < 3; k++) { const q = key(T[t + k], T[t + (k + 1) % 3]); count.set(q, (count.get(q) || 0) + 1); }
  // The edges only one face has, each from its start, the way that face runs.
  const from = new Map();
  for (let t = 0; t < T.length; t += 3) for (let k = 0; k < 3; k++) {
    const a = T[t + k], b = T[t + (k + 1) % 3];
    if (count.get(key(a, b)) !== 1) continue;
    if (!from.has(a)) from.set(a, []);
    from.get(a).push(b);
  }
  const out = T.slice(), loops = [];
  for (const [s0] of from) {
    while (from.get(s0)?.length) {
      const loop = [s0];
      let v = s0;
      for (let n = 0; n < 100000; n++) {
        const next = from.get(v);
        if (!next || !next.length) break;
        v = next.pop();
        if (v === s0) break;
        loop.push(v);
      }
      if (v === s0 && loop.length >= 3) loops.push(loop);
    }
  }
  let closed = 0, clipped = 0;
  for (const loop of loops) {
    const lo = [Infinity, Infinity, Infinity], hi = [-Infinity, -Infinity, -Infinity], c = [0, 0, 0];
    for (const v of loop) for (let k = 0; k < 3; k++) { const p = P[v * 3 + k]; lo[k] = Math.min(lo[k], p); hi[k] = Math.max(hi[k], p); c[k] += p / loop.length; }
    if (process.env.HOLES) console.log(`  hole of ${loop.length}: ${lo.map((p) => p.toFixed(4))} .. ${hi.map((p) => p.toFixed(4))}`);
    if (!fill(lo, hi, loop.length)) continue;
    const tris = earClip(loop.slice().reverse(), P);
    if (tris) { out.push(...tris); clipped++; }
    else {
      if (process.env.HOLES) console.log(`  fanned: ${loop.length} at ${lo.map((p) => p.toFixed(4))} .. ${hi.map((p) => p.toFixed(4))}`);
      const m = P.length / 3;
      P.push(...c);
      for (let i = 0; i < loop.length; i++) out.push(loop[(i + 1) % loop.length], loop[i], m);
    }
    closed++;
  }
  console.log(`  ${loops.length} holes, ${closed} closed, ${clipped} of them flat`);
  return out;
}

/**
 * A loop of points `poly` (indices into `P`) closed with faces between its
 * own points, as it lies seen square on to it (Newell's normal), ear by ear:
 * a plate as flat as the plating round it, with no point in its middle to
 * crease it. Its faces, the way the loop runs; null if it will not go.
 */
function earClip(poly, P, axis = false) {
  const n = [0, 0, 0];
  for (let i = 0; i < poly.length; i++) {
    const a = poly[i] * 3, b = poly[(i + 1) % poly.length] * 3;
    n[0] += (P[a + 1] - P[b + 1]) * (P[a + 2] + P[b + 2]);
    n[1] += (P[a + 2] - P[b + 2]) * (P[a] + P[b]);
    n[2] += (P[a] - P[b]) * (P[a + 1] + P[b + 1]);
  }
  if (axis) {
    // Seen along whichever of her three axes it faces most nearly.
    const k = [0, 1, 2].reduce((b, i) => (Math.abs(n[i]) > Math.abs(n[b]) ? i : b), 0);
    for (let i = 0; i < 3; i++) n[i] = i === k ? Math.sign(n[k]) : 0;
  }
  const ln = Math.hypot(...n);
  if (!ln) return null;
  for (let k = 0; k < 3; k++) n[k] /= ln;
  const t = Math.abs(n[0]) < 0.9 ? [1, 0, 0] : [0, 1, 0];
  const u = [n[1] * t[2] - n[2] * t[1], n[2] * t[0] - n[0] * t[2], n[0] * t[1] - n[1] * t[0]];
  const lu = Math.hypot(...u);
  for (let k = 0; k < 3; k++) u[k] /= lu;
  const w = [n[1] * u[2] - n[2] * u[1], n[2] * u[0] - n[0] * u[2], n[0] * u[1] - n[1] * u[0]];
  const q = new Map(poly.map((v) => [v, [P[v * 3] * u[0] + P[v * 3 + 1] * u[1] + P[v * 3 + 2] * u[2], P[v * 3] * w[0] + P[v * 3 + 1] * w[1] + P[v * 3 + 2] * w[2]]]));
  const cross = (a, b, c) => (q.get(b)[0] - q.get(a)[0]) * (q.get(c)[1] - q.get(a)[1]) - (q.get(b)[1] - q.get(a)[1]) * (q.get(c)[0] - q.get(a)[0]);
  const inside = (p, a, b, c) => cross(a, b, p) >= 0 && cross(b, c, p) >= 0 && cross(c, a, p) >= 0;
  const left = poly.slice(), out = [];
  let guard = 0;
  while (left.length > 3 && guard++ < 20000) {
    let cut = false;
    // A true ear if there is one; failing that, a point on a straight run of
    // the loop, which closes nothing.
    for (const flat of [false, true]) {
      for (let i = 0; i < left.length && !cut; i++) {
        const a = left[(i + left.length - 1) % left.length], b = left[i], c = left[(i + 1) % left.length];
        const x = cross(a, b, c);
        if (flat ? Math.abs(x) > 1e-12 : x <= 0) continue;
        if (!flat && left.some((p) => p !== a && p !== b && p !== c && inside(p, a, b, c))) continue;
        if (!flat) out.push(a, b, c);
        left.splice(i, 1);
        cut = true;
      }
      if (cut) break;
    }
    if (!cut) return axis ? null : earClip(poly, P, true);
  }
  if (left.length === 3) out.push(...left);
  return out;
}

/** The faces of `model` that `keep(x, y, z)` says are the piece's, cut down and turned to her frame. */
async function cut(model, keep, { scale, z, y, faces, min, name, fill }) {
  const P = Array.from(model.P), T0 = model.T, nv = P.length / 3;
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
    if (keep(x / 3, yy / 3, zz / 3)) T.push(id[T0[t]], id[T0[t + 1]], id[T0[t + 2]]);
  }
  // Only what hangs together with the piece itself: the bits the cut left
  // loose -- a bollard, a scrap of a tub, a stay -- are not its.
  {
    const up = new Map();
    const find = (a) => { while (up.get(a) !== a) { up.set(a, up.get(up.get(a))); a = up.get(a); } return a; };
    for (const v of T) if (!up.has(v)) up.set(v, v);
    for (let t = 0; t < T.length; t += 3) { const a = find(T[t]); up.set(find(T[t + 1]), a); up.set(find(T[t + 2]), a); }
    const size = new Map();
    for (let t = 0; t < T.length; t += 3) { const r = find(T[t]); size.set(r, (size.get(r) || 0) + 1); }
    const T2 = [];
    for (let t = 0; t < T.length; t += 3) if (size.get(find(T[t])) >= min) T2.push(T[t], T[t + 1], T[t + 2]);
    T = T2;
  }
  if (fill) T = closeHoles(T, P, fill);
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
  console.log(`the Owari's ${name}: ${idx.length / 3} faces cut out of her model, ${out.T.length / 3} kept`);
  return out;
}
