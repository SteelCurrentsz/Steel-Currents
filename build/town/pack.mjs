// The town's surfaces (see kit.py, tiles.py), packed for the game.
//   node build/town/pack.mjs <dir they were baked into>   ->  client/js/render/town.data.js
//
// Three pictures a surface: its colour with the shade that lies in its joints; its slope and
// depth; and how far it takes the building's own paint, whether it is glass, and how rough.
import fs from 'node:fs';
import path from 'node:path';
import sharp from 'sharp';

const dir = process.argv[2];
const SIZE = Number(process.env.SIZE || 512);
const names = [...fs.readFileSync(new URL('./tiles.py', import.meta.url), 'utf8').matchAll(/\('(\w+)', \w+, '\w*', \d+\)/g)].map((m) => m[1]);
const raw = async (f) => sharp(path.join(dir, f)).ensureAlpha().resize(SIZE, SIZE).raw().toBuffer();
const webp = async (px, quality) => `data:image/webp;base64,${(await sharp(px, { raw: { width: SIZE, height: SIZE, channels: 3 } })
  .webp({ quality, effort: 6, smartSubsample: true }).toBuffer()).toString('base64')}`;

const pics = {}, rects = {};
// The lawns and the yards are the land's own turf and earth (see build/land).
const { LAND_PICS } = await import('../../client/js/render/land.data.js');
const land = async (key, l) => sharp(Buffer.from(LAND_PICS[key].split(',')[1], 'base64'))
  .extract({ left: 0, top: l * 512, width: 512, height: 512 }).resize(SIZE, SIZE).removeAlpha().raw().toBuffer();
const lands = { turf: 1, earth: 4 };
for (const n of names) {
  const [al, nn, mk, ao] = await Promise.all(['albedo', 'normal', 'mask', 'ao'].map((p) => raw(`${n}.${p}.png`)));
  const cut = n.startsWith('hole');
  const A = Buffer.alloc(SIZE * SIZE * 3), B = Buffer.alloc(A.length), C = Buffer.alloc(A.length);
  for (let i = 0, j = 0; i < al.length; i += 4, j += 3) {
    // The shade in the joints, laid on as light: the pictures are in screen shades.
    const s = (ao[i] / 255) ** (1 / 2.2);
    for (let k = 0; k < 3; k++) { A[j + k] = al[i + k] * s; B[j + k] = nn[i + k]; }
    C[j] = cut ? al[i + 3] : mk[i];
    C[j + 1] = mk[i + 1];
    C[j + 2] = mk[i + 2];
  }
  if (n === 'wear') {
    // The noise all the weathering is read off: spread evenly from nought to one, so that a
    // threshold in the shader is a share of the wall.
    const lum = Array.from({ length: SIZE * SIZE }, (_, i) => al[i * 4 + 1] + (i % 97) * 1e-4);
    const order = lum.map((_, i) => i).sort((a, b) => lum[a] - lum[b]);
    order.forEach((i, k) => {
      const v = k / (order.length - 1);
      A.fill(Math.round(255 * (v <= 0.0031308 ? v * 12.92 : 1.055 * v ** (1 / 2.4) - 0.055)), i * 3, i * 3 + 3);
    });
  }
  pics[n] = [await webp(A, 80), await webp(B, 82), await webp(C, 72)];
  rects[n] = JSON.parse(fs.readFileSync(path.join(dir, `${n}.json`))).rects;
}
for (const [n, l] of Object.entries(lands)) {
  const B = await land('groundn', l), C = Buffer.alloc(B.length);
  for (let j = 0; j < B.length; j += 3) { B[j + 2] = 57; C[j] = 0; C[j + 1] = 0; C[j + 2] = 240; }
  names.push(n);
  pics[n] = [await webp(await land('ground', l), 80), await webp(B, 80), await webp(C, 60)];
  rects[n] = [];
}
const out = 'client/js/render/town.data.js';
fs.writeFileSync(out, `// Written by build/town/pack.mjs: what the towns are built of, modelled in Blender for the game.
export const TOWN_PICS = ${JSON.stringify(pics, null, 1)};
`);
// Where each surface's window or door stands in it, for the smoke over it and what is seen through it.
fs.writeFileSync('client/js/render/townLayers.js', `// Written by build/town/pack.mjs: the town's surfaces in their order, and each one's opening (left, right, foot, head).
export const LAYERS = ${JSON.stringify(names)};
export const OPENING = {
${names.filter((n) => rects[n].length).map((n) => `  ${n}: ${JSON.stringify(rects[n][0])},`).join('\n')}
};
`);
const kb = (k) => Object.values(pics).reduce((s, p) => s + p[k].length, 0) / 1024;
console.log(names.length, 'surfaces', kb(0).toFixed(0), kb(1).toFixed(0), kb(2).toFixed(0), 'KB', (fs.statSync(out).size / 1048576).toFixed(2), 'MB');
