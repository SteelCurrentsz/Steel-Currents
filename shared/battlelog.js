/**
 * The battle's own account of who hurt what: every blow struck at a ship, an
 * aeroplane or a gun or tank ashore, and every one of them lost, for the event
 * log (client/js/eventlog.js) and its three books, Sea, Air and Land.
 *
 * Sea is what is done to ships, Air what is done to aircraft, Land what is
 * done to coast batteries and tanks -- by what was hurt, whoever did it.
 *
 * Whatever is about to hurt something says so first (`blame`): what it is,
 * whose it is and its calibre. The routine that takes the damage off then
 * writes the blow down (`noteBlow`) against that, so nothing is counted twice
 * and nothing that hurts goes unwritten. The blame stays on her after: an
 * aeroplane that burns out a minute later is still the one those guns lit.
 *
 * A flak barrage is thirty blows a second and a salvo nine at once, so blows of
 * one sort on one mark are added up and go out as one entry (`stepBattleLog`).
 *
 * On the wire:
 *   { e: 'blow', d: 's'|'a'|'l', v: who, s: who|0, o: how many others,
 *     w: what with, k: missile kind, cal, sec, p: tenths of a percent of the
 *     whole of it, hp: hit points, n: times, mm: plate met, br: [...], t }
 *   { e: 'lost', d, v, s, w, k, cal, why, how, left, t }
 * with `who` as [sort, id, type, team, owner]: sort 's' a ship, 'p' a carrier's
 * aeroplane, 'h' a heavy, 'b' a battery or a tank.
 */

/** An entry goes out when nothing has been added to it for this long, seconds, or when it is this old. */
const QUIET = 0.9;
const OLD = 4;
/** And one that goes on and on -- a fire, the sea coming in: every so often. */
const SLOW_QUIET = 6;
const SLOW_OLD = 15;
/** How long after a blow a loss is still put down to it, seconds. */
const CREDIT = 240;
/** Ends that are nobody's doing. */
const NOBODY = new Set(['fuel', 'nodeck', 'crashed', 'rammed', 'collided', 'hangar', 'aboard']);

export const whoShip = (s) => ['s', s.id, s.cls || s.classId || 0, s.team, 0];
export const whoPlane = (p) => ['p', p.id, p.type || p.role || 0, p.team, p.owner || 0];
export const whoHeavy = (b) => ['h', b.id, b.bomberId || 0, b.team, 0];
export const whoGun = (b) => ['b', b.id, b.batteryId || 0, b.team, 0];

/** Whoever has this id, ship or gun ashore. */
export function whoIs(state, id) {
  if (!id) return null;
  const s = state.ships.find((q) => q.id === id);
  if (s) return whoShip(s);
  const b = (state.batteries || []).find((q) => q.id === id);
  return b ? whoGun(b) : null;
}

/** Whose a shell, bomb, bullet, torpedo or missile was: the aeroplane, if one let it go. */
export function whoFired(state, sh) {
  if (sh.bomber) {
    const b = (state.bombers || []).find((q) => q.id === sh.bomber);
    return b ? whoHeavy(b) : ['h', sh.bomber, 0, sh.team, 0];
  }
  const from = sh.plane || sh.flight;
  if (from) {
    const p = state.planes.find((q) => q.id === from);
    return p ? whoPlane(p) : ['p', from, 0, sh.team, sh.owner || 0];
  }
  if (sh.monster && !sh.owner) return whoIs(state, sh.monster);
  return whoIs(state, sh.owner);
}

/** What is about to hurt `q`: with what, whose, how big, and which kind of missile. */
export function blame(state, q, w, by = null, cal = 0, k = '') {
  q.blame = { t: state.t, w, by, cal: Math.round(cal || 0), k };
  return q.blame;
}

/** What is hurting `q` this moment, or `w` with nobody's name to it. */
export function blameNow(state, q, w) {
  const b = q.blame;
  return b && b.t === state.t ? b : { t: state.t, w, by: null, cal: 0, k: '' };
}

const markOf = (d, q) => (d === 's' ? whoShip(q) : d === 'l' ? whoGun(q) : q.bomberId ? whoHeavy(q) : whoPlane(q));

/**
 * A blow written down. `b` is the blame it goes against; `part` how much of
 * the whole of her it cost (of one aeroplane, for aircraft), 0 to 1; `hp` the
 * same in hit points; `sec` where on a ship; `mm` the heaviest plate it met;
 * `br` what it broke; `slow` for what goes on and on; `n` 0 when this only
 * adds to a blow written down apart.
 */
