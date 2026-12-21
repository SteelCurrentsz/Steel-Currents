// The owner's Second World War heavies, from the glbs they came as to the
// pieces the game flies: the Lancaster, the Fortress, the Heinkel, the
// Junkers and the Betty.
//
//   node build/heavy-source.mjs [lancaster|fortress|heinkel|junkers ...]
//     ->  client/js/render/heavyModel.data.js
//
// All four go in the one data file. The published build is held to so many
// files by its host, and it was at the limit before these four came.
// Building some of them keeps what the file already has of the others.
//
// Wants the decimator and the image decoder (see build/sculpt-source.mjs):
//
//   npm i --no-save meshoptimizer@0.22 sharp
//
// Reads, as the owner uploaded them to assets/models (each credited on the
// game's Credits screen):
//   "Avro Lancaster B.I — R5868 S for Sugar" by mgg8, CC0 1.0
//     (https://sketchfab.com/3d-models/avro-lancaster-bi-r5868-s-for-sugar-9fc474d5aee94b55854c9d3059775aea)
//   "B-17" by Bomber3749, CC BY 4.0 (https://skfb.ly/pvX9u)
//   "He 111 H-16 (War Thunder)" by KojfDiscord, CC BY 4.0 (https://skfb.ly/pBBs7)
//   "Ju 88 A-4 (War Thunder)" by KojfDiscord, CC BY 4.0 (https://skfb.ly/puRR6)
//   and the owner's own model of the G4M1 Betty, made with Meshy (no credit due)
//   "Helijah's Me 262" by Secret Weapons - Arma 3 Mod, CC BY 4.0 (https://skfb.ly/oRvTA)
//   "Me 262 A-1/U4 Pulkzerstörer (War Thunder)" by KojfDiscord, CC BY 4.0
//     (https://sketchfab.com/3d-models/me-262-a-1u4-pulkzerstorer-war-thunder-ec3ca92bc14841d3ba90ba1c99deaf96)
//
// The same road build/b29-source.mjs takes the Superfortress down, written
// once for four aeroplanes: each is turned into the game's frame (nose +z, up
// +y, metres, the origin at her middle), anything she would not have out in
// flight is left behind -- her wheels, her crew's instruments, a cockpit's
// worth of detail no one will ever see from a destroyer's bridge -- and what
// is left is sorted by where it is into
//
//   body   her airframe, painted: every texture sampled at every point
//   glass  her canopy, her nose and her turrets' glazing
//   prop   one airscrew about its own hub (all of hers are the one shape)
//   doorL, doorR   her bomb bay doors, cut out of her belly along straight
//          lines, each about the hinge it swings on
//   bay    the inside of the bay, seen when the doors open
//   guns   each gun position's barrels, about the middle of its mounting, so
//          the client can train them
//
// What each aeroplane needs said about her -- which way round she came, where
// her engines and her guns and her bay are -- is in KINDS below, measured off
// the models themselves.
import { existsSync, readFileSync, writeFileSync } from 'node:fs';
import { createRequire } from 'node:module';
import path from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';
import { packPieceCompact } from './sculpt.mjs';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const require = createRequire(process.env.SCULPT_TOOLS ? path.join(process.env.SCULPT_TOOLS, 'index.js') : import.meta.url);
const sharp = require('sharp');
const { MeshoptDecoder, MeshoptSimplifier } = require('meshoptimizer');
await MeshoptDecoder.ready;
await MeshoptSimplifier.ready;
MeshoptSimplifier.useExperimentalFeatures = true;

const mul = (a, b) => {
  const o = new Float64Array(16);
  for (let c = 0; c < 4; c++) for (let r = 0; r < 4; r++) {
    let s = 0;
    for (let k = 0; k < 4; k++) s += a[k * 4 + r] * b[c * 4 + k];
    o[c * 4 + r] = s;
  }
  return o;
};
function compose(n) {
  if (n.matrix) return Float64Array.from(n.matrix);
  const [tx, ty, tz] = n.translation || [0, 0, 0];
  const [x, y, z, w] = n.rotation || [0, 0, 0, 1];
  const [sx, sy, sz] = n.scale || [1, 1, 1];
  return Float64Array.from([
    (1 - 2 * (y * y + z * z)) * sx, (2 * (x * y + z * w)) * sx, (2 * (x * z - y * w)) * sx, 0,
    (2 * (x * y - z * w)) * sy, (1 - 2 * (x * x + z * z)) * sy, (2 * (y * z + x * w)) * sy, 0,
    (2 * (x * z + y * w)) * sz, (2 * (y * z - x * w)) * sz, (1 - 2 * (x * x + y * y)) * sz, 0,
    tx, ty, tz, 1,
  ]);
}

/** Every triangle of the model where it is: points, normals, uvs, and a material a face. */
function flatten(buf) {
  const jl = buf.readUInt32LE(12);
  const j = JSON.parse(buf.subarray(20, 20 + jl).toString());
  const bin = buf.subarray(20 + jl + 8);
  const views = j.bufferViews.map((v) => {
    const e = v.extensions && v.extensions.EXT_meshopt_compression;
    if (!e) return bin.subarray(v.byteOffset || 0, (v.byteOffset || 0) + v.byteLength);
    const out = new Uint8Array(e.count * e.byteStride);
    MeshoptDecoder.decodeGltfBuffer(out, e.count, e.byteStride,
      bin.subarray(e.byteOffset || 0, (e.byteOffset || 0) + e.byteLength), e.mode, e.filter);
    return Buffer.from(out.buffer);
  });
  const KIND = {
    5120: ['getInt8', 1, 127], 5121: ['getUint8', 1, 255], 5122: ['getInt16', 2, 32767],
    5123: ['getUint16', 2, 65535], 5125: ['getUint32', 4, 1], 5126: ['getFloat32', 4, 1],
  };
  const acc = (i) => {
    const a = j.accessors[i];
    const v = j.bufferViews[a.bufferView];
    const n = { SCALAR: 1, VEC2: 2, VEC3: 3, VEC4: 4 }[a.type];
    const [get, size, max] = KIND[a.componentType];
    const b = views[a.bufferView];
    const e = v.extensions && v.extensions.EXT_meshopt_compression;
    const stride = v.byteStride || (e && e.byteStride) || n * size;
    const dv = new DataView(b.buffer, b.byteOffset + (a.byteOffset || 0));
    const out = new Float64Array(a.count * n);
    for (let k = 0; k < a.count; k++) {
      for (let c = 0; c < n; c++) {
        const x = dv[get](k * stride + c * size, true);
        out[k * n + c] = a.normalized ? Math.max(-1, x / max) : x;
      }
    }
    return { out, n };
  };
  // NM: the name of the node each face came from, for a model whose parts
  // are told apart by what its maker called them (the AC-130's guns).
  const P = [], N = [], UV = [], T = [], M = [], NM = [];
  const walk = (ni, parent) => {
    const n = j.nodes[ni];
    const w = mul(parent, compose(n));
    if (n.mesh !== undefined) {
      const det = w[0] * (w[5] * w[10] - w[6] * w[9]) - w[4] * (w[1] * w[10] - w[2] * w[9])
        + w[8] * (w[1] * w[6] - w[2] * w[5]);
      for (const prim of j.meshes[n.mesh].primitives) {
        if (prim.mode !== undefined && prim.mode !== 4) continue;
        const pos = acc(prim.attributes.POSITION);
        const nor = prim.attributes.NORMAL !== undefined ? acc(prim.attributes.NORMAL) : null;
        const uv = prim.attributes.TEXCOORD_0 !== undefined ? acc(prim.attributes.TEXCOORD_0) : null;
        const base = P.length / 3;
        const nv = pos.out.length / pos.n;
        for (let k = 0; k < nv; k++) {
          const x = pos.out[k * pos.n], y = pos.out[k * pos.n + 1], z = pos.out[k * pos.n + 2];
          P.push(w[0] * x + w[4] * y + w[8] * z + w[12], w[1] * x + w[5] * y + w[9] * z + w[13],
            w[2] * x + w[6] * y + w[10] * z + w[14]);
          if (nor) {
            // Her scales are uniform, so the normal goes through the same
            // rotation and is put back to unit length.
            const a = nor.out[k * nor.n], b = nor.out[k * nor.n + 1], c = nor.out[k * nor.n + 2];
            const nx = w[0] * a + w[4] * b + w[8] * c, ny = w[1] * a + w[5] * b + w[9] * c, nz = w[2] * a + w[6] * b + w[10] * c;
            const l = Math.hypot(nx, ny, nz) || 1;
            N.push(nx / l, ny / l, nz / l);
          } else N.push(0, 1, 0);
          if (uv) UV.push(uv.out[k * 2], uv.out[k * 2 + 1]); else UV.push(0, 0);
        }
        const idx = prim.indices !== undefined ? acc(prim.indices).out : Float64Array.from({ length: nv }, (_, i) => i);
        for (let t = 0; t < idx.length; t += 3) {
          if (det < 0) T.push(base + idx[t], base + idx[t + 2], base + idx[t + 1]);
          else T.push(base + idx[t], base + idx[t + 1], base + idx[t + 2]);
          M.push(prim.material ?? -1);
          NM.push(n.name || '');
        }
      }
    }
    for (const c of n.children || []) walk(c, w);
  };
  const I = Float64Array.from([1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1]);
  for (const r of j.scenes[j.scene || 0].nodes) walk(r, I);
  return { P, N, UV, T, M, NM, j, views };
}



// ---- her paint ------------------------------------------------------------
// Each texture decoded once, at no more than 1024 pixels a side. The War
// Thunder exports are in the specular-glossiness form, so their colour is
// the diffuse texture of that extension rather than the base colour.
async function painter(model) {
  const { j, views, UV } = model;
  const tex = new Map();
  async function texture(mi) {
    if (tex.has(mi)) return tex.get(mi);
    const mat = j.materials[mi] || {};
    const pbr = mat.pbrMetallicRoughness || {};
    const sg = (mat.extensions || {}).KHR_materials_pbrSpecularGlossiness;
    const ref = (sg && sg.diffuseTexture) || pbr.baseColorTexture;
    const f = (sg && sg.diffuseFactor) || pbr.baseColorFactor || [1, 1, 1, 1];
    let t = null;
    if (ref) {
      const img = j.images[j.textures[ref.index].source];
      const s = sharp(Buffer.from(views[img.bufferView]));
      const meta = await s.metadata();
      const w = Math.min(1024, meta.width), h = Math.min(1024, meta.height);
      const { data, info } = await s.resize(w, h).blur(0.8).removeAlpha().raw().toBuffer({ resolveWithObject: true });
      t = { data, w: info.width, h: info.height };
    }
    tex.set(mi, { t, f });
    return tex.get(mi);
  }
  return async (v, mi) => {
    const { t, f } = await texture(mi);
    if (!t) return [f[0], f[1], f[2]];
    const u = ((UV[v * 2] % 1) + 1) % 1, w = ((UV[v * 2 + 1] % 1) + 1) % 1;
    const x = Math.min(t.w - 1, Math.floor(u * t.w)), y = Math.min(t.h - 1, Math.floor(w * t.h));
    const o = (y * t.w + x) * 3;
    return [(t.data[o] / 255) * f[0], (t.data[o + 1] / 255) * f[1], (t.data[o + 2] / 255) * f[2]];
  };
}

