// The designs kept on this device: the captain's own, and the ones he saved
// off the market.
//
// Each is kept as its blueprint (see shared/modding.js) and built into a ship
// class when the game starts, so the yard can show it and a fleet can sail it.
// A battle is handed the blueprints of whatever designs are in its fleets
// (designsFor), and builds them again where it runs.
//
// There is room for five of each; five rewarded videos make it ten, for good
// (premium.js, UPGRADES). A full list takes a new design only in place of one
// already in it.

import { registerDesign, blueprintId, cleanBlueprint, isDesign } from '../../shared/modding.js';
import { upgradeOwned } from './premium.js';

const KEY = 'steel-currents:designs';
export const BASE_SLOTS = 5;
export const EXTRA_SLOTS = 5;
const UNLOCK = { mine: 'mineSlots', saved: 'savedSlots' };

function read() {
  try {
    const d = JSON.parse(globalThis.localStorage?.getItem(KEY) || '{}');
    return { mine: Array.isArray(d.mine) ? d.mine : [], saved: Array.isArray(d.saved) ? d.saved : [] };
  } catch {
    return { mine: [], saved: [] };
  }
}

function write(d) {
  try { globalThis.localStorage?.setItem(KEY, JSON.stringify(d)); } catch { /* private mode */ }
}

/** How many designs the list `which` ('mine' or 'saved') has room for. */
export function capacity(which) {
  return BASE_SLOTS + (upgradeOwned(UNLOCK[which]) ? EXTRA_SLOTS : 0);
}

/** The designs in a list, each with the id its class sails under. */
export function list(which) {
  return read()[which].map((e) => {
    const bp = cleanBlueprint(e.blueprint);
    return bp ? { ...e, blueprint: bp, id: blueprintId(bp) } : null;
  }).filter(Boolean);
}

/**
 * Keep a design in a list. With `replace` (an index) it takes that one's
 * place; without, it goes on the end if there is room. Returns `{ ok }`, or
 * `{ full: true }` when there is no room and nothing was named to replace.
 */
export function put(which, entry, replace = null) {
  const bp = cleanBlueprint(entry.blueprint);
  if (!bp) return { ok: false };
  const d = read();
  const rec = { blueprint: bp, author: String(entry.author || '').slice(0, 24),
    ...(entry.marketId ? { marketId: String(entry.marketId).slice(0, 40) } : {}), at: Date.now() };
  if (Number.isInteger(replace) && replace >= 0 && replace < d[which].length) {
    d[which][replace] = rec;
  } else if (d[which].length < capacity(which)) {
    d[which].push(rec);
  } else {
    return { full: true };
  }
  write(d);
  registerDesign(bp, rec.author);
  return { ok: true, id: blueprintId(bp) };
}

/** Take a design out of a list. */
export function remove(which, index) {
  const d = read();
  if (index >= 0 && index < d[which].length) d[which].splice(index, 1);
  write(d);
}

/** Build every kept design into its class. Returns their ids, own first. */
export function registerAll() {
  const ids = [];
  for (const which of ['mine', 'saved']) {
    for (const e of list(which)) {
      const id = registerDesign(e.blueprint, e.author);
      if (id && !ids.includes(id)) ids.push(id);
    }
  }
  return ids;
}

/** The ids of every design a fleet could sail now. */
export function designIds() {
  return registerAll();
}

/** What a battle needs to build the designs among these hulls: their blueprints. */
export function designsFor(ids) {
  const want = new Set((ids || []).filter(isDesign));
  if (!want.size) return [];
  const out = [];
  for (const which of ['mine', 'saved']) {
    for (const e of list(which)) {
      if (want.has(e.id)) { out.push({ blueprint: e.blueprint, author: e.author }); want.delete(e.id); }
    }
  }
  return out;
}
