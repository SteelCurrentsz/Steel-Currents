// The New Year event (it was the Christmas one): the web game opened to followers for a few days.
//
// This branch (`christmas-event`) is put up as a web service of its own, beside
// the live one and touching nothing of it. The game is the live game, but:
//
//  * it closes by itself. After EVENT_ENDS every page is the "event is over"
//    page, battles in progress are ended and nothing else is served;
//  * chat, the design market and the sign-in buttons that are not wired up are
//    left out (client/js/storesafe.js). Monster One stays, at the owner's word;
//  * the offline worker (client/sw.js) keeps every ship on the device, as on the
//    live page, so the loading screen's wait is had once (the owner's asking,
//    26 Dec 2026). Once the event is over /sw.js is a worker that empties the
//    store and takes itself off;
//  * a visitor is met by a New Year letter,
//    and the menus and panels are dressed for the New Year
//    (client/event/newyear.css);
//  * in a battle and over the title there are fireworks, and every ship is
//    dressed in signal flags and lamps (client/js/newyear/).
//
// To move the end, set EVENT_ENDS on the host, e.g. 2027-01-05T00:00:00+08:00.
// One left there from Christmas, before the New Year event began, is passed over.
import crypto from 'node:crypto';
import fs from 'node:fs';

const DEFAULT_ENDS = '2027-01-03T00:00:00+08:00'; // midnight at the end of Saturday the 2nd, in Manila
const BEGAN = Date.parse('2026-12-31T00:00:00+08:00');
const set = Date.parse(process.env.EVENT_ENDS || '');
const asked = set < BEGAN ? NaN : set;
export const ENDS = Number.isFinite(asked) ? asked : Date.parse(DEFAULT_ENDS);
if (process.env.EVENT_ENDS && !Number.isFinite(asked)) {
  console.warn(`EVENT_ENDS is not a time in this event ("${process.env.EVENT_ENDS}"): keeping ${DEFAULT_ENDS}`);
}
export const msLeft = () => Math.max(0, ENDS - Date.now());
export const isOver = () => msLeft() === 0;

const read = (f) => fs.readFileSync(new URL(`../client/event/${f}`, import.meta.url), 'utf8');
const withSky = (page) => page.replace('/* sky */', () => read('sky.js'));
const OVER = withSky(read('over.html'));
const WELCOME = withSky(read('welcome.html'));
/** Of the welcome, for the page's own tag: a browser that kept the page is told when the letter in it changes. */
export const WELCOME_TAG = crypto.createHash('sha1').update(WELCOME).digest('hex').slice(0, 8);

/** The game's page, marked for the event and with its welcome in front. */
export function eventPage(html) {
  const out = html
    .replace('<html lang="en">', '<html lang="en" class="store-safe event">')
    .replace('</head>', () => `<meta name="robots" content="noindex" />\n<link rel="stylesheet" href="/event/newyear.css" />\n<script>globalThis.__EVENT__ = { ends: ${ENDS} };</script>\n</head>`)
    .replace('<section id="screen-title" class="screen active">',
      (tag) => `${tag}\n  <div class="event-note" id="event-note" role="status">New Year event</div>`)
    .replace('</body>', () => `${WELCOME}\n</body>`);
  for (const bit of ['class="store-safe event"', '__EVENT__', 'id="event-note"', 'id="event-welcome"', '/event/newyear.css']) {
    if (!out.includes(bit)) throw new Error(`event page: ${bit} did not go in`);
  }
  return out;
}

// What /sw.js is once the event is over: the ships it kept are cleared off the device.
const NO_WORKER = `self.addEventListener('install', () => self.skipWaiting());
self.addEventListener('activate', (e) => e.waitUntil(caches.keys()
  .then((ks) => Promise.all(ks.map((k) => caches.delete(k)))).then(() => self.registration.unregister())));`;

