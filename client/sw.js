// The offline keeper. Every file the game can ask for -- the page, its
// modules, and the forty megabytes of hulls and aircraft it fetches
// only when a battle wants them -- is put away on this device, and handed back
// from here whenever the line is down or too weak to answer.
//
// The server writes `OFFLINE` (the version, the shell and the file list) above
// this script as it serves /sw.js, and the split build writes it into the
// sw.js it puts beside its page (build/standalone.mjs); a new list is a new
// worker. The names are read against where this script is, so the same worker
// keeps the game served from the root and the game served from a folder. It takes over
// as soon as it has the shell -- the page, its boot modules and the aircraft,
// a few megabytes -- rather than once it has all forty: a worker that waited
// for everything on a weak line never took over, and so never kept anything.
// The rest is kept afterwards, when the page asks for it (`fill`), a few at a
// time behind the game.
//
// With the line up, the network is asked first so a captain is always on the
// current build; a request it has not answered in a few seconds, or cannot
// answer at all, is answered from the store instead. But a data file -- a
// hull, an aeroplane, megabytes each -- put away under this very
// version is this build's own, and is handed back from the store at once:
// asking the network for it again was a second download of every ship in a
// battle, on the line the battle was waiting on.

/* global OFFLINE */
const CACHE = 'steel-currents';
const PATIENCE = 4000;
// How long one file may take to come down while it is being put away. A
// trickle that never finishes would otherwise hold the queue for good.
const STALL = 90000;
const at = (f) => new URL(f, self.location).pathname;
// The page, as the folder it is served from.
const HOME = at('./');
const SHELL = (OFFLINE.shell || ['./']).map(at);
const FILES = OFFLINE.files.map(at);
// A packed data file's bytes (`.data.wasm`) are asked for by their tag
// (`?h=`, the first hex of their SHA-1; build/pack-data.mjs), and kept with
// it: the store hands them back only to a module asking for those very
// bytes. Kept by name alone, a slow line got a new module the last build's
// bytes, and the Hannover's new turrets stood 2.6 m over her old barbettes.
const TAGS = new Map(OFFLINE.files.map((f) => [at(f), new URL(f, self.location).searchParams.get('h')]).filter(([, h]) => h));
const TAG = 'x-steel-currents-h';
// What each file weighs and the tag of what is in it, in the order of the
// list (the server's and build/standalone.mjs's), for the loading screen
// (js/loadgate.js) to count by, and so a file a deploy did not touch is known
// for this version's own and not fetched again.
const SIZE = new Map(FILES.map((f, i) => [f, OFFLINE.sizes?.[i] || 0]));
const CONTENT = new Map(FILES.map((f, i) => [f, OFFLINE.tags?.[i]]).filter(([, c]) => c));
const CTAG = 'x-steel-currents-c';
function current(f, hit) {
  if (!hit) return false;
  if (TAGS.has(f)) return hit.headers.get(TAG) === TAGS.get(f);
  return hit.headers.get(STAMP) === OFFLINE.version || (CONTENT.has(f) && hit.headers.get(CTAG) === CONTENT.get(f));
}
// The bytes in so far, a file at a time.
const got = new Map();
function counted(f, res) {
  if (typeof TransformStream !== 'function' || !res.body?.pipeThrough) return res;
  let n = 0;
  const body = res.body.pipeThrough(new TransformStream({
    transform(part, out) {
      n += part.byteLength;
      got.set(f, Math.min(n, SIZE.get(f) || 0));
      out.enqueue(part);
    },
  }));
  return new Response(body, { status: res.status, statusText: res.statusText, headers: res.headers });
}
const tagOf = (req) => new URL(req.url || req, self.location).searchParams.get('h');
// The ships' CDN, when the server sends their data there (server/index.js):
// a module that came from it asks it, not this site, for what sits beside
// it, so those are answered from the store too, under this site's names.
const CDN = OFFLINE.cdn ? new URL(`${OFFLINE.cdn}/`).href : null;
const CDN_NAME = /^([A-Za-z0-9_]+\.data\.(js|wasm)|unpack\.js)$/;
// Where the store notes the version it has every file of.
const FILLED = at('./__filled');

