// The coast batteries modelled in Blender (build/batteries/), packed for the
// game: assets/models/batteries/<id>.glb -> client/js/render/<id>Battery.data.js.
//
//   npm i --no-save meshoptimizer@0.22 sharp
//   npm i --prefix <dir> meshoptimizer@1.3.0
//   MESHOPT=<dir>/node_modules/meshoptimizer/index.js node build/prepare-batteries.mjs [id ...]
//
// and the tanks (build/tanks/), the same way: assets/models/tanks/<id>.glb, with
// what the game must know of each beside it in <id>.json, -> <id>Tank.data.js.
//
// Each model is a handful of rigid pieces (what stands still, what trains, the
// cradle, the gun) sharing one pair of pictures. Every piece keeps its own
// faces; two coarser cuts of it follow them in the same index, drawn when the
// gun is too far off for the difference to be a pixel (batteryModel.js).
import fs from 'node:fs';
import path from 'node:path';
import { createRequire } from 'node:module';
import { fileURLToPath } from 'node:url';

const require = createRequire(import.meta.url);
const sharp = require('sharp');
// Encoded by the version the game's decoder reads (0.22), simplified by a
// newer one: only from 1.0 on can it join faces across the seams of a picture,
// and a gun of four hundred small plates is all seams.
const { MeshoptEncoder } = require('meshoptimizer');
const { MeshoptSimplifier } = await import(process.env.MESHOPT);
await MeshoptEncoder.ready;
await MeshoptSimplifier.ready;
MeshoptSimplifier.useExperimentalFeatures = true;

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const IDS = ['merville', 'longues', 'katyusha', 'oscarsborg', 'drum', 'todt', 'townsley', 'karl', 'flak88', 'gustav'];
// How far each coarser cut may stand off the true faces, in metres.
const CUTS = [0.012, 0.06];
const COLOUR = 2048, SURFACE = 1024;
// A tank is seen from nearer, and there are many of them.
const TANK_CUTS = [0.004, 0.015, 0.06];
const TANKS = ['sherman', 'tiger', 'chiha', 't34'];
// How far a tank's surface picture stands off her plate from black to white, in metres.
const RELIEF = 0.006;
// How much brighter than its true colour her paint is printed (the game's film curve is dark).
const LIFT = 2.3;

function readGlb(file) {
  const d = fs.readFileSync(file);
  const n = d.readUInt32LE(12);
  const j = JSON.parse(d.subarray(20, 20 + n).toString('utf8'));
  const bin = d.subarray(28 + n);
  const view = (i) => {
    const v = j.bufferViews[i];
    return bin.subarray(v.byteOffset || 0, (v.byteOffset || 0) + v.byteLength);
  };
  const array = (i) => {
    const a = j.accessors[i];
    const T = { 5126: Float32Array, 5125: Uint32Array, 5123: Uint16Array }[a.componentType];
    const w = { SCALAR: 1, VEC2: 2, VEC3: 3 }[a.type];
    const b = view(a.bufferView);
    if (j.bufferViews[a.bufferView].byteStride) throw new Error('interleaved');
    const o = a.byteOffset || 0;
    return new T(Uint8Array.from(b.subarray(o, o + a.count * w * T.BYTES_PER_ELEMENT)).buffer);
  };
  return { j, view, array };
}

/** Its faces told apart by the runs they are joined in: a run number a corner. */
function runs(pos, idx) {
  const at = new Map(), up = [];
  const id = new Uint32Array(pos.length / 3);
  for (let i = 0; i < id.length; i++) {
    const k = `${Math.round(pos[i * 3] * 5e3)},${Math.round(pos[i * 3 + 1] * 5e3)},${Math.round(pos[i * 3 + 2] * 5e3)}`;
    if (!at.has(k)) { at.set(k, up.length); up.push(up.length); }
    id[i] = at.get(k);
  }
  const find = (k) => { while (up[k] !== k) k = up[k] = up[up[k]]; return k; };
  for (let t = 0; t < idx.length; t += 3) {
    const a = find(id[idx[t]]);
    up[find(id[idx[t + 1]])] = a; up[find(id[idx[t + 2]])] = a;
  }
  return id.map((k) => find(k));
}

