// Boot, screen flow and the single render loop shared by the title scene and
// the battle.

import { watchCard, cardLost } from './render/cardwatch.js';   // (before anything is built: it knows normals by their being hung)
import { reopenSheets, sheetsFor } from './render/sheets.js';
import { telemetry, showFigures, countFrame } from './telemetry.js';
import { letGoBoards } from './render/boardgl.js';
import { GPU, setGpuLevel } from './render/gpusafe.js';
import * as THREE from '../../vendor/three.module.js';
import { TitleScene, titleSceneId } from './menu.js';
import { ShipyardScene, hullSheet, armsSheet } from './shipyard.js';
import { loadEverything, mbText } from './loadgate.js';
import { loadShips, shipReady, fleetReady, preloadShips, quietDuringBattle } from './render/ships.js';
import { batteryReady, loadBatteries } from './render/batteryModel.js';
import { loadLand } from './render/land.js';
import { loadTown } from './render/townskin.js';
import { BatteryScene, mountingSheet, ordnanceSheet, tankSheet } from './battery.js';
import { BomberScene } from './bomberyard.js';
import { BATTERIES, BATTERY_ORDER, TANK_ORDER, TANKS, tankRoom } from '../../shared/batteries.js';
import { BOMBERS, BOMBER_ORDER, bomberOrder, airframeSheet, payloadSheet } from '../../shared/bombers.js';
import { Battle } from './game.js';
import { LocalNet } from './localnet.js';
import { Multiplayer } from './multiplayer.js';
import { ReplayNet } from './replaynet.js';
import { Input } from './input.js';
import { TouchControls, isTouchDevice } from './touch.js';
import * as fullscreen from './fullscreen.js';
import { Briefing, FLEET_MAX, BOMBER_MAX, ESCORT_MAX } from './briefing.js';
import { LayoutMap } from './layout.js';
import { phoneHud } from './phonehud.js';
import { LoadoutPanel } from './loadouts.js';
import { ScriptEditor } from './scripteditor.js';
import { DeployMap } from './deploy.js';
import { paintTitleChart } from './worldmap.js';
import { audio } from './audio.js';
import { ICON } from './icons.js';
import * as account from './account.js';
import { getSettings, setSettings, currentQuality, fxWanted } from './settings.js';
import { setCullPixels } from './render/pixelcull.js';
import { setLodPx, forgetLods } from './render/lod.js';
import { SHIP_CLASSES, SHIP_ORDER, PREMIUM_ORDER, SPECIAL_ORDER, WWI_ORDER, WWII_ORDER, MODERN_ORDER, CIVIL_ORDER } from '../../shared/ships.js';
import { MONSTER } from '../../shared/monster.js';
import { ADS_REQUIRED, gateOpen, gateState, watchAdForGate, afterBattle, SCRAPS, onScraps, scrapsBalance, scrapsState, watchAdForScraps } from './premium.js';
import { registerAll as registerDesigns, designIds } from './designs.js';
import { openModding, initModding, pauseModding } from './modding.js';
import { tapsWhileHeld } from './tap.js';
import { TUTORIAL, TUTORIAL_REWARD, TutorialCoach, tutorialState } from './tutorial.js';
import { KNOTS } from '../../shared/math.js';
import { MAP_PRESETS } from '../../shared/world.js';
import { normaliseAirGroup, defaultAirGroup, normaliseVls, defaultVls, vlsKinds, vlsCells } from '../../shared/sim.js';

// The designs kept on this device, built into their classes before anything
// -- a fleet restored from last time, the yard -- looks for them.
registerDesigns();

/**
 * The loading screen.
 *
 * It is in the markup and up from the moment the page is parsed, so it is on
 * the screen before any of this module has run. Everything that takes visible
 * time -- building the harbour at start-up, building a fleet on sortie --
 * reports through here, and the bar moves because the game has reached a
 * stage rather than because a timer said so.
 *
 * `hold` is the part that matters and the part that is easy to get wrong: a
 * browser will not repaint between a style change and the blocking work that
 * follows it on the same task, so showing this and then building a fleet in
 * the next statement shows nothing at all. Two frames are waited for -- one to
 * get the change into a paint, one to be sure that paint happened -- and only
 * then is the work done.
 */
const boot = {
  el: document.getElementById('boot'),
  fill: document.getElementById('boot-fill'),
  line: document.getElementById('boot-say'),
  mem: document.getElementById('boot-mem'),
  say(text, at) {
    if (this.line) this.line.textContent = text;
    if (this.fill && at != null) this.fill.style.width = `${Math.round(at * 100)}%`;
  },
  /** The bytes in and the bytes there are, over the bar and as the bar. */
  bytes(have, total) {
    if (!(total > 0)) return;
    if (this.mem) this.mem.textContent = mbText(have, total);
    if (this.fill) this.fill.style.width = `${(100 * Math.min(1, have / total)).toFixed(2)}%`;
  },
  show(text) {
    if (!this.el) return;
    if (this.mem) this.mem.textContent = '';
    this.el.classList.remove('gone', 'done', 'stuck');
    this.say(text, 0.06);
  },
  done() {
    if (!this.el) return;
    this.say('Ready', 1);
    this.el.classList.add('gone');
    setTimeout(() => this.el.classList.add('done'), 500);
  },
  /** Paint, then do the work, then take the screen down -- when the work
   *  is done, if what it hands back is a promise of the rest of it. */
  hold(text, work) {
    this.show(text);
    requestAnimationFrame(() => requestAnimationFrame(() => {
      let rest = null;
      try { rest = work(); } finally {
        if (rest && typeof rest.then === 'function') rest.then(() => this.done(), () => this.done());
        else this.done();
      }
    }));
  },
};

// The title's wordmark is filled with a chart of the North Atlantic; it is
// drawn once, off the critical path, and the ruled chart the letters start
// with stands in until it is.
setTimeout(() => {
  try { paintTitleChart(); } catch (e) { console.warn('title chart', e); }
}, 0);

// A context the browser has already taken back answers every question about
// itself with null, and three.js's first question -- how precise its shaders
// can be -- then threw on the way in: "null is not an object", and the game
// never started. Safari does this on a page opened while it is short of
// graphics memory, or in a frame that has just let another one go. Asked of a
// lost context, the answer is now the ordinary one, so the renderer can be
// built and the context given back when the browser restores it.
for (const C of [globalThis.WebGL2RenderingContext, globalThis.WebGLRenderingContext]) {
  const ask = C && C.prototype.getShaderPrecisionFormat;
  if (!ask || ask.patched) continue;
  const safe = function (...args) {
    return ask.apply(this, args) || { precision: 23, rangeMin: 127, rangeMax: 127 };
  };
  safe.patched = true;
  C.prototype.getShaderPrecisionFormat = safe;
}

// Lighter graphics on a device whose graphics card has already let the game
// go: a level for every time it has happened (see gpusafe.js for what each
// leaves out), kept for a week from the last time, so the next battle on the
// same iPad does not go the same way -- and then tried again at full quality.
// A new name: what earlier builds stored was put there by a crash that the
// shader it came from no longer has in it, and it left a device drawing at
// half its resolution with no antialiasing -- a pixelated game -- for a week.
const SAFE_KEY = 'steel-currents:gpu-safe-2';
try { localStorage.removeItem('steel-currents:gpu-safe'); } catch { /* private mode */ }
function safeState() {
  try {
    const raw = localStorage.getItem(SAFE_KEY);
    if (!raw) return { t: 0, level: 0 };
    const v = JSON.parse(raw);
    if (!(Date.now() - v.t < 7 * 864e5)) return { t: 0, level: 0 };
    return { t: v.t, level: Math.max(0, Math.min(3, v.level | 0)) };
  } catch { return { t: 0, level: 0 }; }
}
function safeGraphics() { return GPU.level >= 2; }
let steppedAt = 0;
/** One level lighter -- not twice for the one loss -- and remembered. */
function goSafe() {
  const now = Date.now();
  if (now - steppedAt < 10000) return;
  steppedAt = now;
  const level = Math.min(3, GPU.level + 1);
  setGpuLevel(level);
  try { localStorage.setItem(SAFE_KEY, JSON.stringify({ t: now, level })); } catch { /* private mode */ }
  if (level >= 3 && getSettings().quality !== 'low') setSettings({ quality: 'low' });
}
setGpuLevel(safeState().level);

/**
 * A renderer, on a context that is actually there. A canvas whose context
 * has been lost keeps that lost context, so each further try is on a fresh
 * canvas in its place, asking for less each time.
 */
// Whether three.js reads back every shader's compile log the first time it is
// drawn. Reading it makes the page wait, there and then, for the graphics
// driver to finish compiling that shader -- and the game has nearly two
// hundred of them, most first drawn in the middle of a battle when a shell
// lands or a fire starts. Every one was a hitch: in a profile of a fleet
// action a sixth of the main thread was spent waiting on these logs. The
// shaders are the same on every device, so the check is for whoever is
// working on them: add ?shaders to the address to have it back.
const CHECK_SHADERS = /[?&]shaders\b/.test(location.search);
function quiet(r) {
  if (r && r.debug) r.debug.checkShaderErrors = CHECK_SHADERS;
  try { if (r) { watchCard(r.getContext()); sheetsFor(r.getContext()); } } catch (e) { console.warn('Steel Currents: card watch', e); }
  return r;
}
function makeRenderer(at = document.getElementById('stage')) {
  // Potato mode keeps antialiasing: without it every hull and mast is a
  // staircase, which is most of what made it look pixelated, and on the
  // tile-based GPUs in phones and tablets the multisampling is resolved on
  // chip and costs very little. Only a graphics card that has already let go
  // of the page draws without it.
  const asks = safeGraphics()
    ? [{ antialias: false }, { antialias: false, powerPreference: 'low-power' }]
    : [
      { antialias: true, powerPreference: 'high-performance' },
      { antialias: false },
      { antialias: false, powerPreference: 'low-power' },
    ];
  let made = null;
  for (let i = 0; i < asks.length; i++) {
    try {
      made = new THREE.WebGLRenderer({ canvas: at, ...asks[i] });
      const gl = made.getContext();
      if (gl && !gl.isContextLost()) return quiet(made);
    } catch (e) {
      console.error('Steel Currents: renderer', e);
    }
    if (i === asks.length - 1) break;
    try { made && made.dispose(); } catch {}
    at = freshCanvas(at);
  }
  // Nothing better on offer: the last one, which three.js restores when the
  // browser gives the context back.
  if (made) return quiet(made);
  try { return quiet(new THREE.WebGLRenderer({ canvas: at, antialias: false })); } catch { return null; }
}

/** A new canvas in the old one's place, with its id and its classes. */
function freshCanvas(old) {
  const fresh = old.cloneNode(false);
  old.replaceWith(fresh);
  return fresh;
}

// The renderer every screen is handed is this, and not the WebGL renderer
// itself: a stand-in that passes everything on to whichever renderer is
// current. When the graphics card takes the battle's context back and the
// browser does not give it back -- an iPad, often, and then the battle is a
// black screen under the HUD for good -- a new renderer is built on a new
// canvas and put behind the stand-in, and every screen goes on drawing
// through the same object it always had. Everything it draws is sent to the
// new context again the first time it is drawn there.
/**
 * Whether the browser will give this page a graphics context that works.
 *
 * An iPad whose graphics went down a moment ago -- in this page or another --
 * hands out contexts that are already lost for a while afterwards, and every
 * question asked of one is answered with null. The renderer cannot be built
 * on that: it is the "null is not an object" that stopped the game on the
 * start screen. So it is asked first, on a canvas of its own that is given
 * straight back.
 */
function graphicsUp() {
  try {
    const c = document.createElement('canvas');
    const gl = c.getContext('webgl2') || c.getContext('webgl');
    const up = !!gl && !gl.isContextLost();
    gl?.getExtension('WEBGL_lose_context')?.loseContext();
    return up;
  } catch { return false; }
}

/**
 * Wait for the graphics to come back, saying so, and start again when they do.
 * Not a reload loop: after a few tries in a couple of minutes it stops and
 * says what will help.
 */
function waitForGraphics() {
  globalThis.__waitingForGraphics = true;
  const say = (msg) => {
    const el = document.getElementById('boot');
    el?.classList.remove('gone', 'done');
    el?.classList.add('stuck');
    const t = document.getElementById('boot-say');
    if (t) t.textContent = msg;
  };
  let tries = [];
  try { tries = JSON.parse(sessionStorage.getItem('steel-currents:gpu-wait') || '[]'); } catch { /* none */ }
  tries = tries.filter((t) => Date.now() - t < 120000);
  if (tries.length >= 4) {
    say('The graphics have not come back. Close the browser completely (swipe it away in the app '
      + 'switcher) and open it again, then reopen the game.');
    return;
  }
  say('Waiting for the graphics to recover\u2026');
  // A browser that has had its graphics go down under a page more than once
  // stops giving that page working graphics at all until it is closed and
  // opened again -- Safari does, and so does every browser on an iPad, which
  // is Safari underneath. Waiting will not bring them back, so after a little
  // while the captain is told what will.
  const began = Date.now();
  const poll = setInterval(() => {
    if (Date.now() - began > 15000) {
      say('The browser has switched off 3D graphics for this page. Close the browser completely '
        + '(swipe it away in the app switcher) and open it again, then reopen the game.');
    }
    if (!graphicsUp()) return;
    clearInterval(poll);
    tries.push(Date.now());
    try { sessionStorage.setItem('steel-currents:gpu-wait', JSON.stringify(tries)); } catch { /* private */ }
    location.reload();
  }, 1000);
}

if (!graphicsUp()) {
  waitForGraphics();
  // Nothing below can run without a context. (The boot screen's own error
  // handler knows this one and says nothing over the message above.)
  throw new Error('Steel Currents: waiting for the graphics to recover');
}

let real = makeRenderer();
if (!real || real.getContext().isContextLost()) {
  waitForGraphics();
  throw new Error('Steel Currents: waiting for the graphics to recover');
}
const bound = new Map();
const renderer = new Proxy({}, {
  get(_, k) {
    const v = real[k];
    if (typeof v !== 'function') return v;
    let f = bound.get(k);
    if (!f || f.of !== real) { f = v.bind(real); f.of = real; bound.set(k, f); }
    return f;
  },
  set(_, k, v) { real[k] = v; return true; },
  has(_, k) { return k in real; },
});
let canvas = real.domElement;
renderer.setClearColor(0x050c16);
renderer.outputColorSpace = THREE.SRGBColorSpace;
renderer.toneMapping = THREE.ACESFilmicToneMapping;
renderer.toneMappingExposure = 1.04;

// Every battle is hosted here, in the tab: the simulation, the bot captains
// and the room they fight in all run on this device, so the game plays with
// no connection at all -- in an aeroplane, at sea, with the wifi off. The
// battle service is for other human captains, and the one mode that will need
// it is Multiplayer Battle, which is not in the game yet; when it is, it gets
// a socket of its own (net.js) for that mode alone.
const net = new LocalNet();
window.__net = net;   // a handle for the console, like __battle

/**
 * The classes a battle about to be joined can have in it. A custom battle
 * names every hull on both sides, so only those are waited for -- not the
 * forty megabytes of every ship in the game. A battle that fills itself with
 * bots of no particular class could have any of them.
 */
/**
 * Every bot hull a battle will sail, named before it is asked for.
 *
 * A quick battle used to leave its bots' classes to the room, which drew
 * each from the whole list -- so before it could be joined, every ship in the
 * game had to be fetched, forty-odd megabytes, for the eight that would
 * actually sail. The same draw is made here instead, and the battle is asked
 * for with the fleets named: only their hulls come down.
 */
function namedFleet(m) {
  const draw = (n) => Array.from({ length: Math.max(0, n) },
    () => SHIP_ORDER[Math.floor(Math.random() * SHIP_ORDER.length)]);
  if (m.t === 'quickmatch' || m.t === 'joinRoom') {
    return {
      ...m,
      allyClasses: Array.isArray(m.allyClasses) ? m.allyClasses : draw(3),
      enemyClasses: Array.isArray(m.enemyClasses) ? m.enemyClasses : draw(4),
    };
  }
  if (m.t === 'custom') {
    const out = { ...m };
    if (!Array.isArray(m.allyClasses)) out.allyClasses = draw(m.allies ?? 3);
    if (!Array.isArray(m.enemyClasses)) out.enemyClasses = draw(Math.max(1, m.enemies ?? 4));
    return out;
  }
  return m;
}
function fleetOf(m) {
  if (m.t === 'custom' || m.t === 'quickmatch' || m.t === 'joinRoom') {
    const allies = Array.isArray(m.allyClasses) ? m.allyClasses : null;
    const enemies = Array.isArray(m.enemyClasses) ? m.enemyClasses : null;
    const named = allies && enemies
      && (m.allies == null || m.allies <= allies.length)
      && (m.enemies == null || m.enemies <= enemies.length);
    if (named) return [...new Set([m.classId, ...allies, ...enemies].filter(Boolean))];
  }
  // Her own hull too, which may be one from the Premium Equipment store and
  // so in no fleet a bot is drawn from.
  return [...new Set([m.classId, ...SHIP_ORDER].filter(Boolean))];
}
/**
 * A page loaded before the game was last published asks for its ships by the
 * names they had then, and once those are gone every battle with one of them
 * in it fails to load. A module that will not import is that, far more often
 * than it is the connection: so the page is reloaded onto the current build,
 * once -- a second failure inside a minute is a real fault and is reported.
 */
function staleBuild(e) {
  const msg = String((e && e.message) || e || '');
  if (!/dynamically imported module|Importing a module script failed|error loading dynamically/i.test(msg)) {
    return false;
  }
  let last = 0;
  try { last = Number(sessionStorage.getItem('steel-currents:reloaded') || 0); } catch { /* private */ }
  if (Date.now() - last < 60000) return false;
  try { sessionStorage.setItem('steel-currents:reloaded', String(Date.now())); } catch { /* private */ }
  toast('The game has been updated. Reloading…');
  setTimeout(() => location.reload(), 800);
  return true;
}

