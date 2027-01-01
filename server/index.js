// Steel Currents server: static file host for the client plus the WebSocket
// battle service (lobby, matchmaking and one Room per battle).

import http from 'node:http';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import zlib from 'node:zlib';
import crypto from 'node:crypto';
import { WebSocketServer } from 'ws';
import { Room } from './room.js';
import { scoreboard } from '../shared/protocol.js';
import { MAP_PRESETS } from '../shared/world.js';
import { cleanAsk } from '../shared/works.js';
import { SHIP_CLASSES, SHIP_ORDER } from '../shared/ships.js';
import { crewBattle } from './setup.js';
import { OpusCommander, opusWanted } from './opus.js';
import { poolDoctrine } from '../shared/infantry.js';
import { createMultiplayer } from './mp.js';
import { createMarket } from './market.js';
import { handleEvent, eventPage, atTheEnd, isOver, ENDS, WELCOME_TAG } from './event.js';
import { setHitboxes } from '../shared/hitbox.js';
import { HITBOXES } from '../client/js/render/hitboxes.data.js';

// What a round strikes on every ship: see shared/hitbox.js.
setHitboxes(HITBOXES);

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const ROOT = path.resolve(__dirname, '..');
const PORT = Number(process.env.PORT) || 8080;
const HOST = process.env.HOST || '0.0.0.0';

const MIME = {
  '.html': 'text/html; charset=utf-8',
  '.js': 'text/javascript; charset=utf-8',
  '.mjs': 'text/javascript; charset=utf-8',
  '.css': 'text/css; charset=utf-8',
  '.json': 'application/json; charset=utf-8',
  '.png': 'image/png',
  '.jpg': 'image/jpeg',
  '.svg': 'image/svg+xml',
  '.ico': 'image/x-icon',
  '.woff2': 'font/woff2',
  '.txt': 'text/plain; charset=utf-8',
};

// `client/` is the web root; `vendor/`, `shared/` and `server/` are mounted
// alongside it so the browser and the server can import exactly the same
// simulation modules. `server/` is there because the offline build hosts a Room
// inside the tab -- localnet.js imports it, main.js imports localnet, so
// without the mount the client will not boot at all over HTTP.
const MOUNTS = ['vendor', 'shared', 'server'];

function safeResolve(urlPath) {
  const clean = decodeURIComponent(urlPath.split('?')[0]);
  let rel = clean === '/' ? 'client/index.html' : clean.replace(/^\/+/, '');
  const top = rel.split('/')[0];
  if (!MOUNTS.includes(top) && !rel.startsWith('client/')) rel = `client/${rel}`;
  const full = path.resolve(ROOT, rel);
  if (!full.startsWith(ROOT + path.sep)) return null;
  const dir = path.relative(ROOT, full).split(path.sep)[0];
  if (!['client', ...MOUNTS].includes(dir)) return null;
  return full;
}

// The design market (market.js), kept under DATA_DIR.
const market = createMarket({ dir: process.env.DATA_DIR || path.join(ROOT, 'server', 'data') });

const server = http.createServer((req, res) => {
  if (handleEvent(req, res)) return;
  if (req.url.startsWith('/api/market') && market.handle(req, res)) return;
  // Hosting platforms poll this to decide whether the instance is live.
  if (req.url.startsWith('/healthz')) {
    return json(res, 200, { ok: true, rooms: rooms.size, uptime: Math.round(process.uptime()) });
  }
  if (req.url.startsWith('/api/status')) {
    return json(res, 200, {
      name: 'Steel Currents',
      version: '1.25',
      rooms: [...rooms.values()].filter((r) => !r.private).map((r) => r.summary()),
      maps: MAP_PRESETS,
      ships: SHIP_ORDER.map((id) => {
        const c = SHIP_CLASSES[id];
        return { id, name: c.name, type: c.type, typeName: c.typeName, blurb: c.blurb };
      }),
    });
  }
  if (req.url.split('?')[0] === '/sw.js') return serveWorker(req, res);
  if (req.url.split('?')[0] === '/load.json') return serveLoadList(res);
  const away = cdnRedirect(req.url);
  if (away) {
    res.writeHead(302, { Location: away, 'Cache-Control': 'no-cache' });
    return res.end();
  }
  const file = safeResolve(req.url);
  if (!file) return notFound(res);
  serveFile(req, res, file);
});

