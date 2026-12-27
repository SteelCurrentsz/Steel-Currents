// The people of the game, packed: what build/people/figure.py wrote of each
// (<who>.fig.json and its two pictures) and the rifle out of build/people/garand.py
// -> client/js/render/people<Who>.data.js.
//
//   MESHOPT=<dir>/node_modules/meshoptimizer/index.js node build/prepare-people.mjs <dir of figures> [who ...]
//
// (meshoptimizer 1.3 thins them; the repo's own encodes what the game's decoder reads.)
// Each is one skin on fifteen bones, with coarser cuts of it for further off. A cut
// has points of its own: it is drawn by the hundred, and points cost more than faces.
import fs from 'node:fs';
import path from 'node:path';
import { createRequire } from 'node:module';
import { fileURLToPath } from 'node:url';

const require = createRequire(import.meta.url);
const sharp = require('sharp');
const { MeshoptEncoder } = require('meshoptimizer');
const { MeshoptSimplifier } = await import(process.env.MESHOPT);
await MeshoptEncoder.ready;
await MeshoptSimplifier.ready;
MeshoptSimplifier.useExperimentalFeatures = true;
const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const [dir, ...only] = process.argv.slice(2);
// Faces of each cut, the pictures' sides (colour, relief) and their quality.
const WHO = {
  soldier: { name: 'Soldier', cuts: [1, 2300, 620, 190], colour: 2048, relief: 1024 },
  man: { name: 'Man', cuts: [1, 1700, 520, 170], colour: 1024, relief: 1024 },
  woman: { name: 'Woman', cuts: [1, 1700, 520, 170], colour: 1024, relief: 1024 },
  airman: { name: 'Airman', cuts: [1, 5000, 1300], colour: 2048, relief: 2048 },
  arms: { name: 'Arms', cuts: [1], colour: 2048, relief: 2048 },
  garand: { name: 'Garand', cuts: [1, 900, 160, 40], colour: 2048, relief: 1024 },
};
const b64 = (a) => Buffer.from(a.buffer, a.byteOffset, a.byteLength).toString('base64');

function cutTo(m, faces) {
  const n = m.pos.length / 3;
  if (faces === 1) return m.idx;
  const w = m.bw ? 15 : 0, stride = 5 + w;
  const attr = new Float32Array(n * stride);
  for (let i = 0; i < n; i++) {
    attr.set(m.nrm.subarray(i * 3, i * 3 + 3), i * stride);
    attr.set(m.uv.subarray(i * 2, i * 2 + 2), i * stride + 3);
    if (w) for (let k = 0; k < 4; k++) attr[i * stride + 5 + m.bi[i * 4 + k]] += m.bw[i * 4 + k];
  }
  const by = [0.25, 0.25, 0.25, 0.8, 0.8, ...Array(w).fill(0.25)];
  const [out, err] = MeshoptSimplifier.simplifyWithAttributes(m.idx, m.pos, 3, attr, stride, by, null, faces * 3, 1, ['Prune', 'Permissive']);
  console.log('   cut', faces, '->', out.length / 3, 'off by', (err * MeshoptSimplifier.getScale(m.pos, 3)).toFixed(4), 'm');
  return out;
}

function pack(m, idx) {
  const [remap, nv] = MeshoptEncoder.reorderMesh(idx = Uint32Array.from(idx), true, false);
  const lo = [0, 1, 2].map((c) => { let v = Infinity; for (let i = c; i < m.pos.length; i += 3) v = Math.min(v, m.pos[i]); return v; });
  const hi = [0, 1, 2].map((c) => { let v = -Infinity; for (let i = c; i < m.pos.length; i += 3) v = Math.max(v, m.pos[i]); return v; });
  const q = new Uint16Array(nv * 4), t = new Uint16Array(nv * 2), n4 = new Float32Array(nv * 4), b = new Uint8Array(nv * 4), w = new Uint8Array(nv * 4);
  remap.forEach((at, i) => {
    if (at === 0xffffffff) return;
    for (let c = 0; c < 3; c++) { q[at * 4 + c] = Math.round((m.pos[i * 3 + c] - lo[c]) / (hi[c] - lo[c]) * 65535); n4[at * 4 + c] = m.nrm[i * 3 + c]; }
    // The fourth number of a place is its zone: what of a civilian takes which of his colours.
    q[at * 4 + 3] = m.zone ? m.zone[i] : 0;
    for (let c = 0; c < 2; c++) t[at * 2 + c] = Math.round(Math.min(1, Math.max(0, m.uv[i * 2 + c])) * 65535);
    if (!m.bw) return;
    let left = 255;
    for (let k = 3; k >= 0; k--) { b[at * 4 + k] = m.bi[i * 4 + k]; w[at * 4 + k] = k ? Math.round(m.bw[i * 4 + k] * 255) : left; left -= w[at * 4 + k]; }
  });
  const r = (a) => a.map((x) => Math.round(x * 1e5) / 1e5);
  return {
    nv, n: idx.length, lo: r(lo), hi: r(hi), p: b64(MeshoptEncoder.encodeVertexBuffer(q, nv, 8)), o: b64(MeshoptEncoder.encodeVertexBuffer(MeshoptEncoder.encodeFilterOct(n4, nv, 4, 8), nv, 4)),
    t: b64(MeshoptEncoder.encodeVertexBuffer(t, nv, 4)), i: b64(MeshoptEncoder.encodeIndexBuffer(idx, idx.length, 4)),
    ...(m.bw && { b: b64(MeshoptEncoder.encodeVertexBuffer(b, nv, 4)), w: b64(MeshoptEncoder.encodeVertexBuffer(w, nv, 4)) }),
  };
}

