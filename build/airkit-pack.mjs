// An aeroplane made with the kit (build/airkit/), into the game's data:
//
//   python build/airkit/make.py <kind> <work dir>      (Blender as a module: pip install bpy pillow)
//   node build/airkit-pack.mjs <kind> <work dir>
//
// Corners that agree are one point; her skin goes in as a JPEG. Writes
// client/js/render/<kind>Kit.data.js.
import { readFileSync, writeFileSync } from 'node:fs';
import { packTextured } from './plane-sculpt.mjs';

const [, , kind, dir] = process.argv;
const { meta, pieces } = JSON.parse(readFileSync(`${dir}/${kind}-pieces.json`, 'utf8'));
// `scale` in a kind's meta: her script is written smaller or larger than she is
// (the B-25's at nine-tenths), and every length of hers is brought to life size here.
if (meta.scale) {
  const k = meta.scale, by = (v) => (Array.isArray(v) ? v.map(by) : typeof v === 'number' ? +(v * k).toFixed(4) : v);
  const lengths = ['span', 'nose', 'guns', 'exhaust', 'eye', 'bay', 'tips', 'reach', 'cy', 'at', 'R', 'r', 'len', 'muzzle', 'slide', 'tuck'];
  const grow = (o) => { for (const q of lengths) if (q in o) o[q] = by(o[q]); };
  grow(meta);
  for (const q of Object.keys(meta.breaks)) meta.breaks[q] = by(meta.breaks[q]);
  meta.parts.forEach(grow);
  for (const s of Object.values(pieces)) s.P = by(s.P);
  delete meta.scale;
}
const out = {};
let tris = 0, points = 0;
for (const [name, s] of Object.entries(pieces)) {
  const at = new Map(), pc = { P: [], N: [], U: [], G: [], K: [], T: [], fine: true };
  const index = s.G.map((g, i) => {
    const p = s.P[i], n = s.N[i], u = s.K[i] === 255 ? [0, 0] : s.U[i];
    const key = [...p.map((v) => Math.round(v * 1000)), ...n.map((v) => Math.round(v * 40)), ...u.map((v) => Math.round(v * 16384)), g, s.K[i]].join();
    let k = at.get(key);
    if (k === undefined) {
      k = at.size; at.set(key, k);
      pc.P.push(...p); pc.N.push(...n); pc.U.push(...u); pc.G.push(g); pc.K.push(s.K[i]);
    }
    return k;
  });
  for (let i = 0; i < index.length; i += 3) {
    const [a, b, c] = [index[i], index[i + 1], index[i + 2]];
    const same = (x, y) => [0, 1, 2].every((q) => Math.round(pc.P[x * 3 + q] * 1000) === Math.round(pc.P[y * 3 + q] * 1000));
    if (!same(a, b) && !same(b, c) && !same(c, a)) pc.T.push(a, b, c);
  }
  if (at.size > 65535) throw new Error(`${name}: ${at.size} points`);
  out[name] = packTextured(pc);
  if (!name.startsWith('lod')) { tris += pc.T.length / 3; points += at.size; }
}
const jpg = readFileSync(`${dir}/${kind}-skin.jpg`).toString('base64');
const js = `// Written by build/airkit-pack.mjs off the model made by build/airkit/kinds/${kind}.py. Do not edit.
export const PIECES = ${JSON.stringify(out)};
export const META = ${JSON.stringify(meta)};
export const TEXTURE = "data:image/jpeg;base64,${jpg}";
`;
writeFileSync(new URL(`../client/js/render/${kind}Kit.data.js`, import.meta.url), js);
console.log(`${kind}: ${tris} triangles, ${points} points, ${(js.length / 1024).toFixed(0)} KB (skin ${(jpg.length / 1024).toFixed(0)})`);
