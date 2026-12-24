// Checks the Google Play test build (client/js/storesafe.js).
//
//   node test/storesafe-check.mjs files     what is packed in www/
//   node test/storesafe-check.mjs browser   www/ as the Android app shows it,
//                                           and the web game beside it
//
// The browser half drives the Chrome already on the machine over its own
// debugging port, so it needs nothing installed.
import assert from 'node:assert/strict';
import { spawn } from 'node:child_process';
import fs from 'node:fs';
import http from 'node:http';
import path from 'node:path';

const WWW = 'www';
const wait = (ms) => new Promise((r) => { setTimeout(r, ms); });

if (process.argv[2] === 'files') {
  const all = fs.readdirSync(WWW, { recursive: true }).map(String);
  assert.ok(all.length > 50, 'www/ is built');
  assert.deepEqual(all.filter((f) => /monster/i.test(f)), [], 'no monster model in the package');
  const page = fs.readFileSync(path.join(WWW, 'index.html'), 'utf8');
  assert.match(page, /<html lang="en" class="store-safe">/);
  assert.doesNotMatch(page, /Godzilla/i);
  console.log(`files: ${all.length} packed, page marked, no monster model`);
  process.exit(0);
}

const TYPES = { '.html': 'text/html', '.js': 'text/javascript', '.wasm': 'application/octet-stream', '.css': 'text/css' };
const files = http.createServer((req, res) => {
  const name = decodeURIComponent(req.url.split('?')[0]);
  const file = path.join(WWW, path.normalize(name === '/' ? '/index.html' : name));
  if (!fs.existsSync(file) || !fs.statSync(file).isFile()) { res.writeHead(404); res.end(); return; }
  res.writeHead(200, { 'Content-Type': TYPES[path.extname(file)] || 'application/octet-stream' });
  fs.createReadStream(file).pipe(res);
}).listen(8101, '127.0.0.1');
const web = spawn('node', ['server/index.js'], { env: { ...process.env, PORT: '8102', DATA_CDN: 'off' }, stdio: 'inherit' });
const chrome = spawn('google-chrome', ['--headless=new', '--no-sandbox', '--remote-debugging-port=9333',
  '--user-data-dir=/tmp/storesafe-chrome', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist',
  '--window-size=1280,720', 'about:blank'], { stdio: 'ignore' });
const stop = () => { chrome.kill(); web.kill(); files.close(); files.closeAllConnections?.(); };

// What the app's page finds in the native shell: an Android phone with AdMob.
const SHELL = `globalThis.Capacitor = { isNativePlatform: () => true, getPlatform: () => 'android',
  isPluginAvailable: () => true, nativePromise: async () => ({ canRequestAds: true }) };`;

const LOOK = `(() => {
  // The battle's chat line is only drawn while a captain is typing in it.
  document.getElementById('mp-chat')?.classList.add('typing');
  // Shown if every box round it is, whichever of the screens is up.
  const seen = (q) => { const el = document.querySelector(q); if (!el) return null;
    for (let n = el; n && n !== document.body; n = n.parentElement) {
      if (n.classList.contains('screen') || n.id === 'mp-chat' || n.id === 'hud') break;
      if (getComputedStyle(n).display === 'none') return false; }
    return true; };
  const out = {};
  for (const [k, q] of Object.entries({ guest: '#gate-guest', apple: '#gate-apple', google: '#gate-google',
    lobbyChat: '#mpl-chat-form', battleChat: '#mp-chat-form', chatButton: '#mp-chat-open',
    design: '[data-mod-tab="design"]', mine: '[data-mod-tab="mine"]', saved: '[data-mod-tab="saved"]', market: '[data-mod-tab="market"]',
    ships: '[data-premium="ships"]', special: '[data-premium="special"]', monsterOption: '#opt-mo-ally' })) out[k] = seen(q);
  document.getElementById('mp-chat')?.classList.remove('typing');
  out.chatButton = seen('#mp-chat-open');
  out.note = document.getElementById('gate-note')?.textContent;
  out.errors = globalThis.__errs;
  return out; })()`;

