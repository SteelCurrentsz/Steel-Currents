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

// The heights are the undersides of the model's own pylons (build/airkit/kinds/),
// less the store's own radius `r`; `rack` is a twin carrier under a pylon.
const twin = (k, x, foot, r, z) => [...two('rack', x, foot - 0.035, z), ...two(k, x + 0.19, foot - 0.07 - r, z), ...two(k, x - 0.19, foot - 0.07 - r, z)];
const F18 = {
  tip: two('aim9', 6.7, 2.115, -2.55),
  inner: (k, r) => two(k, 2.28, 1.86 - r, -1.55),
  outer: (k, r) => two(k, 3.2, 1.83 - r, -1.95),
  far: (k, r) => two(k, 4.08, 1.8 - r, -2.3),
};
const F35 = {
  tip: two('aim9', 5.45, 1.6 - 0.07, -2.9),
  inner: (k, r) => two(k, 2.75, 1.45 - r, -2.0),
  outer: (k, r) => two(k, 3.85, 1.47 - r, -2.5),
  bay: (k, x, r) => two(k, x, 1.6 - r, 0, 0, 1),
};
const RAF = {
  tip: two('micair', 5.52, 1.5, -3.95),
  inner: (k, r) => two(k, 2.28, 1.36 - r, -2.35),
  outer: (k, r) => two(k, 3.3, 1.3 - r, -3.1),
  belly: (k) => two(k, 0.98, 1.22, -3.7),
};
const FLK = {
  tip: two('r73', 7.38, 2.2, -5.05),
  out: (k, r) => two(k, 6.05, 2.01 - r, -4.9),
  mid: (k, r) => two(k, 4.55, 1.89 - r, -3.7),
  inner: (k, r) => two(k, 3.02, 1.88 - r, -2.5),
};
const MIG = {
  inner: (k, r) => two(k, 2.55, 1.6 - r, -2.1),
  mid: (k, r) => two(k, 3.35, 1.6 - r, -2.75),
  outer: (k, r) => two(k, 4.25, 1.67 - r, -3.4),
};
const S25 = {
  a: (k, r) => two(k, 1.96, 1.87 - r, -0.35), b: (k, r) => two(k, 2.74, 1.83 - r, -0.5),
  c: (k, r) => two(k, 3.52, 1.79 - r, -0.85), d: (k, r) => two(k, 4.3, 1.76 - r, -1.1),
  tip: two('r60', 5.04, 1.72 - 0.07, -1.45),
};
// The Kamov's anti-ship stores ride clear of her wheels, out on arms; her torpedoes lie in her belly.
const K27 = (k, r) => two(k, 1.95, 1.42 - r, 0.1, 1.5);
const IGLA27 = two('iglav', 2.45, 1.36, 0.1);
const IGLA52 = two('iglav', 2.84, 1.8, 0.45);

