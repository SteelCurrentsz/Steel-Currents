// The owner's new aeroplane models (Dec 2026), from the glbs they came as to
// the pieces the game flies -- in the same pieces and with the same
// measurements as the sculpts they replace, so the model modules
// (zeroModel.js, bf109Model.js, ju87Model.js, hellcatModel.js,
// dauntlessModel.js, devastatorModel.js, and navalAirModel.js for the Val and
// the Corsair) and everything that flies, folds, breaks and arms them keep
// working as they were.
//
//   node build/plane-remodel.mjs <kind>      (kinds: build/plane-remodel-kinds.mjs)
//     ->  client/js/render/<out>Model.data.js
//
// Wants the decimator and the image decoder (see build/sculpt-source.mjs):
//
//   npm i --no-save meshoptimizer@0.22 sharp
//
// What it does, for every kind:
//
//   - reads the glb flat (build/glb-flatten-plane.mjs) and turns it into her level
//     frame: nose +z, up +y, metres, put to her real span;
//   - sorts every face into the piece it belongs to (the kind's `piece`), or
//     drops it (game decals, stray objects, aerial ribbons, a War Thunder
//     model's own pieces that were never on the aeroplane);
//   - adds what the model has not got: legs borrowed off the old sculpts for
//     a model drawn with her gear up, and the structure inside her -- ribs and
//     spars in her wings, formers in her fuselage, a firewall, her engine --
//     so a piece shot off her shows what it came off, not an empty shell;
//   - thins each piece to a budget, keeping its edges where it meets the
//     next, and makes the coarse pieces drawn far off;
//   - paints her: in her own pictures, packed into one atlas (`texture`), or
//     (a War Thunder model, whose pictures are the game's) in the module's
//     own paint, by tag;
//   - writes the pieces and her measurements in the form her module reads.
//
// PARTS=1 lists every run of faces (by index) with its node, material and box
// in her level frame and stops: what her pieces are told apart by.
import { readFileSync, writeFileSync } from 'node:fs';
import { createRequire } from 'node:module';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { flatten, materialInfo } from './glb-flatten-plane.mjs';
import { pack, packTextured } from './plane-sculpt.mjs';
import { packPieceCompact } from './sculpt.mjs';
import { KINDS } from './plane-remodel-kinds.mjs';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const require = createRequire(path.join(ROOT, 'build/x.js'));
const sharp = require('sharp');
const { MeshoptSimplifier } = require('meshoptimizer');
await MeshoptSimplifier.ready;
MeshoptSimplifier.useExperimentalFeatures = true;

const KIND = process.argv[2];
const K = KINDS[KIND];
if (!K) throw new Error(`which aircraft? ${Object.keys(KINDS).join(', ')}`);
const OUT = path.join(ROOT, `client/js/render/${K.out}Model.data.js`);
const raw = flatten(readFileSync(path.join(ROOT, 'assets/models', K.src)));
const { j } = raw;
let NT = raw.T.length / 3;
let NV = raw.P.length / 3;

// ---- her level frame -------------------------------------------------------
let Q = Float64Array.from(raw.P);
// Every point as the model has it (its own metres and axes), the points a cut
// adds too.
let MP = Float64Array.from(raw.P);
let QN = Float64Array.from(raw.N);
const turn = (A) => {
  for (let i = 0; i < A.length; i += 3) {
    const x = A[i], y = A[i + 1], z = A[i + 2];
    if (K.nose === '+x') { A[i] = -z; A[i + 2] = x; }
    else if (K.nose === '-x') { A[i] = z; A[i + 2] = -x; }
    else if (K.nose === '-z') { A[i] = -x; A[i + 2] = -z; }
    if (K.up === '+z') { const yy = A[i + 1], zz = A[i + 2]; A[i + 1] = zz; A[i + 2] = -yy; }
  }
};
turn(Q); turn(QN);
// A model drawn sitting on her wheels is brought level first (`pitch`, her
// nose's angle up off level as drawn), so her level frame is level.
if (K.pitch) {
  const c = Math.cos(K.pitch), s = Math.sin(K.pitch);
  for (const A of [Q, QN]) {
    for (let i = 0; i < A.length; i += 3) {
      const y = A[i + 1], z = A[i + 2];
      A[i + 1] = y * c - z * s; A[i + 2] = y * s + z * c;
    }
  }
}
const nodeName = (ni) => j.nodes[ni].name || '';
const parentOf = new Map();
j.nodes.forEach((n, i) => (n.children || []).forEach((c) => parentOf.set(c, i)));
const MATS = j.materials.map((_, i) => materialInfo(j, i));
const cen = (A, t) => [0, 1, 2].map((k) => (A[raw.T[t * 3] * 3 + k] + A[raw.T[t * 3 + 1] * 3 + k] + A[raw.T[t * 3 + 2] * 3 + k]) / 3);

function frameOf(keep) {
  const lo = [Infinity, Infinity, Infinity], hi = [-Infinity, -Infinity, -Infinity];
  for (let t = 0; t < NT; t++) {
    if (!keep[t]) continue;
    for (let k = 0; k < 3; k++) {
      const v = raw.T[t * 3 + k];
      for (let c = 0; c < 3; c++) { lo[c] = Math.min(lo[c], Q[v * 3 + c]); hi[c] = Math.max(hi[c], Q[v * 3 + c]); }
    }
  }
  const S = K.span / (hi[0] - lo[0]);
  return { S, o: [(lo[0] + hi[0]) / 2, lo[1], (lo[2] + hi[2]) / 2] };
}
// Scaled once off everything, the kind's drops read in metres, then scaled
// again off what she keeps.
let keep = new Uint8Array(NT).fill(1);
let fr = frameOf(keep);
let P = new Float64Array(NV * 3);
const place = () => {
  for (let v = 0; v < NV; v++) {
    P[v * 3] = (Q[v * 3] - fr.o[0]) * fr.S;
    P[v * 3 + 1] = (Q[v * 3 + 1] - fr.o[1]) * fr.S;
    P[v * 3 + 2] = (Q[v * 3 + 2] - fr.o[2]) * fr.S + (K.dz || 0);
  }
  // A longer wing than the model's (the 109 T's): her outer panels, from
  // `from` out, drawn out evenly to reach `span`.
  if (K.stretch) {
    const { from, span } = K.stretch, k = (span / 2 - from) / (K.span / 2 - from);
    for (let v = 0; v < NV; v++) {
      const x = P[v * 3], a = Math.abs(x);
      if (a > from) P[v * 3] = Math.sign(x) * (from + (a - from) * k);
    }
  }
};
place();

