// The Tutorial: one button for each part of the game, and behind each a small
// battle set up to teach it.
//
// A lesson is a list of steps. Each step says what to do, points an arrow at
// the control that does it, and watches the battle -- what the captain's
// battle object says, and what orders go down the wire -- until it is done.
// Every step can be skipped, because on a phone some of them (a key, a right
// mouse button) have no exact equivalent, and nobody should be stuck behind
// a step they cannot do. The last step of every lesson pays its reward.

import { whereIs } from './phonehud.js';
import { awardScraps } from './premium.js';

/** What finishing a lesson pays, in Steel Scraps. */
export const LESSON_REWARD = 20;

const DONE_KEY = 'steel-currents:tutorial';

/** The lessons finished on this device. */
function readDone() {
  try {
    const raw = JSON.parse(localStorage.getItem(DONE_KEY) || 'null');
    return raw && typeof raw === 'object' && raw.done && typeof raw.done === 'object' ? raw.done : {};
  } catch { return {}; }
}

function writeDone(done) {
  try { localStorage.setItem(DONE_KEY, JSON.stringify({ done })); } catch { /* not kept */ }
}

// ------------------------------------------------------------ what to read --

const lastSnap = (b) => b.snapshots?.[b.snapshots.length - 1] || null;
const enemiesOf = (b) => (lastSnap(b)?.ships || []).filter((s) => s.tm !== b.team && s.a);
const ownSnap = (b) => b.ownSnap || null;
/** How far round the view has been turned since `from`, in radians. */
const turned = (b, from) => Math.abs(Math.atan2(Math.sin(b.yaw - from), Math.cos(b.yaw - from)));
const isTouch = () => typeof window !== 'undefined' && window.matchMedia?.('(pointer: coarse)').matches;

/** The bearing from her to a point, against the bearing of the aim point. */
function aimOff(b, at) {
  const own = ownSnap(b);
  const ap = b.aimPoint;
  if (!own || !ap) return Math.PI;
  const want = Math.atan2(at.x - own.x, at.z - own.z);
  const have = Math.atan2(ap.x - own.x, ap.z - own.z);
  return Math.abs(Math.atan2(Math.sin(want - have), Math.cos(want - have)));
}

/** The enemy nearest her, from the last picture. */
function nearestEnemy(b) {
  const own = ownSnap(b);
  if (!own) return null;
  let best = null;
  for (const e of enemiesOf(b)) {
    const d = Math.hypot(e.x - own.x, e.z - own.z);
    if (!best || d < best.d) best = { s: e, d };
  }
  return best && best.s;
}

// ------------------------------------------------------------- the lessons --
//
// `fleet` is a briefing state (see Briefing.loadState). `extra` goes on the
// battle request. Each step is:
//   text      what the card says (a string, or a function of the battle)
//   target    a CSS selector to point the arrow at, or a function returning one
//   start     called once when the step comes up, with (battle, memo)
//   done      (battle, memo, sent) => true once the step is done; `sent` is
//             the list of orders sent since the step came up. No `done` means
//             the card has a Next button instead.
//   key       the label the card gives the keyboard way of doing it

