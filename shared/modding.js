// Modding: ships a captain designs himself, out of the parts every ship in the
// game is built from.
//
// A design is a blueprint -- a few lines of JSON that name a hull, the guns on
// it, its armour, its machinery and the bridge it is fought from -- and this
// file turns a blueprint into a ship class the simulation sails exactly as it
// sails any other. The same code runs in the designer, in the battle's own
// thread and on the battle service, so a design means the same ship
// everywhere: nothing about a custom ship is ever sent but its blueprint.
//
// Realism is the whole of the rules. A ship is a weight budget: the hull she is
// built on was designed to float at a certain displacement, and everything put
// into her -- armour, guns and their magazines, machinery, her bridge --
// weighs what that thing really weighs. Pile on armour and she is slower;
// ask for more speed and the machinery that gives it eats the tonnage the guns
// wanted; mount heavier turrets than the hull was drawn for and they will not
// fit her beam, or she grows top-heavy and rolls her gunnery off the target,
// or she simply sinks to her armour belt. Every hull "as built" weighs and
// sails exactly as the real ship does; everything else is a trade.

import { SHIP_CLASSES, SHIP_ORDER, PREMIUM_ORDER, PLAYABLE, MODERN_SHIPS, CIVIL_SHIPS, radarSet } from './ships.js';
import { KNOTS } from './math.js';

/** What a blueprint may be built on: warship hulls. */
export const HULL_TYPES = ['DD', 'CL', 'CA', 'CB', 'BB'];

/** The blueprint format this code reads. */
export const BLUEPRINT_VERSION = 2;

// Steel, tonnes a cubic metre.
const STEEL = 7.85;
// Of all the hull a ship has, how much the armoured box amidships takes up.
const CITADEL = { DD: 0.5, CL: 0.55, CA: 0.55, CB: 0.58, BB: 0.58 };
// The Admiralty coefficient, displacement^(2/3) x knots^3 / shaft horsepower,
// as warships of each kind made it: a fine destroyer drives through the water
// on less than a battleship does for her size. Calibrated on the Fletcher
// (60,000 shp, 2,050 t, 36.5 kn) and the Iowa (212,000 shp, 45,000 t, 33 kn).
const ADMIRALTY = { DD: 130, CL: 165, CA: 175, CB: 195, BB: 210 };
// Shaft horsepower a tonne of machinery delivers: high-pressure destroyer
// plant, cruiser turbines, battleship plant built for endurance.
const POWER_DENSITY = { DD: 75, CL: 62, CA: 60, CB: 55, BB: 46 };
// How far past her design displacement a hull may be loaded before she floats
// too low to fight: about a tenth, as real overloaded ships were.
export const MAX_OVERLOAD = 0.10;
// How much more of her weight may be carried high than her designers allowed.
const MAX_TOPWEIGHT = 1.3;
// The slowest a design may be.
const MIN_KNOTS = 10;

const clamp = (v, lo, hi) => Math.max(lo, Math.min(hi, v));
const round = (v, n = 0) => { const p = 10 ** n; return Math.round(v * p) / p; };

/** A copy of a class's data, deep: nothing in a class is a function. */
function copy(v) {
  if (Array.isArray(v)) return v.map(copy);
  if (v && typeof v === 'object') {
    const o = {};
    for (const k in v) o[k] = copy(v[k]);
    return o;
  }
  return v;
}

// ------------------------------------------------------------ the catalogue --

const isHull = (id) => {
  const c = SHIP_CLASSES[id];
  // Not a motor torpedo boat: a hull of a few hundred tonnes has no room for
  // anything a designer would put on it.
  return !!c && HULL_TYPES.includes(c.type) && !c.dive && !CIVIL_SHIPS.has(id)
    && (SHIP_ORDER.includes(id) || PREMIUM_ORDER.includes(id))
    && c.datasheet.displacement >= 500;
};
const modern = (id) => MODERN_SHIPS.has(id);

/**
 * The pass a part needs before a captain may use it, as the ship it comes off
 * does: a Premium Equipment hull's parts need the Premium Ships pass, the
 * missile age's need the Modern pass (premium.js). Null for anything else.
 */
export function lockOf(id) {
  if (PREMIUM_ORDER.includes(id)) return 'ships';
  if (MODERN_SHIPS.has(id)) return 'modern';
  return null;
}

/** The turrets a ship's main gun was really mounted in: so many barrels a house. */
export function turretVariants(id) {
  const c = SHIP_CLASSES[id];
  return c ? [...new Set(c.turrets.map((t) => clamp(t.guns, 1, 4)))].sort((a, b) => a - b) : [];
}