// Every battle a captain starts carries his friendly fire setting with it.
// And none is joined until the aircraft every battle builds to fly are in
// (see loadShips): the room starts the moment it is joined. Its ships are
// waited for too, but not forever: a hull the line cannot bring in -- no
// signal, or one too weak to bring five megabytes in -- is drawn as the hull
// generated off her class (see buildModel), and the battle goes ahead.
//
// How long, from the moment a battle is asked for, it waits for its hulls
// before it sails with stand-ins for the rest (each keeps coming down, and is
// put in her place the moment it lands); and how long it waits for the aircraft,
// which it cannot sail without, before telling the captain so rather than
// leaving him at the loading screen.
const HULL_GRACE = 10000;
const PLANE_PATIENCE = 45000;
{
  const send = net.send.bind(net);
  net.send = (m) => {
    if (!(m && (m.t === 'quickmatch' || m.t === 'custom' || m.t === 'joinRoom'))) return send(m);
    m = namedFleet(m);
    const asked = Date.now();
    const go = () => send({
      ...m,
      ff: getSettings().friendlyFire === true,
      ur: getSettings().ultraRealism === true,
      // Arcade battles: whether to keep spotting, and radar's solution.
      as: getSettings().arcadeSpotting === true,
      ar: getSettings().arcadeRadar === true,
    });
    const need = fleetOf(m);
    // The guns ashore are waited for with the hulls, and no longer than they
    // are: one that is late stands up when its model lands.
    const shore = [...(m.allyGuns || []), ...(m.enemyGuns || [])].filter((id) => typeof id === 'string');
    if (fleetReady(need) && shore.every(batteryReady)) return go();
    boot.show('Bringing up the fleet');
    let settled = false;
    const sail = () => {
      if (settled) return;
      settled = true;
      clearTimeout(patience);
      if (!fleetReady(need)) toast('Some ships are drawn plain until their hulls finish downloading.');
      go();
    };
    const fail = (e) => {
      if (settled) return;
      settled = true;
      clearTimeout(patience);
      console.error('Steel Currents: the aircraft would not load', e);
      if (e && staleBuild(e)) return;
      boot.done();
      toast(navigator.onLine === false
        ? 'The aircraft are not on this device yet. Open the game once with a connection and they will be kept for offline play.'
        : 'The connection is too weak to bring the aircraft in yet. They are still coming down, try again in a moment.');
    };
    const patience = setTimeout(() => fail(new Error('timed out')), PLANE_PATIENCE);
    // Her own hull first: it is the one the captain is looking at, and on a
    // slow line it should not be sharing it with seven others.
    const own = m.classId ? loadShips([m.classId]).catch(() => {}) : Promise.resolve();
    const ships = own.then(() => Promise.all([loadBatteries(shore).catch(() => {}),
      loadLand(currentQuality().particles < 1 ? 0.5 : 1),
      loadTown(currentQuality().particles < 1 ? 256 : 512).catch((e) => { console.warn('Steel Currents: the town\'s surfaces would not load', e); }),
      loadShips(need, (n, of) => boot.say('Bringing up the fleet', 0.06 + 0.84 * (n / of)))]))
      .catch((e) => { console.warn('Steel Currents: some hulls would not load', e); });
    // The aircraft: no battle goes without them.
    loadShips([]).then(() => {
      // One budget, counted from the moment Sortie was pressed -- not a fresh
      // one after the aircraft -- so no battle waits more than ten seconds on
      // a hull.
      const left = Math.max(0, HULL_GRACE - (Date.now() - asked));
      Promise.race([ships, new Promise((r) => { setTimeout(r, left); })]).then(sail);
    }, fail);
  };
}
const input = new Input(canvas);
input.touch = isTouchDevice();
const touchControls = input.touch ? new TouchControls(input) : null;
// The harbour is built after the first paint rather than on this line, so the
// loading screen is actually on the glass while it is being built. It is the
// heaviest scene in the game -- a burning port, a sea and a ship -- and on a
// phone it is most of the wait.
let title = null;
let battle = null;
let mpBattle = false;
let yard = null;
let guns = null;
let bombers = null;
let current = 'title';

// ------------------------------------------------------------------ view --

function applyQuality() {
  const q = currentQuality();
  const potato = getSettings().potato === true;
  governor.base = Math.min(window.devicePixelRatio || 1, q.pixelRatio, GPU.level >= 3 ? 1 : Infinity);
  governor.scale = 1;
  governor.rest = 0;
  governor.patience = 30;
  // How far the governor may take the resolution down when frames run long.
  governor.floor = q.floor || 0.75;
  // Small pieces left out, and coarser copies of big ones at range.
  setCullPixels(q.cullPx || 0.5);
  setLodPx(q.lodPx);
  // No dents or scrapes where shells strike: each is a buffer rewritten.
  GPU.marks = GPU.level < 2 && !potato;
  document.body.classList.toggle('potato', potato);
  renderer.setPixelRatio(governor.base);
  resize();
}

// The resolution governor.
//
// Everything that makes a frame -- the hulls, their fittings, the sea, the
// weather, the smoke -- is drawn at the detail the quality setting asks for,
// always. What gives, when a frame is taking too long, is how many pixels it
// is drawn into: a phone's GPU is bound by how many it has to fill, and a few
// fewer of them on a small, dense screen is the one saving nobody can see.
// It comes back up as soon as there is time for it.
const governor = {
  base: 1, scale: 1, wait: 0, calm: 0,
  // How long the last two seconds' frames were. It goes by the slowest tenth
  // of them: an average says all is well through a stutter every few frames.
  times: new Float32Array(512), sorted: new Float32Array(512), n: 0, span: 0,
  // Never fewer than three drawn pixels for every four on the screen.
  floor: 0.75,
  // How long frames were when it began to give pixels up, and how long to leave
  // it alone after finding that doing so bought nothing.
  from: 0, rest: 0, patience: 30,
};
// Screens that draw nothing of their own over a 3D scene: the title's battle
// is drawn behind every one not listed here, and is governed like a battle.
const FLAT = new Set(['map', 'lay', 'yard', 'guns', 'bombers', 'custom']);
function govern(interval) {
  const g = governor;
  if (current !== 'battle' && FLAT.has(current)) {
    if (g.scale !== 1) setRenderScale(1);
    g.n = g.span = 0;
    return;
  }
  // A frame that took a quarter of a second was a stall -- a tab switch, a
  // garbage collection -- not the steady cost of drawing.
  if (g.wait > 0) { g.wait -= interval; g.n = g.span = 0; return; }
  if (g.rest > 0) { g.rest -= interval; g.n = g.span = 0; return; }
  g.span += interval;
  if (interval < 0.25 && g.n < g.times.length) g.times[g.n++] = Math.min(interval, 0.1);
  if (g.span < 2 || g.n < 8) return;
  const { n, span } = g, sorted = g.sorted.subarray(0, n);
  sorted.set(g.times.subarray(0, n));
  sorted.sort();
  const slow = sorted[Math.floor(n * 0.9)], usual = sorted[n >> 1];
  g.n = g.span = 0;
  // What a frame has: a sixtieth, or longer if he has asked for fewer of them.
  const goal = 1 / Math.min(60, getSettings().fpsCap || 60);
  const least = Math.min(1, g.floor / Math.max(0.01, g.base));
  if (slow > goal * 1.25 && g.scale > least + 1e-3) {
    if (g.scale > 0.999) g.from = usual;
    // Two steps down and no quicker for it: it is not the pixels. The screen gives
    // no more than thirty a second (a phone saving its battery), or the time goes
    // on something else. He may as well have the sharp picture.
    else if (g.scale < 0.82 && usual > g.from * 0.95) {
      setRenderScale(1);
      g.rest = g.patience;
      g.patience = Math.min(240, g.patience * 2);
      return;
    }
    setRenderScale(Math.max(least, g.scale * 0.92));
    g.wait = 0.4;   // (the frame that made the new buffers is not one to judge by)
    g.calm = 0;
  } else if (slow < goal * 1.08 && g.scale < 1) {
    g.calm += span;
    // Every change of size is a new drawing buffer and a dropped frame, so it
    // comes back up only after a good long stretch of headroom: stepped up on
    // three seconds of it, a phone on the edge see-sawed up and down all
    // battle, a hitch at every step.
    if (g.calm >= 6) {
      setRenderScale(Math.min(1, g.scale * 1.06));
      g.wait = 1.5;
      g.calm = 0;
    }
  } else {
    g.calm = 0;
  }
}
function setRenderScale(k) {
  governor.scale = k;
  renderer.setPixelRatio(governor.base * k);
  renderer.setSize(window.innerWidth, window.innerHeight, false);
}

function resize() {
  const w = window.innerWidth, h = window.innerHeight;
  renderer.setSize(w, h, false);
  title?.resize(w, h);
  if (battle) battle.resize(w, h);
  if (yard) yard.resize(w, h);
  if (guns) guns.resize(w, h);
  if (bombers) bombers.resize(w, h);
}
window.addEventListener('resize', resize);

// The graphics card letting go of the page, which is the other way a battle
// goes wrong and the likeliest one on a phone: the browser takes the WebGL
// context back under memory pressure or when the tab has been in the
// background, every draw call after that throws, and what the captain sees is
// a frozen picture or the browser's own crash notice. Both events are caught:
// the loss is stopped from becoming the browser's default "page is dead", and
// the restore puts the picture back.
let rebuildTimer = 0;
function watchContext(c) {
  c.addEventListener('webglcontextlost', (e) => {
    // Without this the context is never restored.
    e.preventDefault();
    // Nobody can see to fight: the battle on this device waits, and is silent,
    // till there is a picture of it again.
    net.hold = true;
    audio.hush(true);
    cardLost(real.getContext());
    forgetLods();
    letGoBoards();
    goSafe();
    // Dropped with Ultra on and being checked: it was too much for it.
    if (ultraCheck) ultraFailed();
    toast('The graphics card dropped the picture, putting it back.');
    // Given back by the browser, three.js picks it up again by itself (see
    // below). Not given back in a moment, it is built again from nothing.
    clearTimeout(rebuildTimer);
    rebuildTimer = setTimeout(rebuild, 1500);
  }, false);
  c.addEventListener('webglcontextrestored', () => {
    clearTimeout(rebuildTimer);
    pictureBack();
    applyQuality();
    toast('Picture restored.');
  }, false);
}
watchContext(canvas);

/** The graphics are there again: what was let go of once it was on the card is sent up afresh. */
function pictureBack() {
  reopenSheets();
  net.hold = false;
  if (!document.hidden) audio.hush(false);
}
// Put away (another app, another tab): no frames are drawn and the battle's
// thread stops with them, but sound goes on by itself.
document.addEventListener('visibilitychange', () => {
  if (document.hidden) audio.hush(true);
  else if (!net.hold) audio.hush(false);
});

/** A new renderer on a new canvas, set up as the old one was, behind the stand-in. */
function rebuild() {
  const old = real;
  if (!old.getContext().isContextLost()) return;
  const size = old.getSize(new THREE.Vector2());
  const clear = old.getClearColor(new THREE.Color());
  const alpha = old.getClearAlpha();
  const keep = {
    outputColorSpace: old.outputColorSpace, toneMapping: old.toneMapping,
    toneMappingExposure: old.toneMappingExposure, autoClear: old.autoClear,
    autoClearColor: old.autoClearColor, autoClearDepth: old.autoClearDepth,
    autoClearStencil: old.autoClearStencil, sortObjects: old.sortObjects,
    localClippingEnabled: old.localClippingEnabled,
  };
  const fresh = makeRenderer(freshCanvas(old.domElement));
  if (!fresh || fresh.getContext().isContextLost()) {
    // Still nothing: try again shortly rather than give up on the battle.
    rebuildTimer = setTimeout(rebuild, 3000);
    try { fresh && fresh.dispose(); } catch { /* gone */ }
    return;
  }
  try { old.dispose(); } catch { /* gone */ }
  Object.assign(fresh, keep);
  fresh.setClearColor(clear, alpha);
  real = fresh;
  bound.clear();
  canvas = fresh.domElement;
  input.canvas = canvas;
  watchContext(canvas);
  pictureBack();
  // Lighter from here on: see safeGraphics.
  applyQuality();
  resize();
  if (battle && battle.scene && battle.scene.cutWarm) battle.scene.cutWarm = null;
  toast(`Picture rebuilt, graphics lightened to keep it (level ${GPU.level} of 3).`);
}

// --------------------------------------------------------------- screens --

const screens = ['account', 'title', 'tutorial', 'premium', 'premium-ships', 'premium-special', 'premium-aircraft', 'modding', 'pvp', 'mp', 'mplobby', 'custom', 'options', 'credits', 'fleet',
  'yard', 'guns', 'bombers', 'map', 'lay', 'battle', 'result'];

/**
 * The title's battle let go (see joinBattle), and built again when a screen
 * that draws it comes back up. Built a frame after the screen is shown, so
 * the menu is up while it builds.
 */
let titleBuilt = false;
let titleRaising = false;
function dropTitle() {
  if (!title) return;
  try { title.dispose(); } catch (e) { console.warn('Steel Currents: title dispose', e); }
  title = null;
  window.__title = null;
}
function raiseTitle() {
  if (title || !titleBuilt || titleRaising) return;
  titleRaising = true;
  requestAnimationFrame(() => requestAnimationFrame(() => {
    titleRaising = false;
    if (title || current === 'battle') return;
    try {
      title = new TitleScene(renderer);
      window.__title = title;
      resize();
    } catch (e) {
      console.error('Steel Currents: the title battle would not build again', e);
    }
  }));
}

function show(name) {
  current = name;
  if (name !== 'battle') raiseTitle();
  // Nothing is fetched for later while a battle is being fought: the line
  // and the processor are the battle's.
  quietDuringBattle(name === 'battle');
  for (const s of screens) {
    document.getElementById(`screen-${s}`).classList.toggle('active', s === name);
  }
  // The rotate prompt and the on-screen bridge only belong in a battle.
  document.body.classList.toggle('in-battle', name === 'battle');
  // Panel screens put their own buttons in the corners; the fullscreen toggle
  // stands down rather than sitting on top of them.
  document.body.classList.toggle('on-panel',
    name !== 'title' && name !== 'battle');
  if (name === 'battle') touchControls?.show();
  else touchControls?.hide();
  if (name !== 'battle') input.enabled = false;
  // Each department says whether it is open, and for how long.
  if (name === 'premium') renderGateStates();
  // The design dock draws only while it can be seen.
  if (name !== 'modding') pauseModding();
}

const fsBtn = document.getElementById('btn-fullscreen');
if (fullscreen.supported()) {
  fsBtn.onclick = () => { audio.click(); fullscreen.toggle(document.documentElement); };
  fullscreen.onChange((on) => {
    fsBtn.classList.toggle('on', on);
    fsBtn.querySelector('.fs-label').textContent = on ? 'EXIT FULL' : 'FULLSCREEN';
  });
  window.addEventListener('keydown', (e) => {
    if (e.code === 'KeyF' && !/^(INPUT|SELECT|TEXTAREA)$/.test(document.activeElement?.tagName)) {
      fullscreen.toggle(document.documentElement);
    }
  });
} else {
  // iPhone Safari has no element fullscreen; offering a dead control is worse
  // than offering none. The Steel Scraps counter takes its corner.
  fsBtn.remove();
  document.body.classList.add('no-fs');
}

function toast(msg) {
  const el = document.getElementById('toast');
  el.textContent = msg;
  el.classList.add('show');
  clearTimeout(toast.timer);
  toast.timer = setTimeout(() => el.classList.remove('show'), 2600);
}

// ------------------------------------------------------------------ menu --

document.querySelectorAll('[data-action]').forEach((btn) => {
  btn.addEventListener('click', () => {
    audio.resume();
    audio.click();
    switch (btn.dataset.action) {
      // The custom briefing under the staged battle's name: see Briefing.setMode.
      case 'pvp': briefing.setMode('staged'); show('custom'); briefing.show(); break;
      // Other human captains, which is the one thing that needs a connection.
      // Everything else plays offline, alone. See multiplayer.js.
      case 'multiplayer': mpUi.open(); break;
      // The custom briefing, under arcade rules: see Briefing.setMode.
      case 'arcade': briefing.setMode('arcade'); show('custom'); briefing.show(); break;
      case 'custom': briefing.setMode('custom'); show('custom'); briefing.show(); break;
      // A placeholder on the title menu: not in the game yet.
      case 'campaign': toast('Campaign is coming soon.'); break;
      case 'tutorial': openTutorial(); break;
      case 'options': show('options'); break;
      case 'credits': show('credits'); break;
      case 'premium': show('premium'); break;
      // Designing ships, held behind its own ad pass (premium.js).
      case 'modding':
        askGate('modding', 'Modding').then((open) => { if (open) openModding(); });
        break;
      // Off a multiplayer captain's briefing, back to his lobby.
      case 'back': if (current === 'custom' && briefing.mp) mpUi.back(); else show('title'); break;
      case 'account': openAccount(); break;
      default: break;
    }
  });
});

/**
 * The lobby. It is the staged battle: a side each, the bots crewing every
 * other hull, hosted on this device -- so it never lists anybody else's
 * battles, because there is no service it asks. See index.html for its copy.
 */
function pvpScreen() {}

// ---------------------------------------------------------- the account --
//
// Nobody is asked: a new captain is a guest from his first start, written to
// this device and read back at every later one.

/** The account screen, off the title menu. */
function openAccount() {
  const acc = account.current();
  const provider = acc ? (account.PROVIDERS[acc.provider]?.label || acc.provider) : '-';
  document.getElementById('acc-provider').textContent = provider;
  document.getElementById('acc-since').textContent = acc?.since
    ? new Date(acc.since).toLocaleDateString() : '-';
  document.getElementById('acc-id').textContent = acc?.id || '-';
  const nameEl = document.getElementById('acc-name');
  nameEl.value = acc?.name || getSettings().name || 'Captain';
  nameEl.oninput = () => {
    const nm = nameEl.value || 'Captain';
    setSettings({ name: nm });
    const cur = account.current();
    if (cur) account.remember({ ...cur, name: nm });
  };
  const note = document.getElementById('acc-note');
  note.textContent = !acc ? 'Nobody is signed in on this device.'
    : acc.local ? 'Your progress is saved on this device.' : `Signed in with ${provider}.`;
  show('account');
}

