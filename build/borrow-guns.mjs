// A gun put on a ship in place of the one her model draws, where her model
// draws its guns too coarsely to be shown close to: the mounting cut off her
// by build/kriss-hull.mjs keeps its place, its height and the way it is
// trained at rest, and its piece is swapped for the same kind of gun as
// another ship's model draws it.
//
//   await borrowGuns('client/js/render/<ship>Hull.data.js', { kind: ['<donor>', '<donor kind>'] })
//
// The donor is any ship whose hull data module carries its guns as pieces
// (`GUNS` or `<NAME>_GUNS`) in the frame of their own mountings -- pivot at
// the origin, foot at y = 0, bore along +Z -- which every one of them does.
// The borrowed piece's reach (how far its muzzles stand out from its pivot)
// and the height of its trunnions over her are written into every mounting
// of that kind on her; and a mounting at her side the model has trained in
// over her deck at rest -- a gun drawn pointing up, its barrels read the
// wrong way -- is trained out over her own side (`retrain: false` keeps the
// rests her own model gave, where they were read right).
import { readFileSync, writeFileSync } from 'node:fs';
import path from 'node:path';
import { pathToFileURL } from 'node:url';
import { ROOT } from './kriss-hull.mjs';

/**
 * A borrowed piece in her own paints: `paint` is [light, dark], two colours
 * as her palette stores them (in light, 0-255, as SATSUMA_GEAR's grey is
 * [0x25, 0x27, 0x2c]). Each painted point of the donor's piece takes the dark
 * where it is darker than half the donor's lightest colour, else the light:
 * so the Alaska's blue-grey and her black come over as the Satsuma's grey
 * and its dark.
 */
export function repaint(piece, paint) {
  if (!paint) return piece;
  const one = (b64) => {
    if (!b64) return b64;
    const b = Buffer.from(b64, 'base64');
    const head = b.readUInt32LE(0);
    if (!(head & 0x40000000) || !(head & 0x80000000)) return b64;
    const nv = head & 0x3fffffff, o = 8 + nv * 9;
    let top = 0;
    const lum = (i) => b[o + i * 3] + b[o + i * 3 + 1] + b[o + i * 3 + 2];
    for (let i = 0; i < nv; i++) top = Math.max(top, lum(i));
    for (let i = 0; i < nv; i++) {
      const c = lum(i) < top / 2 ? paint[1] : paint[0];
      b[o + i * 3] = c[0]; b[o + i * 3 + 1] = c[1]; b[o + i * 3 + 2] = c[2];
    }
    return b.toString('base64');
  };
  return { ...piece, house: one(piece.house), guns: one(piece.guns) };
}

export async function borrowGuns(out, swaps, { paint, retrain = true } = {}) {
  const file = path.isAbsolute(out) ? out : path.join(ROOT, out);
  let src = readFileSync(file, 'utf8');
  const line = (name) => {
    const m = src.match(new RegExp(`^export const ${name} = (.*);$`, 'm'));
    if (!m) throw new Error(`${out} has no ${name}`);
    return JSON.parse(m[1]);
  };
  const GUNS = line('GUNS'), MOUNTS = line('MOUNTS');
  for (const [kind, [donor, dk]] of Object.entries(swaps)) {
    const D = await import(pathToFileURL(path.join(ROOT, `client/js/render/${donor}Hull.data.js`)).href);
    const G = D.GUNS || D[`${donor.toUpperCase()}_GUNS`];
    const M = D.MOUNTS || D[`${donor.toUpperCase()}_MOUNTS`];
    if (!G || !G[dk]) throw new Error(`the ${donor} has no ${dk}`);
    const { each, ...piece } = G[dk];
    GUNS[kind] = { pitch: 0, ...repaint(piece, paint) };
    const reach = (M && M[dk] && M[dk][0] && M[dk][0].reach) ?? +Math.max(...piece.muzzles.map((m) => Math.hypot(m[0], m[2]))).toFixed(2);
    for (const m of MOUNTS[kind] || []) {
      m.reach = reach;
      m.my = +(m.y + piece.trunnion[1]).toFixed(2);
      if (retrain && Math.abs(m.x) > 4 && Math.sign(Math.sin(m.rest)) === Math.sign(m.x) * -1) m.rest = +(Math.sign(m.x) * Math.PI / 2).toFixed(4);
    }
    console.log(`${kind}: the ${donor}'s ${dk}, reach ${reach}`);
  }
  src = src.replace(/^export const GUNS = .*;$/m, () => `export const GUNS = ${JSON.stringify(GUNS)};`)
    .replace(/^export const MOUNTS = .*;$/m, () => `export const MOUNTS = ${JSON.stringify(MOUNTS)};`);
  writeFileSync(file, src);
}

