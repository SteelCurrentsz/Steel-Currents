// Turn the owner's models of the M4A2 Sherman and of the Landing Craft Mechanized
// into what client/js/render/vehicles.js draws: each one a few meshes painted
// a colour a point in the model's own paint, cut down to a size a battlefield
// with a dozen of them on it can afford, and put at its real size.
//
//   npm i --no-save meshoptimizer@0.22 sharp     (see build/sculpt-source.mjs)
//   SCULPT_TOOLS=<that node_modules> node build/prepare-vehicles.mjs
//
// Reads, as the owner uploaded them:
//   assets/models/m4a2_sherman-maximum-compressed.glb -- "M4A2 Sherman"
//     (https://skfb.ly/oAXAL) by barking_dogo, under Creative Commons
//     Attribution 4.0;
//   assets/models/LandingCraftTank.glb -- "US Marine Landing Craft Utility"
//     (https://skfb.ly/owIX6) by LM3D, under Creative Commons Attribution
//     4.0, drawn in the game as the Landing Craft Mechanized.
// Both credited on the game's Credits screen.
//
// The Sherman is cut in two: her hull and running gear, and her turret with
// its gun and the .50 on its roof, which trains about its own ring.
//
// Writes client/js/render/vehicles.data.js, which is committed, so a fresh
// clone runs without this script.
//
// ONLY=tiger builds the Tiger I alone (client/js/render/tiger.data.js), and
// ONLY=flak88 the 8.8 cm Flak 37 alone (client/js/render/flak88.data.js):
// "88mmFlak37" (https://skfb.ly/S8Ls) by Arkikon, CC BY 4.0, read from
// assets/models/88mmflak37-balanced-compressed.glb. ONLY=chiha and ONLY=t34
// build the Type 97 Chi-Ha and the T-34-85 (see SPECS, near the end).
import { readFileSync, writeFileSync } from 'node:fs';
import { createRequire } from 'node:module';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const require = createRequire(process.env.SCULPT_TOOLS ? path.join(process.env.SCULPT_TOOLS, 'index.js') : import.meta.url);
const sharp = require('sharp');
const { MeshoptDecoder, MeshoptSimplifier } = require('meshoptimizer');
const OUT = path.join(ROOT, 'client/js/render/vehicles.data.js');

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

/** Every triangle of a model where it stands, with the colour under each of its corners. */
async function flatten(file) {
  const buf = readFileSync(file);
  const jl = buf.readUInt32LE(12);
  const j = JSON.parse(buf.subarray(20, 20 + jl).toString());
  const bin = buf.subarray(20 + jl + 8);
  await MeshoptDecoder.ready;
  await MeshoptSimplifier.ready;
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
  // The textures, decoded once each, to be read under every corner.
  const tex = new Map();
  const texture = async (ti) => {
    if (tex.has(ti)) return tex.get(ti);
    const img = j.images[j.textures[ti].source];
    const { data, info } = await sharp(Buffer.from(views[img.bufferView])).removeAlpha().raw()
      .toBuffer({ resolveWithObject: true });
    const t = { data, w: info.width, h: info.height };
    tex.set(ti, t);
    return t;
  };
  const paint = [];
  for (const m of j.materials || []) {
    // Metal-rough, or the older spec-gloss whose diffuse is the paint (the T-34's).
    const sg = m.extensions && m.extensions.KHR_materials_pbrSpecularGlossiness;
    const pbr = m.pbrMetallicRoughness || {};
    const f = (sg && sg.diffuseFactor) || pbr.baseColorFactor || [1, 1, 1, 1];
    const bt = (sg && sg.diffuseTexture) || pbr.baseColorTexture;
    paint.push({ name: m.name, f, tex: bt ? await texture(bt.index) : null });
  }
  const colourAt = (mi, u, v) => {
    const p = paint[mi] || { f: [0.6, 0.6, 0.6, 1] };
    let r = 1, g = 1, b = 1;
    if (p.tex) {
      const t = p.tex;
      const x = Math.min(t.w - 1, Math.max(0, Math.floor((((u % 1) + 1) % 1) * t.w)));
      const y = Math.min(t.h - 1, Math.max(0, Math.floor((((v % 1) + 1) % 1) * t.h)));
      const o = (y * t.w + x) * 3;
      // sRGB in the file, linear for the factor, sRGB again out.
      const lin = (c) => (c / 255) ** 2.2;
      r = lin(t.data[o]); g = lin(t.data[o + 1]); b = lin(t.data[o + 2]);
    }
    const s = (c) => Math.min(1, Math.max(0, c)) ** (1 / 2.2);
    return [s(r * p.f[0]), s(g * p.f[1]), s(b * p.f[2])];
  };

  const P = [], C = [], T = [], TM = [], TC = [], TN = [];
  // Each node's name with its parents', so a part can be found by the group it hangs in.
  const paths = [];
  const walk = (ni, parent, up = '') => {
    const n = j.nodes[ni];
    paths[ni] = `${up}/${n.name || ''}`;
    const w = mul(parent, compose(n));
    if (n.mesh !== undefined) {
      const a = [w[0], w[1], w[2], w[4], w[5], w[6], w[8], w[9], w[10]];
      const det = a[0] * (a[4] * a[8] - a[5] * a[7]) - a[3] * (a[1] * a[8] - a[2] * a[7]) + a[6] * (a[1] * a[5] - a[2] * a[4]);
      for (const prim of j.meshes[n.mesh].primitives) {
        if (prim.mode !== undefined && prim.mode !== 4) continue;
        const pos = acc(prim.attributes.POSITION);
        const uv = prim.attributes.TEXCOORD_0 !== undefined ? acc(prim.attributes.TEXCOORD_0) : null;
        const mi = prim.material ?? -1;
        const base = P.length / 3;
        const nv = pos.out.length / pos.n;
        for (let k = 0; k < nv; k++) {
          const x = pos.out[k * pos.n], y = pos.out[k * pos.n + 1], z = pos.out[k * pos.n + 2];
          P.push(w[0] * x + w[4] * y + w[8] * z + w[12], w[1] * x + w[5] * y + w[9] * z + w[13], w[2] * x + w[6] * y + w[10] * z + w[14]);
          C.push(...colourAt(mi, uv ? uv.out[k * 2] : 0, uv ? uv.out[k * 2 + 1] : 0));
        }
        const idx = prim.indices !== undefined ? acc(prim.indices).out : Float64Array.from({ length: nv }, (_, i) => i);
        for (let t = 0; t < idx.length; t += 3) {
          // The face's own colour: the paint under its middle and half way
          // out to each corner, so a big flat plate is the colour of the
          // plate rather than of whatever is under its four corners.
          if (uv) {
            const us = [0, 1, 2].map((k) => uv.out[idx[t + k] * 2]);
            const vs = [0, 1, 2].map((k) => uv.out[idx[t + k] * 2 + 1]);
            const cu = (us[0] + us[1] + us[2]) / 3, cv = (vs[0] + vs[1] + vs[2]) / 3;
            const acc3 = [0, 0, 0];
            const add = (u, v) => { const c = colourAt(mi, u, v); acc3[0] += c[0]; acc3[1] += c[1]; acc3[2] += c[2]; };
            add(cu, cv);
            for (let k = 0; k < 3; k++) add((cu + us[k]) / 2, (cv + vs[k]) / 2);
            TC.push(acc3[0] / 4, acc3[1] / 4, acc3[2] / 4);
          } else TC.push(...colourAt(mi, 0, 0));
          if (det < 0) T.push(base + idx[t], base + idx[t + 2], base + idx[t + 1]);
          else T.push(base + idx[t], base + idx[t + 1], base + idx[t + 2]);
          TM.push(mi);
          TN.push(ni);
        }
      }
    }
    for (const c of n.children || []) walk(c, w, paths[ni]);
  };
  const I = Float64Array.from([1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1]);
  for (const r of j.scenes[j.scene || 0].nodes) walk(r, I);
  return { P, C, T, TM, TC, TN, paths, names: j.nodes.map((n) => n.name || ''), mats: (j.materials || []).map((m) => m.name) };
}