/**
 * How much a ship's superstructure is scaled to stand on another's hull: never
 * enlarged, and shrunk to fit her beam and her length.
 */
export function superScale(hullId, superId) {
  const A = SHIP_CLASSES[hullId].hull;
  const B = SHIP_CLASSES[superId].hull;
  return Math.min(1, A.beam / B.beam, A.length / B.length);
}

/**
 * Where a ship's superstructure runs along her, metres from amidships (bow
 * +): between her foremost after turret and her aftmost forward one, clear of
 * their barbettes.
 */
export function superFootprint(superId) {
  const c = SHIP_CLASSES[superId];
  const L = c.hull.length;
  const r = barbetteRadius(c.gun.caliber, Math.max(...c.turrets.map((t) => t.guns)));
  const fore = c.turrets.filter((t) => t.z > 0).map((t) => t.z);
  const aft = c.turrets.filter((t) => t.z <= 0).map((t) => t.z);
  return [aft.length ? Math.max(...aft) + r : -0.35 * L, fore.length ? Math.min(...fore) - r : 0.35 * L];
}

/** A turret's barbette, metres across its radius, for a gun of that size and so many barrels. */
function barbetteRadius(caliberMm, guns) {
  return 1.6 * Math.max(0.8, (caliberMm / 1000) * 9) * (1 + 0.12 * (guns - 1));
}

let CATALOG = null;

/**
 * Every part a designer can choose, off the ships in the yard: their hulls,
 * main guns, secondary guns, light anti-aircraft guns, torpedoes and bridges.
 * A part is named by the class it comes off (and, for a light gun, which of
 * her light guns), and the same gun on two ships is listed once.
 */
export function catalog() {
  if (CATALOG) return CATALOG;
  const hulls = [];
  const main = [];
  const secondary = [];
  const aa = [];
  const torpedoes = [];
  const bridges = [];
  const plants = [];
  const seen = { main: new Set(), sec: new Set(), aa: new Set(), torp: new Set() };
  for (const id of [...SHIP_ORDER, ...PREMIUM_ORDER]) {
    if (!isHull(id)) continue;
    const c = SHIP_CLASSES[id];
    const m = modern(id);
    const lock = lockOf(id);
    hulls.push({ key: id, name: c.fullName || c.name, type: c.type, typeName: c.typeName,
      displacement: c.datasheet.displacement, length: c.hull.length, slots: c.turrets.length, modern: m, lock });
    bridges.push({ key: id, name: `${c.fullName || c.name}`, size: c.hull.superstructure, radar: c.radarRange, modern: m, lock });
    plants.push({ key: id, name: c.fullName || c.name, power: stockPower(id),
      weight: Math.round(stockPower(id) / POWER_DENSITY[c.type]), modern: m, lock });
    const g = c.gun;
    const variants = turretVariants(id);
    const gk = `${g.name}|${g.caliber}|${variants.join(',')}`;
    if (!seen.main.has(gk)) {
      seen.main.add(gk);
      main.push({ key: id, name: g.name, caliber: g.caliber, variants, from: c.name, modern: m, lock });
    }
    if (c.secondary && c.secondary.mounts?.length) {
      const s = c.secondary;
      const per = s.mounts[0].guns || 1;
      const sk = `${s.name}|${s.caliber}|${per}`;
      if (!seen.sec.has(sk)) {
        seen.sec.add(sk);
        secondary.push({ key: id, name: s.name, caliber: s.caliber, perMount: per, from: c.name, modern: m, lock });
      }
    }
    (c.aa?.guns || []).forEach((a, i) => {
      if (!a.mounts?.length) return;
      const per = a.mounts[0].guns || 1;
      const ak = `${a.name}|${a.caliber}|${per}`;
      if (seen.aa.has(ak)) return;
      seen.aa.add(ak);
      aa.push({ key: `${id}:${i}`, name: a.name, caliber: a.caliber, perMount: per, from: c.name, modern: m, lock });
    });
    const t = c.torpedoes;
    if (t && !t.inHull && t.mounts?.length) {
      const tubes = t.mounts[0].tubes || 1;
      const tk = `${t.name}|${tubes}`;
      if (!seen.torp.has(tk)) {
        seen.torp.add(tk);
        torpedoes.push({ key: id, name: t.name, tubes, from: c.name, modern: m, lock });
      }
    }
  }
  const byCal = (a, b) => b.caliber - a.caliber || a.name.localeCompare(b.name);
  main.sort(byCal); secondary.sort(byCal); aa.sort(byCal);
  plants.sort((a, b) => a.power - b.power);
  CATALOG = { hulls, main, secondary, aa, torpedoes, bridges, superstructures: bridges, plants };
  return CATALOG;
}