/**
 * Guns put on a ship where her model draws none -- an empty barbette, a bare
 * tub -- each as another ship's model draws it, and seated on her own deck:
 *
 *   await plantGuns('client/js/render/<ship>Hull.data.js',
 *     { kind: { from: ['<donor>', '<donor kind>'], at: [[x, z, rest], ...], r: 1.5 } })
 *
 * Each mounting stands at [x, z], trained to `rest` (radians, 0 ahead), its
 * foot on the middle height of what her height map (SURFACE) finds within `r`
 * metres of it: the top of the barbette, the floor of the tub. Its reach and
 * the height of its trunnions are the donor's.
 */
export async function plantGuns(out, plants, { paint } = {}) {
  const file = path.isAbsolute(out) ? out : path.join(ROOT, out);
  let src = readFileSync(file, 'utf8');
  const line = (name) => {
    const m = src.match(new RegExp(`^export const ${name} = (.*);$`, 'm'));
    if (!m) throw new Error(`${out} has no ${name}`);
    return JSON.parse(m[1]);
  };
  const GUNS = line('GUNS'), MOUNTS = line('MOUNTS'), SURFACE = line('SURFACE');
  const bytes = Buffer.from(SURFACE.b64, 'base64');
  const heightAt = (x, z) => {
    const i = Math.round((x - SURFACE.x0) / SURFACE.step), j = Math.round((z - SURFACE.z0) / SURFACE.step);
    if (i < 0 || j < 0 || i >= SURFACE.nx || j >= SURFACE.nz) return -99;
    return bytes.readInt16LE((j * SURFACE.nx + i) * 2) / 100;
  };
  const seat = (x, z, r) => {
    const hs = [];
    for (let dz = -r; dz <= r + 1e-6; dz += SURFACE.step) {
      for (let dx = -r; dx <= r + 1e-6; dx += SURFACE.step) {
        if (dx * dx + dz * dz > r * r + 1e-6) continue;
        const y = heightAt(x + dx, z + dz);
        if (y > -50) hs.push(y);
      }
    }
    if (!hs.length) throw new Error(`nothing of her under ${x}, ${z}`);
    hs.sort((a, b) => a - b);
    return hs[Math.floor(hs.length / 2)];
  };
  for (const [kind, { from: [donor, dk], at, r = 0.8, lift = 0 }] of Object.entries(plants)) {
    const D = await import(pathToFileURL(path.join(ROOT, `client/js/render/${donor}Hull.data.js`)).href);
    const G = D.GUNS || D[`${donor.toUpperCase()}_GUNS`];
    const M = D.MOUNTS || D[`${donor.toUpperCase()}_MOUNTS`];
    if (!G || !G[dk]) throw new Error(`the ${donor} has no ${dk}`);
    const { each, ...piece } = G[dk];
    GUNS[kind] = { pitch: 0, ...repaint(piece, paint) };
    const reach = (M && M[dk] && M[dk][0] && M[dk][0].reach) ?? +Math.max(...piece.muzzles.map((m) => Math.hypot(m[0], m[2]))).toFixed(2);
    MOUNTS[kind] = at.map(([x, z, rest]) => {
      const y = +(seat(x, z, r) + lift).toFixed(3);
      return { x, z, y, rest: +rest.toFixed(4), reach, my: +(y + piece.trunnion[1]).toFixed(2) };
    });
    console.log(`${kind}: the ${donor}'s ${dk}, ${at.length} planted, reach ${reach}:`, MOUNTS[kind].map((m) => `(${m.x}, ${m.z}) y ${m.y}`).join(' '));
  }
  src = src.replace(/^export const GUNS = .*;$/m, () => `export const GUNS = ${JSON.stringify(GUNS)};`)
    .replace(/^export const MOUNTS = .*;$/m, () => `export const MOUNTS = ${JSON.stringify(MOUNTS)};`);
  writeFileSync(file, src);
}

/**
 * Turn a kind's barrels afresh on a lathe, where the model draws them as a
 * few flat-sided boxes: one round, tapered barrel along each of its bores, in
 * the frame of its cradle -- from `from` metres ahead of the trunnions out to
 * the model's own muzzle -- `r0` round at the breech end and `r1` at the
 * muzzle, with the swell of a muzzle at the end of it, painted `rgb` (a
 * colour as the hull's palette stores it, in light, 0-255). `length`: every
 * barrel that long from its trunnions, where the model draws the same gun at
 * different lengths; `shared`: every mounting of the kind is the one turned
 * piece, where the model's own mountings of it differ only by its slips.
 */