// Runs of faces joined by index, each with its box in her level frame.
const up = new Int32Array(NV).map((_, i) => i);
const find = (a) => { while (up[a] !== a) { up[a] = up[up[a]]; a = up[a]; } return a; };
for (let t = 0; t < NT; t++) { up[find(raw.T[t * 3 + 1])] = find(raw.T[t * 3]); up[find(raw.T[t * 3 + 2])] = find(raw.T[t * 3]); }
// And points standing at one place are one point: a model cut at its
// texture seams, or written as loose triangles, still hangs together.
{
  const at = new Map();
  for (let v = 0; v < NV; v++) {
    const k = `${Math.round(Q[v * 3] * 2e4)},${Math.round(Q[v * 3 + 1] * 2e4)},${Math.round(Q[v * 3 + 2] * 2e4)}`;
    const w = at.get(k);
    if (w === undefined) at.set(k, v); else up[find(v)] = find(w);
  }
}
let FIND = find;
const rejoin = (f) => { FIND = f; comps(); };
let COMP = null;
function comps() {
  const boxes = new Map();
  COMP = new Array(NT);
  for (let t = 0; t < NT; t++) {
    const r = FIND(raw.T[t * 3]);
    let b = boxes.get(r);
    if (!b) boxes.set(r, b = { id: boxes.size, n: 0, lo: [Infinity, Infinity, Infinity], hi: [-Infinity, -Infinity, -Infinity], mlo: [Infinity, Infinity, Infinity], mhi: [-Infinity, -Infinity, -Infinity] });
    b.n++;
    for (let k = 0; k < 3; k++) {
      const v = raw.T[t * 3 + k];
      for (let c = 0; c < 3; c++) { b.lo[c] = Math.min(b.lo[c], P[v * 3 + c]); b.hi[c] = Math.max(b.hi[c], P[v * 3 + c]); }
      // Its box in the model's own metres and axes too (`mlo`, `mhi`).
      for (let c = 0; c < 3; c++) { b.mlo[c] = Math.min(b.mlo[c], MP[v * 3 + c]); b.mhi[c] = Math.max(b.mhi[c], MP[v * 3 + c]); }
    }
    COMP[t] = b;
  }
  for (const b of boxes.values()) b.c = [0, 1, 2].map((c) => (b.lo[c] + b.hi[c]) / 2);
}
comps();
const ctxOf = (t) => ({
  t, c: cen(P, t),
  // The middle of the face as the model has it (its own metres and axes).
  get m() { return cen(MP, t); },
  // How far the face itself reaches along each axis (her level frame).
  get ext() {
    const lo = [Infinity, Infinity, Infinity], hi = [-Infinity, -Infinity, -Infinity];
    for (let k = 0; k < 3; k++) { const v = raw.T[t * 3 + k]; for (let c = 0; c < 3; c++) { lo[c] = Math.min(lo[c], P[v * 3 + c]); hi[c] = Math.max(hi[c], P[v * 3 + c]); } }
    return hi.map((v, c) => v - lo[c]);
  }, node: nodeName(raw.L[t]), parent: nodeName(parentOf.get(raw.L[t]) ?? 0),
  ni: raw.L[t], mat: raw.M[t], matName: (MATS[raw.M[t]] || {}).name || '', comp: COMP[t],
  // The middle of the face in her picture (0..1, as glTF lays it).
  get uv() {
    if (!raw.UV) return null;
    const u = [0, 0];
    for (let k = 0; k < 3; k++) { const v = raw.T[t * 3 + k]; u[0] += raw.UV[v * 2] / 3; u[1] += raw.UV[v * 2 + 1] / 3; }
    return u;
  },
});
if (K.drop) {
  for (let t = 0; t < NT; t++) if (K.drop(ctxOf(t))) keep[t] = 0;
  fr = frameOf(keep);
  place();
  comps();
}
const r3 = (a) => a.map((v) => Math.round(v * 1000) / 1000);

// Faces crossing a plane where she breaks (`cuts`: [axis, metres] in her level
// frame) are cut along it, so a piece shot off her leaves a straight edge,
// not the teeth of a low-poly model's long faces.
if (K.cuts && K.cuts.length) {
  let T = Array.from(raw.T), L = Array.from(raw.L), M = Array.from(raw.M), kp = Array.from(keep);
  const q = Array.from(Q), qn = Array.from(QN), uv = raw.UV ? Array.from(raw.UV) : null;
  const mp = Array.from(MP);
  const pos = (v, a) => (q[v * 3 + a] - fr.o[a]) * fr.S + (a === 2 ? (K.dz || 0) : 0);
  const mid = (a, b, f) => {
    for (let c = 0; c < 3; c++) q.push(q[a * 3 + c] + (q[b * 3 + c] - q[a * 3 + c]) * f);
    for (let c = 0; c < 3; c++) qn.push(qn[a * 3 + c] + (qn[b * 3 + c] - qn[a * 3 + c]) * f);
    for (let c = 0; c < 3; c++) mp.push(mp[a * 3 + c] + (mp[b * 3 + c] - mp[a * 3 + c]) * f);
    if (uv) for (let c = 0; c < 2; c++) uv.push(uv[a * 2 + c] + (uv[b * 2 + c] - uv[a * 2 + c]) * f);
    return q.length / 3 - 1;
  };
  for (const [axis, at] of K.cuts) {
    const a = 'xyz'.indexOf(axis);
    const nT = [], nL = [], nM = [], nK = [];
    const memo = new Map();
    const edge = (u, w) => {
      const k = u < w ? u + ',' + w : w + ',' + u;
      let m = memo.get(k);
      if (m === undefined) { const du = pos(u, a) - at, dw = pos(w, a) - at; m = mid(u, w, du / (du - dw)); memo.set(k, m); }
      return m;
    };
    for (let t = 0; t < T.length / 3; t++) {
      const v = [T[t * 3], T[t * 3 + 1], T[t * 3 + 2]];
      const d = v.map((x) => pos(x, a) - at);
      const push = (x, y, z) => { nT.push(x, y, z); nL.push(L[t]); nM.push(M[t]); nK.push(kp[t]); };
      const pos_ = d.map((x) => x > 1e-5), neg_ = d.map((x) => x < -1e-5);
      if (!kp[t] || !(pos_.some(Boolean) && neg_.some(Boolean))) { push(...v); continue; }
      // The lone point on one side, the other two on the other (or on the plane).
      let i = [0, 1, 2].find((k) => pos_[k] && !pos_[(k + 1) % 3] && !pos_[(k + 2) % 3]);
      if (i === undefined) i = [0, 1, 2].find((k) => neg_[k] && !neg_[(k + 1) % 3] && !neg_[(k + 2) % 3]);
      const A = v[i], B = v[(i + 1) % 3], C = v[(i + 2) % 3];
      const dB = d[(i + 1) % 3], dC = d[(i + 2) % 3];
      const mB = Math.abs(dB) <= 1e-5 ? B : edge(A, B), mC = Math.abs(dC) <= 1e-5 ? C : edge(A, C);
      push(A, mB, mC);
      if (mB !== B) push(mB, B, C);
      if (mC !== C) push(mB, C, mC);
    }
    T = nT; L = nL; M = nM; kp = nK;
  }
  raw.T = Uint32Array.from(T); raw.L = Int32Array.from(L); raw.M = Int32Array.from(M);
  if (uv) raw.UV = Float32Array.from(uv);
  Q = Float64Array.from(q); QN = Float64Array.from(qn); MP = Float64Array.from(mp);
  NT = raw.T.length / 3; NV = Q.length / 3;
  keep = Uint8Array.from(kp);
  P = new Float64Array(NV * 3);
  place();
  // Joined as before, now over the new points too.
  const up2 = new Int32Array(NV).map((_, i) => i);
  const f2 = (x) => { while (up2[x] !== x) { up2[x] = up2[up2[x]]; x = up2[x]; } return x; };
  for (let t = 0; t < NT; t++) { up2[f2(raw.T[t * 3 + 1])] = f2(raw.T[t * 3]); up2[f2(raw.T[t * 3 + 2])] = f2(raw.T[t * 3]); }
  const at2 = new Map();
  for (let v = 0; v < NV; v++) {
    const k = `${Math.round(Q[v * 3] * 2e4)},${Math.round(Q[v * 3 + 1] * 2e4)},${Math.round(Q[v * 3 + 2] * 2e4)}`;
    const w = at2.get(k);
    if (w === undefined) at2.set(k, v); else up2[f2(v)] = f2(w);
  }
  rejoin(f2);
  console.log('cut', K.cuts.length, 'planes:', NT, 'faces');
}

if (process.env.PARTS) {
  const runs = new Map();
  for (let t = 0; t < NT; t++) {
    if (!keep[t]) continue;
    const b = COMP[t];
    const key = `${raw.L[t]}:${b.id}`;
    let q = runs.get(key);
    if (!q) runs.set(key, q = { node: nodeName(raw.L[t]), mat: raw.M[t], n: 0, b });
    q.n++;
  }
  const min = +(process.env.PARTS_MIN || 20);
  for (const q of [...runs.values()].filter((q) => q.n >= min).sort((a, b) => b.n - a.n)) {
    console.log(`${q.node} m${q.mat} ${q.n}t x ${q.b.lo[0].toFixed(2)}..${q.b.hi[0].toFixed(2)} y ${q.b.lo[1].toFixed(2)}..${q.b.hi[1].toFixed(2)} z ${q.b.lo[2].toFixed(2)}..${q.b.hi[2].toFixed(2)}`);
  }
  console.log('extent', JSON.stringify(frameOf(keep)), 'S', fr.S);
  process.exit(0);
}

