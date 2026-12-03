// donotredo: the Yamato, the Shikishima and the Satsuma are finished and
// checked (no holes, no misshapes, nothing extra). Leave their models and
// this file as they are when the ships are redone before release.
//
// The Satsuma's main battery: the owner's model of the 51 cm twin turret
// (assets/models/Shikishima510mmGun-balanced-compressed.glb), every face of
// it, in the frame krissShip.js trains a turret in: its gunhouse about its
// pivot, and its two barrels about their trunnion.
//
//   node build/prepare-shikishima-gun.mjs
//
// The model is one welded surface of 932,136 faces with its own normals and
// nothing else -- no picture, no texture coordinates -- its barrels along -x.
// Turned bow-ways (+z) and stood on its pivot:
//
//   * its pivot is the middle of the gunhouse's foot, where the barbette is;
//   * its size: a 51 cm/45 is 23 m long, of which a 46 cm/45 of the Yamato's
//     shows 12.4 m outboard of her gunhouse face -- the same share of a 51 cm
//     is 13.8 m, which is 18.4 m to the model's unit. And the gunhouse that
//     gives (17.1 m across her rangefinder, 20.7 m long, 5.2 m high) is the
//     Yamato's own (15.8 x 18.4 x 4.9 m) grown with the Satsuma. Taken as
//     18.2 m to the unit, between the two;
//   * what goes up with its guns: each barrel, the housing it runs out of
//     (which stands out of an oval port in the gunhouse's sloped face, and
//     sits down on the chin ahead of it), and the railed platforms on them.
//     Being one welded surface, it is cut there, a hand over the face and
//     over the chin's lip: the faces across the cut cut along it, so both
//     sides keep an edge with no gap in it;
//   * what that opens when its guns are raised is closed in steel, as a
//     real turret's port is: the cut, a ring round each housing, closed on
//     both sides -- the port beneath, and the housing's foot;
//   * it is painted at its own corners (gun-finish.mjs);
//   * far off, it is drawn by a coarser cut of the same corners, its faces
//     simplified to within LOD_ERR of it; close to, as it is.
//
// Written meshopt-compressed (as the model came), to
// client/js/render/shikishimaGun.data.js, committed; packedModel.js draws it.
import { readFileSync, writeFileSync } from 'node:fs';
import { createRequire } from 'node:module';
import path from 'node:path';
import { flatten } from './glb-flatten.mjs';
import { ROOT } from './kriss-hull.mjs';
import { paintVertices } from './gun-finish.mjs';
import * as THREE from '../vendor/three.module.js';

const require = createRequire(import.meta.url);
const SRC = 'assets/models/Shikishima510mmGun-balanced-compressed.glb';
const OUT = 'client/js/render/shikishimaGun.data.js';
/** Metres to the model's unit (see above). */
const UNIT = 18.2;
/** How far under her seat -- the top of her barbette -- her gunhouse's foot is let down, metres: into it, so no light shows under her. */
const SINK = 0.3;
/** Her trunnions behind the plating of her gunhouse's face, metres: as the Yamato's are cut (kriss-hull.mjs `inside`). */
const INSIDE = 0.4;
/** Her paint, sRGB: the Yamato's 46 cm turrets as her model paints them, as they are seen beside hers. */
const PAINT = [84, 88, 99];
/** How far the coarser cut she is drawn by far off may stand off her, metres. */
const LOD_ERR = 0.005;
/** How far off she is drawn by it, metres. */
const LOD_FAR = 150;

const { MeshoptSimplifier: MS, MeshoptEncoder: ME } = require('meshoptimizer');
await MS.ready; await ME.ready;
const model = await flatten(readFileSync(path.join(ROOT, SRC)), 3);
const nv = model.P.length / 3, nt = model.T.length / 3;
const T = Uint32Array.from(model.T);
const P = new Float64Array(nv * 3), NS = new Float64Array(nv * 3);

