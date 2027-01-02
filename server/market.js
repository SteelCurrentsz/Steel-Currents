// The design market: ships designed on the Modding screen, published for
// anybody to save and sail.
//
//   GET  /api/market?sort=new|top&limit=&offset=   the designs, newest or most saved first
//   POST /api/market                               publish { blueprint, author }
//   POST /api/market/:id/save                      count one more captain saving it
//
// A design is checked by the same rules the designer and the battle use
// (shared/modding.js) before it is taken: one that cannot be built is turned
// away, so nothing on the market is a ship that would not sail.
//
// The market is kept in one JSON file under DATA_DIR (server/data unless the
// environment says otherwise). On a host whose disk is wiped at every deploy
// -- Render's, without a persistent disk -- it starts empty after each one.

import fs from 'node:fs';
import path from 'node:path';
import { cleanBlueprint, evaluate, blueprintId } from '../shared/modding.js';

const MAX_DESIGNS = 2000;
const MAX_BODY = 16 * 1024;
const PUBLISH_WINDOW = 10 * 60 * 1000;
const PUBLISH_PER_WINDOW = 5;

const clean = (v, max) => (typeof v === 'string' ? v.replace(/[\u0000-\u001f<>]/g, '').trim().slice(0, max) : '');

/**
 * A market kept in `dir`. `now` is the clock, for tests.
 */
export function createMarket({ dir, now = () => Date.now() } = {}) {
  const file = dir ? path.join(dir, 'market.json') : null;
  let designs = [];
  if (file) {
    try {
      const d = JSON.parse(fs.readFileSync(file, 'utf8'));
      if (Array.isArray(d.designs)) designs = d.designs;
    } catch { /* nothing published yet */ }
  }
  const published = new Map(); // address -> times it published lately
  const savedBy = new Set(); // `${address}|${id}`: one save each

  let writing = null;
  function persist() {
    if (!file || writing) return;
    writing = setTimeout(() => {
      writing = null;
      try {
        fs.mkdirSync(path.dirname(file), { recursive: true });
        const tmp = `${file}.tmp`;
        fs.writeFileSync(tmp, JSON.stringify({ designs }));
        fs.renameSync(tmp, file);
      } catch (e) {
        console.error('market: could not save', e.message);
      }
    }, 500);
    writing.unref?.();
  }

  function list({ sort = 'new', limit = 50, offset = 0 } = {}) {
    const n = Math.max(1, Math.min(100, Number(limit) || 50));
    const at = Math.max(0, Number(offset) || 0);
    const sorted = designs.slice().sort(sort === 'top'
      ? (a, b) => b.saves - a.saves || b.at - a.at
      : (a, b) => b.at - a.at);
    return { total: designs.length, items: sorted.slice(at, at + n) };
  }

  function publish(body, address) {
    const t = now();
    const recent = (published.get(address) || []).filter((x) => t - x < PUBLISH_WINDOW);
    if (recent.length >= PUBLISH_PER_WINDOW) return { code: 429, error: 'Too many designs at once. Try again in a few minutes.' };
    const bp = cleanBlueprint(body?.blueprint);
    if (!bp) return { code: 400, error: 'That is not a design.' };
    const ev = evaluate(bp);
    if (!ev.ok) return { code: 422, error: ev.problems[0] || 'She cannot be built like that.' };
    const id = blueprintId(bp);
    const have = designs.find((d) => d.id === id);
    if (have) return { code: 200, item: have };
    const item = { id, name: bp.name, author: clean(body?.author, 24) || 'Captain', hull: bp.hull, blueprint: bp, saves: 0, at: t };
    designs.push(item);
    if (designs.length > MAX_DESIGNS) {
      // Room is made by letting the least saved of the oldest go.
      designs.sort((a, b) => b.saves - a.saves || b.at - a.at);
      designs.length = MAX_DESIGNS;
    }
    recent.push(t);
    published.set(address, recent);
    persist();
    return { code: 201, item };
  }

  function save(id, address) {
    const d = designs.find((x) => x.id === id);
    if (!d) return { code: 404, error: 'No such design.' };
    const k = `${address}|${id}`;
    if (!savedBy.has(k)) {
      savedBy.add(k);
      d.saves += 1;
      persist();
    }
    return { code: 200, saves: d.saves };
  }

  /** Answer an HTTP request for /api/market…; true if it was one. */
  function handle(req, res) {
    const url = new URL(req.url, 'http://x');
    if (!url.pathname.startsWith('/api/market')) return false;
    const send = (code, body) => {
      res.writeHead(code, {
        'Content-Type': 'application/json; charset=utf-8',
        'Cache-Control': 'no-store',
        // The app's page is served by the app (https://localhost,
        // capacitor://localhost), not by this service.
        'Access-Control-Allow-Origin': '*',
        'Access-Control-Allow-Methods': 'GET, POST, OPTIONS',
        'Access-Control-Allow-Headers': 'Content-Type',
      });
      res.end(body == null ? '' : JSON.stringify(body));
    };
    const address = String(req.headers['x-forwarded-for'] || req.socket?.remoteAddress || '').split(',')[0].trim();
    if (req.method === 'OPTIONS') { send(204, null); return true; }
    if (req.method === 'GET' && url.pathname === '/api/market') {
      send(200, list({ sort: url.searchParams.get('sort'), limit: url.searchParams.get('limit'), offset: url.searchParams.get('offset') }));
      return true;
    }
    const saveMatch = url.pathname.match(/^\/api\/market\/([a-z0-9_]{1,40})\/save$/);
    if (req.method === 'POST' && saveMatch) {
      const r = save(saveMatch[1], address);
      send(r.code, r.error ? { error: r.error } : { saves: r.saves });
      return true;
    }
    if (req.method === 'POST' && url.pathname === '/api/market') {
      let size = 0;
      const chunks = [];
      req.on('data', (c) => {
        size += c.length;
        if (size > MAX_BODY) { send(413, { error: 'Too large.' }); req.destroy(); return; }
        chunks.push(c);
      });
      req.on('end', () => {
        if (size > MAX_BODY) return;
        let body = null;
        try { body = JSON.parse(Buffer.concat(chunks).toString('utf8')); } catch { /* not JSON */ }
        const r = publish(body, address);
        send(r.code, r.error ? { error: r.error } : { id: r.item.id, item: r.item });
      });
      return true;
    }
    send(404, { error: 'Not found.' });
    return true;
  }

  return { handle, list, publish, save };
}