/**
 * Normals for a welded, decimated piece: each corner of a face takes the mean
 * of the faces round its point that lie within CREASE of it, so a trailing
 * edge or a fin's tip stays sharp and the skin between them is smooth.
 */
const CREASE = Math.cos((50 * Math.PI) / 180);
function creased(pos, col, idx) {
  const nf = idx.length / 3;
  const fn = new Float64Array(nf * 3);
  const round = new Map();
  for (let f = 0; f < nf; f++) {
    const a = idx[f * 3] * 3, b = idx[f * 3 + 1] * 3, c = idx[f * 3 + 2] * 3;
    const ux = pos[b] - pos[a], uy = pos[b + 1] - pos[a + 1], uz = pos[b + 2] - pos[a + 2];
    const vx = pos[c] - pos[a], vy = pos[c + 1] - pos[a + 1], vz = pos[c + 2] - pos[a + 2];
    fn[f * 3] = uy * vz - uz * vy; fn[f * 3 + 1] = uz * vx - ux * vz; fn[f * 3 + 2] = ux * vy - uy * vx;
    for (let k = 0; k < 3; k++) {
      const v = idx[f * 3 + k];
      let r = round.get(v);
      if (!r) round.set(v, r = []);
      r.push(f);
    }
  }
  const unit = (f) => {
    const l = Math.hypot(fn[f * 3], fn[f * 3 + 1], fn[f * 3 + 2]) || 1;
    return [fn[f * 3] / l, fn[f * 3 + 1] / l, fn[f * 3 + 2] / l];
  };
  const m = { P: [], N: [], C: [], T: [] };
  const made = new Map();
  for (let f = 0; f < nf; f++) {
    const me = unit(f);
    for (let k = 0; k < 3; k++) {
      const v = idx[f * 3 + k];
      let nx = 0, ny = 0, nz = 0;
      for (const g of round.get(v)) {
        const u = unit(g);
        if (u[0] * me[0] + u[1] * me[1] + u[2] * me[2] < CREASE) continue;
        nx += fn[g * 3]; ny += fn[g * 3 + 1]; nz += fn[g * 3 + 2];
      }
      const l = Math.hypot(nx, ny, nz) || 1;
      nx /= l; ny /= l; nz /= l;
      const key = `${v},${Math.round(nx * 20)},${Math.round(ny * 20)},${Math.round(nz * 20)}`;
      let n = made.get(key);
      if (n === undefined) {
        n = m.P.length / 3;
        made.set(key, n);
        m.P.push(pos[v * 3], pos[v * 3 + 1], pos[v * 3 + 2]);
        m.N.push(nx, ny, nz);
        m.C.push(col[v * 3], col[v * 3 + 1], col[v * 3 + 2]);
      }
      m.T.push(n);
    }
  }
  return m;
}

/** The same, cut into pieces small enough for 16-bit indices, along her length. */
function chunks(m, max = 60000) {
  if (m.P.length / 3 < max) return [m];
  const out = [];
  const nt = m.T.length / 3;
  const order = [...Array(nt).keys()].sort((a, b) => m.P[m.T[a * 3] * 3 + 2] - m.P[m.T[b * 3] * 3 + 2]);
  let cur = null, map = null;
  for (const t of order) {
    if (!cur || cur.P.length / 3 > max - 3) { cur = { P: [], N: [], C: [], T: [] }; map = new Map(); out.push(cur); }
    for (let k = 0; k < 3; k++) {
      const v = m.T[t * 3 + k];
      let n = map.get(v);
      if (n === undefined) {
        n = cur.P.length / 3; map.set(v, n);
        cur.P.push(m.P[v * 3], m.P[v * 3 + 1], m.P[v * 3 + 2]);
        cur.N.push(m.N[v * 3], m.N[v * 3 + 1], m.N[v * 3 + 2]);
        cur.C.push(m.C[v * 3], m.C[v * 3 + 1], m.C[v * 3 + 2]);
      }
      cur.T.push(n);
    }
  }
  return out;
}

const toByte = (x) => Math.max(0, Math.min(255, Math.round(x * 255)));
const packed = (m) => packPieceCompact(m, (i) => [toByte(m.C[i * 3]), toByte(m.C[i * 3 + 1]), toByte(m.C[i * 3 + 2])]).toString('base64');
const r3 = (v) => +v.toFixed(3);

/**
 * A gun the model has no barrel for, made: a round barrel of `len` metres
 * and radius `r`, from its mounting out along `home`, with a thicker breech
 * about the mounting itself.
 */
function barrel({ len, r, colour = [0.12, 0.12, 0.13] }, home) {
  const m = { P: [], N: [], C: [], T: [] };
  const hs = Math.sin(home), hc = Math.cos(home);
  const tube = (a0, a1, rad) => {
    const n = 10, i0 = m.P.length / 3;
    for (let k = 0; k <= n; k++) {
      const th = (k / n) * Math.PI * 2, cx = Math.cos(th), cy = Math.sin(th);
      for (const a of [a0, a1]) {
        // Across the bearing, up, and along it.
        m.P.push(cx * rad * hc + a * hs, cy * rad, -cx * rad * hs + a * hc);
        m.N.push(cx * hc, cy, -cx * hs);
        m.C.push(...colour);
      }
    }
    for (let k = 0; k < n; k++) {
      const a = i0 + k * 2;
      m.T.push(a, a + 2, a + 1, a + 1, a + 2, a + 3);
    }
  };
  tube(-0.25, 0.35, r * 2.2);
  tube(0, len, r);
  return m;
}

/**
 * A hood the model has open, shut: every part of her lying wholly inside
 * `box` (in the model's own frame, before `turn`) -- the hood's frame and its
 * glass -- swung about the hinge line along her length through (`px`, `py`)
 * by `th` radians, then `dy` down. Parts made only of the materials in `not`
 * stay put.
 */
function shutHood(model, H) {
  const { P, N, T, M } = model;
  const id = new Map();
  const W = new Int32Array(P.length / 3);
  for (let i = 0; i < P.length / 3; i++) {
    const k = `${Math.round(P[i * 3] * 1e3)},${Math.round(P[i * 3 + 1] * 1e3)},${Math.round(P[i * 3 + 2] * 1e3)}`;
    let w = id.get(k);
    if (w === undefined) { w = id.size; id.set(k, w); }
    W[i] = w;
  }
  const up = Int32Array.from({ length: id.size }, (_, i) => i);
  const root = (x) => { while (up[x] !== x) { up[x] = up[up[x]]; x = up[x]; } return x; };
  for (let t = 0; t < T.length / 3; t++) {
    const a = root(W[T[t * 3]]);
    up[root(W[T[t * 3 + 1]])] = a;
    up[root(W[T[t * 3 + 2]])] = a;
  }
  const parts = new Map();
  for (let t = 0; t < T.length / 3; t++) {
    const r = root(W[T[t * 3]]);
    let e = parts.get(r);
    if (!e) parts.set(r, e = { mats: new Set(), lo: [Infinity, Infinity, Infinity], hi: [-Infinity, -Infinity, -Infinity], vs: new Set() });
    e.mats.add(M[t]);
    for (let k = 0; k < 3; k++) {
      const v = T[t * 3 + k];
      e.vs.add(v);
      for (let c = 0; c < 3; c++) { e.lo[c] = Math.min(e.lo[c], P[v * 3 + c]); e.hi[c] = Math.max(e.hi[c], P[v * 3 + c]); }
    }
  }
  const c = Math.cos(H.th), s = Math.sin(H.th);
  const done = new Set();
  let n = 0;
  for (const p of parts.values()) {
    if (!p.lo.every((v, k) => v >= H.box[0][k]) || !p.hi.every((v, k) => v <= H.box[1][k])) continue;
    if ([...p.mats].every((m) => (H.not || []).includes(m))) continue;
    n++;
    for (const v of p.vs) {
      if (done.has(v)) continue;
      done.add(v);
      const x = P[v * 3] - H.px, y = P[v * 3 + 1] - H.py;
      P[v * 3] = H.px + x * c - y * s;
      // And let down onto her sills by `dy`, so its rails overlap them
      // rather than meeting them edge to edge, a hairline of sky between.
      P[v * 3 + 1] = H.py + x * s + y * c + (H.dy || 0);
      const nx = N[v * 3], ny = N[v * 3 + 1];
      N[v * 3] = nx * c - ny * s;
      N[v * 3 + 1] = nx * s + ny * c;
    }
  }
  // Her crown drawn down (`flat`): the shut hood's top rose over the
  // windscreen and the rear glazing between them, so it sat proud of both
  // like a lid left on top. Each point is let down toward the rails in
  // proportion to its height over them, so the crown runs straight from the
  // windscreen's top to the rear glazing's; and drawn in a little (`inset`)
  // so its rails lie just inside the sills and it reads as slid shut.
  if (H.flat || H.inset || H.reach) {
    const base = H.py + (H.dy || 0);
    const vs = [...done];
    const STEP = 0.02;
    let z0 = Infinity, z1 = -Infinity;
    for (const v of vs) { z0 = Math.min(z0, P[v * 3 + 2]); z1 = Math.max(z1, P[v * 3 + 2]); }
    const nb = Math.ceil((z1 - z0) / STEP) + 1;
    const top = new Float64Array(nb).fill(-Infinity);
    for (const v of vs) { const b = Math.round((P[v * 3 + 2] - z0) / STEP); top[b] = Math.max(top[b], P[v * 3 + 1]); }
    // The crown is read off bins whose top stands in the upper part of the
    // hood (many bins hold only rail points); the rest take their
    // neighbours'.
    const peak = Math.max(...top);
    const known = [...top.keys()].filter((b) => top[b] > base + 0.85 * (peak - base));
    const crown = (z) => {
      const f = (z - z0) / STEP;
      let a = known[0], b = known[known.length - 1];
      for (const k of known) { if (k <= f) a = k; if (k >= f) { b = k; break; } }
      return a === b ? top[a] : top[a] + (top[b] - top[a]) * (f - a) / (b - a);
    };
    const zf = z0 + known[known.length - 1] * STEP, zr = z0 + known[0] * STEP;
    const yf = top[known[known.length - 1]], yr = top[known[0]];
    const k = 1 - (H.inset || 0);
    for (const v of vs) {
      const z = P[v * 3 + 2];
      if (H.flat) {
        const want = yr + (yf - yr) * Math.min(1, Math.max(0, (z - zr) / (zf - zr)));
        const have = crown(z);
        if (have > want) P[v * 3 + 1] = base + (P[v * 3 + 1] - base) * (want - base) / (have - base);
      }
      P[v * 3] *= k;
      P[v * 3 + 1] = base + (P[v * 3 + 1] - base) * k;
      // And carried a little past each end (`reach`), under the windscreen's
      // and rear glazing's frames, so no sliver of sky shows at either arch.
      if (H.reach) P[v * 3 + 2] = (z0 + z1) / 2 + (z - (z0 + z1) / 2) * (1 + 2 * H.reach / (z1 - z0));
    }
  }
  console.log(`  hood: ${n} parts, ${done.size} points swung shut`);
}