// ---- turned bow-ways, in metres, about her pivot ------------------------------------
// About her height, a quarter turn: the model's -x (her muzzles) to +z.
for (let v = 0; v < nv; v++) {
  P[v * 3] = model.P[v * 3 + 2] * UNIT; P[v * 3 + 1] = model.P[v * 3 + 1] * UNIT; P[v * 3 + 2] = -model.P[v * 3] * UNIT;
  NS[v * 3] = model.NS[v * 3 + 2]; NS[v * 3 + 1] = model.NS[v * 3 + 1]; NS[v * 3 + 2] = -model.NS[v * 3];
}
let foot = Infinity;
for (let v = 0; v < nv; v++) foot = Math.min(foot, P[v * 3 + 1]);
let fx0 = Infinity, fx1 = -Infinity, fz0 = Infinity, fz1 = -Infinity;
for (let v = 0; v < nv; v++) {
  if (P[v * 3 + 1] > foot + 0.36) continue;
  fx0 = Math.min(fx0, P[v * 3]); fx1 = Math.max(fx1, P[v * 3]);
  fz0 = Math.min(fz0, P[v * 3 + 2]); fz1 = Math.max(fz1, P[v * 3 + 2]);
}
const pivot = [(fx0 + fx1) / 2, foot + SINK, (fz0 + fz1) / 2];
for (let v = 0; v < nv; v++) for (let c = 0; c < 3; c++) P[v * 3 + c] -= pivot[c];
const P32 = Float32Array.from(P);

// ---- her coarser cut ------------------------------------------------------------------
// Far off, and to measure her and cast her shadows with.
const [LOD] = MS.simplify(T, P32, 3, 0, LOD_ERR, ['ErrorAbsolute']);
console.log(`${nt} faces; ${LOD.length / 3} within ${LOD_ERR * 1000} mm of them`);

// Where her faces (of the coarser cut) cross the plane at z: [[x, y], ...].
const cross = (z0, list = LOD) => {
  const out = [];
  for (let t = 0; t < list.length; t += 3) for (let k = 0; k < 3; k++) {
    const a = list[t + k] * 3, b = list[t + (k + 1) % 3] * 3;
    const za = P[a + 2], zb = P[b + 2];
    if ((za - z0) * (zb - z0) > 0 || za === zb) continue;
    const u = (z0 - za) / (zb - za);
    out.push([P[a] + (P[b] - P[a]) * u, P[a + 1] + (P[b + 1] - P[a + 1]) * u]);
  }
  return out;
};

// ---- her bores ------------------------------------------------------------------------
// Each barrel's axis: through the middle of it near its muzzle and the
// middle of it a few metres back, clear of anything else of hers.
let TIP = -Infinity;
for (let v = 0; v < nv; v++) TIP = Math.max(TIP, P[v * 3 + 2]);
const middle = (pts) => {
  let x0 = Infinity, x1 = -Infinity, y0 = Infinity, y1 = -Infinity;
  for (const [x, y] of pts) { x0 = Math.min(x0, x); x1 = Math.max(x1, x); y0 = Math.min(y0, y); y1 = Math.max(y1, y); }
  return [(x0 + x1) / 2, (y0 + y1) / 2, (x1 - x0) / 2];
};
const bores = [-1, 1].map((side) => {
  const za = TIP - 0.3, zb = TIP - 9;
  const a = middle(cross(za).filter(([x]) => Math.sign(x) === side));
  const b = middle(cross(zb).filter(([x]) => Math.sign(x) === side && Math.abs(x - a[0]) < 1.2));
  const bx = (a[0] - b[0]) / (za - zb), by = (a[1] - b[1]) / (za - zb);
  return { ax: a[0] - bx * za, bx, ay: a[1] - by * za, by, muzzle: a[2] };
});
const axisAt = (b, z) => [b.ax + b.bx * z, b.ay + b.by * z];
const PITCH = Math.atan((bores[0].by + bores[1].by) / 2);

