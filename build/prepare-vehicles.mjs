// Turn the owner's models of the Landing Craft Mechanized and of two guns into
// what the game draws: each one a few meshes painted a colour a point in the
// model's own paint, cut down to a size a battlefield with a dozen of them on it
// can afford, and put at its real size. (The tanks are models made for the game:
// see build/tanks/.)
//
//   npm i --no-save meshoptimizer@0.22 sharp     (see build/sculpt-source.mjs)
//   SCULPT_TOOLS=<that node_modules> node build/prepare-vehicles.mjs
//
// Reads, as the owner uploaded it:
//   assets/models/LandingCraftTank.glb -- "US Marine Landing Craft Utility"
//     (https://skfb.ly/owIX6) by LM3D, under Creative Commons Attribution
//     4.0, drawn in the game as the Landing Craft Mechanized, and credited on
//     the game's Credits screen.
//
// Writes client/js/render/vehicles.data.js, which is committed, so a fresh
// clone runs without this script.
//
// ONLY=flak88 builds the 8.8 cm Flak 37 alone (client/js/render/flak88.data.js):
// "88mmFlak37" (https://skfb.ly/S8Ls) by Arkikon, CC BY 4.0, read from
// assets/models/88mmflak37-balanced-compressed.glb; and ONLY=gustav Schwerer
// Gustav (client/js/render/gustav.data.js).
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

const ONLY = process.env.ONLY || '';

// ---- the landing craft -------------------------------------------------------------
if (!ONLY || ONLY === 'lcm') {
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
  // The model is drawn half as broad again as any craft of her length was: her
  // breadth is brought to an LCM(8)'s 6.4 m, her well a little less than her
  // sides and her deckhouse, so a tank still has room in it.
  const [W0, W1, WELL, SIDE] = [-2.5, 3, 0.7, 0.637];
  const narrow = (x) => 0.15 + (Math.min(W1, Math.max(W0, x)) - 0.25) * WELL + (Math.min(0, x - W0) + Math.max(0, x - W1)) * SIDE;
  const xf = (x, y, z) => {
    const p = [x, y, z];
    return [
      narrow((p[across] - xc) * scale * dir * (along === 2 ? 1 : -1)),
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

if (!ONLY || ONLY === 'lcm') {
  writeFileSync(OUT, out.join('\n') + '\n');
  console.log('wrote', path.relative(ROOT, OUT));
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
