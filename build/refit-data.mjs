// Steel Currents: Naval Battles. One kind of a ship's mountings cut afresh into her data module, and nothing else of it touched.
//
//   node build/refit-data.mjs hyuga rocket
//
// Runs her prepare script, takes GUNS and MOUNTS of that kind out of what it writes, and puts them into the module as it
// stood. For a ship whose hull is finished and whose mounting alone is new (build/ships/refit.py does the same for her .glb).
import { execFileSync } from 'node:child_process';
import { copyFileSync, readFileSync, rmSync, writeFileSync } from 'node:fs';
import { fileURLToPath } from 'node:url';

const [id, kind] = process.argv.slice(2);
const file = fileURLToPath(new URL(`../client/js/render/${id}Hull.data.js`, import.meta.url)), kept = `${file}.kept.mjs`, cut = `${file}.cut.mjs`;
const was = readFileSync(file, 'utf8');
copyFileSync(file, kept);
try {
  execFileSync(process.execPath, ['--max-old-space-size=9000', fileURLToPath(new URL(`./prepare-${id}-hull.mjs`, import.meta.url))], { stdio: 'inherit' });
  copyFileSync(file, cut);
  const [a, b] = await Promise.all([import(kept), import(cut)]);
  let out = was;
  for (const k of ['GUNS', 'MOUNTS']) {
    const old = JSON.stringify(a[k][kind]), now = JSON.stringify(b[k][kind]);
    if (!old || !now) throw new Error(`no ${kind} in ${k}`);
    const at = out.indexOf(old, out.indexOf(`export const ${k} = `));
    if (at < 0) throw new Error(`${k}.${kind} is not written as it reads`);
    out = out.slice(0, at) + now + out.slice(at + old.length);
  }
  writeFileSync(file, out);
  console.log(`${id}: ${kind} alone is new, ${was.length} to ${out.length} bytes`);
} catch (e) { writeFileSync(file, was); throw e; } finally { rmSync(kept, { force: true }); rmSync(cut, { force: true }); }