// ------------------------------------------------------------ ship picker --

function buildShipPicker(container, selectedId, onPick) {
  container.innerHTML = '';
  for (const id of SHIP_ORDER) {
    const c = SHIP_CLASSES[id];
    const el = document.createElement('button');
    el.className = 'ship-card' + (id === selectedId ? ' selected' : '');
    el.innerHTML = `<div class="type">${c.type} · ${c.typeName}</div>
      <div class="nm">${c.name}${c.remodeled ? ' <span class="remodeled">(Remodeled)</span>' : ''}</div>`;
    el.onclick = () => {
      [...container.children].forEach((x) => x.classList.remove('selected'));
      el.classList.add('selected');
      audio.click();
      onPick(id);
    };
    container.appendChild(el);
  }
}

/**
 * The pass a hull or a bomber sails behind, if any: the store's hulls behind
 * Premium Ships, the special ones behind theirs, the missile age behind
 * Modern equipment; the jet bomber behind Modern, the premium aircraft behind
 * Aircraft. Multiplayer offers everything and asks for the pass when a
 * locked one is chosen, as the yard does.
 */
const PASS_TITLE = { ships: 'Premium Ships', special: 'Special Ships', modern: 'Modern equipment', aircraft: 'Premium Aircraft' };
function shipPass(id) {
  if (PREMIUM_ORDER.includes(id)) return 'ships';
  if (SPECIAL_ORDER.includes(id)) return 'special';
  if (MODERN_ORDER.includes(id)) return 'modern';
  return null;
}
function bomberPass(id) {
  const era = BOMBERS[id]?.era;
  return era === 'modern' ? 'modern' : era === 'premium' ? 'aircraft' : null;
}
const lockTag = (pass) => (pass && ADS_REQUIRED && !gateOpen(pass) ? ` <span class="mp-lock" title="Needs its pass">${ICON.lock}</span>` : '');

/** Fleet VS Fleet's ship picker: every hull, the locked ones asking first. */
function buildMpShipPicker(container, selectedId, onPick) {
  container.innerHTML = '';
  for (const id of [...SHIP_ORDER, ...PREMIUM_ORDER, ...SPECIAL_ORDER]) {
    const c = SHIP_CLASSES[id];
    if (!c) continue;
    const pass = shipPass(id);
    const el = document.createElement('button');
    el.className = 'ship-card' + (id === selectedId ? ' selected' : '') + (pass ? ' mp-pass' : '');
    el.innerHTML = `<div class="type">${c.type} · ${c.typeName}${lockTag(pass)}</div>
      <div class="nm">${c.name}${c.remodeled ? ' <span class="remodeled">(Remodeled)</span>' : ''}</div>`;
    el.onclick = async () => {
      audio.click();
      if (pass && !(await askGate(pass, PASS_TITLE[pass]))) return;
      el.querySelector('.mp-lock')?.remove();
      [...container.children].forEach((x) => x.classList.remove('selected'));
      el.classList.add('selected');
      onPick(id);
    };
    container.appendChild(el);
  }
}

/**
 * Fleet VS Fleet's bomber picker: up to `max` squadrons, each a flight of
 * three or a single machine. `chosen` is [{ id, n }]; `onChange` gets the
 * new list. A locked type asks for its pass before it is taken.
 */
function buildMpBomberPicker(container, chosen, max, onChange) {
  container.innerHTML = '';
  const list = chosen.map((b) => ({ ...b }));
  for (const id of BOMBER_ORDER) {
    const b = BOMBERS[id];
    const pass = bomberPass(id);
    const i = list.findIndex((x) => x.id === id);
    const on = i >= 0;
    const el = document.createElement('div');
    el.className = 'ship-card mp-bomber' + (on ? ' selected' : '');
    el.innerHTML = `<div class="type">${b.role || 'Bomber'}${lockTag(pass)}</div>
      <div class="nm">${b.name}</div>
      <div class="mp-bm-btns"><button class="btn${on ? ' ghost' : ''}" type="button" data-a="take">${on ? 'Remove' : 'Bring'}</button>`
      + (on && b.flight !== 1 ? `<button class="btn ghost" type="button" data-a="n">${list[i].n === 1 ? 'Single' : 'Flight of 3'}</button>` : '')
      + '</div>';
    el.querySelector('[data-a="take"]').onclick = async () => {
      audio.click();
      if (on) { list.splice(i, 1); onChange(list); return; }
      if (list.length >= max) { toast(`${max} squadrons at most.`); return; }
      if (pass && !(await askGate(pass, PASS_TITLE[pass]))) return;
      list.push({ id, n: b.flight === 1 ? 1 : 3 });
      onChange(list);
    };
    const nb = el.querySelector('[data-a="n"]');
    if (nb) nb.onclick = () => { audio.click(); list[i].n = list[i].n === 1 ? 3 : 1; onChange(list); };
    container.appendChild(el);
  }
}

const settings = getSettings();
buildShipPicker(document.getElementById('pvp-ships'), settings.ship, (id) => setSettings({ ship: id }));
document.getElementById('pvp-name').value = settings.name;
document.getElementById('pvp-name').oninput = (e) => setSettings({ name: e.target.value || 'Captain' });

const briefing = new Briefing({
  getName: () => getSettings().name,
  getSkill: () => getSettings().botSkill,
  // Only when there is a flagship to remember. An empty fleet has no lead
  // hull, and writing that away would lose the last one a captain chose.
  onShipChange: (id) => { if (id) setSettings({ ship: id }); },
  // The hull icons open the picker; choosing or cancelling returns to the chart.
  onOpenPicker: () => show('fleet'),
  onClosePicker: () => show('custom'),
  onOpenYard: (side) => openEra(side),
  onOpenChart: (at) => openChart(at),
  onOpenGuns: (side) => openArms(side),
  onOpenBombers: (side) => openBomberEra(side),
  onEditWing: (side, i) => openRefit(side, i),
});
window.__briefing = briefing;   // a handle for the console, like __battle
document.getElementById('fleet-back').onclick = () => { audio.click(); show('custom'); };

// ------------------------------------------------------- deployment chart --

const deploy = new DeployMap({
  onPick: (at) => briefing.setDeploy(at),
});

function openChart(at) {
  show('map');
  // The canvas has no size until the screen is up, so the first paint waits for
  // the layout rather than drawing into a nought-by-nought chart.
  requestAnimationFrame(() => deploy.show(at));
}
document.getElementById('deploy-close').onclick = () => { audio.click(); show('custom'); };

// --------------------------------------------------------------- shipyard --

// Which fleet the hull on the water would join, and where in the catalogue we
// are. The scene itself is built the first time it is asked for: the title
// screen has enough to do at boot without a second sea and a second hull.
// `refit` is set while the yard is open on one hull already in a fleet --
// which side, and which of its hulls -- to change her air group and nothing
// else; null while it is open to commission something new.
// `order` is the list the yard walks: the fleet's hulls, or the Premium
// Equipment store's when it was opened from there (`from`: the screen it goes
// back to).
const yardUi = { side: 'ally', index: 0, ag: null, troops: null, refit: null, order: SHIP_ORDER, from: null, preview: null };

/** The hull on the water, or the one `d` along the yard's list from her. */
function yardShip(d = 0) {
  const n = yardUi.order.length;
  return yardUi.order[(((yardUi.index + d) % n) + n) % n];
}

function openYard(side, { order = SHIP_ORDER, at = null, from = null, preview = null } = {}) {
  yardUi.side = side;
  // A design off the market, shown on the water before the captain takes it:
  // the yard's button gets it for him rather than commissioning anything.
  yardUi.preview = preview;
  document.getElementById('yard-commission').textContent = preview ? preview.label : 'Commission Vessel';
  if (order !== yardUi.order || at !== null) {
    yardUi.order = order;
    yardUi.index = Math.max(0, at === null ? 0 : order.indexOf(at));
  }
  yardUi.from = from;
  if (!yard) {
    yard = new ShipyardScene(renderer);
    yard.resize(window.innerWidth, window.innerHeight);
    // A handle for the console, the same as `window.__battle` gives one on a
    // battle: the yard is where a hull is looked at, and looking at one from a
    // bearing you have chosen is most of what anybody does here.
    window.__yard = yard;
  }
  yard.attach(document.getElementById('yard-grab'));
  clearSearch();
  show('yard');
  renderYard();
}

// The ship icon asks first which navy to look at: the Great War's hulls, the
// Second World War's, the missile age's, or Transport and Cargo -- the
// merchantmen and the landing craft. The yard then walks that list alone.
// And the Premium Equipment store's hulls, for either fleet: the Tillman can
// be sailed against you as well as by you.
const ERA_ORDER = { ww1: WWI_ORDER, wwii: WWII_ORDER, modern: MODERN_ORDER, civil: CIVIL_ORDER, premium: PREMIUM_ORDER };
const eraEl = document.getElementById('era-pick');
let eraSide = 'ally';

function openEra(side) {
  eraSide = side;
  eraEl.hidden = false;
  eraEl.querySelector('[data-era]')?.focus();
}
function closeEra() { eraEl.hidden = true; }
for (const b of eraEl.querySelectorAll('[data-era]')) {
  b.onclick = async () => {
    audio.click();
    closeEra();
    const era = b.dataset.era;
    // The captain's own designs and the ones he saved off the market.
    if (era === 'designs') {
      let ids = designIds();
      if (!ids.length) { toast('No designs yet. Make one on the Modding screen.'); return; }
      // A design with Premium or Modern parts sails only while that pass is
      // open, as the store's hulls and the Modern era's do.
      const PASSES = { ships: 'Premium Ships', modern: 'Modern equipment' };
      for (const lock of Object.keys(PASSES)) {
        const need = ids.filter((id) => SHIP_CLASSES[id]?.custom?.locks?.includes(lock));
        if (need.length && !gateOpen(lock) && !(await askGate(lock, PASSES[lock]))) {
          ids = ids.filter((id) => !need.includes(id));
        }
      }
      if (!ids.length) return;
      openYard(eraSide, { order: ids });
      return;
    }
    // The store's hulls and the missile age are held behind their ad passes.
    if (era === 'premium' && !(await askGate('ships', 'Premium Ships'))) return;
    if (era === 'modern' && !(await askGate('modern', 'Modern equipment'))) return;
    openYard(eraSide, { order: ERA_ORDER[era] });
  };
}
document.getElementById('era-cancel').onclick = () => { audio.click(); closeEra(); };
eraEl.addEventListener('click', (e) => { if (e.target === eraEl) closeEra(); });

function closeYard() {
  clearSearch();
  closeAirGroup();
  closeVls();
  closeTroops();
  yardUi.refit = null;
  yardUi.preview = null;
  yard?.detach();
  show(yardUi.from || 'custom');
}

/**
 * One carrier already in a fleet, back in the yard to have her air group
 * changed: hers alone, so a second hull of the same class keeps her own.
 */
function openRefit(side, i) {
  const id = briefing.state[side === 'ally' ? 'allyFleet' : 'enemyFleet'][i];
  const order = PREMIUM_ORDER.includes(id) ? PREMIUM_ORDER : SPECIAL_ORDER.includes(id) ? SPECIAL_ORDER
    : MODERN_ORDER.includes(id) ? MODERN_ORDER : WWI_ORDER.includes(id) ? WWI_ORDER
      : CIVIL_ORDER.includes(id) ? CIVIL_ORDER : WWII_ORDER;
  const troops = SHIP_CLASSES[id]?.cargo?.adjustable;
  if (!order.includes(id) || !(SHIP_CLASSES[id]?.planes?.group || troops)) return;
  audio.click();
  openYard(side, { order, at: id });
  yardUi.refit = { side, i, id };
  renderYard();
  if (troops) openTroops(); else openAirGroup();
}

function sheet(el, heading, rows) {
  // A row with a third entry is one a captain can press: it names the action.
  el.innerHTML = `<h3>${heading}</h3>` + rows.map(([k, v, act]) =>
    `<div class="yard-row${act ? ' act' : ''}"${act ? ` data-act="${act}"` : ''}>`
    + `<span class="k">${k}</span><span class="v">${v}</span></div>`).join('');
  for (const row of el.querySelectorAll('.yard-row.act')) {
    row.onclick = () => {
      audio.click();
      if (row.dataset.act === 'airgroup') openAirGroup();
      if (row.dataset.act === 'vls') openVls();
      if (row.dataset.act === 'troops') openTroops();
    };
  }
}

// ------------------------------------------------------------- air group --

/**
 * What the carrier embarks, and the panel that sets it.
 *
 * Her whole hangar, split between fighters, dive bombers and torpedo
 * bombers however the captain likes: all of one type, none of another, or
 * anything between. The choice is kept in settings and rides the sortie request, so the
 * hulls on her side sail with it and the simulation flies what was actually
 * embarked: torpedo bombers put fish in the water, dive bombers put bombs on
 * the deck, fighters keep the flak off the strike.
 */
const AG_KINDS = ['fighters', 'dive', 'torpedo'];

function airGroupSpec() {
  const id = yardShip();
  return SHIP_CLASSES[id]?.planes?.group || null;
}

/** The deckload ranged over her flight deck, for a carrier that has one. */
function deckloadSpec() {
  return SHIP_CLASSES[yardShip()]?.planes?.deckload || null;
}

/**
 * The group as chosen, landed on something legal for this class: the hull's
 * own while one is being refitted, and otherwise whatever the next carrier
 * commissioned will embark.
 */
function currentAirGroup(cls) {
  if (!cls?.planes) return null;
  const r = yardUi.refit;
  if (r && SHIP_CLASSES[r.id] === cls) {
    return normaliseAirGroup(cls, briefing.wingOf(r.side, r.i) || getSettings().airGroup);
  }
  return normaliseAirGroup(cls, getSettings().airGroup);
}

function openAirGroup() {
  const spec = airGroupSpec();
  if (!spec) return;
  closeVls();
  const id = yardShip();
  const now = currentAirGroup(SHIP_CLASSES[id]);
  yardUi.ag = { ...now, ...(now.load ? { load: { ...now.load } } : {}) };
  document.getElementById('airgroup').hidden = false;
  renderAirGroup();
}

function closeAirGroup() {
  document.getElementById('airgroup').hidden = true;
  yardUi.ag = null;
}

function renderAirGroup() {
  const spec = airGroupSpec();
  const g = yardUi.ag;
  if (!spec || !g) return;
  const total = AG_KINDS.reduce((n, k) => n + g[k], 0);
  const strike = g.dive + g.torpedo;
  const SL = SHIP_CLASSES[yardShip()]?.planes?.slots || null;
  const fixed = AG_KINDS.every((k) => spec.min[k] === spec.max[k]);
  document.getElementById('ag-sub').textContent = fixed && spec.total === 1
    ? 'One helicopter.'
    : `${spec.total} aircraft in the hangar.`;
  // Each row named for the machine it is, on a carrier that says so.
  for (const k of AG_KINDS) {
    const nm = document.querySelector(`.ag-row[data-kind="${k}"] .ag-name`);
    if (!nm) continue;
    if (nm.firstChild && nm.firstChild.nodeType === 3) {
      nm.dataset.plain ??= nm.firstChild.textContent;
      nm.firstChild.textContent = SL && SL[k] ? (SL[k].rowLabel || SL[k].label) : nm.dataset.plain;
    }
    // A ship that flies one type has no row for the others.
    const row = nm.closest('.ag-row');
    if (row) row.hidden = !!SL && !SL[k];
  }
  renderLoads(SL, g);
  // What she actually flies in each role: a Shinano's fighters are Zeros.
  const id = yardShip();
  const types = SHIP_CLASSES[id]?.planes?.types || {};
  const NAMES = {
    zero: 'Zero', suisei: 'Suisei', b5n: 'B5N',
    hellcat: 'Hellcat', wildcat: 'Wildcat', dauntless: 'Dauntless', avenger: 'Avenger', devastator: 'Devastator',
    bf109: 'Bf-109', ju87c: 'Ju 87C Stuka', ju87d: 'Ju 87D Stuka',
    seafire: 'Seafire', firefly: 'Firefly', corsair: 'Corsair',
    a5m: 'A5M', b4y: 'B4Y', val: 'Val', tenzan: 'Tenzan',
    d373: 'D.373', ln401: 'LN.401', pl7: 'PL.7', re2001: 'Re.2001', re2001g: 'Re.2001 G',
  };
  const ROLES = { fighters: ['fighter', 'Hellcat', 'escort'], dive: ['dive', 'Dauntless', 'bombs'],
    torpedo: ['torpedo', 'Avenger', 'torpedoes'] };
  for (const k of AG_KINDS) {
    const [role, fallback] = ROLES[k];
    const em = document.querySelector(`.ag-row[data-kind="${k}"] em`);
    const sl = SL && SL[k];
    const loaded = sl && sl.loadouts ? sl.loadouts[(g.load && g.load[k]) || sl.default] : null;
    // A row shared between two types -- the Ford's Super Hornets and her
    // F-35Cs -- says how many of each.
    const subs = SL ? Object.values(SL).filter((q) => q.of === k) : [];
    if (em && subs.length) {
      const own = g[k] - subs.reduce((a, q) => a + q.n, 0);
      em.textContent = [`${own} ${sl.label}`, ...subs.map((q) => `${q.n} ${q.label}`)].join(' \u00b7 ');
    } else if (em) em.textContent = sl ? (loaded ? loaded.name : sl.note || '') : `${NAMES[types[role]] || fallback}`;
  }
  for (const k of AG_KINDS) document.getElementById(`ag-n-${k}`).textContent = g[k];
  // Her deckload, if she has one: on her flight deck, not in her hangar, so
  // it is not counted against it.
  const DL = deckloadSpec();
  document.getElementById('ag-row-deckload').hidden = !DL;
  if (DL) document.getElementById('ag-n-deckload').textContent = g.deckload ?? DL.count;
  document.getElementById('ag-total-n').textContent = `${total} / ${spec.total}`;
  document.getElementById('ag-total').classList.toggle('full', total === spec.total);
  // Every stepper says for itself whether it can be pressed, so a captain is
  // never left wondering which limit stopped him.
  for (const btn of document.querySelectorAll('.ag-step:not(.troops-step)')) {
    const k = btn.dataset.kind;
    const d = Number(btn.dataset.step);
    if (k === 'deckload') {
      const n = (g.deckload ?? 0) + d;
      btn.disabled = !DL || n < 0 || n > DL.count;
      continue;
    }
    const n = g[k] + d;
    let ok = n >= spec.min[k] && n <= spec.max[k];
    if (ok && d > 0) ok = total < spec.total;
    if (ok && d < 0 && k !== 'fighters') ok = strike - 1 >= spec.minStrike;
    btn.disabled = !ok;
  }
  const note = document.getElementById('ag-note');
  if (total > spec.total) note.textContent = 'More than she has hangar for.';
  else if (strike < spec.minStrike) note.textContent = 'She needs strike aircraft to be worth sending.';
  else if (total < spec.total) note.textContent = `${spec.total - total} spaces empty in the hangar.`;
  else note.textContent = '';
}

