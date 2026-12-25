// The Tutorial: one battle that goes through every button on the battle
// screen, in parts, and any one part of it by itself for practice.
//
// A part is a list of steps. Each step says what a button is, says what to do
// with it, points an arrow at it, and watches the battle -- what the captain's
// battle object says, and what orders go down the wire -- until it is done.
// Nobody is ever stuck: a step that cannot be managed is done for him, so the
// one after it still makes sense. The end of every part pays its reward.

import { awardScraps } from './premium.js';

/** What finishing a part pays, in Steel Scraps, the first time. */
export const LESSON_REWARD = 20;

const DONE_KEY = 'steel-currents:tutorial';

/** The parts finished on this device. */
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

// ------------------------------------------------------ doing it for him --

const el$ = (sel) => (typeof sel === 'string' ? document.querySelector(sel) : sel);
/** On the screen: laid out, and not hidden by anything above it. */
const onScreen = (sel) => { const e = el$(sel); return !!e && e.getClientRects().length > 0; };

/** Press a control the way a finger would, for "Do it for me". */
function press(sel) {
  const e = el$(sel);
  if (!e) return;
  const r = e.getBoundingClientRect();
  const at = { bubbles: true, cancelable: true, pointerId: 1, isPrimary: true, button: 0,
    clientX: r.left + r.width / 2, clientY: r.top + r.height / 2 };
  e.dispatchEvent(new PointerEvent('pointerdown', at));
  e.dispatchEvent(new PointerEvent('pointerup', at));
  e.click();
}

/** One of her consorts by class, alive, off the last picture. */
const consort = (b, cls) => (lastSnap(b)?.ships || []).find((s) => s.tm === b.team && s.a && s.i !== b.shipId && s.c === cls) || null;
const lookingAt = (b, cls) => { const s = consort(b, cls); return !!s && b.watching?.kind === 'ship' && b.watching.id === s.i; };
const goAboard = (b, cls) => { const s = consort(b, cls); if (s && !lookingAt(b, cls)) b.workPlot({ kind: 'ship', id: s.i, name: s.n, team: s.tm }, null); };

/** One of our planes in the air, with a bomb or a torpedo on her if `armed`. */
const loaded = (p) => !p.d && (p.tq > 0 || p.bm > 0 || p.rp > 0);
const aloft = (b, armed) => (lastSnap(b)?.planes || []).find((p) => p.tm === b.team && (p.y || 0) > 15 && (!p.pi || p.pi === b.shipId) && (!armed || loaded(p))) || null;
/** The camera on that plane, ready to be taken. */
const ride = (b, p) => { if (p && !(b.watching?.kind === 'plane' && b.watching.id === p.i)) b.lookAt({ kind: 'plane', id: p.i, name: loaded(p) ? 'your bomber' : 'your plane', team: p.tm }); };

/** Where a ship's mark is on the plot, for the ring to go round. */
function mark(b, id) {
  if (b.hud) b.hud.wantPick = id;   // see hitPlot in hud.js
  const plot = b.hud?.plots?.[b.mapBig ? 1 : 0];
  const m = plot?.marks?.find((k) => k.kind === 'ship' && k.id === id);
  const cv = plot?.cv;
  if (!m || !cv) return '#minimap-wrap';
  const r = cv.getBoundingClientRect();
  const k = r.width / (cv.clientWidth || r.width || 1);
  return { left: r.left + m.x * k - 12, top: r.top + m.y * k - 12, width: 24, height: 24 };
}

/** The named board up, or put away. */
const panel = (b, which) => { if ((b.hud?.panel || null) !== (which || null)) b.hud?.togglePanel(which || b.hud.panel); };
/** A button of the board that is up, by the words on it. */
const boardKey = (words) => [...document.querySelectorAll('#conn-panel .conn-act')].find((x) => x.textContent.toLowerCase().includes(words)) || null;
/** Point at the board's own key, or at the key along the bottom that raises the board. */
const onBoard = (b, which, inner) => (b.hud?.panel === which ? (typeof inner === 'function' ? inner() : inner) || '#conn-panel' : `#key-${which}`);

/** A row of the open board brought into view, once. */
function reveal(sel, m) {
  const e = el$(sel);
  if (e && m && !m.shownRow) { m.shownRow = true; e.scrollIntoView({ block: 'center' }); }
  return e;
}

/** Everything a part may have left up, put away before the next one. */
function tidy(b) {
  try { if (b.flight) b.leaveFlight(); } catch { /* she flies on */ }
  try { if (b.gun) b.manGun(null); } catch { /* as it was */ }
  try { if (b.lamp) b.leaveLamp(true); } catch { /* as it was */ }
  try { if (b.man) b.leaveMan(true); } catch { /* as it was */ }
  if (b.shellCam) b.toggleShellCam();
  if (b.grouping) b.toggleGrouping(false);
  if (b.attacking) b.toggleAttack(false);
  if (b.mapBig) b.toggleMap(false);
  b.eventLog?.setBig?.(false);
  panel(b, null);
  b.cameraHome();
}

// ------------------------------------------------------------- the lessons --
//
// One tutorial, in parts, fought in one battle: a destroyer of the captain's
// own, a carrier and a submarine in company, and two enemy battleships that
// do not shoot back. Every button on the battle screen has its step, and a
// step is done by using the button.
//
// Each step is:
//   text      what the button is, in a sentence or two (a string, or a
//             function of the battle)
//   act       what to do now, a string or a function. `touch` is said instead on a touchscreen.
//   target    what to ring and point at: a selector, an element, a box on the
//             screen, or a function (battle, memo) returning one
//   start     called once when the step comes up, with (battle, memo)
//   done      (battle, memo, sent) => true once the step is done; `sent` is
//             the list of orders sent since the step came up. No `done` means
//             the card has a Next button instead.
//   help      does it for a captain who asks; every step that has to be done
//             before the next one can be has one
//   on        the class of consort he has to be aboard for it. A second tap on
//             her mark takes him home again, so he may not be: he is sent
//             back to her before the step goes on.
//   fly       needs him at the controls of a plane: one who has lost his is
//             given another before the step goes on
//   sea       wants a tap on open water, so marks near it do not take the tap
//   when      (battle) => whether the step has anything to teach here
//   key       the keyboard's way of doing it

/** The battle the whole tutorial is fought in. */
export const DRILL = {
  fleet: { allyFleet: ['fletcher', 'wasp', 'gato'], enemyFleet: ['kongo', 'kongo'], time: 'noon', weather: 'sunny' },
  km: 24,
  extra: {
    arcade: true, drill: true,
    // Far enough apart on the plot for a thumb to tell one from another.
    layout: {
      allies: [{ x: 0, z: -3500, h: 0 }, { x: -6500, z: -5000, h: 0 }, { x: 6500, z: -5000, h: 0 }],
      enemies: [{ x: -2200, z: 4200, h: 1.57 }, { x: 3200, z: 5600, h: 1.57 }],
    },
  },
};