async function build(kind, K) {
  if (!K) throw new Error(`no such heavy: ${kind}`);
  const model = flatten(readFileSync(path.join(ROOT, 'assets/models', K.src)));
  const { P, N, UV, j } = model;
  console.log(`${kind}: ${model.T.length / 3} triangles, ${P.length / 3} points`);
  if (K.hood) shutHood(model, K.hood);

  // Into the game's frame: turned, put to scale, and then moved so her
  // middle -- of her length, her span, and the depth of her fuselage -- is
  // the origin.
  const S = K.scale || 1;
  for (let i = 0; i < P.length / 3; i++) {
    const p = K.turn(P[i * 3], P[i * 3 + 1], P[i * 3 + 2]);
    // A normal is turned the same way, and put back to unit length: a model
    // stretched to her real proportions (`turn` may scale each axis) has
    // normals that are no longer.
    const n = (K.turnNormal || K.turn)(N[i * 3], N[i * 3 + 1], N[i * 3 + 2]);
    const nl = Math.hypot(n[0], n[1], n[2]) || 1;
    P[i * 3] = p[0] * S; P[i * 3 + 1] = p[1] * S; P[i * 3 + 2] = p[2] * S;
    N[i * 3] = n[0] / nl; N[i * 3 + 1] = n[1] / nl; N[i * 3 + 2] = n[2] / nl;
  }
  // A turn that mirrors her would turn every face inside out.
  if (K.mirrors) for (let t = 0; t < model.T.length; t += 3) { const a = model.T[t + 1]; model.T[t + 1] = model.T[t + 2]; model.T[t + 2] = a; }
  // Parts of her moved about by name, in the turned frame: each `clone` is a
  // copy of one node's faces `shift` metres off where the model has it (the
  // AC-130's second 105 mm), and `dropNodes` are left behind whole.
  if (K.clone || K.dropNodes) {
    const T2 = [], M2 = [], NM2 = [];
    for (let t = 0; t < model.T.length / 3; t++) {
      if ((K.dropNodes || []).includes(model.NM[t])) continue;
      T2.push(model.T[t * 3], model.T[t * 3 + 1], model.T[t * 3 + 2]); M2.push(model.M[t]); NM2.push(model.NM[t]);
    }
    for (const c of K.clone || []) {
      const made = new Map();
      let n = 0;
      for (let t = 0; t < model.T.length / 3; t++) {
        if (model.NM[t] !== c.node) continue;
        n++;
        for (let k = 0; k < 3; k++) {
          const v = model.T[t * 3 + k];
          let w = made.get(v);
          if (w === undefined) {
            w = P.length / 3;
            made.set(v, w);
            P.push(P[v * 3] + c.shift[0], P[v * 3 + 1] + c.shift[1], P[v * 3 + 2] + c.shift[2]);
            N.push(N[v * 3], N[v * 3 + 1], N[v * 3 + 2]);
            UV.push(UV[v * 2], UV[v * 2 + 1]);
          }
          T2.push(w);
        }
        M2.push(model.M[t]); NM2.push(`${c.node}+`);
      }
      console.log(`  ${c.node}: ${n} faces copied ${c.shift.map((v) => v.toFixed(2))} along`);
    }
    model.T = T2; model.M = M2; model.NM = NM2;
  }
  const centroid = (t) => {
    const a = model.T[t * 3] * 3, b = model.T[t * 3 + 1] * 3, c = model.T[t * 3 + 2] * 3;
    return [(P[a] + P[b] + P[c]) / 3, (P[a + 1] + P[b + 1] + P[c + 1]) / 3, (P[a + 2] + P[b + 2] + P[c + 2]) / 3];
  };
  // What she leaves behind, judged in the model's own place before she is
  // centred, so a box measured off a raw view still finds what it was
  // measured round. Then her middle is found off what is left.
  {
    // Each face knows the part of her it belongs to: the run of faces that
    // share points with it. A wheel, a leg or an open door is a part of its
    // own even where the export merged it into one mesh with her skin, so it
    // can be told by the box round the whole of it rather than face by face.
    const id = new Map();
    const W = new Int32Array(P.length / 3);
    for (let i = 0; i < P.length / 3; i++) {
      const k = `${Math.round(P[i * 3] * 1e3)},${Math.round(P[i * 3 + 1] * 1e3)},${Math.round(P[i * 3 + 2] * 1e3)}`;
      let w = id.get(k);
      if (w === undefined) { w = id.size; id.set(k, w); }
      W[i] = w;
    }
    const up = Int32Array.from({ length: id.size }, (_, i) => i);
    const root = (x) => { while (up[x] !== x) { up[x] = up[up[x]]; x = up[x]; } return x; };
    for (let t = 0; t < model.T.length / 3; t++) {
      const a = root(W[model.T[t * 3]]);
      up[root(W[model.T[t * 3 + 1]])] = a;
      up[root(W[model.T[t * 3 + 2]])] = a;
    }
    const parts = new Map();
    for (let t = 0; t < model.T.length / 3; t++) {
      const r = root(W[model.T[t * 3]]);
      let e = parts.get(r);
      if (!e) parts.set(r, e = { n: 0, lo: [Infinity, Infinity, Infinity], hi: [-Infinity, -Infinity, -Infinity] });
      e.n++;
      for (let k = 0; k < 3; k++) {
        const v = model.T[t * 3 + k];
        for (let c = 0; c < 3; c++) { e.lo[c] = Math.min(e.lo[c], P[v * 3 + c]); e.hi[c] = Math.max(e.hi[c], P[v * 3 + c]); }
      }
    }
    const T2 = [], M2 = [];
    let gone = 0, door = 0;
    // A part moved whole rather than left behind (`lift`, which says how
    // far): an A-10's main wheels, up into their pods as they are in flight.
    const lifted = new Set();
    for (let t = 0; t < model.T.length / 3; t++) {
      const part = parts.get(root(W[model.T[t * 3]]));
      const L = K.lift && K.lift(part);
      if (L) {
        for (let k = 0; k < 3; k++) {
          const v = model.T[t * 3 + k];
          if (lifted.has(v)) continue;
          lifted.add(v);
          for (let c = 0; c < 3; c++) P[v * 3 + c] += L[c];
        }
        T2.push(model.T[t * 3], model.T[t * 3 + 1], model.T[t * 3 + 2]);
        M2.push(model.M[t]);
        continue;
      }
      if (K.drop && K.drop(centroid(t), model.M[t], part)) { gone++; continue; }
      // Her bomb doors, where the model has them open: marked, by carrying
      // their material a thousand on, so they can be shut further down.
      // And her airscrews, where they are told by the part rather than by
      // a disc round the hub: two thousand on.
      const d = K.doorPart && K.doorPart(part);
      // And each gun's barrels, three thousand on and a thousand more for
      // each gun after the first.
      const pr = !d && K.propPart && K.propPart(part, model.M[t]);
      const gk = d || pr ? -1 : (K.guns || []).findIndex((q) => q.part && q.part(part, model.M[t]));
      if (d) door++;
      T2.push(model.T[t * 3], model.T[t * 3 + 1], model.T[t * 3 + 2]);
      M2.push(model.M[t] + (d ? 1000 : pr ? 2000 : gk >= 0 ? 3000 + gk * 1000 : 0));
    }
    model.T = T2; model.M = M2;
    console.log(`  left behind: ${gone} faces${door ? `; ${door} faces of open doors` : ''}`);
  }
  // Levelled: a model sat on her wheels is sat nose-up, and she flies with
  // her fuselage level. Nose down is a positive turn about x here.
  if (K.pitch) {
    const a = (K.pitch * Math.PI) / 180, cs = Math.cos(a), sn = Math.sin(a);
    for (const A of [P, N]) {
      for (let i = 0; i < A.length / 3; i++) {
        const y = A[i * 3 + 1], z = A[i * 3 + 2];
        A[i * 3 + 1] = y * cs - z * sn; A[i * 3 + 2] = y * sn + z * cs;
      }
    }
  }
  const lo = [Infinity, Infinity, Infinity], hi = [-Infinity, -Infinity, -Infinity];
  for (const v of model.T) for (let c = 0; c < 3; c++) { lo[c] = Math.min(lo[c], P[v * 3 + c]); hi[c] = Math.max(hi[c], P[v * 3 + c]); }
  const mid = [(lo[0] + hi[0]) / 2, (lo[1] + hi[1]) / 2, (lo[2] + hi[2]) / 2];
  // Her height is not the middle of her box, which has her fin in it: it is
  // the game's own for these four, her fuselage's centreline `cl` metres up,
  // as the hand-built heavies have it -- so the yard looks at the same place
  // on her, and her guns are where the catalogue says they are. `datum` is a
  // point of the model on that centreline.
  if (K.datum) {
    const pa0 = ((K.pitch || 0) * Math.PI) / 180;
    const [, dy, dz] = K.datum;
    mid[1] = dy * Math.cos(pa0) - dz * Math.sin(pa0) - K.cl;
  }
  for (let i = 0; i < P.length / 3; i++) for (let c = 0; c < 3; c++) P[i * 3 + c] -= mid[c];
  // Everything measured off the model -- engines, guns -- is measured where
  // the model has it, turned but not yet levelled or centred: `place` takes
  // a point from there to where she is now, and `unplace` brings it back.
  const pa = ((K.pitch || 0) * Math.PI) / 180, pc = Math.cos(pa), ps = Math.sin(pa);
  const place = ([x, y, z]) => [x - mid[0], y * pc - z * ps - mid[1], y * ps + z * pc - mid[2]];
  const unplace = ([x, y, z]) => {
    const Y = y + mid[1], Z = z + mid[2];
    return [x + mid[0], Y * pc + Z * ps, -Y * ps + Z * pc];
  };
  console.log(`  span ${(hi[0] - lo[0]).toFixed(2)}, height ${(hi[1] - lo[1]).toFixed(2)}, length ${(hi[2] - lo[2]).toFixed(2)}; middle ${mid.map((v) => v.toFixed(2))}`);

  // ---- her own doors, shut ------------------------------------------------
  // A model with her bay open has each door hanging straight down off its
  // hinge. Shut, a door is the curve of her belly: so each is bent, point by
  // point, onto an arc of a circle that leaves the hinge and meets the other
  // door on her keel, tangent to the horizontal there -- the arc as long as
  // the door is deep. Then it is a closed door about its hinge, like one cut
  // out of a shut belly.
  let bay = K.bay;
  const OPEN = (t) => model.M[t] >= 1000 && model.M[t] < 2000;
  const SPUN = (t) => model.M[t] >= 2000 && model.M[t] < 3000;
  const GUNK = (t) => (model.M[t] >= 3000 ? Math.floor(model.M[t] / 1000) - 3 : -1);
  if (K.doorPart) {
    const vs = new Set();
    for (let t = 0; t < model.T.length / 3; t++) if (OPEN(t)) for (let k = 0; k < 3; k++) vs.add(model.T[t * 3 + k]);
    let yh = -Infinity, yl = Infinity, xh = 0, nx = 0, z0 = Infinity, z1 = -Infinity;
    for (const v of vs) { yh = Math.max(yh, P[v * 3 + 1]); yl = Math.min(yl, P[v * 3 + 1]); z0 = Math.min(z0, P[v * 3 + 2]); z1 = Math.max(z1, P[v * 3 + 2]); }
    for (const v of vs) if (P[v * 3 + 1] > yh - 0.1) { xh += Math.abs(P[v * 3]); nx++; }
    xh /= nx;
    const L = yh - yl;
    let a0 = xh, a1 = 50;
    for (let i = 0; i < 60; i++) { const R = (a0 + a1) / 2; if (R * Math.asin(Math.min(1, xh / R)) > L) a0 = R; else a1 = R; }
    const R = (a0 + a1) / 2, al = Math.asin(Math.min(1, xh / R));
    const yb = yh - R * (1 - Math.cos(al));
    for (const v of vs) {
      const sg = Math.sign(P[v * 3]) || 1;
      const s = yh - P[v * 3 + 1], t = Math.abs(P[v * 3]) - xh;
      const b = Math.max(0, al - s / R);
      P[v * 3] = sg * (R + t) * Math.sin(b);
      P[v * 3 + 1] = yb + R - (R + t) * Math.cos(b);
    }
    bay = { ...bay, z0: r3(z0), z1: r3(z1), y: r3(yh), x: r3(xh), keel: r3(yb), own: true };
    console.log(`  doors: hinges at ±${xh.toFixed(2)}, ${yh.toFixed(2)} up, ${L.toFixed(2)} deep, z ${z0.toFixed(2)}..${z1.toFixed(2)}; shut, her keel is at ${yb.toFixed(2)}`);
  }

  // ---- cut her belly along the bay's edges -------------------------------
  // The bay is measured where the model has it, like everything else; and a
  // bay cut out of her is cut along her own axes, so it wants her level as
  // she came.
  if (bay && !bay.own) {
    if (K.pitch) throw new Error(`${kind}: a bay cut out of her wants her unlevelled`);
    bay = { ...bay, z0: r3(bay.z0 - mid[2]), z1: r3(bay.z1 - mid[2]), y: r3(bay.y - mid[1]) };
    const near = (c) => Math.abs(c[0]) < bay.x + 0.6 && c[1] < bay.y + 0.6 && c[2] > bay.z0 - 0.8 && c[2] < bay.z1 + 0.8;
    const cut = (value, axis) => {
      const T0 = model.T, M0 = model.M;
      const made = new Map();
      const side = (v) => Math.sign(P[v * 3 + axis] - value) || 1;
      const cross = (a, b) => {
        const key = a < b ? `${a},${b}` : `${b},${a}`;
        if (made.has(key)) return made.get(key);
        const s = (value - P[a * 3 + axis]) / (P[b * 3 + axis] - P[a * 3 + axis]);
        const w = P.length / 3;
        for (let c = 0; c < 3; c++) P.push(P[a * 3 + c] + (P[b * 3 + c] - P[a * 3 + c]) * s);
        const nx = N[a * 3] + (N[b * 3] - N[a * 3]) * s, ny = N[a * 3 + 1] + (N[b * 3 + 1] - N[a * 3 + 1]) * s,
          nz = N[a * 3 + 2] + (N[b * 3 + 2] - N[a * 3 + 2]) * s;
        const l = Math.hypot(nx, ny, nz) || 1;
        N.push(nx / l, ny / l, nz / l);
        UV.push(UV[a * 2] + (UV[b * 2] - UV[a * 2]) * s, UV[a * 2 + 1] + (UV[b * 2 + 1] - UV[a * 2 + 1]) * s);
        made.set(key, w);
        return w;
      };
      const T2 = [], M2 = [];
      let n = 0;
      for (let t = 0; t < T0.length / 3; t++) {
        const v = [T0[t * 3], T0[t * 3 + 1], T0[t * 3 + 2]];
        const sd = v.map(side);
        if (!near(centroid(t)) || !(sd.includes(1) && sd.includes(-1))) { T2.push(...v); M2.push(M0[t]); continue; }
        n++;
        const a = [], b = [];
        for (let k = 0; k < 3; k++) {
          const p = v[k], q = v[(k + 1) % 3];
          (sd[k] > 0 ? a : b).push(p);
          if (sd[k] !== sd[(k + 1) % 3]) { const w = cross(p, q); a.push(w); b.push(w); }
        }
        for (const poly of [a, b]) for (let k = 1; k + 1 < poly.length; k++) { T2.push(poly[0], poly[k], poly[k + 1]); M2.push(M0[t]); }
      }
      model.T = T2; model.M = M2;
      return n;
    };
    console.log('  bay cuts:', cut(bay.z0, 2), cut(bay.z1, 2), cut(bay.y, 1), cut(-bay.x, 0), cut(bay.x, 0));
  }

  // ---- split her big faces -------------------------------------------------
  // Her paint is carried at her points, not in a texture, so a wing that is a
  // dozen long triangles would lose its crosses and its bands between them.
  // Every face longer than `fine` along an edge is halved across that edge
  // until none is, the paint sampled at every new point, and the decimator
  // then takes back out whatever of it carries no paint worth keeping.
  if (K.fine) {
    const mids = new Map();
    const midOf = (a, b) => {
      const key = a < b ? `${a},${b}` : `${b},${a}`;
      let w = mids.get(key);
      if (w !== undefined) return w;
      w = P.length / 3;
      for (let c = 0; c < 3; c++) P.push((P[a * 3 + c] + P[b * 3 + c]) / 2);
      const nx = N[a * 3] + N[b * 3], ny = N[a * 3 + 1] + N[b * 3 + 1], nz = N[a * 3 + 2] + N[b * 3 + 2];
      const l = Math.hypot(nx, ny, nz) || 1;
      N.push(nx / l, ny / l, nz / l);
      UV.push((UV[a * 2] + UV[b * 2]) / 2, (UV[a * 2 + 1] + UV[b * 2 + 1]) / 2);
      mids.set(key, w);
      return w;
    };
    const d2 = (a, b) => (P[a * 3] - P[b * 3]) ** 2 + (P[a * 3 + 1] - P[b * 3 + 1]) ** 2 + (P[a * 3 + 2] - P[b * 3 + 2]) ** 2;
    const L2 = K.fine * K.fine;
    const T2 = [], M2 = [];
    const stack = [];
    for (let t = 0; t < model.T.length / 3; t++) {
      stack.push([model.T[t * 3], model.T[t * 3 + 1], model.T[t * 3 + 2], model.M[t]]);
      while (stack.length) {
        const [a, b, c, m] = stack.pop();
        const e = [d2(a, b), d2(b, c), d2(c, a)];
        const k = e.indexOf(Math.max(...e));
        if (e[k] <= L2) { T2.push(a, b, c); M2.push(m); continue; }
        const v = [a, b, c];
        const p = v[k], q = v[(k + 1) % 3], r = v[(k + 2) % 3];
        const w = midOf(p, q);
        stack.push([p, w, r, m], [w, q, r, m]);
      }
    }
    console.log(`  split: ${model.T.length / 3} -> ${T2.length / 3} faces`);
    model.T = T2; model.M = M2;
  }

  // ---- sort every face into the piece it belongs to ----------------------
  const BODY = 0, GLASS = 1, PROP = 2, DOORL = 3, DOORR = 4, MOTOR = 5, GUN0 = 6;
  const GUNS = K.guns || [];
  const ENGINES = [];
  // One on her centreline (a single-engined fighter's) is not mirrored.
  for (const e of K.engines || []) for (const sx of e[0] ? [1, -1] : [1]) ENGINES.push(place([sx * e[0], e[1], e[2]]));
  const nt = model.T.length / 3;
  const PIECE = new Int8Array(nt);
  const inBox = (c, b) => c[0] > b.x[0] && c[0] < b.x[1] && c[1] > b.y[0] && c[1] < b.y[1] && c[2] > b.z[0] && c[2] < b.z[1];
  for (let t = 0; t < nt; t++) {
    const c = unplace(centroid(t));
    if (OPEN(t)) { PIECE[t] = c[0] < 0 ? DOORL : DOORR; continue; }
    if (SPUN(t)) { PIECE[t] = PROP; continue; }
    if (GUNK(t) >= 0) { PIECE[t] = GUN0 + GUNK(t); continue; }
    const m = model.M[t] % 1000;
    const glass = K.glass(m, c);
    let prop = false;
    if (!glass && !K.propPart && !(K.notProp && K.notProp(m, c))) {
      for (const e of K.engines || []) {
        for (const ex of [e[0], -e[0]]) {
          if (Math.hypot(c[0] - ex, c[1] - e[1]) < K.propR && c[2] > e[2] - K.propAft && c[2] < e[2] + K.propFwd) prop = true;
        }
      }
    }
    if (prop) { PIECE[t] = PROP; continue; }
    const gun = glass ? -1 : GUNS.findIndex((q) => ((q.boxes || (q.box ? [q.box] : [])).some((b) => inBox(c, b)) || (q.near && q.near(c)))
      && !(q.not && q.not(m, c)));
    if (gun >= 0) { PIECE[t] = GUN0 + gun; continue; }
    if (glass) { PIECE[t] = GLASS; continue; }
    // An engine modelled down to its last bolt, in a material of its own,
    // is decimated by itself: hardly any of it shows past the cowling.
    if (K.motor && K.motor(m)) { PIECE[t] = MOTOR; continue; }
    const f = centroid(t);
    if (bay && !bay.own && f[2] > bay.z0 && f[2] < bay.z1 && f[1] < bay.y && Math.abs(f[0]) < bay.x) {
      PIECE[t] = f[0] < 0 ? DOORL : DOORR;
      continue;
    }
    PIECE[t] = BODY;
  }

  const colourOf = await painter(model);
  const NAMES = ['body', 'glass', 'prop', 'doorL', 'doorR', 'motor', ...GUNS.map((q) => q.name)];
  async function piece(which, keep, about = [0, 0, 0], only = null) {
    const key = new Map();
    const pos = [], nrm = [], col = [], cn = [], idx = [];
    for (let t = 0; t < nt; t++) {
      if (PIECE[t] !== which) continue;
      if (only && !only(centroid(t))) continue;
      for (let k = 0; k < 3; k++) {
        const v = model.T[t * 3 + k];
        const mt = model.M[t] % 1000;
        // A model with no paint of her own (the Meshy ones) is painted here,
        // off where each point of her is and which way it faces.
        const own = (MARK.includes(mt) && MARKC[MARK.indexOf(mt) % 4]) || K.tint?.(mt)
          || (K.paint && K.paint(unplace([P[v * 3], P[v * 3 + 1], P[v * 3 + 2]]), [N[v * 3], N[v * 3 + 1], N[v * 3 + 2]]));
        const c = own || await colourOf(v, mt);
        // A texture's colours are sRGB, and the game reads a point's colour
        // as linear: taken as it stands, a model in a dark paint comes out
        // pale. `linear` puts it back to the shade her textures show. A
        // colour given here (`paint`, `tint`) is given as the game reads it.
        if (K.linear && !own) for (let q = 0; q < 3; q++) c[q] = c[q] ** 2.2;
        if (K.soften && !own) for (let q = 0; q < 3; q++) c[q] = c[q] * (1 - K.soften.k) + K.soften.to[q] * K.soften.k;
        const q = (x) => Math.round(x * 1e4);
        const id = `${q(P[v * 3])},${q(P[v * 3 + 1])},${q(P[v * 3 + 2])}`;
        let n = key.get(id);
        if (n === undefined) {
          n = pos.length / 3;
          key.set(id, n);
          pos.push(P[v * 3] - about[0], P[v * 3 + 1] - about[1], P[v * 3 + 2] - about[2]);
          nrm.push(N[v * 3], N[v * 3 + 1], N[v * 3 + 2]);
          col.push(0, 0, 0);
          cn.push(0);
        }
        col[n * 3] += c[0]; col[n * 3 + 1] += c[1]; col[n * 3 + 2] += c[2]; cn[n]++;
        idx.push(n);
      }
    }
    for (let i = 0; i < cn.length; i++) for (let c = 0; c < 3; c++) col[i * 3 + c] /= cn[i];
    const n0 = idx.length / 3;
    let out = Uint32Array.from(idx);
    if (keep < 1 && n0 > 0) {
      const attr = new Float32Array((pos.length / 3) * 6);
      for (let i = 0; i < pos.length / 3; i++) {
        attr.set([nrm[i * 3], nrm[i * 3 + 1], nrm[i * 3 + 2], col[i * 3], col[i * 3 + 1], col[i * 3 + 2]], i * 6);
      }
      const target = Math.floor(n0 * keep) * 3;
      [out] = MeshoptSimplifier.simplifyWithAttributes(out, Float32Array.from(pos), 3, attr, 6,
        [0.05, 0.05, 0.05, 0.6, 0.6, 0.6], null, target, K.error || 0.02, []);
    }
    const m = creased(pos, col, out);
    console.log(`  ${NAMES[which]}: ${n0} -> ${m.T.length / 3} faces, ${m.P.length / 3} points`);
    return m;
  }

  // The hubs: the middle of each airscrew's spinner, which is what it turns about.
  const hubs = ENGINES.map(([ex, ey, ez]) => {
    const s = [0, 0, 0];
    let n = 0;
    for (let t = 0; t < nt; t++) {
      if (PIECE[t] !== PROP) continue;
      const c = centroid(t);
      if (Math.hypot(c[0] - ex, c[1] - ey) < K.hubR && Math.abs(c[2] - ez) < K.propR) { s[0] += c[0]; s[1] += c[1]; s[2] += c[2]; n++; }
    }
    return n ? s.map((v) => v / n) : [ex, ey, ez];
  });
  if (hubs.length) console.log('  hubs', hubs.map((h) => h.map((v) => v.toFixed(2)).join(',')).join('  '));

  const body = chunks(await piece(BODY, K.keep));
  if (K.motor) body.push(...chunks(await piece(MOTOR, K.motorKeep)));
  // Anything she has that the model has not, made here in her own frame
  // (nose +z, her middle the origin): `extras` is handed `place`, which
  // takes a point measured off the model to where she is now.
  if (K.extras) for (const m of K.extras(place)) body.push(m);
  const glass = await piece(GLASS, K.glassKeep || 0.5);
  // One airscrew, the starboard inner's, about its own hub.
  let prop = null;
  if (hubs.length) {
    const h = hubs[0];
    prop = await piece(PROP, K.propKeep || 0.3, h, (c) => Math.hypot(c[0] - h[0], c[1] - h[1]) < K.propR && Math.abs(c[2] - h[2]) < K.propR);
  }
  // The doors, each about the hinge along the top of it.
  let doors = null, bayBox = null;
  if (bay) {
    const zc = (bay.z0 + bay.z1) / 2;
    doors = {
      L: await piece(DOORL, 0.5, [-bay.x, bay.y, zc]),
      R: await piece(DOORR, 0.5, [bay.x, bay.y, zc]),
    };
    // The inside of the bay: a box open underneath, its faces looking in.
    bayBox = { P: [], N: [], C: [], T: [] };
    const x = bay.x - 0.03, y0 = bay.y, y1 = bay.y + bay.deep, z0 = bay.z0 + 0.02, z1 = bay.z1 - 0.02;
    const quad = (a, b, c, d, n) => {
      const i = bayBox.P.length / 3;
      for (const p of [a, b, c, d]) { bayBox.P.push(...p); bayBox.N.push(...n); bayBox.C.push(0.16, 0.17, 0.18); }
      bayBox.T.push(i, i + 1, i + 2, i, i + 2, i + 3);
    };
    quad([-x, y0, z0], [-x, y1, z0], [-x, y1, z1], [-x, y0, z1], [1, 0, 0]);
    quad([x, y0, z1], [x, y1, z1], [x, y1, z0], [x, y0, z0], [-1, 0, 0]);
    quad([-x, y1, z0], [x, y1, z0], [x, y1, z1], [-x, y1, z1], [0, -1, 0]);
    quad([x, y0, z0], [x, y1, z0], [-x, y1, z0], [-x, y0, z0], [0, 0, 1]);
    quad([-x, y0, z1], [-x, y1, z1], [x, y1, z1], [x, y0, z1], [0, 0, -1]);
  }
  // Each gun position's barrels, about the middle of its mounting, and the
  // bearing they lie on as the model has them: the client trains them from
  // there (see heavyModels.js).
  const guns = [];
  for (const [k, q] of GUNS.entries()) {
    const at = place(q.at);
    const g = q.make ? barrel(q.make, q.home) : await piece(GUN0 + k, q.keep || 0.6, at);
    let sx = 0, sz = 0, far = 0;
    for (let i = 0; i < g.P.length / 3; i++) {
      const d = Math.hypot(g.P[i * 3], g.P[i * 3 + 2]);
      if (d > far) far = d;
      sx += g.P[i * 3]; sz += g.P[i * 3 + 2];
    }
    const home = q.home ?? Math.atan2(sx, sz);
    // Laid level: a model parks her guns at whatever elevation her gunner
    // left them, and the game lays them from the horizontal. Turned about
    // the axis across her bearing by however far the barrels' far end
    // stands above or below their middle.
    {
      const hs = Math.sin(home), hc = Math.cos(home);
      let fy = 0, fd = 0, n = 0;
      for (let i = 0; i < g.P.length / 3; i++) {
        const d = g.P[i * 3] * hs + g.P[i * 3 + 2] * hc;
        if (d > far * 0.5) { fy += g.P[i * 3 + 1]; fd += d; n++; }
      }
      const e = n && !q.keepElevation ? Math.atan2(fy, fd) : 0;
      if (Math.abs(e) > 0.05) {
        const ce = Math.cos(e), se = Math.sin(e);
        for (const A of [g.P, g.N]) {
          for (let i = 0; i < A.length / 3; i++) {
            const x = A[i * 3], y = A[i * 3 + 1], z = A[i * 3 + 2];
            // Along her bearing and across it, then turned down by e.
            const along = x * hs + z * hc, across = x * hc - z * hs;
            const a2 = along * ce + y * se, y2 = -along * se + y * ce;
            A[i * 3] = a2 * hs + across * hc; A[i * 3 + 1] = y2; A[i * 3 + 2] = a2 * hc - across * hs;
          }
        }
        console.log(`    ${q.name}: laid level from ${(e * 180 / Math.PI).toFixed(0)}°`);
      }
    }
    console.log(`    ${q.name}: bears ${(home * 180 / Math.PI).toFixed(0)}°, reaches ${far.toFixed(2)} m; post [${(at[1] - (K.cl || 0)).toFixed(2)}, ${at[2].toFixed(2)}]`);
    guns.push({ name: q.name, at: at.map(r3), home: r3(home), mesh: g });
  }

  if (LOOK) {
    // Every piece in one painted file the scratch viewer reads, each tinted
    // so where the cuts fell can be seen.
    const out = { body: body.map(packed), glass: packed(glass), prop: prop && packed(prop),
      guns: guns.map((g) => ({ ...g, mesh: packed(g.mesh) })), hubs, doors: doors && { L: packed(doors.L), R: packed(doors.R), at: [-bay.x, bay.y, (bay.z0 + bay.z1) / 2] }, bay: bayBox && packed(bayBox) };
    writeFileSync(process.env.LOOK_OUT || `/tmp/${kind}.look.json`, JSON.stringify(out));
  }

  const META = {
    span: r3(hi[0] - lo[0]), length: r3(hi[2] - lo[2]),
    hubs: hubs.map((h) => h.map(r3)),
    // Where each of her fixed guns' muzzles is (`muzzles`, model metres, turned), off her middle.
    muzzles: K.muzzles ? K.muzzles.map((m) => place(K.turn(...m)).map(r3)) : undefined,
    turn: K.spin || 1,
    // Where each pylon is, under her: [x, y, z] off her middle, both sides.
    pylons: K.pylons ? Object.fromEntries(Object.entries(K.pylons).flatMap(([k, [x, y, z]]) => {
      const m0 = K.pylonMid || 0;
      const at = (rx) => place(K.turn(rx, y, z)).map(r3);
      // The model's -x is her port side once she is turned nose +z.
      return x ? [[`${k}L`, at(m0 - x)], [`${k}R`, at(m0 + x)]] : [[k, at(m0)]];
    })) : undefined,
    guns: guns.map(({ name, at, home }) => ({ name, at, home })),
    bay: bay ? { z0: bay.z0, z1: bay.z1, y: bay.y, x: bay.x, deep: bay.deep, keel: bay.keel ?? bay.y, open: bay.open || 1.55 } : null,
  };
  return {
    pieces: {
      body: body.map(packed), glass: packed(glass), prop: prop ? packed(prop) : null,
      doorL: doors ? packed(doors.L) : null, doorR: doors ? packed(doors.R) : null, bay: bayBox ? packed(bayBox) : null,
      guns: guns.map((g) => packed(g.mesh)),
    },
    meta: META,
  };
}