// COMPS='{"lo":[..],"hi":[..]}' DUMP=<file>: every run of faces whose middle is
// in the box dumped as a piece of its own, named by its index and size.
if (process.env.COMPS) {
  const bx = JSON.parse(process.env.COMPS);
  const d = {};
  for (let t = 0; t < NT; t++) {
    if (!keep[t]) continue;
    const b = COMP[t];
    if ([0, 1, 2].some((c) => b.c[c] < bx.lo[c] || b.c[c] > bx.hi[c])) continue;
    const k = `c${b.id}_${b.n}`;
    const g = (d[k] ||= { P: [], T: [], G: [] });
    for (let q = 0; q < 3; q++) { const v = raw.T[t * 3 + q]; g.P.push(P[v * 3], P[v * 3 + 1], P[v * 3 + 2]); g.G.push(0); g.T.push(g.P.length / 3 - 1); }
  }
  for (const [k, g] of Object.entries(d)) { const b = COMP.find((q) => q && `c${q.id}_${q.n}` === k); console.log(k, r3(b.lo), r3(b.hi)); }
  writeFileSync(process.env.DUMP, JSON.stringify(d));
  process.exit(0);
}

// ---- every face into its piece --------------------------------------------
const SEG = new Array(NT);
const TAGS = new Uint8Array(NT);
// Which way a face must look (`face`, a kind's own rule, in her level frame):
// some models draw decals inside out, faces and normals both, which a
// two-sided material hides and the game's darkened back faces show.
const FACE = new Array(NT);
// Or (`decals`): any face `on` picks that lies flat on her skin (a face
// `skin` picks, within `near` of its plane and `reach` along it) looks the
// way that skin does.
if (K.decals) {
  const D = K.decals, near = D.near ?? 0.015, reach = D.reach ?? 0.3;
  const fn = (t) => {
    const [a, b, c] = [raw.T[t * 3], raw.T[t * 3 + 1], raw.T[t * 3 + 2]];
    const e1 = [0, 1, 2].map((k) => P[b * 3 + k] - P[a * 3 + k]);
    const e2 = [0, 1, 2].map((k) => P[c * 3 + k] - P[a * 3 + k]);
    const n = [e1[1] * e2[2] - e1[2] * e2[1], e1[2] * e2[0] - e1[0] * e2[2], e1[0] * e2[1] - e1[1] * e2[0]];
    const l = Math.hypot(...n) || 1;
    return { c: [0, 1, 2].map((k) => (P[a * 3 + k] + P[b * 3 + k] + P[c * 3 + k]) / 3), n: n.map((v) => v / l) };
  };
  const cell = reach, grid = new Map();
  const key = (x, y, z) => `${x},${y},${z}`;
  for (let t = 0; t < NT; t++) {
    if (!keep[t] || !D.skin(ctxOf(t))) continue;
    const f = fn(t);
    const k = key(...f.c.map((v) => Math.floor(v / cell)));
    (grid.get(k) || grid.set(k, []).get(k)).push(f);
  }
  let n = 0;
  for (let t = 0; t < NT; t++) {
    if (!keep[t] || !D.on(ctxOf(t))) continue;
    const f = fn(t);
    const g = f.c.map((v) => Math.floor(v / cell));
    let best = null, bd = Infinity;
    for (let i = -1; i <= 1; i++) for (let j = -1; j <= 1; j++) for (let k = -1; k <= 1; k++) {
      for (const s of grid.get(key(g[0] + i, g[1] + j, g[2] + k)) || []) {
        const d = [0, 1, 2].map((q) => f.c[q] - s.c[q]);
        const off = Math.abs(d[0] * s.n[0] + d[1] * s.n[1] + d[2] * s.n[2]);
        const along = Math.hypot(...d);
        const par = Math.abs(f.n[0] * s.n[0] + f.n[1] * s.n[1] + f.n[2] * s.n[2]);
        if (off < near && along < reach && par > 0.9 && along < bd) { bd = along; best = s; }
      }
    }
    if (best) { FACE[t] = best.n; n++; }
  }
  console.log('decals on her skin', n, 'faces');
}
for (let t = 0; t < NT; t++) {
  if (!keep[t]) continue;
  const ctx = ctxOf(t);
  if (K.face) FACE[t] = K.face(ctx) || FACE[t] || null;
  const r = K.piece(ctx);
  if (!r) { keep[t] = 0; continue; }
  const [seg, tag] = Array.isArray(r) ? r : [r, 0];
  SEG[t] = seg;
  TAGS[t] = tag;
}

// ---- her pictures, packed ---------------------------------------------------
// Each material she is drawn in that has a picture gets a tile of the atlas;
// a material with only a colour, and her glass, are painted into a tile of
// their own. Kinds painted in their module's own colours (`texture: false`)
// have none.
const TILE = new Uint8Array(NT).fill(255);
let ATLAS = null;
if (K.texture !== false) {
  const used = new Map();
  for (let t = 0; t < NT; t++) if (keep[t]) used.set(raw.M[t], (used.get(raw.M[t]) || 0) + 1);
  const tiles = [];
  const glassCol = K.glass || [0.2, 0.26, 0.3];
  // A material with only a colour is no tile: its colour goes in `flat`, and
  // its faces read it as tile 200 + its place there.
  const flat = [];
  const flatOf = new Map();
  for (const [mi] of [...used].sort((a, b) => b[1] - a[1])) {
    const info = MATS[mi] || { image: null, factor: [0.6, 0.6, 0.6, 1] };
    if (info.image === null && !K.recolour) {
      const f = info.factor || [0.6, 0.6, 0.6, 1];
      const c = info.blend && K.isGlass && K.isGlass(mi, info) ? glassCol : [f[0], f[1], f[2]];
      flatOf.set(mi, 200 + flat.length);
      flat.push(c.map((v) => +v.toFixed(4)));
      continue;
    }
    const size = (K.tileSize && K.tileSize(mi, info)) || (info.image === null ? 16 : 1024);
    tiles.push({ mi, info, size });
  }
  if (flat.length > 54) throw new Error('too many flat colours');
  // Shelf-packed, biggest first, into a power-of-two square.
  tiles.sort((a, b) => b.size - a.size);
  const area = tiles.reduce((s, q) => s + q.size * q.size, 0);
  let W = 16;
  while (W * W < area) W *= 2;
  for (;;) {
    let x = 0, y = 0, shelf = 0, ok = true;
    for (const q of tiles) {
      if (x + q.size > W) { x = 0; y += shelf; shelf = 0; }
      if (y + q.size > W) { ok = false; break; }
      q.x = x; q.y = y; x += q.size; shelf = Math.max(shelf, q.size);
    }
    if (ok) break;
    W *= 2;
  }
  const img = Buffer.alloc(W * W * 3);
  for (const [i, q] of tiles.entries()) {
    q.index = i;
    let px;
    const f = q.info.factor || [1, 1, 1, 1];
    if (q.info.image !== null) {
      const im = j.images[q.info.image];
      const { data } = await sharp(Buffer.from(raw.views[im.bufferView])).resize(q.size, q.size, { fit: 'fill' })
        .ensureAlpha().raw().toBuffer({ resolveWithObject: true });
      // A kind's own touches to her picture (RGBA, q.size square): markings
      // that were never hers painted out.
      if (K.patch) K.patch(data, q.size, q.mi);
      px = (k) => {
        const a = data[k * 4 + 3] / 255;
        const c = [0, 1, 2].map((ch) => data[k * 4 + ch] / 255 * f[ch]);
        // Glass: the frames the picture draws over the glass colour.
        if (q.info.blend && K.isGlass && K.isGlass(q.mi, q.info)) return c.map((v, ch) => v * a + glassCol[ch] * (1 - a));
        return c;
      };
    } else {
      const c = q.info.blend && K.isGlass && K.isGlass(q.mi, q.info) ? glassCol : [f[0], f[1], f[2]];
      px = () => c;
    }
    if (K.recolour) {
      const p0 = px;
      px = (k) => K.recolour(p0(k), { mi: q.mi, u: (k % q.size) / q.size, v: Math.floor(k / q.size) / q.size, info: q.info });
    }
    for (let yy = 0; yy < q.size; yy++) {
      for (let xx = 0; xx < q.size; xx++) {
        const c = px(yy * q.size + xx);
        const o = ((q.y + yy) * W + q.x + xx) * 3;
        for (let ch = 0; ch < 3; ch++) img[o + ch] = Math.max(0, Math.min(255, Math.round(c[ch] * 255)));
      }
    }
  }
  const byMat = new Map(tiles.map((q) => [q.mi, q]));
  for (let t = 0; t < NT; t++) if (keep[t] && TAGS[t] < 20) TILE[t] = flatOf.get(raw.M[t]) ?? byMat.get(raw.M[t]).index;
  // Only after texture tiles: a material whose own texture coordinates sit
  // flipped (v running down from 0 to -1) reads the same through fract().
  const jpg = await sharp(img, { raw: { width: W, height: W, channels: 3 } }).jpeg({ quality: 86, chromaSubsampling: '4:4:4' }).toBuffer();
  ATLAS = {
    W, uri: `data:image/jpeg;base64,${jpg.toString('base64')}`,
    tiles: tiles.map((q) => [q.x / W, q.y / W, q.size / W, q.size / W].map((v) => +v.toFixed(6))),
    flat,
  };
  console.log(`atlas ${W}x${W}, ${tiles.length} tiles, ${(jpg.length / 1024).toFixed(0)} KB`);
}