export const PARTS = [
  {
    id: 'bridge',
    title: 'Move your ship',
    blurb: 'Speed, steering, the map and the camera',
    steps: [
      {
        text: 'HELM is your engine. It sets how fast you go, and the button shows your speed.',
        act: 'Tap HELM.',
        target: '#key-helm',
        done: (b) => b.hud?.panel === 'helm',
        help: (b) => panel(b, 'helm'),
      },
      {
        text: 'ASTERN goes backwards, STOP stops, and FLANK is the fastest.',
        act: 'Tap FULL.',
        target: (b) => onBoard(b, 'helm', '#conn-panel .tele-row:nth-child(5)'),
        key: 'W faster, S slower',
        done: (b) => (b.localShip?.notch ?? 1) >= 4,
        help: (b) => b.setNotch(4),
      },
      {
        text: 'You can look all the way round your ship.',
        act: 'Move the mouse to look around. Click the sea first if nothing moves.',
        touch: 'Drag one finger across the sea.',
        start: (b, m) => { panel(b, null); m.yaw = b.yaw; },
        done: (b, m) => turned(b, m.yaw) > 0.35,
      },
      {
        text: 'Zoom in to see your ship up close, or out to see more of the battle.',
        act: 'Turn the mouse wheel.',
        touch: 'Pinch the sea with two fingers.',
        start: (b, m) => { m.d = b.camDistance; },
        done: (b, m) => Math.abs(b.camDistance / m.d - 1) > 0.06,
      },
      {
        text: 'This is your map. You steer with it: your ship turns and sails to the spot you pick.',
        sea: true,
        act: 'Tap open water on the map.',
        target: '#minimap-wrap',
        key: 'Esc frees the mouse. Q cancels the course.',
        done: (b, m, sent) => sent.some((x) => x.t === 'goto' && x.x != null),
        help: (b) => b.setCourse({ x: 1500, z: -500 }, b.shipId),
      },
      {
        text: 'The magnifier opens the same map in a big size. Green is your side and red is the enemy.',
        act: 'Tap the magnifier.',
        target: '#plot-open',
        key: 'M',
        // Home first: the chart shuts itself while the camera is on another
        // ship or plane, and a tap on the map can have sent it to one.
        start: (b) => { if (b.watching) b.cameraHome(); },
        done: (b) => !!b.mapBig,
        help: (b) => b.toggleMap(true),
      },
      {
        text: 'You can zoom the big map and drag it around.',
        act: () => (onScreen('#plot-in') ? 'Tap +.' : 'Tap the magnifier, then +.'),
        target: () => (onScreen('#plot-in') ? '#plot-in' : '#plot-open'),
        done: (b) => (b.hud?.plots?.[1]?.view?.zoom || 1) > 1.05,
        help: (b) => { b.toggleMap(true); press('#plot-in'); },
      },
      {
        text: 'Now put the big map away.',
        act: 'Press M.',
        touch: 'Tap anywhere outside the map.',
        done: (b) => !b.mapBig,
        help: (b) => b.toggleMap(false),
      },
      {
        text: 'FREE CAM lets the camera leave your ship, so you can look at any part of the battle.',
        act: 'Tap FREE CAM.',
        target: '#free-cam',
        done: (b) => !!b.freeCam,
        help: (b) => b.freeCamera(true),
      },
      {
        text: 'This button always brings you home, wherever the camera has gone.',
        act: 'Tap BACK TO MY BRIDGE.',
        target: () => (onScreen('#watch-back') ? '#watch-back' : onScreen('#watch-tuck') ? '#watch-tuck' : '#free-cam'),
        key: 'H',
        done: (b) => !b.freeCam && !b.watching,
        help: (b) => b.cameraHome(),
      },
    ],
  },
  {
    id: 'gunnery',
    title: 'Fight with your guns',
    blurb: 'Targets, choosing guns, firing one yourself',
    steps: [
      {
        text: 'Your crews load, aim and fire by themselves. TARGET shows which enemy they are shooting at and how far away it is.',
        target: '#target-plate',
      },
      {
        text: 'The EVENT LOG lists every hit, yours and theirs.',
        act: 'Tap EVENT LOG to make it big.',
        target: '#ev-title',
        done: () => !!document.getElementById('event-log')?.classList.contains('big'),
        help: () => press('#ev-title'),
      },
      {
        text: 'Sea, Air and Land sort the list by what was hit.',
        act: 'Tap MINIMISE to make it small again.',
        target: '#ev-shrink',
        done: () => !document.getElementById('event-log')?.classList.contains('big'),
        help: () => press('#ev-shrink'),
      },
      {
        text: 'TARGETING lets you choose which gun shoots at which enemy.',
        act: 'Tap TARGETING.',
        target: '#key-targeting',
        done: (b) => b.hud?.panel === 'targeting',
        help: (b) => panel(b, 'targeting'),
      },
      {
        text: 'Each small key is one of your guns, and each box is an enemy ship.',
        act: 'Drag a gun key into an enemy box.',
        target: (b, m) => (b.hud?.panel === 'targeting' ? reveal('#conn-panel .target-guns .target-gun', m) : '#key-targeting'),
        done: (b, m, sent) => sent.some((x) => x.t === 'assign' && x.target),
        help: (b) => {
          panel(b, 'targeting');
          const t = b.hud.targetKeys?.[0]?.t;
          const e = nearestEnemy(b);
          if (t && e) b.net.send({ t: 'assign', ship: b.conned(), k: t.kind, i: t.i, target: e.i });
        },
      },
      {
        text: 'ARSENAL lists every weapon on your ship, with its range and how fast it reloads.',
        act: 'Tap ARSENAL.',
        target: '#key-arms',
        done: (b) => b.hud?.panel === 'arms',
        help: (b) => panel(b, 'arms'),
      },
      {
        text: 'You can take over a gun and fire it yourself.',
        act: 'Tap the first gun in the list.',
        target: (b, m) => onBoard(b, 'arms', () => reveal('#conn-panel .arms-row.clickable', m)),
        done: () => onScreen('#conn-panel .arms-board'),
        help: (b) => { panel(b, 'arms'); if (!onScreen('#conn-panel .arms-board')) { b.hud.armsShown = null; b.hud.showArsenalShip(b.hud.armsRows[0]); } },
      },
      {
        text: 'The rings on the picture show where those guns are.',
        act: 'Tap one of the rings to stand at that gun.',
        target: (b, m) => (onScreen('#conn-panel .arms-board') ? reveal('#conn-panel .arms-board', m) : '#key-arms'),
        done: (b) => !!b.gun,
        help: (b) => {
          panel(b, 'arms');
          const row = b.hud.armsRows?.[0]?.w;
          if (row && !b.gun) b.manGun('main', 0, row);
        },
      },
      {
        text: 'You are the gunner now. Aim a little above a far target, because shells drop.',
        act: 'Move the mouse to aim, then click to fire.',
        touch: 'Drag to aim, then tap FIRE.',
        target: '#gun-fire',
        key: 'Click or Space',
        done: (b, m, sent) => sent.some((x) => x.t === 'shoot'),
        help: (b) => b.pullTrigger(),
      },
      {
        text: 'Your crew takes the gun back when you leave it.',
        act: 'Tap LEAVE GUN.',
        target: '#gun-leave',
        key: 'Esc',
        done: (b) => !b.gun,
        help: (b) => b.manGun(null),
      },
      {
        text: () => (onScreen('#shell-cam') ? 'SHELL makes the camera follow your shells all the way to the enemy.'
          : 'The SHELL button comes up when your guns can fire. Wait a moment for it.'),
        act: 'Tap SHELL.',
        target: () => (onScreen('#shell-cam') ? '#shell-cam' : null),
        done: (b) => !!b.shellCam,
        help: (b) => { if (!b.shellCam) b.toggleShellCam(); },
      },
      {
        text: 'Watch them fly and see where they land.',
        act: 'Tap SHELL again to come back.',
        target: '#shell-cam',
        done: (b) => !b.shellCam,
        help: (b) => { if (b.shellCam) b.toggleShellCam(); },
      },
    ],
  },
  {
    id: 'damage',
    title: 'Repair damage',
    blurb: 'Health bars, fires, flooding and repair teams',
    steps: [
      {
        text: 'These bars are your health. STRUCTURAL is the hull, FLOODING is water inside, and INTERNAL is your guns and engines. You can lose one, but losing two sinks you.',
        target: '#hud-left .ship-plate',
      },
      {
        text: 'DAMAGE shows a model of your ship with every hit on it.',
        act: 'Tap DAMAGE.',
        target: '#key-dmg',
        done: (b) => b.hud?.panel === 'dmg',
        help: (b) => panel(b, 'dmg'),
      },
      {
        text: 'You can turn the model to see every side. When there are hits, tap one to read about it.',
        act: 'Drag the model to turn it.',
        target: (b) => onBoard(b, 'dmg', '#conn-panel .board-canvas'),
        start: (b, m) => {
          m.on = (e) => { if (e.buttons && e.target?.closest?.('#conn-panel .board-canvas')) m.n = (m.n || 0) + 1; };
          document.addEventListener('pointermove', m.on, true);
        },
        end: (b, m) => document.removeEventListener('pointermove', m.on, true),
        done: (b, m) => (m.n || 0) > 4,
      },
      {
        text: 'SHIP is where you order repairs.',
        act: 'Tap SHIP.',
        target: '#key-ship',
        done: (b) => b.hud?.panel === 'ship',
        help: (b) => panel(b, 'ship'),
      },
      {
        text: 'The top button is your emergency repair. Use it as soon as you are on fire or flooding. The first press is SHORE UP, which plugs holes. The next is START PUMPS, which pumps water out. It needs time between presses.',
        act: 'Tap the top button.',
        target: (b) => onBoard(b, 'ship', () => b.hud.acts?.repair),
        key: 'R',
        done: (b, m, sent) => sent.some((x) => x.t === 'repair'),
        help: (b) => b.net.send({ t: 'repair', ship: b.conned() }),
      },
      {
        text: 'Each team can also have its own job, like fires, pumping or repairs. Tapping steps through the jobs.',
        act: 'Tap the job of No. 1 party.',
        target: (b, m) => onBoard(b, 'ship', () => reveal('#conn-panel .party-job', m)),
        done: (b, m, sent) => sent.some((x) => x.t === 'party'),
        help: (b) => { panel(b, 'ship'); press('#conn-panel .party-job'); },
      },
    ],
  },
  {
    id: 'destroyer',
    title: 'Smoke and depth charges',
    blurb: 'Hide your ship and hunt submarines',
    steps: [
      {
        text: 'Destroyers can hide in a cloud of smoke, so the enemy loses sight of them. The button is on the SHIP board.',
        act: 'Tap SHIP, then MAKE SMOKE.',
        target: (b) => onBoard(b, 'ship', () => boardKey('smoke')),
        key: 'T',
        done: (b, m, sent) => sent.some((x) => x.t === 'smoke'),
        help: (b) => b.net.send({ t: 'smoke', ship: b.conned() }),
      },
      {
        text: 'Depth charges are bombs that sink and explode under water. Drop them when you are right above a submarine, and keep moving so they go off behind you.',
        act: 'Tap ARSENAL, then RELEASE PATTERN.',
        target: (b, m) => onBoard(b, 'arms', () => reveal('#conn-panel .arms-dc-fire', m)),
        key: 'G',
        done: (b, m, sent) => sent.some((x) => x.t === 'dc'),
        help: (b) => b.dropCharges(null),
      },
      {
        text: 'The numbers above it set how deep they explode. Go shallow for a submarine that has just dived, and deep for one that has been down a while.',
        act: 'Tap one of the depths.',
        target: (b, m) => onBoard(b, 'arms', () => reveal('#conn-panel .arms-dc-sets', m)),
        done: (b, m, sent) => sent.some((x) => x.t === 'dcset'),
        help: (b) => { panel(b, 'arms'); press('#conn-panel .arms-dc-set'); },
      },
    ],
  },
  {
    id: 'fleet',
    title: 'Command your fleet',
    blurb: 'Other ships, fleets and the Attack button',
    steps: [
      {
        text: 'You can command every ship on your side. This mark is your aircraft carrier.',
        act: 'Tap the ringed ship on the map.',
        target: (b) => mark(b, consort(b, 'wasp')?.i),
        done: (b) => b.watching?.kind === 'ship' && b.watching.id !== b.shipId,
        help: (b) => goAboard(b, 'wasp'),
      },
      {
        text: 'You are on the carrier now, and every button works for the carrier instead of your own ship.',
        on: 'wasp',
        sea: true,
        act: 'Tap open water on the map to send the carrier there.',
        target: '#minimap-wrap',
        done: (b, m, sent) => sent.some((x) => x.t === 'goto' && x.ship != null && x.ship !== b.shipId && x.x != null),
        help: (b) => b.setCourse({ x: -6500, z: -1500 }, b.conned()),
      },
      {
        text: 'Your own ship is waiting for you.',
        act: 'Tap BACK TO MY BRIDGE.',
        target: () => (onScreen('#watch-back') ? '#watch-back' : '#watch-tuck'),
        key: 'H',
        done: (b) => !b.watching,
        help: (b) => b.cameraHome(),
      },
      {
        text: 'FLEETS & SQUADRONS joins ships together, so one order moves them all.',
        act: 'Tap FLEETS & SQUADRONS.',
        target: '#group-key',
        done: (b) => !!b.grouping,
        help: (b) => b.toggleGrouping(true),
      },
      {
        text: (b) => `Pick the ships you want together. ${b.groupPick?.ids?.length || 0} of 2 picked.`,
        act: () => (document.getElementById('group-key')?.getAttribute('aria-pressed') === 'true'
          ? 'Tap the ringed ships on the map.' : 'Tap FLEETS & SQUADRONS again, then the ringed ships.'),
        target: (b) => {
          if (!b.grouping) return '#group-key';
          const got = b.groupPick?.ids || [];
          const next = [b.shipId, consort(b, 'wasp')?.i, consort(b, 'gato')?.i].find((i) => i != null && !got.includes(i));
          return next == null ? '#minimap-wrap' : mark(b, next);
        },
        done: (b) => (b.groupPick?.ids?.length || 0) >= 2,
        help: (b) => {
          if (!b.grouping) b.toggleGrouping(true);
          for (const i of [b.shipId, consort(b, 'wasp')?.i]) {
            if (i != null && !b.groupPick.ids.includes(i)) b.pickForGroup({ kind: 'ship', id: i, team: b.team });
          }
        },
      },
      {
        text: 'FORM makes them a fleet. SPLIT takes them apart again.',
        act: 'Tap FORM.',
        target: () => (onScreen('#group-form') ? '#group-form' : '#group-key'),
        done: (b, m, sent) => sent.some((x) => x.t === 'group' && !x.split),
        help: (b) => { if (b.grouping) b.sendGroup(false); },
      },
      {
        text: 'ATTACK sends everything a ship has at one enemy. Your own ship is picked already, and you can tap more to add them.',
        act: 'Tap ATTACK.',
        target: '#attack-key',
        done: (b) => !!b.attacking,
        help: (b) => b.toggleAttack(true),
      },
      {
        text: 'Now choose who to attack.',
        act: () => (document.getElementById('attack-key')?.getAttribute('aria-pressed') === 'true'
          ? 'Tap the ringed enemy on the map.' : 'Tap ATTACK again, then the ringed enemy.'),
        target: (b) => (b.attacking ? mark(b, nearestEnemy(b)?.i) : '#attack-key'),
        done: (b, m, sent) => sent.some((x) => x.t === 'attack' && x.target),
        help: (b) => {
          if (!b.attacking) b.toggleAttack(true);
          const e = nearestEnemy(b);
          if (e) b.pickForAttack({ kind: 'ship', id: e.i, team: e.tm, name: e.n });
        },
      },
    ],
  },
  {
    id: 'aviation',
    title: 'Launch and fly planes',
    blurb: 'Launch a strike, then fly a plane yourself',
    steps: [
      {
        text: 'Planes come from your aircraft carrier, so go there first.',
        act: 'Tap the ringed ship on the map.',
        target: (b) => mark(b, consort(b, 'wasp')?.i),
        done: (b) => lookingAt(b, 'wasp'),
        help: (b) => goAboard(b, 'wasp'),
      },
      {
        text: 'AIR is the button for the carrier\'s planes.',
        on: 'wasp',
        act: 'Tap AIR.',
        target: '#key-air',
        done: (b) => b.hud?.panel === 'air',
        help: (b) => panel(b, 'air'),
      },
      {
        text: 'LAUNCH STRIKE sends a group of planes to attack the enemy. AUTO LAUNCH keeps sending them for you.',
        on: 'wasp',
        act: 'Tap LAUNCH STRIKE.',
        target: (b) => onBoard(b, 'air', () => boardKey('launch strike')),
        key: '4',
        done: (b, m, sent) => sent.some((x) => x.t === 'strike' || x.t === 'autolaunch'),
        help: (b) => { b.net.send({ t: 'strike', ship: b.conned() }); },
      },
      {
        text: 'The planes take off one after another. This moves on by itself when a bomber is in the air.',
        wait: true,
        start: (b, m) => { m.t0 = performance.now(); },
        done: (b, m) => !!aloft(b, true) || (performance.now() - m.t0 > 60000 && !!aloft(b, false)),
      },
      {
        text: 'PILOT VIEW follows one of your planes. It is on the AIR board.',
        on: 'wasp',
        act: 'Tap PILOT VIEW.',
        target: (b) => onBoard(b, 'air', () => boardKey('pilot view')),
        key: 'P',
        done: (b) => b.watching?.kind === 'plane' || !!b.flight,
        help: (b) => { if (b.watching?.kind !== 'plane') b.togglePilotView(); },
      },
      {
        text: 'CONTROL puts you in the pilot\'s seat.',
        act: 'Tap CONTROL.',
        target: '#fly-take',
        done: (b) => !!b.flight,
        // One with something to drop, so the last button has its turn too.
        start: (b) => { panel(b, null); ride(b, aloft(b, true)); },
        help: (b) => { if (!b.canTake()) ride(b, aloft(b, true) || aloft(b, false)); b.takeFlight(); },
      },
      {
        fly: true,
        text: 'You are flying! The plane goes where you look.',
        act: 'Move the mouse to steer.',
        touch: 'Drag anywhere on the screen to steer.',
        start: (b, m) => { m.yaw = b.flight?.aimYaw; m.pitch = b.flight?.aimPitch; },
        done: (b, m) => {
          const f = b.flight;
          if (!f) return true;
          if (m.yaw == null) { m.yaw = f.aimYaw; m.pitch = f.aimPitch; return false; }
          const dy = Math.abs(Math.atan2(Math.sin(f.aimYaw - m.yaw), Math.cos(f.aimYaw - m.yaw)));
          return dy + Math.abs(f.aimPitch - m.pitch) > 0.4;
        },
      },
      {
        fly: true,
        text: 'This is the throttle. Up is faster and down is slower. If STALL shows, you are too slow, so push it up.',
        act: 'Press S to slow down, then W to speed up.',
        touch: 'Slide the throttle down, then up.',
        target: '#fly-throttle',
        // Down and up again: left low, she would stall and go in.
        done: (b, m) => {
          const t = b.hud?.fly?.throttle ?? 1;
          if (t < 0.75) m.low = true;
          return !!m.low && t > 0.85;
        },
        help: (b) => b.hud?.setThrottle?.(1),
      },
      {
        fly: true,
        text: 'FIRE shoots the guns. The number is how many rounds are left.',
        act: 'Hold Space.',
        touch: 'Hold FIRE for a moment.',
        target: '#fly-guns',
        // Half a second of firing, however fast the frames come.
        done: (b, m) => {
          if (!b.flight) return true;
          const now = performance.now();
          if (b.hud?.fly?.firing || b.input?.down?.('Space')) m.fired = (m.fired || 0) + Math.min(250, now - (m.at || now));
          m.at = now;
          return (m.fired || 0) > 500;
        },
      },
      {
        fly: true,
        text: 'The binoculars zoom in for a long shot. Tap them again to zoom out.',
        act: 'Tap the binoculars.',
        target: '#fly-zoom',
        when: (b) => !!b.flight && onScreen('#fly-zoom'),
        start: (b, m) => { m.z = !!b.hud?.fly?.zoom; },
        done: (b, m) => !b.flight || !!b.hud?.fly?.zoom !== m.z,
        help: () => press('#fly-zoom'),
      },
      {
        fly: true,
        text: 'DIVE BRAKES slow you down in a steep dive, so you can aim better. Tap it again to put them away.',
        act: 'Tap DIVE BRAKES.',
        target: '#fly-brakes',
        key: 'X',
        when: (b) => !!b.flight && onScreen('#fly-brakes'),
        start: (b, m) => { m.br = !!b.flight?.pilot?.brakeCmd; },
        end: (b, m) => { if (b.flight && !!b.flight.pilot?.brakeCmd !== m.br) b.toggleBrakes(); },
        done: (b, m) => !b.flight || !!b.flight.pilot?.brakeCmd !== m.br,
        help: (b) => b.toggleBrakes(),
      },
      {
        fly: true,
        text: 'Some planes have a gunner. TURRETS puts you in his seat, and tapping it again brings you back.',
        act: 'Tap TURRETS.',
        target: '#fly-arms',
        when: (b) => !!b.flight && onScreen('#fly-arms'),
        start: (b, m) => { m.on = () => { m.hit = true; }; m.el = document.getElementById('fly-arms'); m.el?.addEventListener('pointerup', m.on); },
        end: (b, m) => m.el?.removeEventListener('pointerup', m.on),
        done: (b, m) => !b.flight || !!m.hit,
      },
      {
        fly: true,
        text: 'This lets go of the bomb or torpedo. In a real attack, fly low and point at the enemy first.',
        act: 'Press G.',
        touch: 'Tap the drop button.',
        target: '#fly-drop',
        when: (b) => !!b.flight && !!b.flight.armed && onScreen('#fly-drop'),
        start: (b, m) => { if (b.turret) b.manTurret(null); m.on = () => { m.hit = true; }; m.el = document.getElementById('fly-drop'); m.el?.addEventListener('pointerup', m.on); },
        end: (b, m) => m.el?.removeEventListener('pointerup', m.on),
        done: (b, m, sent) => !b.flight || !!m.hit || !b.flight.armed || sent.some((x) => x.t === 'drop'),
      },
      {
        text: 'You can leave at any time, and the plane flies home by itself.',
        act: 'Tap LEAVE THE COCKPIT.',
        target: '#fly-leave',
        done: (b) => !b.flight,
        help: (b) => { if (b.flight) b.leaveFlight(); },
      },
    ],
  },
  {
    id: 'submarine',
    title: 'Dive a submarine',
    blurb: 'Dive, look through the periscope, come back up',
    steps: [
      {
        text: 'This mark is your submarine.',
        act: 'Tap the ringed ship on the map.',
        target: (b) => mark(b, consort(b, 'gato')?.i),
        done: (b) => lookingAt(b, 'gato'),
        help: (b) => goAboard(b, 'gato'),
      },
      {
        text: 'Only submarines have the DIVE button. One tap goes just under the water. She can still see and fire torpedoes from there.',
        on: 'gato',
        act: 'Tap DIVE.',
        target: '#key-dive',
        done: (b, m, sent) => sent.some((x) => x.t === 'input' && x.depth > 0),
        help: () => press('#key-dive'),
      },
      {
        text: 'The submarine is going down. The O2 gauge is its air, which only runs out under water. This moves on by itself at periscope depth.',
        on: 'gato',
        target: '#key-dive',
        wait: true,
        done: (b) => (b.shownShip()?.d || 0) >= 0.6,
      },
      {
        text: 'Another tap goes deep. That is the safest place, but you cannot see or shoot from there.',
        on: 'gato',
        act: 'Tap DIVE again.',
        target: '#key-dive',
        done: (b, m, sent) => sent.some((x) => x.t === 'input' && x.depth != null),
        help: () => press('#key-dive'),
      },
      {
        text: 'Come up before the air runs out. Once you are deep, the next tap goes back to the surface.',
        act: 'Tap BACK TO MY BRIDGE to go back to your own ship.',
        target: () => (onScreen('#watch-back') ? '#watch-back' : '#watch-tuck'),
        key: 'H',
        done: (b) => !b.watching,
        help: (b) => b.cameraHome(),
      },
    ],
  },
  {
    id: 'ashore',
    title: 'Lights and walking around',
    blurb: 'Searchlights, and walking on your own deck',
    steps: [
      {
        text: 'SEARCH LIGHTS help you see at night. The enemy can see them too.',
        act: 'Tap SEARCH LIGHTS.',
        target: '#key-lamps',
        done: (b) => b.hud?.panel === 'lamps' || !!b.lamp,
        help: (b) => panel(b, 'lamps'),
      },
      {
        text: 'Each symbol on the picture is a light.',
        act: 'Tap one to stand behind it.',
        target: (b) => onBoard(b, 'lamps', '#conn-panel .lamp-key'),
        done: (b) => !!b.lamp,
        help: (b) => b.enterLamp(0),
      },
      {
        text: 'Drag to point the light. This button turns it on and off.',
        act: 'Tap LIGHT OFF.',
        target: '#lamp-switch',
        done: (b, m) => { const l = b.lamp && b.ownLamps?.()[b.lamp.k]; if (l && m.was == null) m.was = !!l.on; return !b.lamp || (!!l && m.was != null && !!l.on !== m.was); },
        help: (b) => b.switchLamp(),
      },
      {
        text: 'The light stays the way you left it.',
        act: 'Tap LEAVE SEARCHLIGHT.',
        target: '#lamp-leave',
        done: (b) => !b.lamp,
        help: (b) => b.leaveLamp(),
      },
      {
        text: 'HUMAN VIEW lets you walk around on your ship.',
        act: 'Tap HUMAN VIEW.',
        target: '#key-human',
        done: (b) => b.hud?.panel === 'human' || !!b.man,
        help: (b) => panel(b, 'human'),
      },
      {
        text: 'BRIDGE puts you in the room where the ship is steered. You can also tap a spot on the picture and press DEPLOY.',
        act: 'Tap BRIDGE.',
        target: (b) => onBoard(b, 'human', '#conn-panel .human-bridge'),
        done: (b) => !!b.man,
        help: (b) => b.deployBridge(),
      },
      {
        text: 'You are standing on your own bridge.',
        act: 'Walk with W, A, S and D. Move the mouse to look around.',
        touch: 'Walk with the stick on the left. Drag on the right to look around.',
        target: '#human-stick',
        start: (b, m) => { m.x = b.man?.x; m.z = b.man?.z; },
        done: (b, m) => {
          if (!b.man) return true;
          if (m.x == null) { m.x = b.man.x; m.z = b.man.z; return false; }
          return Math.hypot((b.man.x ?? 0) - m.x, (b.man.z ?? 0) - m.z) > 0.7;
        },
      },
      {
        text: 'You can jump as well.',
        act: 'Press Space.',
        touch: 'Tap JUMP.',
        target: '#human-jump',
        start: (b, m) => {
          m.on = (e) => { if (e.code === 'Space' || e.target?.closest?.('#human-jump')) m.hit = true; };
          document.addEventListener('pointerdown', m.on, true); document.addEventListener('keydown', m.on, true);
        },
        end: (b, m) => { document.removeEventListener('pointerdown', m.on, true); document.removeEventListener('keydown', m.on, true); },
        done: (b, m) => !b.man || !!m.hit,
      },
      {
        text: 'Go back to fighting your ship whenever you like.',
        act: 'Tap LEAVE HUMAN VIEW.',
        target: '#human-leave',
        key: 'Esc',
        done: (b) => !b.man,
        help: (b) => { if (b.man) b.leaveMan(); },
      },
    ],
  },
  {
    id: 'time',
    title: 'Time and BOTS buttons',
    blurb: 'Fast forward, slow motion and Bot Control',
    steps: [
      {
        text: 'SPEED makes the whole battle run faster, up to 5 times. It is good for long trips.',
        act: 'Tap SPEED.',
        target: '#time-warp',
        done: (b) => (b.timeScale || 1) > 1,
        help: (b) => b.net.send({ t: 'warp', s: 2 }),
      },
      {
        text: 'It goes 2, 3, 4, 5 and then back to 1.',
        act: 'Keep tapping SPEED until it says 1 again.',
        target: '#time-warp',
        done: (b) => (b.timeScale || 1) === 1,
        help: (b) => b.net.send({ t: 'warp', s: 1 }),
      },
      {
        text: 'SLOW is slow motion. Use it to aim, or to watch a big hit.',
        act: 'Tap SLOW.',
        target: '#time-slow',
        done: (b) => (b.timeScale || 1) < 1,
        help: (b) => b.net.send({ t: 'warp', s: 0.5 }),
      },
      {
        text: 'It gets slower with each tap, and then goes back to normal.',
        act: 'Keep tapping SLOW until it says 1 again.',
        target: '#time-slow',
        done: (b) => (b.timeScale || 1) === 1,
        help: (b) => b.net.send({ t: 'warp', s: 1 }),
      },
      {
        text: 'BOTS decides if the computer moves the other ships. ON means they fight by themselves. SHIPS OFF means they only sail where you send them. ALL OFF means nothing happens without your order.',
        act: 'It is on ALL OFF for this tutorial. Tap BOTS to turn it ON.',
        target: '#ai-ctl',
        when: (b) => b.aiShown && b.aiMode !== 'on',
        done: (b) => b.aiMode === 'on',
        help: (b) => b.net.send({ t: 'aiCtl', mode: 'on', on: true }),
      },
      {
        text: 'BACK TO PORT leaves the battle when you have had enough. It asks you to tap twice, so a slip of the thumb will not end your game.',
        target: () => (onScreen('#btn-port') ? '#btn-port' : null),
      },
    ],
  },
];