// ---- the four of them -----------------------------------------------------
// Everything here is measured where the model has it once `turn` has put her
// nose along +z and her up along +y -- before she is levelled (`pitch`, in
// degrees nose-down) or moved so her centreline is `cl` up (through the point
// `datum`). The parts of her are told apart three ways: by material (`glass`,
// `motor`, a `drop` or a gun's `part` that names one), by the box round a
// whole part of her (`within`, for wheels, legs, blades and barrels), and,
// for a bay cut out of her belly, by planes. `engines` are the starboard
// ones, the middle of each airscrew, mirrored to port; `propPart` which parts
// turn with them. Each gun is the middle of its mounting (`at`), the bearing
// it is stowed on when the barrels alone would say otherwise (`home`), and
// the parts that are its barrels. A `bay` is its two ends, the height of its
// hinges, how far either side of her keel the doors reach and how deep it
// goes up into her -- or, where `doorPart` finds her own doors hanging open,
// only how deep it is and how far they open.
// Whether the box round a part of her lies inside this one, either side of
// her keel: [|x| from, to], [y from, to], [z from, to].
const within = (p, x, y, z) => {
  const a = Math.abs(p.lo[0]), b = Math.abs(p.hi[0]);
  const near = p.lo[0] < 0 && p.hi[0] > 0 ? 0 : Math.min(a, b);
  return near >= x[0] && Math.max(a, b) <= x[1]
    && p.lo[1] >= y[0] && p.hi[1] <= y[1] && p.lo[2] >= z[0] && p.hi[2] <= z[1];
};