export function noteBlow(state, d, q, b, { part = 0, hp = 0, sec = null, mm = 0, br = null, slow = false, n = 1 } = {}) {
  const L = state.battleLog || (state.battleLog = { blows: new Map(), losses: [] });
  // In the air a barrage is one entry, whoever is in it; anywhere else each
  // gun's work is its own.
  const key = `${q.id}|${b.w}|${b.k}|${b.cal}|${sec || ''}|${d === 'a' ? '' : b.by ? b.by[1] : ''}`;
  let o = L.blows.get(key);
  if (!o) {
    o = { d, id: q.id, v: markOf(d, q), w: b.w, k: b.k, cal: b.cal, sec, part: 0, hp: 0, mm: 0, br: [], n: 0, by: new Map(), t0: state.t, t: state.t, slow };
    L.blows.set(key, o);
  }
  o.t = state.t;
  o.part += part;
  o.hp += hp;
  o.n += n;
  o.mm = Math.max(o.mm, mm || 0);
  if (br) {
    for (const x of br) {
      const i = o.br.findIndex((y) => (Array.isArray(x) ? y[0] === x[0] : y === x));
      if (i < 0) o.br.push(x);
      else if (Array.isArray(x) && x[1] > o.br[i][1]) o.br[i] = x;
    }
  }
  if (b.by) {
    const was = o.by.get(b.by[1]);
    if (was) was.d += part + 1e-9; else o.by.set(b.by[1], { who: b.by, d: part + 1e-9 });
  }
  // Others with a hand in the same blow: ships putting up one barrage.
  for (const who of b.also || []) if (!o.by.has(who[1])) o.by.set(who[1], { who, d: 0 });
}

/** One of them lost: an aeroplane out of a formation (`left` still flying), a gun silenced, a tank knocked out. */
export function noteLoss(state, d, q, why, { how = '', left = null } = {}) {
  const L = state.battleLog || (state.battleLog = { blows: new Map(), losses: [] });
  const b = !NOBODY.has(why) && q.blame && state.t - q.blame.t < CREDIT ? q.blame : null;
  L.losses.push({ d, id: q.id, v: markOf(d, q), b, why, how, left });
}

function send(state, o) {
  const by = [...o.by.values()].sort((x, y) => y.d - x.d);
  // Nothing done and nothing broken by something with no name is no news.
  if (!(o.n > 0) && !o.br.length) return;
  state.events.push({
    e: 'blow', d: o.d, ...(o.d === 's' ? { ship: o.id } : {}), v: o.v, s: by.length ? by[0].who : 0,
    ...(by.length > 1 ? { o: by.length - 1 } : {}),
    w: o.w, ...(o.k ? { k: o.k } : {}), ...(o.cal ? { cal: o.cal } : {}), ...(o.sec ? { sec: o.sec } : {}),
    p: Math.round(Math.min(1, o.part) * 1000), hp: Math.round(o.hp), n: Math.max(1, o.n),
    ...(o.mm ? { mm: Math.round(o.mm) } : {}), ...(o.br.length ? { br: o.br } : {}), ...(o.slow ? { c: 1 } : {}),
    t: Math.round(state.t),
  });
}

/** Once a tick, last thing: whatever is ready goes out, and what finished anybody goes before the word that she is gone. */
export function stepBattleLog(state) {
  const L = state.battleLog;
  if (!L) return;
  const gone = L.losses.length ? new Set(L.losses.map((q) => q.id)) : null;
  for (const [key, o] of L.blows) {
    const quiet = state.t - o.t, old = state.t - o.t0;
    if ((gone && gone.has(o.id)) || state.over || quiet > (o.slow ? SLOW_QUIET : QUIET) || old > (o.slow ? SLOW_OLD : OLD)) {
      L.blows.delete(key);
      send(state, o);
    }
  }
  for (const { d, v, b, why, how, left } of L.losses) {
    state.events.push({
      e: 'lost', d, v, s: (b && b.by) || 0, ...(b ? { w: b.w } : {}), ...(b && b.k ? { k: b.k } : {}), ...(b && b.cal ? { cal: b.cal } : {}),
      why, ...(how ? { how } : {}), ...(left === null ? {} : { left }), t: Math.round(state.t),
    });
  }
  L.losses.length = 0;
}