/** A light gun named in a blueprint, `class:index`, as that class has it. */
function aaPart(key) {
  if (typeof key !== 'string') return null;
  const [id, i] = key.split(':');
  const c = SHIP_CLASSES[id];
  const g = c && isHull(id) ? c.aa?.guns?.[Number(i)] : null;
  return g && g.mounts?.length ? { cls: c, gun: g, id } : null;
}

// ------------------------------------------------------------- weights --

const inches = (mm) => mm / 25.4;

/** A gun house and its guns, tonnes: a triple 16-inch is some 1,700 t. */
function mountWeight(caliberMm, guns) {
  if (!guns) return 0;
  const g = 0.16 * inches(caliberMm) ** 3 * (1 + 0.8 * (guns - 1));
  return g + (caliberMm < 60 ? 1 + 1.2 * guns : 0);
}

/** One shell, tonnes: a 16-inch AP shell is about 1.2 t. */
const shellMass = (caliberMm) => 1.83e-5 * caliberMm ** 3 / 1000;

/** Rounds a gun of that size is given in the magazines. */
const roundsPerGun = (caliberMm) => (caliberMm >= 200 ? 110 : caliberMm >= 100 ? 300 : 1500);

/** A gun's magazine, tonnes: its shells and their charges. */
const ammoWeight = (caliberMm, barrels) => barrels * roundsPerGun(caliberMm) * shellMass(caliberMm) * 1.5;

/** A battery's weight, tonnes: the mounts and their magazines. */
function batteryWeight(caliberMm, mounts) {
  let w = 0;
  let barrels = 0;
  for (const n of mounts) { w += mountWeight(caliberMm, n); barrels += n; }
  return w + ammoWeight(caliberMm, barrels);
}

/** The armour, tonnes, on a hull of these dimensions. */
function armorWeights(type, hull, armor, bridgeSize) {
  const { length: L, beam: B, draft: D } = hull;
  const lc = L * (CITADEL[type] ?? 0.55);
  const h = 0.25 * D + 2;
  const t = (mm) => Math.max(0, mm) / 1000;
  return {
    belt: 2 * lc * h * t(armor.belt) * STEEL,
    deck: lc * B * 0.9 * t(armor.deck) * STEEL,
    ends: 2 * (L - lc) * h * 0.6 * t(armor.bow) * STEEL,
    superstructure: 0.12 * L * B * bridgeSize * t(armor.superstructure) * STEEL,
  };
}

/** A torpedo bank's weight, tonnes: the tubes and a reload for each. */
const torpWeight = (tubes) => tubes * 5.7;

/** The shaft horsepower a hull's own machinery made: what drove her at her designed speed. */
export function stockPower(hullId) {
  const c = SHIP_CLASSES[hullId];
  const kn = c.maxSpeed / KNOTS;
  return Math.round(c.datasheet.displacement ** (2 / 3) * kn ** 3 / ADMIRALTY[c.type]);
}

// ---------------------------------------------------------- blueprints --

/** The hull as she was built: her own turrets, armour, machinery and superstructure. */
export function stockBlueprint(hullId, name = null) {
  const c = SHIP_CLASSES[hullId];
  if (!c || !isHull(hullId)) return null;
  const aa = (c.aa?.guns || []).map((g, i) => ({ gun: `${hullId}:${i}`, mounts: g.mounts.length }))
    .filter((a) => a.mounts > 0).slice(0, 3);
  const t = c.torpedoes;
  return {
    v: BLUEPRINT_VERSION,
    name: name || `${c.name} (as built)`,
    hull: hullId,
    main: { gun: hullId, slots: c.turrets.map((s) => clamp(s.guns, 1, 4)) },
    sec: c.secondary?.mounts?.length ? { gun: hullId, mounts: c.secondary.mounts.length } : { gun: null, mounts: 0 },
    aa,
    torp: t && !t.inHull && t.mounts?.length ? { gun: hullId, mounts: t.mounts.length } : { gun: null, mounts: 0 },
    armor: { belt: c.armor.belt, deck: c.armor.deck, bow: c.armor.bow, superstructure: c.armor.superstructure },
    superstructure: hullId,
    plant: hullId,
  };
}

const int = (v, lo, hi) => (Number.isFinite(Number(v)) ? clamp(Math.round(Number(v)), lo, hi) : lo);
const text = (v, max) => (typeof v === 'string' ? v.replace(/[\u0000-\u001f<>]/g, '').trim().slice(0, max) : '');