// The Betty's Meshy model is a unit long; these stretch it to her span
// (24.89 m, along its z) and her length (19.97 m, along its x).
const BETTY = { sx: 24.89 / 1.907, sy: 12.5, sz: 19.97 / 1.670 };
/** A point of her as the game has her (turned, stretched) back to the model's own. */
const bettyRaw = (c) => [-c[2] / BETTY.sz, c[1] / BETTY.sy, c[0] / BETTY.sx];
/** And the other way. */
const bettyAt = ([x, y, z]) => [z * BETTY.sx, y * BETTY.sy, -x * BETTY.sz];
/** How far a point is from a segment, in a plane. */
function segment(p, a, b) {
  const dx = b[0] - a[0], dy = b[1] - a[1];
  const t = Math.max(0, Math.min(1, ((p[0] - a[0]) * dx + (p[1] - a[1]) * dy) / (dx * dx + dy * dy)));
  return Math.hypot(p[0] - a[0] - t * dx, p[1] - a[1] - t * dy);
}
const IJN_GREEN = [0.21, 0.26, 0.19], IJN_GREY = [0.6, 0.62, 0.56], HINO = [0.66, 0.09, 0.09], WHITE = [0.86, 0.86, 0.84];
/**
 * Her paint, at a point of her and the way it faces, both in the model's own
 * frame (nose -x, span z, up y): green above and grey below, her cowlings
 * black, the inboard leading edges yellow, the glazing dark, the hinomaru on
 * her wings, above and below, and ringed in white on her fuselage.
 */
