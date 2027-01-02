// What the battle has told this screen about every hit on every ship: each
// ship's damage book (shared/hitlog.js), as far as this side has seen it.
//
// The simulation writes the book, and sends each entry as it is made (the
// `dmg` event) and again when it grows, a strafing run. A captain's own ship's
// snapshot says how long her book is, so a screen that came in late, or lost
// a message, knows it is missing pages and asks for the whole of it.

import { ROW, LOG_CAP, HIT_KINDS } from '../../shared/hitlog.js';

/** How long a book may be behind the snapshot's count before the whole of it is asked for, and how often, in seconds. */
const BEHIND = 0.8;
const ASK_EVERY = 3;

export class HitBook {
  constructor() { this.books = new Map(); }

  /** A ship's entries, oldest first; `v` goes up each time they change. */
  of(ship) {
    let b = this.books.get(ship);
    if (!b) { b = { v: 0, rows: [], last: 0, behind: 0, asked: -1e9 }; this.books.set(ship, b); }
    return b;
  }

  add(ship, row) {
    const b = this.of(ship);
    const id = row[ROW.id];
    b.v++;
    b.last = Math.max(b.last, id);
    for (let i = b.rows.length - 1; i >= 0; i--) {
      if (b.rows[i][ROW.id] === id) { b.rows[i] = row; return b; }
      if (b.rows[i][ROW.id] < id) { b.rows.splice(i + 1, 0, row); break; }
      if (i === 0) b.rows.unshift(row);
    }
    if (!b.rows.length) b.rows.push(row);
    if (b.rows.length > LOG_CAP) {
      // The lightest of the older half goes, never a hole while there is a mark: as the battle does it.
      let least = 0;
      const open = (r) => (HIT_KINDS[r[ROW.kind]]?.in ? 1 : 0);
      for (let i = 1; i < LOG_CAP / 2; i++) {
        const a = b.rows[i], c = b.rows[least];
        if (open(a) < open(c) || (open(a) === open(c) && a[ROW.dmg] < c[ROW.dmg])) least = i;
      }
      b.rows.splice(least, 1);
    }
    return b;
  }

  /** The whole book, as the battle has it. */
  fill(ship, rows) {
    const b = this.of(ship);
    b.rows = rows.slice().sort((p, q) => p[ROW.id] - q[ROW.id]);
    b.last = b.rows.length ? b.rows[b.rows.length - 1][ROW.id] : 0;
    b.behind = 0;
    b.v++;
  }

  /**
   * Whether the whole book ought to be asked for: `count` is how many entries
   * the battle has ever made in it. `now` in seconds.
   */
  wants(ship, count, now) {
    const b = this.of(ship);
    const short = count !== b.last || b.rows.length < Math.min(count, LOG_CAP);
    if (!short) { b.behind = 0; return false; }
    if (!b.behind) b.behind = now;
    if (now - b.behind < BEHIND || now - b.asked < ASK_EVERY) return false;
    b.asked = now;
    return true;
  }
}

/**
 * What each source has cost her, in hundredths of her: off the battle's own
 * tally (`hu`, tenths of a percent) or, for a ship it is not sent for, added
 * up out of the hits seen on her. `[source, percent]`, the worst first.
 */
export function damageBySource(hu, rows, maxHp) {
  const T = {};
  if (hu) for (const k in hu) T[k] = hu[k] / 10;
  else for (const r of rows || []) {
    const by = HIT_KINDS[r[ROW.kind]]?.by;
    if (by && r[ROW.dmg] > 0) T[by] = (T[by] || 0) + (r[ROW.dmg] / Math.max(1, maxHp)) * 100;
  }
  return Object.entries(T).filter((e) => e[1] >= 0.05).sort((a, b) => b[1] - a[1]);
}

/** Which side of her: her port side is +x in her own frame. */
export function sideOf(row, beam) {
  const x = row[ROW.x];
  if (x === null) return '';
  return Math.abs(x) < beam * 0.12 ? 'centreline' : x > 0 ? 'port' : 'starboard';
}

/** Her waterline, in her model's own frame. */
export const WATERLINE = 1;

/** Where on her it struck, in words: the space it is in, the side, and how high. */
export function whereOf(row, cells, cls) {
  if (row[ROW.x] === null) return 'All over her';
  const side = sideOf(row, cls.hull.beam);
  const y = row[ROW.y];
  const top = row[ROW.sec] === 'works';
  const c = cells[row[ROW.cell]];
  const place = top ? 'Superstructure' : (c && c.name) || 'Hull';
  const high = !top && y < WATERLINE - 0.3 ? 'below waterline' : '';
  return [place, side, high].filter(Boolean).join(', ');
}

/** What struck her, in words. */
export function whatOf(row) {
  const K = HIT_KINDS[row[ROW.kind]];
  const cal = row[ROW.cal];
  const n = row[ROW.n];
  return `${K ? K.name : 'Hit'}${cal && K && K.by === 'shell' ? ` ${cal} mm` : ''}${n > 1 ? ` \u00d7${n}` : ''}`;
}
