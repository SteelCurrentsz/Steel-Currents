// The Tutorial: one battle that goes through the whole game a button at a time.
//
// It is a list of parts, and a part is a list of steps. Each step names a
// button, says in a line what it is for and in another what to do, points an
// arrow at it, and watches the battle -- what the captain's battle object says,
// and what orders go down the wire -- until he has done it. Nothing moves on
// before that. The battle is a drill (see drillMend in shared/sim.js): the
// enemy does not shoot and nobody can be sunk, so there is all the time in the
// world to find a button.
//
// Where he has got to is kept a part at a time, so the tutorial can be left
// and taken up again. The end of it pays the reward, once.

import { whereIs } from './phonehud.js';
import { awardScraps } from './premium.js';

/** What finishing the tutorial pays, in Steel Scraps. */
export const TUTORIAL_REWARD = 50;

/** How long a step is tried before there is a way past it, in milliseconds. */
const STUCK = 60000;

const DONE_KEY = 'steel-currents:tutorial-all';

/** How far this device has got: `{ part, done }`. */
export function tutorialState() {
  try {
    const raw = JSON.parse(localStorage.getItem(DONE_KEY) || 'null');
    const part = Math.floor(Number(raw?.part) || 0);
    return { part: part > 0 && part < TUTORIAL.parts.length ? part : 0, done: !!raw?.done };
  } catch { return { part: 0, done: false }; }
}

function keep(part, done) {
  try { localStorage.setItem(DONE_KEY, JSON.stringify({ part, done })); } catch { /* not kept */ }
}

// ------------------------------------------------------------ what to read --

const lastSnap = (b) => b.snapshots?.[b.snapshots.length - 1] || null;
const enemiesOf = (b) => (lastSnap(b)?.ships || []).filter((s) => s.tm !== b.team && s.a);
/** How far round the view has been turned since `from`, in radians. */
const turned = (b, from) => Math.abs(Math.atan2(Math.sin(b.yaw - from), Math.cos(b.yaw - from)));
const isTouch = () => typeof window !== 'undefined' && window.matchMedia?.('(pointer: coarse)').matches;
const $ = (sel) => (typeof document === 'undefined' ? null : document.querySelector(sel));
const sentA = (sent, ...kinds) => sent.some((x) => kinds.includes(x.t));
/** One of our ships, by her class. */
const mine = (b, cls) => (lastSnap(b)?.ships || []).find((s) => s.tm === b.team && s.c === cls);
const shownIs = (b, cls) => b.shownShip?.()?.c === cls;
const showing = (sel) => { const e = $(sel); return !!e && !e.hidden && e.offsetParent !== null; };

// ------------------------------------------------------------ what to point at --

/**
 * What to press next behind a key along the foot: the key itself while its
 * panel is down, and once it is up the thing in the panel -- a selector, or a
 * row of it by the words on it.
 */
const via = (panel, key, inner) => (b) => {
  if (b.hud?.panel !== panel) return key;
  if (!inner) return '#conn-panel';
  if (typeof inner === 'string') return $(`#conn-panel-body ${inner}`) || '#conn-panel';
  return [...document.querySelectorAll('#conn-panel-body button')].find((e) => inner.test(e.textContent)) || '#conn-panel';
};
/** A ship's mark on the map in the corner. */
const markOf = (find) => (b) => {
  const s = find(b);
  const plot = b.hud?.plots?.[0];
  const m = s && plot?.marks?.find((q) => q.kind === 'ship' && q.id === s.i);
  if (!m) return '#minimap';
  const r = plot.cv.getBoundingClientRect();
  return { left: r.left + m.x - 14, top: r.top + m.y - 14, width: 28, height: 28 };
};
/** The list of her guns, and then the dot on the picture of her that is one. */
const gunIn = (words) => (b) => {
  if (b.hud?.panel !== 'arms') return '#key-arms';
  const row = [...document.querySelectorAll('#conn-panel .arms-row')].find((e) => words.test(e.textContent));
  if (!row) return '#conn-panel';
  if (b.hud.armsShown?.row !== row) return row;
  const board = $('#conn-panel .arms-board');
  const pin = b.armsBoard?.pinAt?.(0);
  const list = $('#conn-panel-body')?.getBoundingClientRect();
  // The dot itself, once the picture has been brought right into the list.
  return pin && list && pin.y > list.top + 8 && pin.y < list.bottom - 8
    ? { left: pin.x - 13, top: pin.y - 13, width: 26, height: 26 } : board || row;
};

/** A step done by a press on `sel` (or `code` on a keyboard) and nothing else to show for it. */
const pressing = (sel, code) => ({
  start: (b, m) => {
    m.off = new AbortController();
    window.addEventListener('pointerdown', (e) => { if (e.target.closest?.(sel)) m.hit = true; }, { capture: true, signal: m.off.signal });
    window.addEventListener('keydown', (e) => { if (e.code === code) m.hit = true; }, { capture: true, signal: m.off.signal });
  },
  done: (b, m) => !!m.hit,
});

// -------------------------------------------------------------- the tutorial --
//
// Written to be read by a thirteen-year-old in the middle of a battle: one
// button a step, plain words, and nothing that only talks. A test holds it to
// that (see "the tutorial takes one button at a time").
//
// `fleet` is a briefing state (see Briefing.loadState), and `extra` goes on the
// battle request. Each step is:
//   name      the button, as it is written on the screen
//   why       what it is for
//   text      what to do now: a string, or { touch, keys } where a finger and
//             a keyboard do it differently
//   target    what to point the arrow at: a selector, an element, a box on the
//             screen, or a function giving one of them
//   start     called once when the step comes up, with (battle, memo)
//   done      (battle, memo, sent) => true once he has done it; `sent` is the
//             list of orders sent since the step came up
//   only      (battle) => false when this device or this ship has no such button
//   needs     (battle) => false when he has got out of where the step is done;
//             the tutorial then goes back to the step with the id `redo`

