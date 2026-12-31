// Photographs the New Year event's pages in the Chrome on the machine, into shots/.
//   node test/newyear-shots.mjs phone|upright|pad|desk [quality]
import { spawn } from 'node:child_process';
import fs from 'node:fs';
import WebSocketNode from 'ws';

const [, , size = 'phone', quality = 'medium'] = process.argv;
const [width, height, scale] = { phone: [844, 390, 2], upright: [390, 844, 2], pad: [1180, 820, 1], desk: [1440, 810, 1] }[size];
const PORT = 8200 + ['phone', 'upright', 'pad', 'desk'].indexOf(size), DBG = PORT + 1000;
const wait = (ms) => new Promise((r) => { setTimeout(r, ms); });
fs.mkdirSync('shots', { recursive: true });
const server = spawn('node', ['server/index.js'], { env: { ...process.env, PORT: String(PORT), DATA_CDN: 'off' }, stdio: 'inherit' });
const over = spawn('node', ['server/index.js'], { env: { ...process.env, PORT: String(PORT + 50), DATA_CDN: 'off', EVENT_ENDS: '2026-12-31T00:00:30+08:00' }, stdio: 'inherit' });
const chrome = spawn('google-chrome', ['--headless=new', '--no-sandbox', `--remote-debugging-port=${DBG}`, `--user-data-dir=/tmp/shots-${size}`,
  '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--mute-audio', `--window-size=${width},${height}`, 'about:blank'], { stdio: 'ignore' });
