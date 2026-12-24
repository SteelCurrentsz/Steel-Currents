// A carrier's hull brought to her real beam at the waterline, on her data as it
// was cut and checked: three of the models are drawn far too broad there (the
// Lexington 43 m for 32, the Akagi 36 for 31, the Hornet 29 for 25; bulges the
// first two never had, and the Hornet with her sister's of 1943). Her side is
// drawn in from there up, less and less, to where it meets her gallery deck, so
// nothing over that, no gun and nothing near her centreline moves.
//
// The Lorraine is the other way about: 22.6 m for 26.9. Her sides are carried out
// (`out`), her boats, tubs and lockers moved whole (no broader than `whole`), as
// broaden.mjs does it to her model when she is cut afresh.
//
//   node build/true-beam.mjs <lexington|akagi|hornet|lorraine>
//
// Run once on a hull fresh from her prepare script (it marks the file). Then her
// row in sternGearFits.js (the screws' new places are printed) and hitboxes.
import { readFileSync, writeFileSync } from 'node:fs';

/**
 * `half` her half-breadth as drawn; `from` nothing inside this moves; `by`
 * [height, metres drawn in], straight between: at the top of her boot topping and
 * at her gallery deck, where her plates' edges lie, so no plate has to bend.
 */
export const BEAM = {
  lexington: { half: 21.5, from: 4.5, by: [[0.6, 5.3], [9.6, 0]], screws: [9.68, 4.28] },
  akagi: { half: 18.15, from: 4.5, by: [[0.6, 2.45], [9.2, 0]], screws: [7.95, 4.31] },
  hornet: { half: 14.5, from: 4, by: [[0.6, 1.8], [7.2, 0]], screws: [7.25, 3.3] },
  lorraine: { half: 11.3, from: 4.6, out: 2.15, whole: 2.6, screws: [] },
};
const id = process.argv[2], K = BEAM[id];
if (!K) throw new Error(`no figures for ${id}`);
const inBy = (y) => {
  const b = K.by;
  if (y <= b[0][0]) return b[0][1];
  for (let i = 1; i < b.length; i++) if (y <= b[i][0]) return b[i - 1][1] + ((b[i][1] - b[i - 1][1]) * (y - b[i - 1][0])) / (b[i][0] - b[i - 1][0]);
  return 0;
};
/** How far out what stood at `x`, `y` now is. */
const f = (x, y) => {
  const a = Math.abs(x);
  if (K.out) return a <= K.from ? x : Math.sign(x) * (a + K.out * ((a - K.from) / (K.half - K.from)) ** 1.5);
  return a <= K.from ? x : Math.sign(x) * (a - inBy(y) * (Math.min(1.1, (a - K.from) / (K.half - K.from))) ** 1.5);
};
const path = new URL(`../client/js/render/${id}Hull.data.js`, import.meta.url);
let js = readFileSync(path, 'utf8');
const MARK = '// Her side drawn in to her real beam by build/true-beam.mjs.\n';
if (js.includes(MARK)) throw new Error('she has been done');