// Who has the game open, for the owner. Every open page asks for the time left
// once a minute with a number of its own, made up each time it is opened; the
// numbers are held here for as long as the page goes on asking, and nowhere
// else. The count is on /players, opened with the owner's key: only the key's
// hash is here, because this code is public.
const KEY_HASH = Buffer.from('dd0af8e1dd7759361f541ec2d6a4f72eb5a83df658a26c3b3e19a17829472065', 'hex');
const open = new Map();
const sha = (t) => crypto.createHash('sha256').update(t).digest();
const since = Date.now();
let opened = 0;

function sweep() { const now = Date.now(); for (const [id, till] of open) if (till < now) open.delete(id); }
setInterval(sweep, 30000).unref();

function noteOpen(req) {
  const q = new URL(req.url, 'http://x').searchParams;
  let id = q.get('v') || '';
  if (/^[a-z0-9]{8,24}$/.test(id)) {
    if (q.has('bye')) { open.delete(id); return; }
  } else {
    // A page opened before it had a number asks only every five minutes.
    id = `old:${sha(`${req.headers['x-forwarded-for'] || req.socket.remoteAddress} ${req.headers['user-agent']}`).toString('hex').slice(0, 16)}`;
  }
  if (!open.has(id)) { if (open.size >= 50000) return; opened += 1; }
  open.set(id, Date.now() + (id.startsWith('old:') ? 330000 : 150000));
}

/** The owner's page, or null for anyone without the key. */
function playersPage(req) {
  const key = new URL(req.url, 'http://x').searchParams.get('key') || '';
  if (!crypto.timingSafeEqual(sha(key), KEY_HASH)) return null;
  sweep();
  const from = new Date(since).toLocaleString('en-US', { timeZone: 'Asia/Manila', month: 'short', day: 'numeric', hour: 'numeric', minute: '2-digit' });
  return `<!DOCTYPE html><html lang="en"><head><meta charset="utf-8" /><meta name="viewport" content="width=device-width, initial-scale=1" />
<meta name="robots" content="noindex" /><meta name="referrer" content="no-referrer" /><meta http-equiv="refresh" content="30" /><title>Players</title>
<style>body{margin:0;min-height:100vh;display:grid;place-content:center;text-align:center;background:#0c1738;color:#fff;font-family:system-ui,sans-serif}b{display:block;font-size:min(38vw,11rem);line-height:1}p{margin:.6rem 1rem;font-size:1.2rem}small{color:#bccbe6;font-size:1rem}</style></head>
<body><b id="now">${open.size}</b><p>${open.size === 1 ? 'person has' : 'people have'} the game open now</p><small>Opened ${opened} ${opened === 1 ? 'time' : 'times'} since ${from}</small></body></html>`;
}

/**
 * Answer what the event answers itself; true if it did. Called before the
 * game's own files are looked at, so once it is over there is no way round.
 */
export function handleEvent(req, res) {
  const at = req.url.split('?')[0];
  const send = (code, type, body) => {
    res.writeHead(code, { 'Content-Type': type, 'Cache-Control': 'no-store' });
    res.end(body);
    return true;
  };
  if (at === '/healthz') return false;
  if (at === '/players') {
    const page = playersPage(req);
    return page ? send(200, 'text/html; charset=utf-8', page) : send(404, 'text/plain; charset=utf-8', 'Not found');
  }
  if (at === '/event.json') noteOpen(req);
  if (at === '/event.json') return send(200, 'application/json; charset=utf-8', JSON.stringify({ left: msLeft() }));
  if (isOver()) {
    if (at === '/sw.js') return send(200, 'text/javascript; charset=utf-8', NO_WORKER);
    if (at === '/' || at.endsWith('.html')) return send(200, 'text/html; charset=utf-8', OVER);
    return send(410, 'text/plain; charset=utf-8', 'The event is over.');
  }
  if (at.startsWith('/api/market')) return send(404, 'application/json; charset=utf-8', '{"error":"Not open in the event."}');
  return false;
}

/** When it ends, call `close` once. */
export function atTheEnd(close) {
  const wait = () => {
    if (isOver()) { close(); return; }
    // In steps: a timer holds no more than about 24 days.
    setTimeout(wait, Math.min(msLeft(), 60 * 60 * 1000)).unref();
  };
  wait();
}