/**
 * The loads her types can be armed with, a row of choices a type: shown only
 * for a carrier whose types have them.
 */
function renderLoads(SL, g) {
  const box = document.getElementById('ag-loads');
  if (!box) return;
  // Every type of hers with a choice of loads, in the order her slots give
  // them: a type flown among another's (`of`) has a row of its own.
  const kinds = SL ? Object.keys(SL).filter((k) => SL[k].loadouts) : [];
  box.hidden = !kinds.length;
  box.innerHTML = kinds.map((k) => {
    const sl = SL[k];
    const on = (g.load && g.load[k]) || sl.default;
    return `<div class="ag-load"><div class="ag-load-name">${sl.label}</div><div class="ag-load-picks">`
      + Object.entries(sl.loadouts).map(([key, L]) => `<button type="button" class="ag-pick${key === on ? ' on' : ''}" `
        + `data-kind="${k}" data-load="${key}" aria-pressed="${key === on}">${L.name}<em>${L.note || ''}</em></button>`).join('')
      + '</div></div>';
  }).join('');
  for (const b of box.querySelectorAll('.ag-pick')) {
    b.onclick = () => {
      audio.click();
      const ag = yardUi.ag;
      if (!ag) return;
      ag.load = { ...(ag.load || {}), [b.dataset.kind]: b.dataset.load };
      renderAirGroup();
    };
  }
}

function stepAirGroup(kind, d) {
  const spec = airGroupSpec();
  const g = yardUi.ag;
  if (!spec || !g) return;
  if (kind === 'deckload') {
    const DL = deckloadSpec();
    const n = (g.deckload ?? 0) + d;
    if (!DL || n < 0 || n > DL.count) return;
    g.deckload = n;
    renderAirGroup();
    return;
  }
  const n = g[kind] + d;
  if (n < spec.min[kind] || n > spec.max[kind]) return;
  const total = AG_KINDS.reduce((a, k) => a + g[k], 0);
  if (d > 0 && total >= spec.total) return;
  if (d < 0 && kind !== 'fighters' && g.dive + g.torpedo - 1 < spec.minStrike) return;
  g[kind] = n;
  renderAirGroup();
}

// --------------------------------------------------------------- soldiers --

/**
 * How many soldiers a landing craft carries, and the panel that sets it.
 *
 * Any number from none to a full well. The choice for the next craft
 * commissioned is kept in settings; each craft already in a fleet keeps her
 * own on her record in the briefing (the record a carrier's air group rides
 * on), which goes out with the sortie request -- see wingOf in setup.js.
 */
function currentTroops(cls) {
  if (!cls?.cargo?.adjustable) return null;
  const r = yardUi.refit;
  const want = r && SHIP_CLASSES[r.id] === cls
    ? (briefing.wingOf(r.side, r.i)?.troops ?? getSettings().troops)
    : getSettings().troops;
  const n = Number(want);
  return want == null || !Number.isFinite(n) ? cls.cargo.troops
    : Math.max(0, Math.min(cls.cargo.troops, Math.round(n)));
}

function openTroops() {
  const cls = SHIP_CLASSES[yardShip()];
  if (!cls?.cargo?.adjustable) return;
  closeAirGroup();
  closeVls();
  yardUi.troops = currentTroops(cls);
  document.getElementById('troopspanel').hidden = false;
  renderTroops();
}

function closeTroops() {
  const el = document.getElementById('troopspanel');
  if (el) el.hidden = true;
  yardUi.troops = null;
}

function renderTroops() {
  const cls = SHIP_CLASSES[yardShip()];
  const n = yardUi.troops;
  if (!cls?.cargo?.adjustable || n == null) return;
  const most = cls.cargo.troops;
  document.getElementById('troops-sub').textContent =
    `Room for ${most} men.`
    + (cls.cargo.ready ? '' : ' They go ashore in a future update.');
  document.getElementById('troops-n').textContent = n;
  document.getElementById('troops-total-n').textContent = `${n} / ${most}`;
  document.getElementById('troops-total').classList.toggle('full', n === most);
  for (const btn of document.querySelectorAll('.troops-step')) {
    const to = n + Number(btn.dataset.step);
    btn.disabled = to < 0 || to > most;
  }
  document.getElementById('troops-note').textContent = n === 0 ? 'No soldiers aboard.' : '';
}

function stepTroops(d) {
  const cls = SHIP_CLASSES[yardShip()];
  if (!cls?.cargo?.adjustable || yardUi.troops == null) return;
  const to = yardUi.troops + d;
  if (to < 0 || to > cls.cargo.troops) return;
  yardUi.troops = to;
  renderTroops();
}

// ------------------------------------------------------------ VLS loadout --

/**
 * What her vertical launchers carry, and the panel that sets it.
 *
 * Every cell takes any of her VLS missiles, one to a cell: Standards for
 * aircraft and missiles, SM-3s for missiles, Tomahawks for ships and ASROC
 * for submarines. A captain loads as many of each as he likes, so long as the
 * lot fits; a cell left empty is a cell that fires nothing. The choice is kept
 * in settings and rides the sortie request, so the VLS ships on her side sail
 * with it.
 */
function currentVls(cls) {
  if (!cls || !vlsKinds(cls).length) return null;
  return normaliseVls(cls, getSettings().vls || null);
}

function openVls() {
  const cls = SHIP_CLASSES[yardShip()];
  if (!cls || !vlsKinds(cls).length) return;
  closeAirGroup();
  yardUi.vls = { ...currentVls(cls) };
  const K = cls.missiles.kinds;
  const role = { sam: 'aircraft and missiles', abm: 'missiles', surface: 'ships', asroc: 'submarines and ships' };
  const rows = document.getElementById('vls-rows');
  rows.innerHTML = vlsKinds(cls).map((k) => `<div class="ag-row" data-kind="${k}">`
    + `<span class="ag-name">${K[k].short}<em>${K[k].name}, for ${role[K[k].role] || 'ships'}</em></span>`
    + `<button class="ag-step vls-step" type="button" data-kind="${k}" data-step="-1" aria-label="Fewer ${K[k].short}">&minus;</button>`
    + `<span class="ag-n" id="vls-n-${k}">0</span>`
    + `<button class="ag-step vls-step" type="button" data-kind="${k}" data-step="1" aria-label="More ${K[k].short}">+</button>`
    + '</div>').join('');
  for (const btn of rows.querySelectorAll('.vls-step')) {
    holdable(btn, () => stepVls(btn.dataset.kind, Number(btn.dataset.step)));
  }
  document.getElementById('vlspanel').hidden = false;
  renderVls();
}

function closeVls() {
  const el = document.getElementById('vlspanel');
  if (el) el.hidden = true;
  yardUi.vls = null;
}

function renderVls() {
  const cls = SHIP_CLASSES[yardShip()];
  const g = yardUi.vls;
  if (!cls || !g) return;
  const cells = vlsCells(cls);
  const total = vlsKinds(cls).reduce((n, k) => n + (g[k] || 0), 0);
  document.getElementById('vls-sub').textContent =
    `${cells} missile cells.`;
  for (const k of vlsKinds(cls)) document.getElementById(`vls-n-${k}`).textContent = g[k] || 0;
  document.getElementById('vls-total-n').textContent = `${total} / ${cells}`;
  document.getElementById('vls-total').classList.toggle('full', total === cells);
  for (const btn of document.querySelectorAll('.vls-step')) {
    const n = (g[btn.dataset.kind] || 0) + Number(btn.dataset.step);
    btn.disabled = n < 0 || (Number(btn.dataset.step) > 0 && total >= cells);
  }
  const sam = (g.sm2 || 0) + (g.sm2er || 0);
  const note = document.getElementById('vls-note');
  if (total < cells) note.textContent = `${cells - total} cells empty.`;
  else if (!sam) note.textContent = 'Nothing aboard to stop aircraft.';
  else note.textContent = '';
}

function stepVls(kind, d) {
  const cls = SHIP_CLASSES[yardShip()];
  const g = yardUi.vls;
  if (!cls || !g) return;
  const n = (g[kind] || 0) + d;
  const total = vlsKinds(cls).reduce((a, k) => a + (g[k] || 0), 0);
  if (n < 0 || (d > 0 && total >= vlsCells(cls))) return;
  g[kind] = n;
  renderVls();
}

document.getElementById('vls-reset').onclick = () => {
  audio.click();
  const cls = SHIP_CLASSES[yardShip()];
  if (cls && yardUi.vls) { yardUi.vls = defaultVls(cls); renderVls(); }
};
document.getElementById('vls-done').onclick = () => {
  audio.click();
  const cls = SHIP_CLASSES[yardShip()];
  if (cls && yardUi.vls) setSettings({ vls: normaliseVls(cls, yardUi.vls) });
  closeVls();
  renderYard();
};

// How long the yard waits on a hull before drawing her plain.
const YARD_GRACE = 4000;
function renderYard() {
  const id = yardShip();
  const cls = SHIP_CLASSES[id];
  // The ship asked for now: a hull still being readied for the one before
  // is not put on the water under this one's name.
  yard.asked = id;
  if (shipReady(id)) yard.setShip(id);
  else {
    // On a slow line she is drawn plain after a few seconds rather than the
    // last ship left on the water under her name; the real hull goes in
    // when it lands.
    const grace = setTimeout(() => { if (yard && yardShip() === id && !shipReady(id)) yard.setShip(id); }, YARD_GRACE);
    loadShips([id]).finally(() => clearTimeout(grace)).then(() => {
      if (yard && yardShip() === id) yard.setShip(id);
    }, (e) => {
      if (staleBuild(e)) return;
      // Not coming down -- no signal, or too little of one: she is shown as
      // the hull generated off her class, as a battle would draw her.
      if (yard && yardShip() === id) yard.setShip(id);
      toast('Her hull has not downloaded yet, so she is drawn plain until it does.');
    });
  }
  // Her full name and pennant where there is room for it; the short one is what
  // the rosters and the plot use.
  document.getElementById('yard-name').textContent = `${cls.fullName || cls.name}${cls.remodeled ? ' (Remodeled)' : ''}`;
  // A ship whose class is not her own name says so: the Big E is a Yorktown,
  // and a datasheet that called her an Enterprise-class carrier would be wrong.
  document.getElementById('yard-class').textContent =
    `${cls.className || cls.name} Class ${cls.typeName}`;
  // The arrows say which ship they go to, so the list can be walked without
  // pressing a chevron nine times to find out what is on the other side of it.
  const at = (d) => SHIP_CLASSES[yardShip(d)].name;
  const prevName = document.getElementById('yard-prev-name');
  const nextName = document.getElementById('yard-next-name');
  if (prevName) prevName.textContent = at(-1);
  if (nextName) nextName.textContent = at(1);
  // A list of one -- the store's, with one hull in it -- has nowhere to go.
  for (const el of ['yard-prev', 'yard-next']) {
    document.getElementById(el).style.visibility = yardUi.order.length > 1 ? '' : 'hidden';
  }
  const group = currentAirGroup(cls);
  sheet(document.getElementById('yard-hull'), 'Hull', hullSheet(cls, group, currentTroops(cls)));
  sheet(document.getElementById('yard-arms'), 'Armament', armsSheet(cls, group, currentVls(cls)));
}

function stepYard(dir) {
  // Walking on to another class is not refitting the one she came in for.
  yardUi.refit = null;
  yardUi.index = (yardUi.index + dir + yardUi.order.length) % yardUi.order.length;
  closeAirGroup();
  closeVls();
  closeTroops();
  renderYard();
}

// Eighty aircraft is a lot of presses one at a time, so a stepper held down
// keeps stepping, and quicker the longer it is held.
/** A stepper that keeps stepping while it is held, quicker the longer. */
function holdable(btn, step) {
  let timer = null;
  let held = 0;
  const stop = () => { clearTimeout(timer); timer = null; };
  const repeat = () => {
    held++;
    step();
    if (btn.disabled) { stop(); return; }
    timer = setTimeout(repeat, held < 6 ? 140 : 50);
  };
  btn.onpointerdown = (e) => {
    if (btn.disabled) return;
    e.preventDefault();
    audio.click();
    held = 0;
    step();
    stop();
    timer = setTimeout(repeat, 380);
  };
  btn.onpointerup = stop;
  btn.onpointerleave = stop;
  btn.onpointercancel = stop;
  // The keyboard still gets one step a press.
  btn.onclick = (e) => { if (e.detail === 0) { audio.click(); step(); } };
}
for (const btn of document.querySelectorAll('.ag-step:not(.troops-step)')) {
  holdable(btn, () => stepAirGroup(btn.dataset.kind, Number(btn.dataset.step)));
}
for (const btn of document.querySelectorAll('.troops-step')) {
  holdable(btn, () => stepTroops(Number(btn.dataset.step)));
}
document.getElementById('troops-reset').onclick = () => {
  audio.click();
  const cls = SHIP_CLASSES[yardShip()];
  if (cls?.cargo?.adjustable && yardUi.troops != null) { yardUi.troops = cls.cargo.troops; renderTroops(); }
};
document.getElementById('troops-done').onclick = () => {
  audio.click();
  // A refit is that one craft's: it goes on her, and the captain goes back
  // to the chart he came from. Otherwise it is what the next one embarks.
  const r = yardUi.refit;
  if (r) {
    if (yardUi.troops != null) briefing.setWing(r.side, r.i, { troops: yardUi.troops });
    const name = SHIP_CLASSES[r.id]?.name || 'She';
    const n = yardUi.troops;
    closeYard();
    toast(`${name} now carries ${n} soldier${n === 1 ? '' : 's'}.`);
    return;
  }
  if (yardUi.troops != null) setSettings({ troops: yardUi.troops });
  closeTroops();
  renderYard();
};
document.getElementById('ag-reset').onclick = () => {
  audio.click();
  const spec = airGroupSpec();
  if (spec) { yardUi.ag = defaultAirGroup(SHIP_CLASSES[yardShip()]); renderAirGroup(); }
};
document.getElementById('ag-done').onclick = () => {
  audio.click();
  // A refit is that one hull's and nobody else's: it goes on her, and the
  // captain goes back to the chart he came from.
  const r = yardUi.refit;
  if (r) {
    if (yardUi.ag) briefing.setWing(r.side, r.i, yardUi.ag);
    const name = SHIP_CLASSES[r.id]?.name || 'She';
    closeYard();
    toast(`${name}'s air group is changed.`);
    return;
  }
  if (yardUi.ag) {
    // A ship whose mix is fixed -- the Nimitz, the Ford, or a destroyer with her one
    // helicopter -- changes only what her types are armed with: the mix a
    // captain chose for the carriers that have one is left as he chose it.
    const spec = airGroupSpec();
    const fixed = spec && AG_KINDS.every((k) => spec.min[k] === spec.max[k]);
    const was = getSettings().airGroup;
    const load = { ...(was && was.load), ...(yardUi.ag.load || {}) };
    setSettings({ airGroup: fixed && was ? { ...was, load } : { ...yardUi.ag, load } });
  }
  closeAirGroup();
  renderYard();
};

// ---------------------------------------------------------- yard search --

/**
 * The search box over her name. What is typed is matched, word by word,
 * against every hull's name, full name, class, hull symbol and type -- "CB",
 * "alaska", "iowa class", "heavy cruiser" -- and what matches drops down
 * under the box; choosing one puts her on the water. A hull in another era's
 * list takes the yard over to that list, so the arrows then walk her own
 * navy. Opened from the Premium Equipment store, the yard searches the store
 * alone, since that is all it can commission.
 */
const ERA_LABEL = new Map([[WWI_ORDER, 'WWI'], [WWII_ORDER, 'WWII'], [MODERN_ORDER, 'Modern'], [CIVIL_ORDER, 'Transport']]);
const searchEl = document.getElementById('yard-search');
const searchList = document.getElementById('yard-search-list');
let searchHits = [];
let searchAt = -1;

const fold = (s) => String(s || '').normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase();

/** Which list a hull is commissioned from, outside the store. */
function eraListOf(id) {
  for (const list of ERA_LABEL.keys()) if (list.includes(id)) return list;
  return null;
}

function searchShips(text) {
  const words = fold(text).split(/\s+/).filter(Boolean);
  if (!words.length) return [];
  const pool = yardUi.order === PREMIUM_ORDER || yardUi.order === SPECIAL_ORDER ? yardUi.order : [...ERA_LABEL.keys()].flat();
  const hits = [];
  for (const id of pool) {
    const c = SHIP_CLASSES[id];
    if (!c) continue;
    const name = fold(c.name), full = fold(c.fullName);
    const hay = [name, full, fold(c.className), fold(`${c.className} class`), fold(c.type), fold(c.typeName), fold(id)].join(' | ');
    if (!words.every((w) => hay.includes(w))) continue;
    // Her own name first, then a name that starts with what was typed, then
    // anything else that matched, each in the yard's own order.
    const q = words.join(' ');
    const rank = name === q || full === q ? 0 : name.startsWith(q) || full.startsWith(q) ? 1
      : fold(c.type) === q ? 2 : 3;
    hits.push({ id, rank });
  }
  return hits.sort((a, b) => a.rank - b.rank).slice(0, 12).map((h) => h.id);
}