// ---- the housings her barrels run out of ------------------------------------------------
// Each barrel runs out of a housing, a box two metres across that stands out
// of her sloped face, its top flush with her roof where it leaves it, and
// open beneath: under it, her face is cut away into the gunhouse. Across
// each, a little aft of its front: its walls and its top.
const ZH = 8;
const houses = bores.map((b) => {
  const [cx] = axisAt(b, ZH);
  const pts = cross(ZH).filter(([x, y]) => Math.abs(x - cx) < 1.6 && y > 1.4);
  let x0 = Infinity, x1 = -Infinity, top = -Infinity;
  for (const [x, y] of pts) { x0 = Math.min(x0, x); x1 = Math.max(x1, x); top = Math.max(top, y); }
  const hc = (x0 + x1) / 2, hw = (x1 - x0) / 2;
  // Her face beside it, every 5 cm along her: the height of its surface.
  const face = new Map();
  for (let z = 4; z < 10; z += 0.05) {
    const k = Math.round(z * 20);
    let y = -Infinity;
    for (const [x, py] of cross(k / 20)) { const d = Math.abs(x - hc); if (d > hw + 0.2 && d < hw + 0.4) y = Math.max(y, py); }
    face.set(k, y);
  }
  // Where her face drops sheer to her foot: the end of it.
  let end = 6;
  while (face.get(Math.round(end * 20) + 1) > 0) end += 0.05;
  // Where it leaves her roof: where her face is first under its top.
  let aft = 4;
  while (face.get(Math.round(aft * 20)) > top - 0.02) aft += 0.05;
  return { hc, hw, top, aft, end, face: (z) => face.get(Math.max(80, Math.min(199, Math.round(z * 20)))) };
});
console.log('bores', bores.map((b) => [b.ax, b.bx, b.ay, b.by, b.muzzle].map((v) => v.toFixed(3)).join(' ')).join(' | '), 'tip', TIP.toFixed(2));
console.log('housings', houses.map((h) => ['hc', 'hw', 'top', 'aft', 'end'].map((k) => `${k} ${h[k].toFixed(2)}`).join(', ')).join(' | '));
console.log('face', houses.map((h) => [6, 6.5, 7, 7.5, 8, 8.5].map((z) => h.face(z).toFixed(2)).join(' ')).join(' | '));
if (process.env.MEASURE) process.exit(0);

// ---- what goes up with her guns ----------------------------------------------------------
// Her trunnions: on each bore's axis, INSIDE behind where it passes through
// her face. Her barrels are level in the model.
const TZ = Math.min(...houses.map((h, i) => {
  let z = h.aft; const y = axisAt(bores[i], z)[1];
  while (h.face(z) > y) z += 0.05;
  return z;
})) - INSIDE;
const TY = (axisAt(bores[0], TZ)[1] + axisAt(bores[1], TZ)[1]) / 2;
// Her face beside each housing, a plane: y = a + b z.
for (const h of houses) {
  let n = 0, sz = 0, sy = 0, szz = 0, szy = 0;
  for (let z = h.aft + 0.2; z < 8.3; z += 0.05) { const y = h.face(z); n++; sz += z; sy += y; szz += z * z; szy += z * y; }
  h.b = (n * szy - sz * sy) / (n * szz - sz * sz); h.a = (sy - h.b * sz) / n;
}
/** Each housing is cut off her a hand over her face, and on her chin over its lip. */
const BAND = 0.08, OVER = 0.05, CHIN = 0.7;
const over = (h, x, y, z) => y - Math.max(h.a + h.b * z + OVER, CHIN);
const inBand = (h, x, z) => Math.abs(x - h.hc) < h.hw + BAND && z > h.aft - 0.02;
// Everything else of theirs (her barrels and the platforms on them) by where its middle is.
const elseUp = (h, x, y, z) => (z > h.end + 0.2 ? y > CHIN : z > 8.4 && y > CHIN + 0.3 && Math.abs(x - h.hc) < 2.2);