// ---- the geometry the pieces are made of -------------------------------------
// Every piece is a list of triangles over points of its own: position in her
// level frame, normal, texture coordinate, tag and tile.
const GEO = {};
const geoOf = (seg) => (GEO[seg] ||= { P: [], N: [], U: [], G: [], K: [], T: [], map: new Map() });
function smoothNormals() {
  // The model's own normals where it has them, else off its faces.
  const acc = new Float64Array(NV * 3);
  for (let t = 0; t < NT; t++) {
    if (!keep[t]) continue;
    const [a, b, c] = [raw.T[t * 3], raw.T[t * 3 + 1], raw.T[t * 3 + 2]];
    const e1 = [0, 1, 2].map((k) => P[b * 3 + k] - P[a * 3 + k]);
    const e2 = [0, 1, 2].map((k) => P[c * 3 + k] - P[a * 3 + k]);
    const n = [e1[1] * e2[2] - e1[2] * e2[1], e1[2] * e2[0] - e1[0] * e2[2], e1[0] * e2[1] - e1[1] * e2[0]];
    for (const v of [a, b, c]) for (let k = 0; k < 3; k++) acc[v * 3 + k] += n[k];
  }
  const N = new Float64Array(NV * 3);
  for (let v = 0; v < NV; v++) {
    if (Number.isFinite(QN[v * 3]) && !K.ownNormals) { for (let k = 0; k < 3; k++) N[v * 3 + k] = QN[v * 3 + k]; continue; }
    const l = Math.hypot(acc[v * 3], acc[v * 3 + 1], acc[v * 3 + 2]) || 1;
    for (let k = 0; k < 3; k++) N[v * 3 + k] = acc[v * 3 + k] / l;
  }
  return N;
}
const NRM = smoothNormals();
let TURNED = 0;
/** Whether face t looks away from where `face` says it must. */
function turned(t) {
  const want = FACE[t];
  if (!want) return false;
  const [a, b, c] = [raw.T[t * 3], raw.T[t * 3 + 1], raw.T[t * 3 + 2]];
  const e1 = [0, 1, 2].map((k) => P[b * 3 + k] - P[a * 3 + k]);
  const e2 = [0, 1, 2].map((k) => P[c * 3 + k] - P[a * 3 + k]);
  const n = [e1[1] * e2[2] - e1[2] * e2[1], e1[2] * e2[0] - e1[0] * e2[2], e1[0] * e2[1] - e1[1] * e2[0]];
  return n[0] * want[0] + n[1] * want[1] + n[2] * want[2] < 0;
}
for (let t = 0; t < NT; t++) {
  if (!keep[t]) continue;
  const g = geoOf(SEG[t]);
  const tri = [];
  const flip = turned(t);
  const sg = flip ? -1 : 1;
  for (let k = 0; k < 3; k++) {
    const v = raw.T[t * 3 + k];
    const key = `${v}|${TAGS[t]}|${TILE[t]}${flip ? '|f' : ''}`;
    let n = g.map.get(key);
    if (n === undefined) {
      n = g.P.length / 3;
      g.map.set(key, n);
      g.P.push(P[v * 3], P[v * 3 + 1], P[v * 3 + 2]);
      g.N.push(sg * NRM[v * 3], sg * NRM[v * 3 + 1], sg * NRM[v * 3 + 2]);
      g.U.push(raw.UV[v * 2], raw.UV[v * 2 + 1]);
      g.G.push(TAGS[t]);
      g.K.push(TILE[t]);
    }
    tri.push(n);
  }
  if (flip) { [tri[1], tri[2]] = [tri[2], tri[1]]; TURNED++; }
  g.T.push(...tri);
}

// ---- reading her shape -------------------------------------------------------
const V3 = {
  add: (a, b) => [a[0] + b[0], a[1] + b[1], a[2] + b[2]],
  sub: (a, b) => [a[0] - b[0], a[1] - b[1], a[2] - b[2]],
  mul: (a, s) => [a[0] * s, a[1] * s, a[2] * s],
  cross: (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]],
  norm: (a) => { const l = Math.hypot(a[0], a[1], a[2]) || 1; return [a[0] / l, a[1] / l, a[2] / l]; },
};
const triList = (segs) => {
  const out = [];
  for (const s of [].concat(segs)) {
    const g = GEO[s];
    if (!g) continue;
    for (let t = 0; t < g.T.length; t += 3) {
      if (g.G[g.T[t]] >= 20) continue;
      out.push([0, 1, 2].map((k) => [g.P[g.T[t + k] * 3], g.P[g.T[t + k] * 3 + 1], g.P[g.T[t + k] * 3 + 2]]));
    }
  }
  return out;
};
function boxOf(segs, pick = null) {
  const lo = [Infinity, Infinity, Infinity], hi = [-Infinity, -Infinity, -Infinity];
  for (const s of [].concat(segs)) {
    const g = GEO[s];
    if (!g) continue;
    for (let i = 0; i < g.P.length; i += 3) {
      const p = [g.P[i], g.P[i + 1], g.P[i + 2]];
      if (pick && !pick(p, g.G[i / 3])) continue;
      for (let c = 0; c < 3; c++) { lo[c] = Math.min(lo[c], p[c]); hi[c] = Math.max(hi[c], p[c]); }
    }
  }
  return { lo, hi, c: [0, 1, 2].map((c) => (lo[c] + hi[c]) / 2) };
}
/** Every height a vertical line at (x, z) crosses on these triangles, lowest first. */
function heights(tris, x, z) {
  const out = [];
  for (const [a, b, c] of tris) {
    if (x < Math.min(a[0], b[0], c[0]) || x > Math.max(a[0], b[0], c[0])) continue;
    if (z < Math.min(a[2], b[2], c[2]) || z > Math.max(a[2], b[2], c[2])) continue;
    const d = (b[2] - c[2]) * (a[0] - c[0]) + (c[0] - b[0]) * (a[2] - c[2]);
    if (Math.abs(d) < 1e-12) continue;
    const l0 = ((b[2] - c[2]) * (x - c[0]) + (c[0] - b[0]) * (z - c[2])) / d;
    const l1 = ((c[2] - a[2]) * (x - c[0]) + (a[0] - c[0]) * (z - c[2])) / d;
    const l2 = 1 - l0 - l1;
    if (l0 < -1e-9 || l1 < -1e-9 || l2 < -1e-9) continue;
    out.push(l0 * a[1] + l1 * b[1] + l2 * c[1]);
  }
  return out.sort((p, q) => p - q);
}
/**
 * Her section in the plane z = `z` (or, `axis: 'x'`, x = `z`): from a middle
 * point, how far out in each of `n` directions her skin is first met.
 */