// Every file put away carries the version it was put away under.
const STAMP = 'x-steel-currents-version';
function stamped(key, res, tag) {
  const headers = new Headers(res.headers);
  headers.set(STAMP, OFFLINE.version);
  if (tag) headers.set(TAG, tag);
  if (CONTENT.has(key)) headers.set(CTAG, CONTENT.get(key));
  return new Response(res.body, { status: res.status, statusText: res.statusText, headers });
}

// The store keeps what it is given as it came out of the line: unpacked. The
// whole game so unpacked is over a gigabyte -- more than a browser lets most
// sites keep (Chromium refused it at ~880 MB, with gigabytes of quota left)
// -- so a data file is put away packed again (gzip, a third of its size) and
// unpacked as it is read back. Marked, so one put away before this is still
// read as it is.
const PACKED = 'x-steel-currents-gz';
const canPack = typeof CompressionStream === 'function' && typeof DecompressionStream === 'function';
function forStore(key, res, tag) {
  const out = stamped(key, res, tag);
  if (!canPack || !isData(key) || !out.body) return out;
  const headers = new Headers(out.headers);
  headers.set(PACKED, '1');
  headers.delete('content-length');
  headers.delete('content-encoding');
  return new Response(out.body.pipeThrough(new CompressionStream('gzip')), { status: out.status, statusText: out.statusText, headers });
}
function unpacked(hit) {
  if (!hit || !hit.headers.get(PACKED) || !hit.body) return hit;
  const headers = new Headers(hit.headers);
  headers.delete(PACKED);
  return new Response(hit.body.pipeThrough(new DecompressionStream('gzip')), { status: hit.status, statusText: hit.statusText, headers });
}
// Set when the device has no more room: the fill stops there, rather than
// fetching every hull it cannot keep again and again, and the page says so.
let full = false;
const isFull = (e) => e && (e.name === 'QuotaExceededError' || /quota/i.test(String(e.message || e)));
// The module and the packed bytes beside it (`.data.wasm`, see
// build/pack-data.mjs) alike: the module is a few kilobytes and the bytes are
// the hull, so a store that answered only for the module still sent every
// ship's megabytes down the line again.
const isData = (key) => /\.data\.(js|wasm)$/.test(key);

async function keep(cache, f) {
  const ctl = new AbortController();
  const timer = setTimeout(() => ctl.abort(), STALL);
  try {
    const tag = TAGS.get(f);
    const res = await fetch(tag ? `${f}?h=${tag}` : f, { cache: 'no-cache', signal: ctl.signal });
    if (!res.ok) return false;
    await cache.put(f, forStore(f, counted(f, res), tag));
    got.set(f, SIZE.get(f) || 0);
    return true;
  } catch (e) {
    if (isFull(e)) full = true;
    got.delete(f);
    return false;
  } finally {
    clearTimeout(timer);
  }
}

// Held while the page waits on a battle's own ships (loadShips in ships.js):
// saving everything for later must not take the line from what is wanted
// now. Each file not yet begun waits for the word to go on.
let held = false;
let waiting = [];
const goOn = () => (held ? new Promise((resolve) => waiting.push(resolve)) : Promise.resolve());
self.addEventListener('message', (e) => {
  if (!e.data || (e.data.t !== 'hold' && e.data.t !== 'go')) return;
  held = e.data.t === 'hold';
  if (!held) { const w = waiting; waiting = []; w.forEach((r) => r()); }
});

async function keepAll(files, lanes, yieldToPage = false) {
  const cache = await caches.open(CACHE);
  const queue = [...files];
  let all = true;
  const lane = async () => {
    for (let f = queue.shift(); f; f = queue.shift()) {
      if (yieldToPage) await goOn();
      if (full) { all = false; break; }
      if (!(await keep(cache, f))) all = false;
    }
  };
  await Promise.all(Array.from({ length: lanes }, lane));
  return all;
}

// The shell coming in, for the fill to wait on rather than fetch it twice.
let shellIn = Promise.resolve();
self.addEventListener('install', (e) => {
  e.waitUntil(shellIn = (async () => {
    // Whatever of the shell does not come down is fetched again the first
    // time the game asks for it; the worker takes over regardless.
    // What it has of this version's own already is not fetched again.
    const cache = await caches.open(CACHE);
    const want = [];
    for (const f of new Set(SHELL)) if (!current(f, await cache.match(f))) want.push(f);
    await keepAll(want, 4);
    await self.skipWaiting();
  })());
});