function showSearch() {
  searchList.innerHTML = '';
  const text = searchEl.value.trim();
  if (!text) { hideSearch(); return; }
  if (!searchHits.length) {
    const li = document.createElement('li');
    li.className = 'ys-none';
    li.textContent = 'No ship by that name';
    searchList.appendChild(li);
  }
  searchHits.forEach((id, i) => {
    const c = SHIP_CLASSES[id];
    const li = document.createElement('li');
    li.id = `yard-search-${i}`;
    li.setAttribute('role', 'option');
    li.setAttribute('aria-selected', i === searchAt ? 'true' : 'false');
    const name = document.createElement('span');
    name.className = 'ys-name';
    name.textContent = `${c.fullName || c.name}${c.remodeled ? ' (Remodeled)' : ''}`;
    const type = document.createElement('span');
    type.className = 'ys-type';
    const era = yardUi.order === PREMIUM_ORDER || yardUi.order === SPECIAL_ORDER ? null : ERA_LABEL.get(eraListOf(id));
    type.textContent = `${c.type}${era && eraListOf(id) !== yardUi.order ? ` · ${era}` : ''}`;
    li.append(name, type);
    // Chosen on the press, before the box loses focus and the list is put away.
    li.addEventListener('pointerdown', (e) => { e.preventDefault(); pickSearch(id); });
    searchList.appendChild(li);
  });
  searchList.hidden = false;
  searchEl.setAttribute('aria-expanded', 'true');
  if (searchAt >= 0) {
    searchEl.setAttribute('aria-activedescendant', `yard-search-${searchAt}`);
    document.getElementById(`yard-search-${searchAt}`)?.scrollIntoView({ block: 'nearest' });
  } else searchEl.removeAttribute('aria-activedescendant');
}

function hideSearch() {
  searchList.hidden = true;
  searchEl.setAttribute('aria-expanded', 'false');
  searchEl.removeAttribute('aria-activedescendant');
}

function clearSearch() {
  searchEl.value = '';
  searchHits = [];
  searchAt = -1;
  hideSearch();
}

/** Put the hull chosen on the water, taking the yard to her era's list if she is not in this one. */
function pickSearch(id) {
  audio.click();
  if (!yardUi.order.includes(id)) {
    const list = eraListOf(id);
    if (!list) return;
    yardUi.order = list;
  }
  yardUi.refit = null;
  yardUi.index = yardUi.order.indexOf(id);
  closeAirGroup();
  closeVls();
  closeTroops();
  clearSearch();
  searchEl.blur();
  renderYard();
}

searchEl.addEventListener('input', () => {
  searchHits = searchShips(searchEl.value);
  searchAt = searchHits.length ? 0 : -1;
  showSearch();
});
searchEl.addEventListener('focus', () => { if (searchEl.value.trim()) showSearch(); });
searchEl.addEventListener('blur', () => hideSearch());
searchEl.addEventListener('keydown', (e) => {
  // Typing here is typing, not orders to whatever else listens for keys.
  e.stopPropagation();
  if (e.key === 'ArrowDown' || e.key === 'ArrowUp') {
    if (!searchHits.length) return;
    e.preventDefault();
    const d = e.key === 'ArrowDown' ? 1 : -1;
    searchAt = (searchAt + d + searchHits.length) % searchHits.length;
    showSearch();
  } else if (e.key === 'Enter') {
    e.preventDefault();
    if (searchHits.length) pickSearch(searchHits[Math.max(0, searchAt)]);
  } else if (e.key === 'Escape') {
    e.preventDefault();
    if (searchEl.value) clearSearch(); else searchEl.blur();
  }
});

document.getElementById('yard-prev').onclick = () => { audio.click(); stepYard(-1); };
document.getElementById('yard-next').onclick = () => { audio.click(); stepYard(1); };
document.getElementById('yard-back').onclick = () => { audio.click(); closeYard(); };
document.getElementById('yard-commission').onclick = async () => {
  audio.click();
  if (yardUi.preview) {
    const pv = yardUi.preview;
    if (await pv.onPick()) {
      yardUi.preview = null;
      closeYard();
    }
    return;
  }
  const id = yardShip();
  const whose = yardUi.side === 'ally' ? 'your' : 'the enemy';
  // A carrier goes with the air group the yard has her balanced at, and keeps
  // it: the next one commissioned can be given a different one.
  if (yardUi.refit) { yardUi.refit = null; }
  // And a landing craft with the soldiers the yard has her embarking.
  const wing = SHIP_CLASSES[id]?.planes?.group ? currentAirGroup(SHIP_CLASSES[id])
    : SHIP_CLASSES[id]?.cargo?.adjustable ? { troops: currentTroops(SHIP_CLASSES[id]) } : null;
  if (!briefing.commission(yardUi.side, id, wing)) {
    toast(`${FLEET_MAX} ships is all ${whose} fleet will take.`);
    return;
  }
  toast(`${SHIP_CLASSES[id].name} joins ${whose} fleet.`);
  // Out of the store, she goes to sea from a custom battle's briefing: that
  // is where a fleet is, and where she has just joined one.
  const fromStore = Boolean(yardUi.from);
  yardUi.from = null;
  closeYard();
  if (fromStore) { briefing.setMode('custom'); briefing.show(); }
};

// ---------------------------------------------------- premium equipment --
//
// The store's departments, and its hulls. In the app they are opened by a
// pass -- a few ads, then everything premium is open for some hours (see
// premium.js); in a browser they are free.

/** Whole hours and minutes, for the time a pass has left. */
function timeLeft(ms) {
  const m = Math.max(1, Math.ceil(ms / 60000));
  return m >= 60 ? `${Math.floor(m / 60)} h ${String(m % 60).padStart(2, '0')} min` : `${m} min`;
}

/** What each department's door says under its name: its ads, or its time left. */
function renderGateStates() {
  for (const el of document.querySelectorAll('[data-gate-state]')) {
    const g = gateState(el.dataset.gateState);
    el.textContent = !g.ads ? '' : g.open ? `Open · ${timeLeft(g.msLeft)} left`
      : `Locked · ${g.needed} ads for ${g.hours} h`;
  }
  const sc = scrapsState();
  document.getElementById('scraps-state').textContent = `You have ${sc.balance.toLocaleString()}`
    + (!sc.ads ? '' : sc.resting ? ` · more in ${timeLeft(sc.msLeft)}` : ` · ${sc.max - sc.watched} of ${sc.max} ads left`);
}

// ---------------------------------------------------------- Steel Scraps --
//
// The counter on the title screen, and the store's department that pays them
// for ads (premium.js has the rules).

const scrapsCount = document.getElementById('scraps-count');
const scrapsCounter = document.getElementById('scraps-counter');
const scrapsGain = document.getElementById('scraps-gain');
scrapsCount.textContent = scrapsBalance().toLocaleString();
scrapsCounter.onclick = () => { audio.resume(); audio.click(); show('premium'); };

/** The counter runs up to its new figure, and what was earned rises off it. */
function countTo(to, gained) {
  const from = Number(scrapsCount.dataset.n ?? to - (gained || 0)) || 0;
  scrapsCount.dataset.n = String(to);
  cancelAnimationFrame(countTo.raf);
  const t0 = performance.now();
  const step = (now) => {
    const k = Math.min(1, (now - t0) / 700);
    scrapsCount.textContent = Math.round(from + (to - from) * (1 - (1 - k) ** 3)).toLocaleString();
    if (k < 1) countTo.raf = requestAnimationFrame(step);
  };
  countTo.raf = requestAnimationFrame(step);
  if (gained > 0) {
    scrapsGain.textContent = `+${gained}`;
    for (const [el, cls] of [[scrapsGain, 'go'], [scrapsCounter, 'bump']]) {
      el.classList.remove(cls);
      void el.offsetWidth; // start the animation over
      el.classList.add(cls);
    }
  }
}
scrapsCount.dataset.n = String(scrapsBalance());
onScraps((balance, gained) => {
  countTo(balance, gained);
  if (current === 'premium') renderGateStates();
  if (gained > 0 && current === 'result') toast(`+${gained} Steel Scraps for two battles fought.`);
});

const scrapsEl = document.getElementById('scraps-pick');
const scrapsWatch = document.getElementById('scraps-watch');
let scrapsTimer = 0;

function drawScraps() {
  const sc = scrapsState();
  document.getElementById('scraps-have').textContent = sc.balance.toLocaleString();
  const text = document.getElementById('scraps-text');
  if (!sc.ads) {
    text.textContent = `In the Steel Currents app, each ad pays ${sc.perAd} Steel Scraps, ${sc.max} ads every ${SCRAPS.restHours} hours. `
      + `Every second battle pays ${SCRAPS.perBattles}, here or in the app.`;
  } else if (sc.resting) {
    text.textContent = `All ${sc.max} ads watched. More in ${timeLeft(sc.msLeft)}. Every second battle still pays ${SCRAPS.perBattles}.`;
  } else {
    text.textContent = `Watch an ad for ${sc.perAd} Steel Scraps. ${sc.watched} of ${sc.max} watched; `
      + `after ${sc.max}, more in ${SCRAPS.restHours} hours. Every second battle pays ${SCRAPS.perBattles}.`;
  }
  document.getElementById('scraps-fill').style.width = `${(sc.watched / sc.max) * 100}%`;
  scrapsWatch.style.display = sc.ads ? '' : 'none';
  scrapsWatch.disabled = sc.resting;
  scrapsWatch.textContent = sc.resting ? `More in ${timeLeft(sc.msLeft)}` : `Watch ad · +${sc.perAd}`;
}

function openScraps() {
  drawScraps();
  scrapsEl.hidden = false;
  (ADS_REQUIRED ? scrapsWatch : document.getElementById('scraps-close')).focus();
  clearInterval(scrapsTimer);
  scrapsTimer = setInterval(() => { if (!scrapsWatch.dataset.busy) drawScraps(); }, 30000);
}
function closeScraps() {
  scrapsEl.hidden = true;
  clearInterval(scrapsTimer);
  renderGateStates();
}
scrapsWatch.onclick = async () => {
  audio.resume();
  audio.click();
  scrapsWatch.disabled = true;
  scrapsWatch.dataset.busy = '1';
  try {
    const r = await watchAdForScraps();
    if (r.earned) toast(`+${r.perAd} Steel Scraps.`);
    else if (!r.resting) toast('The ad was not watched to the end. Try again in a moment.');
  } finally {
    delete scrapsWatch.dataset.busy;
    drawScraps();
  }
};
document.getElementById('scraps-close').onclick = () => { audio.click(); closeScraps(); };
scrapsEl.addEventListener('click', (e) => { if (e.target === scrapsEl && !scrapsWatch.dataset.busy) closeScraps(); });
document.getElementById('premium-scraps').onclick = () => { audio.resume(); audio.click(); openScraps(); };

// The pass popup: what is being unlocked, the ads watched so far, and the
// button that plays the next one. Resolves true once the pass is open, false
// if the captain says "Not now" (or taps outside).
const gateEl = document.getElementById('gate-pick');
const gateWatch = document.getElementById('gate-watch');
let gateDone = null;

function drawGate(name, title) {
  const g = gateState(name);
  document.getElementById('gate-title').textContent = title;
  document.getElementById('gate-text').textContent =
    `Watch ${g.needed} short ads to open this for ${g.hours} hours. ${g.watched} of ${g.needed} watched.`;
  document.getElementById('gate-fill').style.width = `${(g.watched / g.needed) * 100}%`;
  gateWatch.textContent = g.watched ? `Watch ad ${g.watched + 1} of ${g.needed}` : 'Watch ad';
}

/** Open the pass `name` if it is not open: resolves whether it is open now. */
function askGate(name, title) {
  if (gateOpen(name)) return Promise.resolve(true);
  drawGate(name, title);
  gateEl.hidden = false;
  gateWatch.focus();
  return new Promise((resolve) => {
    gateDone = resolve;
    gateWatch.onclick = async () => {
      audio.resume();
      audio.click();
      gateWatch.disabled = true;
      try {
        const r = await watchAdForGate(name);
        if (!r.earned) toast('The ad was not watched to the end. Try again in a moment.');
        else if (r.open) {
          toast(`Open for ${r.hours} hours.`);
          closeGate(true);
          return;
        }
      } finally {
        gateWatch.disabled = false;
        if (!gateEl.hidden) drawGate(name, title);
      }
    };
  });
}
function closeGate(opened) {
  gateEl.hidden = true;
  const done = gateDone;
  gateDone = null;
  done?.(opened);
}
document.getElementById('gate-cancel').onclick = () => { audio.click(); closeGate(false); };

// The Modding screen, handed what it needs (modding.js).
initModding({
  show, toast, askGate, openYard,
  click: () => { audio.resume(); audio.click(); },
});
gateEl.addEventListener('click', (e) => { if (e.target === gateEl && !gateWatch.disabled) closeGate(false); });

for (const btn of document.querySelectorAll('[data-premium]')) {
  btn.addEventListener('click', async () => {
    audio.resume();
    audio.click();
    const dept = btn.dataset.premium;
    const name = btn.querySelector('b').textContent;
    if (!(await askGate(dept, `Premium ${name}`))) return;
    renderGateStates();
    if (dept === 'ships') { renderPremiumShips(); show('premium-ships'); return; }
    if (dept === 'special') { renderPremiumSpecial(); show('premium-special'); return; }
    if (dept === 'aircraft') { renderPremiumAircraft(); show('premium-aircraft'); return; }
    toast('This department is not stocked yet.');
  });
}
document.getElementById('premium-ships-back').onclick = () => { audio.click(); show('premium'); };
document.getElementById('premium-special-back').onclick = () => { audio.click(); show('premium'); };
document.getElementById('premium-aircraft-back').onclick = () => { audio.click(); show('premium'); };

/** What a premium aeroplane's card says she is and does, in one line. */
function premiumStats(b) {
  if (b.gunship) return `${b.load} · ${b.speed} mph · armoured · flies alone`;
  if (b.stores) return `${b.load} · ${b.speed} mph · armoured · flight of 3`;
  return `${b.load} · ${b.speed} mph · unlimited rounds · Kette of 3`;
}

/**
 * The Aircraft department: the two Me 262s, the A-10 and the AC-130. Each card says what she carries
 * and opens her in the bomber yard for either side, where she is
 * commissioned the way a heavy squadron is.
 */
function renderPremiumAircraft() {
  const list = document.getElementById('premium-aircraft-list');
  list.innerHTML = '';
  for (const id of bomberOrder('premium')) {
    const b = BOMBERS[id];
    const open = gateOpen('aircraft');
    const card = document.createElement('div');
    card.className = 'ship-card premium-ship';
    card.innerHTML = `<div class="type">${b.role} · Bomber section</div>
      <div class="nm">${b.fullName}</div>
      <div class="ps-stats">${premiumStats(b)}</div>
      <div class="ps-foot"><span class="ps-badge">${ADS_REQUIRED ? (open ? 'Unlocked' : 'Locked') : 'Free to fly'}</span>
      <span class="ps-btns"><button class="btn" type="button">${open ? 'Your side' : 'Unlock'}</button>`
      + `${open ? '<button class="btn ghost ps-enemy" type="button">Enemy side</button>' : ''}</span></div>`;
    card.querySelector('.ps-enemy')?.addEventListener('click', () => {
      audio.click();
      if (!gateOpen('aircraft')) { show('premium'); return; }
      openBombers('enemy', 'premium', { at: id, from: 'premium-aircraft' });
    });
    card.querySelector('button').onclick = () => {
      audio.click();
      // The pass ran out while she was on the shelf: back to the store's door.
      if (!gateOpen('aircraft')) { show('premium'); return; }
      openBombers('ally', 'premium', { at: id, from: 'premium-aircraft' });
    };
    list.appendChild(card);
  }
}

/**
 * The Special department: Monster One. Her card says what she is and what
 * she does, and opens her in the yard for either fleet, as a store hull does.
 */
function renderPremiumSpecial() {
  const list = document.getElementById('premium-special-list');
  list.innerHTML = '';
  for (const id of SPECIAL_ORDER) {
    const c = SHIP_CLASSES[id];
    const open = gateOpen('special');
    const B = MONSTER.breath;
    const card = document.createElement('div');
    card.className = 'ship-card premium-ship special';
    card.innerHTML = `<div class="type">${c.type} · ${c.typeName}</div>
      <div class="nm">${c.fullName || c.name}${c.remodeled ? ' <span class="remodeled">(Remodeled)</span>' : ''}</div>
      <div class="ps-stats">100 m tall · ${MONSTER.speed.deep} kn deep · ${B.kt} kt breath, ${B.range / 1000} km · `
      + `${Math.floor(B.cooldown / 60)}:${String(B.cooldown % 60).padStart(2, '0')} cooldown</div>
      <div class="ps-foot"><span class="ps-badge">${ADS_REQUIRED ? (open ? 'Unlocked' : 'Locked') : 'Free to sail'}</span>
      <span class="ps-btns"><button class="btn" type="button">${open ? 'Your fleet' : 'Unlock'}</button>`
      + `${open ? '<button class="btn ghost ps-enemy" type="button">Enemy fleet</button>' : ''}</span></div>`;
    card.querySelector('.ps-enemy')?.addEventListener('click', () => {
      audio.click();
      openYard('enemy', { order: SPECIAL_ORDER, at: id, from: 'premium-special' });
    });
    card.querySelector('button').onclick = () => {
      audio.click();
      // The pass ran out while she was on the shelf: back to the store's door.
      if (!gateOpen('special')) { show('premium'); return; }
      openYard('ally', { order: SPECIAL_ORDER, at: id, from: 'premium-special' });
    };
    list.appendChild(card);
  }
}

