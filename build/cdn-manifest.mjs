// Writes build/split/cdn-manifest.json after `node build/standalone.mjs --split`:
// for every packed data file in the split build, the hash of the source it
// was packed from (client/js/render/<name>), and whether its packed strings
// sit beside it as `.data.wasm` (and their tag, `h`).
//
// The split build is published to GitHub Pages (.github/workflows/cdn.yml) as
// the ships' CDN. The server (server/index.js) reads this manifest and sends a
// browser to Pages for a data file only when the hash matches the file it has
// itself: a hull Pages has not caught up with yet is served from Render as
// before, so a deploy is never broken by the CDN running behind it.
import crypto from 'node:crypto';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { binTag } from './pack-data.mjs';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const SPLIT = path.join(ROOT, 'build/split');
const HULLS = path.join(ROOT, 'client/js/render');

export const sourceHash = (buf) => crypto.createHash('sha1').update(buf).digest('hex');

const files = {};
for (const f of fs.readdirSync(SPLIT).filter((n) => /\.data\.js$/.test(n)).sort()) {
  const src = path.join(HULLS, f);
  if (!fs.existsSync(src)) continue;
  const bin = path.join(SPLIT, f.replace(/\.js$/, '.wasm'));
  const has = fs.existsSync(bin);
  files[f] = {
    src: sourceHash(fs.readFileSync(src)),
    bin: has,
    // The tag its module asks for its packed bytes by (pack-data.mjs,
    // binTag), so the offline store keeps them under it.
    // What each weighs, for the loading screen to count by.
    n: [fs.statSync(path.join(SPLIT, f)).size, has ? fs.statSync(bin).size : 0],
    ...(has ? { h: binTag(fs.readFileSync(bin)) } : {}),
  };
}
const version = process.env.GITHUB_SHA || sourceHash(JSON.stringify(files));
fs.writeFileSync(path.join(SPLIT, 'cdn-manifest.json'), JSON.stringify({ version, files }));
console.log(`build/split/cdn-manifest.json — ${Object.keys(files).length} data files`);