// ---- her plating ---------------------------------------------------------------
const at = js.match(/export const (\w*HULL_B64) = "([^"]*)"/);
const buf = Buffer.from(at[2], 'base64');
const BIG = 0x40000000, head = buf.readUInt32LE(0);
if (!(head & BIG)) throw new Error('not the compact form');
const slices = [];
for (let i = 0, p = 4; i < (head & 0x3fffffff); i++) {
  const nv = buf.readUInt32LE(p), nt = buf.readUInt32LE(p + 4); p += head & 0x80000000 ? 12 : 8;
  const P = p, N = p + nv * 6, end = N + nv * 6, I = end + (end % 2);
  slices.push({ nv, nt, P, N, I });
  p = I + nt * 6;
}
// Which way each corner's plates face, all of them that share it and its light:
// before and after, so her plating is lit as it now lies.
const at3 = (P, v) => [0, 1, 2].map((c) => buf.readInt16LE(P + v * 6 + c * 2) / 100);
const key = (s, v) => `${buf.toString('latin1', s.P + v * 6, s.P + v * 6 + 6)}${[0, 1, 2].map((c) => Math.round(buf.readInt8(s.N + v * 3 + c) / 16)).join()}`;
// What is joined to nothing broad goes whole: `whole`.
const rigid = new Map();
if (K.whole) {
  const par = new Map(), find = (a) => { let r = a; while (par.get(r) !== r) r = par.get(r); while (par.get(a) !== r) { const n = par.get(a); par.set(a, r); a = n; } return r; };
  const id = (s, v) => buf.toString('latin1', s.P + v * 6, s.P + v * 6 + 6);
  for (const s of slices) {
    s.id = Array.from({ length: s.nv }, (_, v) => id(s, v));
    for (const k of s.id) if (!par.has(k)) par.set(k, k);
    for (let t = 0; t < s.nt; t++) {
      const v = [0, 1, 2].map((c) => find(s.id[buf.readUInt16LE(s.I + t * 6 + c * 2)]));
      for (const q of [v[1], v[2]]) { const a = find(v[0]), b = find(q); if (a !== b) par.set(b, a); }
    }
  }
  const box = new Map();
  for (const s of slices) for (let v = 0; v < s.nv; v++) {
    const k = find(s.id[v]), q = at3(s.P, v), b = box.get(k);
    if (!b) box.set(k, [q[0], q[0], q[2], q[2]]); else { b[0] = Math.min(b[0], q[0]); b[1] = Math.max(b[1], q[0]); b[2] = Math.min(b[2], q[2]); b[3] = Math.max(b[3], q[2]); }
  }
  let n = 0;
  for (const [k, b] of box) if (b[1] - b[0] > 0.02 && b[1] - b[0] < K.whole && b[3] - b[2] < 12) { const m = (b[0] + b[1]) / 2; rigid.set(k, f(m, 0) - m); n++; }
  for (const k of par.keys()) { const d = rigid.get(find(k)); if (d !== undefined) rigid.set(k, d); }
  console.log(`${box.size} pieces, ${n} of them moved whole`);
}
const drawnIn = (q, k) => {
  const d = k === undefined ? undefined : rigid.get(k);
  return [Math.round((d === undefined ? f(q[0], q[1]) : q[0] + d) * 100) / 100, q[1], q[2]];
};
const face = new Map();
for (const s of slices) {
  s.key = Array.from({ length: s.nv }, (_, v) => key(s, v));
  for (let t = 0; t < s.nt; t++) {
    const v = [0, 1, 2].map((c) => buf.readUInt16LE(s.I + t * 6 + c * 2)), a = v.map((q) => at3(s.P, q)), b = a.map((q, c) => drawnIn(q, s.id && s.id[v[c]]));
    const n = [a, b].flatMap(([A, B, C]) => {
      const u = B.map((q, c) => q - A[c]), w = C.map((q, c) => q - A[c]);
      return [u[1] * w[2] - u[2] * w[1], u[2] * w[0] - u[0] * w[2], u[0] * w[1] - u[1] * w[0]];
    });
    for (const k of v) {
      const e = face.get(s.key[k]);
      if (e) n.forEach((q, c) => { e[c] += q; }); else face.set(s.key[k], n.slice());
    }
  }
}
const unit = (q) => { const l = Math.hypot(...q); return l > 1e-6 ? q.map((c) => c / l) : null; };
let moved = 0;
for (const s of slices) for (let v = 0; v < s.nv; v++) {
  const e = face.get(s.key[v]), a = e && unit(e.slice(0, 3)), b = e && unit(e.slice(3));
  const q = at3(s.P, v), x = drawnIn(q, s.id && s.id[v])[0];
  if (Math.abs(x - q[0]) > 0.004) { moved++; buf.writeInt16LE(Math.round(x * 100), s.P + v * 6); }
  if (!a || !b || a[0] * b[0] + a[1] * b[1] + a[2] * b[2] > 0.99995) continue;
  // The turn that took `a` to `b`, given to the light on her.
  const n = unit([0, 1, 2].map((c) => buf.readInt8(s.N + v * 3 + c)));
  if (!n) continue;
  const k = [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]], cs = a[0] * b[0] + a[1] * b[1] + a[2] * b[2];
  if (cs < 0.2) continue;
  const kn = k[0] * n[0] + k[1] * n[1] + k[2] * n[2];
  const m = [cs * n[0] + k[1] * n[2] - k[2] * n[1] + (k[0] * kn) / (1 + cs), cs * n[1] + k[2] * n[0] - k[0] * n[2] + (k[1] * kn) / (1 + cs), cs * n[2] + k[0] * n[1] - k[1] * n[0] + (k[2] * kn) / (1 + cs)];
  unit(m).forEach((c, d) => buf.writeInt8(Math.round(c * 127), s.N + v * 3 + d));
}
js = js.replace(at[2], () => buf.toString('base64'));