async function open(url, shell, picture) {
  const t = await (await fetch(`http://127.0.0.1:9333/json/new?${encodeURIComponent('about:blank')}`, { method: 'PUT' })).json();
  const ws = new WebSocket(t.webSocketDebuggerUrl);
  await new Promise((r) => { ws.onopen = r; });
  let id = 0;
  const waiting = new Map();
  ws.onmessage = (e) => { const m = JSON.parse(e.data); waiting.get(m.id)?.(m); waiting.delete(m.id); };
  const send = (method, params = {}) => new Promise((r) => { waiting.set(++id, r); ws.send(JSON.stringify({ id, method, params })); });
  const run = async (expression) => {
    const r = await send('Runtime.evaluate', { expression, returnByValue: true, awaitPromise: true });
    if (r.result?.exceptionDetails) throw new Error(JSON.stringify(r.result.exceptionDetails).slice(0, 400));
    return r.result?.result?.value;
  };
  await send('Page.enable');
  await send('Emulation.setDeviceMetricsOverride', { width: 960, height: 540, deviceScaleFactor: 1, mobile: true });
  await send('Page.addScriptToEvaluateOnNewDocument', { source: `globalThis.__errs = [];
    addEventListener('error', (e) => __errs.push(String(e.message)));
    addEventListener('unhandledrejection', (e) => __errs.push('promise: ' + String(e.reason?.message || e.reason)));
    ${shell ? SHELL : ''}` });
  await send('Page.navigate', { url });
  let up = false;
  for (let i = 0; i < 75 && !up; i++) { await wait(2000); up = await run('!!(globalThis.__title && globalThis.__mp)').catch(() => false); }
  const look = await run(LOOK);
  look.started = up;
  fs.mkdirSync('storesafe-pictures', { recursive: true });
  const snap = async (n) => {
    const s = await send('Page.captureScreenshot', { format: 'jpeg', quality: 70 });
    if (s.result?.data) fs.writeFileSync(`storesafe-pictures/${picture}-${n}.jpg`, Buffer.from(s.result.data, 'base64'));
  };
  await snap('gate');
  if (up) {
    // Chat, tried by hand: nothing goes out, and nothing but notices comes in.
    look.chat = await run(`(() => { const m = __mp; const sent = []; const was = m.send; m.send = (x) => { sent.push(x); return true; };
      document.getElementById('mpl-chat-input').value = 'hello';
      document.getElementById('mpl-chat-form').dispatchEvent(new Event('submit', { cancelable: true }));
      m.onChat({ from: 'Somebody', msg: 'a player said this', team: 0 });
      m.onChat({ from: 'Lobby', msg: 'has come aboard', sys: 1 });
      m.send = was; const text = document.getElementById('mpl-chat-log').textContent; m.chatLog = [];
      return { sent: sent.length, player: text.includes('a player said'), notice: text.includes('come aboard') }; })()`);
    // Fleet VS Fleet's list of ships, as a captain is offered it.
    look.picker = await run(`(() => { const d = document.createElement('div'); __mp.buildShipPicker(d, 'fletcher', () => {});
      return { ships: d.children.length, monster: /Monster One/.test(d.textContent) }; })()`);
    for (const s of ['title', 'premium', 'modding', 'mplobby', 'options']) {
      await run(`(() => { for (const e of document.querySelectorAll('.screen')) e.classList.toggle('active', e.id === 'screen-${s}'); })()`);
      await wait(700);
      await snap(s);
    }
  }
  ws.close();
  return look;
}

try {
  for (let i = 0; i < 40; i++) { try { await fetch('http://127.0.0.1:9333/json/version'); await fetch('http://127.0.0.1:8102/healthz'); break; } catch { await wait(1000); } }
  const app = await open('http://127.0.0.1:8101/', true, 'android');
  console.log('ANDROID TEST BUILD', JSON.stringify(app, null, 1));
  const page = await open('http://127.0.0.1:8102/', false, 'web');
  console.log('WEB GAME', JSON.stringify(page, null, 1));
  const gone = ['apple', 'google', 'lobbyChat', 'battleChat', 'chatButton', 'saved', 'market', 'special', 'monsterOption'];
  const kept = ['guest', 'design', 'mine', 'ships'];
  for (const k of gone) { assert.equal(app[k], false, `the test build shows ${k}`); assert.equal(page[k], true, `the web game lost ${k}`); }
  for (const k of kept) { assert.equal(app[k], true, `the test build lost ${k}`); assert.equal(page[k], true, `the web game lost ${k}`); }
  assert.ok(app.started && page.started, 'both reached the title');
  assert.deepEqual(app.chat, { sent: 0, player: false, notice: true });
  assert.deepEqual(page.chat, { sent: 1, player: true, notice: true });
  assert.equal(app.picker.monster, false);
  assert.equal(page.picker.monster, true);
  assert.equal(page.picker.ships - app.picker.ships, 1);
  console.log('STORE CHECK PASSED');
} catch (e) {
  console.log('STORE CHECK FAILED', e.message);
  process.exitCode = 1;
} finally { stop(); setTimeout(() => process.exit(), 500); }