// ---- the cut -------------------------------------------------------------------------------
// Faces across it are cut along it: a new corner where each of their edges
// crosses it, shared by the faces either side of that edge, so neither side
// is left with a gap in it.
const PP = Array.from(P), NN = Array.from(NS);
const edgeAt = new Map();
const corner = (a, b, fa, fb) => {
  const key = a < b ? `${a},${b}` : `${b},${a}`;
  let v = edgeAt.get(key);
  if (v === undefined) {
    const u = fa / (fa - fb);
    v = PP.length / 3;
    for (let c = 0; c < 3; c++) PP.push(PP[a * 3 + c] + (PP[b * 3 + c] - PP[a * 3 + c]) * u);
    const n = [0, 1, 2].map((c) => NN[a * 3 + c] + (NN[b * 3 + c] - NN[a * 3 + c]) * u), l = Math.hypot(...n) || 1;
    NN.push(n[0] / l, n[1] / l, n[2] / l);
    edgeAt.set(key, v);
  }
  return v;
};
const faces = [[], []]; // [stays, goes up]
const seams = [[], []]; // per housing, the edges of the cut: [from, to, ...] round each piece that goes up
for (let t = 0; t < nt; t++) {
  const v = [T[t * 3], T[t * 3 + 1], T[t * 3 + 2]];
  let x = 0, y = 0, z = 0;
  for (const w of v) { x += P[w * 3] / 3; y += P[w * 3 + 1] / 3; z += P[w * 3 + 2] / 3; }
  const side = x < 0 ? 0 : 1, h = houses[side];
  if (!inBand(h, x, z)) { faces[elseUp(h, x, y, z) ? 1 : 0].push(...v); continue; }
  const f = v.map((w) => { const g = over(h, P[w * 3], P[w * 3 + 1], P[w * 3 + 2]); return Math.abs(g) < 1e-5 ? 1e-5 : g; });
  const up = f.map((g) => g > 0);
  if (up[0] === up[1] && up[1] === up[2]) { faces[up[0] ? 1 : 0].push(...v); continue; }
  // The odd one out, and the two either side of it in order round the face.
  const k = up[0] === up[1] ? 2 : up[1] === up[2] ? 0 : 1;
  const a = v[k], b = v[(k + 1) % 3], c = v[(k + 2) % 3];
  const ab = corner(a, b, f[k], f[(k + 1) % 3]), ca = corner(c, a, f[(k + 2) % 3], f[k]);
  faces[up[k] ? 1 : 0].push(a, ab, ca);
  faces[up[k] ? 0 : 1].push(ab, b, c, ab, c, ca);
  // Round the piece that goes up, the cut runs ab -> ca if the odd one goes up, else ca -> ab.
  if (up[k]) seams[side].push(ca, ab); else seams[side].push(ab, ca);
}
console.log(`trunnion y ${TY.toFixed(3)} z ${TZ.toFixed(3)}; ${faces[1].length / 3} faces go up with her guns, ${faces[0].length / 3} stay; ${edgeAt.size} corners on the cut`);

// ---- the cut closed -----------------------------------------------------------------------
// Round each housing, the cut is a ring; it is closed both sides in steel,
// as a gunport's shield closes it -- the housing's open foot, and her port
// beneath it -- each a fan from its middle.
const caps = [[], []];
const rings = [];
for (const segs of seams) {
  const next = new Map();
  for (let i = 0; i < segs.length; i += 2) next.set(segs[i], segs[i + 1]);
  const seen = new Set();
  for (const start of next.keys()) {
    if (seen.has(start)) continue;
    const ring = [];
    let v = start;
    while (v !== undefined && !seen.has(v)) { seen.add(v); ring.push(v); v = next.get(v); }
    if (v !== start) { console.log(`  an open cut of ${ring.length}`); continue; }
    rings.push(ring);
  }
}
console.log(`the cut: ${rings.length} rings of ${rings.map((r) => r.length).join(', ')} corners`);
for (const r of rings) {
  const lo = [Infinity, Infinity, Infinity], hi = [-Infinity, -Infinity, -Infinity];
  for (const v of r) for (let c = 0; c < 3; c++) { lo[c] = Math.min(lo[c], PP[v * 3 + c]); hi[c] = Math.max(hi[c], PP[v * 3 + c]); }
  console.log('  ring', r.length, lo.map((x) => x.toFixed(2)).join(','), '..', hi.map((x) => x.toFixed(2)).join(','));
}
if (process.env.RINGS) { writeFileSync(process.env.RINGS, JSON.stringify(rings.map((r) => r.map((v) => [PP[v * 3], PP[v * 3 + 1], PP[v * 3 + 2]])))); process.exit(0); }
const nModel = PP.length / 3;
const capFaces = [[], []];
for (const ring of rings) {
  // Which way round it runs (Newell), and so which way each of its closings faces.
  const n = [0, 0, 0];
  for (let i = 0; i < ring.length; i++) {
    const a = ring[i] * 3, b = ring[(i + 1) % ring.length] * 3;
    n[0] += (PP[a + 1] - PP[b + 1]) * (PP[a + 2] + PP[b + 2]);
    n[1] += (PP[a + 2] - PP[b + 2]) * (PP[a] + PP[b]);
    n[2] += (PP[a] - PP[b]) * (PP[a + 1] + PP[b + 1]);
  }
  const l = Math.hypot(...n); for (let c = 0; c < 3; c++) n[c] /= l;
  const outline = ring.map((v) => new THREE.Vector2(PP[v * 3], PP[v * 3 + 2]));
  const raw = THREE.ShapeUtils.triangulateShape(outline, []);
  // Each wound as the ring runs.
  const tris = raw.map(([a, b, c]) => {
    const n1 = (() => { const A = a * 1, B = b * 1, C = c * 1; const e1 = [0, 1, 2].map((k) => PP[ring[B] * 3 + k] - PP[ring[A] * 3 + k]), e2 = [0, 1, 2].map((k) => PP[ring[C] * 3 + k] - PP[ring[A] * 3 + k]); return e1[2] * e2[0] - e1[0] * e2[2]; })();
    return Math.sign(n1) === Math.sign(n[1]) ? [a, b, c] : [a, c, b];
  });
  for (const goes of [0, 1]) {
    // What stays faces up out of her port; the foot of what goes up, down out of it.
    const want = goes ? -1 : 1, flip = Math.sign(n[1]) !== want;
    const base = PP.length / 3;
    for (const v of ring) { PP.push(PP[v * 3], PP[v * 3 + 1], PP[v * 3 + 2]); NN.push(n[0] * want * Math.sign(n[1]), n[1] * want * Math.sign(n[1]), n[2] * want * Math.sign(n[1])); }
    // Laid out as seen from above, where it is a plain outline.
    for (const [a, b, c] of tris) capFaces[goes].push(...(flip ? [base + c, base + b, base + a] : [base + a, base + b, base + c]));
  }
}
const nAll = PP.length / 3;

