// The game's own small button marks. The typed ones (a lock, a play arrow, a
// clock) are drawn by phones and tablets as colored emoji.
const mark = (d) => `<svg class="ic" viewBox="0 0 16 16" aria-hidden="true" focusable="false"><path d="${d}"/></svg>`;
export const ICON = {
  play: mark('M4 2.5 L13.5 8 L4 13.5 Z'),
  prev: mark('M12 2.5 L2.500 8 L12 13.5 Z'),
  pause: mark('M3.5 2.5 H6.700 V13.5 H3.5 Z M9.300 2.5 H12.5 V13.5 H9.300 Z'),
  lock: mark('M3 7 H4.500 V5 A3.5 3.5 0 0 1 11.5 5 V7 H13 V14.5 H3 Z M6.300 7 H9.700 V5 A1.700 1.700 0 0 0 6.300 5 Z'),
};