/** `idx` in two: the faces of the runs `take(points)` picks, and the rest. */
function part(pos, idx, take) {
  const run = runs(pos, idx);
  const pts = new Map();
  run.forEach((r, i) => { if (!pts.has(r)) pts.set(r, []); pts.get(r).push([pos[i * 3], pos[i * 3 + 1], pos[i * 3 + 2]]); });
  const yes = new Map([...pts].map(([r, p]) => [r, take(p)]));
  const a = [], b = [];
  for (let t = 0; t < idx.length; t += 3) (yes.get(run[idx[t]]) ? a : b).push(idx[t], idx[t + 1], idx[t + 2]);
  return [Uint32Array.from(a), Uint32Array.from(b)];
}

const b64 = (u8) => Buffer.from(u8.buffer, u8.byteOffset, u8.byteLength).toString('base64');

/** One rigid piece, packed. */
function pack(src, faces, errs = CUTS) {
  // Only the points these faces use.
  const map = new Map(), from = [];
  const idx = Uint32Array.from(faces, (v) => {
    if (!map.has(v)) { map.set(v, from.length); from.push(v); }
    return map.get(v);
  });
  const nv = from.length;
  const pick = (a, w) => Float32Array.from({ length: nv * w }, (_, i) => a[from[Math.floor(i / w)] * w + (i % w)]);
  const pos = pick(src.pos, 3), nor = pick(src.nor, 3), uv = pick(src.uv, 2);

  const scale = MeshoptSimplifier.getScale(pos, 3);
  const attr = new Float32Array(nv * 5);
  for (let i = 0; i < nv; i++) {
    attr.set(nor.subarray(i * 3, i * 3 + 3), i * 5);
    attr.set(uv.subarray(i * 2, i * 2 + 2), i * 5 + 3);
  }
  const cuts = [idx];
  for (let err of errs) {
    let out;
    do {
      [out] = MeshoptSimplifier.simplifyWithAttributes(idx, pos, 3, attr, 5, [0.04, 0.04, 0.04, 0.2, 0.2],
        null, 0, err / scale, ['Prune', 'Permissive']);
      // Something small is not to go altogether: a track is made of small things.
      err *= 0.7;
    } while (out.length < 36 && idx.length >= 36);
    cuts.push(out);
  }

  // Points in the order they are first drawn, and each cut's faces in the
  // order the card's cache likes (which is also the order they pack best in).
  const [remap] = MeshoptEncoder.reorderMesh(cuts[0], true, false);
  for (const c of cuts.slice(1)) {
    for (let i = 0; i < c.length; i++) c[i] = remap[c[i]];
    const [own] = MeshoptEncoder.reorderMesh(c, true, false);
    const back = new Uint32Array(nv);
    own.forEach((to, i) => { if (to !== 0xffffffff) back[to] = i; });
    for (let i = 0; i < c.length; i++) c[i] = back[c[i]];
  }

  const lo = [0, 1, 2].map((c) => { let m = Infinity; for (let i = c; i < pos.length; i += 3) m = Math.min(m, pos[i]); return m; });
  const hi = [0, 1, 2].map((c) => { let m = -Infinity; for (let i = c; i < pos.length; i += 3) m = Math.max(m, pos[i]); return m; });
  const q = new Uint16Array(nv * 4), t = new Uint16Array(nv * 2), n4 = new Float32Array(nv * 4);
  for (let i = 0; i < nv; i++) {
    const at = remap[i];
    for (let c = 0; c < 3; c++) {
      q[at * 4 + c] = Math.round(((pos[i * 3 + c] - lo[c]) / ((hi[c] - lo[c]) || 1)) * 65535);
      n4[at * 4 + c] = nor[i * 3 + c];
    }
    for (let c = 0; c < 2; c++) t[at * 2 + c] = Math.round(Math.min(1, Math.max(0, uv[i * 2 + c])) * 65535);
  }
  const n8 = MeshoptEncoder.encodeFilterOct(n4, nv, 4, 8);
  const r = (a) => a.map((x) => Math.round(x * 1e5) / 1e5);
  return {
    nv, lo: r(lo), hi: r(hi), n: cuts.map((c) => c.length),
    p: b64(MeshoptEncoder.encodeVertexBuffer(q, nv, 8)),
    o: b64(MeshoptEncoder.encodeVertexBuffer(n8, nv, 4)),
    t: b64(MeshoptEncoder.encodeVertexBuffer(t, nv, 4)),
    i: cuts.map((c) => b64(MeshoptEncoder.encodeIndexBuffer(c, c.length, 4))),
  };
}