/** The limits a hull puts on how many of each mounting she can carry. */
export function hullLimits(hullId) {
  const c = SHIP_CLASSES[hullId];
  const L = c.hull.length;
  return {
    slots: c.turrets.length,
    sec: Math.max(c.secondary?.mounts?.length || 0, 2 * Math.max(1, Math.floor(L / 45))),
    aa: Math.max(4, Math.floor(L / 5), ...(c.aa?.guns || []).map((g) => g.mounts.length)),
    torp: Math.max(c.torpedoes && !c.torpedoes.inHull ? c.torpedoes.mounts.length : 0, c.type === 'BB' || c.type === 'CB' ? 0 : 4),
    armor: {
      belt: Math.max(500, c.armor.belt), deck: Math.max(250, c.armor.deck),
      bow: 200, superstructure: 120,
    },
  };
}

/**
 * A blueprint as it may be built: every field there and in range, every part
 * a real one. Anything that is not a blueprint at all comes back null. What
 * is shaped like one is put into shape -- clamped, trimmed -- because a design
 * that is merely illegal (too heavy, too top-heavy) is the designer's business
 * to report, not this function's.
 */
export function cleanBlueprint(bp) {
  if (!bp || typeof bp !== 'object') return null;
  const hull = typeof bp.hull === 'string' && isHull(bp.hull) ? bp.hull : null;
  if (!hull) return null;
  const c = SHIP_CLASSES[hull];
  const lim = hullLimits(hull);
  const part = (id) => (typeof id === 'string' && isHull(id) ? id : null);
  const mainGun = part(bp.main?.gun) || hull;
  const slotsIn = Array.isArray(bp.main?.slots) ? bp.main.slots : [];
  // A turret is mounted as it was built: so many barrels as the gun's own
  // ship carried in one of her houses, or none at all.
  const variants = turretVariants(mainGun);
  const fit = (n) => (n <= 0 ? 0 : variants.reduce((b, v) => (Math.abs(v - n) < Math.abs(b - n) ? v : b), variants[0]));
  const slots = c.turrets.map((_, i) => fit(int(slotsIn[i] ?? 0, 0, 4)));
  const secGun = part(bp.sec?.gun);
  const sec = secGun && SHIP_CLASSES[secGun].secondary?.mounts?.length
    ? { gun: secGun, mounts: int(bp.sec.mounts, 0, lim.sec) } : { gun: null, mounts: 0 };
  const aa = (Array.isArray(bp.aa) ? bp.aa : []).slice(0, 3)
    .map((a) => (aaPart(a?.gun) ? { gun: a.gun, mounts: int(a.mounts, 0, lim.aa) } : null))
    .filter((a) => a && a.mounts > 0);
  const torpGun = part(bp.torp?.gun);
  const tc = torpGun && SHIP_CLASSES[torpGun].torpedoes;
  const torp = tc && !tc.inHull && tc.mounts?.length && lim.torp > 0
    ? { gun: torpGun, mounts: int(bp.torp.mounts, 0, lim.torp) } : { gun: null, mounts: 0 };
  const a = bp.armor || {};
  return {
    v: BLUEPRINT_VERSION,
    name: text(bp.name, 32) || 'Unnamed design',
    hull,
    main: { gun: mainGun, slots },
    sec: sec.mounts ? sec : { gun: null, mounts: 0 },
    aa,
    torp: torp.mounts ? torp : { gun: null, mounts: 0 },
    armor: {
      belt: int(a.belt, 0, lim.armor.belt), deck: int(a.deck, 0, lim.armor.deck),
      bow: int(a.bow, 0, lim.armor.bow), superstructure: int(a.superstructure, 0, lim.armor.superstructure),
    },
    // A design of the first kind named its bridge `bridge` and set its power
    // by hand; it is read as that ship's superstructure and its own hull's plant.
    superstructure: part(bp.superstructure) || part(bp.bridge) || hull,
    plant: part(bp.plant) || hull,
  };
}

/** A short, stable name for a design, the same on every device that has it. */
export function blueprintId(bp) {
  const s = JSON.stringify(bp);
  let h = 0x811c9dc5;
  for (let i = 0; i < s.length; i++) { h ^= s.charCodeAt(i); h = Math.imul(h, 0x01000193); }
  return `mod_${(h >>> 0).toString(36)}`;
}

// --------------------------------------------------------------- design --

