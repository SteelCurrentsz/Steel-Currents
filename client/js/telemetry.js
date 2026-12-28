// The figures: what a frame costs and what the graphics card is holding, once
// a second. Off unless asked for (Options, or ?perf=1 on the address), and
// while it is off nothing is counted but the bytes (render/cardwatch.js).
//
// `window.__perf` is for the console: `now()` the last figures, `log` the last
// ten minutes of them, `lose()` and `restore()` take the graphics away and give
// them back as an iPad does.

import { cardHolds, countDraws } from './render/cardwatch.js';

const MB = 1048576;
const SLOTS = 1200;
const times = new Float32Array(SLOTS);
const log = [];
let on = false, el = null, n = 0, since = 0, was = null, last = null, ask = null;

/** `now` is asked for the renderer and the governor's scale each second. */
export function telemetry(source) {
  ask = source;
  let taken = null;
  window.__perf = {
    now: () => last || read(1), log,
    show: showFigures,
    lose() { taken = ask().renderer.getContext().getExtension('WEBGL_lose_context'); taken?.loseContext(); },
    restore() { taken?.restoreContext(); },
  };
}

export function showFigures(want) {
  on = !!want;
  if (on && !el) {
    el = document.createElement('pre');
    el.id = 'figures';
    document.body.append(el);
  }
  if (el) el.hidden = !on;
  n = 0; since = 0; was = null;
  if (ask && !on) countDraws(ask().renderer.getContext(), false);
}

function read(secs) {
  const { renderer, scale } = ask(), gl = renderer.getContext();
  const s = countDraws(gl, on), m = cardHolds(gl), info = renderer.info;
  const drawn = was && was.gl === gl ? { calls: s.calls - was.calls, tris: s.tris - was.tris } : null;
  was = s && { gl, calls: s.calls, tris: s.tris };
  let sum = 0;
  for (let i = 0; i < n; i++) sum += times[i];
  const sorted = times.slice(0, n).sort();
  return {
    fps: n / secs, avg: n ? sum / n : 0, p99: n ? sorted[Math.min(n - 1, Math.floor(n * 0.99))] : 0,
    calls: drawn && n ? drawn.calls / n : 0, tris: drawn && n ? drawn.tris / n : 0,
    programs: info.programs?.length || 0, geometries: info.memory.geometries,
    textures: m?.nTextures || 0, ratio: renderer.getPixelRatio(), scale,
    width: m?.width || 0, height: m?.height || 0,
    card: m && { total: m.total / MB, textures: m.textures / MB, buffers: m.buffers / MB, targets: m.targets / MB, screen: m.screen / MB },
    heap: performance.memory ? performance.memory.usedJSHeapSize / MB : null,
  };
}

/** Called every frame with how long it was, in seconds. */
export function countFrame(interval) {
  if (!on || !ask) return;
  if (n < SLOTS) times[n++] = interval * 1000;
  since += interval;
  if (since < 1) return;
  const f = last = read(since);
  n = 0; since = 0;
  log.push(f);
  if (log.length > 600) log.shift();
  const c = f.card, r = Math.round;
  el.textContent = `${f.fps.toFixed(0)} fps   ${f.avg.toFixed(1)} ms   p99 ${f.p99.toFixed(1)}\n`
    + `${r(f.calls)} calls   ${(f.tris / 1e6).toFixed(2)}M tris\n`
    + `${f.geometries} geo   ${f.textures} tex   ${f.programs} prog\n`
    + (c ? `GPU ${r(c.total)} MB   tex ${r(c.textures)}  buf ${r(c.buffers)}  rt ${r(c.targets + c.screen)}\n` : '')
    + `${f.width}x${f.height}  @${f.ratio.toFixed(2)}  x${f.scale.toFixed(2)}`
    + (f.heap ? `\nheap ${r(f.heap)} MB` : '');
}