function bounds(P, T) {
  const lo = [Infinity, Infinity, Infinity], hi = [-Infinity, -Infinity, -Infinity];
  for (const v of T) for (let c = 0; c < 3; c++) {
    lo[c] = Math.min(lo[c], P[v * 3 + c]); hi[c] = Math.max(hi[c], P[v * 3 + c]);
  }
  return { lo, hi };
}

/**
 * One part of a model as a mesh the game can carry: its corners welded where
 * they meet (their colours averaged), then cut down to about `want` faces.
 */
function part(model, tris, want, xf) {
  const key = new Map();
  const pos = [], col = [], cnt = [];
  const idx = [];
  for (const t of tris) {
    // Weighted by its area, so a sliver does not colour a whole plate.
    const pa = [0, 1, 2].map((k) => model.T[t * 3 + k]);
    const e1 = [0, 1, 2].map((c) => model.P[pa[1] * 3 + c] - model.P[pa[0] * 3 + c]);
    const e2 = [0, 1, 2].map((c) => model.P[pa[2] * 3 + c] - model.P[pa[0] * 3 + c]);
    const area = Math.hypot(e1[1] * e2[2] - e1[2] * e2[1], e1[2] * e2[0] - e1[0] * e2[2], e1[0] * e2[1] - e1[1] * e2[0]) + 1e-9;
    for (let k = 0; k < 3; k++) {
      const v = model.T[t * 3 + k];
      const p = xf(model.P[v * 3], model.P[v * 3 + 1], model.P[v * 3 + 2]);
      const kk = `${Math.round(p[0] * 400)},${Math.round(p[1] * 400)},${Math.round(p[2] * 400)}`;
      let i = key.get(kk);
      if (i === undefined) {
        i = pos.length / 3;
        key.set(kk, i);
        pos.push(...p);
        col.push(0, 0, 0);
        cnt.push(0);
      }
      col[i * 3] += model.TC[t * 3] * area; col[i * 3 + 1] += model.TC[t * 3 + 1] * area; col[i * 3 + 2] += model.TC[t * 3 + 2] * area;
      cnt[i] += area;
      idx.push(i);
    }
  }
  for (let i = 0; i < cnt.length; i++) for (let c = 0; c < 3; c++) col[i * 3 + c] /= cnt[i];
  // Faces collapsed to a line by the weld are dropped.
  const clean = [];
  for (let t = 0; t < idx.length; t += 3) {
    const a = idx[t], b = idx[t + 1], c = idx[t + 2];
    if (a !== b && b !== c && a !== c) clean.push(a, b, c);
  }
  const P32 = new Float32Array(pos);
  let I = new Uint32Array(clean);
  if (I.length / 3 > want) {
    // Her small fittings are each a closed run of faces of their own, so
    // nothing is locked at its edges: a bolt head may go to nothing.
    let err = 0.004;
    for (let k = 0; k < 6 && I.length / 3 > want * 1.15; k++, err *= 2.2) {
      [I] = MeshoptSimplifier.simplify(I, P32, 3, want * 3, err, []);
    }
  }
  // Only the corners still used.
  const remap = new Map();
  const P2 = [], C2 = [], I2 = [];
  for (const v of I) {
    let n = remap.get(v);
    if (n === undefined) {
      n = P2.length / 3;
      remap.set(v, n);
      P2.push(P32[v * 3], P32[v * 3 + 1], P32[v * 3 + 2]);
      C2.push(col[v * 3], col[v * 3 + 1], col[v * 3 + 2]);
    }
    I2.push(n);
  }
  return { P: P2, C: C2, I: I2 };
}

/** A part packed: corners at a millimetre-ish over its own box, bytes of colour, and its faces. */
function pack(p) {
  const { lo, hi } = bounds(p.P, Array.from({ length: p.P.length / 3 }, (_, i) => i));
  const n = p.P.length / 3;
  const head = new Float32Array([n, p.I.length, ...lo, ...hi]);
  const q = new Uint16Array(n * 3);
  for (let i = 0; i < n; i++) for (let c = 0; c < 3; c++) {
    const s = hi[c] - lo[c] || 1;
    q[i * 3 + c] = Math.round(((p.P[i * 3 + c] - lo[c]) / s) * 65535);
  }
  const col = Uint8Array.from(p.C, (c) => Math.round(Math.min(1, Math.max(0, c)) * 255));
  const big = n > 65535;
  const ix = big ? Uint32Array.from(p.I) : Uint16Array.from(p.I);
  const parts = [Buffer.from(head.buffer), Buffer.from(q.buffer), Buffer.from(col)];
  // Pad the colour bytes so the faces start on their own boundary.
  const pad = (4 - ((head.byteLength + q.byteLength + col.byteLength) % 4)) % 4;
  parts.push(Buffer.alloc(pad), Buffer.from(ix.buffer));
  console.log(`  ${n} points, ${p.I.length / 3} faces`);
  return Buffer.concat(parts).toString('base64');
}