/** Everything a blueprint's choices weigh, tonnes. */
function weighOut(bp) {
  const c = SHIP_CLASSES[bp.hull];
  const type = c.type;
  const gun = SHIP_CLASSES[bp.main.gun].gun;
  const br = SHIP_CLASSES[bp.superstructure];
  const scale = superScale(bp.hull, bp.superstructure);
  const bridgeSize = br.hull.superstructure * scale;
  const armor = armorWeights(type, c.hull, bp.armor, bridgeSize);
  const main = batteryWeight(gun.caliber, bp.main.slots.filter((n) => n > 0));
  const s = bp.sec.gun ? SHIP_CLASSES[bp.sec.gun].secondary : null;
  const sec = s ? batteryWeight(s.caliber, Array(bp.sec.mounts).fill(s.mounts[0].guns || 1)) : 0;
  let aa = 0;
  for (const a of bp.aa) {
    const p = aaPart(a.gun);
    aa += batteryWeight(p.gun.caliber, Array(a.mounts).fill(p.gun.mounts[0].guns || 1));
  }
  const t = bp.torp.gun ? SHIP_CLASSES[bp.torp.gun].torpedoes : null;
  const torp = t ? bp.torp.mounts * torpWeight(t.mounts[0].tubes || 1) : 0;
  // The plant: another ship's boilers and turbines, as heavy as hers were.
  const pl = SHIP_CLASSES[bp.plant];
  const power = stockPower(bp.plant);
  const machinery = power / POWER_DENSITY[pl.type];
  // The superstructure off the ship it was built for -- bridge, fire control,
  // funnels, masts -- as heavy as hers was, and lighter by the cube of
  // whatever it was scaled down by to stand on this hull.
  const superstructure = 0.05 * br.datasheet.displacement * scale ** 3;
  const armorTotal = armor.belt + armor.deck + armor.ends + armor.superstructure;
  const fitted = armorTotal + main + sec + aa + torp + machinery + superstructure;
  // What is carried high, where it makes her roll.
  const top = main + sec + aa + torp + superstructure + armor.superstructure;
  return { armor, armorTotal, main, sec, aa, torp, machinery, superstructure, fitted, top, power, scale };
}

const HULL_CACHE = new Map();

/**
 * A hull's own numbers, off the ship as she was built: the weight of the hull
 * itself (everything her designers put in that is not a part the blueprint
 * changes -- her structure, fuel, stores and crew), and how much of her
 * weight they were content to carry high.
 */
function hullBase(hullId) {
  let h = HULL_CACHE.get(hullId);
  if (h) return h;
  const c = SHIP_CLASSES[hullId];
  const stock = weighOut(stockBlueprint(hullId));
  const design = c.datasheet.displacement;
  const structure = Math.max(design * 0.25, design - stock.fitted);
  h = { design, structure, topRatio: stock.top / design, stock };
  HULL_CACHE.set(hullId, h);
  return h;
}

/**
 * The passes a design needs, off the ships its parts come from: 'ships' for
 * a Premium Equipment hull's, 'modern' for the missile age's.
 */
export function partLocks(input) {
  const bp = input && input.v ? input : cleanBlueprint(input);
  if (!bp) return [];
  const ids = [bp.hull, bp.superstructure, bp.plant, bp.main.gun, bp.sec.gun, bp.torp.gun, ...bp.aa.map((a) => a.gun.split(':')[0])];
  return [...new Set(ids.filter(Boolean).map(lockOf).filter(Boolean))].sort();
}

/**
 * Work a blueprint out: what she weighs, how fast she goes, what she can take
 * and whether she can be built at all. `problems` are what makes her
 * impossible; `warnings` are what she pays for being built that way.
 */