function rifle(file) {
  const d = fs.readFileSync(file), n = d.readUInt32LE(12), j = JSON.parse(d.subarray(20, 20 + n).toString()), bin = d.subarray(28 + n);
  const view = (i) => bin.subarray(j.bufferViews[i].byteOffset || 0, (j.bufferViews[i].byteOffset || 0) + j.bufferViews[i].byteLength);
  const arr = (i) => { const a = j.accessors[i], T = { 5126: Float32Array, 5125: Uint32Array, 5123: Uint16Array }[a.componentType]; const o = a.byteOffset || 0, l = a.count * { SCALAR: 1, VEC2: 2, VEC3: 3 }[a.type] * T.BYTES_PER_ELEMENT; return new T(Uint8Array.from(view(a.bufferView).subarray(o, o + l)).buffer); };
  const g = j.meshes[0].primitives[0], im = (k) => view(j.images[j.textures[j.materials[0].pbrMetallicRoughness[k].index].source].bufferView);
  return { pos: arr(g.attributes.POSITION), nrm: arr(g.attributes.NORMAL), uv: arr(g.attributes.TEXCOORD_0), idx: Uint32Array.from(arr(g.indices)), pics: [im('baseColorTexture'), im('metallicRoughnessTexture')] };
}

for (const who of only.length ? only : Object.keys(WHO)) {
  const W = WHO[who];
  let m, pics;
  if (who === 'garand') { m = rifle(path.join(ROOT, 'assets/models/people/garand.glb')); pics = m.pics; } else {
    const f = JSON.parse(fs.readFileSync(path.join(dir, `${who}.fig.json`)));
    // Blender counts a picture from its foot, the game from its head.
    m = { pos: Float32Array.from(f.pos), nrm: Float32Array.from(f.nrm), uv: Float32Array.from(f.uv, (v, i) => (i % 2 ? 1 - v : v)), bi: f.bi, bw: f.bw, zone: f.zone.some(Boolean) ? f.zone : null, idx: Uint32Array.from(f.idx), joints: f.joints, bones: f.bones };
    pics = [path.join(dir, `${who}_col.png`), path.join(dir, `${who}_nrm.png`)];
  }
  const cuts = W.cuts.map((n) => pack(m, cutTo(m, n)));
  if (who === 'garand') {
    // Oiled walnut goes red under the game's film curve: its red is held back, and the steel left alone.
    const { data, info } = await sharp(pics[0]).removeAlpha().raw().toBuffer({ resolveWithObject: true });
    for (let i = 0; i < data.length; i += 3) {
      const k = Math.min(1, Math.max(0, (data[i] - data[i + 1] * 1.18) / 16));
      data[i] *= 1 - 0.10 * k; data[i + 1] = Math.min(255, data[i + 1] * (1 + 0.16 * k)); data[i + 2] = Math.min(255, data[i + 2] * (1 + 0.22 * k));
    }
    pics[0] = await sharp(data, { raw: info }).png().toBuffer();
  }
  const colour = await sharp(pics[0]).removeAlpha().resize(W.colour, W.colour, { kernel: 'lanczos3' }).webp({ quality: 86, effort: 6 }).toBuffer();
  const relief = await sharp(pics[1]).removeAlpha().resize(W.relief, W.relief, { kernel: 'lanczos3' }).webp({ quality: 88, effort: 6, smartSubsample: true }).toBuffer();
  const out = path.join(ROOT, `client/js/render/people${W.name}.data.js`), uri = (b) => JSON.stringify(`data:image/webp;base64,${b.toString('base64')}`);
  fs.writeFileSync(out, `// Generated by build/prepare-people.mjs (modelled for this game, build/people/). Do not hand-edit -- regenerate instead.
export const CUTS = ${JSON.stringify(cuts)};
${m.joints ? `export const BONES = ${JSON.stringify(m.bones)};\nexport const JOINTS = ${JSON.stringify(m.joints)};\n` : ''}export const COLOUR = ${uri(colour)};
export const RELIEF = ${uri(relief)};
`);
  console.log(who, cuts.map((c) => `${c.n / 3} faces ${c.nv} points`).join(', '), `pictures ${(colour.length / 1e3) | 0}+${(relief.length / 1e3) | 0} kB, file ${(fs.statSync(out).size / 1e3) | 0} kB`);
}