// ---- her paint ----------------------------------------------------------------------------
// At her corners, as she stands at rest; the closings of her ports dark, as
// the inside of a gunhouse is.
const PA = Float64Array.from(PP), NA = Float64Array.from(NN);
const modelT = Uint32Array.from([...faces[0], ...faces[1]]);
console.time('paint');
const { colour, ao } = paintVertices({ P: PA.subarray(0, nModel * 3), NS: NA.subarray(0, nModel * 3), T: modelT }, { P: P32, T: LOD }, { paint: PAINT, foot: -SINK });
console.timeEnd('paint');
// Each corner's paint softened into its neighbours', twice: so the shadows
// of a dozen rays a corner do not speckle, as a bake's would not.
let soft = Float32Array.from(colour);
for (let pass = 0; pass < 2; pass++) {
  const sum = new Float32Array(soft.length), cnt = new Float32Array(nModel);
  for (let t = 0; t < modelT.length; t += 3) for (let k = 0; k < 3; k++) {
    const a = modelT[t + k], b = modelT[t + (k + 1) % 3];
    for (let c = 0; c < 3; c++) { sum[a * 4 + c] += soft[b * 4 + c]; sum[b * 4 + c] += soft[a * 4 + c]; }
    cnt[a]++; cnt[b]++;
  }
  for (let v = 0; v < nModel; v++) if (cnt[v]) for (let c = 0; c < 3; c++) sum[v * 4 + c] = (soft[v * 4 + c] + sum[v * 4 + c] / cnt[v]) / 2;
  else for (let c = 0; c < 3; c++) sum[v * 4 + c] = soft[v * 4 + c];
  soft = sum;
}
const COL = new Uint8Array(nAll * 4);
for (let i = 0; i < nModel * 4; i++) COL[i] = (i & 3) === 3 ? 255 : Math.round(soft[i]);
for (let v = nModel; v < nAll; v++) { for (let c = 0; c < 3; c++) COL[v * 4 + c] = Math.round(PAINT[c] * 0.42); COL[v * 4 + 3] = 255; }
console.log(`painted: open sky ${(ao * 100).toFixed(0)}% on the whole`);

