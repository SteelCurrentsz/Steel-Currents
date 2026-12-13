// Takes off the lids the Yamato skin (and the Satsuma's, drawn after it)
// lays over her superstructure 25 mm tubs: hull faces lying flat about
// 0.5-1.0 m over a tub's floor, all their corners within 3 m of its seat.
// The tub's floor and walls stay. donotredo ships: only this was asked for.
// node build/skin-drop-lids.mjs client/js/render/yamatoSkin.data.js [--dry]
import fs from 'node:fs';
import path from 'node:path';
import { pathToFileURL } from 'node:url';

const file = process.argv[2];
const dry = process.argv.includes('--dry');
const S = await import(pathToFileURL(path.resolve(file)).href);
const seats = S.GROUPS.filter((g) => /^aa/.test(g.key) && g.seat && g.seat.y >= 13).map((g) => g.seat);
const R = 3.0, LO = 0.5, HI = 1.0;
let text = fs.readFileSync(file, 'utf8');
let dropped = 0;
const out = S.CHUNKS.map((c) => {
  if (S.GROUPS[c.g].key !== 'hull') return c;
  const bytes = Buffer.from(c.b64, 'base64');
  const buf = bytes.buffer.slice(bytes.byteOffset, bytes.byteOffset + bytes.byteLength);
  const nv = c.nv, big = nv > 65535;
  const q = new Uint16Array(buf, 0, nv * 3);
  const idx = big ? new Uint32Array(buf, nv * 14, c.ni) : new Uint16Array(buf, nv * 14, c.ni);
  const P = (i) => [0, 1, 2].map((k) => c.lo[k] + (q[i * 3 + k] / 65535) * (c.hi[k] - c.lo[k]));
  const keep = [];
  for (let t = 0; t < c.ni / 3; t++) {
    const v = [idx[t * 3], idx[t * 3 + 1], idx[t * 3 + 2]];
    const p = v.map(P);
    const cy = (p[0][1] + p[1][1] + p[2][1]) / 3;
    const e1 = [0, 1, 2].map((k) => p[1][k] - p[0][k]), e2 = [0, 1, 2].map((k) => p[2][k] - p[0][k]);
    const n = [e1[1] * e2[2] - e1[2] * e2[1], e1[2] * e2[0] - e1[0] * e2[2], e1[0] * e2[1] - e1[1] * e2[0]];
    const ny = Math.abs(n[1]) / (Math.hypot(...n) || 1);
    const lid = ny > 0.5 && seats.some((s) => cy - s.y >= LO && cy - s.y <= HI &&
      p.every((a) => Math.hypot(a[0] - s.x, a[2] - s.z) <= R));
    if (lid) dropped++; else keep.push(...v);
  }
  if (keep.length === c.ni) return c;
  const ni = keep.length;
  const head = bytes.subarray(0, nv * 14);
  const ix = big ? new Uint32Array(keep) : new Uint16Array(keep);
  const b64 = Buffer.concat([head, Buffer.from(ix.buffer)]).toString('base64');
  return { ...c, ni, b64 };
});
console.log(file, 'lid faces dropped', dropped, 'seats', seats.length);
if (!dry) {
  const m = text.match(/export const CHUNKS = [\s\S]*?;\n/);
  if (!m) throw new Error('no CHUNKS line');
  text = text.replace(m[0], 'export const CHUNKS = ' + JSON.stringify(out) + ';\n');
  fs.writeFileSync(file, text);
}
