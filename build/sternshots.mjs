// Contact sheets of ships' sterns under water (see sternshot.html):
//   node build/sternshots.mjs <out dir> '<json options>' [id ...]
// Four browsers at once, `per` ships to a sheet (default 4).
import { createRequire } from 'node:module';
import http from 'node:http';
import { readFile } from 'node:fs/promises';
import { mkdirSync, writeFileSync } from 'node:fs';
import path from 'node:path';
import { SHIP_CLASSES } from '../shared/ships.js';
const { chromium } = createRequire('/opt/node22/lib/node_modules/')('playwright');
const [dir, optS, ...ids] = process.argv.slice(2);
const opt = JSON.parse(optS || '{}'), per = opt.per || 4;
const all = ids.length ? ids : Object.keys(SHIP_CLASSES).filter((i) => !SHIP_CLASSES[i].monster);
mkdirSync(dir, { recursive: true });
const TYPES = { '.html': 'text/html', '.js': 'text/javascript', '.mjs': 'text/javascript', '.wasm': 'application/wasm', '.png': 'image/png', '.jpg': 'image/jpeg', '.webp': 'image/webp' };
const srv = http.createServer(async (rq, rs) => {
  try { const p = decodeURIComponent(rq.url.split('?')[0]); const d = await readFile(path.join(process.cwd(), p)); rs.writeHead(200, { 'content-type': TYPES[path.extname(p)] || 'application/octet-stream' }); rs.end(d); } catch { rs.writeHead(404); rs.end(); }
});
await new Promise((r) => srv.listen(0, r));
const base = `http://127.0.0.1:${srv.address().port}/build/sternshot.html?w=${opt.w || 420}&h=${opt.h || 330}`;
const sheets = []; for (let i = 0; i < all.length; i += per) sheets.push(all.slice(i, i + per));
const br = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'] });
let k = 0;
await Promise.all([0, 1, 2, 3].map(async () => {
  while (k < sheets.length) {
    const n = k++, page = await br.newPage({ viewport: { width: (opt.w || 420) * 3, height: opt.h || 330 } });
    const shots = [];
    try {
      await page.goto(base); await page.waitForFunction('window.__ready', { timeout: 90000 });
      for (const id of sheets[n]) {
        await page.evaluate(([i, o]) => window.shoot(i, o), [id, { ...opt, ...(opt.each || {})[id] }]);
        const e = await page.evaluate('window.__err'); if (e) console.log(id, e.split('\n').slice(0, 3).join(' | '));
        shots.push(await page.evaluate(() => document.querySelector('canvas').toDataURL('image/jpeg', 0.85)));
      }
      const url = await page.evaluate(async (S) => {
        const im = await Promise.all(S.map((s) => new Promise((r) => { const i = new Image(); i.onload = () => r(i); i.src = s; })));
        const c = document.createElement('canvas'); c.width = im[0].width; c.height = im.reduce((a, i) => a + i.height, 0);
        let y = 0; for (const i of im) { c.getContext('2d').drawImage(i, 0, y); y += i.height; }
        return c.toDataURL('image/jpeg', 0.85);
      }, shots);
      writeFileSync(path.join(dir, `${String(n).padStart(2, '0')}.jpg`), Buffer.from(url.split(',')[1], 'base64'));
    } catch (e) { console.log(sheets[n].join(), e.message.slice(0, 200)); }
    await page.close();
  }
}));
await br.close(); srv.close();