function section(tris, z, mid, n = 32, axis = 'z') {
  const A = axis === 'z' ? 2 : 0, U = axis === 'z' ? 0 : 2;
  const segs = [];
  for (const tri of tris) {
    const s = tri.map((p) => p[A] - z);
    const pts = [];
    for (let k = 0; k < 3; k++) {
      const p = tri[k], q = tri[(k + 1) % 3], a = s[k], b = s[(k + 1) % 3];
      if ((a <= 0 && b > 0) || (a > 0 && b <= 0)) {
        const f = a / (a - b);
        pts.push([p[U] + (q[U] - p[U]) * f, p[1] + (q[1] - p[1]) * f]);
      }
    }
    if (pts.length === 2) segs.push(pts);
  }
  const out = [];
  for (let i = 0; i < n; i++) {
    const th = (i / n) * Math.PI * 2;
    const d = [Math.sin(th), Math.cos(th)];
    let best = Infinity;
    for (const [p, q] of segs) {
      // mid + d s = p + (q - p) w
      const e = [q[0] - p[0], q[1] - p[1]];
      const den = d[0] * -e[1] + d[1] * e[0];
      if (Math.abs(den) < 1e-12) continue;
      const r = [p[0] - mid[0], p[1] - mid[1]];
      const s = (r[0] * -e[1] + r[1] * e[0]) / den;
      const w = (d[0] * r[1] - d[1] * r[0]) / den;
      if (w < 0 || w > 1 || s < 0.02) continue;
      best = Math.min(best, s);
    }
    out.push(Number.isFinite(best) ? best : null);
  }
  // Directions that met nothing take their neighbours'.
  for (let pass = 0; pass < n; pass++) {
    for (let i = 0; i < n; i++) if (out[i] === null) out[i] = out[(i + 1) % n] ?? out[(i + n - 1) % n];
  }
  return out;
}

// ---- adding to her ----------------------------------------------------------
function addTri(seg, a, b, c, tag, twoSided = true) {
  const g = geoOf(seg);
  const n = V3.norm(V3.cross(V3.sub(b, a), V3.sub(c, a)));
  for (const [pts, nn] of twoSided ? [[[a, b, c], n], [[a, c, b], V3.mul(n, -1)]] : [[[a, b, c], n]]) {
    for (const p of pts) {
      g.P.push(...p); g.N.push(...nn); g.U.push(0, 0); g.G.push(tag); g.K.push(255);
      g.T.push(g.P.length / 3 - 1);
    }
  }
}
const quad = (seg, a, b, c, d, tag, two = true) => { addTri(seg, a, b, c, tag, two); addTri(seg, a, c, d, tag, two); };
/** A tube or a body of revolution, `prof` [along, radius] from `from` along `axis`. */
function lathe(seg, from, axis, prof, tag, n = 10) {
  const w = V3.norm(axis);
  const tt = Math.abs(w[1]) < 0.9 ? [0, 1, 0] : [1, 0, 0];
  const u = V3.norm(V3.cross(tt, w)), v = V3.cross(w, u);
  const ring = (s, r) => Array.from({ length: n }, (_, i) => {
    const th = (i / n) * Math.PI * 2;
    return V3.add(V3.add(from, V3.mul(w, s)), V3.add(V3.mul(u, Math.cos(th) * r), V3.mul(v, Math.sin(th) * r)));
  });
  for (let i = 0; i < prof.length - 1; i++) {
    const r0 = ring(...prof[i]), r1 = ring(...prof[i + 1]);
    for (let k = 0; k < n; k++) quad(seg, r0[k], r1[k], r1[(k + 1) % n], r0[(k + 1) % n], tag, false);
  }
  // Caps, so a cut tube is not open.
  for (const [i, s] of [[0, -1], [prof.length - 1, 1]]) {
    const r = ring(...prof[i]);
    const c = V3.add(from, V3.mul(w, prof[i][0]));
    for (let k = 0; k < n; k++) addTri(seg, c, r[k], r[(k + 1) % n], tag);
  }
}
function slab(seg, c, ax, h, tag) {
  for (let f = 0; f < 3; f++) {
    for (const s of [-1, 1]) {
      const n = V3.mul(ax[f], s);
      const a = ax[(f + 1) % 3], b = ax[(f + 2) % 3];
      const ha = h[(f + 1) % 3], hb = h[(f + 2) % 3];
      const ctr = V3.add(c, V3.mul(n, h[f]));
      const q = [[-1, -1], [1, -1], [1, 1], [-1, 1]].map(([i, k]) => V3.add(V3.add(ctr, V3.mul(a, i * ha)), V3.mul(b, k * hb)));
      if (s > 0) quad(seg, q[0], q[1], q[2], q[3], tag, false); else quad(seg, q[0], q[3], q[2], q[1], tag, false);
    }
  }
}

/**
 * A wing's structure: a rib at every `step` across it from `x0` to `x1` (and
 * one hard against each end, so a panel shot off shows its rib), and its
 * spars along it at the chord fractions `spars`, each held inside her skin.
 * Read off the panel's own triangles (`from`), written into `seg`.
 */
function wingFrame({ seg, from = seg, x0, x1, step = 0.45, spars = [0.22, 0.68], inset = 0.12, zLimit = null }) {
  const tris = triList(from);
  const lo = Math.min(x0, x1), hi = Math.max(x0, x1);
  const bucket = new Map();
  for (const tr of tris) {
    const a = Math.floor(Math.min(tr[0][0], tr[1][0], tr[2][0]) / 0.1), b = Math.floor(Math.max(tr[0][0], tr[1][0], tr[2][0]) / 0.1);
    for (let i = a; i <= b; i++) { if (!bucket.has(i)) bucket.set(i, []); bucket.get(i).push(tr); }
  }
  const station = (x) => {
    const near = bucket.get(Math.floor(x / 0.1)) || [];
    let zl = Infinity, zh = -Infinity;
    for (const tr of near) for (const p of tr) { zl = Math.min(zl, p[2]); zh = Math.max(zh, p[2]); }
    if (zLimit) { zl = Math.max(zl, zLimit[0]); zh = Math.min(zh, zLimit[1]); }
    if (!(zh > zl)) return null;
    const pts = [];
    const nz = 36;
    for (let i = 0; i <= nz; i++) {
      const z = zl + (zh - zl) * i / nz;
      const hs = heights(near, x, z);
      if (hs.length < 2) continue;
      const lo2 = hs[0], hi2 = hs[hs.length - 1];
      if (hi2 - lo2 < 0.012) continue;
      const m = (lo2 + hi2) / 2, t = (hi2 - lo2) / 2 * (1 - inset) - 0.004;
      if (t <= 0) continue;
      pts.push([z, m - t, m + t]);
    }
    // The longest run of chord found without a gap.
    let best = [], cur = [];
    const dz = (zh - zl) / nz * 1.6;
    for (const p of pts) {
      if (cur.length && p[0] - cur[cur.length - 1][0] > dz) cur = [];
      cur.push(p);
      if (cur.length > best.length) best = cur;
    }
    return best.length >= 4 ? best : null;
  };
  const xs = [];
  const n = Math.max(1, Math.round((hi - lo) / step));
  for (let i = 0; i <= n; i++) xs.push(lo + (hi - lo) * i / n);
  xs[0] = lo + 0.025; xs[xs.length - 1] = hi - 0.025;
  let prev = null;
  for (const x of xs) {
    const st = station(x);
    if (!st) { prev = null; continue; }
    // The rib: a plate between her lower and upper skin, square to the span.
    for (let i = 0; i < st.length - 1; i++) {
      const [za, la, ua] = st[i], [zb, lb, ub] = st[i + 1];
      quad(seg, [x, la, za], [x, lb, zb], [x, ub, zb], [x, ua, za], 20);
    }
    const at = (f) => {
      const z = st[0][0] + (st[st.length - 1][0] - st[0][0]) * f;
      let k = 0;
      while (k < st.length - 2 && st[k + 1][0] < z) k++;
      const a = st[k], b = st[k + 1];
      const w = Math.max(0, Math.min(1, (z - a[0]) / ((b[0] - a[0]) || 1)));
      return [z, a[1] + (b[1] - a[1]) * w, a[2] + (b[2] - a[2]) * w];
    };
    const cur = spars.map(at);
    if (prev && Math.abs(prev.x - x) < step * 2.5) {
      for (let s = 0; s < spars.length; s++) {
        const [za, la, ua] = prev.sp[s], [zb, lb, ub] = cur[s];
        quad(seg, [prev.x, la, za], [x, lb, zb], [x, ub, zb], [prev.x, ua, za], 21);
        // Its caps, top and bottom: a flange along the skin.
        const w = 0.035;
        quad(seg, [prev.x, ua, za - w], [x, ub, zb - w], [x, ub, zb + w], [prev.x, ua, za + w], 21);
        quad(seg, [prev.x, la, za - w], [x, lb, zb - w], [x, lb, zb + w], [prev.x, la, za + w], 21);
      }
    }
    prev = { x, sp: cur };
  }
}