export const AIR_STORES = {
  f18: {
    as: [...F18.inner('agm84', 0.17), ...F18.tip],
    aa: [...F18.outer('aim120', 0.09), ...F18.inner('aim120', 0.09), ...F18.tip],
    mr: [...F18.far('aim120', 0.09), ...F18.outer('agm65', 0.15), ...F18.inner('bomb', 0.14), ...F18.tip],
    cas: [...F18.outer('agm65', 0.15), ...F18.far('agm65', 0.15), ...twin('bomb', 2.28, 1.86, 0.14, -1.55), ...F18.tip],
  },
  f35: {
    aa: [...F35.bay('aim120', 1.06, 0.1), ...F35.bay('aim120', 0.62, 0.1), ...F35.tip],
    has: [...F35.outer('agm84', 0.17), ...F35.inner('agm84', 0.17), ...F35.bay('aim120', 0.62, 0.1)],
    mr: [...F35.bay('bomb', 1.06, 0.15), ...F35.bay('aim120', 0.62, 0.1), ...F35.tip],
    cas: [...F35.outer('bomb', 0.14), ...F35.bay('bomb', 1.06, 0.15), ...F35.inner('agm65', 0.15), ...F35.bay('aim120', 0.62, 0.1)],
  },
  rafale: {
    aa: [...RAF.outer('meteor', 0.09), ...RAF.inner('meteor', 0.09), ...RAF.belly('micaem'), ...RAF.tip],
    strike: [...mid('scalp', 0.89, -0.7), ...RAF.inner('hammer', 0.13), ...RAF.outer('bomb', 0.14), ...RAF.tip],
    as: [...mid('am39', 0.98, -0.7), ...RAF.inner('micaem', 0.08), ...RAF.tip],
  },
  su33: {
    aa: [...FLK.inner('r27er', 0.13), ...mid('r27er', 1.5, -0.9), ...mid('r27er', 1.6, -5.75), ...FLK.mid('r27et', 0.13), ...FLK.out('r73', 0.09), ...FLK.tip],
    bomb: [...FLK.mid('bomb', 0.14), ...FLK.inner('bomb', 0.14), ...mid('bomb', 1.49, -1.0), ...mid('bomb', 1.58, -5.75), ...FLK.tip],
    rkt: [...FLK.mid('pod', 0.2), ...FLK.inner('pod', 0.2), ...FLK.tip],
  },
  mig29k: {
    aa: [...MIG.mid('r77', 0.1), ...MIG.inner('r77', 0.1), ...MIG.outer('r73', 0.09)],
    as: [...MIG.inner('kh35', 0.21), ...MIG.outer('r73', 0.09)],
    asx: [...MIG.inner('kh31a', 0.18), ...MIG.mid('r77', 0.1), ...MIG.outer('r73', 0.09)],
    sead: [...MIG.inner('kh31p', 0.18), ...MIG.mid('r77', 0.1), ...MIG.outer('r73', 0.09)],
    strike: [...MIG.mid('bomb', 0.14), ...MIG.inner('bomb', 0.14), ...MIG.outer('r73', 0.09)],
  },
  su25: {
    cas: [...S25.b('pod', 0.2), ...S25.c('pod', 0.2), ...S25.tip],
    pgm: [...S25.a('kh29', 0.2), ...S25.b('kh25', 0.14), ...S25.c('bomb', 0.14), ...block('vikhr', 4.3, 1.575, -1.1, 2, 2, 0.17, 0), ...S25.tip],
    heavy: [...S25.a('pod', 0.2), ...S25.b('pod', 0.2), ...S25.c('pod', 0.2), ...S25.d('pod', 0.2), ...S25.tip],
    area: [...S25.d('bomb', 0.14), ...S25.c('bomb', 0.14), ...S25.b('bomb', 0.14), ...S25.a('bomb', 0.14), ...S25.tip],
  },
  ka52: {
    at: [...block('vikhr', 1.62, 1.715, 0.45, 3, 2, 0.17, 0), ...IGLA52],
    ataka: [...block('ataka', 1.62, 1.715, 0.45, 2, 2, 0.17, 0), ...IGLA52],
    rkt: [...two('pod', 1.62, 1.7, 0.45), ...IGLA52],
    as: two('kh35', 1.62, 1.69, 0.45),
    strike: [...two('kh38', 1.62, 1.74, 0.45), ...IGLA52],
  },
  ka27: {
    as: K27('kh35', 0.21),
    asw: two('fish', 0.23, 0.92, -0.86, 0, 1),
    at: [...block('vikhr', 1.9, 1.235, 0.1, 3, 2, 0.17, 1.5), ...IGLA27],
    ataka: [...block('ataka', 1.9, 1.235, 0.1, 2, 2, 0.17, 1.5), ...IGLA27],
    rkt: [...K27('pod', 0.2), ...IGLA27],
    strike: [...K27('kh38', 0.16), ...IGLA27],
  },
  sh60: { as: two('penguin', 1.98, 0.9, 2.87), asw: two('fish', 1.98, 0.88, 2.87) },
  nh90: { as: two('anl', 1.8, 0.6, 3.1), asw: two('fish', 1.8, 0.6, 3.1) },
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
