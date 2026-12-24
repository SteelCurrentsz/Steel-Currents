// The Tutorial: one button for each part of the game, and behind each a small
// battle set up to teach it.
//
// A lesson is a list of steps. Each step says what to do, points an arrow at
// the control that does it, and watches the battle -- what the captain's
// battle object says, and what orders go down the wire -- until it is done.
// Every step can be skipped: nobody should be stuck behind a step they cannot
// do. The last step of every lesson pays its reward.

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

// ------------------------------------------------------------- the lessons --
//
// Written to be read by a thirteen-year-old in the middle of a battle: one
// thing to do a step, about a dozen plain words, and no step that only talks.
// A test holds them to it (see "the lessons are short").
//
// `fleet` is a briefing state (see Briefing.loadState). `extra` goes on the
// battle request. `end` is what the card says once the last step is done.
// Each step is:
//   text      what the card says: a string, or { touch, keys } where a finger
//             and a keyboard do it differently
//   target    a CSS selector to point the arrow at, or a function returning one
//   start     called once when the step comes up, with (battle, memo)
//   done      (battle, memo, sent) => true once the step is done; `sent` is
//             the list of orders sent since the step came up

/** Points at a key along the foot, and once its panel is up, at the panel. */
const via = (panel, key) => (b) => (b.hud?.panel === panel ? '#conn-panel' : key);
const sentA = (sent, ...kinds) => sent.some((x) => kinds.includes(x.t));

const DAY = { time: 'day', weather: 'sunny' };