// PROBE=<model file under assets/models> lists each node's faces and box, and stops.
if (process.env.PROBE) {
  const m = await flatten(path.join(ROOT, 'assets/models', process.env.PROBE));
  const by = new Map();
  for (let t = 0; t < m.T.length / 3; t++) {
    const k = `${m.names[m.TN[t]]} (${m.mats[m.TM[t]]})`;
    if (!by.has(k)) by.set(k, []);
    by.get(k).push(t);
  }
  for (const [k, tris] of by) {
    const b = bounds(m.P, tris.flatMap((t) => [m.T[t * 3], m.T[t * 3 + 1], m.T[t * 3 + 2]]));
    console.log(k.padEnd(60), String(tris.length).padStart(7), b.lo.map((v) => v.toFixed(3)).join(','), '..', b.hi.map((v) => v.toFixed(3)).join(','));
  }
  process.exit(0);
}

const out = [
  '// Generated by build/prepare-vehicles.mjs from the owner\'s models.',
  '// Do not hand-edit -- regenerate from the source assets instead.',
];

// ---- the Sherman -------------------------------------------------------------------
// ONLY=tiger builds the Tiger alone, into its own module, and leaves these be.
const ONLY = process.env.ONLY || '';
if (!ONLY || ONLY === 'sherman') {
  const m = await flatten(path.join(ROOT, 'assets/models/m4a2_sherman-maximum-compressed.glb'));
  console.log('sherman:', m.T.length / 3, 'faces; materials', m.mats.join(', '));
  const all = Array.from({ length: m.T.length / 3 }, (_, i) => i);
  const { lo, hi } = bounds(m.P, m.T);
  console.log('  box', lo.map((v) => v.toFixed(2)), hi.map((v) => v.toFixed(2)));
  // Her long axis is her length: the hull alone, without the gun out over
  // her bow, is 5.92 m, and the gun is what the turret faces down.
  const ext = [hi[0] - lo[0], hi[1] - lo[1], hi[2] - lo[2]];
  const along = ext[0] > ext[2] ? 0 : 2;
  const across = along === 0 ? 2 : 0;
  // Her hull: everything that is not turret.
  // Her turret is its own casting and its own material; the .50 on its roof
  // and the rounds by it go with it, but not the .30 in her bow, which is
  // hers and lower down.
  const tower = new Set(m.mats.map((n, i) => (/Tower/.test(n) ? i : -1)).filter((i) => i >= 0));
  const loose = new Set(m.mats.map((n, i) => (/MG_|Bullet/.test(n) ? i : -1)).filter((i) => i >= 0));
  const towerTris = all.filter((t) => tower.has(m.TM[t]));
  const towerLo = bounds(m.P, towerTris.flatMap((t) => [m.T[t * 3], m.T[t * 3 + 1], m.T[t * 3 + 2]])).lo[1];
  const high = (t) => (m.P[m.T[t * 3] * 3 + 1] + m.P[m.T[t * 3 + 1] * 3 + 1] + m.P[m.T[t * 3 + 2] * 3 + 1]) / 3 > towerLo;
  const isTurret = (t) => tower.has(m.TM[t]) || (loose.has(m.TM[t]) && high(t));
  const hullTris = all.filter((t) => !isTurret(t));
  const turTris = all.filter(isTurret);
  const hb = bounds(m.P, hullTris.flatMap((t) => [m.T[t * 3], m.T[t * 3 + 1], m.T[t * 3 + 2]]));
  const scale = 2.62 / (hb.hi[across] - hb.lo[across]);
  const tb = bounds(m.P, turTris.flatMap((t) => [m.T[t * 3], m.T[t * 3 + 1], m.T[t * 3 + 2]]));
  // Which way is her bow: the gun reaches out past the hull that way.
  const gunFwd = (tb.hi[along] - hb.hi[along]) > (hb.lo[along] - tb.lo[along]) ? 1 : -1;
  const xc = (hb.lo[across] + hb.hi[across]) / 2;
  const zc = (hb.lo[along] + hb.hi[along]) / 2;
  const y0 = hb.lo[1];
  // The turret ring: the middle of the turret casting, which is the turret's
  // own box without the gun reaching forward of it.
  const castTris = turTris.filter((t) => {
    for (let k = 0; k < 3; k++) {
      const v = m.T[t * 3 + k];
      const a = m.P[v * 3 + along];
      if (gunFwd > 0 ? a > tb.lo[along] + (tb.hi[along] - tb.lo[along]) * 0.62 : a < tb.hi[along] - (tb.hi[along] - tb.lo[along]) * 0.62) return false;
    }
    return true;
  });
  const cb = bounds(m.P, castTris.flatMap((t) => [m.T[t * 3], m.T[t * 3 + 1], m.T[t * 3 + 2]]));
  const ringX = (cb.lo[across] + cb.hi[across]) / 2;
  const ringZ = (cb.lo[along] + cb.hi[along]) / 2;
  const ringY = tb.lo[1];
  // +X to starboard, +Y up, +Z to her bow.
  const frame = (ox, oy, oz) => (x, y, z) => {
    const p = [x, y, z];
    const sx = across === 0 ? 1 : -1;
    return [
      (p[across] - ox) * scale * gunFwd * sx * (along === 2 ? 1 : -1),
      (p[1] - oy) * scale,
      (p[along] - oz) * scale * gunFwd,
    ];
  };
  const hullPart = part(m, hullTris, 9000, frame(xc, y0, zc));
  const turPart = part(m, turTris, 4500, frame(ringX, ringY, ringZ));
  const ring = frame(xc, y0, zc)(...(along === 2 ? [ringX, ringY, ringZ] : [ringZ, ringY, ringX]).map((v, i) => v));
  const ringAt = (() => {
    const p = [0, 0, 0];
    p[across] = ringX; p[1] = ringY; p[along] = ringZ;
    return frame(xc, y0, zc)(...p);
  })();
  console.log('  scale', scale.toFixed(4), 'length', ((hb.hi[along] - hb.lo[along]) * scale).toFixed(2),
    'height', ((Math.max(hb.hi[1], tb.hi[1]) - y0) * scale).toFixed(2), 'ring', ringAt.map((v) => v.toFixed(2)), ring && '');
  // The muzzle: the far end of the turret, in the turret's own frame.
  const tp = turPart.P;
  let mz = -Infinity;
  for (let i = 2; i < tp.length; i += 3) mz = Math.max(mz, tp[i]);
  console.log('  hull'); const H = pack(hullPart);
  console.log('  turret'); const Tt = pack(turPart);
  out.push(`export const SHERMAN_HULL = "${H}";`);
  out.push(`export const SHERMAN_TURRET = "${Tt}";`);
  out.push(`export const SHERMAN_RING = [${ringAt.map((v) => +v.toFixed(3)).join(', ')}];`);
  out.push(`export const SHERMAN_MUZZLE = ${+mz.toFixed(3)};`);
}