/**
 * Formers round her fuselage at each z of `zs`: a ring held inside her skin,
 * `depth` deep, read off `from`'s triangles about the middle `mid` ([x, y]).
 */
function formers({ seg, from = seg, zs, mid, depth = 0.08, inset = 0.012, n = 28, bulkhead = [] }) {
  const tris = triList(from);
  for (const z of zs) {
    const r = section(tris, z, mid, n);
    if (r.some((v) => v === null)) continue;
    const full = bulkhead.includes(z);
    for (let i = 0; i < n; i++) {
      const k = (i + 1) % n;
      const dir = (q) => { const th = (q / n) * Math.PI * 2; return [Math.sin(th), Math.cos(th)]; };
      const [da, db] = [dir(i), dir(k)];
      const oa = Math.max(0.02, r[i] - inset), ob = Math.max(0.02, r[k] - inset);
      const ia = full ? 0 : Math.max(0.01, oa - depth), ib = full ? 0 : Math.max(0.01, ob - depth);
      const P3 = (d, s) => [mid[0] + d[0] * s, mid[1] + d[1] * s, z];
      quad(seg, P3(da, ia), P3(db, ib), P3(db, ob), P3(da, oa), full ? 21 : 20);
    }
  }
}

/**
 * Her engine, inside her cowling: a radial's crankcase and its cylinders in
 * one or two rows (`rows`, `per` a row), or an inverted vee's block and its
 * two banks (`vee`), from `z0` to `z1` about the thrust line at height `y`,
 * no wider than `r`; and the firewall behind it, filling her section there.
 */
function engine({ seg = 'body', y, z0, z1, r, rows = 2, per = 7, vee = false, firewall = true, mid = null, from = seg }) {
  const L = z1 - z0;
  if (!vee) {
    lathe(seg, [0, y, z0], [0, 0, 1], [[0, r * 0.32], [L, r * 0.36]], 22, 16);
    // The reduction gear housing out front.
    lathe(seg, [0, y, z1], [0, 0, 1], [[0, r * 0.3], [L * 0.25, r * 0.18]], 22, 12);
    for (let row = 0; row < rows; row++) {
      const zc = z0 + L * (rows === 1 ? 0.55 : 0.35 + row * 0.35);
      for (let i = 0; i < per; i++) {
        const th = ((i + (row ? 0.5 : 0)) / per) * Math.PI * 2;
        const d = [Math.sin(th), Math.cos(th), 0];
        const base = [d[0] * r * 0.3, y + d[1] * r * 0.3, zc];
        // A finned barrel, and its head.
        const prof = [];
        const len = r * 0.58;
        for (let k = 0; k <= 8; k++) prof.push([len * 0.75 * k / 8, k % 2 ? r * 0.12 : r * 0.1]);
        lathe(seg, base, d, prof, 23, 8);
        lathe(seg, V3.add(base, V3.mul(d, len * 0.75)), d, [[0, r * 0.13], [len * 0.25, r * 0.1]], 22, 8);
        // The pushrod tubes and the exhaust stack.
        lathe(seg, V3.add(base, [0, 0, -L * 0.08]), d, [[0, 0.012], [len * 0.8, 0.012]], 21, 4);
      }
    }
  } else {
    // An inverted vee: crankcase along the top, two banks of six hanging
    // either side under it.
    slab(seg, [0, y + r * 0.25, (z0 + z1) / 2], [[1, 0, 0], [0, 1, 0], [0, 0, 1]], [r * 0.28, r * 0.22, L / 2], 22);
    for (const s of [-1, 1]) {
      const ax = V3.norm([s * Math.sin(0.52), -Math.cos(0.52), 0]);
      const side = V3.norm(V3.cross(ax, [0, 0, 1]));
      const c = V3.add([0, y + r * 0.2, (z0 + z1) / 2], V3.mul(ax, r * 0.45));
      slab(seg, c, [side, ax, [0, 0, 1]], [r * 0.16, r * 0.32, L * 0.46], 23);
      for (let k = 0; k < 6; k++) {
        const z = z0 + L * (0.08 + k * 0.168);
        lathe(seg, V3.add([0, y + r * 0.2, z], V3.mul(ax, r * 0.78)), [s * 0.9, 0.1, 0], [[0, 0.03], [r * 0.32, 0.028]], 22, 6);
      }
    }
    // The supercharger on her side, and the bearers.
    lathe(seg, [-r * 0.55, y, z0 + L * 0.18], [1, 0, 0], [[0, r * 0.2], [r * 0.18, r * 0.2]], 21, 12);
    for (const s of [-1, 1]) lathe(seg, [s * r * 0.6, y + r * 0.1, z0 - L * 0.05], [0, 0, 1], [[0, 0.025], [L * 1.0, 0.025]], 23, 6);
  }
  if (firewall) formers({ seg, from, zs: [z0 - 0.03], mid: mid || [0, y], bulkhead: [z0 - 0.03], inset: 0.01 });
}

/** A fuel tank inside a wing or her fuselage: a box of rubber. */
const tank = (seg, c, h) => slab(seg, c, [[1, 0, 0], [0, 1, 0], [0, 0, 1]], h, 24);

// ---- the old legs ----------------------------------------------------------
const LEGS = JSON.parse(readFileSync(path.join(ROOT, 'build/plane-legs.json'), 'utf8'));
/** An old sculpt's piece, decoded: points about its hinge, with its tags. */
function oldPiece(b64) {
  const b = Buffer.from(b64, 'base64');
  const w0 = b.readUInt32LE(0);
  if (w0 & 0x40000000) {
    // packPieceCompact: centimetres, maybe colours.
    const nv = w0 & 0x3fffffff, nt = b.readUInt32LE(4), rgb = !!(w0 & 0x80000000);
    let p = 8;
    const P0 = [], N0 = [], G0 = [], T0 = [];
    for (let i = 0; i < nv * 3; i++, p += 2) P0.push(b.readInt16LE(p) / 100);
    for (let i = 0; i < nv * 3; i++, p += 1) N0.push(b.readInt8(p) / 127);
    for (let i = 0; i < nv; i++) G0.push(5);
    if (rgb) p += nv * 3;
    if (p % 2) p++;
    for (let i = 0; i < nt * 3; i++, p += 2) T0.push(b.readUInt16LE(p));
    return { P: P0, N: N0, G: G0, T: T0 };
  }
  const nv = w0, nt = b.readUInt32LE(4);
  let p = 8;
  const P0 = [], N0 = [], G0 = [], T0 = [];
  for (let i = 0; i < nv * 3; i++, p += 2) P0.push(b.readInt16LE(p) / 1000);
  for (let i = 0; i < nv * 3; i++, p += 1) N0.push(b.readInt8(p) / 127);
  for (let i = 0; i < nv; i++, p += 1) G0.push(b[p]);
  if (p % 2) p++;
  for (let i = 0; i < nt * 3; i++, p += 2) T0.push(b.readUInt16LE(p));
  return { P: P0, N: N0, G: G0, T: T0 };
}
/**
 * One old leg into piece `seg`, about the new hinge `at` (level frame):
 * `fn(p)` maps each of its points (about its old hinge) where it goes, about
 * the new one.
 */
function borrowLeg(seg, b64, at, fn = (p) => p, tagMap = (t) => t) {
  const o = oldPiece(b64);
  const g = geoOf(seg);
  const base = g.P.length / 3;
  for (let i = 0; i < o.P.length / 3; i++) {
    const p = fn([o.P[i * 3], o.P[i * 3 + 1], o.P[i * 3 + 2]]);
    const n = fn([o.N[i * 3], o.N[i * 3 + 1], o.N[i * 3 + 2]], true);
    g.P.push(p[0] + at[0], p[1] + at[1], p[2] + at[2]);
    g.N.push(...V3.norm(n)); g.U.push(0, 0); g.G.push(tagMap(o.G[i])); g.K.push(255);
  }
  for (const v of o.T) g.T.push(base + v);
}