for (const u of [`http://127.0.0.1:${DBG}/json/version`, `http://127.0.0.1:${PORT}/healthz`]) for (let i = 0; i < 90; i++) { try { if ((await fetch(u)).ok) break; } catch { /* not yet */ } await wait(1000); }
const t = await (await fetch(`http://127.0.0.1:${DBG}/json/new?about:blank`, { method: 'PUT' })).json();
const ws = new WebSocketNode(t.webSocketDebuggerUrl, { maxPayload: 1e9 });
await new Promise((r) => { ws.onopen = r; });
let id = 0; const waiting = new Map();
ws.onmessage = (e) => {
  const m = JSON.parse(e.data); if (m.id) { waiting.get(m.id)?.(m); waiting.delete(m.id); }
  if (m.method === 'Runtime.consoleAPICalled' && /warn|error/.test(m.params.type)) console.log(size, 'console', m.params.args.map((a) => a.value || a.description || '').join(' ').slice(0, 400));
  if (m.method === 'Runtime.exceptionThrown') console.log(size, 'threw', JSON.stringify(m.params.exceptionDetails.exception?.description || '').slice(0, 400));
};
const send = (method, params = {}) => new Promise((r) => { waiting.set(++id, r); ws.send(JSON.stringify({ id, method, params })); });
const run = async (expression) => { const r = await send('Runtime.evaluate', { expression, returnByValue: true, awaitPromise: true }); if (r.result?.exceptionDetails) console.log(size, 'said', JSON.stringify(r.result.exceptionDetails).slice(0, 300)); return r.result?.result?.value; };
const till = async (what, secs) => { for (let i = 0; i < secs; i++) { if (await run(what)) return true; await wait(1000); } console.log(size, 'gave up on', what); return false; };
const shot = async (name) => { const r = await send('Page.captureScreenshot', { format: 'jpeg', quality: 86 }); if (r.result?.data) { fs.writeFileSync(`shots/${size}-${name}.jpg`, Buffer.from(r.result.data, 'base64')); console.log(size, name, Math.round(performance.now() / 1000)); } };
await send('Page.enable'); await send('Runtime.enable');
await send('Emulation.setDeviceMetricsOverride', { width, height, deviceScaleFactor: scale, mobile: size !== 'desk' });
if (size !== 'desk') await send('Emulation.setTouchEmulationEnabled', { enabled: true });
await send('Page.addScriptToEvaluateOnNewDocument', { source: `try { localStorage.setItem('steel-currents:settings', JSON.stringify({ quality: '${quality}' })); } catch {}` });
await send('Page.navigate', { url: `http://127.0.0.1:${PORT + 50}/` }); await wait(6000); await shot('9-over');
await send('Page.navigate', { url: `http://127.0.0.1:${PORT}/` });
await wait(7000); await shot('1-letter');
await till('!!globalThis.__title?.strike', 200);
await run(`document.getElementById('event-go').click()`);
// Shells put up now and carried on to their best moment, whatever the frame rate.
const show = (scene, more = '') => run(`(() => { const s = ${scene}, f = s.nyFire; if (!f) return 'no fireworks, off ' + s.nyOff; ${more} for (let i = 0; i < 33; i++) f.update(0.1, s.camera); s.nyNext = 60; return f.shells.filter((q) => q.on).length + ' up'; })()`);
await run(`__title.clock = Math.max(__title.clock, 3); 1`); await till('__title.fade.material.opacity < 0.05', 60); await wait(2000);
console.log(size, 'title', await show('__title', `f.volley(s.camera, 5, { wide: 0.5, high: [0.2, 0.36], size: [220, 370], over: 0.6 });`)); await wait(600); await shot('2-title');
console.log(size, 'title', await show('__title', `f.year(s.camera); f.volley(s.camera, 3, { wide: 0.6, over: 0.4 });`)); await wait(600); await shot('3-title-year');
await run(`document.querySelector('[data-action="options"]').click()`); await wait(1500); await shot('4-options');
await run(`document.querySelector('#screen-options [data-action="back"]').click(); document.querySelector('[data-action="custom"]').click()`); await wait(1500); await shot('5-custom');
await run(`__net.send({ t: 'custom', classId: 'bismarck', allies: 2, enemies: 2, allyClasses: ['hipper', 'z1'], enemyClasses: ['kgv', 'fiji'], mapId: 'open_ocean', name: 'Captain', time: 'night', weather: 'sunny' })`);
if (await till('!!globalThis.__battle?.scene?.nyFire', 240)) {
  await till(`document.getElementById('boot').classList.contains('gone') || document.getElementById('boot').classList.contains('done')`, 60); await wait(5000);
  console.log(size, 'battle', await show('__battle.scene', `f.volley(s.camera, 4, { wide: 0.5, over: 0.7 });`)); await wait(900); await shot('6-battle');
  console.log(size, 'dressed', await run(`JSON.stringify([...__battle.scene.nyDress.live.values()].map((d) => [d.id, d.g.visible, d.g.children.map((c) => c.visible)]))`), 'cam', await run(`(() => { const c = __battle.scene.camera, v = [...__battle.scene.shipViews.values()].find((q) => q.isSelf); return [c.fov, c.position.distanceTo(v.group.position)].join(); })()`));
  // Alongside her, for the flags and the lamps.
  const by = (d, y, a) => `(() => { const s = __battle.scene, v = [...s.shipViews.values()].find((q) => q.isSelf), L = 251; const was = s.render; if (!s.nyWas) s.nyWas = was; s.render = function () { const c = this.camera, g = v.group, h = g.rotation.y + ${a}; c.position.set(g.position.x + Math.sin(h) * ${d}, ${y}, g.position.z + Math.cos(h) * ${d}); c.lookAt(g.position.x, 22, g.position.z); c.fov = 45; c.updateProjectionMatrix(); c.updateMatrixWorld(true); return s.nyWas.call(this); }; return 1; })()`;
  await run(by(230, 26, 1.1)); await wait(3500); await show('__battle.scene', `f.volley(s.camera, 5, { wide: 0.5, over: 0.7 });`); await wait(900); await shot('7-ship');
  await run(`__battle.scene.render = __battle.scene.nyWas; 1`);
  await run(`import('/js/newyear/index.js').then((m) => { m.celebrate(); return 1; })`); await wait(6000);
  console.log(size, 'victory', await show('__battle.scene')); await wait(500); await shot('8-victory');
}
ws.close(); chrome.kill(); server.kill(); over.kill(); setTimeout(() => process.exit(0), 500);