// ---- the landing craft -------------------------------------------------------------
if (!ONLY || ONLY === 'sherman') {
  const m = await flatten(path.join(ROOT, 'assets/models/LandingCraftTank.glb'));
  console.log('landing craft:', m.T.length / 3, 'faces');
  const all = Array.from({ length: m.T.length / 3 }, (_, i) => i);
  const { lo, hi } = bounds(m.P, m.T);
  console.log('  box', lo.map((v) => v.toFixed(2)), hi.map((v) => v.toFixed(2)));
  const ext = [hi[0] - lo[0], hi[1] - lo[1], hi[2] - lo[2]];
  const along = ext[0] > ext[2] ? 0 : 2;
  const across = along === 0 ? 2 : 0;
  // Twenty-two metres overall, an LCM(8)'s length.
  const LOA = +(process.env.LCM_LOA || 22);
  const scale = LOA / ext[along];
  // Which end is her bow: the ramp end is the low, open one, and her
  // pilothouse stands aft. The higher half is her stern.
  let fwdY = 0, aftY = 0;
  const mid = (lo[along] + hi[along]) / 2;
  for (let v = 0; v < m.P.length / 3; v++) {
    const y = m.P[v * 3 + 1];
    if (m.P[v * 3 + along] > mid) fwdY = Math.max(fwdY, y - lo[1]); else aftY = Math.max(aftY, y - lo[1]);
  }
  const dir = (process.env.LCM_FLIP ? -1 : 1) * (fwdY < aftY ? 1 : -1);
  const xc = (lo[across] + hi[across]) / 2;
  const zc = mid;
  // Her well is her bottom plating in the model, with no double bottom under
  // it: she is floated with it at the waterline, so the sea stays out of it.
  const DRAFT = 0;
  const xf = (x, y, z) => {
    const p = [x, y, z];
    return [
      (p[across] - xc) * scale * dir * (along === 2 ? 1 : -1),
      (p[1] - lo[1]) * scale - DRAFT + 1.0,
      (p[along] - zc) * scale * dir,
    ];
  };
  console.log('  scale', scale.toFixed(4), 'beam', (ext[across] * scale).toFixed(2), 'height', (ext[1] * scale).toFixed(2), 'bow', dir);
  // Her ramp is her bow: everything forward of the hinge across the foot of
  // it, cut free so it can be let go onto the beach. It is drawn up, laid
  // back at the angle the model has it.
  const HINGE = [0, 1.0, +(process.env.LCM_HINGE || 7.45)];
  const zOf = (t) => Math.min(...[0, 1, 2].map((k) => {
    const v = m.T[t * 3 + k];
    return xf(m.P[v * 3], m.P[v * 3 + 1], m.P[v * 3 + 2])[2];
  }));
  const rampTris = all.filter((t) => zOf(t) >= HINGE[2] - 0.05);
  const hullTris = all.filter((t) => zOf(t) < HINGE[2] - 0.05);
  const P = part(m, hullTris, 12000, xf);
  const R = part(m, rampTris, 2500, (x, y, z) => {
    const p = xf(x, y, z);
    return [p[0] - HINGE[0], p[1] - HINGE[1], p[2] - HINGE[2]];
  });
  out.push(`export const LCM_HULL = "${pack(P)}";`);
  out.push(`export const LCM_RAMP = "${pack(R)}";`);
  out.push(`export const LCM_HINGE = [${HINGE.join(', ')}];`);
}

if (!ONLY || ONLY === 'sherman') {
  writeFileSync(OUT, out.join('\n') + '\n');
  console.log('wrote', path.relative(ROOT, OUT));
}

