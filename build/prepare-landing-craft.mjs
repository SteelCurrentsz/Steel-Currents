// Steel Currents: Naval Battles. The models are the game's own, and carry its mark (build/brand.mjs).
//
// The landing craft, made for the game in Blender (build/ships/higgins.py, build/ships/lcm.py), cut for it: the
// hull with everything fast on it as one mesh in slices, painted a point; her ramp in the frame of its hinge,
// lying down; each of her guns in the frame of its pintle; her surface as a height map; her lines, which the sea
// is kept out of.
//
//   python3 build/ships/run.py higgins assets/models/LCVP-blender.glb
//   node build/prepare-landing-craft.mjs higgins
//
// Writes client/js/render/<id>Hull.data.js, which is committed.
import { readFileSync, writeFileSync } from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { heightmap, heightBytes, pack, packPieceCompact } from './sculpt.mjs';
import { PAINTS } from './ships/prepare.mjs';
import { BRAND, NOTICE } from './brand.mjs';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
/** Every hull in the game is floated a metre down (FLOAT_Y in breakers.js): a craft's waterline is put a metre up. */
const LIFT = 1.0;
const CRAFT = {
  // `hinge` is where her ramp turns (y over her waterline), `reach` how long it is, `lean` how her bow frames lean,
  // `droop` how far below level it lies on the sand, `head` where its cables are made fast; `seats` her guns' pintles
  // and the bearing each rests on, `trunnion` how high over its foot each gun lies, `muzzle` its mouth.
  higgins: { src: 'LCVP-blender', name: 'Higgins boat', loa: 10.97, hinge: [0.15, 4.853], reach: 2.25, lean: 1.2185, droop: 0.12, head: [5.591, 2.156],
    seats: [[0.98, 1.42, -3.35, 0.52], [-0.98, 1.42, -3.35, -1.05]], trunnion: 0.19, muzzle: [0, 0.02, 0.7],
    hm: { x0: -1.8, z0: -5.6, step: 0.1, nx: 37, nz: 113 }, lines: { z0: -5.5, dz: 0.25, nz: 45, y0: 0, dy: 0.1, ny: 36 } },
  lcm: { src: 'LCM-8-blender', name: 'Landing Craft Mechanized', loa: 22, hinge: [-0.02, 8.35], reach: 3.62, lean: 0.8025, droop: 0.1, head: [10.05, 2.8], seats: [],
    hm: { x0: -3.4, z0: -11.2, step: 0.1, nx: 69, nz: 225 }, lines: { z0: -11, dz: 0.5, nz: 45, y0: -0.8, dy: 0.1, ny: 48 } },
};
const id = process.argv[2], C_ = CRAFT[id];
if (!C_) throw new Error(`no such craft: ${id}`);

// ---- her model: every triangle by the piece it is in ------------------------------------------------------------
const glb = readFileSync(path.join(ROOT, 'assets/models', `${C_.src}.glb`));
const jl = glb.readUInt32LE(12), j = JSON.parse(glb.subarray(20, 20 + jl).toString()), bin = glb.subarray(20 + jl + 8);
const accessor = (i) => {
  const a = j.accessors[i], v = j.bufferViews[a.bufferView], n = { SCALAR: 1, VEC3: 3 }[a.type];
  const at = bin.byteOffset + (v.byteOffset || 0) + (a.byteOffset || 0), Kind = { 5123: Uint16Array, 5125: Uint32Array, 5126: Float32Array }[a.componentType];
  return new Kind(bin.buffer.slice(at, at + a.count * n * Kind.BYTES_PER_ELEMENT));
};
const pieces = new Map();
for (const n of j.nodes) {
  if (n.mesh === undefined) continue;
  if (n.translation || n.rotation || n.scale || n.matrix) throw new Error(`${n.name} is not in her own frame`);
  const tris = [];
  for (const p of j.meshes[n.mesh].primitives) {
    const P = accessor(p.attributes.POSITION), I = accessor(p.indices), mat = j.materials[p.material].name;
    for (let t = 0; t < I.length; t += 3) tris.push({ mat, q: [0, 1, 2].map((k) => [P[I[t + k] * 3], P[I[t + k] * 3 + 1], P[I[t + k] * 3 + 2]]) });
  }
  pieces.set(n.name, tris);
}
const under = (y) => (q) => q.map(([a, b, c]) => [a, b + y, c]);