export const LESSONS = [
  {
    id: 'bridge',
    title: 'The Bridge',
    blurb: 'Speed, course, the camera and the chart',
    fleet: { allyFleet: ['fletcher'], enemyFleet: ['fletcher'], time: 'noon', weather: 'sunny' },
    steps: [
      { text: 'Welcome aboard, Captain. This is your bridge. Over the next few minutes you will learn to get her under way, steer her, and read the sea around you.' },
      {
        text: 'Ring up some speed. Press W a few times, or tap the telegraph and pick a speed. S takes it off again.',
        target: '#key-helm',
        key: 'W / S',
        done: (b) => (b.localShip?.notch ?? 1) >= 3,
      },
      {
        text: 'Look around. Move the mouse, or drag across the sea, to turn the view round your ship.',
        key: 'Mouse / drag',
        start: (b, m) => { m.yaw = b.yaw; },
        done: (b, m) => turned(b, m.yaw) > 0.35,
      },
      {
        text: 'She is steered from the plot, not a wheel. Tap open water on the plot and she will turn and steam for that spot.',
        target: '#minimap-wrap',
        key: 'Click the plot',
        done: (b, m, sent) => sent.some((x) => x.t === 'goto' && x.x != null) || b.wayX != null,
      },
      {
        text: 'Q cancels the course and she holds the heading she is on. Press C to change camera.',
        key: 'C',
        start: (b, m) => { m.cam = b.camMode; },
        done: (b, m) => b.camMode !== m.cam,
      },
      {
        text: 'The magnifier opens the big chart table, with the whole battle on it. Open it (or press M).',
        target: '#plot-open',
        key: 'M',
        done: (b) => !!b.mapBig,
      },
      {
        text: 'Courses can be laid on the big chart as well. Put it away again: press M, or tap anywhere off the chart.',
        target: null,
        key: 'M',
        done: (b) => !b.mapBig,
      },
      { text: 'That is the bridge: the telegraph for speed, the plot for course, and the view is yours to turn. Well done, Captain.' },
    ],
  },
  {
    id: 'gunnery',
    title: 'Gunnery',
    blurb: 'Aiming, the scope, hits and the targeting board',
    fleet: { allyFleet: ['iowa'], enemyFleet: ['baltimore'], time: 'noon', weather: 'sunny' },
    steps: [
      { text: 'Your gun crews load and fire on their own. Your job is to tell them where: they lay the guns on wherever the crosshair in the middle of the screen is.' },
      {
        text: (b) => (nearestEnemy(b)
          ? 'There is an enemy cruiser out there -- the red mark on the plot. Turn the view until the crosshair is on her bearing.'
          : 'Find the enemy cruiser. The red mark on the plot shows where she was last seen; turn the view that way.'),
        target: '#minimap-wrap',
        key: 'Mouse / drag',
        done: (b) => { const e = nearestEnemy(b); return !!e && aimOff(b, e) < 0.12; },
      },
      {
        text: 'Hold the right mouse button for the gunnery scope: a closer look, and finer aim. Let go to come back out.',
        key: 'Right mouse',
        skipOnTouch: true,
        done: (b, m) => { if (b.scoped || b.input?.scoped) m.was = true; return !!m.was && !(b.scoped || b.input?.scoped); },
      },
      {
        text: 'Keep the crosshair on her and wait for the fall of shot. Each hit is written in the event log, here in the top left.',
        target: '#event-log',
        start: (b, m) => { m.hp = new Map(enemiesOf(b).map((e) => [e.i, e.hp])); },
        done: (b, m) => enemiesOf(b).some((e) => {
          if (!m.hp.has(e.i)) { m.hp.set(e.i, e.hp); return false; }
          return e.hp < m.hp.get(e.i);
        }),
      },
      {
        text: 'Hit! Open the targeting board to see where your shells are landing on her.',
        target: '#key-targeting',
        done: (b) => b.hud?.panel === 'targeting',
      },
      {
        text: 'The SHELL key rides your next salvo all the way to the target. Try it, and press it again to come back.',
        target: () => (document.getElementById('shell-cam')?.hidden ? null : '#shell-cam'),
        done: (b, m) => { if (b.shellCam) m.was = true; return !!m.was && !b.shellCam; },
      },
      { text: 'That is gunnery: put the crosshair on the enemy and your crews do the rest. Every hit shows in the event log.' },
    ],
  },
  {
    id: 'damage',
    title: 'Damage Control',
    blurb: 'Fires, flooding and the repair parties',
    fleet: { allyFleet: ['kgv'], enemyFleet: ['bismarck'], time: 'noon', weather: 'sunny' },
    extra: { botSkill: 'veteran' },
    steps: [
      { text: 'A battleship is coming for you, and she shoots well. You will be hit -- this lesson is about what to do about it.' },
      {
        text: 'The plate in the lower left is her condition: structure, flooding and internal integrity. Open the DAMAGE board for the detail.',
        target: '#key-dmg',
        done: (b) => b.hud?.panel === 'dmg',
      },
      {
        text: 'Ring up speed (W) so she is not a sitting target, and wait to be hit.',
        target: '.ship-plate',
        start: (b, m) => { m.hp = ownSnap(b)?.hp; },
        done: (b, m) => {
          const s = ownSnap(b);
          if (!s) return false;
          if (m.hp == null) m.hp = s.hp;
          return s.hp < m.hp || (s.f || 0) > 0 || (s.fl || 0) > 0;
        },
      },
      {
        text: 'She is hurt. Send the damage control party: press R, or the repair button on the damage board. It presses up the fire main and shores her holes, then needs time to get ready again. Fires take time to beat: send parties to REPAIR to put them out faster, before they get down into her.',
        target: '#key-dmg',
        key: 'R',
        done: (b, m, sent) => sent.some((x) => x.t === 'repair' || x.t === 'party'),
      },
      {
        text: 'The SHIP board shows her plan, with every part that has been hit. Open it.',
        target: '#key-ship',
        done: (b) => b.hud?.panel === 'ship',
      },
      { text: 'Get parties onto fires early: one left alone works down into her, spreads through her bulkheads and sets things off below. Well done.' },
    ],
  },
  {
    id: 'destroyer',
    title: 'Destroyer Tactics',
    blurb: 'Smoke, depth charges and manning a gun yourself',
    fleet: { allyFleet: ['fletcher'], enemyFleet: ['gato'], time: 'noon', weather: 'sunny' },
    steps: [
      { text: 'A destroyer is small and quick and carries tricks the big ships do not. There is an enemy submarine about.' },
      {
        text: 'Make smoke: press T. A smoke screen hides her from enemy gunners.',
        key: 'T',
        done: (b, m, sent) => sent.some((x) => x.t === 'smoke'),
      },
      {
        text: 'Let go a pattern of depth charges off her stern: press G. They are how a destroyer kills a submarine.',
        key: 'G',
        done: (b, m, sent) => sent.some((x) => x.t === 'dc'),
      },
      {
        text: 'Every gun and torpedo mount can be manned by hand. Open the ARSENAL board.',
        target: '#key-arms',
        done: (b) => b.hud?.panel === 'arms',
      },
      {
        text: 'Pick one of her mounts from the list to stand at it yourself.',
        target: '#conn-panel',
        done: (b) => !!b.gun,
      },
      {
        text: 'You are at the gun. Aim it with the mouse or a drag, and click (or Space) to fire. Press Esc, or pick it again, to hand it back to its crew.',
        key: 'Click / Space, Esc',
        done: (b, m, sent) => { if (sent.some((x) => x.t === 'shoot')) m.shot = true; return !b.gun; },
      },
      { text: 'Smoke to hide, depth charges for submarines, and any mount can be fought by hand. That is a destroyer.' },
    ],
  },
  {
    id: 'aviation',
    title: 'Carrier Aviation',
    blurb: 'Launching a strike and flying an aircraft yourself',
    fleet: { allyFleet: ['essex'], enemyFleet: ['fletcher'], time: 'noon', weather: 'sunny' },
    steps: [
      { text: 'A carrier fights with her aircraft. You will launch a strike, then take one of the aircraft and fly it yourself.' },
      {
        text: 'Open the AIR board.',
        target: '#key-air',
        done: (b) => b.hud?.panel === 'air',
      },
      {
        text: 'Launch a strike from the board, or press 4. Her aircraft come up on the lift and take off one after another.',
        target: '#conn-panel',
        key: '4',
        done: (b, m, sent) => sent.some((x) => x.t === 'strike' || x.t === 'autolaunch'),
      },
      {
        text: 'Wait for the first of them to get into the air...',
        done: (b) => (lastSnap(b)?.planes || []).some((p) => p.tm === b.team && (p.y || 0) > 15),
      },
      {
        text: 'Ride with them: press P, or tap one of your flights on the plot.',
        target: '#minimap-wrap',
        key: 'P',
        done: (b) => b.watching?.kind === 'plane' || !!b.flight,
      },
      {
        text: 'Now take the controls: press the aircraft button.',
        target: '#fly-take',
        done: (b) => !!b.flight,
      },
      {
        text: 'You are flying! Drag anywhere on the screen (or move the mouse) and she flies where you look -- up, down, round and over the top.',
        key: 'Drag / mouse',
        start: (b, m) => { m.yaw = b.flight?.aimYaw; m.pitch = b.flight?.aimPitch; },
        done: (b, m) => {
          const f = b.flight;
          if (!f) return false;
          if (m.yaw == null) { m.yaw = f.aimYaw; m.pitch = f.aimPitch; return false; }
          const dy = Math.abs(Math.atan2(Math.sin(f.aimYaw - m.yaw), Math.cos(f.aimYaw - m.yaw)));
          return dy + Math.abs(f.aimPitch - m.pitch) > 0.5;
        },
      },
      {
        text: 'The throttle is on the right. Slide it, or use W and S.',
        target: '#fly-throttle',
        key: 'W / S',
        start: (b, m) => { m.thr = b.hud?.fly?.throttle; },
        done: (b, m) => Math.abs((b.hud?.fly?.throttle ?? 1) - (m.thr ?? 1)) > 0.15,
      },
      {
        text: 'Fire her guns: hold a FIRE button, or Space.',
        target: '#fly-guns',
        key: 'Space',
        // Half a second of firing, however fast the frames come; and out of
        // the cockpit already is nothing to be stuck behind.
        done: (b, m) => {
          if (!b.flight) return true;
          const now = performance.now();
          if (b.hud?.fly?.firing || b.input?.down?.('Space')) m.fired = (m.fired || 0) + Math.min(250, now - (m.at || now));
          m.at = now;
          return (m.fired || 0) > 500;
        },
      },
      {
        text: 'Q and E roll her. When you are done, leave the cockpit and she flies on by herself.',
        target: '#fly-leave',
        done: (b) => !b.flight,
      },
      { text: 'Launch, ride, take the controls, and come back to the ship whenever you like. That is a carrier.' },
    ],
  },
  {
    id: 'submarine',
    title: 'Submarines',
    blurb: 'Diving, periscope depth and surfacing',
    fleet: { allyFleet: ['gato'], enemyFleet: ['fletcher'], time: 'noon', weather: 'sunny' },
    steps: [
      { text: 'A submarine hides under the sea. Under water she cannot be shot at by guns, but she is slow and destroyers hunt her with depth charges.' },
      {
        text: 'Ring up speed with W, then press the DIVE key once to take her down to periscope depth.',
        target: '#key-dive',
        done: (b) => (b.localShip?.depthCmd || 0) > 0.5,
      },
      {
        text: 'Press DIVE again to go deep. Deep, she cannot see or shoot, but she is safest from the enemy.',
        target: '#key-dive',
        start: (b, m) => { m.d = b.localShip?.depthCmd || 0; },
        done: (b, m) => (b.localShip?.depthCmd || 0) > m.d + 0.5,
      },
      {
        text: 'Press DIVE once more to bring her back up to the surface.',
        target: '#key-dive',
        done: (b) => (b.localShip?.depthCmd || 0) < 0.5,
      },
      { text: 'Surface to run fast, periscope depth to attack, deep to hide. That is a submarine.' },
    ],
  },
  {
    id: 'fleet',
    title: 'Fleet Command',
    blurb: 'Conning other ships and forming fleets',
    fleet: { allyFleet: ['iowa', 'cleveland', 'fletcher'], enemyFleet: ['baltimore'], time: 'noon', weather: 'sunny' },
    steps: [
      { text: 'You are not alone: two more ships of your side are in company. Any of them can be given orders from the plot.' },
      {
        text: 'Tap one of your other ships on the plot. The camera goes to her, and your orders now go to her.',
        target: '#minimap-wrap',
        done: (b) => b.watching?.kind === 'ship' && b.watching.id !== b.shipId,
      },
      {
        text: 'Now tap open water on the plot: she steams for it. Press W to give her more speed.',
        target: '#minimap-wrap',
        done: (b, m, sent) => sent.some((x) => x.t === 'goto' && x.ship != null && x.ship !== b.shipId && x.x != null),
      },
      {
        text: 'Come back to your own bridge: press H, or Esc.',
        key: 'H',
        done: (b) => !b.watching,
      },
      {
        text: 'FLEETS & SQUADRONS lets you group ships together, so an order to one is an order to all of them. Open it.',
        target: '#group-key',
        done: (b) => !!b.grouping,
      },
      {
        text: 'Tap your ships on the plot to pick them, then form them into a fleet with the bar under it -- or press the key again to close it.',
        target: '#minimap-wrap',
        done: (b, m, sent) => sent.some((x) => x.t === 'group') || !b.grouping,
      },
      { text: 'One captain, a whole fleet. Tap, order, and come home with H.' },
    ],
  },
  {
    id: 'ashore',
    title: 'On Foot',
    blurb: 'Leaving the bridge and walking her decks',
    fleet: { allyFleet: ['iowa'], enemyFleet: ['fletcher'], time: 'noon', weather: 'sunny' },
    steps: [
      { text: 'You can leave the bridge view and walk your ship as one of her crew.' },
      {
        text: 'Open the HUMAN VIEW board.',
        target: '#key-human',
        done: (b) => b.hud?.panel === 'human',
      },
      {
        text: 'Press Bridge to stand in her wheelhouse -- or tap a place on her plan and press Deploy.',
        target: '#conn-panel',
        done: (b) => !!b.man,
      },
      {
        text: 'Walk with W A S D (or the stick), look round by dragging, and Space jumps.',
        key: 'W A S D',
        start: (b, m) => { m.x = b.man?.x; m.z = b.man?.z; },
        done: (b, m) => {
          if (!b.man) return true;
          if (m.x == null) { m.x = b.man.x; m.z = b.man.z; return false; }
          return Math.hypot((b.man.x ?? 0) - m.x, (b.man.z ?? 0) - m.z) > 2;
        },
      },
      {
        text: 'Press Esc to go back to the bridge view.',
        key: 'Esc',
        done: (b) => !b.man,
      },
      { text: 'That is how to walk aboard. Batteries, soldiers and tanks ashore are taken the same way, off the plot.' },
    ],
  },
];

