// node build/deepscan.mjs <outdir> [k/n] [ship ...] : runs build/deepscan.html over the fleet, a json a ship.
// PAGE=holes.html runs another of the pages here; Q='&px=0.05' adds to the query; KEY=__holes what it leaves its answer in.
import { chromium } from 'playwright';
import http from 'node:http';
import fs from 'node:fs';
import path from 'node:path';
import { SHIP_CLASSES } from '../shared/ships.js';
const args = process.argv.slice(2), dir = args.shift(), part = /^\d+\/\d+$/.test(args[0] || '') ? args.shift().split('/').map(Number) : [0, 1];
const PAGE = process.env.PAGE || 'deepscan.html', KEY = process.env.KEY || '__scan', root = path.resolve(import.meta.dirname, '..');
fs.mkdirSync(dir, { recursive: true });
const TYPES = { '.js': 'text/javascript', '.mjs': 'text/javascript', '.html': 'text/html', '.json': 'application/json', '.wasm': 'application/wasm' };
const srv = http.createServer((q, s) => { const f = path.join(root, decodeURIComponent(q.url.split('?')[0])); fs.readFile(f, (e, b) => { s.writeHead(e ? 404 : 200, { 'content-type': TYPES[path.extname(f)] || 'application/octet-stream' }); s.end(e ? '' : b); }); }).listen(0);
const port = srv.address().port;
const ids = (args.length ? args : Object.keys(SHIP_CLASSES).filter((i) => !SHIP_CLASSES[i].monster)).filter((_, i) => i % part[1] === part[0]);
for (const id of ids) {
  const out = path.join(dir, `${id}.json`); if (fs.existsSync(out) && !process.env.AGAIN) continue;
  const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--js-flags=--max-old-space-size=6000'] });
  try {
    const p = await b.newPage(); p.setDefaultTimeout(1800000); const errs = [];
    p.on('pageerror', (e) => errs.push(String(e))); p.on('console', (m) => { if (m.type() === 'error') errs.push(m.text()); });
    await p.goto(`http://localhost:${port}/build/${PAGE}?ship=${id}${process.env.Q || ''}`);
    await p.waitForFunction(() => window.__ready, null, { timeout: 1800000, polling: 500 });
    const r = await p.evaluate((k) => window[k], KEY);
    fs.writeFileSync(out, JSON.stringify(Array.isArray(r) ? r : { ...r, errs }));
    console.log(id, Array.isArray(r) ? r.length : `in ${r.in?.n}/${r.in?.k} cull ${r.cull?.n}/${r.cull?.k} deep ${r.deep?.n}/${r.deep?.k} sky ${r.sky?.n}/${r.sky?.k} out ${r.out} ${r.ms}ms ${r.tris}`, errs.slice(0, 2).join('|'));
  } catch (e) { console.log(id, 'FAILED', String(e).slice(0, 200)); }
  await b.close();
}
srv.close();