// ---- each piece of her, packed ---------------------------------------------------------------
const b64 = (u8) => Buffer.from(u8.buffer, u8.byteOffset, u8.byteLength).toString('base64');
function pack(list, at) {
  // Her corners this piece uses, in its own frame.
  const map = new Int32Array(nAll).fill(-1), keep = [];
  const idx = new Uint32Array(list.length);
  list.forEach((v, i) => { if (map[v] < 0) { map[v] = keep.length; keep.push(v); } idx[i] = map[v]; });
  const nv = keep.length, pos = new Float32Array(nv * 3);
  keep.forEach((v, i) => { for (let c = 0; c < 3; c++) pos[i * 3 + c] = PP[v * 3 + c] - at[c]; });
  // Far off: a coarser cut, its edges (the cut, where it is cut) where they are.
  const [far] = MS.simplify(idx.subarray(0, idx.length), pos, 3, 0, LOD_ERR, ['ErrorAbsolute', 'LockBorder']);
  // In the order a graphics card draws fastest, and packs smallest.
  const near = Uint32Array.from(idx);
  const [remap] = ME.reorderMesh(near, true, false);
  for (let i = 0; i < near.length; i++) near[i] = remap[idx[i]];
  const lod = Uint32Array.from(far, (v) => remap[v]);
  const lo = [Infinity, Infinity, Infinity], hi = [-Infinity, -Infinity, -Infinity];
  for (let i = 0; i < nv * 3; i++) { lo[i % 3] = Math.min(lo[i % 3], pos[i]); hi[i % 3] = Math.max(hi[i % 3], pos[i]); }
  // Each corner: where it is (to 1/65535 of the piece), its normal
  // (octahedral, as glTF packs one) and its paint, each packed apart.
  const qp = new Uint16Array(nv * 4), nf = new Float32Array(nv * 4), col = new Uint8Array(nv * 4);
  for (let i = 0; i < nv; i++) {
    const v = keep[i], o = remap[i];
    for (let c = 0; c < 3; c++) {
      qp[o * 4 + c] = Math.round(((pos[i * 3 + c] - lo[c]) / (hi[c] - lo[c] || 1)) * 65535);
      nf[o * 4 + c] = NN[v * 3 + c];
      col[o * 4 + c] = COL[v * 4 + c];
    }
    col[o * 4 + 3] = 255;
  }
  const enc = (u8, size) => b64(ME.encodeVertexBuffer(u8, nv, size));
  return {
    nv, ni: near.length, nl: lod.length, lo: lo.map((x) => +x.toFixed(5)), hi: hi.map((x) => +x.toFixed(5)),
    p: enc(new Uint8Array(qp.buffer), 8), n: enc(ME.encodeFilterOct(nf, nv, 4, 8), 4), c: enc(col, 4),
    i: b64(ME.encodeIndexBuffer(near, near.length, 4)), l: b64(ME.encodeIndexBuffer(lod, lod.length, 4)),
  };
}
const trunnion = [0, +TY.toFixed(4), +TZ.toFixed(4)];
const PACKS = [
  { g: 0, ...pack([...faces[0], ...capFaces[0]], [0, 0, 0]) },
  { g: 1, ...pack([...faces[1], ...capFaces[1]], trunnion) },
];
for (const p of PACKS) console.log(`piece ${p.g}: ${p.nv} corners, ${p.ni / 3} faces near, ${p.nl / 3} far; ${['p', 'n', 'c', 'i', 'l'].map((k) => `${k} ${(p[k].length / 1e6).toFixed(2)}`).join(', ')} MB`);

const muzzles = bores.map((b) => { const [x, y] = axisAt(b, TIP); return [+x.toFixed(3), +(y - TY).toFixed(3), +(TIP - TZ).toFixed(3)]; });
let reach = 0;
for (const [x, y, z] of muzzles) reach = Math.max(reach, Math.hypot(x, z + TZ));
const GUN = { trunnion, pitch: 0, muzzles, reach: +reach.toFixed(2), unit: UNIT, lodFar: LOD_FAR };
const GROUPS = [{ key: 'main', kind: 'house' }, { key: 'main/guns', kind: 'guns', trunnion, pitch: 0 }];
writeFileSync(path.join(ROOT, OUT), `// Generated by build/prepare-shikishima-gun.mjs from the owner's model,
// the owner's 51 cm twin turret, ${SRC}.
// Do not hand-edit -- regenerate from the source assets instead.
// Every face of it as it came, painted at its corners: its gunhouse about its
// pivot, its barrels and their housings about their trunnion; each as near and
// far off (see packedModel.js).
export const GUN = ${JSON.stringify(GUN)};
export const GROUPS = ${JSON.stringify(GROUPS)};
export const PACKS = [
${PACKS.map((p) => JSON.stringify(p)).join(',\n')},
];
`);
console.log(`wrote ${OUT}: ${(Buffer.byteLength(readFileSync(path.join(ROOT, OUT))) / 1e6).toFixed(2)} MB; trunnion ${trunnion}, muzzles ${JSON.stringify(muzzles)}, reach ${GUN.reach}`);
