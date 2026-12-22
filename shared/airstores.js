// What hangs under a modern aeroplane for each of her loads, and where.
//
// One table for both ends: the client hangs each round here (airStores.js) and
// the simulation lets it go from here (launchLocked in sim.js), so a missile
// leaves the rail it was seen on. Each station is
//
//   [store, x, y, z, top, bay]
//
// in her own frame as her model is drawn -- nose +z, wheels on y = 0 -- at the
// store's middle; `top` is the height of the wing or pylon over it, which a
// pylon is drawn up to (none where the model has its own, or on a tip rail),
// and `bay` is 1 inside a weapons bay. In the order they go, a side at a time.
//
// A store is a missile's kind, or 'bomb', 'pod' (rockets) or 'fish' (a homing
// torpedo). Wherever the model draws pylons the stations are those.

/** Both sides: hers to starboard and to port, turn about. */
const two = (k, x, y, z, top = 0, bay = 0) => [[k, x, y, z, top, bay], [k, -x, y, z, top, bay]];
const mid = (k, y, z, top = 0) => [[k, 0, y, z, top, 0]];
/** Tubes in a block each side: `wide` by `high`, `d` apart. */
const block = (k, x, y, z, wide, high, d, top) => {
  const out = [];
  for (let j = high - 1; j >= 0; j--) for (let i = 0; i < wide; i++) out.push(...two(k, x + (i - (wide - 1) / 2) * d, y + (j - (high - 1) / 2) * d, z, j === high - 1 ? top : 0));
  return out;
};

const F18 = {
  tip: two('aim9', 6.0, 1.95, -2.6),
  inner: (k, r) => two(k, 2.24, 1.53 - r, -1.15),
  outer: (k, r) => two(k, 3.42, 1.46 - r, -1.4),
};
const F35 = {
  tip: two('aim9', 5.5, 1.0, -2.6, 1.24),
  wing: (k, r, x) => two(k, x, 0.86 - r, x > 3.4 ? -2.4 : -1.7, x > 3.4 ? 1.18 : 1.13),
  bay: (k, x, y) => two(k, x, y, 0, 0, 1),
};
const RAF = {
  tip: two('micair', 5.48, 1.01, -3.6),
  inner: (k, r) => two(k, 2.905, 0.9 - r, -1.7),
  outer: (k, r) => two(k, 3.72, 0.9 - r, -2.2),
  belly: (k) => two(k, 1.05, 0.42, -3.6, 0.7),
};
const FLK = {
  tip: two('r73', 7.24, 1.2, -5.0),
  out: (k, r) => two(k, 6.0, 0.95 - r, -4.2, 1.16),
  mid: (k, r) => two(k, 4.6, 0.92 - r, -3.4, 1.3),
  inner: (k, r) => two(k, 3.2, 0.92 - r, -2.4, 1.26),
};
const MIG = {
  inner: (k, r) => two(k, 2.25, 0.69 - r, -1.9),
  mid: (k, r) => two(k, 3.2, 0.67 - r, -2.6),
  outer: (k, r) => two(k, 4.05, 0.65 - r, -3.3),
};
const S25 = {
  a: (k, r) => two(k, 1.95, 1.6 - r, 0.0), b: (k, r) => two(k, 2.75, 1.58 - r, -0.1),
  c: (k, r) => two(k, 3.52, 1.55 - r, -0.4), d: (k, r) => two(k, 4.25, 1.5 - r, -0.7),
  tip: two('r60', 5.02, 1.33, -0.9),
};
// The Kamovs' and the Seahawk's stores ride clear of the wheels, out on arms.
const K27 = (k, r) => two(k, 2.0, 1.12 - r, 1.3, 1.2);
const HELO = {
  at: (x, y, z, top) => [...block('vikhr', x, y, z, 3, 2, 0.17, top), ...two('iglav', x + 0.62, y + 0.1, z, 0)],
};