// ---- her paint: the Satsuma's, her hull's outside cut along its paint lines ----------------------------------------
const toLin = (c) => (c <= 0.04045 ? c / 12.92 : ((c + 0.055) / 1.055) ** 2.4);
const toByte = (c) => Math.round(255 * Math.min(1, c));
const hexLin = (h) => [(h >> 16) & 255, (h >> 8) & 255, h & 255].map((v) => toLin(v / 255));
const WL = LIFT, BOOT_TOP = LIFT + 0.22;
/** And welded again where neighbouring faces share a point and a colour. */
function weld(m) {
  const map = new Map();
  const P = [], N = [], T = [], C = [];
  for (let i = 0; i < m.T.length; i++) {
    const v = m.T[i];
    const k = `${m.P[v * 3].toFixed(4)},${m.P[v * 3 + 1].toFixed(4)},${m.P[v * 3 + 2].toFixed(4)},`
      + `${m.N[v * 3].toFixed(2)},${m.N[v * 3 + 1].toFixed(2)},${m.N[v * 3 + 2].toFixed(2)},${m.C[v * 3]},${m.C[v * 3 + 1]},${m.C[v * 3 + 2]}`;
    let w = map.get(k);
    if (w === undefined) {
      w = P.length / 3; map.set(k, w);
      P.push(m.P[v * 3], m.P[v * 3 + 1], m.P[v * 3 + 2]);
      N.push(m.N[v * 3], m.N[v * 3 + 1], m.N[v * 3 + 2]);
      C.push(m.C[v * 3], m.C[v * 3 + 1], m.C[v * 3 + 2]);
    }
    T.push(w);
  }
  return { P, N, T, C };
}

const fnorm = (q) => {
  const ux = q[1][0] - q[0][0], uy = q[1][1] - q[0][1], uz = q[1][2] - q[0][2];
  const wx = q[2][0] - q[0][0], wy = q[2][1] - q[0][1], wz = q[2][2] - q[0][2];
  const n = [uy * wz - uz * wy, uz * wx - ux * wz, ux * wy - uy * wx];
  const l = Math.hypot(...n);
  return { n: l ? n.map((v) => v / l) : [0, 1, 0], area: l / 2 };
};
/** A triangle cut along y = h into pieces wholly on either side. */
function cutY(q, h) {
  const side = q.map((p) => p[1] >= h);
  const nUp = side.filter(Boolean).length;
  if (nUp === 0 || nUp === 3) return [q];
  // Rotate so the odd one out is first.
  const odd = side.findIndex((v) => (nUp === 1 ? v : !v));
  const a = q[odd], b = q[(odd + 1) % 3], c = q[(odd + 2) % 3];
  const at = (p, r) => { const u = (h - p[1]) / (r[1] - p[1]); return [p[0] + (r[0] - p[0]) * u, h, p[2] + (r[2] - p[2]) * u]; };
  const ab = at(a, b), ac = at(a, c);
  return [[a, ab, ac], [ab, b, c], [ab, c, ac]];
}
const CREASE = Math.cos((35 * Math.PI) / 180);
/** Pieces as one mesh in her paint, shaded off its own faces. */
function painted(tris) {
  const faces = [];
  for (const { mat, q } of tris) {
    if (mat !== 'hull') { faces.push({ q, col: hexLin(PAINTS[mat] ?? PAINTS.grey) }); continue; }
    for (const q1 of cutY(q, WL)) for (const q2 of cutY(q1, BOOT_TOP)) {
      const cy = (q2[0][1] + q2[1][1] + q2[2][1]) / 3;
      faces.push({ q: q2, col: hexLin(cy < WL ? PAINTS.bottom : cy < BOOT_TOP ? PAINTS.boot : PAINTS.grey) });
    }
  }
  for (const f of faces) Object.assign(f, fnorm(f.q));
  // Her shading: each corner the faces round it that turn less than CREASE from it.
  const key = (p) => `${Math.round(p[0] * 2000)},${Math.round(p[1] * 2000)},${Math.round(p[2] * 2000)}`;
  const round = new Map();
  faces.forEach((f, i) => f.q.forEach((p) => { const k = key(p); if (!round.has(k)) round.set(k, []); round.get(k).push(i); }));
  const P = [], N = [], T = [], C = [];
  for (const f of faces) {
    if (f.area < 1e-10) continue;
    const col = f.col.map(toByte);
    for (const p of f.q) {
      let nx = 0, ny = 0, nz = 0;
      for (const i of round.get(key(p))) {
        const g = faces[i];
        // A face wound the other way (the model's sheets are drawn from both
        // sides) is counted turned round to match.
        const d = g.n[0] * f.n[0] + g.n[1] * f.n[1] + g.n[2] * f.n[2];
        if (Math.abs(d) < CREASE) continue;
        const w = Math.sign(d) * g.area;
        nx += g.n[0] * w; ny += g.n[1] * w; nz += g.n[2] * w;
      }
      const l = Math.hypot(nx, ny, nz) || 1;
      T.push(P.length / 3);
      P.push(...p); N.push(nx / l, ny / l, nz / l); C.push(...col);
    }
  }
  return weld({ P, N, T, C });
}


