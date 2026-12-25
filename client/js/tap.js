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