// ---- the kind's own work: legs, insides, hinges -----------------------------
/**
 * Glazing for a greenhouse a model draws only the frames of: a shell lofted
 * through her frames' outline, station by station (`step`) from z0 to z1,
 * from sill to sill (`sill`, or `sillAt(z)`), just inside them (`inset`).
 * Tag 2 (glass), no picture of its own.
 */
function glaze({ seg = 'body', from = ['body'], z0, z1, step = 0.08, sill, sillAt, inset = 0.012, n = 14, p = 2.6, tag = 2 }) {
  const tris = triList(from);
  const st = [];
  for (let z = z0; z <= z1 + 1e-6; z += step) {
    const lo = sillAt ? sillAt(z) : sill;
    let w = 0, h = -Infinity;
    for (const tri of tris) {
      const d = tri.map((q) => q[2] - z);
      for (let k = 0; k < 3; k++) {
        const a = tri[k], b = tri[(k + 1) % 3], da = d[k], db = d[(k + 1) % 3];
        if ((da > 0) === (db > 0)) continue;
        const f = da / (da - db);
        const x = a[0] + (b[0] - a[0]) * f, y = a[1] + (b[1] - a[1]) * f;
        if (y < lo || Math.abs(x) > 0.9) continue;
        w = Math.max(w, Math.abs(x)); h = Math.max(h, y);
      }
    }
    st.push({ z, lo, w, h });
  }
  // Her frames stand proud of the glass between them: the glass runs over
  // the outline of the nearest frames either side (the most within `reach`).
  const reach = Math.max(1, Math.round(0.22 / step));
  const hoops = [];
  st.forEach((q, i) => {
    let w = 0, h = -Infinity;
    for (let k = Math.max(0, i - reach); k <= Math.min(st.length - 1, i + reach); k++) { w = Math.max(w, st[k].w); h = Math.max(h, st[k].h); }
    if (w < 0.05 || h < q.lo + 0.05) return;
    const ring = [];
    for (let j = 0; j <= n; j++) {
      const th = -Math.PI / 2 + (j / n) * Math.PI;
      const sn = Math.sin(th), cs = Math.cos(th);
      ring.push([Math.sign(sn) * Math.abs(sn) ** (2 / p) * (w - inset), q.lo + Math.abs(cs) ** (2 / p) * (h - q.lo - inset), q.z]);
    }
    hoops.push(ring);
  });
  for (let k = 1; k < hoops.length; k++) {
    for (let i = 0; i < n; i++) {
      const a = hoops[k - 1][i], b = hoops[k - 1][i + 1], c = hoops[k][i + 1], d = hoops[k][i];
      addTri(seg, a, b, c, tag); addTri(seg, a, c, d, tag);
    }
  }
  // Her windscreen: the foremost hoop closed.
  const f = hoops[hoops.length - 1];
  if (f) { const m = [0, f[0][1], f[0][2]]; for (let i = 0; i < n; i++) addTri(seg, m, f[i], f[i + 1], tag); }
  return hoops.length;
}

/** A point as the model has it, in her level frame. */
function toLevel(p) {
  const A = [p[0], p[1], p[2]];
  turn(A);
  if (K.pitch) {
    const c = Math.cos(K.pitch), s = Math.sin(K.pitch), y = A[1], z = A[2];
    A[1] = y * c - z * s; A[2] = y * s + z * c;
  }
  const o = [(A[0] - fr.o[0]) * fr.S, (A[1] - fr.o[1]) * fr.S, (A[2] - fr.o[2]) * fr.S + (K.dz || 0)];
  if (K.stretch) {
    const { from, span } = K.stretch, k = (span / 2 - from) / (K.span / 2 - from), a = Math.abs(o[0]);
    if (a > from) o[0] = Math.sign(o[0]) * (from + (a - from) * k);
  }
  return o;
}
const api = {
  K, GEO, toLevel, geoOf, boxOf, triList, heights, section, addTri, quad, lathe, slab, tank, glaze,
  wingFrame, formers, engine, borrowLeg, oldPiece, LEGS, V3, r3, P, keep, SEG, TAGS, raw, COMP,
  /** Move every point of a piece (level frame). */
  shift(seg, fn) { const g = GEO[seg]; for (let i = 0; i < g.P.length; i += 3) { const p = fn([g.P[i], g.P[i + 1], g.P[i + 2]]); g.P[i] = p[0]; g.P[i + 1] = p[1]; g.P[i + 2] = p[2]; } },
  /** Hand faces of one piece to another, by their middle. */
  move(from, to, pick) {
    const g = GEO[from];
    if (!g) return 0;
    const T2 = [];
    let n = 0;
    for (let t = 0; t < g.T.length; t += 3) {
      const ids = [g.T[t], g.T[t + 1], g.T[t + 2]];
      const c = [0, 1, 2].map((k) => (g.P[ids[0] * 3 + k] + g.P[ids[1] * 3 + k] + g.P[ids[2] * 3 + k]) / 3);
      if (!pick(c, g.G[ids[0]])) { T2.push(...ids); continue; }
      const h = geoOf(to);
      for (const v of ids) {
        h.P.push(g.P[v * 3], g.P[v * 3 + 1], g.P[v * 3 + 2]); h.N.push(g.N[v * 3], g.N[v * 3 + 1], g.N[v * 3 + 2]);
        h.U.push(g.U[v * 2], g.U[v * 2 + 1]); h.G.push(g.G[v]); h.K.push(g.K[v]); h.T.push(h.P.length / 3 - 1);
      }
      n++;
    }
    g.T = T2;
    return n;
  },
};
const plan = K.build(api);
// plan: { tilt, level: Set of parts written about their hinges, hinges: { name: level point },
//         ground: [segs whose lowest point stands on the deck], meta(F) -> META,
//         budget: { seg: triangles }, lod: { name: [segs] }, lodTris, format }

// DUMP=<file>: every piece as it stands (level frame), for a look at it.
if (process.env.DUMP) {
  const d = {};
  for (const [k, g] of Object.entries(GEO)) d[k] = { P: g.P.map((v) => Math.round(v * 1000) / 1000), T: g.T, G: g.G };
  d._hinges = plan.hinges;
  writeFileSync(process.env.DUMP, JSON.stringify(d));
  console.log('dumped', process.env.DUMP);
  if (process.env.DUMP_ONLY) process.exit(0);
}

// ---- level to her own frame ---------------------------------------------------
const TILT = plan.tilt || 0;
const CT = Math.cos(TILT), ST = Math.sin(TILT);
let GROUND = 0;
const Fr = (p) => [p[0], p[1] * CT + p[2] * ST, -p[1] * ST + p[2] * CT];
{
  let low = Infinity;
  for (const s of plan.ground || []) {
    const g = GEO[s];
    if (!g) continue;
    for (let i = 0; i < g.P.length; i += 3) low = Math.min(low, Fr([g.P[i], g.P[i + 1], g.P[i + 2]])[1]);
  }
  GROUND = Number.isFinite(low) ? low : 0;
}
const F = (p) => { const q = Fr(p); return [q[0], q[1] - GROUND, q[2]]; };
const FN = (n) => Fr(n);

// ---- thin each piece ---------------------------------------------------------
/**
 * Points that stand at one place with the same tag, picture and (near
 * enough) normal made one, so the simplifier sees her surfaces joined: a model
 * written as loose triangles otherwise cannot be thinned at all.
 */