// Every module the game imports before its first frame, as the page names it.
//
// The client is served as the modules it is written in, a hundred and more of
// them, and a browser finds out what a module imports only once it has that
// module: main.js, then what main.js imports, then what those import, seven
// deep. Every level is another round trip, and on a phone's connection the
// loading screen sat on "Casting off" for all of them. Named in the page, the
// whole tree is asked for at once, alongside main.js itself.
// What a module may import from is read off the whole of it, but a ship's data only off its head: the hulls are
// over two gigabytes, and reading every one before opening the port took a small host nine minutes, till Render
// gave the deploy up (26 Dec 2026). A data file that imports does it in its first lines (a test asks).
const HEAD_BYTES = 64 * 1024;
function sourceOf(file) {
  if (!file.endsWith('.data.js')) return fs.readFileSync(file, 'utf8');
  const fd = fs.openSync(file, 'r');
  try {
    const buf = Buffer.alloc(HEAD_BYTES);
    return buf.toString('utf8', 0, fs.readSync(fd, buf, 0, HEAD_BYTES, 0));
  } finally { fs.closeSync(fd); }
}
const IMPORT = /^\s*(?:import|export)\s[^'"]*?from\s*['"]([^'"]+)['"]|^\s*import\s*['"]([^'"]+)['"]/gm;
function bootModules() {
  const seen = new Set();
  const walk = (file) => {
    if (seen.has(file) || !fs.existsSync(file)) return;
    seen.add(file);
    for (const m of sourceOf(file).matchAll(IMPORT)) {
      const spec = m[1] || m[2];
      if (spec.startsWith('.')) walk(path.resolve(path.dirname(file), spec));
    }
  };
  walk(path.join(ROOT, 'client/js/main.js'));
  // And the battle's own thread, which the page starts by name (see localnet.js).
  walk(path.join(ROOT, 'client/js/simworker.js'));
  return [...seen];
}
const INDEX = path.join(ROOT, 'client/index.html');
const BOOT = bootModules();
const PRELOAD = BOOT.slice(1).map((f) => {
  const rel = path.relative(ROOT, f).split(path.sep).join('/');
  return rel.startsWith('client/') ? rel.slice('client/'.length) : rel;
});
// The page carries the list of modules worked out when this process started,
// so its tag changes with that list as well as with the file.
const PRELOAD_TAG = crypto.createHash('sha1').update(PRELOAD.join('\n')).digest('hex').slice(0, 8);

// Every file the game can ask for, as the page names it: what it imports
// before its first frame, and what it fetches later -- each hull and the
// aircraft -- through `import()`. The service worker (client/sw.js)
// puts all of it away on the device, so a battle can be joined with no
// connection at all once the game has been opened online.
const DYNAMIC = /import\(\s*['"]([^'"]+)['"]\s*\)/g;
function everyModule() {
  const seen = new Set();
  const walk = (file) => {
    if (seen.has(file) || !fs.existsSync(file)) return;
    seen.add(file);
    const src = sourceOf(file);
    for (const m of [...src.matchAll(IMPORT), ...src.matchAll(DYNAMIC)]) {
      const spec = m[1] || m[2];
      if (spec.startsWith('.')) walk(path.resolve(path.dirname(file), spec));
    }
  };
  walk(path.join(ROOT, 'client/js/main.js'));
  // And the battle's own thread, which the page starts by name (see localnet.js).
  walk(path.join(ROOT, 'client/js/simworker.js'));
  return [...seen];
}
function pageName(f) {
  const rel = path.relative(ROOT, f).split(path.sep).join('/');
  return `/${rel.startsWith('client/') ? rel.slice('client/'.length) : rel}`;
}
const LOADING_ART = path.join(ROOT, 'client/img/loading.jpg');
const OFFLINE_FILES = [path.join(ROOT, 'client/css/style.css'), LOADING_ART, ...everyModule()];
// What the worker has to have before it takes over: the page, everything it
// imports before its first frame, and the aircraft, which no battle can be
// joined without. A few megabytes, where the whole list is forty -- and a
// worker that waited for all forty on a weak line never took over at all, so
// nothing was ever kept. The hulls are kept afterwards, behind the game; a
// battle joined before one is in draws her plain (see buildModel).
const SHELL = ['/', ...[path.join(ROOT, 'client/css/style.css'), LOADING_ART, ...BOOT,
  ...OFFLINE_FILES.filter((f) => /Model\.data\.js$/.test(f))].map(pageName)];

// The ships' data from GitHub Pages, the game's free CDN.
//
// A hull is megabytes, and serving every ship to every new captain -- and
// again after every deploy, as the offline store refills -- was nearly all the
// bandwidth Render bills for. .github/workflows/cdn.yml publishes the split
// build to Pages, each data file packed (build/pack-data.mjs) and its packed
// strings beside it as `.data.wasm`, with cdn-manifest.json naming the source
// each was packed from. A browser asking for a data file is sent there when,
// and only when, that source is the very file this server has: a hull changed
// in a deploy Pages has not caught up with is served from here, as before.
//
// The packed module asks for its strings and for unpack.js beside itself. A
// module the offline store hands back is read as if it came from here, so
// those come here too (`/js/render/x.data.wasm`, `/js/render/unpack.js`) and
// are sent on to Pages in the same way -- and the store keeps them under these
// names, so a ship it has put away is still there with no signal.
//
// DATA_CDN sets where the CDN is; DATA_CDN=off serves everything from here.
const DATA_CDN = (process.env.DATA_CDN ?? 'https://steelcurrentsz.github.io/Steel-Currents').replace(/\/+$/, '');
const CDN_ON = DATA_CDN && DATA_CDN !== 'off';
let cdn = null;
async function refreshCdn() {
  try {
    const res = await fetch(`${DATA_CDN}/cdn-manifest.json`, { cache: 'no-store', signal: AbortSignal.timeout(15000) });
    if (!res.ok) return;
    const m = await res.json();
    if (m && m.files && m.version) cdn = m;
  } catch {
    // Pages unreachable: keep what was known, or serve from here.
  }
}
// The first answer about it, waited for before any list is handed out.
let cdnFirst = null;
if (CDN_ON) {
  cdnFirst = refreshCdn();
  // Pages deploys a few minutes after Render does; looked at again until then.
  setInterval(refreshCdn, 2 * 60 * 1000).unref();
}
const DATA_PATH = /^\/js\/render\/([A-Za-z0-9_]+\.data)\.(js|wasm)$/;
// The CDN's entry for a data file, if what it has is what is here.
function cdnEntry(name) {
  const entry = cdn && cdn.files[`${name}.js`];
  if (!entry) return null;
  const file = path.join(ROOT, 'client/js/render', `${name}.js`);
  let st;
  try { st = fs.statSync(file); } catch { return null; }
  return contentTag(file, st) === entry.src.slice(0, 16) ? entry : null;
}
function cdnRedirect(url) {
  if (!CDN_ON || !cdn) return null;
  const at = url.split('?')[0];
  if (at === '/js/render/unpack.js') return `${DATA_CDN}/unpack.js?v=${cdn.version.slice(0, 12)}`;
  const m = DATA_PATH.exec(at);
  if (!m) return null;
  const entry = cdnEntry(m[1]);
  if (!entry || (m[2] === 'wasm' && !entry.bin)) return null;
  return `${DATA_CDN}/${m[1]}.${m[2]}?v=${entry.src.slice(0, 12)}`;
}
// What the offline store has to keep beside the data files sent to Pages: the
// packed strings of each, and unpack.js. The aircraft's go with the shell.
function cdnExtras() {
  const all = [];
  const shell = [];
  if (!CDN_ON || !cdn) return { all, shell };
  for (const f of OFFLINE_FILES) {
    const m = /([A-Za-z0-9_]+\.data)\.js$/.exec(f);
    if (!m || !f.startsWith(path.join(ROOT, 'client/js/render') + path.sep)) continue;
    const entry = cdnEntry(m[1]);
    if (!entry) continue;
    if (!all.length) { all.push('/js/render/unpack.js'); shell.push('/js/render/unpack.js'); }
    if (!entry.bin) continue;
    // Listed with the tag its module asks for them by (`?h=`, see
    // build/pack-data.mjs), so the store keeps them as those bytes.
    const bin = `/js/render/${m[1]}.wasm${typeof entry.h === 'string' ? `?h=${entry.h}` : ''}`;
    all.push(bin);
    if (/Model\.data$/.test(m[1])) shell.push(bin);
  }
  return { all, shell };
}

// How many bytes a file is as the browser counts it, for the loading screen
// (client/js/loadgate.js). One on the CDN is as the manifest says; a manifest
// from before it said is guessed at, and put right when the file is in.
function bytesOf(file) {
  const size = fs.statSync(file).size;
  const m = /([A-Za-z0-9_]+\.data)\.js$/.exec(file);
  const entry = m && cdnEntry(m[1]);
  if (!entry) return [size, 0];
  if (entry.n) return entry.n;
  return entry.bin ? [6000, Math.round(size * 0.36)] : [Math.round(size * 0.5), 0];
}
/** Every file the worker keeps: `[name, bytes, tag of what is in it]`. */
function inventory() {
  const extra = cdnExtras();
  const by = new Map();
  const list = [['/', fs.statSync(INDEX).size, tagOf(INDEX, fs.statSync(INDEX))]];
  for (const f of OFFLINE_FILES) {
    const [n, bin] = bytesOf(f);
    const name = pageName(f);
    const entry = /\.data\.js$/.test(f) && cdnEntry(path.basename(f, '.js'));
    // Packed for the CDN it is another file than the one it was packed from.
    const tag = contentTag(f, fs.statSync(f));
    list.push([name, n, entry ? `${tag}-${entry.h || 'p'}` : tag]);
    if (bin) by.set(name.replace(/\.js$/, '.wasm'), bin);
  }
  for (const f of extra.all) list.push([f, by.get(f.split('?')[0]) || 6000, null]);
  return { list, extra };
}
// The same for a page with no worker (the loading screen fetches it into the
// browser's own cache): each file named just as the module that wants it asks.
async function serveLoadList(res) {
  await Promise.all([tagEverything(), cdnFirst]);
  const { list } = inventory();
  const files = list.filter(([f]) => f !== '/').map(([f, n]) => {
    const beside = /^\/js\/render\/([A-Za-z0-9_]+\.data\.wasm\?.*|unpack\.js)$/.exec(f);
    return [beside ? `${DATA_CDN}/${beside[1]}` : f, n];
  });
  const version = crypto.createHash('sha1').update(JSON.stringify(list)).digest('hex').slice(0, 12);
  json(res, 200, { version, wait: waitForShips(), files });
}
// With the CDN out of reach every hull would come from here, over two
// gigabytes a captain: the game is entered at once then, as it used to be.
const waitForShips = () => !CDN_ON || !!cdn;

async function serveWorker(req, res) {
  await Promise.all([tagEverything(), cdnFirst]);
  let tags;
  let body;
  try {
    tags = [INDEX, ...OFFLINE_FILES].map((f) => tagOf(f, fs.statSync(f))).join('');
    body = fs.readFileSync(path.join(ROOT, 'client/sw.js'), 'utf8');
  } catch {
    return notFound(res);
  }
  const { list, extra } = inventory();
  const version = crypto.createHash('sha1').update(tags).update(extra.all.join())
    .digest('hex').slice(0, 12);
  const offline = {
    version,
    ...(extra.all.length ? { cdn: DATA_CDN } : {}),
    shell: [...SHELL, ...extra.shell],
    files: list.map(([f]) => f),
    sizes: list.map(([, n]) => n),
    tags: list.map(([, , tag]) => tag),
    wait: waitForShips(),
  };
  const data = Buffer.from(`const OFFLINE = ${JSON.stringify(offline)};\n${body}`);
  send(req, res, {
    'Content-Type': MIME['.js'],
    'Cache-Control': 'no-cache',
    Vary: 'Accept-Encoding',
  }, { data, gz: zlib.gzipSync(data, { level: 6 }) });
}

function withPreloads(page) {
  const html = eventPage(page);
  const links = PRELOAD.map((href) => `<link rel="modulepreload" href="${href}" />`).join('\n');
  return html.replace('<script type="module" src="js/main.js"></script>',
    (tag) => `${links}\n${tag}`);
}

// What has been read off the disk, and its gzip, kept until the file changes.
// The game is forty-odd megabytes of script, most of it ship hulls, and every
// visit used to fetch all of it again uncompressed: `no-cache` with nothing to
// revalidate against means "download it again". Now a browser that has the
// file asks with its tag and gets a 304, and one that has not gets it zipped.
//
// Kept within a budget, the longest unasked-for let go first: the hulls alone
// came to half a gigabyte zipped (Dec 2026), and a host with half a gigabyte
// held all of them from boot and was killed before it ever opened its port.
const SERVED_BUDGET = (Number(process.env.SERVED_MB) || 96) * 1024 * 1024;
let servedBytes = 0;
const entryBytes = (e) => (e.gz ? e.gz.length : 0) + (e.data ? e.data.length : 0);
const served = {
  map: new Map(),
  get(file) {
    const e = this.map.get(file);
    if (e) { this.map.delete(file); this.map.set(file, e); }
    return e;
  },
  set(file, e) {
    const old = this.map.get(file);
    if (old) { servedBytes -= entryBytes(old); this.map.delete(file); }
    const size = entryBytes(e);
    if (size > SERVED_BUDGET / 4) return;
    this.map.set(file, e);
    servedBytes += size;
    for (const [k, v] of this.map) {
      if (servedBytes <= SERVED_BUDGET) break;
      this.map.delete(k);
      servedBytes -= entryBytes(v);
    }
  },
};
const ZIPPABLE = new Set(['.html', '.js', '.mjs', '.css', '.json', '.svg', '.txt']);

// Tagged by what is in a file, not by when it was written. Every deploy checks
// the game out afresh, so every file on the host is new by its clock even when
// not a byte of it has changed -- and a tag off the clock had every returning
// captain's browser fetch every hull again, forty megabytes, after every
// deploy. Off the contents, what has not changed is a 304. Worked out once a
// file and kept until its size or its clock moves.
// The image is built with them worked out (server/tags.js).
const HASHED = new Map();
let BUILT = {};
try { BUILT = JSON.parse(fs.readFileSync(path.join(__dirname, 'tags.json'), 'utf8')); } catch { /* read as they are asked for */ }
function builtTag(file, st) {
  const b = BUILT[path.relative(ROOT, file).split(path.sep).join('/')];
  return b && b[0] === st.size ? b[1] : null;
}
const zippedAhead = (file, st) => !!builtTag(file, st) && BUILT[path.relative(ROOT, file).split(path.sep).join('/')][2] === 1;
function contentTag(file, st) {
  const k = HASHED.get(file);
  if (k && k.size === st.size && k.mtime === st.mtimeMs) return k.tag;
  let tag = builtTag(file, st);
  if (!tag) try {
    tag = crypto.createHash('sha1').update(fs.readFileSync(file)).digest('hex').slice(0, 16);
  } catch {
    tag = `${st.size.toString(36)}-${Math.floor(st.mtimeMs).toString(36)}`;
  }
  HASHED.set(file, { size: st.size, mtime: st.mtimeMs, tag });
  return tag;
}
// The same, off the thread the battles run on: for the offline worker, that asks for every file's at once.
async function tagAhead(file) {
  const st = await fs.promises.stat(file);
  const k = HASHED.get(file);
  if ((k && k.size === st.size && k.mtime === st.mtimeMs) || builtTag(file, st)) return;
  const sum = crypto.createHash('sha1');
  for await (const part of fs.createReadStream(file, { highWaterMark: 1 << 20 })) sum.update(part);
  HASHED.set(file, { size: st.size, mtime: st.mtimeMs, tag: sum.digest('hex').slice(0, 16) });
}
let tagging = null;
function tagEverything() {
  tagging ??= (async () => { for (const f of OFFLINE_FILES) await tagAhead(f).catch(() => {}); })()
    .finally(() => { tagging = null; });
  return tagging;
}
function tagOf(file, st) {
  return `"${contentTag(file, st)}${file === INDEX ? `-${PRELOAD_TAG}-${ENDS.toString(36)}-${WELCOME_TAG}` : ''}"`;
}

function serveFile(req, res, file) {
  fs.stat(file, (err, st) => {
    if (err || !st.isFile()) return notFound(res);
    const etag = tagOf(file, st);
    const head = {
      'Content-Type': MIME[path.extname(file)] || 'application/octet-stream',
      'Cache-Control': 'no-cache',
      ETag: etag,
      Vary: 'Accept-Encoding',
    };
    if (req.headers['if-none-match'] === etag) {
      res.writeHead(304, head);
      return res.end();
    }
    // Zipped as the image was built (server/tags.js): straight off the disk, nothing held.
    if (zippedAhead(file, st) && /\bgzip\b/.test(req.headers['accept-encoding'] || '')) {
      const gz = `${file}.gz`;
      return fs.stat(gz, (err2, zst) => {
        if (err2) return notFound(res);
        res.writeHead(200, { ...head, 'Content-Encoding': 'gzip', 'Content-Length': zst.size });
        if (req.method === 'HEAD') return res.end();
        const from = fs.createReadStream(gz);
        from.on('error', () => res.destroy());
        res.on('close', () => from.destroy());
        from.pipe(res);
      });
    }
    const hit = served.get(file);
    if (hit && hit.etag === etag) return send(req, res, head, hit, file);
    load(file, etag, (entry) => (entry ? send(req, res, head, entry, file) : notFound(res)));
  });
}

// A file read and zipped, once, however many ask for it at the same time.
//
// Zipped off the request path: a hull is five megabytes, and gzipSync on one
// held up everything this process does for the best part of a second -- the
// battles it is hosting too -- the first time anybody asked for it after a
// deploy, and a fleet's worth of hulls are asked for at once.
const loading = new Map();
function load(file, etag, done) {
  const key = `${file}|${etag}`;
  const queued = loading.get(key);
  if (queued) { queued.push(done); return; }
  const waiting = [done];
  loading.set(key, waiting);
  const finish = (entry) => {
    loading.delete(key);
    if (entry) served.set(file, entry);
    for (const fn of waiting) fn(entry);
  };
  // The big ones two at a time: a loading screen asks for hulls several at
  // once, and as many held here together are more than a small host has.
  heavyTurn(file, (over) => fs.readFile(file, (err, read) => {
    if (err) { over(); return finish(null); }
    const data = file === INDEX ? Buffer.from(withPreloads(read.toString('utf8'))) : read;
    if (!(ZIPPABLE.has(path.extname(file)) && data.length > 1024)) { over(); return finish({ etag, data, gz: null }); }
    zlib.gzip(data, { level: 6 }, (err2, gz) => { over(); finish({ etag, data: keepRaw(data, gz), gz: err2 ? null : gz }); });
  }));
}
let heavies = 0;
const heavyQueue = [];
function heavyTurn(file, work) {
  if (!file.endsWith('.data.js')) return work(() => {});
  const start = () => { heavies++; work(() => { heavies--; heavyQueue.shift()?.(); }); };
  if (heavies < 2) start(); else heavyQueue.push(start);
}

// What is kept of a big file unzipped: nothing. Every browser asks for gzip,
// and holding both copies of every hull ever asked for was a quarter of a
// gigabyte on a host that has half of one. Anything that does not take gzip
// is read off the disk again.
const RAW_KEPT = 256 * 1024;
function keepRaw(data, gz) {
  return gz && data.length > RAW_KEPT ? null : data;
}

function send(req, res, head, entry, file = null) {
  const zip = entry.gz && /\bgzip\b/.test(req.headers['accept-encoding'] || '');
  const out = (body) => {
    res.writeHead(200, {
      ...head,
      ...(zip ? { 'Content-Encoding': 'gzip' } : {}),
      'Content-Length': body.length,
    });
    res.end(req.method === 'HEAD' ? undefined : body);
  };
  if (zip || entry.data) return out(zip ? entry.gz : entry.data);
  // The unzipped copy was not kept: read again for the one that wants it.
  fs.readFile(file, (err, read) => {
    if (err) return notFound(res);
    out(file === INDEX ? Buffer.from(withPreloads(read.toString('utf8'))) : read);
  });
}

// The page and its modules zipped as the server comes up, off the request
// path, so the first captain after a deploy is not kept waiting while three
// megabytes are compressed one file at a time in front of him.
// And the aircraft behind them, when no CDN sends those. Not the hulls: zipped and held, every one of
// them was more memory than the host has; each is zipped when first asked for
// (most go to the CDN anyway).
{
  const queue = [INDEX, ...BOOT, ...(CDN_ON ? [] : OFFLINE_FILES).filter((f) => !BOOT.includes(f) && /Model\.data\.js$/.test(f))];
  const next = () => {
    const file = queue.shift();
    if (!file) return;
    fs.stat(file, (err, st) => {
      if (err || !st.isFile()) return next();
      const etag = tagOf(file, st);
      const hit = served.get(file);
      if (hit && hit.etag === etag) return next();
      load(file, etag, () => setImmediate(next));
    });
  };
  // A few at a time: gzip runs on libuv's pool, and that pool has four.
  for (let i = 0; i < 3; i++) next();
}

function notFound(res) { res.writeHead(404, { 'Content-Type': 'text/plain' }); res.end('Not found'); }
function json(res, code, body) {
  res.writeHead(code, { 'Content-Type': 'application/json; charset=utf-8' });
  res.end(JSON.stringify(body));
}

// ---------------------------------------------------------------------------

const wss = new WebSocketServer({ server, path: '/ws' });
const rooms = new Map();
let playerSeq = 1;

function removeRoom(room) {
  rooms.delete(room.id);
  broadcastLobby();
}

// What the soldiers have learned, battle after battle: each side's table of
// which drills paid off (see infantry.js), pooled and kept on disk, and handed
// to both sides at the start of the next battle.
const DOCTRINE_FILE = process.env.STEEL_DOCTRINE || path.join(__dirname, 'data', 'doctrine.json');
let doctrine = null;
try { doctrine = JSON.parse(fs.readFileSync(DOCTRINE_FILE, 'utf8')); } catch { doctrine = null; }

function keepLessons(room) {
  const lessons = room.infantryLessons?.();
  if (!lessons) return;
  doctrine = poolDoctrine(doctrine, poolDoctrine(lessons[0], lessons[1]));
  try {
    fs.mkdirSync(path.dirname(DOCTRINE_FILE), { recursive: true });
    fs.writeFileSync(DOCTRINE_FILE, JSON.stringify(doctrine));
  } catch (err) {
    console.warn('could not keep the infantry\'s lessons:', err.message);
  }
}

// Opus in command of the infantry, where the server has been given a key.
const OPUS = opusWanted();
if (OPUS) console.log('Infantry commanded by Claude Opus 5.5 (see server/opus.js)');

function createRoom(opts) {
  const room = new Room({ ...opts, onEmpty: (r) => { keepLessons(r); removeRoom(r); } });
  if (OPUS) {
    try { room.commander = new OpusCommander(); } catch (err) { console.warn('Opus commander not started:', err.message); }
  }
  rooms.set(room.id, room);
  return room;
}

// The Multiplayer button's battles, gathered in lobbies of their own. See mp.js.
const mp = createMultiplayer({ createRoom, crewBattle, doctrine: () => doctrine });

/** Quick match: a public lobby if one is forming, otherwise a battle already
 *  under way that still has room, otherwise a fresh one. */
function findPublicRoom() {
  for (const room of rooms.values()) {
    if (room.private || room.phase !== 'lobby') continue;
    if (room.playerCount < room.maxPlayers) return room;
  }
  for (const room of rooms.values()) {
    if (room.private || room.phase !== 'battle') continue;
    if (room.playerCount < room.maxPlayers && room.state.t < 420) return room;
  }
  const room = createRoom({ name: 'Open Battle', mode: 'domination', maxPlayers: 12, autoStart: true });
  // A public room keeps a light bot screen so a lone captain still gets a fight.
  room.addBots(4, 'regular');
  return room;
}

function broadcastLobby() {
  const list = [...rooms.values()].filter((r) => !r.private).map((r) => r.summary());
  for (const p of players.values()) {
    if (!p.room) p.send({ t: 'lobby', rooms: list });
  }
}

const players = new Map();
/** The most that may wait to go out to one captain, bytes, before his line is given up for dead. */
const BACKLOG = 24 * 1024 * 1024;

// Nothing that goes wrong anywhere else ends everybody's battles: it is
// written down, and the service goes on. (Not a port that can't be had: a
// service nobody can reach is better started again.)
process.on('uncaughtException', (err) => {
  console.error('uncaught:', err);
  if (err && (err.syscall === 'listen' || err.code === 'EADDRINUSE')) process.exit(1);
});
process.on('unhandledRejection', (err) => { console.error('unhandled:', err); });

wss.on('connection', (ws, req) => {
  if (isOver()) { ws.close(1000, 'The event is over.'); return; }
  const player = {
    id: playerSeq++,
    ws,
    name: 'Captain',
    team: 0,
    shipId: 0,
    room: null,
    alive: true,
    send(msg) {
      if (ws.readyState === ws.OPEN) {
        // A line that has stopped taking anything: what is waiting for it is
        // held in memory, and there is only so much of that for everybody.
        if (ws.bufferedAmount > BACKLOG) { ws.terminate(); return; }
        try { ws.send(JSON.stringify(msg)); } catch { /* socket closing */ }
      }
    },
  };
  players.set(player.id, player);
  player.send({ t: 'hello', id: player.id, version: '1.25', rooms: [...rooms.values()].filter((r) => !r.private).map((r) => r.summary()) });

  ws.on('message', (raw) => {
    let msg;
    try { msg = JSON.parse(raw.toString()); } catch { return; }
    // One captain's order that goes wrong is one order lost: thrown out of
    // here it took the service down, and every battle on it.
    try { handle(player, msg); } catch (err) { console.error(`order ${msg?.t}:`, err); }
  });

  ws.on('close', () => {
    try { mp.leave(player); } catch (err) { console.error('leaving the lobby:', err); }
    try { if (player.room) player.room.leave(player.id); } catch (err) { console.error('leaving the battle:', err); }
    players.delete(player.id);
    broadcastLobby();
  });

  ws.on('error', () => { /* client vanished; close handler cleans up */ });
});

function handle(player, msg) {
  if (typeof msg?.t !== 'string') return;
  if (mp.handle(player, msg)) return;
  switch (msg.t) {
    case 'ping':
      player.send({ t: 'pong', c: msg.c });
      break;

    case 'quickmatch': {
      if (player.room) player.room.leave(player.id);
      const room = findPublicRoom();
      joinRoom(player, room, msg);
      break;
    }

    case 'custom': {
      if (player.room) player.room.leave(player.id);
      const room = createRoom({
        name: msg.roomName || (msg.arcade ? 'Arcade Battle' : 'Custom Battle'),
        arcade: !!msg.arcade,
        arcadeSpot: !!msg.as,
        arcadeRadar: !!msg.ar,
        mode: msg.mode === 'deathmatch' ? 'deathmatch' : 'domination',
        mapId: msg.mapId,
        maxPlayers: 12,
        private: msg.private !== false,
        autoStart: false,
        botSkill: msg.botSkill || 'regular',
        time: msg.time,
        weather: msg.weather,
        fog: !!msg.fog,
        friendlyFire: !!msg.ff,
        ultraRealism: !!msg.ur,
        // Where the corners were laid: the seed makes the same berth lay out
        // the same field every time, `half` is how much of it there is, and
        // the position is what puts the real coastline in the battlefield.
        seed: Number.isFinite(msg.seed) ? (msg.seed >>> 0) : undefined,
        half: Number.isFinite(msg.half) ? msg.half : undefined,
        place: (Number.isFinite(msg.lon) && Number.isFinite(msg.lat))
          ? { lon: msg.lon, lat: msg.lat } : undefined,
        // The town and the sea walls the plotting board raised. See works.js.
        works: cleanAsk(msg.layout?.works),
      });
      // The fleets, the guns ashore and the berths the captain gave them, all
      // out of setup.js -- the same code the standalone build runs, so a
      // sortie means the same thing whether or not there is a socket in it.
      crewBattle(room, msg, (at) => {
        const res = joinRoom(player, room, msg, at);
        return res?.error ? { error: res.error } : { team: player.team };
      }, { doctrine });
      room.start();
      break;
    }

    case 'joinRoom': {
      const room = rooms.get(msg.room);
      if (!room) { player.send({ t: 'error', msg: 'That battle has already sailed.' }); break; }
      if (player.room) player.room.leave(player.id);
      joinRoom(player, room, msg);
      break;
    }

    case 'leave':
      if (player.room) player.room.leave(player.id);
      player.room = null;
      player.send({ t: 'left' });
      broadcastLobby();
      break;

    // There is no chat in the event (server/event.js).
    case 'chat': break;

    default:
      if (player.room) player.room.command(player, msg);
  }
}

function joinRoom(player, room, msg, at = null) {
  player.name = String(msg.name || 'Captain').slice(0, 18);
  const res = room.join(player, {
    name: player.name, classId: msg.classId, team: msg.team, at,
  });
  if (res.error) { player.send({ t: 'error', msg: res.error }); return res; }
  player.send({
    t: 'joined',
    room: room.summary(),
    world: room.world,
    shipId: player.shipId,
    team: player.team,
    mode: room.mode,
    phase: room.phase,
    // Same shape as the 'roster' message: the client keeps whichever arrived
    // last, so a thinner one here would strip the scoreboard's stats.
    roster: scoreboard(room.state),
  });
  broadcastLobby();
  return res;
}

// The event closes: every line is dropped, and with it every battle.
atTheEnd(() => {
  console.log('The event is over.');
  for (const ws of wss.clients) { try { ws.close(1000, 'The event is over.'); } catch { /* going anyway */ } }
});

server.listen(PORT, HOST, () => {
  console.log(`\n  STEEL CURRENTS v1.25`);
  console.log(`  Battle service listening on http://localhost:${PORT}\n`);
});

export { server, wss, rooms };
