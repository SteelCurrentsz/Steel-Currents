// Plays the whole tutorial (client/js/tutorial.js) the way a captain would:
// every step done with a real tap, drag or key on the thing it points at.
//   npm i --no-save playwright-core
// HELP=1 presses "Do it for me" on every step instead.
//   PHONE=1 [PAD=1] CHROME=/usr/bin/google-chrome node test/tutorial-check.mjs [first part] [last part]
import { spawn } from 'node:child_process';
import fs from 'node:fs';
import { chromium } from 'playwright-core';

const PHONE = !!process.env.PHONE;
const PORT = Number(process.env.PORT || 8110);
const SHOTS = process.env.SHOTS || '';
const [from, to] = [Number(process.argv[2] || 1), Number(process.argv[3] || 99)];
const wait = (ms) => new Promise((r) => { setTimeout(r, ms); });
const host = process.env.URL ? null : spawn('node', ['server/index.js'], { env: { ...process.env, PORT: String(PORT) }, stdio: 'ignore' });
const url = process.env.URL || `http://127.0.0.1:${PORT}/`;
for (let i = 0; i < 90; i++) { try { if ((await fetch(`${url}healthz`)).ok) break; } catch { /* not yet */ } await wait(1000); }
const browser = await chromium.launch({
  executablePath: process.env.CHROME || '/usr/bin/google-chrome', headless: true,
  args: ['--no-sandbox', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'],
});
const size = PHONE ? (process.env.PAD ? { width: 1180, height: 735 } : { width: 800, height: 370 }) : { width: 1100, height: 640 };
const ctx = await browser.newContext({ viewport: size, hasTouch: PHONE, isMobile: PHONE, deviceScaleFactor: 1 });
const page = await ctx.newPage();
page.setDefaultTimeout(180000);
const errors = [];
page.on('pageerror', (e) => errors.push(e.message));
// The picture itself is not what is checked here, and a software renderer is
// slow at it: every draw call is let go by, and the battle runs at its pace.
if (!process.env.DRAW) await page.addInitScript(() => {
  for (const C of [window.WebGL2RenderingContext, window.WebGLRenderingContext]) {
    for (const k of ['drawElements', 'drawArrays', 'drawElementsInstanced', 'drawArraysInstanced', 'multiDrawElementsWEBGL']) if (C?.prototype[k]) C.prototype[k] = () => {};
  }
});
await page.goto(url, { waitUntil: 'domcontentloaded' });
await page.waitForFunction(() => globalThis.__title && globalThis.__tutorial, null, { polling: 500 });
await page.evaluate(() => { document.getElementById('event-go')?.click(); document.querySelector('#screen-gate.active #gate-guest')?.click(); });
await wait(1500);
await page.evaluate(() => document.querySelector('[data-action="tutorial"]').click());
await wait(500);
if (SHOTS) { fs.mkdirSync(SHOTS, { recursive: true }); await page.screenshot({ path: `${SHOTS}/list.png`, timeout: 90000 }).catch(() => {}); }
await page.evaluate((k) => {
  const done = {}; const ids = ['bridge', 'gunnery', 'damage', 'destroyer', 'fleet', 'aviation', 'submarine', 'ashore', 'time'];
  for (const i of ids.slice(0, k - 1)) done[i] = true;
  localStorage.setItem('steel-currents:tutorial', JSON.stringify({ done }));
}, from);
await page.evaluate(() => { document.querySelector('#screen-tutorial [data-action="back"]').click(); document.querySelector('[data-action="tutorial"]').click(); document.querySelector('.tut-full').click(); });

const look = async () => page.evaluate(() => {
  const c = globalThis.__tutorial; const b = globalThis.__battle;
  if (!c?.el || c.el.root.classList.contains('waiting')) return { up: false };
  const box = (e) => { const r = e.getBoundingClientRect(); return { x: r.left, y: r.top, w: r.width, h: r.height }; };
  const st = c.step();
  const ring = c.el.ring.hidden ? null : box(c.el.ring);
  const card = box(c.el.card);
  const hidden = ring ? (() => { const x = ring.x + ring.w / 2, y = ring.y + ring.h / 2; const e = document.elementFromPoint(x, y); return e ? (e.closest('.tut-card') ? 'the card' : `${e.tagName}#${e.id}.${String(e.className?.baseVal ?? e.className).slice(0, 40)}`) : 'nothing'; })() : null;
  return { up: true, at: c.at, p: c.p, i: c.i, ok: !!c.memo.__okAt, lost: !!c.lost, ring, card, on: hidden, wait: !!st?.wait, done: !!st?.done,
    act: c.el.act.hidden ? '' : c.el.act.textContent, text: c.el.text.textContent, W: innerWidth, H: innerHeight, fly: !!b?.flight, t: b?.renderST };
});
const tap = async (x, y) => { if (PHONE) await page.touchscreen.tap(x, y); else await page.mouse.click(x, y); };
const drag = async (x0, y0, x1, y1, steps = 8, hold = 0) => {
  if (!PHONE) {
    await page.mouse.move(x0, y0); await page.mouse.down();
    for (let k = 1; k <= steps; k++) await page.mouse.move(x0 + ((x1 - x0) * k) / steps, y0 + ((y1 - y0) * k) / steps);
    if (hold) await wait(hold); await page.mouse.up(); return;
  }
  const cdp = drag.cdp ||= await ctx.newCDPSession(page);
  const send = (type, pts) => cdp.send('Input.dispatchTouchEvent', { type, touchPoints: pts });
  await send('touchStart', [{ x: x0, y: y0 }]);
  for (let k = 1; k <= steps; k++) await send('touchMove', [{ x: x0 + ((x1 - x0) * k) / steps, y: y0 + ((y1 - y0) * k) / steps }]);
  if (hold) await wait(hold);
  await send('touchEnd', []);
};
const pinch = async (x, y) => {
  const cdp = drag.cdp ||= await ctx.newCDPSession(page);
  const send = (type, pts) => cdp.send('Input.dispatchTouchEvent', { type, touchPoints: pts });
  const two = (d) => [{ x: x - d, y, id: 0 }, { x: x + d, y, id: 1 }];
  await send('touchStart', two(16)); for (let d = 20; d <= 56; d += 4) await send('touchMove', two(d)); await send('touchEnd', []);
};
// A spot of open sea on the screen: nothing over the look pad or the canvas.
const sea = () => page.evaluate(() => {
  for (let y = innerHeight * 0.3; y < innerHeight * 0.85; y += 8) for (let x = innerWidth * 0.12; x < innerWidth * 0.86; x += 14) {
    const ok = (a, c) => { const e = document.elementFromPoint(a, c); return e && (e.id === 'tc-look' || e.tagName === 'CANVAS' && e.id === 'stage' || e.id === 'fly-swipe'); };
    // Clear all round it: a browser gives a finger near a button to the button.
    if ([-30, 0, 40, 80, 120].every((d) => [-26, 0, 26].every((h) => ok(x + d, y + h)))) return { x, y };
  }
  return { x: innerWidth / 2, y: innerHeight / 2 };
});
const open = () => page.evaluate(() => { const r = document.getElementById('minimap').getBoundingClientRect(); return { x: r.left + r.width * 0.55, y: r.top + r.height * 0.42 }; });
const mid = (r) => [r.x + r.w / 2, r.y + r.h / 2];

let told = 0; let crashed = false; let last = ''; let since = Date.now(); let tries = 0; const report = []; const bad = [];
const t0 = Date.now(); const LIMIT = Number(process.env.LIMIT || 1500) * 1000;
for (;;) {
  if (Date.now() - t0 > LIMIT) { bad.push(`out of time at ${last}`); break; }
  const s = await look();
  if (!s.up) { await wait(500); continue; }
  const key = `${s.p + 1}.${s.i + 1}${s.at === 'step' ? '' : s.at}`;
  if (key !== last) {
    if (last) report.push(`${last} ${tries} tries ${((Date.now() - since) / 1000).toFixed(0)}s`);
    last = key; since = Date.now(); tries = 0;
    console.log(key, '|', s.act || s.text);
    if (s.card.x < -1 || s.card.y < -1 || s.card.x + s.card.w > s.W + 1 || s.card.y + s.card.h > s.H + 1) bad.push(`${key}: the card is off the screen ${JSON.stringify(s.card)}`);
    if (SHOTS && s.at === 'step') { await wait(900); await page.screenshot({ path: `${SHOTS}/${key}.png`, timeout: 90000 }).catch((e) => console.log('no picture', e.message.slice(0, 60))); }
  }
  if (s.at === 'won' || (s.at === 'part' && s.p + 1 >= to)) break;
  if (s.at === 'part') { await page.evaluate(() => globalThis.__tutorial.el.next.click()); await wait(300); continue; }
  if (Date.now() - since > 30000 && Date.now() - told > 15000) {
    told = Date.now();
    console.log(`   ${Math.round((told - since) / 1000)}s here:`, s.text, await page.evaluate(() => {
      const b = globalThis.__battle; const snap = b.snapshots?.[b.snapshots.length - 1];
      return JSON.stringify({ lost: globalThis.__tutorial.lost, flight: b.flight?.id, watching: b.watching, can: b.canTake(), planes: (snap?.planes || []).filter((p) => p.tm === b.team).map((p) => [p.i, Math.round(p.y), p.r, p.pi, p.d, p.tq, p.bm]) });
    }));
  }
  if (s.lost) { await wait(500); if (Date.now() - since > 200000) { bad.push(`${key}: no other plane came`); await page.evaluate(() => globalThis.__tutorial.el.skip.click()); } continue; }
  // Out of the plane in the middle of the flying: he has to be given another.
  if (!crashed && s.fly && /fire/i.test(s.act)) {
    crashed = true;
    await page.evaluate(() => globalThis.__battle.leaveFlight());
    await wait(400); console.log('   out of the plane on purpose:', (await look()).text); continue;
  }
  if (s.ok) { await wait(250); continue; }
  if (s.wait && !process.env.HELP) { if (Date.now() - since > 240000) { bad.push(`${key}: nothing came`); await page.evaluate(() => globalThis.__tutorial.assist()); } await wait(1000); continue; }
  if (process.env.HELP && s.done) { await page.evaluate(() => globalThis.__tutorial.el.skip.click()); await wait(900); continue; }
  if (!s.done) { await page.evaluate(() => globalThis.__tutorial.el.next.click()); await wait(300); continue; }
  tries++;
  if (s.ring && s.on === 'the card') bad.push(`${key}: the card is over what it points at`);
  if (tries > 7) {
    bad.push(`${key}: could not be done by hand (${s.act}) on ${s.on}`);
    if (SHOTS) await page.screenshot({ path: `${SHOTS}/${key}-stuck.png`, timeout: 90000 }).catch(() => {});
    await page.evaluate(() => globalThis.__tutorial.assist()); await wait(1500); continue;
  }
  if (/slide the throttle|hold fire|drag the model/i.test(s.act) && !s.ring) { await wait(300); continue; }
  const a = s.act.toLowerCase();
  if (/look around\.|across the sea|to steer/.test(a) && !/walk/.test(a)) { const q = await sea(); if (!PHONE) await page.mouse.click(q.x, q.y); await drag(q.x, q.y, q.x + 130, q.y + 10, 12); }
  else if (/wheel/.test(a)) { const q = await sea(); await page.mouse.move(q.x, q.y); await page.mouse.wheel(0, 300); }
  else if (/pinch/.test(a)) { const q = await sea(); await pinch(q.x + 60, q.y); }
  else if (/open water/.test(a)) { const q = await open(); await tap(q.x - 60 * (PHONE ? 0.4 : 1) + (tries % 3) * 12, q.y + (PHONE ? 14 : 40)); }
  else if (/press m\b/.test(a)) await page.keyboard.press('KeyM');
  else if (/outside the map/.test(a)) await tap(s.W - (s.W > s.H ? 90 : 40), s.H * (s.W > s.H ? 0.76 : 0.7));
  else if (/drag a gun/.test(a)) {
    const r = await page.evaluate(() => { const g = document.querySelector('.target-guns .target-gun'); const e = document.querySelector('.target-foe'); if (!g || !e) return null; const c = g.getBoundingClientRect(), d = e.getBoundingClientRect(); return [c.left + c.width / 2, c.top + c.height / 2, d.left + d.width / 2, d.top + d.height / 2]; });
    if (r) await drag(...r, 10); else await wait(1500);
  } else if (/one of the rings/.test(a)) {
    const spots = await page.evaluate(() => { const r = document.querySelector('.arms-board canvas').getBoundingClientRect(); const out = []; const v = globalThis.__battle.armsBoard; for (const p of v?.spots?.() || []) out.push([r.left + p.x, r.top + p.y]); return { r: [r.left, r.top, r.width, r.height], out }; });
    const [x, y, w, h] = spots.r;
    if (spots.out.length) await tap(...spots.out[tries % spots.out.length]);
    else for (let u = 0.12; u < 0.9 && !(await page.evaluate(() => !!globalThis.__battle.gun)); u += 0.05) for (const v of [0.42, 0.5, 0.58]) await tap(x + w * u, y + h * v);
  } else if (/click to fire/.test(a)) { const q = await sea(); await page.mouse.move(q.x + 40, q.y - 10); await page.keyboard.press('Space'); await page.mouse.click(q.x, q.y); }
  else if (/drag the model/.test(a)) { const [x, y] = mid(s.ring); await drag(x - 50, y, x + 50, y + 5, 14); }
  else if (/slide the throttle/.test(a)) { const r = s.ring; await drag(r.x + r.w / 2, r.y + r.h * 0.2, r.x + r.w / 2, r.y + r.h * 0.75, 10, 300); await wait(300); await drag(r.x + r.w / 2, r.y + r.h * 0.75, r.x + r.w / 2, r.y + r.h * 0.08, 10, 300); }
  else if (/press s to/.test(a)) { await page.keyboard.down('KeyS'); await wait(900); await page.keyboard.up('KeyS'); await page.keyboard.down('KeyW'); await wait(1600); await page.keyboard.up('KeyW'); }
  else if (/hold space/.test(a)) { await page.keyboard.down('Space'); await wait(1800); await page.keyboard.up('Space'); }
  else if (/hold fire/.test(a)) { const [x, y] = mid(s.ring); await drag(x, y, x + 1, y, 1, 1800); }
  else if (/press g/.test(a)) await page.keyboard.press('KeyG');
  else if (/walk with w/.test(a)) { for (const k of ['KeyW', 'KeyS', 'KeyD', 'KeyA'].slice(tries % 4)) { await page.keyboard.down(k); await wait(900); await page.keyboard.up(k); } }
  else if (/walk with the stick/.test(a)) { const [x, y] = mid(s.ring); const d = [[0, -40], [40, 0], [0, 40], [-40, 0]][tries % 4]; await drag(x, y, x + d[0], y + d[1], 5, 1200); }
  else if (/press space/.test(a)) await page.keyboard.press('Space');
  else if (s.ring) await tap(...mid(s.ring));
  for (let k = 0; k < 12; k++) { await wait(200); const n = await look(); if (n.ok || `${n.p + 1}.${n.i + 1}` !== `${s.p + 1}.${s.i + 1}`) break; }
}
console.log('\n' + report.join('\n'));
console.log('page errors:', JSON.stringify([...new Set(errors)].slice(0, 6)));
const paid = await page.evaluate(() => localStorage.getItem('steel-currents:tutorial'));
console.log('kept:', paid);
console.log(bad.length ? `TUTORIAL CHECK FOUND ${bad.length}:\n${bad.join('\n')}` : 'TUTORIAL CHECK PASSED');
await browser.close(); host?.kill();
process.exit(bad.length || errors.length ? 1 : 0);