const loose = /^(Ramp|Gun\d)/;
const hull = painted([...pieces].filter(([n]) => !loose.test(n)).flatMap(([, t]) => t).map(({ mat, q }) => ({ mat, q: under(LIFT)(q) })));
console.log('hull:', hull.T.length / 3, 'triangles,', hull.P.length / 3, 'points');
// What her lines are read off: her plating, without her masts and rails.
const shell = painted([...pieces].filter(([n]) => /^(Hull|Under|Plates)$/.test(n)).flatMap(([, t]) => t).map(({ mat, q }) => ({ mat, q: under(LIFT)(q) })));
const packed = pack(hull, Uint8Array.from(hull.C), new Float32Array(hull.P.length / 3 * 2), { buckets: 12, length: C_.loa, compact: true });
const HM = C_.hm, hm = heightmap(hull, HM);

// Her lines: her half-breadth outside her plating at every station and
// height, cut off her hull -- what the sea is kept out of (see hullPlan in
// breakers.js), her well included: it is dry inside her.
const LINES = (() => {
  const L = { ...C_.lines }, end = C_.loa / 2 - 0.035;
  const half = new Float32Array(L.nz * L.ny);
  const keel = new Float32Array(L.nz).fill(99);
  const deck = new Float32Array(L.nz).fill(-99);
  const { P, T } = shell;
  for (let k = 0; k < L.nz; k++) {
    const z = Math.min(end, Math.max(-end, L.z0 + k * L.dz));
    // Where her plating crosses this station: a segment off every face it cuts.
    const seg = [];
    for (let t = 0; t < T.length; t += 3) {
      const q = [T[t], T[t + 1], T[t + 2]].map((v) => [P[v * 3], P[v * 3 + 1], P[v * 3 + 2]]);
      const pts = [];
      for (let e = 0; e < 3; e++) {
        const a = q[e], b = q[(e + 1) % 3];
        if ((a[2] - z) * (b[2] - z) > 0 || a[2] === b[2]) continue;
        const u = (z - a[2]) / (b[2] - a[2]);
        pts.push([a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u]);
      }
      if (pts.length >= 2) seg.push(pts[0], pts[1]);
    }
    for (const [, y] of seg) { keel[k] = Math.min(keel[k], y); deck[k] = Math.max(deck[k], y); }
    for (let r = 0; r < L.ny; r++) {
      const y = L.y0 + r * L.dy;
      let w = 0;
      for (let s = 0; s < seg.length; s += 2) {
        const [ax, ay] = seg[s], [bx, by] = seg[s + 1];
        if ((ay - y) * (by - y) > 0) continue;
        const x = ay === by ? Math.max(Math.abs(ax), Math.abs(bx)) : Math.abs(ax + (bx - ax) * (y - ay) / (by - ay));
        w = Math.max(w, x);
      }
      half[k * L.ny + r] = w;
    }
  }
  for (let k = L.nz - 2; k >= 0; k--) if (keel[k] > 90) { keel[k] = keel[k + 1]; deck[k] = deck[k + 1]; }
  for (let k = 1; k < L.nz; k++) if (keel[k] > 90) { keel[k] = keel[k - 1]; deck[k] = deck[k - 1]; }
  return { ...L, half: Array.from(half, (v) => +v.toFixed(3)), keel: Array.from(keel, (v) => +v.toFixed(3)), deck: Array.from(deck, (v) => +v.toFixed(3)) };
})();
console.log('lines: keel', Math.min(...LINES.keel).toFixed(2), 'gunwale', Math.min(...LINES.deck).toFixed(2), '..', Math.max(...LINES.deck).toFixed(2));

