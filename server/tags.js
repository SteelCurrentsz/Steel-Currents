// node server/tags.js: works out the content tag of every file the game can ask for and keeps them in
// server/tags.json. Run once as the image is built (Dockerfile), where there is a whole machine to do it: the
// ships' data is over two gigabytes, and a host with a tenth of a processor took minutes over reading it, answering
// nobody. index.js takes a tag from here while the file is still the size it was; without the list it reads the file.
import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import zlib from 'node:zlib';
import { promisify } from 'node:util';
import { fileURLToPath } from 'node:url';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const tags = {};
// And a ship's data zipped beside itself (`.gz`), for index.js to hand out as it lies. The loading screen asks for
// every ship there is, and zipping those the CDN has not got again for each captain is minutes of a small host's
// processor, taken from the battles it is running.
const gzip = promisify(zlib.gzip);
const ships = [];
function walk(dir) {
  for (const e of fs.readdirSync(path.join(ROOT, dir), { withFileTypes: true })) {
    const rel = `${dir}/${e.name}`;
    if (e.isDirectory()) { walk(rel); continue; }
    if (!e.isFile()) continue;
    const data = fs.readFileSync(path.join(ROOT, rel));
    if (rel.endsWith('.data.js')) ships.push(rel);
    tags[rel] = [data.length, crypto.createHash('sha1').update(data).digest('hex').slice(0, 16)];
  }
}
for (const dir of ['client', 'vendor', 'shared']) walk(dir);
await Promise.all([0, 1, 2].map(async () => {
  for (let rel = ships.pop(); rel; rel = ships.pop()) {
    fs.writeFileSync(path.join(ROOT, `${rel}.gz`), await gzip(fs.readFileSync(path.join(ROOT, rel)), { level: 6 }));
    tags[rel].push(1);
  }
}));
fs.writeFileSync(path.join(ROOT, 'server/tags.json'), JSON.stringify(tags));
console.log(`${Object.keys(tags).length} files tagged`);
