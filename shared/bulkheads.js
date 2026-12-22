/**
 * Her watertight subdivision: where every bulkhead in her stands, and what is
 * in each space between two of them.
 *
 * The damage model counts her in five lengths and her upperworks (SECTIONS in
 * sim.js), and five is a tally, not a ship: a Fletcher had fourteen watertight
 * bulkheads and a battleship better than twenty. So each of those lengths is
 * divided again here by the bulkheads she would really have been built with --
 * spaced for her size, a collision bulkhead behind her stem and an after peak
 * bulkhead before her counter, and none of them through the middle of a
 * barbette -- and the spaces are named for what is in them: her magazines are
 * where her turrets are.
 *
 * Everything reads this one list: the sea (stepFlooding), the damage board,
 * and the bulkheads standing inside the model. Heights and distances are
 * metres in her model's frame, z forward of amidships.
 */

/** The fore and aft ends of the lengths she is counted in, as sim.js has them (a test holds the two together). */
const LENGTHS = [
  ['bow', 0.60, 1], ['fwd', 0.20, 0.60], ['mid', -0.20, 0.20], ['aft', -0.62, -0.20], ['stern', -1, -0.62],
];
/** Where the collision bulkhead and the after peak bulkhead stand, as fractions of her half-length. */
const COLLISION = 0.87;
const AFTER_PEAK = -0.92;
/** Under this length (metres) she is a boat, with a bulkhead between her lengths and no more. */
const BOAT = 50;

/** How far apart her bulkheads stand, about, in metres. */
export function bulkheadSpacing(cls) {
  return Math.max(4.5, 6.2 + 0.026 * cls.hull.length);
}

/** How much of her full section she has at a station: she fines away toward her ends. */
function fullness(t) {
  const e = Math.max(0, (Math.abs(t) - 0.5) / 0.5);
  return Math.max(0.2, 1 - 0.8 * e * e);
}

/** What drives her, for what her machinery spaces are called. */
function plant(cls, id) {
  if (['nimitz', 'ford', 'cdg', 'nakhimov'].includes(id)) return 'nuclear';
  if (['evarts', 'spee', 'scheer', 'grafspee'].includes(id)) return 'diesel';
  if (['burke', 'ticonderoga', 'slava', 'guangzhou'].includes(id)) return 'turbine';
  if (cls.type === 'AK') return 'cargo';
  if (cls.hull.length < 40) return 'motor';
  return 'steam';
}

const cache = new WeakMap();

/**
 * Her compartments, bow to stern, and the bulkheads between them:
 *
 *   cells  `{ i, sec, z0, z1, zc, share, name, tag }` -- `z0` aft, `z1`
 *          forward; `share` is how much of its length's water it holds;
 *   heads  `{ i, z, t, a, b, kind }` -- the bulkhead between cells `a`
 *          (forward of it) and `b`; `kind` 'collision', 'peak' or 'main';
 *   by     the cells of each length, by its key.
 */
export function compartmentsOf(cls) {
  let C = cache.get(cls);
  if (!C) { C = lay(cls); cache.set(cls, C); }
  return C;
}