// --------------------------------------------------------------- the coach --

/**
 * Runs one lesson over a battle: the card, the arrow and the checks.
 *
 * `getBattle()` is the battle in progress (main.js owns it); `net` is the
 * link whose outgoing orders the steps watch; `onFinish(lesson, paid)` is
 * called when the last step is done; `onQuit()` when the captain leaves.
 */
export class TutorialCoach {
  constructor({ getBattle, net, onFinish, onQuit }) {
    this.getBattle = getBattle;
    this.net = net;
    this.onFinish = onFinish;
    this.onQuit = onQuit;
    this.lesson = null;
    this.i = 0;
    this.memo = {};
    this.sent = [];
    this.frame = 0;
    this.el = null;
  }

  get active() { return !!this.lesson; }

  /** Start coaching `lesson` once its battle is up. */
  begin(lesson) {
    this.end();
    this.lesson = lesson;
    this.i = 0;
    this.memo = {};
    this.sent = [];
    this.started = false;
    this.finished = false;
    this.build();
    // Every order the captain sends, so a step can see it was given.
    const net = this.net;
    if (net && !net.__tutSend) {
      net.__tutSend = net.send;
      net.send = (m) => {
        if (this.lesson && m && typeof m === 'object') this.sent.push(m);
        return net.__tutSend(m);
      };
    }
    const tick = () => { this.tick(); this.frame = requestAnimationFrame(tick); };
    this.frame = requestAnimationFrame(tick);
  }

