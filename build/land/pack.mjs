// The land's pictures and plants, packed for the game (see flora.py, ground.py).
//   node build/land/pack.mjs <dir they wrote>   ->  client/js/render/land.data.js
import fs from 'node:fs';
import path from 'node:path';
import sharp from 'sharp';

const dir = process.argv[2];
const at = (f) => path.join(dir, f);
const webp = async (f, quality, opt = {}) => `data:image/webp;base64,${(await sharp(at(f)).webp({ quality, effort: 6, ...opt }).toBuffer()).toString('base64')}`;
const pics = {
  ground: await webp('ground.png', 80),
  groundn: await webp('groundn.png', 82, { smartSubsample: true }),
  far: await webp('far.png', 84, { smartSubsample: true }),
  farn: await webp('farn.png', 82, { smartSubsample: true }),
  leaf: await webp('leaf.png', 84, { smartSubsample: true }),
  leafa: await webp('leafa.png', 80),
};
const meta = JSON.parse(fs.readFileSync(at('meta.json')));
const near = JSON.parse(fs.readFileSync(at('near.json')));
const b64 = (a) => Buffer.from(a.buffer, a.byteOffset, a.byteLength).toString('base64');
const NEAR = {};
for (const [k, m] of Object.entries(near)) {
  const n = m.p.length;
  const s = Math.max(...m.p.flat().map(Math.abs)) / 32767;
  const p = new Int16Array(n * 4), q = new Int8Array(n * 4), uv = new Uint16Array(n * 2), c = new Uint8Array(n * 4);
  m.p.forEach((v, i) => {
    for (let a = 0; a < 3; a++) {
      p[i * 4 + a] = Math.round(v[a] / s);
      q[i * 4 + a] = Math.round(Math.max(-1, Math.min(1, m.n[i][a])) * 127);
      c[i * 4 + a] = Math.round(Math.max(0, Math.min(1, m.c[i][a] / 1.25)) * 255);
    }
    // Bark and stone carry their own colour (alpha 0), foliage its place in the sheet.
    const own = m.uv[i][0] < -0.5;
    c[i * 4 + 3] = own ? 0 : 255;
    uv[i * 2] = own ? 0 : Math.round(m.uv[i][0] * 65535);
    uv[i * 2 + 1] = own ? 0 : Math.round(m.uv[i][1] * 65535);
  });
  NEAR[k] = { s, n, p: b64(p), q: b64(q), uv: b64(uv), c: b64(c), f: b64(new Uint16Array(m.f)) };
}
const out = 'client/js/render/land.data.js';
fs.writeFileSync(out, `// Written by build/land/pack.mjs: the ground's textures, and its plants and rocks.
export const LAND_PICS = ${JSON.stringify(pics, null, 1)};
export const FLORA = ${JSON.stringify({ slots: meta.slots, elev: meta.elev, kinds: meta.kinds })};
export const NEAR = ${JSON.stringify(NEAR)};
`);
for (const [k, v] of Object.entries(pics)) console.log(k, (v.length / 1024).toFixed(0), 'KB');
console.log(out, (fs.statSync(out).size / 1048576).toFixed(2), 'MB');
