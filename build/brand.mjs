// The game's mark, put inside the models made for it: in the file, never on the
// ship. Nothing of it can be seen on her, and nothing of her shape changes.
//
//   node build/brand.mjs assets/models/<model>.glb client/js/render/<ship>Hull.data.js ...
//   node build/brand.mjs --check <files>          says which carry it, and changes nothing
//
//   * a .glb: its glTF copyright, and `extras` on the file, its scenes and every
//     node, mesh and material of it, so a piece lifted out of it still says whose it is;
//   * a hull's data module: its heading, a BRAND the renderer hangs on the ship
//     (`group.userData.brand`), and the mark written on the end of her hull's own
//     bytes, past the last face, where the game's reader stops short of it and a
//     copy of the bytes brings it along.
//
// Stamping what is stamped already leaves it as it is. build/kriss-hull.mjs stamps
// what it writes for a ship whose description says `brand: true`.
import { readFileSync, writeFileSync } from 'node:fs';
import { pathToFileURL } from 'node:url';

export const BRAND = 'Steel Currents: Naval Battles';
export const NOTICE = `(c) ${BRAND}. Made for the game Steel Currents (steelcurrents.com). All rights reserved; not to be copied, resold or used elsewhere.`;
/** What is written after a hull's last face. */
const TAIL = Buffer.from(`\0${BRAND}\0${NOTICE}\0`, 'utf8');

/** A .glb's bytes with the mark in them. Its geometry and pictures are not touched. */
export function stampGlb(buf) {
  if (buf.readUInt32LE(0) !== 0x46546c67) throw new Error('not a .glb');
  const n = buf.readUInt32LE(12);
  const j = JSON.parse(buf.toString('utf8', 20, 20 + n));
  j.asset.copyright = NOTICE;
  const mark = (o) => { o.extras = { ...(o.extras || {}), brand: BRAND }; };
  mark(j.asset);
  for (const k of ['scenes', 'nodes', 'meshes', 'materials']) for (const o of j[k] || []) mark(o);
  let json = Buffer.from(JSON.stringify(j), 'utf8');
  json = Buffer.concat([json, Buffer.alloc((4 - (json.length % 4)) % 4, 0x20)]);
  const head = Buffer.from(buf.subarray(0, 20));
  const rest = buf.subarray(20 + n);
  head.writeUInt32LE(20 + json.length + rest.length, 8);
  head.writeUInt32LE(json.length, 12);
  return Buffer.concat([head, json, rest]);
}

/** A hull data module's text with the mark in it. */
export function stampData(src) {
  const at = src.indexOf('export const HULL_B64 = "');
  if (at < 0) throw new Error('no hull in it');
  const from = at + 25, to = src.indexOf('"', from);
  const hull = Buffer.from(src.slice(from, to), 'base64');
  if (!hull.subarray(-TAIL.length).equals(TAIL)) src = src.slice(0, from) + Buffer.concat([hull, TAIL]).toString('base64') + src.slice(to);
  if (!src.startsWith(`// ${NOTICE}`)) src = `// ${NOTICE}\n${src}`;
  if (!src.includes('export const BRAND = ')) src = `${src.trimEnd()}\nexport const BRAND = ${JSON.stringify(NOTICE)};\n`;
  return src;
}

/** Whether a file carries the mark everywhere it is put. */
export function branded(file) {
  const buf = readFileSync(file);
  return Buffer.compare(buf, file.endsWith('.glb') ? stampGlb(buf) : Buffer.from(stampData(buf.toString('utf8')))) === 0;
}

if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) {
  const check = process.argv.includes('--check');
  let bad = 0;
  for (const f of process.argv.slice(2).filter((a) => !a.startsWith('--'))) {
    if (check) { const ok = branded(f); if (!ok) bad++; console.log(ok ? 'marked  ' : 'NOT marked', f); continue; }
    const buf = readFileSync(f);
    writeFileSync(f, f.endsWith('.glb') ? stampGlb(buf) : stampData(buf.toString('utf8')));
    console.log('marked', f);
  }
  process.exitCode = bad ? 1 : 0;
}
