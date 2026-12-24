// Pack the street furniture build/town/props.py made for the game.
//   node build/town/pack-props.mjs <props.json>
import { readFileSync, writeFileSync } from 'node:fs';
const all = JSON.parse(readFileSync(process.argv[2]));
const b64 = (a) => Buffer.from(a.buffer, a.byteOffset, a.byteLength).toString('base64');
let out = `// Street furniture and vehicles, modelled for the game in Blender: build/town/props.py.
// Written by build/town/pack-props.mjs. p: positions, 1/500 m, int16 x 3. n: normals, int8 x 3.
// c: colours, their square roots, uint8 x 3. f: corners, uint16 x 3 a face.
export const PROPS = {\n`;
for (const [k, d] of Object.entries(all)) {
  if (d.p.length / 3 > 65535) throw new Error(`${k} has too many points`);
  out += `  ${k}: { p: '${b64(new Int16Array(d.p))}', n: '${b64(new Int8Array(d.n))}', c: '${b64(new Uint8Array(d.c))}', f: '${b64(new Uint16Array(d.f))}' },\n`;
}
writeFileSync(new URL('../../client/js/render/townProps.data.js', import.meta.url), `${out}};\n`);
console.log(Object.keys(all).length, 'pieces', (out.length / 1024).toFixed(0), 'KB');
