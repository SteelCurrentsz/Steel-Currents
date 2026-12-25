// A submarine's own controls, tapped for real: up to her bridge, eye to the
// periscope, its power and its other glass, down again, and her DIVE key --
// from her own captain's seat, and aboard another captain's boat.
//   PHONE=1 [PAD=1] CHROME=/usr/bin/google-chrome node test/periscope-check.mjs
import { spawn } from 'node:child_process';
import fs from 'node:fs';
import { chromium } from 'playwright-core';

const PHONE = !!process.env.PHONE;
const PORT = Number(process.env.PORT || 8130);
const SHOTS = process.env.SHOTS || '';
const wait = (ms) => new Promise((r) => { setTimeout(r, ms); });
const host = process.env.URL ? null : spawn('node', ['server/index.js'], { env: { ...process.env, PORT: String(PORT) }, stdio: 'ignore' });
const url = process.env.URL || `http://127.0.0.1:${PORT}/`;
for (let i = 0; i < 90; i++) { try { if ((await fetch(`${url}healthz`)).ok) break; } catch { /* not yet */ } await wait(1000); }
const browser = await chromium.launch({
  executablePath: process.env.CHROME || '/usr/bin/google-chrome', headless: true,
  args: ['--no-sandbox', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'],
});
const size = PHONE ? (process.env.PAD ? { width: 1180, height: 735 } : { width: 800, height: 370 }) : { width: 1100, height: 640 };
const bad = []; const errors = [];
for (const [who, fleet] of [['her own captain', ['gato', 'fletcher']], ['aboard a consort', ['fletcher', 'gato']]]) {
  if (process.env.ONLY && !who.includes(process.env.ONLY)) continue;
  const ctx = await browser.newContext({ viewport: size, hasTouch: PHONE, isMobile: PHONE, deviceScaleFactor: 1 });
  const page = await ctx.newPage(); page.setDefaultTimeout(180000);
  page.on('pageerror', (e) => errors.push(e.message));
  await page.addInitScript(() => {
    for (const C of [window.WebGL2RenderingContext, window.WebGLRenderingContext]) {
      for (const k of ['drawElements', 'drawArrays', 'drawElementsInstanced', 'drawArraysInstanced', 'multiDrawElementsWEBGL']) if (C?.prototype[k]) C.prototype[k] = () => {};
    }
  });
  await page.goto(url, { waitUntil: 'domcontentloaded' });
  await page.waitForFunction(() => globalThis.__title && globalThis.__tutorial, null, { polling: 500 });
  await page.evaluate(async (f) => { (await import('/js/tutorial.js')).DRILL.fleet.allyFleet = f; }, fleet);
  await page.evaluate(() => { document.getElementById('event-go')?.click(); document.querySelector('#screen-gate.active #gate-guest')?.click(); });
  await wait(1500);
  await page.evaluate(() => { document.querySelector('[data-action="tutorial"]').click(); document.querySelector('.tut-full').click(); });
  await page.waitForFunction(() => globalThis.__battle?.ownSnap && !globalThis.__battle.building, null, { polling: 500 });
  await page.evaluate(() => globalThis.__tutorial.end());
  await wait(1000);
  const tap = async (sel, what) => {
    const r = await page.evaluate((q) => {
      const e = [...document.querySelectorAll(q)].find((x) => x.getClientRects().length); if (!e) return null;
      const b = e.getBoundingClientRect(); const x = b.left + b.width / 2, y = b.top + b.height / 2;
      const top = document.elementFromPoint(x, y);
      return { x, y, clear: e === top || e.contains(top), on: top ? `${top.id || top.className}` : 'nothing' };
    }, sel);
    if (!r) { bad.push(`${who}: ${what} is not on the screen`); console.log(who, '|', what, '| NOT THERE'); return; }
    if (!r.clear) bad.push(`${who}: ${what} is covered by ${r.on}`);
    if (PHONE) await page.touchscreen.tap(r.x, r.y); else await page.mouse.click(r.x, r.y);
    await wait(700);
    console.log(who, '|', what, '|', r.clear ? 'clear' : `COVERED by ${r.on}`);
  };
  const is = async (what, fn, ms = 30000) => {
    let ok = false; try { await page.waitForFunction(fn, null, { timeout: ms, polling: 200 }); ok = true; } catch { bad.push(`${who}: ${what} did not happen`); }
    console.log(who, '|   ', what, ok ? 'yes' : 'NO');
  };
  const shot = async (n) => { if (SHOTS) { fs.mkdirSync(SHOTS, { recursive: true }); await page.screenshot({ path: `${SHOTS}/${who.split(' ').pop()}-${n}.png`, timeout: 90000 }).catch(() => {}); } };
  if (who === 'aboard a consort') {
    await page.evaluate(() => { const b = globalThis.__battle; const s = b.snapshots.at(-1).ships.find((q) => q.c === 'gato'); b.lookAt({ kind: 'ship', id: s.i, name: s.n, team: s.tm }); });
    await wait(1200);
  }
  await tap('#key-dive', 'DIVE'); await is('she goes to periscope depth', () => (globalThis.__battle.shownShip()?.d || 0) > 6, 90000);
  await tap('#key-human', 'HUMAN VIEW'); await tap('#conn-panel .human-bridge', 'BRIDGE');
  await is('stands on her bridge', () => !!globalThis.__battle.man && !!globalThis.__battle.periscope, 60000);
  await shot('bridge');
  await tap('.scope-ask', 'ATTACK PERISCOPE'); await is('looks through it', () => !!globalThis.__battle.periscope?.looking);
  await shot('scope');
  await tap('#scope-power', 'power'); await is('6x', () => globalThis.__battle.periscope?.power === 1, 4000);
  await tap('#scope-other', 'SEARCH'); await is('the search one', () => globalThis.__battle.periscope?.at?.kind === 'search', 4000);
  await is('looks through that', () => !!globalThis.__battle.periscope?.looking);
  await tap('#key-dive', 'DIVE at the periscope');
  await is('she is ordered deep', () => { const b = globalThis.__battle; return b.localShip.classId === 'gato' ? b.localShip.depthCmd > 20 : (b.snapshots.at(-1).ships.find((s) => s.c === 'gato')?.d || 0) > 14; }, 60000);
  await tap('#key-helm', 'HELM at the periscope'); await is('the engine board', () => globalThis.__battle.hud.panel === 'helm', 4000);
  await tap('#key-helm', 'HELM again');
  await tap('#scope-leave', 'DOWN PERISCOPE'); await is('away from it', () => !!globalThis.__battle.periscope && !globalThis.__battle.periscope.at, 4000);
  await shot('down');
  await tap('#human-leave', 'LEAVE HUMAN VIEW'); await is('back outside', () => !globalThis.__battle.man, 4000);
  await ctx.close();
}
console.log('page errors:', JSON.stringify([...new Set(errors)].slice(0, 5)));
console.log(bad.length ? `PERISCOPE CHECK FOUND ${bad.length}:\n${bad.join('\n')}` : 'PERISCOPE CHECK PASSED');
await browser.close(); host?.kill();
process.exit(bad.length || errors.length ? 1 : 0);