const piece = (m) => packPieceCompact(m, (i) => [m.C[i * 3], m.C[i * 3 + 1], m.C[i * 3 + 2]]).toString('base64');
// Her ramp, laid down as it lies on the sand: level in the model, turned down by its droop here.
const c = Math.cos(C_.droop), s = Math.sin(C_.droop);
const RAMP = {
  piece: piece(painted(pieces.get('Ramp').map(({ mat, q }) => ({ mat, q: q.map(([a, b, z]) => [a, b * c - z * s, b * s + z * c]) })))),
  hinge: [0, C_.hinge[0] + LIFT, C_.hinge[1]], raise: +(-(C_.lean + C_.droop)).toFixed(4), reach: C_.reach,
  head: [C_.head[0], C_.head[1] + LIFT], lean: C_.lean, droop: C_.droop,
};
const GUNS = C_.seats.map(([x, y, z, rest], i) => ({
  seat: { x, y: y + LIFT, z, rest }, house: piece(painted(pieces.get(`Gun${i}_House`))), guns: piece(painted(pieces.get(`Gun${i}_Gun`))),
  trunnion: [0, C_.trunnion, 0], muzzles: [C_.muzzle],
}));

const UP = id.toUpperCase(), out = path.join(ROOT, `client/js/render/${id}Hull.data.js`);
writeFileSync(out,
  `// ${BRAND}. This model was made for the game and is the game's own.\n// ${NOTICE}\n`
  + `// Generated by build/prepare-landing-craft.mjs from assets/models/${C_.src}.glb.\n// Do not hand-edit -- regenerate from the source assets instead.\n`
  + `export const BRAND = ${JSON.stringify(BRAND)};\n`
  + `export const ${UP}_HULL_B64 = ${JSON.stringify(packed.blob.toString('base64'))};\n`
  + `// Her surface height, in centimetres, every ${HM.step} m.\n`
  + `export const ${UP}_SURFACE = ${JSON.stringify({ ...HM, b64: heightBytes(hm).toString('base64') })};\n`
  + `// Her ramp, in the frame of its hinge, lying down on the sand; and the turn that raises it.\n`
  + `export const ${UP}_RAMP = ${JSON.stringify(RAMP)};\n`
  + (GUNS.length ? `// Her guns, each in the frame of its pintle: what trains and what elevates, and where it stands.\nexport const ${UP}_GUNS = ${JSON.stringify(GUNS)};\n` : '')
  + `// Her lines: her half-breadth at every ${LINES.dy} m of height, ${LINES.dz} m at a time, and her keel and gunwale at each station.\n`
  + `export const ${UP}_LINES = ${JSON.stringify(LINES)};\n`);
console.log('wrote', path.relative(ROOT, out), `${(readFileSync(out).length / 1e6).toFixed(2)} MB`);