export async function turnBarrels(out, kind, { r0, r1, from = 0.2, rgb, sides = 20, length = 0, shared = false }) {
  const { packPieceCompact } = await import('./sculpt.mjs');
  const file = path.isAbsolute(out) ? out : path.join(ROOT, out);
  let src = readFileSync(file, 'utf8');
  const GUNS = JSON.parse(src.match(/^export const GUNS = (.*);$/m)[1]);
  const g = GUNS[kind];
  if (length) for (const m of g.muzzles) m[2] = length;
  if (shared) g.each = null;
  const P = [], N = [], T = [];
  // The barrel's profile, breech to muzzle: [z along it from 0 to 1, radius].
  const prof = [[0, r0 * 1.12], [0.04, r0 * 1.12], [0.05, r0], [0.35, r0 * 0.93], [0.93, r1], [0.965, r1 * 1.16], [1, r1 * 1.12]];
  for (const m of g.muzzles) {
    const [mx, my, mz] = m;
    const len = mz - from;
    const ring0 = P.length / 3;
    for (const [f, r] of prof) {
      for (let s = 0; s < sides; s++) {
        const a = (s / sides) * Math.PI * 2;
        P.push(mx + Math.cos(a) * r, my + Math.sin(a) * r, from + f * len);
        N.push(Math.cos(a), Math.sin(a), 0);
      }
    }
    for (let k = 0; k + 1 < prof.length; k++) {
      for (let s = 0; s < sides; s++) {
        const a = ring0 + k * sides + s, b = ring0 + k * sides + ((s + 1) % sides);
        const c = a + sides, d = b + sides;
        T.push(a, b, d, a, d, c);
      }
    }
    // Her bore: the muzzle's face, dark inside a ring.
    const face = P.length / 3;
    const end = from + len;
    P.push(mx, my, end); N.push(0, 0, 1);
    const last = ring0 + (prof.length - 1) * sides;
    for (let s = 0; s < sides; s++) T.push(face, last + s, last + ((s + 1) % sides));
  }
  g.guns = packPieceCompact({ P, N, T }, () => rgb).toString('base64');
  src = src.replace(/^export const GUNS = .*;$/m, () => `export const GUNS = ${JSON.stringify(GUNS)};`);
  if (length) {
    const MOUNTS = JSON.parse(src.match(/^export const MOUNTS = (.*);$/m)[1]);
    const reach = Math.max(...g.muzzles.map((m) => Math.hypot(m[0], m[2])));
    for (const m of MOUNTS[kind] || []) m.reach = +reach.toFixed(2);
    src = src.replace(/^export const MOUNTS = .*;$/m, () => `export const MOUNTS = ${JSON.stringify(MOUNTS)};`);
  }
  writeFileSync(file, src);
  console.log(`${kind}: ${g.muzzles.length} barrels turned, ${T.length / 3} triangles`);
}

/**
 * A copy of a kind's piece, as `to`, without the faces `drop(c, ys, rs)`
 * picks (c a face's middle; ys and rs its corners' heights and distances out
 * from the mounting's axis): a mounting off another model without what it
 * stood in there, its tub, say. The copy's mountings are `from`'s that
 * `take(m)` picks, moved over to it.
 */
export function trimPiece(out, from, to, drop, take) {
  const file = path.isAbsolute(out) ? out : path.join(ROOT, out);
  let src = readFileSync(file, 'utf8');
  const GUNS = JSON.parse(src.match(/^export const GUNS = (.*);$/m)[1]);
  const MOUNTS = JSON.parse(src.match(/^export const MOUNTS = (.*);$/m)[1]);
  const b = Buffer.from(GUNS[from].house, 'base64');
  const head = b.readUInt32LE(0), nt = b.readUInt32LE(4), nv = head & 0x3fffffff, painted = (head & 0x80000000) !== 0;
  if (!(head & 0x40000000)) throw new Error(`${from}: not a compact piece`);
  let p = 8;
  const posAt = p; p += nv * 6;
  p += nv * 3;
  if (painted) p += nv * 3;
  p += p % 2;
  const idxAt = p;
  const P = (v, k) => b.readInt16LE(posAt + (v * 3 + k) * 2) / 100;
  const keep = [];
  for (let t = 0; t < nt; t++) {
    const vs = [0, 1, 2].map((e) => b.readUInt16LE(idxAt + (t * 3 + e) * 2));
    const c = [0, 1, 2].map((k) => (P(vs[0], k) + P(vs[1], k) + P(vs[2], k)) / 3);
    const ys = vs.map((v) => P(v, 1)), rs = vs.map((v) => Math.hypot(P(v, 0), P(v, 2)));
    if (!drop(c, ys, rs)) keep.push(...vs);
  }
  const idx = Buffer.from(Uint16Array.from(keep).buffer);
  const house = Buffer.concat([b.subarray(0, 4), Buffer.from(new Uint32Array([keep.length / 3]).buffer), b.subarray(8, idxAt), idx]);
  GUNS[to] = { ...GUNS[from], house: house.toString('base64') };
  MOUNTS[to] = MOUNTS[from].filter(take);
  MOUNTS[from] = MOUNTS[from].filter((m) => !take(m));
  console.log(`${to}: the ${from} without ${nt - keep.length / 3} of its ${nt} faces, ${MOUNTS[to].length} of its mountings`);
  src = src.replace(/^export const GUNS = .*;$/m, () => `export const GUNS = ${JSON.stringify(GUNS)};`)
    .replace(/^export const MOUNTS = .*;$/m, () => `export const MOUNTS = ${JSON.stringify(MOUNTS)};`);
  writeFileSync(file, src);
}