const atGun = { needs: (b) => !!b.gun, redo: 'gun' };
const atTube = { needs: (b) => !!b.gun, redo: 'tubes' };
const atLamp = { needs: (b) => !!b.lamp, redo: 'lamp' };
const onFoot = { needs: (b) => !!b.man, redo: 'foot' };
const onDeck = { needs: (b) => !!b.man, redo: 'deck' };
const inCarrier = { needs: (b) => shownIs(b, 'essex'), redo: 'carrier' };
const inCockpit = { needs: (b) => !!b.flight, redo: 'aloft' };
const inSub = { needs: (b) => shownIs(b, 'gato') || !!b.man, redo: 'sub' };
const atScope = { needs: (b) => !!b.periscope?.at, redo: 'scope' };
const inBurke = { needs: (b) => shownIs(b, 'burke') || b.watching?.kind === 'missile', redo: 'burke' };
const bigMap = { needs: (b) => !!b.mapBig, redo: 'bigmap' };
const aloft = (b) => (lastSnap(b)?.planes || []).some((p) => p.tm === b.team && (p.y || 0) > 15);
const logOpen = () => !!$('#event-log.big');

/** Back to his own bridge, from wherever a part has left him. */
const home = (why) => ({
  name: 'Back to my bridge',
  why,
  text: { touch: 'Tap BACK TO MY BRIDGE to return to your own ship.', keys: 'Press H to return to your own ship.' },
  // Folded away, the bar has to be opened first.
  target: () => ($('#watch-banner.tucked') ? '#watch-tuck' : '#watch-back'),
  only: (b) => !!b.watching,
  done: (b) => !b.watching,
});