  /** Stop coaching, and take the card and the arrow down. */
  end() {
    cancelAnimationFrame(this.frame);
    this.frame = 0;
    this.lesson = null;
    if (this.net && this.net.__tutSend) {
      this.net.send = this.net.__tutSend;
      delete this.net.__tutSend;
    }
    this.el?.root.remove();
    this.el = null;
  }

  build() {
    const root = document.createElement('div');
    root.className = 'tut-layer';
    root.innerHTML = `
      <div class="tut-ring" hidden></div>
      <div class="tut-arrow" hidden><svg viewBox="0 0 40 40" aria-hidden="true"><path d="M20 38 L6 20 H15 V2 H25 V20 H34 Z"/></svg></div>
      <div class="tut-card" role="dialog" aria-live="polite">
        <div class="tut-head"><b class="tut-title"></b><span class="tut-count"></span></div>
        <p class="tut-text"></p>
        <p class="tut-key" hidden></p>
        <div class="tut-bar">
          <button type="button" class="tut-quit">Exit lesson</button>
          <span class="tut-gap"></span>
          <button type="button" class="tut-skip">Skip step</button>
          <button type="button" class="tut-next">Next</button>
        </div>
      </div>`;
    document.body.appendChild(root);
    const q = (s) => root.querySelector(s);
    this.el = {
      root, ring: q('.tut-ring'), arrow: q('.tut-arrow'), card: q('.tut-card'),
      title: q('.tut-title'), count: q('.tut-count'), text: q('.tut-text'), key: q('.tut-key'),
      quit: q('.tut-quit'), skip: q('.tut-skip'), next: q('.tut-next'),
    };
    // The card's own buttons must not reach the battle under it.
    for (const ev of ['pointerdown', 'mousedown', 'touchstart']) {
      this.el.card.addEventListener(ev, (e) => e.stopPropagation());
    }
    this.el.quit.onclick = () => this.onQuit?.();
    this.el.skip.onclick = () => this.advance();
    this.el.next.onclick = () => {
      if (this.finished) { this.onQuit?.(); return; }
      this.advance();
    };
    this.el.title.textContent = this.lesson.title;
    this.paint();
  }

