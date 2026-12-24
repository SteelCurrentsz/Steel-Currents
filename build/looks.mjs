// node build/looks.mjs <out.jpg> <ship> '<json list of looks>' [columns] : a sheet of looks at one ship (build/look.html), numbered.
// A list of [ship, look] pairs with ship '-' lays several ships on one sheet.
import { chromium } from 'playwright';
import http from 'node:http'; import fs from 'node:fs'; import path from 'node:path';
const [, , outp, ship, json, cols = 3] = process.argv, root = path.resolve(import.meta.dirname, '..');
const TYPES = { '.js': 'text/javascript', '.html': 'text/html', '.json': 'application/json', '.wasm': 'application/wasm' };
const srv = http.createServer((q, s) => fs.readFile(path.join(root, decodeURIComponent(q.url.split('?')[0])), (e, b) => { s.writeHead(e ? 404 : 200, { 'content-type': TYPES[path.extname(q.url.split('?')[0])] || 'application/octet-stream' }); s.end(e ? '' : b); })).listen(0);
const list = JSON.parse(json).map((l) => (ship === '-' ? l : [ship, l])), by = new Map(); list.forEach(([s, l], i) => (by.has(s) ? by.get(s) : by.set(s, []).get(s)).push([l, i]));
const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'] }), shots = [];
await Promise.all([...Array(Math.min(3, by.size))].map(async (_, k) => { const mine = [...by].filter((_, i) => i % 3 === k); for (const [s, ls] of mine) { const p = await b.newPage(); p.on('pageerror', (e) => console.log(s, String(e))); await p.goto(`http://localhost:${srv.address().port}/build/look.html?ship=${s}`); await p.waitForFunction(() => window.__ready, null, { timeout: 300000 }); for (const [l, i] of ls) shots[i] = [await p.evaluate((q) => window.look(q), l), `${i} ${s} ${l.at.map((v) => +v.toFixed(1))} az${l.az || 0} el${l.el || 0} r${l.r || 10}${l.flat ? ' flat' : ''}`]; await p.close(); } }));
const p = await b.newPage({ viewport: { width: 1860, height: 400 } });
await p.setContent(`<body style="margin:0;display:grid;grid-template-columns:repeat(${cols},1fr);gap:4px;background:#000;color:#fff;font:14px sans-serif">${shots.map(([u, t]) => `<div><img src="${u}" style="width:100%;display:block">${t}</div>`).join('')}</body>`);
await p.screenshot({ path: outp, fullPage: true, type: 'jpeg', quality: 85 }); await b.close(); srv.close();