function lay(cls) {
  const L = cls.hull.length;
  const half = L / 2;
  const small = L < BOAT || cls.monster;
  const want = bulkheadSpacing(cls);
  // Her barbettes and trunks: a bulkhead comes up to one, it does not go
  // through the middle of it.
  const big = (cls.gun?.caliber || 0) >= 100;
  const barbettes = (cls.turrets || []).filter((t) => big && Math.abs(t.x || 0) < cls.hull.beam * 0.2)
    .map((t) => ({ z: t.z, r: Math.min(want * 0.42, cls.hull.beam * 0.17) }));
  const clear = (z, lo, hi) => {
    for (const b of barbettes) {
      if (Math.abs(z - b.z) >= b.r) continue;
      const ways = [b.z + b.r, b.z - b.r].sort((p, q) => Math.abs(p - z) - Math.abs(q - z));
      z = ways.find((w) => w > lo && w < hi && !barbettes.some((o) => o !== b && Math.abs(w - o.z) < o.r * 0.98)) ?? null;
      break;
    }
    return z;
  };
  const cells = [];
  const by = {};
  for (const [sec, from, to] of LENGTHS) {
    const zLo = from * half, zHi = to * half;
    const fixed = [];
    if (!small && sec === 'bow') fixed.push(COLLISION * half);
    if (!small && sec === 'stern') fixed.push(AFTER_PEAK * half);
    const ends = [zLo, ...fixed, zHi].sort((a, b) => a - b);
    const cuts = [zLo];
    for (let e = 0; e + 1 < ends.length; e++) {
      const a = ends[e], b = ends[e + 1];
      // The peaks are one space each, whatever their length.
      const peak = (sec === 'bow' && fixed.length && e === ends.length - 2) || (sec === 'stern' && fixed.length && e === 0);
      const n = small || peak ? 1 : Math.max(1, Math.round((b - a) / want));
      for (let k = 1; k < n; k++) {
        const z = clear(a + ((b - a) * k) / n, a, b);
        const least = want * 0.4;
        if (z !== null && z - cuts[cuts.length - 1] >= least && b - z >= least) cuts.push(z);
      }
      cuts.push(b);
    }
    // Forward first, as a ship's compartments are lettered.
    by[sec] = [];
    let total = 0;
    const own = [];
    for (let k = cuts.length - 2; k >= 0; k--) {
      const z0 = cuts[k], z1 = cuts[k + 1];
      const v = (z1 - z0) * fullness((z0 + z1) / 2 / half);
      total += v;
      own.push({ i: 0, sec, z0, z1, zc: (z0 + z1) / 2, share: v, name: '', tag: '' });
    }
    for (const c of own) {
      c.share /= total;
      c.i = cells.length;
      by[sec].push(c.i);
      cells.push(c);
    }
  }
  name(cls, cells, big, half);
  const heads = [];
  for (let i = 0; i + 1 < cells.length; i++) {
    const z = cells[i].z0;
    heads.push({
      i, z, t: z / half, a: i, b: i + 1,
      kind: !small && i === 0 ? 'collision' : !small && i === cells.length - 2 ? 'peak' : 'main',
    });
  }
  return { cells, heads, by, half };
}

