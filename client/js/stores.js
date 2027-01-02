// The release selector, from the cockpit of an aeroplane being flown by hand.
//
// What she carries is what her captain loaded her with in the yard -- a
// B4Y's torpedo or her two bombs, a Firefly's sixteen rockets, a Hornet's
// bombs and Mavericks and Sidewinders -- and the pilot picks which of it his
// release goes to, the way the selector box on a wartime panel did: one
// station at a time, stepped on with a key or picked by number, with a
// switch for letting it go a bomb (or a pair of rockets) at a time or the
// whole load in one ripple.
//
// Each station is { id, kind, n, label }: `kind` is 'bombs', 'rockets',
// 'torpedo' or 'missile' (and then `msl` is which missile), and `n` how many
// of it are still aboard, off the wire.

import { AIR_MISSILES } from '../../shared/ships.js';

/** What each kind of store is called on the selector, and what is said as it goes. */
export const STORE_KIND = {
  bombs: { label: 'BOMBS', away: 'Bombs away', one: 'Bomb away', single: 1, release: 'DROP' },
  rockets: { label: 'ROCKETS', away: 'Rockets away', one: 'Pair away', single: 2, release: 'FIRE' },
  torpedo: { label: 'TORPEDO', away: 'Torpedo away', one: 'Torpedo away', single: 0, release: 'DROP' },
  missile: { label: 'MISSILE', away: 'Missile away', one: 'Missile away', single: 1, release: 'FIRE' },
};

/** The order the stations come in on the selector: what she drops, then her rails. */
const ORDER = ['bombs', 'rockets', 'torpedo'];

/**
 * The stores on her rack right now, off one plane of the wire. `helo` says
 * her torpedoes are a helicopter's homing torpedoes. `fallback` is what she
 * was sent out with when the wire says nothing at all about her rack (an old
 * server): a station of one for her role's own store.
 */
export function readStores(pl, { helo = false, fallback = null } = {}) {
  const out = [];
  if (!pl) return out;
  const add = (kind, n, extra = {}) => out.push({ id: extra.msl ? `msl:${extra.msl}` : kind, kind, n, ...extra });
  if (pl.bm > 0) add('bombs', pl.bm, { label: 'BOMBS' });
  if (pl.rp > 0) add('rockets', pl.rp, { label: 'ROCKETS' });
  if (pl.tq > 0) add('torpedo', pl.tq, { label: helo ? 'HOMING TORP' : 'TORPEDO' });
  for (const [k, n] of Object.entries(pl.rk || {})) {
    if (!(n > 0)) continue;
    add('missile', n, { msl: k, label: AIR_MISSILES[k]?.short || k.toUpperCase() });
  }
  if (!out.length && fallback && !pl.d && pl.bm === undefined && pl.tq === undefined
    && pl.rp === undefined && !pl.rk) {
    add(fallback, 1, { label: STORE_KIND[fallback]?.label || fallback.toUpperCase() });
  }
  return out;
}

/**
 * Bring a selector up to date with what the wire says is aboard now. Stations
 * stay where they are once they have been seen -- a spent one reads 0 rather
 * than vanishing, so the numbers keys do not move under the pilot's fingers
 * -- and anything new is put on the end. Returns the stations that have just
 * run out, for the cockpit to say so.
 */
export function mergeStores(list, fresh) {
  const spent = [];
  const now = new Map(fresh.map((s) => [s.id, s]));
  for (const s of list) {
    const f = now.get(s.id);
    const n = f ? f.n : 0;
    if (s.n > 0 && n <= 0) spent.push(s);
    s.n = n;
    now.delete(s.id);
  }
  for (const s of now.values()) list.push({ ...s });
  sortStores(list);
  return spent;
}

function sortStores(list) {
  const rank = (s) => (s.kind === 'missile' ? 10 : ORDER.indexOf(s.kind));
  list.sort((a, b) => rank(a) - rank(b));
}

/** The station a selector starts on: the first thing she drops, else her first missile. */
export function firstStore(list) {
  const live = list.filter((s) => s.n > 0);
  return (live.find((s) => s.kind !== 'missile') || live[0] || null)?.id || null;
}

/** The next station after `id` that still has something on it (or `id` itself if nothing else has). */
export function nextStore(list, id) {
  if (!list.length) return null;
  const at = list.findIndex((s) => s.id === id);
  for (let k = 1; k <= list.length; k++) {
    const s = list[(at + k + list.length) % list.length];
    if (s.n > 0) return s.id;
  }
  return id;
}

/** The station `id` names, or null. */
export function stationOf(list, id) {
  return (list || []).find((s) => s.id === id) || null;
}

/**
 * How many of the selected store one press lets go: the whole of it on
 * ripple, and on single one bomb or a pair of rockets. A torpedo flight's
 * fish always go together; a missile is always one.
 */
export function releaseCount(s, salvo) {
  if (!s) return 0;
  if (s.kind === 'missile') return 1;
  const K = STORE_KIND[s.kind];
  if (salvo === 'single' && K && K.single > 0) return Math.min(s.n, K.single);
  return s.n;
}

/** The selector's line: `BOMBS 2 · AIM-9 2`, with the selected one marked. */
export function storesLabel(list, sel) {
  return list.map((s) => `${s.id === sel ? '▸' : ''}${s.label} ${s.n}`).join(' · ');
}