function BETTY_PAINT([x, y, z], n) {
  const az = Math.abs(z);
  // Her airscrews: dark blades and spinner ahead of the cowling.
  if (x < -0.395 && Math.hypot(y + 0.08, az - 0.229) < 0.13) return [0.22, 0.2, 0.18];
  // The cowlings.
  if (x < -0.3 && Math.hypot(y + 0.08, az - 0.229) < 0.085) return [0.08, 0.08, 0.09];
  // The glazing: her nose, the cockpit, the dorsal blister, the tail cone.
  const GLASS = [0.16, 0.22, 0.27];
  if (az < 0.07 && ((x < -0.6 && y > -0.07) || (x > -0.52 && x < -0.36 && y > 0.025)
    || (x > 0.03 && x < 0.11 && y > 0.05) || (x > 0.805 && y > -0.05 && y < 0.04))) return GLASS;
  // The hinomaru on her wings, top and bottom, out near the tips.
  if (az > 0.3 && Math.hypot(x - 0.0, az - 0.66) < 0.058 && y > -0.06 && y < -0.01) return HINO;
  // And on her fuselage, ringed in white.
  if (az > 0.02 && az < 0.1 && Math.abs(x - 0.45) < 0.06 && Math.abs(n[2]) > 0.35) {
    const d = Math.hypot(x - 0.45, y - 0.03);
    if (d < 0.04) return HINO;
    if (d < 0.05) return WHITE;
  }
  // Yellow along the inboard leading edges, fuselage to nacelle.
  if (x < 0.1 && az > 0.105 && az < 0.165 && n[0] < -0.5 && y > -0.08 && y < 0.02) return [0.85, 0.6, 0.1];
  // Green over grey: on the wings by which way the skin faces, on her
  // fuselage and her nacelles by how high it is.
  const onWing = az > 0.12 && y > -0.09 && y < 0.03 && !(Math.hypot(y + 0.08, az - 0.229) < 0.09);
  if (onWing) return n[1] >= 0 ? IJN_GREEN : IJN_GREY;
  return y > -0.05 || n[1] > 0.5 ? IJN_GREEN : IJN_GREY;
}

// Helijah's Me 262 is drawn narrower and longer than she was (10.55 m across
// her tips and 12.5 m nose to rudder for 12.65 and 10.6): put back to her own
// span and length. Her height is right.
const SCHWALBE = { sx: 12.65 / 10.55, sz: 10.60 / 12.48 };

const KINDS = {
  // S for Sugar as she is at Hendon: on her wheels, nine degrees nose-up, with
  // her bomb doors hanging open. Her wheels, her legs, the doors of her
  // wheel wells and her tail wheel are left behind; her bomb doors are shut
  // (see above), and she is levelled.
  lancaster: {
    src: 'avro_lancaster_b.i__r5868_s_for_sugar-maximum-compressed.glb',
    credit: '"Avro Lancaster B.I — R5868 S for Sugar" by mgg8 (CC0)',
    turn: (x, y, z) => [x, y, z],
    pitch: 9,
    // Her tail turret is on her centreline, and her centreline is 2.5 m up.
    cl: 2.50, datum: [0, 2.04, -9.46],
    drop: (c, m, p) => within(p, [3.0, 4.25], [-1, 2.7], [2.0, 5.8])
      || within(p, [0, 0.2], [-1, 1.12], [-7.5, -6.7])
      // The rams that hold her bomb doors open.
      || (p.n < 100 && within(p, [0.7, 0.8], [0, 4], [-1, 8.3])),
    doorPart: (p) => p.n > 1000 && within(p, [0.6, 0.9], [0.8, 3.2], [-1, 8.3]),
    bay: { deep: 0.9, open: 1.15 },
    glass: (m) => m === 1,
    // Four Merlins: each airscrew three blades and a spinner, every one a
    // part of its own just ahead of its cowling.
    engines: [[3.62, 3.83, 7.37], [7.79, 4.04, 6.68]],
    propPart: (p, m) => (m === 0 || m === 15) && p.n < 3000
      && [[3.62, 3.83, 7.37], [7.79, 4.04, 6.68]].some(([x, y, z]) => within(p, [x - 2.1, x + 2.1], [y - 2.1, y + 2.1], [z - 0.55, z + 0.6])),
    propR: 2.1, hubR: 0.4,
    // Her three Frazer-Nash turrets, in the order the catalogue names them:
    // two Brownings in the nose, laid up and forward as she is parked; two
    // in the mid-upper, stowed aft; four in the tail.
    guns: [
      { name: 'nose', at: [0, 4.80, 9.45], part: (p) => p.n < 60 && within(p, [0.1, 0.2], [4.6, 5.6], [9.45, 10.2]) },
      { name: 'dorsal', at: [0, 3.91, -2.94], part: (p) => within(p, [0.08, 0.14], [3.78, 4.04], [-4.2, -2.8]) },
      { name: 'tail', at: [0, 2.02, -9.46], part: (p) => p.n < 40 && within(p, [0.3, 0.53], [1.9, 2.12], [-10.65, -9.3]) },
    ],
    keep: 0.2,
  },
  // A B-17G as she was restored to fly: bare metal and red, on her wheels
  // with her nose along -x. Everything of her cockpit's instrument panel is
  // left behind, and her wheels and her legs and her tail wheel.
  fortress: {
    src: 'b-17-maximum-compressed.glb',
    credit: '"B-17" by Bomber3749 (CC BY 4.0)',
    turn: (x, y, z) => [z, y, -x],
    // Halfway between her keel and her spine at the bay.
    cl: 2.90, datum: [0, -0.10, 3.0],
    drop: (c, m, p) => [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 11, 12, 14, 15, 16, 17, 18, 19, 20, 21, 23, 24, 25].includes(m)
      || (m === 26 && within(p, [0, 0.6], [0.45, 0.9], [7.85, 8.5]))
      || within(p, [2.6, 3.5], [-3.2, -0.6], [4.5, 7.4])
      || within(p, [0, 0.15], [-1.7, -1.1], [-6.3, -5.6]),
    glass: (m) => m === 26,
    motor: (m) => m === 10, motorKeep: 0.02,
    fine: 0.3,
    // Four Cyclones, each with a three-bladed Hamilton Standard; the blades
    // and the inner engines' domes are parts of their own.
    engines: [[3.025, -0.56, 8.42], [6.51, -0.11, 7.84]],
    propPart: (p, m) => m === 22 && p.n < 300
      && [[3.025, -0.56, 8.42], [6.51, -0.11, 7.84]].some(([x, y, z]) => within(p, [x - 1.9, x + 1.9], [y - 1.9, y + 1.9], [z - 0.75, z + 0.5])),
    propR: 1.9, hubR: 0.35,
    // The four powered turrets: the chin and the top turret, the ball and
    // the tail. Her cheek, radio-room and waist guns stay where they are.
    guns: [
      { name: 'chin', at: [0, -1.35, 10.07], part: (p, m) => m === 13 && within(p, [0.1, 0.2], [-1.9, -1.3], [10.2, 11.1]) },
      { name: 'dorsal', at: [0, 1.42, 6.02], part: (p, m) => m === 13 && within(p, [0.1, 0.2], [1.3, 1.62], [5.1, 6.1]) },
      { name: 'ball', at: [0, -1.6, 0.17], part: (p, m) => m === 13 && within(p, [0.1, 0.2], [-1.65, -1.4], [-1.05, 0.0]) },
      { name: 'tail', at: [0, 0, -10.8], part: (p, m) => m === 13 && within(p, [0.1, 0.2], [-0.2, 0.2], [-11.85, -10.8]) },
    ],
    // Her bay, under the wing's centre section between the top turret and
    // the radio room.
    bay: { z0: 1.5, z1: 4.8, y: -1.28, x: 0.62, deep: 1.5 },
    keep: 0.18,
  },
  // An H-16 in winter white over pale blue, already in flight trim.
  heinkel: {
    src: 'he_111_h-16_war_thunder-maximum-compressed.glb',
    credit: '"He 111 H-16 (War Thunder)" by KojfDiscord (CC BY 4.0)',
    turn: (x, y, z) => [x, y, z],
    cl: 2.20, datum: [0, 0.35, 1.5],
    // Her cockpit's insides, which nothing outside her will ever see; a
    // loose aerial; the export's panel-line decals, which want a texture's
    // alpha to be anything but stripes; and a part in the export's
    // missing-texture magenta, out of sight inside her.
    drop: (c, m) => m === 1 || m === 0 || m === 3 || m === 9,
    glass: (m) => m === 5,
    engines: [[2.66, -0.1, 5.0]],
    propPart: (p, m) => m === 8 && p.n < 200 && within(p, [1.0, 4.3], [-1.1, 1.7], [4.85, 5.12]),
    propR: 1.7, hubR: 0.5,
    // The open dorsal position, stowed aft; the gun in the nose; and the
    // gun out of the back of her gondola.
    guns: [
      { name: 'dorsal', at: [0, 1.42, -0.55], home: Math.PI, part: (p, m) => m === 10 },
      { name: 'nose', at: [-0.15, 0.22, 5.85], home: 0, part: (p, m) => m === 4 },
      { name: 'gondola', at: [0, -0.84, -2.85], home: Math.PI, part: (p, m) => m === 11 && within(p, [0, 0.15], [-1.0, -0.6], [-3.4, -2.4]) },
    ],
    // Her eight bomb cells under the wing's centre section, their doors
    // painted on her belly.
    bay: { z0: 0.75, z1: 2.7, y: -0.6, x: 0.6, deep: 1.0 },
    keep: 0.15,
    fine: 0.3,
  },
  junkers: {
    src: 'ju_88_a-4_war_thunder-maximum-compressed.glb',
    credit: '"Ju 88 A-4 (War Thunder)" by KojfDiscord (CC BY 4.0)',
    turn: (x, y, z) => [x, y, z],
    cl: 2.10, datum: [0, 0.10, -1.5],
    drop: (c, m) => m === 4 || m === 5 || m === 2 || m === 8,
    glass: (m) => m === 9,
    engines: [[2.74, -0.12, 3.06]],
    propPart: (p, m) => m === 0 && p.n < 400 && within(p, [1.0, 4.5], [-1.2, 1.7], [2.9, 3.25]),
    propR: 1.7, hubR: 0.5,
    // The two guns out of the back of her canopy, and the one out of the
    // back of her gondola.
    guns: [
      { name: 'dorsal', at: [0, 0.9, 0.95], home: Math.PI, part: (p, m) => m === 7 && within(p, [0.15, 0.35], [0.6, 1.05], [0.4, 1.05]) },
      { name: 'gondola', at: [-0.27, -0.74, 0.62], part: (p, m) => m === 6 },
    ],
    bay: { z0: -2.6, z1: -0.2, y: -0.58, x: 0.38, deep: 0.7 },
    keep: 0.12,
    fine: 0.3,
  },
  // The G4M1 Betty is out of the game for now: her entry is in
  // ToBeAdded/build/heavy-source-betty.mjs.
};