export function evaluate(input) {
  const bp = cleanBlueprint(input);
  if (!bp) return { ok: false, problems: ['Not a design this game can read.'], warnings: [], blueprint: null };
  const c = SHIP_CLASSES[bp.hull];
  const base = hullBase(bp.hull);
  const w = weighOut(bp);
  const displacement = base.structure + w.fitted;
  const overload = displacement / base.design - 1;
  const gun = SHIP_CLASSES[bp.main.gun].gun;
  const problems = [];
  const warnings = [];

  // Machinery: speed by the Admiralty coefficient, off the hull's own speed at
  // her own displacement and power.
  const v0 = c.maxSpeed / KNOTS;
  const p0 = stockPower(bp.hull);
  const knots = v0 * (w.power / p0) ** (1 / 3) * (base.design / displacement) ** (2 / 9);

  // Turrets have to fit the hull: a barbette is about one and a half times a
  // turret's own breadth across, and the hull is only so wide.
  const barbette = 2 * barbetteRadius(gun.caliber, Math.max(1, ...bp.main.slots));
  const roomFor = c.hull.beam * 0.8;
  if (barbette > roomFor) {
    problems.push(`The ${gun.name} turrets need ${round(barbette, 1)} m barbettes; her beam only has room for ${round(roomFor, 1)} m.`);
  }
  const barrels = bp.main.slots.reduce((n, g) => n + g, 0);
  if (!barrels) problems.push('She needs at least one main gun.');
  if (overload > MAX_OVERLOAD) {
    problems.push(`Overweight: ${Math.round(displacement).toLocaleString('en-US')} t on a hull built for ${Math.round(base.design).toLocaleString('en-US')} t. She can carry at most ${Math.round(MAX_OVERLOAD * 100)}% more; take off ${Math.round(displacement - base.design * (1 + MAX_OVERLOAD)).toLocaleString('en-US')} t.`);
  } else if (overload > 0.03) {
    warnings.push(`Loaded ${Math.round(overload * 100)}% over her design: she floats deeper, her belt sits lower and she is slower.`);
  }
  const topRatio = w.top / displacement;
  const topLimit = base.topRatio * MAX_TOPWEIGHT + 0.02;
  if (topRatio > topLimit) {
    problems.push(`Top-heavy: ${Math.round(topRatio * 100)}% of her weight is carried high, and this hull capsizes past ${Math.round(topLimit * 100)}%. Lighter turrets, bridge or upper armour.`);
  }
  const roll = clamp((topRatio / Math.max(0.01, base.topRatio) - 1) / (MAX_TOPWEIGHT - 1), 0, 1);
  if (roll > 0.25 && topRatio <= topLimit) warnings.push('Tender: she rolls more than her designers meant, and her gunnery is less steady.');
  if (knots < MIN_KNOTS) problems.push(`Too slow: ${round(knots, 1)} kn. She needs at least ${MIN_KNOTS}.`);

  // The superstructure stands where its own ship had it, scaled to this hull:
  // a turret cannot be put where the bridge is.
  const [s0, s1] = superFootprint(bp.superstructure).map((z) => z * w.scale);
  const r = barbetteRadius(gun.caliber, Math.max(1, ...bp.main.slots)) * 0.8;
  c.turrets.forEach((t, i) => {
    if (bp.main.slots[i] > 0 && t.z + r > s0 && t.z - r < s1) {
      problems.push(`Turret ${t.name ?? i + 1} would stand inside the ${SHIP_CLASSES[bp.superstructure].name}'s superstructure. Remove it, or use another superstructure.`);
    }
  });
  const locks = partLocks(bp);

  return {
    ok: problems.length === 0,
    problems,
    warnings,
    blueprint: bp,
    modern: locks.includes('modern'),
    locks,
    stats: {
      displacement: Math.round(displacement),
      design: Math.round(base.design),
      overload,
      weights: {
        hull: Math.round(base.structure), armor: Math.round(w.armorTotal), main: Math.round(w.main),
        secondary: Math.round(w.sec), aa: Math.round(w.aa), torpedoes: Math.round(w.torp),
        machinery: Math.round(w.machinery), bridge: Math.round(w.superstructure),
      },
      knots: round(knots, 1),
      power: w.power,
      stockPower: p0,
      superScale: w.scale,
      barrels,
      roll,
      topRatio,
      topLimit,
    },
  };
}

// ---------------------------------------------------------- the class --

/** About how high her weather deck stands, metres, for a ship of her kind. */
const freeboard = (c) => (c.type === 'DD' ? 5.5 : 8.5 + c.hull.beam * 0.08);

/** Light guns along her deck edges, in pairs, a mount to a gun position. */
function deckMounts(c, n, { span = 0.6, inboard = 0.85, height = 2, arc = 1.85, rest = null } = {}) {
  const L = c.hull.length;
  const B = c.hull.beam;
  const deck = c.type === 'DD' ? 5.5 : 8.5 + B * 0.08;
  const pairs = Math.ceil(n / 2);
  const out = [];
  for (let k = 0; k < pairs; k++) {
    const f = pairs === 1 ? 0 : k / (pairs - 1);
    const z = L * span * (0.5 - f);
    for (const side of [1, -1]) {
      if (out.length >= n) break;
      out.push({
        x: side * (B / 2) * inboard, z, angle: side * Math.PI / 2, arc,
        rest: rest == null ? side * Math.PI / 2 : rest, guns: 1, my: deck + height,
        // Not one of the hull's own positions: it stands on her weather deck.
        deck: true,
      });
    }
  }
  return out;
}

/** The fraction of a class's light anti-aircraft fire one of her guns gives. */
function aaShare(cls, gun) {
  const weight = (g) => Math.sqrt(g.caliber) * g.mounts.reduce((n, m) => n + (m.guns || 1), 0);
  const all = (cls.aa?.guns || []).reduce((n, g) => n + weight(g), 0);
  const barrels = gun.mounts.reduce((n, m) => n + (m.guns || 1), 0);
  return all > 0 && barrels > 0 ? (cls.aa.dps * weight(gun) / all) / barrels : 0;
}

