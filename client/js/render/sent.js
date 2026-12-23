// Only what is drawn goes to the graphics card.
//
// A batch of aeroplanes, bombs or puffs holds room for hundreds and most frames
// draws a handful, packed from its start. Marked simply as changed, the whole
// room went up every frame: a megabyte and a half of empty places in a fleet
// action, on a tablet's shared memory.

/** The first `n` of a per-instance attribute were written this frame: they go up, and nothing after them. */
export function sendUsed(attr, n) {
  if (!attr) return;
  if (attr.addUpdateRange) {
    attr.clearUpdateRanges();
    attr.addUpdateRange(0, Math.max(1, Math.min(n, attr.count)) * attr.itemSize);
  }
  attr.needsUpdate = true;
}
