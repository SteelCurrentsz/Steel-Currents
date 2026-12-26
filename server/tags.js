// node server/tags.js: works out the content tag of every file the game can ask for and keeps them in
// server/tags.json. Run once as the image is built (Dockerfile), where there is a whole machine to do it: the
// ships' data is over two gigabytes, and a host with a tenth of a processor took minutes over reading it, answering
// nobody. index.js takes a tag from here while the file is still the size it was; without the list it reads the file.
import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import { fileURLToPath } from 'node:url';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const tags = {};
function walk(dir) {
  for (const e of fs.readdirSync(path.join(ROOT, dir), { withFileTypes: true })) {
    const rel = `${dir}/${e.name}`;
    if (e.isDirectory()) { walk(rel); continue; }
    if (!e.isFile()) continue;
    const data = fs.readFileSync(path.join(ROOT, rel));
    tags[rel] = [data.length, crypto.createHash('sha1').update(data).digest('hex').slice(0, 16)];
  }
}
for (const dir of ['client', 'vendor', 'shared']) walk(dir);
fs.writeFileSync(path.join(ROOT, 'server/tags.json'), JSON.stringify(tags));
console.log(`${Object.keys(tags).length} files tagged`);