export const AIR_STORES = {
  f18: {
    as: [...F18.inner('agm84', 0.17), ...F18.tip],
    aa: [...F18.outer('aim120', 0.09), ...F18.inner('aim120', 0.09), ...F18.tip],
    mr: [...two('aim120', 0.98, 1.08, -1.6), ...F18.outer('agm65', 0.15), ...F18.inner('bomb', 0.14), ...F18.tip],
    cas: [...F18.outer('agm65', 0.15), ...two('agm65', 4.42, 1.8, -1.9), ...two('bomb', 2.05, 1.38, -1.15), ...two('bomb', 2.43, 1.38, -1.15), ...F18.tip],
  },
  f35: {
    aa: [...F35.bay('aim120', 1.06, 0.6), ...F35.bay('aim120', 0.68, 0.74), ...F35.tip],
    has: [...F35.wing('agm84', 0.17, 4.1), ...F35.wing('agm84', 0.17, 2.9), ...F35.bay('aim120', 0.86, 0.66)],
    mr: [...F35.bay('bomb', 1.06, 0.62), ...F35.bay('aim120', 0.68, 0.7), ...F35.tip],
    cas: [...F35.wing('bomb', 0.14, 4.1), ...F35.bay('bomb', 1.06, 0.62), ...F35.wing('agm65', 0.15, 2.9), ...F35.bay('aim120', 0.68, 0.7)],
  },
  rafale: {
    aa: [...RAF.outer('meteor', 0.09), ...RAF.inner('meteor', 0.09), ...RAF.belly('micaem'), ...RAF.tip],
    strike: [...mid('scalp', 0.24, -1.2, 1.02), ...RAF.inner('hammer', 0.13), ...RAF.outer('bomb', 0.14), ...RAF.tip],
    as: [...mid('am39', 0.38, -1.1, 1.02), ...RAF.inner('micaem', 0.08), ...RAF.tip],
  },
  su33: {
    aa: [...FLK.inner('r27er', 0.13), ...mid('r27er', 0.5, -0.6, 0.8), ...mid('r27er', 0.5, -5.6, 0.8), ...FLK.mid('r27et', 0.13), ...FLK.out('r73', 0.09), ...FLK.tip],
    bomb: [...FLK.mid('bomb', 0.17), ...FLK.inner('bomb', 0.17), ...mid('bomb', 0.45, -0.6, 0.8), ...mid('bomb', 0.45, -4.4, 0.8), ...FLK.tip],
    rkt: [...FLK.mid('pod', 0.2), ...FLK.inner('pod', 0.2), ...FLK.tip],
  },
  mig29k: {
    aa: [...MIG.mid('r77', 0.1), ...MIG.inner('r77', 0.1), ...MIG.outer('r73', 0.09)],
    as: [...MIG.inner('kh35', 0.21), ...MIG.outer('r73', 0.09)],
    asx: [...MIG.inner('kh31a', 0.18), ...MIG.mid('r77', 0.1), ...MIG.outer('r73', 0.09)],
    sead: [...MIG.inner('kh31p', 0.18), ...MIG.mid('r77', 0.1), ...MIG.outer('r73', 0.09)],
    strike: [...MIG.mid('bomb', 0.17), ...MIG.inner('bomb', 0.17), ...MIG.outer('r73', 0.09)],
  },
  su25: {
    cas: [...S25.b('pod', 0.2), ...S25.c('pod', 0.2), ...S25.tip],
    pgm: [...S25.a('kh29', 0.2), ...S25.b('kh25', 0.14), ...S25.c('bomb', 0.17), ...block('vikhr', 4.25, 1.32, -0.6, 2, 2, 0.17, 0), ...S25.tip],
    heavy: [...S25.a('pod', 0.2), ...S25.b('pod', 0.2), ...S25.c('pod', 0.2), ...S25.d('pod', 0.2), ...S25.tip],
    area: [...S25.d('bomb', 0.17), ...S25.c('bomb', 0.17), ...S25.b('bomb', 0.17), ...S25.a('bomb', 0.17), ...S25.tip],
  },
  ka52: {
    at: [...block('vikhr', 1.76, 0.92, 1.4, 3, 2, 0.17, 0), ...two('iglav', 2.85, 1.08, 1.5)],
    ataka: [...block('ataka', 1.76, 0.92, 1.4, 2, 2, 0.17, 0), ...two('iglav', 2.85, 1.08, 1.5)],
    rkt: [...two('pod', 1.76, 0.94, 1.5), ...two('iglav', 2.85, 1.08, 1.5)],
    as: two('kh35', 1.78, 0.91, 1.3),
    strike: [...two('kh38', 1.76, 0.96, 1.3), ...two('iglav', 2.85, 1.08, 1.5)],
  },
  ka27: {
    as: K27('kh35', 0.21), asw: K27('fish', 0.2),
    at: HELO.at(1.95, 0.92, 1.3, 1.2),
    ataka: [...block('ataka', 1.95, 0.92, 1.3, 2, 2, 0.17, 1.2), ...two('iglav', 2.5, 1.05, 1.3)],
    rkt: [...K27('pod', 0.2), ...two('iglav', 2.5, 1.05, 1.3)],
    strike: [...K27('kh38', 0.16), ...two('iglav', 2.5, 1.05, 1.3)],
  },
  sh60: { as: two('penguin', 1.62, 1.12, 0.9, 1.4), asw: two('fish', 1.62, 1.12, 0.9, 1.4) },
  nh90: { as: two('anl', 2.2, 1.2, 0.6, 1.45), asw: two('fish', 2.2, 1.2, 0.6, 1.45) },
};

/** Her stations for a load, or null for a type with nothing to hang. */
export const stationsOf = (type, load) => (AIR_STORES[type] && AIR_STORES[type][load]) || null;

/** Where her `n`th round of `kind` hangs, or null. */
export function stationFor(type, load, kind, n) {
  const L = stationsOf(type, load);
  if (!L) return null;
  let own = L.filter((s) => s[0] === kind);
  // The Slava's and the Sovremenny's Ka-27s carry the Kh-25 where the Kuznetsov's carry the Kh-35.
  if (!own.length) own = L.filter((s) => s[0].startsWith('kh'));
  return own.length ? own[Math.max(0, Math.min(n, own.length - 1))] : null;
}