function renderPremiumShips() {
  const list = document.getElementById('premium-ships-list');
  list.innerHTML = '';
  for (const id of PREMIUM_ORDER) {
    const c = SHIP_CLASSES[id];
    const open = gateOpen('ships');
    const guns = c.turrets.reduce((n, t) => n + t.guns, 0);
    const inches = Math.round(c.gun.caliber / 25.4);
    const card = document.createElement('div');
    card.className = 'ship-card premium-ship';
    card.innerHTML = `<div class="type">${c.type} · ${c.typeName}</div>
      <div class="nm">${c.fullName || c.name}${c.remodeled ? ' <span class="remodeled">(Remodeled)</span>' : ''}</div>
      <div class="ps-stats">${guns} × ${inches}" · ${Math.round(c.maxSpeed / KNOTS)} kn · `
      + `${Math.round(c.armor.belt / 25.4)}" belt · ${c.datasheet.displacement.toLocaleString('en-US')} t</div>
      <div class="ps-foot"><span class="ps-badge">${ADS_REQUIRED ? (open ? 'Unlocked' : 'Locked') : 'Free to sail'}</span>
      <span class="ps-btns"><button class="btn" type="button">${open ? 'Your fleet' : 'Unlock'}</button>`
      + `${open ? '<button class="btn ghost ps-enemy" type="button">Enemy fleet</button>' : ''}</span></div>`;
    // She can be commissioned into the enemy's order of battle too.
    card.querySelector('.ps-enemy')?.addEventListener('click', () => {
      audio.click();
      openYard('enemy', { order: PREMIUM_ORDER, at: id, from: 'premium-ships' });
    });
    card.querySelector('button').onclick = () => {
      audio.click();
      // The pass ran out while she was on the shelf: back to the store's door.
      if (!gateOpen('ships')) { show('premium'); return; }
      openYard('ally', { order: PREMIUM_ORDER, at: id, from: 'premium-ships' });
    };
    list.appendChild(card);
  }
}

// --------------------------------------------------------------- gun park --
// The shipyard's opposite number, and built the same way: one scene, made the
// first time it is asked for, with plain DOM panels over it.

const gunsUi = { side: 'ally', index: 0, kind: 'batteries' };

// The gun icon asks first which of the two it is: guns dug into the shore, or
// tanks. Each is a gun park of its own, stepped through the same way.
const armEl = document.getElementById('arm-pick');
let armSide = 'ally';
function openArms(side) {
  armSide = side;
  armEl.hidden = false;
  armEl.querySelector('[data-arm]')?.focus();
}
function closeArms() { armEl.hidden = true; }
for (const b of armEl.querySelectorAll('[data-arm]')) {
  b.onclick = () => {
    audio.click();
    closeArms();
    openGuns(armSide, b.dataset.arm);
  };
}
document.getElementById('arm-cancel').onclick = () => { audio.click(); closeArms(); };
armEl.addEventListener('click', (e) => { if (e.target === armEl) closeArms(); });

/** The list the gun park is stepping through: the batteries, or the tanks. */
const gunOrder = () => (gunsUi.kind === 'tanks' ? TANK_ORDER : BATTERY_ORDER);
const gunAt = () => { const o = gunOrder(); return o[(gunsUi.index % o.length + o.length) % o.length]; };

function openGuns(side, kind = 'batteries') {
  gunsUi.side = side;
  if (gunsUi.kind !== kind) gunsUi.index = 0;
  gunsUi.kind = kind;
  if (!guns) {
    guns = new BatteryScene(renderer);
    guns.resize(window.innerWidth, window.innerHeight);
  }
  guns.attach(document.getElementById('battery-grab'));
  // A handle on the scene, the same as the bomber yard's.
  window.__guns = guns;
  show('guns');
  renderGuns();
}

function closeGuns() {
  guns?.detach();
  show('custom');
}

function renderGuns() {
  const id = gunAt();
  const b = BATTERIES[id];
  const tank = gunsUi.kind === 'tanks';
  guns.setBattery(id);
  document.getElementById('battery-name').textContent = b.name;
  document.getElementById('battery-piece').textContent = b.piece;
  document.getElementById('battery-place').textContent = b.place;
  document.getElementById('battery-emplace').textContent = tank ? 'Deploy Tank' : 'Deploy Battery';
  document.getElementById('battery-prev').setAttribute('aria-label', tank ? 'Previous tank' : 'Previous battery');
  document.getElementById('battery-next').setAttribute('aria-label', tank ? 'Next tank' : 'Next battery');
  sheet(document.getElementById('battery-works'), tank ? 'Hull' : 'Mounting', tank
    ? tankSheet(b, SHIP_ORDER.filter((c) => tankRoom(SHIP_CLASSES[c], id) > 0).map((c) => SHIP_CLASSES[c].name))
    : mountingSheet(b));
  sheet(document.getElementById('battery-guns'), 'Ordnance', ordnanceSheet(b));
}

function stepGuns(dir) {
  gunsUi.index = (gunsUi.index + dir + gunOrder().length) % gunOrder().length;
  renderGuns();
}

document.getElementById('battery-prev').onclick = () => { audio.click(); stepGuns(-1); };
document.getElementById('battery-next').onclick = () => { audio.click(); stepGuns(1); };
document.getElementById('battery-back').onclick = () => { audio.click(); closeGuns(); };
document.getElementById('battery-emplace').onclick = () => {
  audio.click();
  const id = gunAt();
  const whose = gunsUi.side === 'ally' ? 'your' : 'the enemy';
  const tank = !!TANKS[id];
  if (!briefing.emplace(gunsUi.side, id)) {
    toast(`${FLEET_MAX} batteries and tanks is all ${whose} side will take.`);
    return;
  }
  toast(tank ? `${BATTERIES[id].name} joins ${whose} armour. Put it ashore or into a landing craft on the plotting board.`
    : `${BATTERIES[id].name} goes in on ${whose} shore.`);
  closeGuns();
};

// ------------------------------------------------------------ bomber yard --
// The third of the same screen, and built the same way: one scene, made the
// first time it is asked for, with plain DOM panels over it. What is behind
// them is a heavy over a burning city with her bay open and the flak up --
// which is the only place anybody ever saw one of these from.

const bomberUi = { side: 'ally', index: 0, era: 'ww2' };
/** The flight-size keys under Commission. */
const countBox = document.getElementById('bomber-count');

// The bomber icon asks first which generation to look at, as the ship icon
// asks which navy: the Second World War's heavies, or the jet age's. The
// bomber yard then walks that list alone.
const bomberEraEl = document.getElementById('bomber-era-pick');
let bomberEraSide = 'ally';
function openBomberEra(side) {
  bomberEraSide = side;
  bomberEraEl.hidden = false;
  bomberEraEl.querySelector('[data-bera]')?.focus();
}
function closeBomberEra() { bomberEraEl.hidden = true; }
for (const b of bomberEraEl.querySelectorAll('[data-bera]')) {
  b.onclick = async () => {
    audio.click();
    closeBomberEra();
    if (b.dataset.bera === 'modern' && !(await askGate('modern', 'Modern equipment'))) return;
    // The store's jets, behind the Premium Aircraft pass.
    if (b.dataset.bera === 'premium' && !(await askGate('aircraft', 'Premium Aircraft'))) return;
    openBombers(bomberEraSide, b.dataset.bera);
  };
}
document.getElementById('bomber-era-cancel').onclick = () => { audio.click(); closeBomberEra(); };
bomberEraEl.addEventListener('click', (e) => { if (e.target === bomberEraEl) closeBomberEra(); });

function openBombers(side, era = bomberUi.era, { at = null, from = null } = {}) {
  bomberUi.side = side;
  if (era !== bomberUi.era) bomberUi.index = 0;
  bomberUi.era = era;
  // Opened off the store's shelf: on the machine asked for, and Back goes
  // back to the shelf.
  bomberUi.from = from;
  if (at) bomberUi.index = Math.max(0, bomberList().indexOf(at));
  if (!bombers) {
    bombers = new BomberScene(renderer);
    bombers.resize(window.innerWidth, window.innerHeight);
  }
  bombers.attach(document.getElementById('bomber-grab'));
  // A handle on the scene, so the run can be looked at from outside while it
  // is going on -- which is the only way to check that the doors are open
  // before a bomb moves.
  window.__bomberScene = bombers;
  show('bombers');
  renderBombers();
}

function closeBombers(back = false) {
  setWalking(false);
  bombers?.detach();
  show(back && bomberUi.from ? bomberUi.from : 'custom');
}

/** The machines of the generation being looked at, in the yard's order. */
const bomberList = () => {
  const list = bomberOrder(bomberUi.era);
  return list.length ? list : BOMBER_ORDER;
};
const bomberAt = (i) => {
  const list = bomberList();
  return list[(i + list.length * 2) % list.length];
};

function renderBombers() {
  const id = bomberAt(bomberUi.index);
  const b = BOMBERS[id];
  bombers.setBomber(id);
  document.getElementById('bomber-name').textContent = b.name;
  document.getElementById('bomber-mark').textContent = b.fullName;
  document.getElementById('bomber-role').textContent = b.role;
  // Which machine each arrow goes to, said on the arrow, the way the
  // shipyard's arrows say which hull is behind them.
  const peek = (d) => BOMBERS[bomberAt(bomberUi.index + d)].name;
  const prevName = document.getElementById('bomber-prev-name');
  const nextName = document.getElementById('bomber-next-name');
  // With two to choose between both arrows go to the same one: it is said
  // once, on the forward arrow.
  if (prevName) prevName.textContent = bomberList().length === 2 ? '' : peek(-1);
  if (nextName) nextName.textContent = peek(1);
  // A generation of one has nothing to step to.
  const one = bomberList().length < 2;
  for (const k of ['bomber-prev', 'bomber-next']) {
    const el = document.getElementById(k);
    if (el) el.style.visibility = one ? 'hidden' : '';
  }
  sheet(document.getElementById('bomber-airframe'), 'Airframe', airframeSheet(b));
  sheet(document.getElementById('bomber-payload'), 'Payload', payloadSheet(b));
  // A new machine is a new model, so her skin goes back on: the key says what
  // is actually on the glass rather than what the last one was showing.
  const cut = document.getElementById('bomber-cutaway');
  cut.setAttribute('aria-pressed', 'false');
  bombers.setCutaway(false);
  // A jet has no inside to cut away to or walk through: one man's cockpit.
  cut.hidden = !!(b.cannon || b.gunship);
  document.getElementById('bomber-walk').hidden = !!(b.cannon || b.gunship);
  // Flight of three or single: not offered for a type that only flies alone.
  // Escort fighters come three or eight at a time, and never one alone.
  document.getElementById('bomber-count').hidden = b.flight === 1 && !b.escort;
  for (const btn of countBox.querySelectorAll('button[data-n]')) {
    const n = Number(btn.dataset.n);
    btn.hidden = b.escort ? n === 1 : n === 8;
  }
  showCount();
  document.getElementById('bomber-commission').textContent = b.escort ? 'Commission Escorts' : 'Commission Bomber';
  // And off her, if he was aboard the last one.
  setWalking(false);
}

/** Aboard the bomber in the yard, or off her. */
function setWalking(on) {
  // Her inside comes when somebody asks to see it.
  if (on && bombers && !bombers.openUp(() => { if (document.getElementById('screen-bombers').classList.contains('active')) setWalking(true); })) on = false;
  const ok = bombers ? bombers.walkAboard(on) : false;
  document.getElementById('bomber-walk').setAttribute('aria-pressed', ok ? 'true' : 'false');
  document.getElementById('screen-bombers').classList.toggle('walking', ok);
  if (ok) document.getElementById('bomber-cutaway').setAttribute('aria-pressed', 'false');
}

function stepBombers(dir) {
  const n = bomberList().length;
  bomberUi.index = (bomberUi.index + dir + n) % n;
  renderBombers();
}

document.getElementById('bomber-prev').onclick = () => { audio.click(); stepBombers(-1); };
document.getElementById('bomber-next').onclick = () => { audio.click(); stepBombers(1); };
document.getElementById('bomber-back').onclick = () => { audio.click(); closeBombers(true); };
document.getElementById('bomber-cutaway').onclick = (e) => {
  audio.click();
  const on = e.currentTarget.getAttribute('aria-pressed') !== 'true';
  if (on) setWalking(false);
  const key = e.currentTarget;
  key.setAttribute('aria-pressed', on ? 'true' : 'false');
  if (on && bombers && !bombers.openUp(() => { if (key.getAttribute('aria-pressed') === 'true') bombers.setCutaway(true); })) return;
  bombers?.setCutaway(on);
};
document.getElementById('bomber-walk').onclick = (e) => {
  audio.click();
  setWalking(e.currentTarget.getAttribute('aria-pressed') !== 'true');
};
// A flight of three, or one machine on her own. Remembered between visits.
// Escort fighters, three or eight at a time.
let bomberCount = 3;
let escortCount = 3;
/** What the count key says for the machine on the stand: hers or a bomber's. */
const escortUp = () => !!BOMBERS[bomberAt(bomberUi.index)]?.escort;
function showCount() {
  const n = escortUp() ? escortCount : bomberCount;
  for (const b of countBox.querySelectorAll('button')) {
    b.setAttribute('aria-pressed', String(Number(b.dataset.n) === n));
  }
}
countBox.addEventListener('click', (e) => {
  const b = e.target.closest('button[data-n]');
  if (!b) return;
  audio.click();
  const n = Number(b.dataset.n);
  if (escortUp()) escortCount = n === 8 ? 8 : 3;
  else bomberCount = n === 1 ? 1 : 3;
  showCount();
});
document.getElementById('bomber-commission').onclick = () => {
  audio.click();
  const id = bomberAt(bomberUi.index);
  const whose = bomberUi.side === 'ally' ? 'your' : 'the enemy';
  // A type that only ever flies alone (the AC-130) is a single either way.
  const alone = BOMBERS[id].flight === 1;
  if (BOMBERS[id].escort) {
    const took = briefing.commissionEscort(bomberUi.side, id, escortCount);
    if (!took) {
      toast(`${ESCORT_MAX} escort fighters is all ${whose} command will find pilots for.`);
      return;
    }
    const have = briefing.escortCount(bomberUi.side);
    toast(`${took} ${BOMBERS[id].name}s come on call for ${whose} side (${have} of ${ESCORT_MAX}; they fly in threes).`);
    closeBombers();
    return;
  }
  const n = alone ? 1 : bomberCount;
  if (!briefing.commissionBomber(bomberUi.side, id, n)) {
    toast(`${BOMBER_MAX} squadrons is all ${whose} command will find crews for.`);
    return;
  }
  toast(n === 1 && !alone
    ? `A single ${BOMBERS[id].name} comes on call for ${whose} side.`
    : `A squadron of ${BOMBERS[id].name} comes on call for ${whose} side.`);
  closeBombers();
};

// ------------------------------------------------------------ multiplayer --
// The Multiplayer button's battles, over a socket of their own: the lobby,
// the side, the forces, and the chat. A fleet mode's forces are commissioned
// on the same briefing and plotting board as a custom battle's, showing only
// the captain's own side. See multiplayer.js and server/mp.js.
const mpUi = new Multiplayer({
  show,
  current: () => current,
  toast,
  click: () => audio.click(),
  getSettings,
  setSettings,
  buildShipPicker: buildMpShipPicker,
  buildBomberPicker: buildMpBomberPicker,
  inBattle: () => current === 'battle',
  onBriefing: (mp) => {
    briefing.setMode('custom', mp);
    show('custom');
    briefing.show();
  },
  onJoined: (m, link) => {
    // Nobody here said which hulls would sail, so they are fetched now, from
    // the roster; the battle waits for them no longer than any other does.
    fullscreen.enterBattleView(document.documentElement);
    boot.show('Bringing up the fleet');
    const need = [...new Set((m.roster || []).map((r) => r.cls).filter(Boolean))];
    const ships = loadShips(need, (n, of) => boot.say('Bringing up the fleet', 0.06 + 0.84 * (n / of))).catch(() => {});
    const grace = new Promise((r) => { setTimeout(r, HULL_GRACE); });
    loadShips([]).then(() => Promise.race([ships, grace]), () => null).then(() => onJoined(m, link));
  },
});
window.__mp = mpUi;   // a handle for the console, like __battle

// ---------------------------------------------------- the order of battle --

// Sortie no longer sends the fleets straight to sea: it opens a plan of the
// battlefield with a token on it for every hull and every battery, and the
// captain says where each of them starts and which way it faces. The request
// is built once, here, so the chart and the server raise the same world from
// the same numbers.
const layout = new LayoutMap({
  onBack: () => { audio.click(); show('custom'); },
  onGo: (plan) => {
    audio.click();
    fullscreen.enterBattleView(document.documentElement);
    // A multiplayer captain's forces go to his lobby, not to sea.
    if (layoutReq.mp) { mpUi.submitForces(layoutReq, layout.mpResult()); return; }
    // A staged battle takes its script with it.
    const script = layoutReq.staged ? scriptEditor.result() : undefined;
    net.send({ ...layoutReq, layout: plan, script });
    toast(layoutReq.staged ? 'Places, everyone…' : 'Sortieing…');
  },
});
window.__layout = layout;   // a handle for the console, like __battle
let layoutReq = null;
const scriptEditor = new ScriptEditor(layout);
window.__script = scriptEditor;   // a handle for the console, like __battle
document.getElementById('lay-mode')?.addEventListener('click', () => {
  audio.click();
  scriptEditor.setActive(!scriptEditor.active);
});

document.getElementById('custom-start').onclick = () => {
  audio.resume();
  const why = briefing.blocker();
  if (why) { toast(why); return; }
  layoutReq = briefing.request();
  scriptEditor.enable(!!layoutReq.staged);
  if (layoutReq.mp) document.getElementById('lay-go').textContent = mpUi.goLabel();
  show('lay');
  // The canvas has no box until the screen is up, so the chart is raised on the
  // next frame rather than drawn into a nought-by-nought canvas.
  requestAnimationFrame(() => layout.show(layoutReq));
};