  step() { return this.lesson?.steps[this.i] || null; }

  advance() {
    if (!this.lesson) return;
    if (this.i < this.lesson.steps.length - 1) {
      this.i++;
      this.memo = {};
      this.sent = [];
      this.started = false;
      this.paint();
      // Started now, not on the next frame: a key pressed the moment the card
      // changes must not land before the step has looked at the battle.
      this.startStep();
      return;
    }
    this.finish();
  }

  /** Run the step's own start, once the battle is up. False if it moved on. */
  startStep() {
    const b = this.getBattle();
    const st = this.step();
    if (!st || !b || b.building || !b.ownSnap) return true;
    this.started = true;
    // A step that cannot be done on a touchscreen is passed over there.
    if (st.skipOnTouch && isTouch()) { this.advance(); return false; }
    try { st.start?.(b, this.memo); } catch { /* the check copes */ }
    return true;
  }

  finish() {
    if (this.finished) return;
    this.finished = true;
    const lesson = this.lesson;
    const done = readDone();
    const first = !done[lesson.id];
    done[lesson.id] = true;
    writeDone(done);
    if (first) awardScraps(LESSON_REWARD);
    this.el.text.textContent = first
      ? `Lesson complete! +${LESSON_REWARD} Steel Scraps.`
      : 'Lesson complete! (Its Steel Scraps were paid the first time you finished it.)';
    this.el.key.hidden = true;
    this.el.skip.hidden = true;
    this.el.next.hidden = false;
    this.el.next.textContent = 'Back to Tutorials';
    this.el.card.classList.add('won');
    this.el.count.textContent = '';
    this.point(null);
    this.onFinish?.(lesson, first);
  }