export const LESSONS = [
  {
    id: 'bridge',
    title: 'Start Here',
    blurb: 'Move, steer and look around',
    fleet: { allyFleet: ['fletcher'], enemyFleet: ['fletcher'], ...DAY },
    end: 'You can drive a warship!',
    steps: [
      {
        text: { touch: 'Let\'s get moving! Tap here, then tap FULL.', keys: 'Let\'s get moving! Press W a few times to speed up.' },
        target: via('helm', '#key-helm'),
        done: (b) => (b.localShip?.notch ?? 1) >= 3,
      },
      {
        text: { touch: 'Drag your finger across the sea to look around.', keys: 'Hold the mouse button on the sea and drag to look around.' },
        start: (b, m) => { m.yaw = b.yaw; },
        done: (b, m) => turned(b, m.yaw) > 0.35,
      },
      {
        text: 'Now steer. Tap the map where you want to go, and your ship sails there.',
        target: '#minimap',
        done: (b, m, sent) => sent.some((x) => x.t === 'goto' && x.x != null),
      },
      {
        text: { touch: 'Tap the magnifier to open the big map.', keys: 'Click the magnifier, or press M, to open the big map.' },
        target: '#plot-open',
        done: (b) => !!b.mapBig,
      },
      {
        text: { touch: 'Red is the enemy. Tap outside the map to close it.', keys: 'Red is the enemy. Press M to close the map.' },
        done: (b) => !b.mapBig,
      },
    ],
  },
  {
    id: 'gunnery',
    title: 'Attack!',
    blurb: 'Pick an enemy and blast it',
    fleet: { allyFleet: ['iowa'], enemyFleet: ['baltimore'], ...DAY },
    end: 'Your crew aims and fires. You choose the enemy!',
    steps: [
      {
        text: 'Your crew fires the guns. You choose who they shoot! Tap ATTACK.',
        target: '#attack-key',
        done: (b, m, sent) => !!b.attacking || sentA(sent, 'attack'),
      },
      {
        text: 'Now tap the red enemy ship on the map.',
        target: (b) => (b.attacking ? '#minimap' : '#attack-key'),
        done: (b, m, sent) => sent.some((x) => x.t === 'attack' && x.target),
      },
      {
        text: 'Your guns are on her! Shells take a while to land. Wait for a hit.',
        start: (b, m) => { m.hp = new Map(enemiesOf(b).map((e) => [e.i, e.hp])); },
        done: (b, m) => enemiesOf(b).some((e) => {
          if (!m.hp.has(e.i)) { m.hp.set(e.i, e.hp); return false; }
          return e.hp < m.hp.get(e.i);
        }),
      },
      {
        text: 'Hit! Now tap SHELL and ride your next shot all the way in.',
        target: '#shell-cam',
        done: (b) => !!b.shellCam,
      },
      {
        text: 'Enjoy the ride! Tap SHELL again to come back.',
        target: '#shell-cam',
        done: (b) => !b.shellCam,
      },
    ],
  },
  {
    id: 'damage',
    title: 'Fix Your Ship',
    blurb: 'Stop fires and leaks',
    fleet: { allyFleet: ['kgv'], enemyFleet: ['bismarck'], ...DAY },
    extra: { botSkill: 'veteran' },
    end: 'Repair early, before fires and leaks spread!',
    steps: [
      {
        text: 'An enemy battleship is firing at you! These bars are your health. Wait for a hit.',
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
        text: 'We\'re hit! Tap DAMAGE to see where.',
        target: '#key-dmg',
        done: (b) => b.hud?.panel === 'dmg',
      },
      {
        text: { touch: 'Tap SHIP, then the top button, to start fixing her.', keys: 'Press R to start fixing her, or click SHIP, then the top button.' },
        target: via('ship', '#key-ship'),
        done: (b, m, sent) => sentA(sent, 'repair'),
      },
      {
        text: 'Fire on board? Tap a STAND BY button until it says REPAIR.',
        target: via('ship', '#key-ship'),
        done: (b, m, sent) => sent.some((x) => x.t === 'party' && x.job === 'repair'),
      },
    ],
  },
  {
    id: 'destroyer',
    title: 'Destroyers',
    blurb: 'Hide in smoke and fire a gun yourself',
    fleet: { allyFleet: ['fletcher'], enemyFleet: ['gato'], ...DAY },
    end: 'Small, fast and full of tricks!',
    steps: [
      {
        text: { touch: 'Hide in smoke! Tap SHIP, then Make smoke.', keys: 'Hide in smoke! Press T, or click SHIP, then Make smoke.' },
        target: via('ship', '#key-ship'),
        done: (b, m, sent) => sentA(sent, 'smoke'),
      },
      {
        text: 'Now fire a gun yourself! Tap ARSENAL, then the first gun in the list.',
        target: via('arms', '#key-arms'),
        done: (b) => !!b.gun || !!document.querySelector('.arms-board'),
      },
      {
        text: 'See the circles on your ship? Tap one to jump into that gun!',
        target: () => (document.querySelector('.arms-board') ? '.arms-board' : '#key-arms'),
        done: (b) => !!b.gun,
      },
      {
        text: { touch: 'Drag to aim, then tap FIRE!', keys: 'Move the mouse to aim, then press Space to fire!' },
        target: '#gun-fire',
        done: (b, m, sent) => !b.gun || sentA(sent, 'shoot'),
      },
      {
        text: { touch: 'Nice shot! Tap LEAVE GUN to go back.', keys: 'Nice shot! Press Esc to go back.' },
        target: '#gun-leave',
        done: (b) => !b.gun,
      },
      {
        text: { touch: 'A submarine is hiding below. Scroll down in ARSENAL and tap RELEASE PATTERN!', keys: 'A submarine is hiding below. Press G to drop depth charges on her!' },
        target: via('arms', '#key-arms'),
        done: (b, m, sent) => sentA(sent, 'dc'),
      },
    ],
  },
  {
    id: 'aviation',
    title: 'Fly a Plane',
    blurb: 'Launch from a carrier and take the controls',
    fleet: { allyFleet: ['essex'], enemyFleet: ['fletcher'], ...DAY },
    end: 'You\'re a pilot!',
    steps: [
      {
        text: 'Your carrier is full of planes. Tap AIR, then Launch strike.',
        target: via('air', '#key-air'),
        done: (b, m, sent) => sentA(sent, 'strike', 'autolaunch'),
      },
      {
        text: 'They\'re getting ready. Watch the deck while the first one takes off!',
        done: (b) => (lastSnap(b)?.planes || []).some((p) => p.tm === b.team && (p.y || 0) > 15),
      },
      {
        text: { touch: 'She\'s up! Tap AIR, then Pilot view, to follow her.', keys: 'She\'s up! Press P to follow her.' },
        target: via('air', '#key-air'),
        done: (b) => b.watching?.kind === 'plane' || !!b.flight,
      },
      {
        text: 'Now fly her yourself! Tap CONTROL.',
        target: '#fly-take',
        done: (b) => !!b.flight,
      },
      {
        text: { touch: 'You\'re flying! Drag anywhere to steer.', keys: 'You\'re flying! Move the mouse to steer.' },
        start: (b, m) => { m.yaw = b.flight?.aimYaw; m.pitch = b.flight?.aimPitch; },
        done: (b, m) => {
          const f = b.flight;
          if (!f) return true;
          if (m.yaw == null) { m.yaw = f.aimYaw; m.pitch = f.aimPitch; return false; }
          const dy = Math.abs(Math.atan2(Math.sin(f.aimYaw - m.yaw), Math.cos(f.aimYaw - m.yaw)));
          return dy + Math.abs(f.aimPitch - m.pitch) > 0.5;
        },
      },
      {
        text: { touch: 'Hold a gun button to shoot!', keys: 'Hold Space to shoot!' },
        target: '#fly-guns',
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
        text: 'Tap LEAVE THE COCKPIT when you\'re done. She flies on without you.',
        target: '#fly-leave',
        done: (b) => !b.flight,
      },
    ],
  },
  {
    id: 'submarine',
    title: 'Submarines',
    blurb: 'Dive, hide and come back up',
    fleet: { allyFleet: ['gato'], enemyFleet: ['fletcher'], ...DAY },
    end: 'Shallow to attack, deep to hide!',
    steps: [
      {
        text: 'Let\'s dive! Tap this button once to go just under the water.',
        target: '#key-dive',
        done: (b) => (b.localShip?.depthCmd || 0) > 0.5,
      },
      {
        text: 'You can still see and shoot from here. Tap again to go deep and hide.',
        target: '#key-dive',
        start: (b, m) => { m.d = b.localShip?.depthCmd || 0; },
        done: (b, m) => (b.localShip?.depthCmd || 0) > m.d + 0.5,
      },
      {
        text: 'Deep is safest, but you can\'t shoot. Tap once more to come up.',
        target: '#key-dive',
        done: (b) => (b.localShip?.depthCmd || 0) < 0.5,
      },
    ],
  },
  {
    id: 'fleet',
    title: 'Lead a Fleet',
    blurb: 'Give orders to your other ships',
    fleet: { allyFleet: ['iowa', 'cleveland', 'fletcher'], enemyFleet: ['baltimore'], ...DAY },
    // Well apart: in line ahead the three are one dot on a phone's map, and
    // nobody could tap one of them.
    extra: { layout: { allies: [{ x: 0, z: -6000, h: 0 }, { x: -6500, z: -3500, h: 0 }, { x: 6500, z: -3500, h: 0 }] } },
    end: 'One captain, a whole fleet!',
    steps: [
      {
        text: 'You have three ships! Tap one of your other ships on the map.',
        target: '#minimap',
        done: (b) => b.watching?.kind === 'ship' && b.watching.id !== b.shipId,
      },
      {
        text: 'You\'re in charge of her now. Tap the map to send her somewhere.',
        target: '#minimap',
        done: (b, m, sent) => sent.some((x) => x.t === 'goto' && x.ship != null && x.ship !== b.shipId && x.x != null),
      },
      {
        text: { touch: 'Tap BACK TO MY BRIDGE to return to your own ship.', keys: 'Press H to go back to your own ship.' },
        target: '#watch-back',
        done: (b) => !b.watching,
      },
    ],
  },
  {
    id: 'ashore',
    title: 'Walk Your Ship',
    blurb: 'Explore the deck on foot',
    fleet: { allyFleet: ['iowa'], enemyFleet: ['fletcher'], ...DAY },
    end: 'Explore any ship you like!',
    steps: [
      {
        text: 'You can walk around your ship! Tap HUMAN VIEW, then Bridge.',
        target: via('human', '#key-human'),
        done: (b) => !!b.man,
      },
      {
        text: { touch: 'Use the stick to walk. Drag to look around.', keys: 'Walk with W, A, S and D. Move the mouse to look.' },
        start: (b, m) => { m.x = b.man?.x; m.z = b.man?.z; },
        done: (b, m) => {
          if (!b.man) return true;
          if (m.x == null) { m.x = b.man.x; m.z = b.man.z; return false; }
          return Math.hypot((b.man.x ?? 0) - m.x, (b.man.z ?? 0) - m.z) > 2;
        },
      },
      {
        text: { touch: 'Tap LEAVE HUMAN VIEW to go back.', keys: 'Press Esc to go back.' },
        target: '#human-leave',
        done: (b) => !b.man,
      },
    ],
  },
];

