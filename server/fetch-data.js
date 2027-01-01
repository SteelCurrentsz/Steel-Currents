// node server/fetch-data.js: brings in the ships' data that the branch Render deploys from leaves out
// (build/render-branch.sh). The host fetches a branch in one go and gives up when it stalls: at 760 MB it never got
// it down (28 Dec 2026). Here each file comes by itself, several at once, is asked for again if it stalls, and is
// checked against the name git knows it by. Run as the image is built (Dockerfile), and by `npm install` (postinstall in
// package.json), as the Christmas service has no Dockerfile: Render runs it as plain Node. Where there is no list
// the files are all here already, and there is nothing to do.
import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import { fileURLToPath } from 'node:url';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const LIST = path.join(ROOT, 'server/data-files.txt');
const LANES = 6; const TRIES = 12; const STALL = 30000;

const wait = (ms) => new Promise((r) => { setTimeout(r, ms); });
/** The name git gives a file of these bytes. */
const gitName = (data) => crypto.createHash('sha1').update(`blob ${data.length}\0`).update(data).digest('hex');

/** One file's bytes, given up on when nothing more has come for STALL ms. */
async function bytesOf(url) {
  const ctl = new AbortController();
  let timer = setTimeout(() => ctl.abort(), STALL);
  try {
    const res = await fetch(url, { signal: ctl.signal });
    if (!res.ok) {
      const e = new Error(`answered ${res.status}`);
      e.after = Number(res.headers.get('retry-after')) * 1000 || 0;
      await res.body?.cancel();
      throw e;
    }
    const parts = [];
    for await (const part of res.body) {
      clearTimeout(timer); timer = setTimeout(() => ctl.abort(), STALL);
      parts.push(part);
    }
    return Buffer.concat(parts);
  } finally { clearTimeout(timer); }
}

async function bring(base, name, file) {
  const to = path.join(ROOT, file);
  if (fs.existsSync(to) && gitName(fs.readFileSync(to)) === name) return 0;
  for (let go = 1; ; go++) {
    try {
      const data = await bytesOf(base + file);
      if (gitName(data) !== name) throw new Error('came down wrong');
      fs.mkdirSync(path.dirname(to), { recursive: true });
      fs.writeFileSync(to, data);
      return data.length;
    } catch (e) {
      if (go >= TRIES) throw new Error(`${file}: ${e.message}, ${go} times`);
      console.log(`${file}: ${e.message}; again (${go})`);
      await wait(Math.min(120000, Math.max(e.after || 0, 1000 * 2 ** Math.min(go, 6))) * (0.75 + Math.random() / 2));
    }
  }
}

if (fs.existsSync(LIST)) {
  const [base, ...lines] = fs.readFileSync(LIST, 'utf8').trim().split('\n');
  const files = lines.map((l) => [l.slice(0, 40), l.slice(41)]);
  const from = Date.now(); let done = 0; let size = 0; let next = 0;
  await Promise.all(Array.from({ length: LANES }, async () => {
    while (next < files.length) {
      const [name, file] = files[next++];
      const got = await bring(base, name, file); size += got;
      if (++done % 25 === 0) console.log(`${done} of ${files.length} files in, ${Math.round(size / 1e6)} MB`);
    }
  }));
  console.log(`${files.length} data files in, ${Math.round(size / 1e6)} MB, in ${Math.round((Date.now() - from) / 1000)} s`);
}