// ---- her lines, which her insides and her armour are laid by ----------------------
const line = js.match(/export const (\w*LINES) = (\{.*\});/);
const L = JSON.parse(line[2]);
const draw = (a, ny, y0, dy) => a.map((w, i) => (w > 0 ? +Math.abs(f(w, y0 + (i % ny) * dy)).toFixed(3) : w));
L.half = draw(L.half, L.ny, L.y0, L.dy);
if (L.inner) L.inner.w = draw(L.inner.w, L.inner.ny, L.inner.y0, L.inner.dy);
js = js.replace(line[2], () => JSON.stringify(L));

// ---- the screws the model draws, and her guns that stand in her side ------------------
const scr = js.match(/export const (\w*SCREWS) = (\[.*\]);/), M = js.match(/export const (\w*MOUNTS) = (\{.*\});/);
const S = JSON.parse(scr[2]);
for (const q of S) q.x = +f(q.x, q.y).toFixed(3);
js = js.replace(scr[2], () => JSON.stringify(S));
const G = JSON.parse(M[2]);
for (const [k, list] of Object.entries(G)) list.forEach((g, i) => {
  const x = +f(g.x, g.y + 1).toFixed(3);
  if (Math.abs(x - g.x) > 0.02) { console.log(`  ${k} ${i}: x ${g.x} -> ${x}`); g.x = x; }
});
js = js.replace(M[2], () => JSON.stringify(G));
if (K.out) {
  // Her cut-out rails and nets, and the grid her decks' heights are read off.
  js = js.replace(/export const (\w*CARDS) = (\[.*\]);/, (m, n, t) => `export const ${n} = ${JSON.stringify(JSON.parse(t).map((c) => {
    const b = Buffer.from(c.b64, 'base64');
    for (let v = 0; v < c.verts; v++) b.writeFloatLE(f(b.readFloatLE(v * 12), 0), v * 12);
    return { ...c, b64: b.toString('base64') };
  }))};`);
  js = js.replace(/export const (\w*SURFACE) = (\{.*\});/, (m, n, t) => {
    const g = JSON.parse(t), was = Buffer.from(g.b64, 'base64'), more = Math.ceil(K.out * 1.4 / g.step), nx = g.nx + 2 * more, x0 = g.x0 - more * g.step;
    const now = Buffer.alloc(nx * g.nz * 2);
    // What stands at `x` now stood where `f` brings it from.
    const from = Array.from({ length: nx }, (_, i) => { const x = x0 + i * g.step; let a = 0, b = Math.abs(x); for (let k = 0; k < 40; k++) { const c = (a + b) / 2; if (f(c, 0) < Math.abs(x)) a = c; else b = c; } return Math.round((Math.sign(x) * b - g.x0) / g.step); });
    for (let z = 0; z < g.nz; z++) for (let i = 0; i < nx; i++) now.writeInt16LE(from[i] < 0 || from[i] >= g.nx ? -9900 : was.readInt16LE((z * g.nx + from[i]) * 2), (z * nx + i) * 2);
    return `export const ${n} = ${JSON.stringify({ ...g, x0, nx, b64: now.toString('base64') })};`;
  });
}
const first = js.indexOf('export const');
js = js.slice(0, first) + MARK + js.slice(first);
writeFileSync(path, js);
console.log(`${id}: ${moved} points drawn in; her screws' places ${K.screws.map((x) => `${x} -> ${f(x, -5.5).toFixed(2)}`).join(', ')}`);