/** What a step says to whoever is holding this device. */
export function wordsOf(step, touch = isTouch()) {
  const t = step.text;
  if (typeof t === 'string') return touch ? t : t.replace(/\bTap\b/g, 'Click').replace(/\btap\b/g, 'click');
  return touch ? t.touch : t.keys;
}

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
    document.body.classList.remove('in-lesson');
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
        <div class="tut-bar">
          <button type="button" class="tut-quit">Exit</button>
          <span class="tut-gap"></span>
          <button type="button" class="tut-skip">Skip</button>
          <button type="button" class="tut-next">Next</button>
        </div>
      </div>`;
    document.body.appendChild(root);
    document.body.classList.add('in-lesson');
    const q = (s) => root.querySelector(s);
    this.el = {
      root, ring: q('.tut-ring'), arrow: q('.tut-arrow'), card: q('.tut-card'),
      title: q('.tut-title'), count: q('.tut-count'), text: q('.tut-text'),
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

  /** Run the step's own start, once the battle is up. */
  startStep() {
    const b = this.getBattle();
    const st = this.step();
    if (!st || !b || b.building || !b.ownSnap) return;
    this.started = true;
    try { st.start?.(b, this.memo); } catch { /* the check copes */ }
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
    this.el.text.textContent = `${lesson.end}${first ? ` +${LESSON_REWARD} Steel Scraps.` : ''}`;
    this.el.skip.hidden = true;
    this.el.quit.hidden = true;
    this.el.next.hidden = false;
    this.el.next.textContent = 'More lessons';
    this.el.card.classList.add('won');
    this.el.count.textContent = '';
    this.point(null);
    this.onFinish?.(lesson, first);
  }

  paint() {
    const st = this.step();
    if (!st || !this.el) return;
    this.el.count.textContent = `${this.i + 1} / ${this.lesson.steps.length}`;
    this.el.text.textContent = wordsOf(st);
    // Every step is something to do; Next is only for the end of the lesson.
    this.el.next.hidden = true;
    this.el.skip.hidden = false;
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
    if (!this.started) this.startStep();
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