// ---- the Tiger ---------------------------------------------------------------------
// "Tiger I" (https://skfb.ly/pqLs9) by JUSTGAME, under Creative Commons
// Attribution 4.0. The model is drawn a part to a node -- chassis, wheels,
// tracks, turret, gun -- so her turret is the turret and the gun together,
// and everything else is her hull. She is put at her real size by her hull's
// length, 6.316 m without the gun.
if (!ONLY || ONLY === 'tiger') {
  const m = await flatten(path.join(ROOT, 'assets/models/tiger_i-maximum-compressed.glb'));
  console.log('tiger:', m.T.length / 3, 'faces; nodes', [...new Set(m.TN)].map((n) => m.names[n]).join(', '));
  const all = Array.from({ length: m.T.length / 3 }, (_, i) => i);
  const isTurret = (t) => /^(turret|gun)/.test(m.names[m.TN[t]]);
  const hullTris = all.filter((t) => !isTurret(t));
  const turTris = all.filter(isTurret);
  const gunTris = all.filter((t) => /^gun/.test(m.names[m.TN[t]]));
  const vs = (tris) => tris.flatMap((t) => [m.T[t * 3], m.T[t * 3 + 1], m.T[t * 3 + 2]]);
  const hb = bounds(m.P, vs(hullTris));
  const tb = bounds(m.P, vs(turTris.filter((t) => !/^gun/.test(m.names[m.TN[t]]))));
  const gb = bounds(m.P, vs(gunTris));
  console.log('  hull box', hb.lo.map((v) => v.toFixed(2)), hb.hi.map((v) => v.toFixed(2)));
  console.log('  turret box', tb.lo.map((v) => v.toFixed(2)), tb.hi.map((v) => v.toFixed(2)));
  console.log('  gun box', gb.lo.map((v) => v.toFixed(2)), gb.hi.map((v) => v.toFixed(2)));
  const ext = [hb.hi[0] - hb.lo[0], hb.hi[1] - hb.lo[1], hb.hi[2] - hb.lo[2]];
  const along = ext[0] > ext[2] ? 0 : 2;
  const across = along === 0 ? 2 : 0;
  const scale = 6.316 / ext[along];
  // Her bow is the way her gun reaches out past her hull.
  const gunFwd = (gb.hi[along] - hb.hi[along]) > (hb.lo[along] - gb.lo[along]) ? 1 : -1;
  const xc = (hb.lo[across] + hb.hi[across]) / 2;
  const zc = (hb.lo[along] + hb.hi[along]) / 2;
  const y0 = hb.lo[1];
  // The ring: under the middle of the turret's own casting, without its gun.
  const ringX = (tb.lo[across] + tb.hi[across]) / 2;
  const ringZ = (tb.lo[along] + tb.hi[along]) / 2;
  const ringY = tb.lo[1];
  const frame = (ox, oy, oz) => (x, y, z) => {
    const p = [x, y, z];
    const sx = across === 0 ? 1 : -1;
    return [
      (p[across] - ox) * scale * gunFwd * sx * (along === 2 ? 1 : -1),
      (p[1] - oy) * scale,
      (p[along] - oz) * scale * gunFwd,
    ];
  };
  const hullPart = part(m, hullTris, 9000, frame(xc, y0, zc));
  const turPart = part(m, turTris, 4500, frame(ringX, ringY, ringZ));
  const ringAt = (() => {
    const p = [0, 0, 0];
    p[across] = ringX; p[1] = ringY; p[along] = ringZ;
    return frame(xc, y0, zc)(...p);
  })();
  // The gun's trunnions: the back of the gun node, at the height of its bore.
  const trun = (() => {
    const p = [0, 0, 0];
    p[across] = (gb.lo[across] + gb.hi[across]) / 2;
    p[1] = (gb.lo[1] + gb.hi[1]) / 2;
    p[along] = gunFwd > 0 ? gb.lo[along] : gb.hi[along];
    return frame(ringX, ringY, ringZ)(...p);
  })();
  const tp = turPart.P;
  let mz = -Infinity;
  for (let i = 2; i < tp.length; i += 3) mz = Math.max(mz, tp[i]);
  console.log('  scale', scale.toFixed(4), 'width', (ext[across] * scale).toFixed(2),
    'height', ((Math.max(hb.hi[1], tb.hi[1]) - y0) * scale).toFixed(2), 'ring', ringAt.map((v) => v.toFixed(2)),
    'trunnions', trun.map((v) => v.toFixed(2)), 'muzzle', mz.toFixed(2));
  const o = [
    '// Generated by build/prepare-vehicles.mjs (ONLY=tiger) from the owner\'s model:',
    '// "Tiger I" (https://skfb.ly/pqLs9) by JUSTGAME, CC BY 4.0.',
    '// Do not hand-edit -- regenerate from the source asset instead.',
  ];
  console.log('  hull'); o.push(`export const TIGER_HULL = "${pack(hullPart)}";`);
  console.log('  turret'); o.push(`export const TIGER_TURRET = "${pack(turPart)}";`);
  o.push(`export const TIGER_RING = [${ringAt.map((v) => +v.toFixed(3)).join(', ')}];`);
  o.push(`export const TIGER_TRUNNIONS = [${trun.map((v) => +v.toFixed(3)).join(', ')}];`);
  o.push(`export const TIGER_MUZZLE = ${+mz.toFixed(3)};`);
  const TOUT = path.join(ROOT, 'client/js/render/tiger.data.js');
  writeFileSync(TOUT, o.join('\n') + '\n');
  console.log('wrote', path.relative(ROOT, TOUT));
}