function weld(g) {
  const at = new Map();
  const remap = new Int32Array(g.P.length / 3);
  const q = (v, k) => Math.round(v * k);
  for (let i = 0; i < remap.length; i++) {
    const key = `${q(g.P[i * 3], 2e4)},${q(g.P[i * 3 + 1], 2e4)},${q(g.P[i * 3 + 2], 2e4)},${g.G[i]},${g.K[i]},`
      + `${q(g.U[i * 2] || 0, 4096)},${q(g.U[i * 2 + 1] || 0, 4096)},${q(g.N[i * 3], 3)},${q(g.N[i * 3 + 1], 3)},${q(g.N[i * 3 + 2], 3)}`;
    const w = at.get(key);
    if (w === undefined) { at.set(key, i); remap[i] = i; } else remap[i] = w;
  }
  return { ...g, T: g.T.map((v) => remap[v]) };
}
function thin(g, target, err = 0.003, opts = ['LockBorder']) {
  const nt = g.T.length / 3;
  if (nt <= target) return g;
  g = weld(g);
  const pos = Float32Array.from(g.P);
  const attr = new Float32Array((g.P.length / 3) * 3);
  for (let i = 0; i < g.P.length / 3; i++) {
    attr[i * 3] = g.U[i * 2] || 0; attr[i * 3 + 1] = g.U[i * 2 + 1] || 0;
    attr[i * 3 + 2] = (g.N[i * 3 + 1] || 0) * 0.5;
  }
  const lock = new Uint8Array(g.P.length / 3);
  // The structure inside her and anything tagged as fitted is never thinned,
  // nor the points on the lines she breaks along (so her pieces still meet
  // when their other borders are let go: `plan.cutLock`).
  for (let i = 0; i < lock.length; i++) if (g.G[i] >= 20) lock[i] = 1;
  if (plan.cutLock) {
    for (const [axis, at] of K.cuts || []) {
      const a = 'xyz'.indexOf(axis);
      for (let i = 0; i < lock.length; i++) if (Math.abs(g.P[i * 3 + a] - at) < 2e-3) lock[i] = 1;
    }
  }
  const [idx] = MeshoptSimplifier.simplifyWithAttributes(Uint32Array.from(g.T), pos, 3, attr, 3,
    [0.6, 0.6, 0.25], lock, target * 3, err, opts);
  return { ...g, T: Array.from(idx) };
}
function compact(g) {
  const map = new Map();
  const o = { P: [], N: [], U: [], G: [], K: [], T: [] };
  for (const v of g.T) {
    let n = map.get(v);
    if (n === undefined) {
      n = o.P.length / 3;
      map.set(v, n);
      o.P.push(g.P[v * 3], g.P[v * 3 + 1], g.P[v * 3 + 2]);
      o.N.push(g.N[v * 3], g.N[v * 3 + 1], g.N[v * 3 + 2]);
      o.U.push(g.U[v * 2], g.U[v * 2 + 1]);
      o.G.push(g.G[v]); o.K.push(g.K[v]);
    }
    o.T.push(n);
  }
  return o;
}
const OUTP = {};
const levelOf = (name) => plan.level && plan.level.has(name);
const hingeOf = (name) => plan.hinges[name];
const writeOut = (name, g) => {
  // Into her own frame, or about its hinge for a part that moves.
  const o = { P: [], N: g.N.slice(), U: g.U, G: g.G, K: g.K, T: g.T };
  if (levelOf(name)) {
    const h = hingeOf(name);
    for (let i = 0; i < g.P.length; i += 3) o.P.push(g.P[i] - h[0], g.P[i + 1] - h[1], g.P[i + 2] - h[2]);
  } else {
    for (let i = 0; i < g.P.length; i += 3) {
      o.P.push(...F([g.P[i], g.P[i + 1], g.P[i + 2]]));
      const n = FN([g.N[i], g.N[i + 1], g.N[i + 2]]);
      o.N[i] = n[0]; o.N[i + 1] = n[1]; o.N[i + 2] = n[2];
    }
  }
  return o;
};
let total = 0;
for (const name of Object.keys(GEO)) {
  if (name.startsWith('_')) continue;
  const target = (plan.budget && plan.budget[name]) || 4000;
  // `prune`: tiny loose bits that would thin to nothing go (a model of
  // thousands of small pieces cannot otherwise get near its budget).
  const flags = [...(plan.cutLock ? [] : ['LockBorder']), ...(plan.prune ? ['Prune'] : [])];
  let g = compact(thin(GEO[name], target, (plan.errs && plan.errs[name]) || plan.err || 0.003, flags));
  // A piece over 65535 points is thinned harder: a looser error, and a model
  // of many open pieces (whose borders are otherwise held) let go at them.
  let tgt = target, e = 0.02;
  while (g.P.length / 3 >= 65536) {
    const before = g.P.length;
    tgt = Math.floor(tgt * 0.7); e *= 1.5;
    g = compact(thin(GEO[name], tgt, e, e > 0.04 ? [] : ['LockBorder']));
    if (g.P.length >= before && e > 1) throw new Error(`${name} cannot be thinned under 65536 points`);
  }
  OUTP[name] = writeOut(name, g);
  total += g.T.length / 3;
  console.log(`${name}: ${GEO[name].T.length / 3} -> ${g.T.length / 3} triangles, ${g.P.length / 3} points`);
}
// The coarse pieces, for far off: what each is made of, in her own frame.
for (const [name, segs] of Object.entries(plan.lod || {})) {
  const m = { P: [], N: [], U: [], G: [], K: [], T: [] };
  for (const s of segs) {
    const g = GEO[s];
    if (!g) continue;
    const base = m.P.length / 3;
    for (let i = 0; i < g.P.length; i += 3) {
      const p = [g.P[i], g.P[i + 1], g.P[i + 2]];
      m.P.push(...p); m.N.push(g.N[i], g.N[i + 1], g.N[i + 2]);
      m.U.push(g.U[(i / 3) * 2], g.U[(i / 3) * 2 + 1]); m.G.push(g.G[i / 3]); m.K.push(g.K[i / 3]);
    }
    for (let t = 0; t < g.T.length; t += 3) {
      if (g.G[g.T[t]] >= 20) continue;
      m.T.push(base + g.T[t], base + g.T[t + 1], base + g.T[t + 2]);
    }
  }
  m.T = weld(m).T;
  const nt = m.T.length / 3;
  const pos = Float32Array.from(m.P);
  const attr = new Float32Array((m.P.length / 3) * 2);
  for (let i = 0; i < m.P.length / 3; i++) { attr[i * 2] = m.U[i * 2] || 0; attr[i * 2 + 1] = m.U[i * 2 + 1] || 0; }
  const [idx] = MeshoptSimplifier.simplifyWithAttributes(Uint32Array.from(m.T), pos, 3, attr, 2, [0.4, 0.4], null,
    Math.min(nt, plan.lodTris || 5000) * 3, plan.lodErr || 0.03, plan.prune ? ['Prune'] : []);
  const g = compact({ ...m, T: Array.from(idx) });
  const o = { P: [], N: [], U: g.U, G: g.G, K: g.K, T: g.T };
  for (let i = 0; i < g.P.length; i += 3) { o.P.push(...F([g.P[i], g.P[i + 1], g.P[i + 2]])); o.N.push(...FN([g.N[i], g.N[i + 1], g.N[i + 2]])); }
  OUTP[name] = o;
  console.log(`${name}: ${nt} -> ${g.T.length / 3} triangles`);
}
if (K.face || K.decals) console.log('turned', TURNED, 'faces');
console.log('total', total, 'triangles');

// ---- write -------------------------------------------------------------------
const META = plan.meta({ F, FN, tilt: TILT, ground: GROUND, boxOf, hinge: (n) => r3(F(hingeOf(n))), r3 });
const NAME = K.out.toUpperCase();
const textured = !!ATLAS;
const enc = {};
for (const [name, o] of Object.entries(OUTP)) {
  if (plan.format === 'naval') {
    // navalAirModel.js: compact pieces in centimetres; a textured piece carries
    // the x1 form instead.
    enc[name] = packTextured({ ...o, U: textured ? o.U : null, K: textured ? o.K : null });
  } else {
    enc[name] = packTextured({ ...o, U: textured ? o.U : null, K: textured ? o.K : null });
  }
}
const lines = [
  `// Generated by build/plane-remodel.mjs (${KIND}) from assets/models/${K.src}.`,
  `// ${K.credit}`,
  `// Do not hand-edit -- regenerate instead.`,
  `export const ${NAME}_PIECES = ${JSON.stringify(enc, null, 0).replace(/","/g, '",\n  "')};`,
  `export const ${NAME}_META = ${JSON.stringify(META)};`,
];
if (ATLAS) {
  lines.push(`export const ${NAME}_ATLAS = ${JSON.stringify({ tiles: ATLAS.tiles, flat: ATLAS.flat, colours: plan.colours || {} })};`);
  lines.push(`export const ${NAME}_TEXTURE = ${JSON.stringify(ATLAS.uri)};`);
}
writeFileSync(OUT, lines.join('\n') + '\n');
console.log('wrote', OUT, (lines.join('\n').length / 1024 / 1024).toFixed(2), 'MB');
console.log('meta', JSON.stringify(META));