  paint() {
    const st = this.step();
    if (!st || !this.el) return;
    const b = this.getBattle();
    const n = this.lesson.steps.length;
    this.el.count.textContent = `${this.i + 1} / ${n}`;
    this.el.text.textContent = typeof st.text === 'function' ? (b ? st.text(b) : '') : st.text;
    this.el.key.hidden = !st.key;
    if (st.key) this.el.key.textContent = `Desktop: ${st.key}`;
    const last = this.i === n - 1;
    // A step with nothing to watch for is read, then Next.
    this.el.next.hidden = !!st.done && !last;
    this.el.next.textContent = last ? 'Finish' : 'Next';
    this.el.skip.hidden = !st.done;
    this.el.card.classList.remove('ok');
  }

  tick() {
    const b = this.getBattle();
    if (!this.lesson || !this.el) return;
    // Nothing until the battle is up and drawing.
    if (!b || b.building || !b.ownSnap) { this.el.root.classList.add('waiting'); return; }
    this.el.root.classList.remove('waiting');
    if (this.finished) return;
    const st = this.step();
    if (!st) return;
    if (!this.started && !this.startStep()) return;
    // Text that reads the battle is kept up to date.
    if (typeof st.text === 'function') {
      const t = st.text(b);
      if (this.el.text.textContent !== t) this.el.text.textContent = t;
    }
    const sel = typeof st.target === 'function' ? st.target(b) : st.target;
    this.point(sel ? document.querySelector(sel) : null);
    if (st.done) {
      let ok = false;
      try { ok = !!st.done(b, this.memo, this.sent); } catch { ok = false; }
      if (ok && !this.memo.__okAt) {
        // Said done for a moment before the next step, so the captain sees it.
        this.memo.__okAt = performance.now();
        this.el.card.classList.add('ok');
      }
      if (this.memo.__okAt && performance.now() - this.memo.__okAt > 700) this.advance();
    }
  }