/** What is in each space. */
function name(cls, cells, big, half) {
  const id = cls.id;
  const put = (c, n) => { if (!c.name) c.name = n; };
  const LETTERS = 'ABCDEFGHJKLMNPQRSTUVWXYZ';
  cells.forEach((c, i) => { c.tag = LETTERS[i] || `Z${i - LETTERS.length + 2}`; });
  put(cells[0], 'Forepeak');
  put(cells[cells.length - 1], 'After peak');
  if (cls.dive) {
    // A boat's own order of spaces, from her bow tubes aft.
    const run = [['bow', 'Forward torpedo room'], ['fwd', 'Forward battery'], ['mid', 'Control room'], ['aft', 'Engine room'], ['stern', 'Motor room']];
    for (const [sec, n] of run) cells.filter((c) => c.sec === sec).forEach((c, k) => put(c, sec === 'mid' && k > 0 ? 'After battery' : n));
  }
  if (cells.length <= 5) {
    const plain = { bow: 'Bow', fwd: 'Fore hold', mid: cls.type === 'LC' ? 'Well' : 'Midships', aft: 'Engine room', stern: 'Steering' };
    for (const c of cells) c.name = plain[c.sec];
    return;
  }
  // The space her rudder heads come up into.
  const steer = cells.filter((c) => c.sec === 'stern' && !c.name)
    .sort((a, b) => Math.abs(a.zc + half * 0.85) - Math.abs(b.zc + half * 0.85))[0];
  if (steer) steer.name = 'Steering gear';
  // Under each of her heavy guns, its magazine and shell room.
  if (big && !cls.dive) {
    for (const t of cls.turrets || []) {
      const c = cells.find((q) => t.z >= q.z0 && t.z < q.z1);
      if (!c || c.name) continue;
      const n = String(t.name || '').trim();
      c.name = !n ? 'Magazine' : /^No/i.test(n) ? `${n} magazine` : /\d/.test(n) ? `Mount ${n} magazine` : `${n} turret magazine`;
    }
  }
  const P = plant(cls, id);
  if (cls.planes?.group && cls.type === 'CV') {
    const f = cells.filter((c) => c.sec === 'fwd' && !c.name);
    const a = cells.filter((c) => c.sec === 'aft' && !c.name);
    if (f.length) { f[Math.floor(f.length / 2)].name = 'Forward bomb magazine'; }
    if (f.length > 2) f[0].name = 'Aviation petrol';
    if (a.length) a[a.length >> 1].name = 'After bomb magazine';
    if (a.length > 2) a[a.length - 1].name = 'Torpedo warheads';
  }
  // Her machinery: boilers forward and engines abaft them, amidships and as
  // far beyond as there is no magazine in the way.
  const mach = cells.filter((c) => !c.name && (c.sec === 'mid'
    || (P !== 'cargo' && ((c.sec === 'fwd' && c.z0 < half * 0.27) || (c.sec === 'aft' && c.z1 > -half * 0.32)))));
  const nb = Math.ceil(mach.length * 0.55);
  mach.forEach((c, k) => {
    if (P === 'cargo') c.name = k === mach.length - 1 ? 'Engine room' : k === mach.length - 2 ? 'Boiler room' : 'Cargo hold';
    else if (P === 'motor' || P === 'diesel') c.name = 'Diesel engine room';
    else if (P === 'nuclear') c.name = k === 0 || k === nb ? 'Reactor room' : k < nb ? 'Auxiliary machinery' : 'Engine room';
    else if (P === 'turbine') c.name = k % 2 ? 'Auxiliary machinery' : 'Gas turbine room';
    else c.name = k < nb ? 'Boiler room' : 'Engine room';
  });
  for (const c of cells) {
    put(c, P === 'cargo' && (c.sec === 'fwd' || c.sec === 'aft') ? 'Cargo hold'
      : c.sec === 'bow' ? 'Bow stores'
        : c.sec === 'fwd' ? (cls.type === 'CV' ? 'Forward stores' : 'Plot and stores')
          : c.sec === 'aft' ? 'Shaft alley' : 'After stores');
  }
  // Two or more of a kind are numbered from forward, as they were aboard.
  const n = {};
  for (const c of cells) n[c.name] = (n[c.name] || 0) + 1;
  const k = {};
  for (const c of cells) {
    if (n[c.name] < 2) continue;
    k[c.name] = (k[c.name] || 0) + 1;
    c.number = k[c.name];
  }
  for (const c of cells) if (c.number) { c.name = `${c.name} ${c.number}`; delete c.number; }
}

/** Which space a point this far forward of amidships is in, held to one length of her if `sec` is given. */
export function cellAt(cls, z, sec = null) {
  const C = compartmentsOf(cls);
  const of = sec && C.by[sec];
  const from = of ? of[0] : 0, to = of ? of[of.length - 1] : C.cells.length - 1;
  for (let i = from; i < to; i++) if (z >= C.cells[i].z0) return i;
  return to;
}

/**
 * The spaces of hers worth watching -- magazines, shell rooms, machinery,
 * steering -- as boxes to draw: `t0`/`t1` stations in fractions of her
 * half-length, `lo`/`hi` heights in fractions of her depth, `k` the length of
 * her each is in and `cell` its compartment.
 */
export function roomsOf(cls) {
  const C = compartmentsOf(cls);
  const out = [];
  const put = (c, name, lo, hi) => {
    // A pace inside the bulkheads at either end of it.
    const in_ = Math.min(0.4, (c.z1 - c.z0) * 0.06);
    out.push({ name, k: c.sec, cell: c.i, t0: (c.z0 + in_) / C.half, t1: (c.z1 - in_) / C.half, lo, hi });
  };
  for (const c of C.cells) {
    if (/magazine|warheads/i.test(c.name)) {
      put(c, c.name, 0, 0.34);
      if (/magazine/.test(c.name) && !/bomb/.test(c.name)) put(c, c.name.replace(/magazine/, 'shell room'), 0.34, 0.58);
    } else if (/boiler|engine|reactor|turbine|machinery|motor/i.test(c.name)) put(c, c.name, 0, 0.6);
    else if (/steering/i.test(c.name)) put(c, c.name, 0, 0.42);
    else if (/petrol|control room|battery|torpedo room/i.test(c.name)) put(c, c.name, 0, 0.5);
  }
  return out;
}