self.addEventListener('activate', (e) => {
  e.waitUntil(self.clients.claim());
});

// Everything else, once per version. Two at a time: the hulls are megabytes
// each, and the battle the captain is waiting for shares the same line.
let filling = null;
self.addEventListener('message', (e) => {
  if (!e.data || e.data.t !== 'fill') return;
  // Behind the loading screen nothing else wants the line, so several at once.
  const lanes = Math.max(1, Math.min(6, e.data.lanes | 0));
  filling ||= (async () => {
    await shellIn.catch(() => {});
    const cache = await caches.open(CACHE);
    const done = await cache.match(FILLED);
    if (done && (await done.text()) === OFFLINE.version) return;
    if (full) return;
    // What the store has none of first, then the rest brought up to date --
    // all but what it already has of this version, which is fetched no more.
    const missing = [];
    const have = [];
    for (const f of FILES) {
      const hit = await cache.match(f);
      if (!hit) missing.push(f);
      else if (!current(f, hit)) have.push(f);
      else got.set(f, SIZE.get(f) || 0);
    }
    // One file at a time behind the game: the line is the captain's first.
    const all = await keepAll([...missing, ...have], lanes, true);
    if (all) await cache.put(FILLED, new Response(OFFLINE.version));
  })().finally(() => { filling = null; });
  e.waitUntil(filling);
});

// How much of the game is in, in bytes, for the loading screen (js/loadgate.js).
// The store is read through once; from then on the count is kept as files land.
let tallied = null;
function tally() {
  tallied ||= (async () => {
    const cache = await caches.open(CACHE);
    const mark = await cache.match(FILLED);
    const all = !!mark && (await mark.text()) === OFFLINE.version;
    await Promise.all(FILES.map(async (f) => {
      if (all || current(f, await cache.match(f))) got.set(f, SIZE.get(f) || 0);
    }));
  })().catch(() => { tallied = null; });
  return tallied;
}
self.addEventListener('message', (e) => {
  if (!e.data || e.data.t !== 'load' || !e.ports[0]) return;
  e.waitUntil((async () => {
    await tally();
    const cache = await caches.open(CACHE);
    const mark = await cache.match(FILLED);
    const done = !!mark && (await mark.text()) === OFFLINE.version;
    let have = 0;
    let total = 0;
    for (const f of FILES) { have += got.get(f) || 0; total += SIZE.get(f) || 0; }
    e.ports[0].postMessage({ version: OFFLINE.version, have, total, done, full, wait: OFFLINE.wait !== false && total > 0 });
  })());
});

// What is put away, for the line in the corner of the title screen: whether
// the game will start with no signal (the shell), and how many of the hulls are
// here to draw her ships with rather than the plain ones.
self.addEventListener('message', (e) => {
  if (!e.data || e.data.t !== 'status' || !e.ports[0]) return;
  e.waitUntil((async () => {
    const cache = await caches.open(CACHE);
    const count = async (files) => {
      const hits = await Promise.all(files.map((f) => cache.match(f)));
      return hits.filter(Boolean).length;
    };
    // Done only when the fill has put away every file of this version (the
    // mark it leaves): counting the hulls' modules alone said "everything
    // saved" while their packed bytes, skins and guns were still to come,
    // and the page stopped asking for the rest.
    const shell = SHELL;
    const shellHave = await count(shell);
    const mark = await cache.match(FILLED);
    const filled = !!mark && (await mark.text()) === OFFLINE.version;
    e.ports[0].postMessage({
      shell: shellHave === shell.length, shellHave, shellOf: shell.length,
      filled, full, filesHave: filled ? FILES.length : await count(FILES), filesOf: FILES.length,
    });
  })());
});

// The pages whose own document came fresh off the line, by client id. Such a
// page is the new build, so everything it imports has to be the new build too:
// on a weak line, the first load after a deploy put the new page together with
// whichever of its modules were slow, answered from the store under the last
// version -- the store's new Premium aircraft named on the page and missing
// from the list behind it. A page that is fresh waits on the line for its
// files and falls back on the store only if the line fails outright. A worker
// stopped and started again in between has forgotten, and goes back to
// answering slow files from the store.
const fresh = new Set();
function markFresh(id) {
  if (!id) return;
  fresh.add(id);
  if (fresh.size > 32) fresh.delete(fresh.values().next().value);
}

