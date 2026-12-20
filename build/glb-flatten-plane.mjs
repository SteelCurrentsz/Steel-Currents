// A glb read flat for build/plane-remodel.mjs: every triangle of every mesh
// of the scene, in the model's own world frame (node transforms applied,
// skinned meshes in their bind pose), with its texture coordinates, the
// material it is drawn in and the node it came from. Meshopt-compressed and
// quantised buffers are decoded. The ships' reader is build/glb-flatten.mjs.
import { createRequire } from 'node:module';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const HERE = path.dirname(fileURLToPath(import.meta.url));
const require = createRequire(process.env.SCULPT_TOOLS ? path.join(process.env.SCULPT_TOOLS, 'index.js') : path.join(HERE, 'x.js'));
const { MeshoptDecoder } = require('meshoptimizer');
await MeshoptDecoder.ready;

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

/**
 * `buf` a glb. Returns { j (its json), views (decoded buffer views), P, UV,
 * N (normals, NaN where the model has none), T, M (material a triangle),
 * L (node a triangle) }.
 */
export function flatten(buf) {
  let off = 12, j = null, bin = null;
  while (off < buf.length) {
    const len = buf.readUInt32LE(off), type = buf.toString('ascii', off + 4, off + 8);
    if (type === 'JSON') j = JSON.parse(buf.subarray(off + 8, off + 8 + len).toString());
    else bin = buf.subarray(off + 8, off + 8 + len);
    off += 8 + len;
  }
  const views = j.bufferViews.map((v) => {
    const e = v.extensions && v.extensions.EXT_meshopt_compression;
    if (!e) return bin.subarray(v.byteOffset || 0, (v.byteOffset || 0) + v.byteLength);
    const out = new Uint8Array(e.count * e.byteStride);
    MeshoptDecoder.decodeGltfBuffer(out, e.count, e.byteStride,
      bin.subarray(e.byteOffset || 0, (e.byteOffset || 0) + e.byteLength), e.mode, e.filter);
    return Buffer.from(out.buffer);
  });
  const TYPE = {
    5120: ['getInt8', 1, 127], 5121: ['getUint8', 1, 255], 5122: ['getInt16', 2, 32767],
    5123: ['getUint16', 2, 65535], 5125: ['getUint32', 4, 1], 5126: ['getFloat32', 4, 1],
  };
  const acc = (i) => {
    const a = j.accessors[i];
    const v = j.bufferViews[a.bufferView];
    const n = { SCALAR: 1, VEC2: 2, VEC3: 3, VEC4: 4, MAT4: 16 }[a.type];
    const [get, size, max] = TYPE[a.componentType];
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
  const P = [], UV = [], N = [], T = [], M = [], L = [];
  // Every node's world matrix first: a skinned mesh is placed by its joints'.
  const WORLD = new Array(j.nodes.length);
  const place = (ni, parent) => {
    WORLD[ni] = mul(parent, compose(j.nodes[ni]));
    for (const c of j.nodes[ni].children || []) place(c, WORLD[ni]);
  };
  const I0 = Float64Array.from([1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1]);
  for (const r of j.scenes[j.scene || 0].nodes) place(r, I0);
  // Joints outside the scene's tree, by their own parents.
  const parentOf = new Map();
  j.nodes.forEach((nd, i) => (nd.children || []).forEach((c) => parentOf.set(c, i)));
  const worldOf = (ni) => {
    if (WORLD[ni]) return WORLD[ni];
    const pa = parentOf.get(ni);
    WORLD[ni] = mul(pa === undefined ? I0 : worldOf(pa), compose(j.nodes[ni]));
    return WORLD[ni];
  };
  const walk = (ni, parent) => {
    const n = j.nodes[ni];
    let w = mul(parent, compose(n));
    // Skinned, in its bind pose: each point by the weighted sum of its joints'
    // (world x inverse bind) matrices, the mesh node's own ignored.
    let skinOf = null;
    if (n.mesh !== undefined && n.skin !== undefined) {
      const sk = j.skins[n.skin];
      const ib = sk.inverseBindMatrices !== undefined ? acc(sk.inverseBindMatrices).out : null;
      const jm = sk.joints.map((jn, k) => mul(worldOf(jn), ib ? ib.subarray(k * 16, k * 16 + 16) : I0));
      skinOf = (prim) => {
        if (prim.attributes.JOINTS_0 === undefined) return null;
        const J = acc(prim.attributes.JOINTS_0).out, W = acc(prim.attributes.WEIGHTS_0).out;
        return (k) => {
          const m = new Float64Array(16);
          let tw = 0;
          for (let q = 0; q < 4; q++) tw += W[k * 4 + q];
          for (let q = 0; q < 4; q++) {
            const wt = W[k * 4 + q] / (tw || 1);
            if (!wt) continue;
            const a = jm[J[k * 4 + q]];
            for (let e = 0; e < 16; e++) m[e] += a[e] * wt;
          }
          return m;
        };
      };
    }
    if (n.mesh !== undefined) {
      const det = w[0] * (w[5] * w[10] - w[6] * w[9]) - w[4] * (w[1] * w[10] - w[2] * w[9])
        + w[8] * (w[1] * w[6] - w[2] * w[5]);
      for (const prim of j.meshes[n.mesh].primitives) {
        if (prim.mode !== undefined && prim.mode !== 4) continue;
        const pos = acc(prim.attributes.POSITION);
        const uv = prim.attributes.TEXCOORD_0 !== undefined ? acc(prim.attributes.TEXCOORD_0) : null;
        const nrm = prim.attributes.NORMAL !== undefined ? acc(prim.attributes.NORMAL) : null;
        const base = P.length / 3;
        const nv = pos.out.length / pos.n;
        const sm = skinOf && skinOf(prim);
        const w0 = w;
        for (let k = 0; k < nv; k++) {
          if (sm) w = sm(k); else w = w0;
          const x = pos.out[k * pos.n], y = pos.out[k * pos.n + 1], z = pos.out[k * pos.n + 2];
          P.push(w[0] * x + w[4] * y + w[8] * z + w[12], w[1] * x + w[5] * y + w[9] * z + w[13],
            w[2] * x + w[6] * y + w[10] * z + w[14]);
          if (uv) UV.push(uv.out[k * 2], uv.out[k * 2 + 1]); else UV.push(0, 0);
          if (nrm) {
            const a = nrm.out[k * 3], b = nrm.out[k * 3 + 1], c = nrm.out[k * 3 + 2];
            const nx = w[0] * a + w[4] * b + w[8] * c, ny = w[1] * a + w[5] * b + w[9] * c, nz = w[2] * a + w[6] * b + w[10] * c;
            const l = Math.hypot(nx, ny, nz) || 1;
            N.push(nx / l, ny / l, nz / l);
          } else N.push(NaN, NaN, NaN);
        }
        w = w0;
        const idx = prim.indices !== undefined ? acc(prim.indices).out : Float64Array.from({ length: nv }, (_, i) => i);
        for (let t = 0; t < idx.length; t += 3) {
          if (det < 0) T.push(base + idx[t], base + idx[t + 2], base + idx[t + 1]);
          else T.push(base + idx[t], base + idx[t + 1], base + idx[t + 2]);
          M.push(prim.material ?? -1);
          L.push(ni);
        }
      }
    }
    for (const c of n.children || []) walk(c, w);
  };
  const I = Float64Array.from([1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1]);
  for (const r of j.scenes[j.scene || 0].nodes) walk(r, I);
  return { j, views, P, UV, N, T, M, L };
}

/** A material's base (diffuse) texture, its factor and whether it blends. */
export function materialInfo(j, mi) {
  const mat = j.materials[mi] || {};
  const pbr = mat.pbrMetallicRoughness || {};
  const sg = (mat.extensions && mat.extensions.KHR_materials_pbrSpecularGlossiness) || {};
  const tx = sg.diffuseTexture || pbr.baseColorTexture || null;
  const f = sg.diffuseFactor || pbr.baseColorFactor || [1, 1, 1, 1];
  const image = tx ? j.textures[tx.index].source : null;
  return { name: mat.name || `m${mi}`, image, factor: f, blend: mat.alphaMode === 'BLEND', mask: mat.alphaMode === 'MASK', tex: tx };
}