// ---- the 8.8 cm Flak 37 --------------------------------------------------------------
// Arkikon's model comes in the three pieces a Flak 37 is: the cruciform
// platform (UnderCarriage), the mounting that trains on it with its shield,
// layers' seats and fuze setter (Mainpart), and the gun in its cradle that
// elevates (Barrel). Built in the model's own frame, which is already the
// game's -- metres, +Y up, the muzzle to +Z -- each piece about the point it
// moves about: the mounting about its pivot, the cradle about its trunnions
// (the pins out of its sides, found below), and the bare length of the tube
// forward of the cradle cut free, so it runs back through it as the gun
// fires.
//
// The model is painted near black; it is given its paints here, by
// material: a grey-olive for the steel, gunmetal for the bright work, a dark
// for the handwheels and gear, and the dials' own picture for its dials.
// Under-faces and the platform near the ground are shaded down a little, as
// the light would leave them.
if (ONLY === 'flak88') {
  const m = await flatten(path.join(ROOT, 'assets/models/88mmflak37-balanced-compressed.glb'));
  const all = Array.from({ length: m.T.length / 3 }, (_, i) => i);
  const node = (t) => m.names[m.TN[t]] || '';
  const mat = (t) => m.mats[m.TM[t]] || '';
  console.log('flak 37:', all.length, 'faces; materials', m.mats.join(', '));
  const PAINTS = {
    Greenmetal: [0.380, 0.392, 0.322],
    Metal: [0.255, 0.268, 0.282],
    ratt: [0.150, 0.152, 0.150],
    svart: [0.060, 0.060, 0.060],
  };
  for (const t of all) {
    const own = PAINTS[mat(t)];
    const v = [0, 1, 2].map((k) => m.T[t * 3 + k]);
    const p = v.map((i) => [m.P[i * 3], m.P[i * 3 + 1], m.P[i * 3 + 2]]);
    const e1 = [0, 1, 2].map((c) => p[1][c] - p[0][c]);
    const e2 = [0, 1, 2].map((c) => p[2][c] - p[0][c]);
    const nx = e1[1] * e2[2] - e1[2] * e2[1], ny = e1[2] * e2[0] - e1[0] * e2[2], nz = e1[0] * e2[1] - e1[1] * e2[0];
    const ln = Math.hypot(nx, ny, nz) || 1;
    const down = Math.max(0, -ny / ln);
    const y = (p[0][1] + p[1][1] + p[2][1]) / 3;
    const k = (1 - 0.30 * down) * (0.80 + 0.20 * Math.min(1, Math.max(0, y / 1.1)));
    const c = own || [m.TC[t * 3], m.TC[t * 3 + 1], m.TC[t * 3 + 2]];
    m.TC[t * 3] = c[0] * k; m.TC[t * 3 + 1] = c[1] * k; m.TC[t * 3 + 2] = c[2] * k;
  }
  // The trunnions: the pins standing out of the cradle's sides, the
  // furthest of the gun from its middle.
  let tz = 0, ty = 0, tn = 0;
  for (const t of all) {
    if (!/^Barrel/.test(node(t))) continue;
    for (let k = 0; k < 3; k++) {
      const i = m.T[t * 3 + k];
      if (Math.abs(m.P[i * 3]) > 0.33) { ty += m.P[i * 3 + 1]; tz += m.P[i * 3 + 2]; tn++; }
    }
  }
  ty /= tn; tz /= tn;
  // The bore's line, off the muzzle.
  let by = 0, bn = 0, mz = -Infinity;
  for (const t of all) {
    if (!/^Barrel/.test(node(t))) continue;
    for (let k = 0; k < 3; k++) {
      const i = m.T[t * 3 + k];
      mz = Math.max(mz, m.P[i * 3 + 2]);
    }
  }
  for (const t of all) {
    if (!/^Barrel/.test(node(t))) continue;
    for (let k = 0; k < 3; k++) {
      const i = m.T[t * 3 + k];
      if (m.P[i * 3 + 2] > mz - 0.1) { by += m.P[i * 3 + 1]; bn++; }
    }
  }
  by /= bn;
  // The tube forward of the cradle: every face of the gun within the
  // tube's radius of the bore and clear of the cradle's front.
  const TUBE_R = 0.14, CRADLE_FRONT = 1.0;
  const isTube = (t) => /^Barrel/.test(node(t)) && [0, 1, 2].every((k) => {
    const i = m.T[t * 3 + k];
    return Math.hypot(m.P[i * 3], m.P[i * 3 + 1] - by) < TUBE_R && m.P[i * 3 + 2] > CRADLE_FRONT;
  });
  const baseTris = all.filter((t) => /^UnderCarriage/.test(node(t)));
  const mountTris = all.filter((t) => /^Mainpart/.test(node(t)));
  const tubeTris = all.filter(isTube);
  const cradleTris = all.filter((t) => /^Barrel/.test(node(t)) && !isTube(t));
  // The pivot: the middle of the platform, at the foot of the mounting.
  const mb = bounds(m.P, mountTris.flatMap((t) => [m.T[t * 3], m.T[t * 3 + 1], m.T[t * 3 + 2]]));
  const ring = [0, mb.lo[1], 0];
  const at = (o) => (x, y, z) => [x - o[0], y - o[1], z - o[2]];
  const trun = [0, ty - ring[1], tz];
  console.log('  ring', ring.map((v) => v.toFixed(3)), 'trunnions', trun.map((v) => v.toFixed(3)),
    'bore', by.toFixed(3), 'muzzle', mz.toFixed(3));
  const o = [
    '// Generated by build/prepare-vehicles.mjs (ONLY=flak88) from the model:',
    '// "88mmFlak37" (https://skfb.ly/S8Ls) by Arkikon, CC BY 4.0.',
    '// Do not hand-edit -- regenerate from the source asset instead.',
  ];
  console.log('  platform'); o.push(`export const FLAK88_BASE = "${pack(part(m, baseTris, 5000, at([0, 0, 0])))}";`);
  console.log('  mounting'); o.push(`export const FLAK88_MOUNT = "${pack(part(m, mountTris, 11000, at(ring)))}";`);
  console.log('  cradle'); o.push(`export const FLAK88_CRADLE = "${pack(part(m, cradleTris, 5000, at([0, ty, tz])))}";`);
  console.log('  tube'); o.push(`export const FLAK88_TUBE = "${pack(part(m, tubeTris, 900, at([0, ty, tz])))}";`);
  o.push(`export const FLAK88_RING = [${ring.map((v) => +v.toFixed(3)).join(', ')}];`);
  o.push(`export const FLAK88_TRUNNIONS = [${trun.map((v) => +v.toFixed(3)).join(', ')}];`);
  // Down the bore from the trunnions, and how far the bore is under them.
  o.push(`export const FLAK88_MUZZLE = ${+(mz - tz).toFixed(3)};`);
  o.push(`export const FLAK88_BORE_Y = ${+(by - ty).toFixed(3)};`);
  const FOUT = path.join(ROOT, 'client/js/render/flak88.data.js');
  writeFileSync(FOUT, o.join('\n') + '\n');
  console.log('wrote', path.relative(ROOT, FOUT));
}