export const TUTORIAL = {
  fleet: { allyFleet: ['fletcher', 'essex', 'gato', 'burke'], enemyFleet: ['baltimore'], time: 'day', weather: 'sunny' },
  // Well apart: close together they are one dot on a phone's map, and nobody
  // could tap one of them. The enemy is inside the range of his guns.
  extra: {
    drill: true,
    // Dive bombers alone: they have guns, brakes and a bomb, so one flight
    // shows every key in the cockpit.
    airGroup: { fighters: 0, dive: 100, torpedo: 0 },
    layout: {
      allies: [{ x: 0, z: -5000, h: 0 }, { x: -8000, z: -6000, h: 0 }, { x: 8000, z: -6000, h: 0 }, { x: 0, z: -13000, h: 0 }],
      enemies: [{ x: 0, z: 3500, h: Math.PI / 2 }],
    },
  },
  end: 'You know every button, Captain! Now go and win a real battle.',
  parts: [
    {
      title: 'Drive',
      steps: [
        {
          name: 'Helm',
          why: 'HELM sets how fast your ship goes.',
          text: { touch: 'Tap this button, then tap FULL.', keys: 'Click HELM, then FULL. Or press W a few times.' },
          target: via('helm', '#key-helm', /^FULL/),
          done: (b) => (b.localShip?.notch ?? 1) >= 4,
        },
        {
          name: 'Look around',
          why: 'You can see all around your ship.',
          text: { touch: 'Drag one finger across the sea.', keys: 'Hold the mouse button on the sea and drag.' },
          start: (b, m) => { m.yaw = b.yaw; },
          done: (b, m) => turned(b, m.yaw) > 0.35,
        },
        {
          name: 'Zoom',
          why: 'Get close to your ship, or see more of the sea.',
          text: { touch: 'Pinch the sea with two fingers.', keys: 'Roll the mouse wheel.' },
          start: (b, m) => { m.d = b.camDistance; },
          done: (b, m) => Math.abs(Math.log(b.camDistance / m.d)) > 0.12,
        },
        {
          name: 'Map',
          why: 'The map steers your ship. She sails to the place you pick.',
          text: 'Tap an empty spot on the map.',
          target: '#minimap',
          done: (b, m, sent) => sent.some((x) => x.t === 'goto' && x.x != null),
        },
        {
          id: 'bigmap',
          name: 'Magnifier',
          why: 'This opens a much bigger map.',
          text: { touch: 'Tap the magnifier.', keys: 'Click the magnifier, or press M.' },
          target: '#plot-open',
          done: (b) => !!b.mapBig,
        },
        {
          ...bigMap,
          name: 'Map: +',
          why: 'Plus zooms the map in. Green is your team and red is the enemy.',
          text: 'Tap +.',
          target: '#plot-in',
          ...pressing('#plot-in'),
        },
        {
          ...bigMap,
          name: 'Map: −',
          why: 'Minus zooms the map back out.',
          text: 'Tap −.',
          target: '#plot-out',
          ...pressing('#plot-out'),
        },
        {
          ...bigMap,
          name: 'Map: square',
          why: 'The square shows the whole battle at once.',
          text: 'Tap the square.',
          target: '#plot-fit',
          ...pressing('#plot-fit'),
        },
        {
          name: 'Close the map',
          why: 'Your ship keeps sailing while you read the map.',
          text: { touch: 'Tap outside the map to close it.', keys: 'Press M to close it.' },
          done: (b) => !b.mapBig,
        },
      ],
    },
    {
      title: 'Camera and time',
      steps: [
        {
          name: 'More',
          why: 'Extra buttons are hidden in here.',
          text: 'Tap MORE.',
          target: '#key-more',
          only: () => showing('#key-more'),
          done: () => showing('#more-tray'),
        },
        {
          id: 'freecam',
          name: 'Free cam',
          why: 'FREE CAM lets the camera leave your ship and go anywhere.',
          text: 'Tap FREE CAM.',
          target: '#free-cam',
          done: (b) => !!b.freeCam,
        },
        {
          name: 'Free cam',
          why: 'Now the camera flies on its own.',
          text: { touch: 'Slide two fingers together across the sea.', keys: 'Hold Shift and drag the mouse.' },
          start: (b, m) => { m.r = b.roam ? { ...b.roam } : null; },
          done: (b, m) => {
            if (!b.roam) return false;
            if (!m.r) { m.r = { ...b.roam }; return false; }
            return Math.hypot(b.roam.x - m.r.x, b.roam.z - m.r.z) > 25;
          },
          needs: (b) => !!b.freeCam,
          redo: 'freecam',
        },
        {
          name: 'Free cam',
          why: 'The same button brings the camera back to your ship.',
          text: 'Tap FREE CAM again.',
          target: '#free-cam',
          done: (b) => !b.freeCam,
        },
        {
          name: 'Speed',
          why: 'SPEED makes the whole battle run faster. Great for long trips!',
          text: 'Tap SPEED.',
          target: '#time-warp',
          done: (b) => (b.timeScale || 1) > 1,
        },
        {
          name: 'Speed',
          why: 'Each tap is faster: 2, 3, 4, then 5 times.',
          text: 'Keep tapping SPEED until it is back to 1×.',
          target: '#time-warp',
          done: (b) => (b.timeScale || 1) === 1,
        },
        {
          name: 'Slow',
          why: 'SLOW is slow motion. Great for watching a big hit!',
          text: 'Tap SLOW.',
          target: '#time-slow',
          done: (b) => (b.timeScale || 1) < 1,
        },
        {
          name: 'Slow',
          why: 'Each tap is slower, then it goes back to normal.',
          text: 'Keep tapping SLOW until it is back to 1×.',
          target: '#time-slow',
          done: (b) => (b.timeScale || 1) === 1,
        },
      ],
    },
    {
      title: 'Attack',
      steps: [
        {
          id: 'attack',
          name: 'Attack',
          why: 'Your crew aims and fires. ATTACK is how you choose who they shoot.',
          text: 'Tap ATTACK.',
          target: '#attack-key',
          done: (b, m, sent) => !!b.attacking || sentA(sent, 'attack'),
        },
        {
          name: 'Attack',
          why: 'Now pick your enemy.',
          text: 'Tap the red ship on the map.',
          target: (b) => (b.attacking ? markOf((q) => enemiesOf(q)[0])(b) : '#attack-key'),
          done: (b, m, sent) => sent.some((x) => x.t === 'attack' && x.target),
        },
        {
          name: 'Target',
          why: 'This box shows who you are shooting at and how far away she is.',
          text: 'Shells take time to land. Watch until you hit her!',
          target: '#target-plate',
          start: (b, m) => { m.hp = new Map(enemiesOf(b).map((e) => [e.i, e.hp])); },
          done: (b, m) => enemiesOf(b).some((e) => {
            if (!m.hp.has(e.i)) { m.hp.set(e.i, e.hp); return false; }
            return e.hp < m.hp.get(e.i);
          }),
        },
        {
          name: 'Shell',
          why: 'SHELL lets you ride along with your next shot.',
          text: 'Tap SHELL.',
          target: '#shell-cam',
          done: (b) => !!b.shellCam,
        },
        {
          name: 'Shell',
          why: 'Enjoy the ride! The same button brings you back.',
          text: 'Tap SHELL again.',
          target: '#shell-cam',
          done: (b) => !b.shellCam,
        },
        {
          name: 'Targeting',
          why: 'TARGETING gives each gun its own target.',
          text: { touch: 'Tap TARGETING, then drag gun A onto the enemy\'s box.', keys: 'Click TARGETING, then drag gun A onto the enemy\'s box.' },
          target: via('targeting', '#key-targeting', '.target-gun'),
          done: (b, m, sent) => sent.some((x) => x.t === 'assign' && x.target),
        },
        {
          name: 'Arsenal: HE',
          why: 'ARSENAL lists your weapons. HE shells start fires. AP shells go through thick armor.',
          text: 'Tap ARSENAL, then HE.',
          target: via('arms', '#key-arms', '.arms-shell [data-s="he"]'),
          done: (b, m, sent) => sent.some((x) => x.t === 'input' && (x.shellType || x.secShell)),
        },
        {
          id: 'gun',
          name: 'Arsenal: a gun',
          why: 'You can fire any gun yourself!',
          text: 'In ARSENAL, tap the first gun. Then tap a white dot on the ship.',
          target: gunIn(/5 in|5"|127/),
          done: (b) => !!b.gun,
        },
        {
          ...atGun,
          name: 'Aim',
          why: 'You are looking down the gun now.',
          text: { touch: 'Drag to aim it at the enemy.', keys: 'Move the mouse to aim it at the enemy.' },
          start: (b, m) => { m.y = b.gunYaw; m.p = b.gunPitch; },
          done: (b, m) => Math.abs(Math.sin(b.gunYaw - m.y)) + Math.abs(b.gunPitch - m.p) > 0.04,
        },
        {
          ...atGun,
          name: 'Fire',
          why: 'FIRE shoots this gun. It needs a few seconds to load again.',
          text: { touch: 'Tap FIRE!', keys: 'Press Space to fire!' },
          target: '#gun-fire',
          done: (b, m, sent) => sentA(sent, 'shoot'),
        },
        {
          name: 'Leave gun',
          why: 'This gives the gun back to your crew.',
          text: { touch: 'Tap LEAVE GUN.', keys: 'Press Esc.' },
          target: '#gun-leave',
          done: (b) => !b.gun,
        },
        {
          id: 'tubes',
          name: 'Arsenal: torpedoes',
          why: 'Torpedoes swim to the enemy and hit very hard.',
          text: 'In ARSENAL, tap the torpedo row. Then tap a white dot on the ship.',
          target: gunIn(/torpedo|533/i),
          done: (b) => b.gun?.kind === 'torp',
        },
        {
          ...atTube,
          name: 'Fire',
          why: 'Torpedoes are slow, so aim in front of a moving ship.',
          text: { touch: 'Aim over the side, then tap FIRE!', keys: 'Aim over the side, then press Space!' },
          target: '#gun-fire',
          done: (b, m, sent) => sentA(sent, 'shoot'),
        },
        {
          name: 'Leave gun',
          why: 'Torpedoes take a long time to load again.',
          text: { touch: 'Tap LEAVE GUN.', keys: 'Press Esc.' },
          target: '#gun-leave',
          done: (b) => !b.gun,
        },
        {
          id: 'cease',
          name: 'Attack',
          why: 'ATTACK can also cancel your order.',
          text: 'Tap ATTACK one more time.',
          target: '#attack-key',
          done: (b) => !!b.attacking,
        },
        {
          name: 'Cease',
          why: 'CEASE stops your attack. Your crew picks a target by themselves again.',
          text: 'Tap CEASE.',
          target: '#attack-cease',
          done: (b, m, sent) => sent.some((x) => x.t === 'attack' && !x.target),
          needs: (b) => !!b.attacking,
          redo: 'cease',
        },
      ],
    },
    {
      title: 'Protect your ship',
      steps: [
        {
          name: 'Ship: smoke',
          why: 'Smoke hides you, so enemies can\'t aim at you.',
          text: { touch: 'Tap SHIP, then Make smoke.', keys: 'Click SHIP, then Make smoke. Or press T.' },
          target: via('ship', '#key-ship', /smoke/i),
          done: (b, m, sent) => sentA(sent, 'smoke'),
        },
        {
          name: 'Arsenal: depth',
          why: 'Depth charges sink submarines. The number is how deep they go off.',
          text: 'In ARSENAL, find the depth charges and tap 30 m.',
          target: via('arms', '#key-arms', /^30 m/),
          done: (b, m, sent) => sentA(sent, 'dcset'),
        },
        {
          name: 'Release pattern',
          why: 'This drops your depth charges into the sea behind you.',
          text: { touch: 'Tap RELEASE PATTERN.', keys: 'Click RELEASE PATTERN, or press G.' },
          target: via('arms', '#key-arms', /RELEASE PATTERN/),
          done: (b, m, sent) => sentA(sent, 'dc'),
        },
        {
          name: 'Attack on sonar',
          why: 'Your crew listens for submarines and drops charges by themselves.',
          text: 'Tap ATTACK ON SONAR.',
          target: via('arms', '#key-arms', /ATTACK ON SONAR/),
          done: (b, m, sent) => sentA(sent, 'dcauto'),
        },
        {
          name: 'Damage',
          why: 'Your ship is on fire! The bars top left are her health.',
          text: 'Tap DAMAGE to see where she is hurt.',
          target: '#key-dmg',
          start: (b, m) => { b.net.send({ t: 'drill', k: 'hurt' }); if (b.hud?.panel === 'dmg') b.hud.togglePanel('dmg'); m.at = performance.now(); },
          done: (b, m) => b.hud?.panel === 'dmg' && performance.now() - m.at > 900,
        },
        {
          name: 'Ship: repair',
          why: 'Tap once to block the holes. Tap again later to pump the water out.',
          text: { touch: 'Tap SHIP, then the top button.', keys: 'Click SHIP, then the top button. Or press R.' },
          target: via('ship', '#key-ship', '.conn-act'),
          done: (b, m, sent) => sentA(sent, 'repair'),
        },
        {
          name: 'Ship: repair teams',
          why: 'Each team does one job: PUMPS, REPAIR, GUNS or ENGINES.',
          text: 'Tap STAND BY until it says REPAIR.',
          target: via('ship', '#key-ship', '.party-job'),
          done: (b, m, sent) => {
            const ok = sent.some((x) => x.t === 'party' && x.job === 'repair');
            // And she is made good, so the rest of it is done in a sound ship.
            if (ok && !m.mended) { m.mended = true; b.net.send({ t: 'drill', k: 'mend' }); }
            return ok;
          },
        },
      ],
    },
    {
      title: 'On board',
      steps: [
        {
          id: 'lamp',
          name: 'Searchlights',
          why: 'Searchlights let you see enemies at night.',
          text: 'Tap SEARCHLIGHTS, then tap a light on the ship.',
          target: via('lamps', '#key-lamps', '.lamp-key'),
          done: (b) => !!b.lamp,
        },
        {
          ...atLamp,
          name: 'Light off / on',
          why: 'This switches the light off and on. Enemies can see it too!',
          text: { touch: 'Drag to point the light, then tap its switch.', keys: 'Drag to point the light, then click its switch.' },
          target: '#lamp-switch',
          ...pressing('#lamp-switch'),
        },
        {
          name: 'Leave searchlight',
          why: 'The light stays the way you left it.',
          text: 'Tap LEAVE SEARCHLIGHT.',
          target: '#lamp-leave',
          done: (b) => !b.lamp,
        },
        {
          id: 'foot',
          name: 'Human view: bridge',
          why: 'You can walk around your own ship! The bridge is where the captain stands.',
          text: 'Tap HUMAN VIEW, then Bridge.',
          target: via('human', '#key-human', /^Bridge/),
          done: (b) => !!b.man,
        },
        {
          ...onFoot,
          name: 'Walk',
          why: 'You are on your own two feet now.',
          text: { touch: 'Use the stick to walk. Drag to look around.', keys: 'Walk with W, A, S and D. Drag the mouse to look.' },
          target: '#human-stick',
          start: (b, m) => { m.x = b.man?.x; m.z = b.man?.z; },
          done: (b, m) => {
            if (m.x == null) { m.x = b.man.x; m.z = b.man.z; return false; }
            // Steps taken, not how far off: a bridge is a small room.
            m.far = (m.far || 0) + Math.hypot(b.man.x - m.x, b.man.z - m.z);
            m.x = b.man.x; m.z = b.man.z;
            return m.far > 1;
          },
        },
        {
          name: 'Leave human view',
          why: 'This takes you back to the outside view.',
          text: { touch: 'Tap LEAVE HUMAN VIEW.', keys: 'Click LEAVE HUMAN VIEW, or press Esc.' },
          target: '#human-leave',
          done: (b) => !b.man,
        },
        {
          id: 'deck',
          name: 'Human view: Deploy',
          why: 'DEPLOY puts you anywhere on the ship.',
          text: 'Tap HUMAN VIEW, tap a spot on the ship, then tap Deploy.',
          target: (b) => (b.hud?.panel !== 'human' ? '#key-human'
            : $('.human-pin')?.hidden === false ? '#conn-panel .human-deploy' : '#conn-panel .human-ship'),
          done: (b) => !!b.man,
        },
        {
          ...onDeck,
          name: 'Jump',
          why: 'Jump over things that are in your way.',
          text: { touch: 'Tap JUMP.', keys: 'Press Space to jump.' },
          target: '#human-jump',
          ...pressing('#human-jump', 'Space'),
        },
        {
          name: 'Leave human view',
          why: 'Your crew looked after the ship while you walked.',
          text: { touch: 'Tap LEAVE HUMAN VIEW.', keys: 'Click LEAVE HUMAN VIEW, or press Esc.' },
          target: '#human-leave',
          done: (b) => !b.man,
        },
      ],
    },
    {
      title: 'Submarine',
      steps: [
        {
          id: 'sub',
          name: 'Take another ship',
          why: 'You command the whole team! Tap any ship on the map to control her.',
          text: 'Tap your submarine on the map.',
          target: markOf((b) => mine(b, 'gato')),
          done: (b) => shownIs(b, 'gato'),
        },
        {
          ...inSub,
          name: 'Map',
          why: 'All the buttons work for her now, and so does the map.',
          text: 'Tap an empty spot on the map to send her there.',
          target: '#minimap',
          done: (b, m, sent) => sent.some((x) => x.t === 'goto' && x.ship !== b.shipId && x.x != null),
        },
        {
          ...inSub,
          name: 'Dive',
          why: 'One tap goes just under the water. You can still see and shoot.',
          text: 'Tap DIVE once and watch her go down.',
          target: '#key-dive',
          done: (b) => (b.shownShip?.()?.d || 0) > 4,
        },
        {
          ...inSub,
          id: 'scope',
          name: 'Periscope',
          why: 'A periscope lets you look out from under the water.',
          text: 'Tap HUMAN VIEW, then Bridge, then Attack.',
          target: (b) => (b.man ? '#scope-asks button' : via('human', '#key-human', /^Bridge/)(b)),
          done: (b) => !!b.periscope?.at,
        },
        {
          ...atScope,
          name: 'Periscope zoom',
          why: 'This makes far away ships look closer.',
          text: 'Tap 1.5x.',
          target: '#scope-power',
          ...pressing('#scope-power'),
        },
        {
          ...atScope,
          name: 'Other periscope',
          why: 'She has two. The search one can look up for planes.',
          text: 'Tap this button to swap.',
          target: '#scope-other',
          only: () => showing('#scope-other'),
          ...pressing('#scope-other'),
        },
        {
          name: 'Down periscope',
          why: 'Put it away before an enemy sees it.',
          text: 'Tap DOWN PERISCOPE.',
          target: '#scope-leave',
          done: (b) => !b.periscope?.at,
        },
        {
          name: 'Leave human view',
          why: 'Back outside, to drive her again.',
          text: { touch: 'Tap LEAVE HUMAN VIEW.', keys: 'Click LEAVE HUMAN VIEW, or press Esc.' },
          target: '#human-leave',
          done: (b) => !b.man,
        },
        {
          ...inSub,
          name: 'Dive',
          why: 'A second tap goes deep. It\'s safest there, but you can\'t shoot.',
          text: 'Tap the same button again and watch her go deeper.',
          target: '#key-dive',
          start: (b, m) => { m.d = b.shownShip?.()?.d || 0; },
          done: (b, m) => (b.shownShip?.()?.d || 0) > m.d + 3,
        },
        {
          ...inSub,
          name: 'Dive',
          why: 'The O₂ bar is her air. Come up before it runs out!',
          text: 'Tap the same button once more to come up.',
          target: '#key-dive',
          start: (b, m) => { m.d = b.shownShip?.()?.d || 0; },
          done: (b, m) => { m.d = Math.max(m.d, b.shownShip?.()?.d || 0); return (b.shownShip?.()?.d || 0) < m.d - 1; },
        },
        {
          ...inSub,
          name: 'View',
          why: 'VIEW swaps between looking at a ship and looking out from her.',
          text: 'Tap VIEW.',
          target: '#watch-swap',
          ...pressing('#watch-swap'),
        },
        {
          ...inSub,
          name: 'Hide this bar',
          why: 'The little arrow folds this bar away so you can see more sea.',
          text: 'Tap the arrow, then tap it again to open the bar.',
          target: '#watch-tuck',
          only: () => showing('#watch-tuck'),
          start: (b, m) => { m.was = $('#watch-tuck').getAttribute('aria-expanded'); },
          done: (b, m) => {
            const now = $('#watch-tuck').getAttribute('aria-expanded');
            if (now !== m.was) m.moved = true;
            return !!m.moved && now === 'true';
          },
        },
        home('She goes on without you until you come back.'),
      ],
    },
    {
      title: 'Planes',
      steps: [
        {
          id: 'carrier',
          name: 'Aircraft carrier',
          why: 'Carriers launch planes to attack ships.',
          text: 'Tap your aircraft carrier on the map.',
          target: markOf((b) => mine(b, 'essex')),
          done: (b) => shownIs(b, 'essex'),
        },
        {
          ...inCarrier,
          name: 'Air: auto launch',
          why: 'With AUTO LAUNCH on, your crew keeps sending planes by themselves.',
          text: 'Tap AIR, then tap Auto launch on, then off again.',
          target: via('air', '#key-air', /Auto launch/),
          done: (b, m, sent) => sent.some((x) => x.t === 'autolaunch' && x.on) && sent.some((x) => x.t === 'autolaunch' && !x.on),
        },
        {
          ...inCarrier,
          id: 'launch',
          name: 'Air: launch strike',
          why: 'This sends one group of planes at the enemy.',
          text: 'Tap Launch strike.',
          target: via('air', '#key-air', /Launch strike/),
          done: (b, m, sent) => sentA(sent, 'strike'),
        },
        {
          name: 'Get ready',
          why: 'Planes take a while to get on deck. SPEED hurries them up.',
          text: 'Tap SPEED, then wait for the first plane to take off.',
          target: '#time-warp',
          done: (b) => aloft(b),
        },
        {
          name: 'Speed',
          why: 'You don\'t want to fly in fast forward!',
          text: 'Tap SPEED until it says 1×.',
          target: '#time-warp',
          only: (b) => (b.timeScale || 1) !== 1,
          done: (b) => (b.timeScale || 1) === 1,
        },
        {
          id: 'aloft',
          name: 'Air: pilot view',
          why: 'PILOT VIEW follows a plane that is flying.',
          text: { touch: 'Tap AIR, then Pilot view.', keys: 'Click AIR, then Pilot view. Or press P.' },
          target: (b) => (showing('#key-air') || b.hud?.panel === 'air' ? via('air', '#key-air', /Pilot view/)(b) : markOf((q) => mine(q, 'essex'))(b)),
          done: (b) => b.watching?.kind === 'plane' || !!b.flight,
          needs: (b) => aloft(b),
          redo: 'carrier',
        },
        {
          name: 'Control',
          why: 'CONTROL puts you in the pilot\'s seat.',
          text: 'Tap CONTROL.',
          target: '#fly-take',
          done: (b) => !!b.flight,
          needs: (b) => b.watching?.kind === 'plane' || !!b.flight,
          redo: 'aloft',
        },
        {
          ...inCockpit,
          name: 'Steer',
          why: 'Your plane flies wherever you point her. Don\'t hit the sea!',
          text: { touch: 'Drag anywhere to steer.', keys: 'Drag the mouse to steer.' },
          start: (b, m) => { m.yaw = b.flight?.aimYaw; m.pitch = b.flight?.aimPitch; },
          done: (b, m) => {
            const f = b.flight;
            if (m.yaw == null) { m.yaw = f.aimYaw; m.pitch = f.aimPitch; return false; }
            const dy = Math.abs(Math.atan2(Math.sin(f.aimYaw - m.yaw), Math.cos(f.aimYaw - m.yaw)));
            return dy + Math.abs(f.aimPitch - m.pitch) > 0.4;
          },
        },
        {
          ...inCockpit,
          name: 'Throttle',
          why: 'This is your engine. Up is faster, down is slower.',
          text: { touch: 'Slide the knob down a little.', keys: 'Hold S to slow down. W speeds up.' },
          target: '#fly-throttle',
          start: (b, m) => { m.t = b.hud?.fly?.throttle; },
          done: (b, m) => Math.abs((b.hud?.fly?.throttle ?? 0) - (m.t ?? 0)) > 0.12,
        },
        {
          ...inCockpit,
          name: 'Zoom',
          why: 'The binoculars zoom in to help you aim.',
          text: 'Tap the binoculars.',
          target: '#fly-zoom',
          ...pressing('#fly-zoom'),
        },
        {
          ...inCockpit,
          name: 'Guns',
          why: 'Both round gun buttons fire. The number is your bullets.',
          text: { touch: 'Hold a gun button to shoot!', keys: 'Hold Space to shoot!' },
          target: '#fly-guns',
          // A third of a second of firing, however fast the frames come.
          done: (b, m) => {
            const now = performance.now();
            if (b.hud?.fly?.firing || b.input?.down?.('Space')) m.fired = (m.fired || 0) + Math.min(250, now - (m.at || now));
            m.at = now;
            return (m.fired || 0) > 300;
          },
        },
        {
          ...inCockpit,
          name: 'Turrets',
          why: 'This lists all the guns on your plane.',
          text: 'Tap TURRETS to open the list. Tap it again to close it.',
          target: '#fly-arms',
          only: () => showing('#fly-arms'),
          done: (b, m) => { if (b.hud?.panel === 'arms') m.open = true; return !!m.open && b.hud?.panel !== 'arms'; },
        },
        {
          ...inCockpit,
          name: 'Dive brakes',
          why: 'Brakes slow you down so you can dive and aim.',
          text: { touch: 'Tap DIVE BRAKES.', keys: 'Click DIVE BRAKES, or press X.' },
          target: '#fly-brakes',
          only: () => showing('#fly-brakes'),
          start: (b, m) => { m.b = !!b.flight?.pilot?.brakeCmd; },
          done: (b, m) => !!b.flight?.pilot?.brakeCmd !== m.b,
        },
        {
          ...inCockpit,
          name: 'Drop',
          why: 'This drops your bombs or torpedo. Fly at the enemy first in a real battle!',
          text: { touch: 'Tap DROP.', keys: 'Click DROP, or press G.' },
          target: '#fly-drop',
          only: (b) => showing('#fly-drop') && !!b.flight?.armed,
          ...pressing('#fly-drop', 'KeyG'),
        },
        {
          ...inCockpit,
          name: 'Bombs away',
          why: 'This lets you ride your bomb all the way down!',
          text: 'Tap BOMBS AWAY.',
          target: '#fly-bombcam',
          only: () => showing('#fly-bombcam'),
          ...pressing('#fly-bombcam'),
        },
        {
          ...inCockpit,
          name: 'Bombs away',
          why: 'The same button puts you back in your seat.',
          text: 'Tap BOMBS AWAY again.',
          target: '#fly-bombcam',
          only: (b) => !!b.shellCam && showing('#fly-bombcam'),
          done: (b) => !b.shellCam,
        },
        {
          name: 'Leave the cockpit',
          why: 'Your crew flies her home without you.',
          text: 'Tap LEAVE THE COCKPIT.',
          target: '#fly-leave',
          done: (b) => !b.flight,
        },
        home('Time to go back to your own ship.'),
      ],
    },
    {
      title: 'Missiles',
      steps: [
        {
          id: 'burke',
          name: 'Missile ship',
          why: 'Modern ships fight with missiles.',
          text: 'Tap your missile ship on the map.',
          target: markOf((b) => mine(b, 'burke')),
          done: (b) => shownIs(b, 'burke'),
        },
        {
          ...inBurke,
          name: 'Next target',
          why: 'The arrow picks which enemy your missiles go for.',
          text: 'Tap the arrow next to TGT.',
          target: '#msl-next',
          ...pressing('#msl-next', 'KeyN'),
        },
        {
          ...inBurke,
          id: 'missile',
          name: 'Harpoon',
          why: 'Each of these buttons fires one kind of missile. Harpoons sink ships.',
          text: { touch: 'Tap the HARPOON button.', keys: 'Click the HARPOON button, or press V.' },
          target: () => $('#msl-fire button[data-k="h"]') || '#msl-fire',
          done: (b) => (b.ownMissiles?.() || []).some((m) => m.k === 'h'),
        },
        {
          name: 'Ride a missile',
          why: 'Every missile you fire gets a button here.',
          text: { touch: 'Tap it to ride the missile!', keys: 'Click it to ride the missile! Or press J.' },
          target: () => $('#msl-air button') || '#msl-air',
          done: (b) => b.watching?.kind === 'missile',
          needs: (b) => (b.ownMissiles?.() || []).length > 0 || b.watching?.kind === 'missile',
          redo: 'burke',
        },
        home('Leave the missile. It finds its own way.'),
        {
          id: 'aegis',
          name: 'Missile ship',
          why: 'One more button on her.',
          text: 'Tap your missile ship on the map again.',
          target: markOf((b) => mine(b, 'burke')),
          done: (b) => shownIs(b, 'burke'),
        },
        {
          name: 'Aegis',
          why: 'AEGIS shoots down planes and missiles for you. Keep it on AUTO.',
          text: 'Tap AEGIS to switch it off, then tap it on again.',
          target: '#msl-fire .aegis',
          done: (b, m, sent) => sent.filter((x) => x.t === 'msla').length >= 2,
          needs: (b) => shownIs(b, 'burke'),
          redo: 'aegis',
        },
        home('Back to your own ship again.'),
      ],
    },
    {
      title: 'Lead your team',
      steps: [
        {
          id: 'group',
          name: 'Fleets & squadrons',
          why: 'Ships in a fleet sail together. One order moves them all.',
          text: 'Tap FLEETS & SQUADRONS.',
          target: '#group-key',
          done: (b) => !!b.grouping,
        },
        {
          name: 'Fleets & squadrons',
          why: 'Now choose who is in the fleet.',
          text: 'Tap two of your ships on the map.',
          target: '#minimap',
          done: (b) => (b.groupPick?.ids?.length || 0) >= 2,
          needs: (b) => !!b.grouping,
          redo: 'group',
        },
        {
          name: 'Form',
          why: 'FORM joins them up, so they sail and turn as one.',
          text: 'Tap FORM.',
          target: '#group-form',
          done: (b, m, sent) => sent.some((x) => x.t === 'group' && !x.split),
          needs: (b) => !!b.grouping,
          redo: 'group',
        },
        {
          id: 'ungroup',
          name: 'Fleets & squadrons',
          why: 'You can break a fleet up again too.',
          text: 'Tap FLEETS & SQUADRONS, then one of the ships in it.',
          target: (b) => (b.grouping ? '#minimap' : '#group-key'),
          done: (b) => (b.groupPick?.ids?.length || 0) >= 1,
        },
        {
          name: 'Split',
          why: 'SPLIT lets each ship go her own way.',
          text: 'Tap SPLIT.',
          target: '#group-split',
          done: (b, m, sent) => sent.some((x) => x.t === 'group' && x.split),
          needs: (b) => !!b.grouping,
          redo: 'ungroup',
        },
        {
          name: 'Bots',
          why: 'Your other ships think for themselves. With BOTS off, they only do what you say.',
          text: 'Tap the BOTS button.',
          target: '#ai-ctl',
          only: (b) => !!b.aiShown,
          done: (b) => !!b.aiMode && b.aiMode !== 'on',
        },
        {
          name: 'Bots',
          why: 'Amber is ships off. Red is everything off.',
          text: 'Keep tapping it until it says ON.',
          target: '#ai-ctl',
          only: (b) => !!b.aiShown,
          done: (b) => (b.aiMode || 'on') === 'on',
        },
        {
          name: 'Event log',
          why: 'The log tells you who hit what.',
          text: 'Tap EVENT LOG.',
          target: '#ev-title',
          only: () => showing('#ev-title'),
          done: logOpen,
        },
        {
          name: 'Minimise',
          why: 'Sea, Air and Land each have their own list.',
          text: 'Tap MINIMISE to make it small again.',
          target: '#ev-shrink',
          only: logOpen,
          done: () => !logOpen(),
        },
        {
          name: 'Back to port',
          why: 'This leaves a battle. In a real one it asks you to tap twice.',
          text: 'Tap BACK TO PORT once.',
          target: '#btn-port',
          ...pressing('#btn-port'),
        },
      ],
    },
  ],
};

/** A finger taps, a mouse clicks. */
const forHand = (t, touch) => (touch ? t : t.replace(/\bTap\b/g, 'Click').replace(/\btap\b/g, 'click').replace(/\btapping\b/g, 'clicking'));

/** What a step says to do, to whoever is holding this device. */
export function wordsOf(step, touch = isTouch()) {
  const t = step.text;
  return typeof t === 'string' ? forHand(t, touch) : touch ? t.touch : t.keys;
}

/** And what the button is for. */
export function whyOf(step, touch = isTouch()) {
  return forHand(step.why, touch);
}

// --------------------------------------------------------------- the coach --

/**
 * Runs the tutorial over its battle: the card, the arrow and the checks.
 *
 * `getBattle()` is the battle in progress (main.js owns it); `net` is the
 * link whose outgoing orders the steps watch; `onQuit()` when the captain
 * leaves, or has finished.
 */
export class TutorialCoach {
  constructor({ getBattle, net, onQuit }) {
    this.getBattle = getBattle;
    this.net = net;
    this.onQuit = onQuit;
    this.active = false;
    this.part = 0;
    this.i = 0;
    this.memo = {};
    this.sent = [];
    this.frame = 0;
    this.el = null;
  }

  /** Start coaching at a part, once the battle is up. */
  begin(part = 0) {
    this.end();
    this.active = true;
    this.finished = false;
    this.part = part;
    this.i = 0;
    this.build();
    this.ready();
    // Every order the captain sends, so a step can see it was given.
    const net = this.net;
    if (net && !net.__tutSend) {
      net.__tutSend = net.send;
      net.send = (m) => {
        if (this.active && m && typeof m === 'object') this.sent.push(m);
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
    this.active = false;
    this.memo.off?.abort?.();
    this.memo = {};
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
    root.className = 'tut-layer waiting';
    root.innerHTML = `
      <div class="tut-ring" hidden></div>
      <div class="tut-arrow" hidden><svg viewBox="0 0 40 40" aria-hidden="true"><path d="M20 38 L6 20 H15 V2 H25 V20 H34 Z"/></svg></div>
      <div class="tut-card" role="dialog" aria-live="polite">
        <div class="tut-head"><b class="tut-title"></b><span class="tut-count"></span></div>
        <p class="tut-why"></p>
        <p class="tut-text"></p>
        <div class="tut-bar">
          <button type="button" class="tut-quit">Exit</button>
          <span class="tut-gap"></span>
          <button type="button" class="tut-skip" hidden>Skip</button>
          <button type="button" class="tut-next" hidden>Finish</button>
        </div>
        <i class="tut-far"><b></b></i>
      </div>`;
    document.body.appendChild(root);
    document.body.classList.add('in-lesson');
    const q = (s) => root.querySelector(s);
    this.el = {
      root, ring: q('.tut-ring'), arrow: q('.tut-arrow'), card: q('.tut-card'),
      title: q('.tut-title'), count: q('.tut-count'), why: q('.tut-why'), text: q('.tut-text'),
      quit: q('.tut-quit'), skip: q('.tut-skip'), next: q('.tut-next'), far: q('.tut-far b'),
    };
    // The card's own buttons must not reach the battle under it.
    for (const ev of ['pointerdown', 'mousedown', 'touchstart']) {
      this.el.card.addEventListener(ev, (e) => e.stopPropagation());
    }
    this.el.quit.onclick = () => this.onQuit?.();
    this.el.skip.onclick = () => this.advance();
    this.el.next.onclick = () => this.onQuit?.();
  }

  steps() { return TUTORIAL.parts[this.part].steps; }

  step() { return this.active ? this.steps()[this.i] || null : null; }

  /** A step has come up: nothing done of it yet. */
  ready() {
    this.memo.off?.abort?.();
    this.memo = { since: performance.now() };
    this.sent = [];
    this.started = false;
    this.okAt = 0;
    this.lostAt = 0;
    this.shownAt = null;
    this.paint();
  }

  advance() {
    if (!this.active || this.finished) return;
    if (this.i < this.steps().length - 1) this.i++;
    else if (this.part < TUTORIAL.parts.length - 1) {
      this.part++;
      this.i = 0;
      keep(this.part, tutorialState().done);
    } else { this.finish(); return; }
    this.ready();
    // Started now, not on the next frame: a key pressed the moment the card
    // changes must not land before the step has looked at the battle.
    this.startStep();
  }

  /** Back to the step a thing is done from, when he has got out of it. */
  goBack(id) {
    const at = this.steps().findIndex((q) => q.id === id);
    if (at < 0) return;
    this.i = at;
    this.ready();
    this.startStep();
  }

  /** Run the step's own start, once the battle is up. */
  startStep() {
    const b = this.getBattle();
    const st = this.step();
    if (!st || !b || b.building || !b.ownSnap) return;
    // A button this device, or this ship, has not got.
    let has = true;
    try { has = !st.only || !!st.only(b); } catch { has = true; }
    if (!has) { this.advance(); return; }
    this.started = true;
    try { st.start?.(b, this.memo); } catch { /* the check copes */ }
  }

  finish() {
    if (this.finished) return;
    this.finished = true;
    const first = !tutorialState().done;
    keep(0, true);
    if (first) awardScraps(TUTORIAL_REWARD);
    this.el.title.textContent = 'Tutorial complete';
    this.el.why.textContent = TUTORIAL.end;
    this.el.text.textContent = first ? `+${TUTORIAL_REWARD} Steel Scraps` : 'You have already been paid for this one.';
    this.el.skip.hidden = true;
    this.el.quit.hidden = true;
    this.el.next.hidden = false;
    this.el.card.classList.remove('ok');
    this.el.card.classList.add('won');
    this.el.count.textContent = '';
    this.el.far.style.width = '100%';
    this.point(null);
  }

  paint() {
    const st = this.step();
    if (!st || !this.el) return;
    const P = TUTORIAL.parts;
    this.el.title.textContent = st.name;
    this.el.count.textContent = `${P[this.part].title} · ${this.part + 1}/${P.length}`;
    this.el.why.textContent = whyOf(st);
    this.el.text.textContent = wordsOf(st);
    const before = P.slice(0, this.part).reduce((n, q) => n + q.steps.length, 0) + this.i;
    this.el.far.style.width = `${Math.round((before / P.reduce((n, q) => n + q.steps.length, 0)) * 100)}%`;
    this.el.skip.hidden = true;
    this.el.card.classList.remove('ok');
  }

  tick() {
    const b = this.getBattle();
    if (!this.active || !this.el) return;
    const now = performance.now();
    // Nothing until the battle is up and drawing.
    if (!b || b.building || !b.ownSnap) { this.el.root.classList.add('waiting'); this.memo.since = now; return; }
    this.el.root.classList.remove('waiting');
    if (this.finished) return;
    if (!this.started) this.startStep();
    const st = this.step();
    if (!st || !this.started || this.finished) return;
    if (this.okAt) {
      // Said done for a moment before the next one, so the captain sees it.
      if (now - this.okAt > 700) this.advance();
      return;
    }
    let at = null;
    try { at = typeof st.target === 'function' ? st.target(b) : st.target; } catch { at = null; }
    this.point(typeof at === 'string' ? document.querySelector(at) : at || null);
    let there = true;
    try { there = !st.needs || !!st.needs(b); } catch { there = false; }
    let ok = false;
    // Asked even when he is out of it: doing the thing may be what took him out.
    try { ok = !!st.done(b, this.memo, this.sent); } catch { ok = false; }
    if (ok) {
      this.okAt = now;
      this.el.card.classList.add('ok');
      this.point(null);
      return;
    }
    // Out of where this is done -- shot down, or he left the gun: back to how
    // he got there. A moment's grace, as the battle catches up with him.
    if (there) this.lostAt = 0;
    else if (!this.lostAt) this.lostAt = now;
    else if (now - this.lostAt > 1500) { this.goBack(st.redo); return; }
    // He has to do it to go on. But nobody is to be shut in for good behind
    // a step that will not come right.
    if (now - this.memo.since > STUCK) this.el.skip.hidden = false;
  }

  /** Put the arrow and the ring on an element, or take them away. */
  point(at) {
    // On a phone some of the keys are behind MORE.
    const el = at?.nodeType ? whereIs(at) : null;
    const { ring, arrow } = this.el;
    // Down the foot of a list, or off the side of it: brought into view,
    // and again if the list grows under it, but not while he is reading it.
    const list = el?.closest?.('#conn-panel-body');
    let box = el && el.offsetParent !== null ? el.getBoundingClientRect() : null;
    if (list && box) {
      const v = list.getBoundingClientRect();
      const now = performance.now();
      if ((box.bottom > v.bottom + 2 || box.top < v.top - 2) && (el !== this.shownAt || now - this.scrolled > 3000)) {
        el.scrollIntoView?.({ block: 'nearest' });
        box = el.getBoundingClientRect();
        this.scrolled = now;
      }
      this.shownAt = el;
      // Only what shows of it is ringed.
      const top = Math.max(box.top, v.top);
      const bottom = Math.min(box.bottom, v.bottom);
      box = bottom - top > 8 ? { left: box.left, right: box.right, width: box.width, top, bottom, height: bottom - top } : null;
    }
    const r = el ? box
      : at && at.width ? { ...at, right: at.left + at.width, bottom: at.top + at.height } : null;
    if (!r || !(r.width > 0) || !(r.height > 0)) { ring.hidden = true; arrow.hidden = true; return; }
    ring.hidden = false;
    arrow.hidden = false;
    // The keys along the foot are drawings: while one is pointed at, the arrow
    // carries its name. In the tray they have their names on them.
    const name = el?.matches?.('.conn-keys > .conn-key, .more-key') ? el.querySelector('.key-name')?.textContent.trim() : '';
    arrow.dataset.name = name || '';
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