// ---------------------------------------------------------------- load outs --
//
// Five battles kept on this device -- both sides' forces off the briefing and,
// once the plotting board has been opened, where everything starts -- to be
// loaded and fought again. See loadouts.js.
const whereOf = (r) => `${r.mapId}|${r.seed}|${r.half}|${r.lon}|${r.lat}`;
const loadouts = new LoadoutPanel({
  getBriefing: () => briefing.state,
  // The chart's layout, if it is a layout of this battle.
  getPlan: () => {
    const plan = layout.req ? layout.snapshot() : null;
    return plan && plan.where === whereOf(briefing.request()) ? plan : null;
  },
  onLoad: (saved) => {
    briefing.loadState(saved.briefing);
    const why = briefing.blocker();
    if (why) { show('custom'); toast(why); return; }
    // Straight onto the plotting board, laid out as it was kept: Sortie
    // fights it again.
    layoutReq = briefing.request();
    scriptEditor.enable(!!layoutReq.staged);
    show('lay');
    requestAnimationFrame(() => {
      layout.show(layoutReq);
      layout.restore(saved.plan);
      toast(`${saved.name} loaded. Sortie to fight it again.`);
    });
  },
  toast,
  click: () => audio.click(),
});
document.getElementById('custom-loadouts')?.addEventListener('click', () => { audio.click(); loadouts.open('briefing'); });
document.getElementById('lay-loadouts')?.addEventListener('click', () => { audio.click(); loadouts.open('lay'); });

document.getElementById('pvp-quick').onclick = () => {
  audio.resume();
  fullscreen.enterBattleView(document.documentElement);
  net.send({ t: 'quickmatch', name: getSettings().name, classId: getSettings().ship });
  toast('Putting to sea…');
};

// ---------------------------------------------------------------- options --

const optName = document.getElementById('opt-name');
const optVol = document.getElementById('opt-volume');
const optSens = document.getElementById('opt-sens');
const optSkill = document.getElementById('opt-skill');
const optQuality = document.getElementById('opt-quality');
const optTitle = document.getElementById('opt-title');
const optShadows = document.getElementById('opt-shadows');
const optPotato = document.getElementById('opt-potato');
const optFps = document.getElementById('opt-fps');
const optFigures = document.getElementById('opt-figures');
const optRecoil = document.getElementById('opt-recoil');
const optPenCam = document.getElementById('opt-pencam');
const optFF = document.getElementById('opt-ff');
const optUR = document.getElementById('opt-ur');
const optUltraGfx = document.getElementById('opt-ultra-gfx');
const optUltraLite = document.getElementById('opt-ultra-lite');
const optArcSpot = document.getElementById('opt-arcade-spot');
const optArcRadar = document.getElementById('opt-arcade-radar');
const optMoAlly = document.getElementById('opt-mo-ally');
const optMoEnemy = document.getElementById('opt-mo-enemy');

optName.value = settings.name;
optVol.value = settings.volume;
optSens.value = Math.round(settings.sensitivity * 100);
optSkill.value = settings.botSkill;
optQuality.value = settings.quality;
if (optTitle) optTitle.value = titleSceneId(settings);
optShadows.checked = settings.shadows;
if (optPotato) optPotato.checked = settings.potato === true;
if (optFps) optFps.value = String(settings.fpsCap || 0);
if (optFigures) optFigures.checked = settings.figures === true;
optRecoil.checked = settings.recoil;
if (optPenCam) optPenCam.checked = settings.penCam !== false;
if (optFF) optFF.checked = settings.friendlyFire === true;
if (optUR) optUR.checked = settings.ultraRealism === true;
if (optUltraGfx) optUltraGfx.checked = settings.ultraGraphics === true;
if (optUltraLite) optUltraLite.checked = settings.ultraLite === true && settings.ultraGraphics !== true;
if (optArcSpot) optArcSpot.checked = settings.arcadeSpotting === true;
if (optArcRadar) optArcRadar.checked = settings.arcadeRadar === true;
if (optMoAlly) optMoAlly.checked = settings.moBreathAlly !== false;
if (optMoEnemy) optMoEnemy.checked = settings.moBreathEnemy !== false;
document.getElementById('vol-val').textContent = settings.volume;
document.getElementById('sens-val').textContent = settings.sensitivity.toFixed(1);

optName.oninput = () => { setSettings({ name: optName.value || 'Captain' }); document.getElementById('pvp-name').value = optName.value; };
optVol.oninput = () => {
  setSettings({ volume: Number(optVol.value) });
  document.getElementById('vol-val').textContent = optVol.value;
  audio.setVolume(Number(optVol.value));
};
optSens.oninput = () => {
  const s = Number(optSens.value) / 100;
  setSettings({ sensitivity: s });
  document.getElementById('sens-val').textContent = s.toFixed(1);
};
optSkill.onchange = () => setSettings({ botSkill: optSkill.value });
// Which battle plays behind the menus: changed over at once, behind a fade.
if (optTitle) {
  optTitle.onchange = () => {
    setSettings({ titleScene: optTitle.value });
    title?.setScenario(titleSceneId());
  };
}
optQuality.onchange = () => { setSettings({ quality: optQuality.value, plainHigh: false }); applyQuality(); toast('Quality applies to the next battle.'); };
optShadows.onchange = () => { setSettings({ shadows: optShadows.checked }); title?.setShadows(); };
if (optPotato) {
  optPotato.onchange = () => {
    setSettings({ potato: optPotato.checked });
    applyQuality();
    try { title?.setUltra(ultraWanted()); } catch { ultraFailed(); }
    toast(optPotato.checked
      ? 'Potato mode on from the next battle.'
      : 'Potato mode off from the next battle.');
  };
}
if (optFps) optFps.onchange = () => setSettings({ fpsCap: Number(optFps.value) || 0 });
if (optFigures) optFigures.onchange = () => { setSettings({ figures: optFigures.checked }); showFigures(optFigures.checked); };
optRecoil.onchange = () => setSettings({ recoil: optRecoil.checked });
if (optPenCam) optPenCam.onchange = () => setSettings({ penCam: optPenCam.checked });
if (optUR) optUR.onchange = () => { setSettings({ ultraRealism: optUR.checked }); toast(optUR.checked ? 'Ultra-Realism Mechanics on from the next battle.' : 'Ultra-Realism Mechanics off from the next battle.'); };
// Ultra Graphics and its Lite: on at once (on the title's battle, behind
// this panel, and in every battle after), then checked: see ultraCheck.
function pickUltra(gfx, lite) {
  setSettings({ ultraGraphics: gfx, ultraLite: lite });
  if (optUltraGfx) optUltraGfx.checked = gfx;
  if (optUltraLite) optUltraLite.checked = lite;
  ultraNote(false);
  applyQuality();
  const mode = ultraWanted();
  if (!mode) {
    ultraCheck = null;
    try { title?.setUltra(null); } catch { /* off is off */ }
    if (gfx || lite) toast('Potato mode is on, and wins. Turn it off for Ultra Graphics.');
    return;
  }
  if (!ultraAllowed(mode)) { ultraFailed(); return; }
  try {
    title?.setUltra(mode);
  } catch (e) {
    console.warn('Steel Currents: Ultra Graphics would not build', e);
    ultraFailed();
    return;
  }
  startUltraCheck('title');
}
if (optUltraGfx) optUltraGfx.onchange = () => pickUltra(optUltraGfx.checked, false);
if (optUltraLite) optUltraLite.onchange = () => pickUltra(false, optUltraLite.checked);
if (optArcSpot) {
  optArcSpot.onchange = () => {
    setSettings({ arcadeSpotting: optArcSpot.checked });
    toast(optArcSpot.checked ? 'Arcade battles keep spotting from the next battle: ships must be sighted before they can be shot at.'
      : 'Arcade battles off spotting from the next battle: every ship is seen.');
  };
}
if (optArcRadar) {
  optArcRadar.onchange = () => {
    setSettings({ arcadeRadar: optArcRadar.checked });
    toast(optArcRadar.checked ? 'Arcade battles keep radar accuracy from the next battle.'
      : 'Arcade battles off radar accuracy from the next battle: every ship shoots alike.');
  };
}
// Monster One's breath, on either side: told to a battle under way at once.
for (const [el, key, who] of [[optMoAlly, 'moBreathAlly', 'Allied'], [optMoEnemy, 'moBreathEnemy', 'Enemy']]) {
  if (!el) continue;
  el.onchange = () => {
    setSettings({ [key]: el.checked });
    if (battle && battle.sendMonsterRules) battle.sendMonsterRules();
    toast(`${who} Monster One's atomic breath ${el.checked ? 'on' : 'off'}.`);
  };
}
if (optFF) optFF.onchange = () => { setSettings({ friendlyFire: optFF.checked }); toast(optFF.checked ? 'Friendly fire on from the next battle.' : 'Friendly fire off from the next battle.'); };

// ------------------------------------------------------------------- net --

// Every battle is hosted on this device, so there is no link whose state is
// worth reporting. What the corner of the title screen says instead is whether
// the game can be played with no signal at all -- see offlineState below.

net.on('error', (m) => toast(m.msg || 'The signal was refused.'));

net.on('joined', (m) => onJoined(m, net));

function onJoined(m, link) {
  // Building a fleet is the other place the game stops dead for a second or
  // two: every hull in the battle is lofted, plated, welded and dressed here.
  // It goes up behind the loading screen for the same reason the harbour does.
  boot.hold('Building the fleet', () => {
    joinBattle(m, null, link);
    // Every ship in it built behind this screen, a ship a frame, rather than
    // all of them in the battle's first frame and then each enemy again in
    // the frame he is sighted. The battle itself waits (see drawFrame).
    const b = battle;
    if (!b || !b.prebuild) return null;
    return b.prebuild((n, of) => boot.say('Building the fleet', 0.1 + 0.85 * (n / of))).then(() => {
      if (battle !== b || !b.scene) return;
      // And everything they are drawn with compiled now, behind the
      // screen, the ships not yet sighted included -- and as each will be
      // drawn once she has been holed, charred or cut, which was otherwise
      // compiled a couple of seconds after she was first seen.
      try {
        b.scene.warmCuts([...b.scene.shipViews.values(), ...(b.scene.parked?.values() || [])]);
      } catch { /* compiled when each is first seen instead */ }
      const compiled = warmScene(b.scene.scene, b.scene.camera, b.scene);
      // The screen stays up until the graphics card has finished them (the
      // compile above only starts them, where the browser can compile in the
      // background) -- otherwise the first frames of the battle wait on each
      // in turn and the opening salvo is a slideshow. Never longer than a few
      // seconds: a driver that never says it is done is not waited on forever.
      // And then two frames of it drawn behind the screen before it comes
      // down: the first frame of a battle is the one that hands every hull in
      // sight to the graphics card, and that is a stall worth hiding too.
      return Promise.race([compiled, new Promise((r) => { setTimeout(r, 4000); })]).then(() => new Promise((resolve) => {
        requestAnimationFrame(() => requestAnimationFrame(() => setTimeout(resolve, 0)));
      }));
    });
  });
}

/**
 * Every material in a scene compiled now, the hidden ones included.
 *
 * The renderer's own compile only walks what is visible, and a battle keeps
 * most of what it will ever draw hidden until it is wanted: the pools of
 * explosions, splashes, fires, smoke, debris, tracer and flak, the bombs and
 * the torpedoes. Each of those was compiled the first time it was shown --
 * which is to say in the frame of the first salvo, the first hit and the
 * first fire, each a stall of its own just when the battle was busiest. So
 * for the length of the call everything hidden is shown, and put back.
 */
function warmScene(scene, camera, from = null) {
  const hidden = [], into = renderer.getRenderTarget?.() || null;
  scene.traverse((o) => { if (!o.visible) { hidden.push(o); o.visible = true; } });
  let done = null;
  try {
    // For the target it will be drawn into: a shader is another one for the
    // finishing chain's than for the screen, and has shadows in it or not.
    const target = from?.readyToWarm?.();
    if (target) renderer.setRenderTarget(target);
    done = renderer.compileAsync ? renderer.compileAsync(scene, camera) : renderer.compile(scene, camera);
  } catch { /* compiled as each is first drawn instead */ } finally {
    // The programs are made in the call itself; only their finishing is waited
    // for, so the scene can be put back as it was at once.
    renderer.setRenderTarget(into);
    for (const o of hidden) o.visible = false;
  }
  return done && typeof done.then === 'function' ? done.then(() => {}, () => {}) : Promise.resolve();
}

function joinBattle(m, replay = null, link = net) {
  if (battle) { battle.dispose(); battle = null; }
  // The title's own battle is let go before this one is built: kept under
  // it, it was most of a gigabyte the battle never draws, and an iPad
  // closed the page for it. It is built again on the way back.
  dropTitle();
  // A battle the battle service is running, with other captains in it.
  mpBattle = !replay && link !== net;
  battle = new Battle({
    renderer, net: replay || link, input,
    world: m.world,
    shipId: m.shipId,
    team: m.team,
    classId: getSettings().ship,
    roster: m.roster,
    mode: m.mode,
    // A staged battle is watched from the director's chair, and so is every
    // replay. See director.js.
    director: !!m.director || !!replay,
    stage: m.stage || null,
    replay,
    title: replay ? `Replay · ${replay.rec.title}` : mpBattle ? 'Multiplayer Battle' : 'Staged Battle',
    mp: mpBattle,
    onExit: (result) => (replay ? endReplay(replay) : endBattle(result)),
  });
  window.__battle = battle;   // handy handle for debugging in the console
  window.__audio = audio;
  show('battle');
  input.enabled = true;
  resize();
  // Every material in the battle compiled now, behind the first second of
  // it, rather than the first time each one comes into view -- which was a
  // hitch every time a new class of ship, or a fire, or a squadron did.
  const warm = battle;
  setTimeout(() => {
    if (battle !== warm || !warm.scene) return;
    warmScene(warm.scene.scene, warm.scene.camera, warm.scene);
  }, 600);
  audio.resume();
  if (replay) replay.play();
  else toast(m.director ? 'Action' : 'Battle stations');
}

// ---------------------------------------------------------------- replay --
//
// Every battle is recorded as it is fought (see LocalNet.record), and the
// result screen offers it back: the whole action from the director's chair,
// slowed, stopped, wound back and filmed from wherever the camera is wanted.

let lastResult = null;

let replayAsked = false;
async function startReplay() {
  if (replayAsked) return;
  replayAsked = true;
  // Asked for in the press itself: a browser gives the whole screen to nothing later.
  if (net.recording) fullscreen.enterBattleView(document.documentElement);
  let rec = null;
  try { rec = await net.finishRecording(); } finally { replayAsked = false; }
  if (current !== 'result') return;
  if (!rec || !rec.marks.length) { toast('There is nothing recorded to replay.'); return; }
  const replay = new ReplayNet(rec);
  boot.hold('Setting the scene', () => joinBattle(rec.joined, replay));
  if (rec.full) toast('The recording ran out of room before the end of the battle.');
}

function endReplay(replay) {
  replay.stop();
  if (battle) { battle.dispose(); battle = null; }
  if (lastResult && lastResult.roster) show('result');
  else show('title');
}

document.getElementById('result-replay')?.addEventListener('click', () => {
  audio.click();
  startReplay();
});

// A battle on this device starts in the same breath as it is joined, while the
// fleet is still being built behind the loading screen: the toast then landed
// on the order-of-battle chart, over its buttons. joinBattle says "Battle
// stations" itself once the battle is up, so this is only for a room whose
// lobby clock ran down after the captain was already aboard.
net.on('start', () => { if (battle) toast('Enemy fleet sighted'); });
net.on('countdown', (m) => { if (m.s > 0 && m.s <= 10) toast(`Battle begins in ${m.s}…`); });

function endBattle(result) {
  if (battle) { battle.dispose(); battle = null; }
  // The tutorial goes back to its own screen, whichever way it ended: it is not
  // a battle to be scored, replayed or counted towards the Steel Scraps.
  if (coach.active) {
    coach.end();
    // Over by itself -- sunk, or won -- rather than left: the room goes too.
    if (result && result.roster) net.send({ t: 'leave' });
    openTutorial();
    return;
  }
  lastResult = result;
  // A multiplayer battle is the battle service's, and is not recorded here:
  // the captain is taken out of it, and there is no replay to offer.
  const wasMp = mpBattle;
  if (mpBattle) { mpBattle = false; mpUi.leaveBattle(); }
  // The replay is offered whenever there is a battle on record to play,
  // whether it was fought to a finish or left half way.
  const replayKey = document.getElementById('result-replay');
  const recorded = !wasMp && !!net.recording;
  if (replayKey) replayKey.hidden = !recorded;
  if (wasMp && !(result && result.roster)) { show('mp'); mpUi.open(); return; }
  if (!(result && result.roster) && recorded) {
    document.getElementById('result-title').textContent = 'Battle over';
    document.getElementById('result-sub').textContent = 'Left before the end.';
    document.getElementById('result-table').innerHTML = '';
    show('result');
    return;
  }
  if (result && result.roster) {
    document.getElementById('result-title').textContent =
      result.winner < 0 ? 'Draw' : result.winner === result.yourTeam ? 'Victory' : 'Battle over';
    renderResult(result);
    show('result');
    // Every second battle carries an ad (premium.js); it plays over the
    // Results screen once that is up. Never needed to carry on.
    setTimeout(() => { afterBattle().catch(() => {}); }, 700);
  } else {
    show('title');
  }
}

function renderResult(result) {
  document.getElementById('result-sub').textContent =
    ({ points: 'Decided on points.', elimination: 'One fleet was wiped from the sea.', timeout: 'Time expired.', mutual: 'Both fleets went down.', survived: 'She stayed afloat until the strikes stopped coming.' })[result.reason] || '';
  const rows = result.roster
    .slice()
    .sort((a, b) => b.dmg - a.dmg)
    .map((r) => `<tr class="t${r.team}"><td>${r.type}</td><td>${r.name}</td>
      <td>${SHIP_CLASSES[r.cls].name}</td><td>${r.kills} kills</td>
      <td>${r.dmg.toLocaleString()} damage</td><td>${r.hits} hits</td><td>${r.cits} citadels</td></tr>`)
    .join('');
  document.getElementById('result-table').innerHTML =
    `<tr><th></th><th>Captain</th><th>Ship</th><th></th><th></th><th></th><th></th></tr>${rows}`;
}