/**
 * The ship class a blueprint makes: the hull's own class, copied, with the
 * blueprint's parts put into it and her performance worked out from what
 * they weigh. Null for a design that cannot be built.
 */
export function designClass(input, author = '', { preview = false } = {}) {
  const ev = evaluate(input);
  // A preview is for the designer's figures, legal or not; nothing sails one.
  if (!ev.blueprint || (!ev.ok && !preview)) return null;
  const bp = ev.blueprint;
  const base = SHIP_CLASSES[bp.hull];
  const st = ev.stats;
  const cls = copy(base);
  const id = blueprintId(bp);
  const ratio = st.displacement / st.design;
  const v0 = base.maxSpeed / KNOTS;

  cls.id = id;
  cls.name = bp.name;
  cls.fullName = bp.name;
  cls.className = bp.name;
  cls.custom = { blueprint: bp, author: text(author, 24), modern: ev.modern, locks: ev.locks, superScale: st.superScale };
  cls.blurb = `A ${base.typeName.toLowerCase()} designed on the ${base.fullName || base.name}'s hull`
    + `${author ? ` by ${text(author, 24)}` : ''}: ${st.barrels} x ${SHIP_CLASSES[bp.main.gun].gun.name}, `
    + `${bp.armor.belt} mm belt, ${st.knots} kn.`;
  // Not the hull's sculpt: she is drawn off her own numbers (render/ships.js).
  cls.hull = {
    ...copy(base.hull),
    draft: round(base.hull.draft + (st.displacement - st.design) / (base.hull.length * base.hull.beam * 0.72 * 1.025), 2),
    superstructure: round(SHIP_CLASSES[bp.superstructure].hull.superstructure * st.superScale, 3),
    // Her smoke comes out of the funnels her superstructure brought with it.
    funnels: (SHIP_CLASSES[bp.superstructure].hull.funnels || []).map(([x, z, y]) => [
      round(x * st.superScale, 2), round(z * st.superScale, 2),
      round(freeboard(base) + (y - freeboard(SHIP_CLASSES[bp.superstructure])) * st.superScale, 2)]),
  };

  // Main battery on the hull's own barbettes.
  const gun = copy(SHIP_CLASSES[bp.main.gun].gun);
  const steady = 1 + 0.35 * st.roll;
  gun.sigma = round(gun.sigma * steady * (base.hull.superstructure / cls.hull.superstructure) ** 0.25, 3);
  cls.gun = gun;
  cls.turrets = base.turrets
    .map((t, i) => ({ ...copy(t), guns: bp.main.slots[i] }))
    .filter((t) => t.guns > 0)
    .map(({ piece, open, ...t }, i) => ({ ...t, id: i }));

  // Secondaries on her own mounts where she had them, along her sides where
  // she did not.
  if (bp.sec.gun) {
    const src = SHIP_CLASSES[bp.sec.gun].secondary;
    const per = src.mounts[0].guns || 1;
    const own = base.secondary?.mounts || [];
    const spots = own.length >= bp.sec.mounts
      ? own.slice(0, bp.sec.mounts).map((m) => copy(m))
      : deckMounts(base, bp.sec.mounts, { span: 0.4, inboard: 0.8, height: 3, arc: 1.8, rest: 0 });
    const { piece, build, mounts, ...rest } = copy(src);
    cls.secondary = { ...rest, mounts: spots.map(({ piece: _p, ...m }) => ({ ...m, guns: per })) };
  } else {
    cls.secondary = null;
  }

  // Light anti-aircraft guns where the hull carried hers, as many as she had
  // room for, and along her deck edges past that.
  const guns = [];
  let dps = 0;
  let range = 0;
  const seats = (base.aa?.guns || []).flatMap((g) => g.mounts.map((m) => copy(m)));
  let used = 0;
  bp.aa.forEach((a, k) => {
    const p = aaPart(a.gun);
    const per = p.gun.mounts[0].guns || 1;
    const own = seats.slice(used, used + a.mounts);
    used += own.length;
    const spots = [...own.map(({ piece: _p, ...m }) => m),
      ...(a.mounts > own.length ? deckMounts(base, a.mounts - own.length, { span: 0.55 - k * 0.1, inboard: 0.9 - k * 0.08, height: 1.5 + k }) : [])];
    const { piece, build, model, mounts, ...rest } = copy(p.gun);
    guns.push({ ...rest, mounts: spots.map((m) => ({ ...m, guns: per })) });
    dps += aaShare(p.cls, p.gun) * per * a.mounts;
    range = Math.max(range, p.cls.aa.range, p.gun.range || 0);
  });
  cls.aa = { range: range || 1500, dps: round(dps, 1), guns };

  // Torpedoes in the banks the chosen torpedo was carried in.
  if (bp.torp.gun) {
    const src = SHIP_CLASSES[bp.torp.gun].torpedoes;
    const template = src.mounts[0];
    const own = base.torpedoes && !base.torpedoes.inHull ? base.torpedoes.mounts : [];
    const spots = own.length >= bp.torp.mounts
      ? own.slice(0, bp.torp.mounts)
      : deckMounts(base, bp.torp.mounts, { span: 0.3, inboard: 0.3, height: 1, arc: 2.2, rest: null });
    const torps = copy(src);
    torps.mounts = spots.map((m, i) => ({
      ...copy(template), id: i, x: m.x, z: m.z, angle: m.angle, arc: m.arc,
      rest: m.rest ?? m.angle, my: m.my,
    }));
    cls.torpedoes = torps;
  } else {
    cls.torpedoes = null;
  }

  cls.armor = {
    belt: bp.armor.belt, deck: bp.armor.deck, citadel: bp.armor.belt,
    bow: bp.armor.bow, superstructure: bp.armor.superstructure,
  };

  // Performance off what she weighs and what drives her.
  const pr = st.power / st.stockPower;
  cls.maxSpeed = st.knots * KNOTS;
  cls.reverseSpeed = base.reverseSpeed * st.knots / v0;
  cls.accel = round(base.accel * clamp((pr / ratio) ** 0.7, 0.4, 2), 3);
  cls.turnRate = round(base.turnRate * (1 / ratio) ** 0.3 * (1 - 0.15 * st.roll), 4);
  cls.hp = Math.round(base.hp * ratio ** 0.8);
  const bridge = SHIP_CLASSES[bp.superstructure];
  cls.radarRange = bridge.radarRange;
  // The bridge's set, sweep and weather and all: a wartime set on a modern
  // hull is still a wartime set. Her own echo stays her hull's.
  {
    const set = radarSet(bridge);
    cls.radarSweep = set.sweep;
    cls.radarResist = set.resist;
  }
  cls.concealment = Math.round(base.concealment * (cls.hull.superstructure / base.hull.superstructure) ** 0.4 * ratio ** 0.1);
  cls.fireDetectPenalty = Math.round(base.fireDetectPenalty * (gun.caliber / base.gun.caliber) ** 0.5);

  // Nothing the hull carried that the design did not ask for: no aircraft,
  // no missiles, no cargo.
  cls.planes = null;
  for (const k of ['missiles', 'rbu', 'cargo', 'lampSpots', 'beaches', 'ramp', 'landed', 'dive']) delete cls[k];

  const secSrc = cls.secondary;
  cls.datasheet = {
    displacement: st.displacement,
    aircraft: 0,
    mainRounds: st.barrels * roundsPerGun(gun.caliber),
    secondary: secSrc ? {
      caliber: secSrc.caliber, label: secSrc.name,
      barrels: secSrc.mounts.reduce((n, m) => n + m.guns, 0),
      rounds: secSrc.mounts.reduce((n, m) => n + m.guns, 0) * roundsPerGun(secSrc.caliber),
    } : null,
    tertiary: guns.map((g) => {
      const b = g.mounts.reduce((n, m) => n + m.guns, 0);
      return { caliber: g.caliber, label: g.name, barrels: b, rounds: b * roundsPerGun(g.caliber) };
    }),
  };
  return cls;
}

// ----------------------------------------------------------- registry --

const CUSTOM = new Set();

/**
 * Put a design's class where every part of the game finds ships: under its id
 * in SHIP_CLASSES. Returns its id, or null if it cannot be built.
 */
export function registerDesign(blueprint, author = '') {
  const cls = designClass(blueprint, author);
  if (!cls) return null;
  SHIP_CLASSES[cls.id] = cls;
  CUSTOM.add(cls.id);
  return cls.id;
}

/** The designs a battle request carries, put where the battle will find them. */
export function registerDesigns(list) {
  const ids = [];
  for (const d of Array.isArray(list) ? list.slice(0, 64) : []) {
    const id = registerDesign(d?.blueprint ?? d, d?.author ?? '');
    if (id) ids.push(id);
  }
  return ids;
}

/** Whether a fleet may sail this hull: one of the yard's or the store's, or a design. */
export function isPlayable(id) {
  return PLAYABLE.includes(id) || CUSTOM.has(id);
}

/** Whether this id names a design rather than a ship of the game's own. */
export const isDesign = (id) => typeof id === 'string' && id.startsWith('mod_');