for (const id of process.argv.slice(2).length ? process.argv.slice(2) : [...IDS, ...TANKS]) {
  const tank = TANKS.includes(id);
  const from = `assets/models/${tank ? 'tanks' : 'batteries'}/${id}.glb`;
  const { j, view, array } = readGlb(path.join(ROOT, from));
  const parent = {};
  j.nodes.forEach((n) => (n.children || []).forEach((c) => { parent[c] = n.name; }));
  const pieces = {}, seats = {};
  let tris = 0;
  j.nodes.forEach((n, i) => {
    if (n.mesh === undefined) return;
    if (n.rotation || n.scale) throw new Error(`${n.name} is turned or scaled`);
    const at = (n.translation || [0, 0, 0]).map((v) => Math.round(v * 1e5) / 1e5);
    // One piece, many seats: the rockets on their rails (kat_rocket, then
    // kat_rocket_1 and on, the same faces every one).
    const name = n.name.replace(/_\d+$/, '');
    if (pieces[name]) { (seats[name] ||= [pieces[name].at]).push(at); return; }
    const g = j.meshes[n.mesh].primitives[0];
    if (j.meshes[n.mesh].primitives.length > 1) throw new Error(`${name} has two materials`);
    const src = {
      pos: array(g.attributes.POSITION), nor: array(g.attributes.NORMAL), uv: array(g.attributes.TEXCOORD_0),
    };
    const idx = Uint32Array.from(array(g.indices));
    tris += idx.length / 3;
    const put = (key, faces) => { pieces[key] = { at, in: parent[i] || null, ...pack(src, faces, tank ? TANK_CUTS : CUTS) }; };
    if (/^drum_gun/.test(name)) {
      // Her barrel runs back; the buckler round her trunnions and the collar
      // it runs through stay where they are.
      const [stay, run] = part(src.pos, idx, (p) => p.every(([, y, z]) => Math.abs(Math.hypot(y, z) - 0.875) < 0.04)
        || p.every(([, , z]) => z > 0.78 && z < 1.04));
      if (!stay.length || !run.length) throw new Error(`${name}: buckler not found`);
      put(name, run);
      put(name.replace('gun', 'buckler'), stay);
    } else put(name, idx);
  });

  const picture = (i, size, quality) => {
    const im = j.images[i];
    return sharp(view(im.bufferView)).resize(size, size, { kernel: 'lanczos3' }).webp({ quality, effort: 6 }).toBuffer();
  };
  const m = j.materials[0].pbrMetallicRoughness;
  const colour = await picture(j.textures[m.baseColorTexture.index].source ?? 0, tank ? 3072 : COLOUR, 84);
  const surface = await picture(j.textures[m.metallicRoughnessTexture.index].source ?? 1, tank ? 2048 : SURFACE, tank ? 84 : 78);

  const out = path.join(ROOT, `client/js/render/${id}${tank ? 'Tank' : 'Battery'}.data.js`);
  let extra = '';
  if (tank) {
    // Her ring, trunnions, gun and running gear; how big round each wheel is.
    const t = JSON.parse(fs.readFileSync(path.join(ROOT, from.replace('.glb', '.json')), 'utf8'));
    delete t.stage;
    t.many = [...Object.keys(t.seats), ...t.track.links];
    t.reach = Object.fromEntries(Object.keys(t.seats).map((k) => [k, pieces[k].hi[1]]));
    extra = `export const TANK = ${JSON.stringify(t)};\nexport const RELIEF = ${RELIEF};\nexport const LIFT = ${LIFT};\n`;
  }
  const uri = (b) => JSON.stringify(`data:image/webp;base64,${b.toString('base64')}`);
  fs.writeFileSync(out, `// Generated by build/prepare-batteries.mjs from ${from}
// (modelled in Blender for this game, build/${tank ? 'tanks' : 'batteries'}/source/${id}.py).
// Do not hand-edit -- regenerate instead.
export const PIECES = ${JSON.stringify(pieces)};
export const SEATS = ${JSON.stringify(seats)};
export const CUTS = ${JSON.stringify([0, ...(tank ? TANK_CUTS : CUTS)])};
${extra}export const COLOUR = ${uri(colour)};
export const SURFACE = ${uri(surface)};
`);
  console.log(id, tris, 'faces', Object.entries(pieces).map(([k, p]) => `${k} ${p.n.map((x) => x / 3).join('/')}`).join(', '),
    `pictures ${(colour.length / 1e3).toFixed(0)}+${(surface.length / 1e3).toFixed(0)} kB, file ${(fs.statSync(out).size / 1e3).toFixed(0)} kB`);
}
