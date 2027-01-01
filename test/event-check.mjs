// Checks the New Year event's site (server/event.js) the way a follower meets
// it: in the Chrome already on the machine, over its own debugging port.
//   node test/event-check.mjs
import assert from 'node:assert/strict';
import { spawn } from 'node:child_process';
import fs from 'node:fs';
import WebSocketNode from 'ws';

const wait = (ms) => new Promise((r) => { setTimeout(r, ms); });
const host = (port, ends) => spawn('node', ['server/index.js'], { env: { ...process.env, PORT: String(port), ...(ends ? { EVENT_ENDS: ends } : {}) }, stdio: 'inherit' });
const open = host(8102);
const chrome = spawn('google-chrome', ['--headless=new', '--no-sandbox', '--remote-debugging-port=9333', '--user-data-dir=/tmp/event-chrome',
  '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--window-size=1280,720', 'about:blank'], { stdio: 'ignore' });
let closing = null;
const up = async (url) => { for (let i = 0; i < 60; i++) { try { const r = await fetch(url); if (r.ok) return; } catch { /* not yet */ } await wait(1000); } throw new Error(`${url} never came up`); };

async function tab(url, { width = 960, height = 540 } = {}) {
  const t = await (await fetch('http://127.0.0.1:9333/json/new?about:blank', { method: 'PUT' })).json();
  const ws = new WebSocketNode(t.webSocketDebuggerUrl, { maxPayload: 1e9 });
  await new Promise((r) => { ws.onopen = r; });
  let id = 0; const waiting = new Map(); const seen = new Map(); const bytes = {};
  ws.onmessage = (e) => {
    const m = JSON.parse(e.data);
    if (m.id) { waiting.get(m.id)?.(m); waiting.delete(m.id); return; }
    if (m.method === 'Network.responseReceived') seen.set(m.params.requestId, new URL(m.params.response.url).host);
    if (m.method === 'Network.loadingFinished') { const h = seen.get(m.params.requestId) || '?'; bytes[h] = (bytes[h] || 0) + m.params.encodedDataLength; }
  };
  const send = (method, params = {}) => new Promise((r) => { waiting.set(++id, r); ws.send(JSON.stringify({ id, method, params })); });
  const run = async (expression) => {
    const r = await send('Runtime.evaluate', { expression, returnByValue: true, awaitPromise: true });
    if (r.result?.exceptionDetails) throw new Error(JSON.stringify(r.result.exceptionDetails).slice(0, 400));
    return r.result?.result?.value;
  };
  const till = async (what, secs, name) => { for (let i = 0; i < secs; i++) { if (await run(what).catch(() => false)) return true; await wait(1000); } console.log('gave up waiting for', name); return false; };
  await send('Page.enable'); await send('Network.enable');
  await send('Emulation.setDeviceMetricsOverride', { width, height, deviceScaleFactor: 1, mobile: true });
  await send('Page.addScriptToEvaluateOnNewDocument', { source: `globalThis.__errs = [];
    addEventListener('error', (e) => __errs.push(String(e.message)));
    addEventListener('unhandledrejection', (e) => __errs.push('promise: ' + String(e.reason?.message || e.reason)));` });
  await send('Page.navigate', { url });
  return { run, till, mb: () => Object.fromEntries(Object.entries(bytes).map(([h, b]) => [h, +(b / 1e6).toFixed(1)])), close: () => ws.close() };
}

const LOOK = `(() => { const shown = (q) => { const el = document.querySelector(q); if (!el) return null;
    for (let n = el; n && n !== document.body; n = n.parentElement) { if (n.classList.contains('screen') || n.id === 'mp-chat') break; if (getComputedStyle(n).display === 'none') return false; } return true; };
  document.getElementById('mp-chat')?.classList.add('typing');
  const out = {}; for (const [k, q] of Object.entries({ lobbyChat: '#mpl-chat-form', battleChat: '#mp-chat-form',
    market: '[data-mod-tab="market"]', saved: '[data-mod-tab="saved"]', design: '[data-mod-tab="design"]', special: '[data-premium="special"]', monsterOption: '#opt-mo-ally' })) out[k] = shown(q);
  document.getElementById('mp-chat')?.classList.remove('typing'); return out; })()`;
