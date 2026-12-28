// A key that answers a finger while another finger is down.
//
// Safari makes no click of a tap while a second finger is on the glass, so a
// key worked by `click` was dead to a captain with a thumb on the stick or
// dragging the view. This takes the finger's own lift, and swallows the click
// that would follow it: a key that puts itself away would otherwise hand that
// click to whatever stands where it stood. A mouse and a keyboard still click.

/** Do `fn` when `el` is tapped or clicked. `opts` may carry a `signal` to stop at. */
export function onTap(el, fn, opts = {}) {
  if (!el) return;
  const { signal } = opts;
  el.addEventListener('click', fn, { signal });
  el.addEventListener('touchend', (e) => {
    const t = e.changedTouches[0], r = el.getBoundingClientRect();
    if (!t || !e.cancelable || el.disabled) return;
    e.preventDefault();
    if (t.clientX >= r.left - 8 && t.clientX <= r.right + 8 && t.clientY >= r.top - 8 && t.clientY <= r.bottom + 8) fn(e);
  }, { signal, passive: false });
}

const FREE = { passive: true };

/**
 * A key held down, like a trigger: `down()` as a finger, mouse or pen goes on
 * it, `up()` when the last has gone. Whatever other fingers are doing.
 *
 * A finger is held until its own touch ends. Safari takes a pointer's capture
 * away, and may cancel it, with the finger still on the key and another one
 * steering; taken for a finger lifted, that stopped the guns at once.
 */
export function onHold(el, down, up, opts = {}) {
  if (!el) return () => {};
  const { signal } = opts;
  const ptrs = new Set();
  let fingers = 0, on = false;
  const set = () => {
    const now = fingers > 0 || ptrs.size > 0;
    if (now === on) return;
    on = now;
    if (on) down(); else up();
  };
  el.addEventListener('pointerdown', (e) => {
    ptrs.add(e.pointerId);
    set();
    // (Refused for a pointer that has gone already: she fires all the same.)
    try { el.setPointerCapture(e.pointerId); } catch { /* gone already */ }
    e.preventDefault();
  }, { signal });
  for (const k of ['pointerup', 'pointercancel', 'lostpointercapture']) {
    el.addEventListener(k, (e) => { ptrs.delete(e.pointerId); set(); }, { signal });
  }
  // Never cancelled: in Chromium that stopped the key working at all.
  el.addEventListener('touchstart', (e) => { fingers = e.targetTouches.length; set(); }, { ...FREE, signal });
  for (const k of ['touchend', 'touchcancel']) {
    el.addEventListener(k, (e) => {
      fingers = e.targetTouches.length;
      if (!fingers) ptrs.clear();
      set();
    }, { ...FREE, signal });
  }
  /** Let go of it, whatever is on it: he has left the seat. */
  return () => { ptrs.clear(); fingers = 0; set(); };
}

/**
 * Every key under `root` that is worked by `click`, worked by a second finger
 * too. Only when there has been more than one finger down: one alone makes its
 * own click, as it always has.
 */
export function tapsWhileHeld(root) {
  if (!root) return;
  let several = false;
  root.addEventListener('touchstart', (e) => { several = e.touches.length > 1; }, { ...FREE, capture: true });
  root.addEventListener('touchend', (e) => {
    const was = several;
    if (!e.touches.length) several = false;
    // One that sees to its own taps (onTap) has refused this already.
    if (!was || e.defaultPrevented || !e.cancelable) return;
    const key = e.target.closest?.('button, label, [role="button"]');
    if (!key || key.disabled) return;
    e.preventDefault();
    const t = e.changedTouches[0], r = key.getBoundingClientRect();
    if (t.clientX < r.left - 8 || t.clientX > r.right + 8 || t.clientY < r.top - 8 || t.clientY > r.bottom + 8) return;
    e.target.dispatchEvent(new MouseEvent('click', {
      bubbles: true, cancelable: true, view: window, clientX: t.clientX, clientY: t.clientY,
    }));
  }, { passive: false });
}
