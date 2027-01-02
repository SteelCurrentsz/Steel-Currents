// The bridge on a phone.
//
// A captain on a phone was given everything the desktop has, a size smaller:
// thirteen keys along the foot, three more under the plot, a plate six lines
// deep and a log with four tabs, and the sea in what was left. On a small
// screen this puts away what is not wanted from moment to moment. The keys
// that fight the ship stay along the foot, bigger; the rest go into a tray the
// MORE key raises; and the ship plate goes up into the top left corner, over
// the event log, so a panel can stand at the left with the ship in view
// beside it. How it all looks is the "bridge on a phone" part of style.css.
//
// The elements themselves are moved, not copied: whatever the battle knows
// them by goes on working, and turning the screen puts each one back where it
// came from.

/** The same screens style.css calls a phone. */
export const PHONE = '(max-width: 760px), (max-height: 500px)';

/** What goes in the tray, in the order it is read. */
const TRAY = [
  'key-targeting', 'key-lamps', 'key-human', 'free-cam', 'group-key',
  'time-warp', 'time-slow', 'ai-ctl', 'btn-port',
];
/** Pressed again and again, so a press on one leaves the tray up. */
const STAYS = new Set(['time-warp', 'time-slow', 'ai-ctl', 'btn-port']);

const $ = (id) => document.getElementById(id);
let phone = false;
let over = false;
/** Where each moved element came from: a mark left in its place. */
const homes = new Map();

function move(el, to, first = false) {
  if (!el || !to || homes.has(el)) return;
  const mark = document.createComment(el.id || el.className);
  el.before(mark);
  homes.set(el, mark);
  if (first) to.prepend(el); else to.append(el);
}

function putBack(el) {
  const mark = homes.get(el);
  if (!mark) return;
  mark.replaceWith(el);
  homes.delete(el);
}

/** The tray up, or put away. */
export function showMore(on) {
  const tray = $('more-tray');
  const key = $('key-more');
  if (!tray || !key) return;
  tray.hidden = !on;
  key.classList.toggle('on', !!on);
  key.setAttribute('aria-expanded', on ? 'true' : 'false');
}

function lay() {
  const tray = $('more-tray');
  if (!tray) return;
  showMore(false);
  if (!phone) {
    for (const el of [...homes.keys()]) putBack(el);
    return;
  }
  for (const id of TRAY) if (id !== 'btn-port' || !over) move($(id), tray);
  // The plate first, then what the camera is riding, over the log.
  const stack = $('hud-stack');
  move($('spec-plate'), stack, true);
  move(document.querySelector('.ship-plate'), stack, true);
}

/**
 * The battle is decided, or a new one has begun. The way home is out on the
 * screen once there is nothing left to fight, and in the tray until then.
 */
export function portOut(done) {
  over = !!done;
  if (typeof document === 'undefined' || !phone) return;
  const key = $('btn-port');
  if (over) putBack(key); else move(key, $('more-tray'));
}

/** Where to look for a control: itself, or MORE while it is in the tray. */
export function whereIs(el) {
  const tray = phone ? $('more-tray') : null;
  return tray?.hidden && tray.contains(el) ? $('key-more') : el;
}

export function phoneHud() {
  const key = $('key-more');
  const tray = $('more-tray');
  if (!key || !tray || typeof matchMedia !== 'function') return;
  key.addEventListener('click', () => showMore(tray.hidden));
  tray.addEventListener('click', (e) => {
    const b = e.target.closest?.('button');
    if (b && !STAYS.has(b.id)) showMore(false);
  });
  // A touch anywhere else puts it away.
  window.addEventListener('pointerdown', (e) => {
    if (!tray.hidden && !tray.contains(e.target) && !key.contains(e.target)) showMore(false);
  }, true);
  const q = matchMedia(PHONE);
  const look = () => { phone = q.matches; lay(); };
  q.addEventListener?.('change', look);
  look();
}