const fits = (q) => `(() => { const r = document.querySelector('${q}').getBoundingClientRect(); return r.top >= 0 && r.left >= 0 && r.bottom <= innerHeight + 1 && r.right <= innerWidth + 1; })()`;

let failed = null;
try {
  await up('http://127.0.0.1:9333/json/version'); await up('http://127.0.0.1:8102/healthz');
  await wait(4000); // the ship data's manifest, off GitHub Pages
  const a = await tab('http://127.0.0.1:8102/');
  assert.ok(await a.till(`!!document.getElementById('event-left')?.textContent`, 60, 'the welcome'));
  console.log('welcome:', await a.run(`document.getElementById('event-welcome').innerText`));
  assert.ok(await a.run(fits('.event-card')), 'the welcome fits a phone on its side');
  assert.equal(await a.run(`document.getElementById('event-go').textContent`), 'Continue');
  assert.ok(await a.run(`/especially the damage mechanics/.test(document.getElementById('event-welcome').innerText) && !/18/.test(document.getElementById('event-welcome').innerText)`), 'the letter reads as it was asked for');
  assert.ok(await a.run(`(() => { const l = document.querySelector('.event-letter'); return l.scrollHeight <= l.clientHeight + 1; })()`), 'the letter is read without scrolling');
  assert.ok(await a.run(`getComputedStyle(document.querySelector('#screen-options .panel')).borderTopWidth === '7px' && !!document.querySelector('.mark-foil') && /Happy New Year Captains/.test(document.getElementById('event-welcome').innerText) && !/christmas|hohoho/i.test(document.documentElement.innerHTML)`), 'the New Year dress is on, and nothing of Christmas is left');
  // Every ship is brought in first, behind the loading screen.
  assert.ok(await a.till(`/ MB \\/ .* MB/.test(document.getElementById('boot-mem').textContent)`, 60, 'the figures over the bar'), 'the loading screen says how much is in');
  console.log('loading:', await a.run(`document.getElementById('boot-mem').textContent`));
  assert.ok(await a.till('!!(globalThis.__title && globalThis.__mp)', 600, 'the title'));
  console.log('loaded:', await a.run(`__loaded + ' ' + document.getElementById('boot-mem').textContent`));
  const look = await a.run(LOOK); console.log('look:', JSON.stringify(look));
  assert.deepEqual(look, { lobbyChat: false, battleChat: false, market: false, saved: false, design: true, special: true, monsterOption: true });
  await a.run(`document.getElementById('event-go').click()`);
  assert.equal(await a.run(`!!document.getElementById('event-welcome')`), false);
  assert.equal(await a.run(`document.querySelector('.screen.active')?.id`), 'screen-title', 'the letter opens onto the menu, with no login screen');
  assert.equal(await a.run(`JSON.stringify([...Object.keys(localStorage)].map((k) => localStorage.getItem(k))).includes('guest')`), true, 'he is a guest');
  assert.equal(await a.run(`!document.getElementById('screen-gate') && !document.getElementById('acc-signout')`), true, 'no login screen, nor signing out to one');
  await wait(3000);
  console.log('note:', await a.run(`document.getElementById('event-note').textContent`));
  await wait(20000);
  assert.ok(await a.till(`__title.nyFire && !__title.nyOff && __title.nyFire.time > 0`, 60, 'the title\'s fireworks'), 'fireworks over the title');
  assert.equal(await a.run(`navigator.serviceWorker.getRegistrations().then((r) => r.length)`), 1, 'the ships are kept on the device');
  const atTitle = a.mb(); console.log('MB down at the title:', JSON.stringify(atTitle));
  assert.equal(await a.run(`import('/js/render/ships.js').then(async (m) => { await m.loadShips(['monsterone']); return !!m.buildShip('monsterone').monster; })`), true, 'Monster One is herself');
  const before = a.mb();
  await a.run(`__net.send({ t: 'custom', classId: 'fletcher', allies: 2, enemies: 3, allyClasses: ['fletcher', 'cleveland'], enemyClasses: ['fubuki', 'mogami', 'kongo'], mapId: 'open_ocean', name: 'Captain' })`);
  const sailed = await a.till('!!globalThis.__battle', 120, 'a battle');
  assert.equal(await a.run(`[...document.querySelectorAll('body > .event-paper, body > .event-lights')].map((n) => getComputedStyle(n).display).join()`), 'none,none', 'no paper over a battle');
  await wait(15000);
  const after = a.mb(); console.log('sailed:', sailed, 'MB down after Monster One:', JSON.stringify(before), 'and a battle:', JSON.stringify(after));
  assert.ok(sailed, 'a battle can be fought');
  await a.till(`!!__battle.scene.nyBegun && __battle.scene.nyDress.live.size > 0`, 150, 'the battle\'s fireworks');
  const ny = await a.run(`(() => { const s = __battle.scene; return { off: !!s.nyOff, fire: !!s.nyFire, begun: !!s.nyBegun, dressed: s.nyDress ? s.nyDress.live.size : 0 }; })()`);
  console.log('new year:', JSON.stringify(ny)); assert.ok(!ny.off && ny.fire && ny.begun && ny.dressed > 0, 'fireworks and dressed ships in the battle');
  assert.equal((await fetch('http://127.0.0.1:8102/players')).status, 404, 'the player count is not for anyone who asks');
  assert.equal((await fetch('http://127.0.0.1:8102/players?key=guess')).status, 404, 'nor for a guess');
  const errs = await a.run('__errs'); console.log('errors:', JSON.stringify(errs)); assert.deepEqual(errs, []);
  // And they are loaded once: the next visit finds them all aboard.
  const kept = await a.run(`caches.open('steel-currents').then((c) => c.match('/__filled')).then((r) => !!r)`);
  a.close();
  if (kept) {
    const again = await tab('http://127.0.0.1:8102/'); const from = Date.now();
    assert.ok(await again.till(`globalThis.__loaded === 'done'`, 40, 'the second visit'), 'the second visit waits again');
    const down = Object.values(again.mb()).reduce((n, x) => n + x, 0);
    console.log('second visit:', ((Date.now() - from) / 1000).toFixed(1), 's to have every ship,', down.toFixed(1), 'MB down');
    assert.ok(down < 60, 'the ships come down again on the second visit'); again.close();
  } else console.log('this browser has no room to keep them all');
  const tall = await tab('http://127.0.0.1:8102/', { width: 390, height: 780 });
  await tall.till(`!!document.getElementById('event-left')?.textContent`, 60, 'the welcome, upright');
  assert.ok(await tall.run(fits('.event-card')), 'the welcome fits a phone upright'); tall.close();

  // And one that closes while somebody is in it.
  closing = host(8103, new Date(Date.now() + 75000).toISOString());
  await up('http://127.0.0.1:8103/healthz');
  const b = await tab('http://127.0.0.1:8103/');
  const line = new WebSocketNode('ws://127.0.0.1:8103/ws'); let dropped = false; line.onclose = () => { dropped = true; }; line.onerror = () => {};
  assert.ok(await b.till(`!!document.getElementById('event-left')?.textContent`, 60, 'the second welcome'));
  assert.ok(await b.till(`/event is over/i.test(document.querySelector('h1')?.textContent || '')`, 110, 'the end'), 'an open page turns into the closing page');
  assert.ok(dropped, 'online battles are ended');
  assert.equal((await fetch('http://127.0.0.1:8103/js/main.js')).status, 410);
  assert.match(await (await fetch('http://127.0.0.1:8103/sw.js')).text(), /unregister/, 'the ships are cleared off when it is over');
  b.close(); console.log('EVENT CHECK PASSED');
} catch (e) { failed = e; console.log('EVENT CHECK FAILED', e.message); }
chrome.kill(); open.kill(); closing?.kill();
setTimeout(() => process.exit(failed ? 1 : 0), 500);