// The Premium store's two Me 262s. Neither has guns that train, a bay or an
// airscrew: what is kept is her airframe, painted, and her glass.
KINDS.me262 = {
  // The A-1a off Helijah's model, as Secret Weapons put it up: on her wheels
  // with her hood swung open to starboard. Her undercarriage is left behind
  // and her hood is shut, and she is put to her own proportions. The hood's
  // hinge is her port sill rail, and the angle is fitted (21 Dec 2026) so
  // both its rails lie on her sills and its front and rear arches meet the
  // windscreen's and the fixed rear glazing's: the cockpit is sealed. (An
  // earlier hinge left it 3 cm off her centreline and 6 cm proud, with sky
  // showing past the glass at both arches and along a sill.)
  src: 'helijahs_me_262-balanced-compressed.glb',
  credit: '"Helijah\'s Me 262" by Secret Weapons - Arma 3 Mod (CC BY 4.0)',
  hood: { box: [[-0.66, 0.6, -0.9], [-0.02, 1.25, 0.36]], px: -0.284, py: 0.626, th: -1.123, dy: -0.012, flat: true, inset: 0.015, reach: 0.015, not: [3] },
  turn: (x, y, z) => [x * SCHWALBE.sx, y, z * SCHWALBE.sz],
  turnNormal: (x, y, z) => [x / SCHWALBE.sx, y, z / SCHWALBE.sz],
  cl: 1.30, datum: [0, 0.25, 0],
  // Her wheels and legs, nose and main, and her gun ports, which the export
  // left as faces with nothing on them. Her cockpit (the `panel` material:
  // its tub, seat, instrument panel and knobs) is kept: without it she was
  // hollow under her glass, sky straight through her.
  drop: (c, m, p) => m === 0
    || (p.n < 2000 && p.hi[1] < -0.6 && p.hi[1] > -3)
    // Her main legs and the doors hanging off them.
    || within(p, [0.85 * SCHWALBE.sx, 1.45 * SCHWALBE.sx], [-1.45, -0.3], [-0.65 * SCHWALBE.sz, 0.45 * SCHWALBE.sz])
    // The doors of her main wells and her nose well, hanging open.
    || (p.n < 100 && within(p, [0, 0.2 * SCHWALBE.sx], [-0.9, -0.3], [-0.6 * SCHWALBE.sz, 0.45 * SCHWALBE.sz]))
    || (p.n < 100 && within(p, [0.05 * SCHWALBE.sx, 0.2 * SCHWALBE.sx], [-0.8, -0.3], [2.1 * SCHWALBE.sz, 3.8 * SCHWALBE.sz]))
    // Her nose leg.
    || (p.n < 1000 && within(p, [0, 0.2], [-1.8, 0.0], [3.9 * SCHWALBE.sz, 4.9 * SCHWALBE.sz])),
  glass: (m) => m === 4,
  engines: [],
  guns: [],
  keep: 0.25,
  fine: 0.22,
};
KINDS.me262u4 = {
  // The A-1a/U4 off KojfDiscord's War Thunder model: wheels up, hood shut,
  // and the fifty out of her nose. Her painted-on markings (a sheet of
  // decals over her skin, which want their texture's alpha) are left behind.
  src: 'me_262_a-1u4_pulkzerstorer-ced-compressed.glb',
  credit: '"Me 262 A-1/U4 Pulkzerstörer (War Thunder)" by KojfDiscord (CC BY 4.0)',
  turn: (x, y, z) => [x, y, z],
  cl: 1.30, datum: [0, 0.25, 0],
  drop: (c, m) => m === 4 || m === 0,
  glass: (m) => m === 2,
  engines: [],
  guns: [],
  keep: 0.3,
  fine: 0.25,
};

// ---- made parts --------------------------------------------------------
// A round solid from `a` to `b` (points in her own frame), `r0` across at
// `a` and `r1` at `b`, capped at both ends, in one colour: what a gun the
// model does not have is built of.
function tube(a, b, r0, r1 = r0, colour = [0.15, 0.16, 0.17], sides = 12) {
  const m = { P: [], N: [], C: [], T: [] };
  const d = [b[0] - a[0], b[1] - a[1], b[2] - a[2]];
  const L = Math.hypot(...d) || 1;
  const w = d.map((v) => v / L);
  // Two directions square to it, for the ring.
  const h = Math.abs(w[1]) < 0.9 ? [0, 1, 0] : [1, 0, 0];
  let u = [w[1] * h[2] - w[2] * h[1], w[2] * h[0] - w[0] * h[2], w[0] * h[1] - w[1] * h[0]];
  const ul = Math.hypot(...u); u = u.map((v) => v / ul);
  const v = [w[1] * u[2] - w[2] * u[1], w[2] * u[0] - w[0] * u[2], w[0] * u[1] - w[1] * u[0]];
  const slope = (r0 - r1) / L;
  const add = (p, n) => { m.P.push(...p); const l = Math.hypot(...n) || 1; m.N.push(n[0] / l, n[1] / l, n[2] / l); m.C.push(...colour); return m.P.length / 3 - 1; };
  const ring = [];
  for (let k = 0; k <= sides; k++) {
    const t = (k / sides) * Math.PI * 2, c = Math.cos(t), s = Math.sin(t);
    const o = [u[0] * c + v[0] * s, u[1] * c + v[1] * s, u[2] * c + v[2] * s];
    const n = [o[0] + w[0] * slope, o[1] + w[1] * slope, o[2] + w[2] * slope];
    ring.push([add([a[0] + o[0] * r0, a[1] + o[1] * r0, a[2] + o[2] * r0], n),
      add([b[0] + o[0] * r1, b[1] + o[1] * r1, b[2] + o[2] * r1], n), o]);
  }
  for (let k = 0; k < sides; k++) m.T.push(ring[k][0], ring[k + 1][0], ring[k][1], ring[k][1], ring[k + 1][0], ring[k + 1][1]);
  // The ends, each a fan about its own middle.
  for (const [c0, r, sg, j] of [[a, r0, -1, 0], [b, r1, 1, 1]]) {
    const mid = add(c0, w.map((x) => x * sg));
    const rim = ring.map(([, , o]) => add([c0[0] + o[0] * r, c0[1] + o[1] * r, c0[2] + o[2] * r], w.map((x) => x * sg)));
    for (let k = 0; k < sides; k++) {
      if (sg > 0) m.T.push(mid, rim[k], rim[k + 1]); else m.T.push(mid, rim[k + 1], rim[k]);
    }
    void j;
  }
  return m;
}
/** A box about `c`, `size` along her three axes, in one colour. */
function block(c, size, colour) {
  const m = { P: [], N: [], C: [], T: [] };
  const [hx, hy, hz] = size.map((v) => v / 2);
  const faces = [
    [[1, 0, 0], [[1, -1, -1], [1, 1, -1], [1, 1, 1], [1, -1, 1]]],
    [[-1, 0, 0], [[-1, -1, 1], [-1, 1, 1], [-1, 1, -1], [-1, -1, -1]]],
    [[0, 1, 0], [[-1, 1, -1], [-1, 1, 1], [1, 1, 1], [1, 1, -1]]],
    [[0, -1, 0], [[-1, -1, 1], [-1, -1, -1], [1, -1, -1], [1, -1, 1]]],
    [[0, 0, 1], [[1, -1, 1], [1, 1, 1], [-1, 1, 1], [-1, -1, 1]]],
    [[0, 0, -1], [[-1, -1, -1], [-1, 1, -1], [1, 1, -1], [1, -1, -1]]],
  ];
  for (const [n, q] of faces) {
    const i = m.P.length / 3;
    for (const [x, y, z] of q) { m.P.push(c[0] + x * hx, c[1] + y * hy, c[2] + z * hz); m.N.push(...n); m.C.push(...colour); }
    m.T.push(i, i + 2, i + 1, i, i + 3, i + 2);
  }
  return m;
}
/** Several made parts as one piece. */
function joined(parts) {
  const m = { P: [], N: [], C: [], T: [] };
  for (const q of parts) {
    const o = m.P.length / 3;
    m.P.push(...q.P); m.N.push(...q.N); m.C.push(...q.C);
    for (const t of q.T) m.T.push(t + o);
  }
  return m;
}