// ---- Schwerer Gustav -------------------------------------------------------------------
if (ONLY === 'gustav') {
  const m = await flatten(path.join(ROOT, 'assets/models/gustav-balanced-compressed.glb'));
  const all = Array.from({ length: m.T.length / 3 }, (_, i) => i);
  const byNode = new Map();
  for (const t of all) { const n = m.TN[t]; if (!byNode.has(n)) byNode.set(n, []); byNode.get(n).push(t); }
  if (process.env.GPROBE) {
    for (const [n, ts] of byNode) {
      const b = bounds(m.P, ts.flatMap((t) => [m.T[t * 3], m.T[t * 3 + 1], m.T[t * 3 + 2]]));
      const c = [0, 0, 0]; for (const t of ts) for (let k = 0; k < 3; k++) c[k] += m.TC[t * 3 + k] / ts.length;
      console.log(n, m.names[n], ts.length, 'lo', b.lo.map((v) => v.toFixed(2)).join(','), 'hi', b.hi.map((v) => v.toFixed(2)).join(','), 'mat', m.mats[m.TM[ts[0]]], 'col', c.map((v) => v.toFixed(2)).join(','));
    }
    process.exit(0);
  }
  if (process.env.GRUNS) {
    // Joined runs of faces per node (points welded at 1e-3), biggest first.
    const key = (i) => `${Math.round(m.P[i * 3] * 1e3)},${Math.round(m.P[i * 3 + 1] * 1e3)},${Math.round(m.P[i * 3 + 2] * 1e3)}`;
    for (const [n, ts] of byNode) {
      if (process.env.GRUNS !== '1' && !process.env.GRUNS.split(',').includes(m.names[n])) continue;
      const par = new Map(); const find = (a) => { while (par.get(a) !== a) { par.set(a, par.get(par.get(a))); a = par.get(a); } return a; };
      const kt = ts.map((t) => [0, 1, 2].map((k) => key(m.T[t * 3 + k])));
      for (const ks of kt) for (const k of ks) if (!par.has(k)) par.set(k, k);
      for (const ks of kt) { par.set(find(ks[1]), find(ks[0])); par.set(find(ks[2]), find(ks[0])); }
      const runs = new Map(); ts.forEach((t, i) => { const r = find(kt[i][0]); if (!runs.has(r)) runs.set(r, []); runs.get(r).push(t); });
      const list = [...runs.values()].sort((a, b) => b.length - a.length);
      console.log('node', m.names[n], ts.length, 'runs', list.length);
      for (const r of list.slice(0, +(process.env.GTOP || 25))) {
        const b = bounds(m.P, r.flatMap((t) => [m.T[t * 3], m.T[t * 3 + 1], m.T[t * 3 + 2]]));
        console.log('  ', r.length, 'x', b.lo[0].toFixed(1), b.hi[0].toFixed(1), 'y', b.lo[1].toFixed(1), b.hi[1].toFixed(1), 'z', b.lo[2].toFixed(1), b.hi[2].toFixed(1));
      }
    }
    process.exit(0);
  }
  // The cut. Model units (K to metres), muzzle toward +z, ground at y 0.5.
  // The trunnions are the discs either side of the cradle (x ±3.3, ±4.8),
  // centred at y 37.15, z -3.35; the bore runs level through y 37.1.
  const K = 0.279;
  const TY = 37.15, TZ = -3.35, GROUND = 0.5;
  const key = (i) => `${Math.round(m.P[i * 3] * 1e3)},${Math.round(m.P[i * 3 + 1] * 1e3)},${Math.round(m.P[i * 3 + 2] * 1e3)}`;
  const runsOf = (ts) => {
    const par = new Map(); const find = (a) => { while (par.get(a) !== a) { par.set(a, par.get(par.get(a))); a = par.get(a); } return a; };
    const kt = ts.map((t) => [0, 1, 2].map((k) => key(m.T[t * 3 + k])));
    for (const ks of kt) for (const k of ks) if (!par.has(k)) par.set(k, k);
    for (const ks of kt) { par.set(find(ks[1]), find(ks[0])); par.set(find(ks[2]), find(ks[0])); }
    const runs = new Map(); ts.forEach((t, i) => { const r = find(kt[i][0]); if (!runs.has(r)) runs.set(r, []); runs.get(r).push(t); });
    return [...runs.values()].map((r) => ({ r, b: bounds(m.P, r.flatMap((t) => [m.T[t * 3], m.T[t * 3 + 1], m.T[t * 3 + 2]])) }));
  };
  const runs = [];
  for (const [n, ts] of byNode) if (m.names[n] !== 'Object_5') runs.push(...runsOf(ts));
  // Off the bore's axis, the furthest point of a run.
  const off = ({ b }) => Math.max(Math.abs(b.lo[0]), Math.abs(b.hi[0]), Math.abs(b.lo[1] - TY), Math.abs(b.hi[1] - TY));
  const SLEEVE = +(process.env.GSLEEVE || 2.5), CRADLE = +(process.env.GCRADLE || 4.4);
  const tube = runs.filter((q) => off(q) <= SLEEVE && q.b.lo[2] >= +(process.env.GTUBEZ || 8));
  const cradle = runs.filter((q) => !tube.includes(q) && off(q) <= CRADLE && q.b.lo[2] >= -26);
  const base = runs.filter((q) => !tube.includes(q) && !cradle.includes(q));
  const faces = (qs) => qs.flatMap((q) => q.r);
  const muzzle = Math.max(...tube.map((q) => q.b.hi[2]));
  console.log('  tube', faces(tube).length, 'cradle', faces(cradle).length, 'base', faces(base).length, 'muzzle', muzzle.toFixed(2));
  const at = (o) => (x, y, z) => [(x - o[0]) * K, (y - o[1]) * K, (z - o[2]) * K];
  if (process.env.GALL) {
    const o = [
      '// Generated by build/prepare-vehicles.mjs (ONLY=gustav) from the model:',
      '// "Gustav" (https://sketchfab.com/3d-models/gustav-830ec297e9364c138a0934983403eba2)',
      '// by Leafia dev. (https://sketchfab.com/Leaf_dev), CC BY 4.0.',
      '// Do not hand-edit -- regenerate from the source asset instead.',
    ];
    o.push(`export const GUSTAV_BASE = "${pack(part(m, faces(base), 22000, at([0, GROUND, 0])))}";`);
    o.push(`export const GUSTAV_CRADLE = "${pack(part(m, faces(cradle), 6000, at([0, TY, TZ])))}";`);
    o.push(`export const GUSTAV_TUBE = "${pack(part(m, faces(tube), 5000, at([0, TY, TZ])))}";`);
    o.push(`export const GUSTAV_TRUNNIONS = [0, ${+((TY - GROUND) * K).toFixed(3)}, ${+(TZ * K).toFixed(3)}];`);
    o.push(`export const GUSTAV_MUZZLE = ${+((muzzle - TZ) * K).toFixed(3)};`);
    writeFileSync(path.join(ROOT, 'client/js/render/gustav.data.js'), o.join('\n') + '\n');
    process.exit(0);
  }
}