  /** Put the arrow and the ring on an element, or take them away. */
  point(at) {
    // On a phone some of the keys are behind MORE.
    const el = whereIs(at);
    const { ring, arrow } = this.el;
    const r = el && el.offsetParent !== null ? el.getBoundingClientRect() : null;
    if (!r || !(r.width > 0) || !(r.height > 0)) { ring.hidden = true; arrow.hidden = true; return; }
    ring.hidden = false;
    arrow.hidden = false;
    const pad = 4;
    ring.style.transform = `translate(${Math.round(r.left - pad)}px, ${Math.round(r.top - pad)}px)`;
    ring.style.width = `${Math.round(r.width + pad * 2)}px`;
    ring.style.height = `${Math.round(r.height + pad * 2)}px`;
    // The arrow comes at it from the side with the most room: from above for
    // something low on the screen, from below for something high, and from
    // the side for something tall against an edge.
    const W = window.innerWidth;
    const H = window.innerHeight;
    const cx = r.left + r.width / 2;
    const cy = r.top + r.height / 2;
    let x;
    let y;
    let rot;
    const S = 44;
    if (r.height > H * 0.35) {
      // Tall: from whichever side has room.
      if (r.left > W - r.right) { x = r.left - S - 8; rot = -90; } else { x = r.right + 8; rot = 90; }
      y = cy - S / 2;
    } else if (cy > H / 2) {
      x = cx - S / 2; y = r.top - S - 8; rot = 0;
    } else {
      x = cx - S / 2; y = r.bottom + 8; rot = 180;
    }
    x = Math.max(4, Math.min(W - S - 4, x));
    y = Math.max(4, Math.min(H - S - 4, y));
    arrow.style.transform = `translate(${Math.round(x)}px, ${Math.round(y)}px) rotate(${rot}deg)`;
  }
}

/** Which lessons are finished, for the menu's ticks. */
export function lessonsDone() {
  return readDone();
}
