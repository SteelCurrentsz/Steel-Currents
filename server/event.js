// The Christmas event: the web game opened to followers for a few days.
//
// This branch (`christmas-event`) is put up as a web service of its own, beside
// the live one and touching nothing of it. The game is the live game, but:
//
//  * it closes by itself. After EVENT_ENDS every page is the "event is over"
//    page, battles in progress are ended and nothing else is served;
//  * chat, the design market and the sign-in buttons that are not wired up are
//    left out (client/js/storesafe.js). Monster One stays, at the owner's word;
//  * nothing is saved on the player's device for offline play. The live page
//    fetches every ship behind the game, over 400 MB for each visitor; here a
//    battle brings in only the ships it needs;
//  * a visitor is met by a Christmas letter,
//    and the menus and panels are dressed for Christmas
//    (client/event/christmas.css).
//
// To move the end, set EVENT_ENDS on the host, e.g. 2026-12-29T00:00:00+08:00.
import crypto from 'node:crypto';
import fs from 'node:fs';

const DEFAULT_ENDS = '2026-12-29T00:00:00+08:00'; // midnight at the end of Monday the 28th, in Manila
const asked = Date.parse(process.env.EVENT_ENDS || '');
export const ENDS = Number.isFinite(asked) ? asked : Date.parse(DEFAULT_ENDS);
if (process.env.EVENT_ENDS && !Number.isFinite(asked)) {
  console.warn(`EVENT_ENDS is not a time ("${process.env.EVENT_ENDS}"): keeping ${DEFAULT_ENDS}`);
}
export const msLeft = () => Math.max(0, ENDS - Date.now());
export const isOver = () => msLeft() === 0;

const read = (f) => fs.readFileSync(new URL(`../client/event/${f}`, import.meta.url), 'utf8');
const OVER = read('over.html');
const WELCOME = read('welcome.html');
/** Of the welcome, for the page's own tag: a browser that kept the page is told when the letter in it changes. */
export const WELCOME_TAG = crypto.createHash('sha1').update(WELCOME).digest('hex').slice(0, 8);

/** The game's page, marked for the event and with its welcome in front. */
export function eventPage(html) {
  const out = html
    .replace('<html lang="en">', '<html lang="en" class="store-safe event">')
    .replace('</head>', () => `<meta name="robots" content="noindex" />\n<link rel="stylesheet" href="/event/christmas.css" />\n<script>globalThis.__EVENT__ = { ends: ${ENDS} };</script>\n</head>`)
    .replace('<section id="screen-title" class="screen active">',
      (tag) => `${tag}\n  <div class="event-note" id="event-note" role="status">Christmas event</div>`)
    .replace('</body>', () => `${WELCOME}\n</body>`);
  for (const bit of ['class="store-safe event"', '__EVENT__', 'id="event-note"', 'id="event-welcome"', '/event/christmas.css']) {
    if (!out.includes(bit)) throw new Error(`event page: ${bit} did not go in`);
  }
  return out;
}

// A worker left on a device by anything served here before is taken off again.
const NO_WORKER = `self.addEventListener('install', () => self.skipWaiting());
self.addEventListener('activate', (e) => e.waitUntil(caches.keys()
  .then((ks) => Promise.all(ks.map((k) => caches.delete(k)))).then(() => self.registration.unregister())));`;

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
  if (at === '/event.json') return send(200, 'application/json; charset=utf-8', JSON.stringify({ left: msLeft() }));
  if (at === '/sw.js') return send(200, 'text/javascript; charset=utf-8', NO_WORKER);
  if (isOver()) {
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