// ---- the Type 97 Chi-Ha and the T-34-85 ----------------------------------------------
// Built as the Tiger is: her hull, and her turret with its gun (and whatever
// else rides on it) cut free to train about her ring.
//
// ONLY=chiha: "Type 97 Chi-Ha Shinhoto 47" (https://skfb.ly/pvu7o) by
// 42manako, CC BY 4.0, read from
// assets/models/type_97_chi-ha_shinhoto_47-balanced-compressed.glb. Drawn in
// centimetres, her length along +x with her gun that way; she is put at her
// real length, 5.55 m. Her turret group, the hatches and the gun's mantlet,
// the gun, the Type 97 in the turret's back and the Type 99 on its roof
// train together; the Type 97 in her bow stays with her hull.
//
// ONLY=t34: "T-34-85" (https://skfb.ly/oDyBE) by FlashPoint, CC BY 4.0, read
// from assets/models/t-34-85-balanced-compressed.glb. Drawn in metres, her
// gun down -z. Her turret is the Turret_02 node with gun_09; she turns about
// the turret node's own origin, which is her ring. Each track is drawn twice
// in the model (segment and segment2, the second a frame of its animation),
// so the second is left out.
const SPECS = {
  chiha: {
    file: 'type_97_chi-ha_shinhoto_47-balanced-compressed.glb',
    name: 'CHIHA', credit: '"Type 97 Chi-Ha Shinhoto 47" (https://skfb.ly/pvu7o) by 42manako, CC BY 4.0.',
    fwd: [1, 0, 0], length: 5.55,
    drop: () => false,
    turret: (p) => /\/(turret_|gun_|gun_rot_|cover0|mgun3_|type_99_lmg|detail7_)/.test(p),
    gun: (p) => /\/gun_gun/.test(p),
    ring: (p) => /\/turret_turret/.test(p),
    hullWant: 7000, turWant: 3500,
  },
  t34: {
    file: 't-34-85-balanced-compressed.glb',
    name: 'T34', credit: '"T-34-85" (https://skfb.ly/oDyBE) by FlashPoint, CC BY 4.0.',
    fwd: [0, 0, -1], length: 6.1,
    drop: (p) => /\/segment2/.test(p),
    turret: (p) => /\/(Turret_02|gun_09_Shape)/.test(p),
    gun: (p) => /\/gun_09_Shape/.test(p),
    // The turret node's own origin, in the model's metres.
    pivot: [0, 1.5376, -0.6523],
    hullWant: 10000, turWant: 5000,
  },
};
if (SPECS[ONLY]) {
  const S = SPECS[ONLY];
  const m = await flatten(path.join(ROOT, 'assets/models', S.file));
  const pathOf = (t) => m.paths[m.TN[t]] || '';
  const all = Array.from({ length: m.T.length / 3 }, (_, i) => i).filter((t) => !S.drop(pathOf(t)));
  const vs = (tris) => tris.flatMap((t) => [m.T[t * 3], m.T[t * 3 + 1], m.T[t * 3 + 2]]);
  const turTris = all.filter((t) => S.turret(pathOf(t)));
  const hullTris = all.filter((t) => !S.turret(pathOf(t)));
  const gunTris = all.filter((t) => S.gun(pathOf(t)));
  const f = S.fwd;
  // Across: up x forward, so she is turned, never mirrored (+x her left).
  const L = [1 * f[2] - 0 * f[1], 0 * f[0] - 0 * f[2], 0 * f[1] - 1 * f[0]];
  const dot = (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2];
  const hb = bounds(m.P, vs(hullTris));
  const lo = [], hi = [];
  for (let c = 0; c < 3; c++) { lo.push(hb.lo[c]); hi.push(hb.hi[c]); }
  const longAx = f.findIndex((v) => v !== 0);
  const scale = S.length / (hi[longAx] - lo[longAx]);
  const mid = [(lo[0] + hi[0]) / 2, lo[1], (lo[2] + hi[2]) / 2];
  const frame = (o) => (x, y, z) => {
    const p = [x - o[0], y - o[1], z - o[2]];
    return [dot(p, L) * scale, p[1] * scale, dot(p, f) * scale];
  };
  let pivot = S.pivot;
  if (!pivot) {
    const rb = bounds(m.P, vs(all.filter((t) => S.ring(pathOf(t)))));
    pivot = [(rb.lo[0] + rb.hi[0]) / 2, rb.lo[1], (rb.lo[2] + rb.hi[2]) / 2];
  }
  const hullPart = part(m, hullTris, S.hullWant, frame(mid));
  const turPart = part(m, turTris, S.turWant, frame(pivot));
  const ringAt = frame(mid)(...pivot);
  // The gun's trunnions: the back of the gun, at the height of its bore.
  const gb = bounds(m.P, vs(gunTris));
  const g0 = [0, 1, 2].map((c) => (gb.lo[c] + gb.hi[c]) / 2);
  g0[longAx] = f[longAx] > 0 ? gb.lo[longAx] : gb.hi[longAx];
  const trun = frame(pivot)(...g0);
  let mz = -Infinity;
  for (let i = 2; i < turPart.P.length; i += 3) mz = Math.max(mz, turPart.P[i]);
  let top = -Infinity;
  for (let i = 1; i < hullPart.P.length; i += 3) top = Math.max(top, hullPart.P[i]);
  for (let i = 1; i < turPart.P.length; i += 3) top = Math.max(top, turPart.P[i] + ringAt[1]);
  const wide = (hb.hi[0] - hb.lo[0] + hb.hi[2] - hb.lo[2] - (hi[longAx] - lo[longAx])) * scale;
  console.log(ONLY, 'scale', scale.toFixed(4), 'width', wide.toFixed(2), 'height', top.toFixed(2),
    'ring', ringAt.map((v) => v.toFixed(2)), 'trunnions', trun.map((v) => v.toFixed(2)), 'muzzle', mz.toFixed(2));
  const o = [
    `// Generated by build/prepare-vehicles.mjs (ONLY=${ONLY}) from the model:`,
    `// ${S.credit}`,
    '// Do not hand-edit -- regenerate from the source asset instead.',
  ];
  console.log('  hull'); o.push(`export const ${S.name}_HULL = "${pack(hullPart)}";`);
  console.log('  turret'); o.push(`export const ${S.name}_TURRET = "${pack(turPart)}";`);
  o.push(`export const ${S.name}_RING = [${ringAt.map((v) => +v.toFixed(3)).join(', ')}];`);
  o.push(`export const ${S.name}_TRUNNIONS = [${trun.map((v) => +v.toFixed(3)).join(', ')}];`);
  o.push(`export const ${S.name}_MUZZLE = ${+mz.toFixed(3)};`);
  const OUTF = path.join(ROOT, `client/js/render/${ONLY}.data.js`);
  writeFileSync(OUTF, o.join('\n') + '\n');
  console.log('wrote', path.relative(ROOT, OUTF), (o.join('\n').length / 1024).toFixed(0), 'KiB');
}