/** The whole of it, every part one after another. */
export const FULL = {
  id: 'full',
  title: 'Learn every button',
  blurb: 'One battle that shows you every button and lets you try each one',
  parts: PARTS,
};

/** One part of it by itself, for practice. */
export const onePart = (part) => ({ id: part.id, title: part.title, blurb: part.blurb, parts: [part] });

// --------------------------------------------------------------- the coach --

/** The step a part ends on, said by the coach himself. */
const DONE_WAIT = 900;

/**
 * Runs a lesson -- the whole tutorial or one part of it -- over a battle: the
 * card, the arrow and the checks.
 *
 * `getBattle()` is the battle in progress (main.js owns it); `net` is the
 * link whose outgoing orders the steps watch; `onFinish(part, paid)` is
 * called at the end of each part; `onQuit()` when the captain leaves.
 */
export class TutorialCoach {
  constructor({ getBattle, net, onFinish, onQuit }) {
    this.getBattle = getBattle;
    this.net = net;
    this.onFinish = onFinish;
    this.onQuit = onQuit;
    this.lesson = null;
    this.p = 0;
    this.i = 0;
    this.memo = {};
    this.sent = [];
    this.frame = 0;
    this.el = null;
  }

  get active() { return !!this.lesson; }

  /** Start coaching `lesson` once its battle is up, from part `at`. */
  begin(lesson, at = 0) {
    this.end();
    this.lesson = lesson;
    this.p = Math.max(0, Math.min(lesson.parts.length - 1, at));
    this.i = 0;
    this.memo = {};
    this.sent = [];
    this.started = false;
    this.ready = false;
    this.finished = false;
    // 'step', or 'part' between two parts, or 'won' at the very end.
    this.at = 'step';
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
    if (this.lesson) this.endStep();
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
        <div class="tut-line" aria-hidden="true"><i></i></div>
        <p class="tut-text"></p>
        <p class="tut-act" hidden></p>
        <p class="tut-key" hidden></p>
        <div class="tut-bar">
          <button type="button" class="tut-quit">Exit</button>
          <span class="tut-gap"></span>
          <button type="button" class="tut-skip">Do it for me</button>
          <button type="button" class="tut-next">Next</button>
        </div>
      </div>`;
    document.body.appendChild(root);
    const q = (s) => root.querySelector(s);
    this.el = {
      root, ring: q('.tut-ring'), arrow: q('.tut-arrow'), card: q('.tut-card'),
      title: q('.tut-title'), count: q('.tut-count'), line: q('.tut-line i'),
      text: q('.tut-text'), act: q('.tut-act'), key: q('.tut-key'),
      quit: q('.tut-quit'), skip: q('.tut-skip'), next: q('.tut-next'),
    };
    // The card's own buttons must not reach the battle under it.
    for (const ev of ['pointerdown', 'mousedown', 'touchstart']) {
      this.el.card.addEventListener(ev, (e) => e.stopPropagation());
    }
    this.el.quit.onclick = () => this.onQuit?.();
    this.el.skip.onclick = () => this.assist();
    this.el.next.onclick = () => this.next();
    this.paint();
  }

  part() { return this.lesson?.parts[this.p] || null; }

  step() { return (this.at === 'step' && this.part()?.steps[this.i]) || null; }

  /** The Next button: on from a card there is nothing to do on. */
  next() {
    if (this.at === 'won') { this.onQuit?.(); return; }
    if (this.at === 'part') {
      this.p++;
      this.i = 0;
      this.at = 'step';
      this.fresh();
      return;
    }
    this.advance();
  }

  /** "Do it for me": the step done for him, and on to the next. */
  assist() {
    const b = this.getBattle();
    const st = this.step();
    if (!b || !st || this.memo.__okAt) return;
    if (this.strayed(b, st)) goAboard(b, st.on);
    try { st.help?.(b, this.memo); } catch { /* on to the next all the same */ }
    this.good();
  }

  /** Said done for a moment before the next step, so the captain sees it. */
  good() {
    if (this.memo.__okAt) return;
    this.memo.__okAt = performance.now();
    this.el.card.classList.add('ok');
  }

  /** A new step up: nothing carried over from the last. */
  fresh() {
    this.memo = {};
    this.sent = [];
    this.started = false;
    this.spot = null;
    this.paint();
    // Started now, not on the next frame: a key pressed the moment the card
    // changes must not land before the step has looked at the battle.
    this.startStep();
  }

  endStep() {
    const st = this.step();
    const b = this.getBattle();
    if (st?.end && this.started && b) { try { st.end(b, this.memo); } catch { /* gone with the battle */ } }
  }

  advance() {
    if (!this.lesson || this.at !== 'step') return;
    this.endStep();
    if (this.i < this.part().steps.length - 1) {
      this.i++;
      this.fresh();
      return;
    }
    this.finishPart();
  }

  /** Run the step's own start, once the battle is up. False if it moved on. */
  startStep() {
    const b = this.getBattle();
    const st = this.step();
    if (!st || !b || b.building || !b.ownSnap) return true;
    if (st.fly && !b.flight) return true;   // not until he has a plane: see another()
    this.started = true;
    // Nothing here to teach it on: a fighter has no gunner's seat.
    let has = true;
    try { has = !st.when || !!st.when(b); } catch { has = false; }
    if (!has) { this.advance(); return false; }
    try { st.start?.(b, this.memo); } catch { /* the check copes */ }
    return true;
  }

  finishPart() {
    const part = this.part();
    const b = this.getBattle();
    if (b) tidy(b);
    const done = readDone();
    const first = !done[part.id];
    done[part.id] = true;
    writeDone(done);
    if (first) awardScraps(LESSON_REWARD);
    const last = this.p >= this.lesson.parts.length - 1;
    this.finished = last;
    this.at = last ? 'won' : 'part';
    this.paint(first);
    this.onFinish?.(part, first);
  }

  paint(first = false) {
    if (!this.el || !this.lesson) return;
    const { title, count, line, text, act, key, skip, next, card } = this.el;
    const parts = this.lesson.parts;
    const part = this.part();
    const b = this.getBattle();
    title.textContent = parts.length > 1 ? `Part ${this.p + 1} of ${parts.length}: ${part.title}` : part.title;
    card.classList.remove('ok');
    card.classList.toggle('won', this.at !== 'step');
    const all = parts.reduce((n, q) => n + q.steps.length, 0);
    const before = parts.slice(0, this.p).reduce((n, q) => n + q.steps.length, 0);
    line.style.width = `${Math.round(((before + (this.at === 'step' ? this.i : part.steps.length)) / all) * 100)}%`;
    if (this.at !== 'step') {
      const paid = first ? ` +${LESSON_REWARD} Steel Scraps.` : '';
      const won = this.at === 'won';
      count.textContent = '';
      text.textContent = won
        ? (parts.length > 1 ? `You know every button now, Captain!${paid}` : `Well done, Captain!${paid}`)
        : `Part ${this.p + 1} done!${paid}`;
      act.hidden = won;
      if (!won) act.textContent = `Next: ${parts[this.p + 1].title}`;
      key.hidden = true;
      skip.hidden = true;
      next.hidden = false;
      next.textContent = won ? 'Back to Tutorials' : 'Next part';
      this.point(null);
      return;
    }
    const st = this.step();
    count.textContent = `${this.i + 1} / ${part.steps.length}`;
    text.textContent = typeof st.text === 'function' ? (b ? st.text(b) : '') : st.text;
    const say = this.say(st);
    act.hidden = !say;
    if (say) act.textContent = say;
    key.hidden = !st.key || isTouch();
    if (st.key) key.textContent = `Keyboard: ${st.key}`;
    // A step with nothing to do is read, then Next.
    next.hidden = !!st.done;
    next.textContent = 'Next';
    skip.hidden = !st.done;
    skip.textContent = st.help ? 'Do it for me' : 'Skip';
  }

  /** Off the ship this step is about: home again, or on some other mark. */
  strayed(b, st) {
    return !!(st?.on && b && !b.flight && b.watching?.kind !== 'plane' && consort(b, st.on) && !lookingAt(b, st.on));
  }

  /** What to do now, in the words for this device. */
  say(st) {
    if (this.strayed(this.getBattle(), st)) return 'Tap the ringed ship on the map to go back to it first.';
    const say = isTouch() && st.touch ? st.touch : st.act;
    return typeof say === 'function' ? say(this.getBattle()) : say;
  }

  tick() {
    const b = this.getBattle();
    if (!this.lesson || !this.el) return;
    // Nothing until the battle is up and drawing.
    if (!b || b.building || !b.ownSnap) { this.el.root.classList.add('waiting'); return; }
    if (!this.ready) {
      // The enemy holds her fire while he learns. The last part turns the AI
      // Control key back on, which is how it is taught.
      this.ready = true;
      b.net.send({ t: 'aiCtl', mode: 'all', on: false });
      this.sent = [];
    }
    this.el.root.classList.remove('waiting');
    // Picking for a fleet or an attack takes every tap on the map, so a slip
    // onto one of those keys would leave the other parts' map steps stuck.
    if (this.lesson.parts[this.p]?.id !== 'fleet') {
      if (b.grouping) b.toggleGrouping(false);
      if (b.attacking) b.toggleAttack(false);
    }
    if (this.at !== 'step') { if (b.hud) b.hud.wantPick = null; this.settle(null); return; }
    if (this.step()?.fly && !b.flight) { this.another(b); return; }
    if (this.lost) { this.lost = null; this.endStep(); this.fresh(); }
    if (!this.started && !this.startStep()) return;
    const st = this.step();
    if (!st) return;
    // Text that reads the battle is kept up to date.
    if (typeof st.text === 'function') {
      const t = st.text(b);
      if (this.el.text.textContent !== t) this.el.text.textContent = t;
    }
    const away = this.strayed(b, st);
    if (typeof st.act === 'function' || st.on) {
      const t = this.say(st) || '';
      this.el.act.hidden = !t;
      if (this.el.act.textContent !== t) this.el.act.textContent = t;
    }
    let to = null;
    if (b.hud) b.hud.wantPick = st.sea && !away ? 'sea' : null;
    try { to = away ? mark(b, consort(b, st.on).i) : typeof st.target === 'function' ? st.target(b, this.memo) : st.target; } catch { to = null; }
    this.point(typeof to === 'string' ? document.querySelector(to) : to);
    if (st.done) {
      let ok = false;
      if (away) this.sent = [];   // an order to another ship is not this one
      else try { ok = !!st.done(b, this.memo, this.sent); } catch { ok = false; }
      if (ok) this.good();
      if (this.memo.__okAt && performance.now() - this.memo.__okAt > DONE_WAIT) this.advance();
    }
  }

  /** His plane went in, or he climbed out of it early: another one, and on. */
  another(b) {
    const now = performance.now();
    if (!this.lost) {
      this.lost = { t: now, sent: now };
      this.el.text.textContent = 'You are out of your plane. No problem, another one is on its way to you.';
      this.el.act.hidden = true;
      this.el.key.hidden = true;
      this.point(null);
    }
    if (this.memo.__okAt) { if (now - this.memo.__okAt > DONE_WAIT) { this.lost = null; this.advance(); } return; }
    if (now - this.lost.t < 1800) return;
    const p = aloft(b, true) || aloft(b, false);
    if (p) { ride(b, p); b.takeFlight(); return; }
    const from = consort(b, 'wasp');
    if (from && now - this.lost.sent > 5000) { this.lost.sent = now + 15000; b.net.send({ t: 'strike', ship: from.i }); }
  }

  /**
   * Put the arrow and the ring on something, or take them away. `at` is an
   * element, or a box on the screen `{ left, top, width, height }`.
   */
  point(at) {
    const { ring, arrow } = this.el;
    let r = null;
    if (at && typeof at.getBoundingClientRect === 'function') r = at.getClientRects().length ? at.getBoundingClientRect() : null;
    else if (at) r = at;
    if (!r || !(r.width > 0) || !(r.height > 0)) { ring.hidden = true; arrow.hidden = true; this.settle(null); return; }
    const W = window.innerWidth;
    const H = window.innerHeight;
    // As much of it as is on the screen.
    const left = Math.max(0, r.left); const top = Math.max(0, r.top);
    const right = Math.min(W, r.left + r.width); const bottom = Math.min(H, r.top + r.height);
    const box = { left, top, right, bottom, width: Math.max(8, right - left), height: Math.max(8, bottom - top) };
    ring.hidden = false;
    arrow.hidden = false;
    const pad = 4;
    ring.style.transform = `translate(${Math.round(box.left - pad)}px, ${Math.round(box.top - pad)}px)`;
    ring.style.width = `${Math.round(box.width + pad * 2)}px`;
    ring.style.height = `${Math.round(box.height + pad * 2)}px`;
    // The arrow comes at it from the side with the most room: from above for
    // something low on the screen, from below for something high, and from
    // the side for something tall against an edge.
    const cx = box.left + box.width / 2;
    const cy = box.top + box.height / 2;
    let x;
    let y;
    let rot;
    const S = 44;
    if (box.height > H * 0.35) {
      // Tall: from whichever side has room.
      if (box.left > W - box.right) { x = box.left - S - 8; rot = -90; } else { x = box.right + 8; rot = 90; }
      y = cy - S / 2;
    } else if (cy > H / 2) {
      x = cx - S / 2; y = box.top - S - 8; rot = 0;
    } else {
      x = cx - S / 2; y = box.bottom + 8; rot = 180;
    }
    x = Math.max(4, Math.min(W - S - 4, x));
    y = Math.max(4, Math.min(H - S - 4, y));
    arrow.style.transform = `translate(${Math.round(x)}px, ${Math.round(y)}px) rotate(${rot}deg)`;
    this.settle(box, { left: x, top: y, right: x + S, bottom: y + S });
  }

  /**
   * Where the card goes: out of the way of what it is talking about, and of
   * the board that is up. It stays put unless it is in the way.
   */
  settle(box, arrow = null) {
    const { card } = this.el;
    const W = window.innerWidth;
    const H = window.innerHeight;
    const now = performance.now();
    if (this.spot && this.spot.W === W && this.spot.H === H && now - this.spot.at < 400) return;
    const over = (a, c) => Math.max(0, Math.min(a.right, c.right) - Math.max(a.left, c.left))
      * Math.max(0, Math.min(a.bottom, c.bottom) - Math.max(a.top, c.top));
    const rect = (sel) => { const e = document.querySelector(sel); return e && e.getClientRects().length ? e.getBoundingClientRect() : null; };
    const avoid = [[box, 60], [arrow, 25], [rect('#conn-panel'), 6], [rect('#minimap-wrap'), 5], [rect('.plot-table-box'), 3],
      [rect('#conn-keys'), 4], [rect('#watch-banner'), 4], [rect('#group-row'), 4], [rect('#event-log'), 1], [rect('#human-stick'), 6],
      [rect('#fly-throttle'), 5], [rect('#fly-guns'), 5], [rect('#hud-left .ship-plate'), 1]].filter(([q]) => q);
    // Clear of a phone's notch, which the layer's own padding measures.
    const notch = getComputedStyle(this.el.root);
    const L = Math.max(12, parseFloat(notch.paddingLeft) || 0);
    const R = Math.max(12, parseFloat(notch.paddingRight) || 0);
    const T = Math.max(8, parseFloat(notch.paddingTop) || 0) + (H > 520 ? 44 : 6);
    const wide = Math.min(430, W - 24);
    const slim = Math.min(270, W - 24);
    const tries = [];
    for (const w of wide > slim + 40 ? [wide, slim] : [wide]) {
      card.style.width = `${w}px`;
      const h = card.offsetHeight;
      for (const x of [(W - w) / 2, L, W - w - R]) {
        for (const y of [T, (H - h) / 2, H - h - 10]) {
          const at = { left: x, top: Math.max(6, y), right: x + w, bottom: Math.max(6, y) + h };
          let cost = avoid.reduce((n, [q, k]) => n + over(at, q) * k, 0);
          // Of two that are as clear, the upper and the wider one, and the one it is in.
          cost += (y - T) * 2 + (w === slim ? 900 : 0) + Math.abs(x - (W - w) / 2);
          if (at.bottom > H + 1) cost += (at.bottom - H) * w * 40;
          if (this.spot && this.spot.key === `${w}:${x}:${Math.round(y / 24)}`) cost -= 2500;
          tries.push({ cost, x, y: at.top, w, key: `${w}:${x}:${Math.round(y / 24)}` });
        }
      }
    }
    const best = tries.reduce((a, c) => (c.cost < a.cost ? c : a));
    card.style.width = `${best.w}px`;
    card.style.left = `${Math.round(best.x)}px`;
    card.style.top = `${Math.round(best.y)}px`;
    this.spot = { ...best, W, H, at: now };
  }
}

/** Which parts are finished, for the menu's ticks. */
export function lessonsDone() {
  return readDone();
}