// The Premium store's A-10C, off Immersive3D's "[PBR] A-10 Thunderbolt"
// (CC BY 4.0): nose along -z, a little over a metre and a quarter of the
// model to the metre. Put to her real span (17.53 m), her gear left behind
// (the nose leg, offset to starboard as hers is, and both main legs out of
// their pods), and her two TF34s' fans cut out to turn in their nacelles.
// Her eleven pylons are where the model has them; what hangs on them is
// hung by the client (render/a10Stores.js), so it can come off as it goes.
const WARTHOG = 17.53 / 22.86;
/** A point of her as the game has her back to the model's own. */
const hogRaw = (c) => [-c[0] / WARTHOG, c[1] / WARTHOG, -c[2] / WARTHOG];
KINDS.a10 = {
  src: 'pbr_a-10_thunderbolt-balanced-compressed.glb',
  credit: '"[PBR] A-10 Thunderbolt" by Immersive3D (CC BY 4.0)',
  turn: (x, y, z) => [-x * WARTHOG, y * WARTHOG, -z * WARTHOG],
  turnNormal: (x, y, z) => [-x, y, -z],
  cl: 1.50, datum: [0, 2.9 * WARTHOG, 0],
  drop: (c, m, p) => {
    const lo = hogRaw(p.lo), hi = hogRaw(p.hi);
    const x0 = Math.min(Math.abs(lo[0]), Math.abs(hi[0])), x1 = Math.max(Math.abs(lo[0]), Math.abs(hi[0]));
    const y1 = Math.max(lo[1], hi[1]), z0 = Math.min(lo[2], hi[2]), z1 = Math.max(lo[2], hi[2]);
    // Her nose leg, its wheel and its doors.
    // The long door of her nose well hangs open forward of it.
    if (x1 < 1.12 && x0 > 0.3 && y1 < 3.0 && z0 > -5.6 && z1 < -2.1) return true;
    if (x1 < 1.12 && y1 < 2.36 && z0 > -3.66 && z1 < -2.1 && !(lo[0] * hi[0] < 0 && x1 > 0.5)) return true;
    // Her main legs and wheels, out of the pods under her wings.
    return x0 > 2.8 && x1 < 3.72 && y1 < 2.4 && z0 > 3.6 && z1 < 4.9;
  },
  // Her main wheels themselves stay, drawn up into the pods under her wings
  // with half of each still showing below, as they are once she is up.
  lift: (p) => {
    if (p.n < 250) return null;
    const lo = hogRaw(p.lo), hi = hogRaw(p.hi);
    const x0 = Math.min(Math.abs(lo[0]), Math.abs(hi[0])), x1 = Math.max(Math.abs(lo[0]), Math.abs(hi[0]));
    return x0 > 3.0 && x1 < 3.72 && Math.max(lo[1], hi[1]) < 1.1 && Math.min(lo[2], hi[2]) > 3.6
      ? [0, 1.40 * WARTHOG, 0] : null;
  },
  // Her paint is evened out a little towards her grey: the model's grime,
  // sampled at points, would otherwise come out as blotches.
  linear: true,
  soften: { to: [0.20, 0.22, 0.24], k: 0.35 },
  // Her main wheels, lifted (see `lift`): black tyres on grey hubs.
  paint: (c) => {
    const [x, y, z] = hogRaw(c);
    const cx = x < 0.115 ? -3.27 : 3.51;
    if (Math.abs(x - cx) > 0.26 || Math.abs(z - 4.2) > 0.6 || y < 1.2 || y > 2.6) return null;
    const r = Math.hypot(y - 1.89, z - 4.2);
    if (r > 0.6) return null;
    return r > 0.34 ? [0.025, 0.025, 0.028] : [0.30, 0.31, 0.32];
  },
  glass: (m) => m === 0,
  // The fan at the face of each engine, turning.
  engines: [[1.885 * WARTHOG, 4.305 * WARTHOG, -6.46 * WARTHOG]],
  propPart: (p) => {
    const lo = hogRaw(p.lo), hi = hogRaw(p.hi);
    const x0 = Math.min(Math.abs(lo[0]), Math.abs(hi[0])), x1 = Math.max(Math.abs(lo[0]), Math.abs(hi[0]));
    return Math.min(lo[2], hi[2]) > 6.2 && Math.max(lo[2], hi[2]) < 6.7 && x0 > 1.0 && x1 < 2.8
      && Math.min(lo[1], hi[1]) > 3.5 && Math.max(lo[1], hi[1]) < 5.1;
  },
  propR: 0.55, hubR: 0.22, propKeep: 0.12,
  // Her pylons, port and starboard (the model's x, mirrored), and her three
  // under the fuselage: the bottom of each, at the middle of its length.
  // Measured either side of the model's own middle (`pylonMid`, a little off
  // its zero): half the distance between each pair, the height of its foot
  // and the middle of its length.
  pylonMid: 0.115,
  pylons: {
    p1: [10.92, 3.27, 4.33], p2: [8.10, 2.59, 3.65], p3: [6.61, 2.43, 3.70], p4: [4.925, 2.22, 3.57],
    p5: [2.17, 2.05, 3.37], f: [0.735, 1.99, 3.58], c: [0, 1.98, 3.58],
  },
  guns: [],
  keep: 0.3,
  fine: 0.2,
};

// The AC-130, off the owner's model: an AC-130U as it came, rolled 27° to
// starboard about her length and armed with a GAU-12, a Bofors and one
// 105 mm. Levelled, and re-armed as the game has her: the 105 mm copied
// into the Bofors' port for her second one, and the GAU-12 taken out for a
// 30 mm GAU-23/A Bushmaster on its mount in the forward door, made here.
// Her guns all look out of her port side, where her orbit puts the target.
const ROLL = (27.18 * Math.PI) / 180;
const rollC = Math.cos(ROLL), rollS = Math.sin(ROLL);
KINDS.ac130 = {
  src: 'MyAC-130-balanced-compressed.glb',
  credit: 'the owner\'s model of the AC-130',
  turn: (x, y, z) => [x * rollC - y * rollS, x * rollS + y * rollC, z],
  cl: 2.20, datum: [0, 2.5, 0],
  linear: true,
  clone: [{ node: '105mm_M102_Material #25_0', shift: [0, 0, 1.72] }],
  dropNodes: ['Bofors_40mm_Material #25_0', 'GAU-12_Material #25_0', 'prop_roll_Material #71_0'],
  glass: (m) => m === 1,
  engines: [[4.95, 3.86, 2.72], [10.135, 4.15, 2.72]],
  propPart: (p) => p.lo[2] > 2.2 && p.hi[2] < 3.3 && Math.min(Math.abs(p.lo[0]), Math.abs(p.hi[0])) > 2.4,
  propR: 2.3, hubR: 0.5,
  // The GAU-23/A on its pintle in the forward door: receiver and feed
  // inside her, the barrel out through the door laid down at seventeen
  // degrees, a muzzle brake on the end of it, and the fairing it goes
  // through.
  extras: (place) => {
    const at = (x, y, z) => place([x, y, z]);
    const steel = [0.13, 0.14, 0.15], dark = [0.08, 0.085, 0.09], skin = [0.30, 0.31, 0.32];
    const z = 4.22;
    const from = [1.62, 1.58], dir = [Math.cos(0.30), -Math.sin(0.30)];
    const along = (t) => at(from[0] + dir[0] * t, from[1] + dir[1] * t, z);
    return [joined([
      block(at(1.45, 1.64, z), [0.55, 0.32, 0.34], steel),
      block(at(1.40, 1.86, z + 0.05), [0.26, 0.16, 0.42], dark),
      tube(along(0.05), along(0.95), 0.075, 0.07, steel),
      tube(along(0.95), along(2.05), 0.048, 0.046, steel),
      tube(along(2.05), along(2.27), 0.072, 0.068, dark),
      tube(along(0.45), along(0.72), 0.17, 0.15, skin, 14),
    ])];
  },
  guns: [],
  keep: 0.26,
  fine: 0.3,
};

// The P-51D Mustang, the escort fighter, off Tommy's "P-51 Mustang"
// (CC BY 4.0, https://skfb.ly/o8Rtz): nose +z, up +y, gear already up in
// its wells and her two 75-gallon drop tanks under her wings, as she flew
// to Berlin. The model is drawn a little small (9.92 m across her tips for
// 11.28), so she is put to her own span. Her six .50s' barrels stick out of
// her leading edges; their muzzles are measured off the model (`muzzles`).
const MUSTANG = 11.28 / 9.92;
KINDS.p51 = {
  src: 'p-51_mustang-balanced-compressed.glb',
  credit: '"P-51 Mustang" by Tommy (CC BY 4.0)',
  turn: (x, y, z) => [x * MUSTANG, y * MUSTANG, z * MUSTANG],
  turnNormal: (x, y, z) => [x, y, z],
  cl: 1.0, datum: [0, 0.15 * MUSTANG, 0],
  glass: () => false,
  // One Merlin, one four-bladed Hamilton Standard: the blades and the
  // spinner are parts of their own ahead of her cowling.
  engines: [[0, 0.165 * MUSTANG, 3.68 * MUSTANG]],
  propPart: (p, m) => m === 0 && p.n <= 160 && p.lo[2] > 3.4 * MUSTANG,
  propR: 1.6, hubR: 0.3, propKeep: 0.12,
  muzzles: [
    [-1.973, -0.307, 1.564], [-1.796, -0.323, 1.571], [-1.621, -0.333, 1.585],
    [1.697, -0.333, 1.585], [1.871, -0.323, 1.571], [2.048, -0.307, 1.564],
  ],
  guns: [],
  keep: 0.16,
  fine: 0.05,
};

const pick = process.argv.slice(2).filter((a) => !a.startsWith('-'));
const LOOK = process.argv.includes('--look');
// Looking at her (`--look`, which writes every piece to LOOK_OUT for a
// viewer to draw): these materials painted red, green, blue and yellow, so
// which piece of her each one is can be seen.
const MARK = (process.env.MARK || '').split(',').filter(Boolean).map(Number);
const MARKC = [[1, 0, 0], [0, 1, 0], [0, 0, 1], [1, 1, 0]];
const OUT = path.join(ROOT, 'client/js/render/heavyModel.data.js');
let HEAVIES = {};
if (pick.length && existsSync(OUT)) HEAVIES = (await import(`${pathToFileURL(OUT).href}?${Date.now()}`)).HEAVIES;
for (const kind of pick.length ? pick : Object.keys(KINDS)) HEAVIES[kind] = await build(kind, KINDS[kind]);
const text = [
  '// Generated by build/heavy-source.mjs from the owner\'s models of the Lancaster',
  '// (mgg8, CC0), the B-17 (Bomber3749, CC BY 4.0), the He 111 and the Ju 88',
  '// (KojfDiscord, CC BY 4.0), the owner\'s own Meshy model of the G4M, and the',
  '// Me 262s (Secret Weapons - Arma 3 Mod and KojfDiscord, CC BY 4.0).',
  '// Do not hand-edit -- regenerate from assets/models.',
  `export const HEAVIES = ${JSON.stringify(Object.fromEntries(Object.keys(KINDS).filter((k) => HEAVIES[k]).map((k) => [k, HEAVIES[k]])))};`,
  '',
].join('\n');
// Looking at her writes the scratch file and leaves the game's alone: a
// marked material is painted in the wrong colour on purpose.
if (!LOOK) {
  writeFileSync(OUT, text);
  console.log(`wrote ${path.relative(ROOT, OUT)}: ${(text.length / 1024).toFixed(0)} KB`);
}