// ------------------------------------------------------- ultra check --
//
// Ultra Graphics (or its Lite) is put on the moment its box is ticked, and on
// every battle from its first frame. For the next few seconds the frames are
// timed; a device that cannot draw it at a playable rate -- or cannot build
// it, or drops the picture -- has it taken off again, its box unticked, and
// the small line "Device Unable To Handle Graphics" shown instead.

const ULTRA_FPS = 24;        // the least a device must keep up with Ultra on
const ULTRA_SETTLE = 1.5;    // seconds of shader compiling not counted
const ULTRA_SPAN = 6;        // seconds timed after that
const ULTRA_BY = 9.5;        // seconds by which the verdict is in, if it can be
let ultraCheck = null;
// The last frame's real length: dt is held to a twentieth of a second, which
// would hide a device drawing five frames a second.
let frameInterval = 1 / 60;

/** What the settings ask for (settings.js): Ultra's 'full' or 'lite', High's own chain 'high', or null. */
const ultraWanted = fxWanted;
/** Whether a device whose graphics have dropped the page may still try it. */
function ultraAllowed(mode) { return GPU.level <= (mode === 'lite' ? 1 : 0); }

function startUltraCheck(where) {
  ultraCheck = { where, t: 0, n: 0, sum: 0 };
}

/** A frame drawn with Ultra on, where the check is looking. */
function feedUltraCheck(where, interval) {
  const c = ultraCheck;
  if (!c || c.where !== where) return;
  // Not while the ships are still coming in behind the loading screen: the
  // frames are slow then for reasons that have nothing to do with the card.
  if (boot.el && !boot.el.classList.contains('gone')) return;
  // The clock is real time, so the verdict is in within ULTRA_SETTLE +
  // ULTRA_SPAN seconds however slow the frames; a stall of over a second (a
  // tab switch) counts as a second against it.
  c.t += interval;
  // Nor is a frame begun while the shaders were compiling.
  if (c.t - interval < ULTRA_SETTLE) return;
  // The timed window opens on the first frame after that, however long the
  // compiling took, and runs ULTRA_SPAN seconds -- cut short so the verdict
  // is in by ULTRA_BY, but never under two seconds of frames.
  if (c.start === undefined) c.start = c.t - interval;
  c.n++;
  c.sum += Math.min(interval, 1);
  const span = Math.max(2, Math.min(ULTRA_SPAN, ULTRA_BY - c.start));
  if (c.t - c.start < span) return;
  ultraCheck = null;
  if (c.n / Math.max(1e-3, c.sum) < ULTRA_FPS) ultraFailed();
}

function ultraNote(on) {
  const el = document.getElementById('ultra-note');
  if (el) el.hidden = !on;
  const fly = document.getElementById('gfx-note');
  if (!fly) return;
  clearTimeout(ultraNote.timer);
  // Over a battle only: in Options the line under the boxes says it.
  fly.classList.toggle('show', !!on && current === 'battle');
  if (on) ultraNote.timer = setTimeout(() => fly.classList.remove('show'), 6000);
}

/** The device could not carry it: off everywhere, and said so. */
function ultraFailed() {
  ultraCheck = null;
  // High's: the same quality without the chain, and nothing said about it.
  if (ultraWanted() === 'high') {
    setSettings({ plainHigh: true });
    try { title?.setUltra(null); } catch { /* off is off */ }
    try { battle?.scene?.dropUltra?.(); } catch { /* off is off */ }
    return;
  }
  setSettings({ ultraGraphics: false, ultraLite: false });
  if (optUltraGfx) optUltraGfx.checked = false;
  if (optUltraLite) optUltraLite.checked = false;
  try { title?.setUltra(null); } catch { /* off is off */ }
  try { battle?.scene?.dropUltra?.(); } catch { /* off is off */ }
  applyQuality();
  ultraNote(true);
}

// ------------------------------------------------------------------ loop --

let last = performance.now();
// How many frames have thrown, and whether the captain has been told. One bad
// frame used to be the end of the game: the loop asked for the next frame on
// its last line, so anything that threw anywhere in it stopped the loop dead
// and the picture froze with no word about why. It is asked for in a `finally`
// now, so a frame that goes wrong costs a frame.
let frameErrors = 0;
let due = 0;
function frame(now) {
  // Fewer frames than the screen would take, if he has asked for that: a cooler
  // device and a battery that lasts.
  const cap = getSettings().fpsCap;
  if (cap) {
    const step = 1000 / cap;
    if (now < due - 2) { requestAnimationFrame(frame); return; }
    due = Math.max(due + step, now);
  }
  const interval = (now - last) / 1000;
  const dt = Math.min(0.05, interval);
  frameInterval = interval;
  last = now;
  countFrame(interval);
  govern(interval);
  try {
    drawFrame(dt);
  } catch (e) {
    frameErrors++;
    // Once in the console with the whole stack, so it can be fixed; once on
    // the screen, so nobody is left wondering whether the game has hung.
    if (frameErrors === 1) {
      console.error('Steel Currents: a frame failed', e);
      toast('Something went wrong drawing that frame, carrying on.');
    }
  } finally {
    requestAnimationFrame(frame);
  }
}

let potatoSkip = false;
let titleDt = 0;
function drawFrame(dt) {
  if (battle && current === 'battle' && battle.building) {
    // Its fleet is still being built behind the loading screen (see
    // Battle.prebuild): nothing of it is drawn until that is done.
  } else if (battle && current === 'battle') {
    // The title's Ultra holds a frame's worth of memory nobody sees in a battle.
    if (title && title.ultraMode) title.setUltra(null);
    if (!battle.ultraChecked && battle.scene) {
      battle.ultraChecked = true;
      const mode = ultraWanted();
      if (mode && !battle.scene.ultra) ultraFailed();
      else if (mode) startUltraCheck('battle');
    }
    // A step that goes wrong is still followed by a picture of the battle: the
    // frame's own error is told of in frame().
    try { battle.update(dt); } finally { battle?.render(); }
    feedUltraCheck('battle', frameInterval);
  } else if (current === 'map') {
    // The chart is a 2D canvas that repaints only when something moves, so the
    // scene behind it is left alone while it is up.
    deploy.update();
  } else if (current === 'lay') {
    layout.update();
  } else if (yard && current === 'yard') {
    yard.update(dt);
    yard.render();
  } else if (guns && current === 'guns') {
    guns.update(dt);
    guns.render();
  } else if (bombers && current === 'bombers') {
    bombers.update(dt);
    bombers.render();
  } else if (current === 'custom') {
    // Nothing of the harbour shows through the briefing: its chart covers the
    // screen edge to edge and the fleets are laid over that. Rendering the sea
    // behind it buys a frame nobody can see, and that frame is the one
    // standing between a captain and the chart when he opens it -- the scene
    // is queued several frames deep, and the chart waits for all of them.
    // Nothing here is drawn at less detail; it is simply not drawn twice.
  } else if (title) {
    // Potato mode: behind a menu panel the harbour is only a backdrop, so it
    // is drawn every other frame and the menus stay quick.
    if (getSettings().potato && current !== 'title' && (potatoSkip = !potatoSkip)) {
      titleDt += dt;
      return;
    }
    // Ultra on the title's battle as the settings ask: put back after a
    // battle, taken off when Potato mode or the check says so.
    const want = ultraWanted();
    if (title.ultraMode !== (want && ultraAllowed(want) ? want : null)) {
      try {
        title.setUltra(want && ultraAllowed(want) ? want : null);
        if (title.ultraMode && !ultraCheck) startUltraCheck('title');
      } catch (e) {
        console.warn('Steel Currents: Ultra Graphics would not build', e);
        ultraFailed();
      }
    }
    title.update(dt + titleDt);
    titleDt = 0;
    title.render();
    feedUltraCheck('title', frameInterval);
  }
}

window.addEventListener('keydown', (e) => {
  if (e.code === 'Escape' && !eraEl.hidden) { closeEra(); return; }
  if (e.code === 'Escape' && !armEl.hidden) { closeArms(); return; }
  if (e.code === 'Escape' && current === 'yard') { closeYard(); return; }
  // The gun park and the bomber yard back out to the briefing the same way the
  // shipyard does: a commander who has just looked a battery over wants the
  // order of battle back, not the title screen.
  if (e.code === 'Escape' && current === 'guns') { closeGuns(); return; }
  if (e.code === 'Escape' && current === 'bombers') { closeBombers(true); return; }
  // Backing out of the plan goes to the briefing, not to the title screen: the
  // fleets are still there and the captain is one keystroke from another try.
  if (e.code === 'Escape' && current === 'lay') { show('custom'); return; }
  if (e.code === 'Escape' && current !== 'title' && current !== 'battle') show('title');
  // The arrows and the zoom work on whichever of the three yards is up.
  const step = { yard: stepYard, guns: stepGuns, bombers: stepBombers }[current];
  const scene = { yard, guns, bombers }[current];
  if (!step) return;
  if (e.code === 'ArrowLeft') step(-1);
  else if (e.code === 'ArrowRight') step(1);
  else if (e.code === 'Equal' || e.code === 'NumpadAdd') scene?.zoom(-1);
  else if (e.code === 'Minus' || e.code === 'NumpadSubtract') scene?.zoom(1);
});
window.addEventListener('pointerdown', () => audio.resume(), { once: true });

applyQuality();
telemetry(() => ({ renderer, scale: governor.scale }));
if (getSettings().figures || /[?&]perf=1\b/.test(location.search)) showFigures(true);

// Who is at the wheel. Everybody goes straight to the menu: a device with no
// account on it is given a guest's, without being asked.
const signedIn = account.current();
if (signedIn?.name) setSettings({ name: signedIn.name });
else if (!signedIn) account.signIn('guest').catch(() => {});
show('title');

net.connect();

// On the web the hulls are fetched only when a battle wants them, so a
// captain who lost his signal could not sortie. The service worker keeps every
// file the game can ask for on this device (see client/sw.js). The apps and
// the one-file build carry everything already, and have no /sw.js to ask for.
// Whether the game will play with no signal, in the corner of the title
// screen: the worker is asked what it has put away (see client/sw.js), and
// asked again every few seconds until it has everything. The apps and the
// one-file build carry every file already; a page served some other way, with
// no worker to keep it, says nothing rather than guess.
const offlineEl = document.getElementById('offline-state');
function sayOffline(text, done) {
  if (!offlineEl) return;
  offlineEl.hidden = false;
  offlineEl.textContent = text;
  offlineEl.classList.toggle('online', done);
}
function askWorker() {
  return navigator.serviceWorker.ready.then((reg) => new Promise((resolve) => {
    const ch = new MessageChannel();
    const timer = setTimeout(() => resolve(null), 4000);
    ch.port1.onmessage = (e) => { clearTimeout(timer); resolve(e.data); };
    reg.active ? reg.active.postMessage({ t: 'status' }, [ch.port2]) : resolve(null);
  }));
}
async function offlineState() {
  if (offlineState.timer) return;
  sayOffline('Saving for offline play…', false);
  const poll = async () => {
    let st = null;
    try { st = await askWorker(); } catch { /* no worker */ }
    offlineState.timer = null;
    if (!st) { sayOffline('Saving for offline play…', false); }
    else if (!st.shell) {
      sayOffline(`Saving for offline play… ${Math.round(100 * st.shellHave / st.shellOf)}%`, false);
    } else if (!st.filled && st.full) {
      // Out of room: asking again would only fetch what cannot be kept.
      sayOffline(`Offline ready · ${Math.floor(100 * st.filesHave / st.filesOf)}% of ships saved (device storage full)`, true);
      return;
    } else if (!st.filled) {
      // Asked again every time: a browser stops an idle worker part way
      // through, and the fill goes on from where it was only when asked.
      sayOffline(`Saving ships for offline play… ${Math.min(99, Math.floor(100 * st.filesHave / st.filesOf))}%`, false);
      navigator.serviceWorker.ready.then((reg) => reg.active?.postMessage({ t: 'fill' })).catch(() => {});
    } else {
      sayOffline('Offline ready · everything saved', true);
      return;
    }
    offlineState.timer = setTimeout(poll, 5000);
  };
  poll();
}
if (window.Capacitor || location.protocol === 'file:') sayOffline('Offline ready', true);

// Resolves to the worker's registration, or null where there is none; and what
// it keeps for later is asked for once the loading screen is done with it.
let kept = null;
let keepRest = () => {};
if ('serviceWorker' in navigator && /^https?:$/.test(location.protocol) && !window.Capacitor) {
  // Once it has taken over, it is asked to keep the rest -- every hull --
  // behind the game, and asked again whenever the line comes back.
  const fill = () => navigator.serviceWorker.ready
    .then((reg) => reg.active?.postMessage({ t: 'fill' })).catch(() => {});
  // Beside the page: the server hands it out at the root, and the split build
  // puts one in the folder with its page (build/standalone.mjs). A page shown
  // somewhere that will not run one -- inside another site's frame, say --
  // says so in the corner rather than leaving the captain to find out at sea.
  // Ask the browser to keep the store: without it, a browser short of room
  // clears it (Safari after a week unused) and the ships are gone.
  try { navigator.storage?.persist?.().catch(() => {}); } catch { /* not offered */ }
  const keep = () => navigator.serviceWorker.register('./sw.js')
    .then((reg) => { keepRest = () => { fill(); offlineState(); }; return reg; },
      () => { sayOffline('Offline saving is not available here', false); return null; });
  window.addEventListener('online', fill);
  kept = document.readyState === 'complete' ? keep()
    : new Promise((go) => { window.addEventListener('load', () => go(keep()), { once: true }); });
}
requestAnimationFrame(frame);

// Every ship is brought in first (loadgate.js), the bar and the figures over it
// counting the bytes as they land. Then the title's battle, built behind the
// loading screen. Two frames of waiting before it,
// so the screen the player is looking at is one the browser has actually
// painted rather than one it has merely been told about.
boot.say('Loading ships');
loadEverything({ kept, onBytes: (have, total) => boot.bytes(have, total) }).then((how) => {
  window.__loaded = how;   // how the wait ended, for the console
  keepRest();
  // Let in without all of them, the bar stays at what is truly in.
  boot.say('Putting to sea', how === 'done' || !boot.mem?.textContent ? 1 : null);
  putToSea();
});
const putToSea = () => requestAnimationFrame(() => requestAnimationFrame(() => {
  try {
    title = new TitleScene(renderer);
    titleBuilt = true;
    // A handle on the title screen, the same as `window.__battle` gives one on
    // a battle. The menu is the heaviest scene in the game and the hardest to
    // reason about from the outside; being able to reach into it from the
    // console is what found the sky.
    window.__title = title;
    resize();
    boot.say('Flying off the strike');
    // One more frame so the sea is drawn under the screen before it lifts,
    // rather than the player watching it appear.
    requestAnimationFrame(() => requestAnimationFrame(() => {
      boot.done();
      // The aircraft every battle flies, fetched behind the title screen.
      // The ships come in when they are wanted (see preloadShips). A failure
      // is left for whichever asks next, which tries again.
      setTimeout(() => preloadShips(), 300);
    }));
  } catch (e) {
    console.error('Steel Currents: the title battle would not build', e);
    boot.el?.classList.add('stuck');
    boot.say('Could not put to sea, reload to try again', 1);
  }
}));


// -------------------------------------------------------------- tutorial --
//
// One battle, fought on this device like any custom one -- its fleets go
// through the briefing's own request, so it is built exactly as one would be --
// and the coach lays its card and its arrows over it. See tutorial.js.

phoneHud();
tapsWhileHeld(document.getElementById('screen-battle'));
const coach = new TutorialCoach({
  getBattle: () => battle,
  net,
  // Out of it: the battle is left, and endBattle brings this screen up.
  onQuit: () => {
    audio.click();
    if (battle) battle.leave();
    else { coach.end(); openTutorial(); }
  },
});
window.__tutorial = coach;   // a handle for the console, like __battle

function openTutorial() {
  const { part, done } = tutorialState();
  document.getElementById('tut-reward').textContent = done ? 'You have earned the reward for this.' : `Finish it for ${TUTORIAL_REWARD} Steel Scraps.`;
  // What it goes through, ticked as far as he has got.
  const list = document.getElementById('tut-parts');
  list.innerHTML = '';
  TUTORIAL.parts.forEach((p, i) => {
    const li = document.createElement('li');
    li.className = i < part || (done && !part) ? 'done' : i === part ? 'next' : '';
    li.textContent = p.title;
    list.appendChild(li);
  });
  const go = document.getElementById('tut-go');
  go.textContent = part ? `Continue: ${TUTORIAL.parts[part].title}` : done ? 'Play it again' : 'Start';
  go.onclick = () => { audio.resume(); audio.click(); startTutorial(part); };
  const again = document.getElementById('tut-again');
  again.hidden = !part;
  again.onclick = () => { audio.resume(); audio.click(); startTutorial(0); };
  show('tutorial');
}

// Fought on open water, whatever the captain last picked on his own briefing.
const TUTORIAL_SEA = {
  lon: -30, lat: 45, name: 'North Atlantic Ocean',
  km: 32.0, w: 32.0, h: 32.0, room: 64.0, pins: null,
};

function startTutorial(part) {
  // The briefing builds the request, so this battle is raised the same way a
  // custom one is. The captain's own custom battle is put back as it was
  // afterwards.
  const keep = JSON.parse(JSON.stringify(briefing.state));
  briefing.loadState({ ...TUTORIAL.fleet, deploy: TUTORIAL_SEA });
  const req = briefing.request();
  briefing.loadState(keep);
  fullscreen.enterBattleView(document.documentElement);
  coach.begin(part);
  net.send({
    ...req,
    // Whichever battle the briefing was last set up for, this is a plain one,
    // and both sides are on the map from the start.
    staged: false,
    arcade: true,
    roomName: 'Tutorial',
    botSkill: 'rookie',
    ...TUTORIAL.extra,
  });
}