function keyOf(req) {
  const url = new URL(req.url);
  if (req.mode === 'navigate' || url.pathname === `${HOME}index.html`) return HOME;
  return url.pathname;
}

self.addEventListener('fetch', (e) => {
  const req = e.request;
  if (req.method !== 'GET') return;
  const url = new URL(req.url);
  if (CDN && req.url.startsWith(CDN)) {
    const name = url.href.slice(CDN.length).split('?')[0];
    if (CDN_NAME.test(name)) e.respondWith(answer(req, `${HOME}js/render/${name}`));
    return;
  }
  if (url.origin !== self.location.origin) return;
  if (!url.pathname.startsWith(HOME)) return;
  // (event.json and players are the Christmas event's: its clock, asked every minute, is never kept.)
  if (/^(ws|api|healthz|event\.json|players|sw\.js|__filled)/.test(url.pathname.slice(HOME.length))) return;
  if (req.mode === 'navigate') {
    // Cloudflare's bot check finishes by sending the page back to itself with
    // its token on the address (and a redirect after it). Left to the browser:
    // Safari shows a blank white page for a worker's answer that came through
    // a redirect.
    if (/__cf_chl/.test(url.search)) return;
    e.respondWith(answer(req, keyOf(req), { onNet: () => markFresh(e.resultingClientId) }));
    return;
  }
  e.respondWith(answer(req, keyOf(req), { wait: fresh.has(e.clientId) }));
});

// Safari will not show a page a worker answers with a response that came
// through a redirect (the bot check's last step is one): the screen stays
// white. The same page, copied into a fresh response, it shows.
async function unredirected(res) {
  if (!res.redirected) return res;
  const body = await res.blob();
  return new Response(body, { status: res.status, statusText: res.statusText, headers: res.headers });
}

function isBotCheck(res, key) {
  if (res.headers.get('cf-mitigated')) return true;
  if (/cloudflare/i.test(res.headers.get('server') || '') && [403, 429, 503].includes(res.status)) return true;
  // Anything but the page itself that comes back as a page.
  return key !== HOME && /text\/html/i.test(res.headers.get('content-type') || '');
}

async function answer(req, key, { wait = false, onNet = null } = {}) {
  const cache = await caches.open(CACHE);
  // Packed bytes asked for by their tag: only those very bytes will do.
  const want = isData(key) ? tagOf(req) : null;
  const stored = () => cache.match(key).then((hit) => (hit && want && hit.headers.get(TAG) !== want ? null : unpacked(hit)));
  // With no line at all there is nothing to wait for.
  if (self.navigator && self.navigator.onLine === false) {
    const hit = await stored();
    if (hit) return hit;
  }
  if (isData(key)) {
    const hit = await stored();
    // Asked for by their tag and here under it, they are the very bytes.
    if (hit && (want || current(key, hit))) return hit;
  }
  const net = fetch(req).then(async (res) => {
    // A bot check (Cloudflare) answering in a file's place is not the file: a
    // module that came back as its page left a white screen, and one put
    // away would have kept it. Answer from the store when it has the file
    // (so the check is not even shown for a page already kept); with none,
    // the page itself goes through, so the check can be done.
    if (isBotCheck(res, key)) {
      const hit = await stored();
      if (hit) return hit;
      return res;
    }
    if (res.ok && res.type === 'basic') cache.put(key, forStore(key, res.clone(), want)).catch((err) => { if (isFull(err)) full = true; });
    return res;
  });
  // Which one answered: the line, or the store after the line was too slow.
  let fromStore = false;
  let timer;
  const slow = new Promise((resolve) => { timer = setTimeout(resolve, PATIENCE); })
    .then(stored).then((hit) => { if (hit) fromStore = true; return hit || net; });
  try {
    const res = await (wait ? net : Promise.race([net, slow]));
    if (!fromStore && res.ok) onNet?.();
    return onNet ? await unredirected(res) : res;
  } catch {
    const hit = await stored();
    if (hit) return hit;
    return Response.error();
  } finally {
    clearTimeout(timer);
  }
}
