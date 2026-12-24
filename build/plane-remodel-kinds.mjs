// Each new aeroplane model for build/plane-remodel.mjs: her glb, which way it
// faces, her real span, which piece each face goes to, and what the script
// adds to her (legs, fittings, the structure inside her) and the
// measurements her module reads -- the same keys the old sculpts' data had,
// so nothing that draws, flies, folds or breaks her has to change.
const hyp = Math.hypot;
const inBox = (c, lo, hi) => c[0] >= lo[0] && c[0] <= hi[0] && c[1] >= lo[1] && c[1] <= hi[1] && c[2] >= lo[2] && c[2] <= hi[2];
export const KINDS = {};

/** The tags every module reads alike (see the old sources' TAG). */
export const TAG = { skin: 0, cowl: 1, glass: 2, blade: 3, spinner: 4, leg: 5, tyre: 6, metal: 7, door: 8, wing: 9, tip: 10 };

/**
 * The airframe sorted the way every sculpt was: her airscrew ahead of
 * `prop.z` and within `prop.r` of its hub; her tail abaft `tail`; her wings
 * outboard of `root` (and under `wingTop`, so nothing of her fuselage goes),
 * cut again at `fold`; glass where `glass` says; and whatever a kind picks out
 * first in `own` (a gun, a store, a leg). Each returns [piece, tag].
 */
function sorter(cfg) {
  return (ctx) => {
    if (cfg.drop && cfg.drop(ctx)) return null;
    if (cfg.own) {
      const r = cfg.own(ctx);
      if (r !== undefined) return r;
    }
    const [x, y, z] = ctx.c;
    const ax = Math.abs(x);
    const P = cfg.prop;
    if (z > P.z && hyp(x - P.hub[0], y - P.hub[1]) < P.r) {
      return ['prop', hyp(x - P.hub[0], y - P.hub[1]) < (P.spinner || 0.25) ? TAG.spinner : TAG.blade];
    }
    const glass = cfg.glass && cfg.glass(ctx);
    if (z < cfg.tail) return ['tail', glass ? TAG.glass : ax > (cfg.finW || 0.3) ? TAG.wing : TAG.skin];
    if (glass) return ['body', TAG.glass];
    if (ax > cfg.root && y < cfg.wingTop(ax, z) && z > cfg.wingZ[0] && z < cfg.wingZ[1]) {
      const side = x > 0 ? 'R' : 'L';
      return [(ax > cfg.fold ? 'wingOut' : 'wingIn') + side, TAG.wing];
    }
    return ['body', z > (cfg.cowl ?? 99) ? TAG.cowl : TAG.skin];
  };
}

/** Where her fuselage's middle is at z: halfway between her top and bottom on her centreline. */
function midAt(api, z, segs = ['body', 'tail']) {
  const hs = api.heights(api.triList(segs), 0.001, z);
  return hs.length >= 2 ? [0, (hs[0] + hs[hs.length - 1]) / 2] : null;
}

/**
 * The structure inside an airframe sorted by `sorter`: ribs and spars in each
 * wing panel, formers down her fuselage (one hard against each break), her
 * engine and firewall, and fuel tanks where `tanks` puts them.
 */
function insides(api, cfg) {
  const { root, fold, span } = cfg;
  const tip = span / 2 - 0.25;
  for (const s of [-1, 1]) {
    const side = s > 0 ? 'R' : 'L';
    api.wingFrame({ seg: 'wingIn' + side, x0: s * (root + 0.02), x1: s * (fold - 0.01), step: cfg.ribStep || 0.42, zLimit: cfg.ribZ });
    api.wingFrame({ seg: 'wingOut' + side, x0: s * (fold + 0.01), x1: s * tip, step: cfg.ribStep || 0.42, zLimit: cfg.ribZ });
  }
  const zs = (cfg.frames || []).concat([cfg.tail + 0.025]);
  for (const z of zs) { const m = midAt(api, z); if (m) api.formers({ seg: 'body', from: ['body'], zs: [z], mid: m }); }
  for (const z of [cfg.tail - 0.025].concat(cfg.tailFrames || [])) { const m = midAt(api, z); if (m) api.formers({ seg: 'tail', from: ['tail'], zs: [z], mid: m }); }
  if (cfg.engine) api.engine({ seg: 'body', from: ['body'], ...cfg.engine, mid: [0, cfg.engine.y] });
  for (const t of cfg.tanks || []) api.tank(t.seg, t.c, t.h);
}

/** Where a vertical line at (x, z) leaves the bottom of her wing. */
function under(api, segs, x, z) {
  const hs = api.heights(api.triList(segs), x, z);
  return hs.length ? hs[0] : null;
}

/**
 * The tilt that puts her main wheels and her tail wheel on the deck at once:
 * `m` and `t` the bottoms of each, in her level frame.
 */
function threePoint(m, t) { return Math.atan2(t[1] - m[1], m[2] - t[2]); }

/**
 * The muzzle of a gun laid aft: the middle of its barrels' after ends (the
 * points of the piece within 4 cm of its aftmost), about its pivot.
 */
function muzzleOf(api, seg, at, dir = -1) {
  const g = api.GEO[seg];
  let end = Infinity * -dir;
  for (let i = 2; i < g.P.length; i += 3) end = dir < 0 ? Math.min(end, g.P[i]) : Math.max(end, g.P[i]);
  let n = 0;
  const m = [0, 0, 0];
  for (let i = 0; i < g.P.length; i += 3) if (Math.abs(g.P[i + 2] - end) < 0.04) { m[0] += g.P[i]; m[1] += g.P[i + 1]; m[2] += g.P[i + 2]; n++; }
  return m.map((v, k) => Math.round((v / n - at[k]) * 1000) / 1000);
}

/**
 * A gunner's gun brought down level, laid aft along -z about its pivot, the
 * way the game lays it (its pitch is put on it in the air: see game.js's
 * rearGun). The model may draw it raised.
 */
function layAft(api, seg, at = null, back = 0.15) {
  const g = api.GEO[seg];
  let end = Infinity, front = -Infinity;
  for (let i = 2; i < g.P.length; i += 3) { end = Math.min(end, g.P[i]); front = Math.max(front, g.P[i]); }
  // Her barrels' line: y against z over their after 0.6 m, least squares.
  let n = 0, sz = 0, sy = 0, szz = 0, szy = 0;
  for (let i = 0; i < g.P.length; i += 3) {
    const z = g.P[i + 2], y = g.P[i + 1];
    if (z > end + 0.6) continue;
    n++; sz += z; sy += y; szz += z * z; szy += z * y;
  }
  const k = (n * szy - sz * sy) / (n * szz - sz * sz);
  const e = Math.atan(-k);
  // Its pivot, unless given: on the barrels' line, `back` abaft the front of
  // the mounting (where its trunnions are).
  if (!at) { const z = front - back; at = [0, (sy - k * sz) / n + k * z, z]; }
  const c = Math.cos(-e), s = Math.sin(-e);
  const rot = (p, o) => { const y = p[1] - o[1], z = p[2] - o[2]; return [p[0], o[1] + y * c - z * s, o[2] + y * s + z * c]; };
  api.shift(seg, (p) => rot(p, at));
  if (g.N) for (let i = 0; i < g.N.length; i += 3) { const n = rot([g.N[i], g.N[i + 1], g.N[i + 2]], [0, 0, 0]); g.N[i + 1] = n[1]; g.N[i + 2] = n[2]; }
  console.log(seg, 'drawn raised', (e * 180 / Math.PI).toFixed(1), 'deg; laid level about', at.map((v) => v.toFixed(3)).join(' '));
  return at;
}

/** The lowest point of a piece, in her level frame. */
function lowest(api, seg) {
  const g = api.GEO[seg];
  let best = null;
  for (let i = 0; i < g.P.length; i += 3) if (!best || g.P[i + 1] < best[1]) best = [g.P[i], g.P[i + 1], g.P[i + 2]];
  return best;
}

// ---------------------------------------------------------------------------
// SBD-5 Dauntless: the owner's upload, "Douglas SBD-5" by KOG_THORNS (CC BY).
// Drawn in her own picture, the 1943-44 tri-colour. Low-poly and flying: her
// legs are up, she carries no bombs and the model has no trapeze, so her legs,
// trapeze, racks and the placeholders the game's bomb is fitted to are the old
// sculpt's, stood where this model's wells and wing put them. Her twin
// thirties and her two cowl fifties are the model's own.
// ---------------------------------------------------------------------------
{
  const cfg = {
    span: 12.66, root: 0.78, fold: 2.3, tail: -2.58 - 0.35, wingZ: [-1.7, 3.3],
    wingTop: (ax) => (ax > 1.0 ? 9 : 1.5),
    prop: { z: 4.07, hub: [0, 1.61], r: 1.75, spinner: 0.2 },
    cowl: 3.0,
    // The twin thirties, the mounting they swing on and the barrels, from the
    // ring aft and up.
    gunBox: [[-0.3, 2.24, -1.15], [0.3, 3.05, 0.1]],
    frames: [-1.6, -0.9, 0.2, 1.25, 2.5],
    tailFrames: [-3.5],
    engine: { y: 1.61, z0: 3.1, z1: 3.9, r: 0.6, rows: 1, per: 9 },
  };
  KINDS.dauntless = {
    src: 'douglas_sbd-5balanced-compressed.glb', out: 'dauntless', span: cfg.span, dz: -0.35,
    cuts: [['x', -2.3], ['x', -0.78], ['x', 0.78], ['x', 2.3], ['z', -2.93]],
    credit: '"Douglas SBD-5" (https://skfb.ly/oU77E) by KOG_THORNS, CC BY 4.0.',
    isGlass: () => false,
    piece: sorter({
      ...cfg,
      own: (ctx) => {
        const b = ctx.comp;
        // The gun's ring stays with her; everything on it turns.
        if (b.n < 300 && inBox(b.c, ...cfg.gunBox) && !(b.n === 16 && b.hi[0] - b.lo[0] > 0.6)) return ['gun', TAG.metal];
        return undefined;
      },
      glass: () => false,
    }),
    build(api) {
      const L = api.LEGS.dauntless;
      const old = L.meta;
      // The old sculpt's level frame: the same tilt, so her legs and her
      // trapeze stand as they stood.
      const tilt0 = old.tilt;
      const c0 = Math.cos(tilt0), s0 = Math.sin(tilt0);
      // Old own-frame point back to the old level frame (about the deck).
      const lvl = (p) => { const y = p[1] + old.ground, z = p[2] - old.dz; return [p[0], y * c0 - z * s0, y * s0 + z * c0]; };
      const wing = ['wingInL', 'wingInR'];
      // Her legs hinge under her wing over her wells, as the old ones did.
      const hinges = {};
      for (const [k, s] of [['gearL', -1], ['gearR', 1]]) {
        const x = s * 1.66, z = 2.3;
        const y = under(api, wing, x, z) ?? 0.92;
        hinges[k] = [x, y + 0.04, z];
        // The sculpt's legs were for a shallower belly: their struts drawn
        // out 20 cm, so her thousand-pounder clears the deck as it did.
        const ext = 0.2;
        api.borrowLeg(k, L.pieces[k], hinges[k], (p, n) => (n ? p : [p[0], p[1] < -0.5 ? p[1] - ext : p[1] * (1 + ext / 0.5), p[2]]));
      }
      // The trapeze and its bomb, hung under her belly where the old ones
      // were against her wing: the old offsets from her wing's underside.
      const oldTrap = lvl(old.trapeze.at);
      const belly = under(api, ['body'], 0, 1.1) ?? 0.95;
      // Her bomb's nose under her wing's leading edge, as on the SBD.
      hinges.trapeze = [0, belly + 0.18, oldTrap[2] + 0.45];
      hinges.store = hinges.trapeze;
      api.borrowLeg('trapeze', L.pieces.trapeze, hinges.trapeze);
      api.borrowLeg('store', L.pieces.store, hinges.store);
      {
        // The bomb's top a hand under her belly, the trapeze up with it.
        const g = api.GEO.store;
        let top = -Infinity, lo = Infinity, hi = -Infinity;
        for (let i = 0; i < g.P.length; i += 3) { top = Math.max(top, g.P[i + 1]); lo = Math.min(lo, g.P[i + 2]); hi = Math.max(hi, g.P[i + 2]); }
        let under0 = Infinity;
        for (let z = lo; z <= hi; z += 0.1) { const y = under(api, ['body'], 0, z); if (y !== null) under0 = Math.min(under0, y); }
        const dy = under0 - 0.015 - top;
        console.log('store', 'top', top.toFixed(3), 'belly', under0.toFixed(3), 'raised', dy.toFixed(3));
        for (const k of ['trapeze', 'store']) api.shift(k, (p) => [p[0], p[1] + dy, p[2]]);
        hinges.trapeze = [0, hinges.trapeze[1] + dy, hinges.trapeze[2]];
        hinges.store = hinges.trapeze;
      }
      for (const [k, s] of [['bombL', -1], ['bombR', 1]]) {
        const ob = lvl(old[k].at);
        const y = under(api, ['wingOutL', 'wingOutR'], s * 3.3, ob[2]) ?? 0.95;
        hinges[k] = [s * 3.3, y - 0.2, ob[2]];
        api.borrowLeg(k, L.pieces[k], hinges[k]);
      }
      // The racks under her outer wings and the lugs under her belly are
      // welded into those pieces, in the old own frame: brought into this
      // level frame and stood on this wing.
      const rackDrop = (k, s) => {
        const o = api.oldPiece(L.pieces[k]);
        let top = -Infinity, cx = 0, cz = 0;
        for (let i = 0; i < o.P.length; i += 3) { const p = lvl([o.P[i], o.P[i + 1], o.P[i + 2]]); top = Math.max(top, p[1]); cx += p[0]; cz += p[2]; }
        cx /= o.P.length / 3; cz /= o.P.length / 3;
        const y = under(api, ['wingOut' + (s > 0 ? 'R' : 'L')], cx, cz) ?? top;
        return y - top + 0.01;
      };
      for (const [k, seg, s] of [['rackL', 'wingOutL', -1], ['rackR', 'wingOutR', 1]]) {
        const dy = rackDrop(k, s);
        api.borrowLeg(seg, L.pieces[k], [0, 0, 0], (p, n) => (n ? lvl0n(p) : api.V3.add(lvl(p), [0, dy, 0])));
      }
      function lvl0n(n) { return [n[0], n[1] * c0 - n[2] * s0, n[1] * s0 + n[2] * c0]; }
      {
        const o = api.oldPiece(L.pieces.lugs);
        let top = -Infinity;
        for (let i = 0; i < o.P.length; i += 3) top = Math.max(top, lvl([o.P[i], o.P[i + 1], o.P[i + 2]])[1]);
        api.borrowLeg('body', L.pieces.lugs, [0, 0, 0], (p, n) => (n ? lvl0n(p) : api.V3.add(lvl(p), [0, belly - top + 0.02, -0.0])));
      }
      // The gun's pivot: the middle of the ring it swings on.
      hinges.prop = [0, cfg.prop.hub[1], 4.15];
      // The gun on its trunnions, laid level; the muzzles: the after ends of
      // her barrels, about it.
      hinges.gun = layAft(api, 'gun');
      const muz = muzzleOf(api, 'gun', hinges.gun);
      muz[0] = 0;
      // Her greenhouse is frames only in the model: glazed.
      api.glaze({ z0: 0.12, z1: 1.95, sill: 2.55, inset: 0.035 });
      insides(api, cfg);
      // Her centre-section tanks, between the spars either side of her.
      for (const s of [-1, 1]) {
        const x = s * 1.35, z = 1.6;
        const lo = under(api, wing, x, z), hs = api.heights(api.triList(wing), x, z);
        if (hs.length >= 2) api.tank('wingIn' + (s > 0 ? 'R' : 'L'), [x, (lo + hs[hs.length - 1]) / 2, z], [0.42, (hs[hs.length - 1] - lo) * 0.36, 0.55]);
      }
      // Three points on the deck: her main wheels and her tail wheel.
      const mw = lowest(api, 'gearR');
      const tw = lowest(api, 'tail');
      const tilt = threePoint(mw, tw);
      console.log('tilt', tilt.toFixed(4), 'old', tilt0.toFixed(4));
      return {
        tilt, hinges,
        level: new Set(['prop', 'gearL', 'gearR', 'gun', 'trapeze', 'store', 'bombL', 'bombR']),
        ground: ['gearL', 'gearR'],
        budget: { body: 9000, tail: 1600, wingInL: 1400, wingInR: 1400, wingOutL: 1600, wingOutR: 1600, prop: 600, gun: 900 },
        lod: { lod: ['body', 'tail', 'wingInL', 'wingInR', 'prop', 'gearL', 'gearR'], lodOutL: ['wingOutL'], lodOutR: ['wingOutR'] },
        lodTris: 2400,
        colours: { 2: 0x3a4d5a, 5: 0xc9ccc8, 6: 0x1c1c1c, 7: 0x5b5f63, 8: 0x6e7a52, 11: 0x4d5a48, 12: 0xb09a3a },
        meta: ({ F, tilt: t, ground, hinge, r3 }) => {
          const tp = (p) => r3(F(p));
          return {
            span: cfg.span, tilt: t, ground, dz: 0,
            cy: Math.round(F([0, 1.6, 0])[1] * 100) / 100,
            prop: hinge('prop'), propR: 1.66,
            gearL: { at: hinge('gearL'), axis: 'z', up: old.gearL.up, tuck: old.gearL.tuck },
            gearR: { at: hinge('gearR'), axis: 'z', up: old.gearR.up, tuck: old.gearR.tuck },
            trapeze: { at: hinge('trapeze'), axis: 'x', open: old.trapeze.open },
            store: { at: hinge('store'), axis: 'x', open: old.store.open, len: old.store.len, r: old.store.r },
            bombL: { at: hinge('bombL'), len: old.bombL.len, r: old.bombL.r },
            bombR: { at: hinge('bombR'), len: old.bombR.len, r: old.bombR.r },
            // The barrels' ends, about the pivot, as the model lays them.
            gun: { at: hinge('gun'), muzzle: muz },
            // The gunner's eye, over the middle of his ring.
            eye: tp([0, 3.0, 0.45]),
            // Her two fifties, in the top of her cowling: their muzzles.
            guns: [tp([-0.095, 2.3, 4.42]), tp([0.095, 2.3, 4.42])],
            breaks: {
              tail: tp([0, 1.6, cfg.tail]),
              wingInL: tp([-cfg.root, 1.15, 1.6]), wingInR: tp([cfg.root, 1.15, 1.6]),
              wingOutL: tp([-cfg.fold, 1.15, 1.6]), wingOutR: tp([cfg.fold, 1.15, 1.6]),
              prop: hinge('prop'),
            },
            exhaust: [tp([-0.6, 1.75, 3.3]), tp([0.6, 1.75, 3.3])],
            tips: [tp([-6.25, 1.42, 1.0]), tp([6.25, 1.42, 1.0])],
          };
        },
      };
    },
  };
}

// ---------------------------------------------------------------------------
// A6M Zero: the owner's upload, "A6M Zero Low Poly" by Waroxed (CC BY), an
// A6M2 of the Akagi's air group (AI-154) in her own picture. Drawn flying, so
// her legs are the old sculpt's, stood where her wing puts them; her aerial
// (a flat ribbon) is off, its mast kept. Her pieces are written in her own
// frame, sitting on her wheels, as zeroModel.js has always read them.
// ---------------------------------------------------------------------------
{
  const cfg = {
    span: 12.0, root: 0.9, fold: 3.45, tail: -2.3, wingZ: [-1.6, 3.2],
    wingTop: (ax) => (ax > 0.75 ? 9 : 1.35),
    prop: { z: 4.0, hub: [0, 1.45], r: 1.6, spinner: 0.28 },
    cowl: 3.0,
    frames: [-1.3, 0.1, 1.2, 2.4],
    tailFrames: [-3.2, -4.0],
    engine: { y: 1.45, z0: 3.15, z1: 3.85, r: 0.52, rows: 1, per: 14 },
    ribStep: 0.4,
    // Her wing's chord at the root, without the fillets fore and aft of it.
    ribZ: [0.3, 2.65],
  };
  KINDS.zero = {
    src: 'a6m_zero_low_polybalanced-compressed.glb', out: 'zero', span: cfg.span,
    credit: '"A6M Zero Low Poly" (https://skfb.ly/pzLFD) by Waroxed, CC BY 4.0.',
    cuts: [['x', -cfg.fold], ['x', -cfg.root], ['x', cfg.root], ['x', cfg.fold], ['z', cfg.tail]],
    // Her aerial: a ribbon from mast to fin.
    drop: (ctx) => ctx.comp.n <= 4 && ctx.comp.hi[2] - ctx.comp.lo[2] > 2,
    isGlass: () => false,
    // Her canopy: the faces over her cockpit sill, in their own picture of
    // glass and frames, but shining as glass.
    // Told by where they lie in her picture.
    piece: sorter({ ...cfg, glass: (ctx) => {
      const uv = ctx.uv;
      if (!uv) return false;
      const [u, v] = [uv[0] * 1024, uv[1] * 1024];
      return (u > 435 && u < 645 && v > 432 && v < 502) || (u > 33 && u < 107 && v > 518 && v < 728);
    } }),
    build(api) {
      const L = api.LEGS.zero;
      const old = L.meta;
      const wing = ['wingInL', 'wingInR'];
      // Her wing's leading edge at x, read off her.
      const leAt = (x) => {
        let le = -Infinity;
        for (const tri of api.triList(wing)) {
          for (let k = 0; k < 3; k++) {
            const a = tri[k], b = tri[(k + 1) % 3];
            if ((a[0] - x) * (b[0] - x) > 0 || a[0] === b[0]) continue;
            const f = (x - a[0]) / (b[0] - a[0]);
            le = Math.max(le, a[2] + (b[2] - a[2]) * f);
          }
        }
        return le;
      };
      const hinges = {};
      // The old legs, about their hinges, in her old sitting attitude, turned
      // into this level frame for a tilt; the tilt is the one that then puts
      // her main wheels and her tail wheel on the deck together.
      const legs = (tilt) => {
        const c = Math.cos(tilt), sn = Math.sin(tilt);
        const lv = (o) => [o[0], o[1] * c - o[2] * sn, o[1] * sn + o[2] * c];
        for (const k of ['gearL', 'gearR', 'gearT']) delete api.GEO[k];
        for (const [k, s] of [['gearL', -1], ['gearR', 1]]) {
          const x = s * 1.8;
          const z = leAt(x) - 0.42;
          hinges[k] = [x, (under(api, wing, x, z) ?? 0.85) + 0.03, z];
          const at = old[k].at;
          api.borrowLeg(k, L.pieces[k], hinges[k], (p, n) => lv(n ? p : [p[0] - at[0], p[1] - at[1], p[2] - at[2]]));
        }
        // Her tail wheel, under her sternpost.
        const zt = -3.95;
        hinges.gearT = [0, (under(api, ['tail'], 0, zt) ?? 1.2) + 0.03, zt];
        const at = old.gearT.at;
        api.borrowLeg('gearT', L.pieces.gearT, hinges.gearT, (p, n) => lv(n ? p : [p[0] - at[0], p[1] - at[1], p[2] - at[2]]));
        return threePoint(lowest(api, 'gearR'), lowest(api, 'gearT'));
      };
      let tilt = 0.2;
      for (let i = 0; i < 3; i++) tilt = legs(tilt);
      console.log('tilt', tilt.toFixed(4));
      hinges.prop = [0, cfg.prop.hub[1], 4.18];
      insides(api, cfg);
      // Her wing tanks, either side of her, between the spars.
      for (const s of [-1, 1]) {
        const x = s * 1.6, z = 1.45;
        const hs = api.heights(api.triList(wing), x, z);
        if (hs.length >= 2) api.tank('wingIn' + (s > 0 ? 'R' : 'L'), [x, (hs[0] + hs[hs.length - 1]) / 2, z], [0.35, (hs[hs.length - 1] - hs[0]) * 0.26, 0.3]);
      }
      // Her two 7.7s fire through troughs in the top of her cowling, her two
      // 20 mm from her wings (their barrels the model's own: muzzles at their
      // ends).
      const cowlTop = Math.max(...api.heights(api.triList(['body']), 0.14, 3.25));
      return {
        tilt, hinges,
        level: new Set(),
        ground: ['gearL', 'gearR'],
        budget: {},
        lod: { lod: ['body', 'tail', 'wingInL', 'wingInR', 'wingOutL', 'wingOutR', 'prop', 'gearL', 'gearR', 'gearT'] },
        lodTris: 500,
        colours: { 5: 0x8b9089, 6: 0x1b1b1b, 7: 0x3a3b3d, 8: 0xb9b8a8 },
        meta: ({ F, hinge, r3 }) => {
          const tp = (p) => r3(F(p));
          return {
            remodel: true, span: cfg.span,
            prop: hinge('prop'), propR: 1.5,
            gearL: { at: hinge('gearL'), axis: 'z', up: 1.62, tuck: 0, slide: 0 },
            gearR: { at: hinge('gearR'), axis: 'z', up: -1.62, tuck: 0, slide: 0 },
            gearT: { at: hinge('gearT'), axis: 'x', up: 1.5, tuck: -0.05, slide: 0 },
            guns: [tp([-0.14, cowlTop - 0.06, 3.3]), tp([0.14, cowlTop - 0.06, 3.3]), tp([-1.945, 1.225, 3.12]), tp([1.945, 1.225, 3.12])],
            breaks: {
              tail: tp([0, 1.5, cfg.tail]),
              wingInL: tp([-cfg.root, 1.0, 0.6]), wingInR: tp([cfg.root, 1.0, 0.6]),
              wingOutL: tp([-cfg.fold, 1.1, 0.6]), wingOutR: tp([cfg.fold, 1.1, 0.6]),
              prop: hinge('prop'),
            },
            exhaust: [tp([-0.55, 1.35, 3.05]), tp([0.55, 1.35, 3.05])],
            tips: [tp([-5.9, 1.45, 0.4]), tp([5.9, 1.45, 0.4])],
          };
        },
      };
    },
  };
}

/**
 * Paints a rectangle of a picture (RGBA, `size` square; x0, y0, x1, y1 as
 * fractions of it) over with the rows just above it, mirrored, so the mottle
 * around carries on through: a marking that was never on her taken off.
 */
function paintOut(data, size, [x0, y0, x1, y1]) {
  const X0 = Math.floor(x0 * size), X1 = Math.ceil(x1 * size), Y0 = Math.floor(y0 * size), Y1 = Math.ceil(y1 * size);
  for (let y = Y0; y < Y1; y++) {
    const src = Math.max(0, Y0 - 1 - (y - Y0));
    for (let x = X0; x < X1; x++) for (let c = 0; c < 4; c++) data[(y * size + x) * 4 + c] = data[(src * size + x) * 4 + c];
  }
}

// ---------------------------------------------------------------------------
// Bf 109: the owner's upload, "messershmit Bf-109" by adamero33susuwu33 (CC
// BY), an F-2 in her own picture (the yellow nose of the Eastern Front), at
// her real size but for the carrier T's longer wing. Her legs are her own, drawn down. The modern German flag the
// picture puts on her fin is painted out; her aerial wire and the flat
// discs drawn for a turning airscrew are off.
// ---------------------------------------------------------------------------
{
  const cfg = {
    span: 9.92, root: 0.5, fold: 2.4, tail: -2.85, wingZ: [-0.6, 2.9],
    wingTop: (ax) => (ax > 0.62 ? 9 : 1.45),
    prop: { z: 3.7, hub: [0, 1.6], r: 1.5, spinner: 0.32 },
    cowl: 1.95,
    frames: [-2.0, -1.0, 0.0, 1.0, 1.9],
    tailFrames: [-3.6],
    engine: { y: 1.6, z0: 2.0, z1: 3.55, r: 0.38, vee: true },
    ribStep: 0.36,
    ribZ: [0.25, 2.7],
  };
  const isGear = (b) => b.n < 6000 && Math.abs(b.c[0]) > 0.35 && Math.abs(b.c[0]) < 0.98 && b.c[1] < 1.3 && b.c[2] > 1.45 && b.c[2] < 2.2;
  KINDS.bf109 = {
    src: 'messershmit_bf-109.glb', out: 'bf109', span: cfg.span, nose: '+x',
    // The carrier T's wing: 0.58 m more each side, out past her cannon.
    stretch: { from: 2.45, span: 11.08 },
    // Drawn sitting on her wheels (her rig in its bind pose): levelled.
    pitch: 0.298,
    credit: '"messershmit Bf-109" (https://skfb.ly/oNUIw) by adamero33susuwu33, CC BY 4.0.',
    cuts: [['x', -cfg.fold], ['x', -cfg.root], ['x', cfg.root], ['x', cfg.fold], ['z', cfg.tail]],
    drop: (ctx) => {
      const b = ctx.comp;
      // The flat discs of a turning airscrew.
      if (ctx.mat === 0) return true;
      // Her aerial wire and its lead-in.
      return b.n <= 40 && Math.abs(b.c[0]) < 0.06 && b.lo[1] > 2.4 && (b.hi[2] - b.lo[2] > 0.5 || b.hi[1] - b.lo[1] > 0.5);
    },
    isGlass: (mi) => mi === 2,
    patch: (data, size, mi) => {
      if (mi !== 1) return;
      // The black-red-gold flags on her fin, both sides.
      paintOut(data, size, [0.738, 0.252, 0.775, 0.285]);
      paintOut(data, size, [0.738, 0.532, 0.775, 0.566]);
      // Her mottle is drawn near navy blue; RLM 74/75 are greys with only a
      // cast of blue-green. Blue pixels are taken most of the way to grey.
      for (let i = 0; i < data.length; i += 4) {
        const r = data[i], g = data[i + 1], b = data[i + 2];
        if (b <= r + 6 || b <= g) continue;
        const l = 0.3 * r + 0.59 * g + 0.11 * b, k = 0.72;
        data[i] = r + (l * 1.02 - r) * k; data[i + 1] = g + (l * 1.04 - g) * k; data[i + 2] = b + (l * 1.08 - b) * k;
      }
    },
    piece: sorter({
      ...cfg,
      own: (ctx) => {
        if (isGear(ctx.comp)) return [ctx.c[0] < 0 ? 'gearL' : 'gearR', ctx.comp.n > 4000 ? TAG.tyre : TAG.leg];
        return undefined;
      },
      glass: (ctx) => ctx.mat === 2,
    }),
    build(api) {
      // Each leg's pivot: the top of its oleo, against her wing.
      const hinges = {};
      for (const k of ['gearL', 'gearR']) {
        const g = api.GEO[k];
        let top = null;
        for (let i = 0; i < g.P.length; i += 3) if (!top || g.P[i + 1] > top[1]) top = [g.P[i], g.P[i + 1], g.P[i + 2]];
        hinges[k] = top;
      }
      hinges.prop = [0, cfg.prop.hub[1], 3.87];
      insides(api, cfg);
      // Her fuel: the L-shaped tank under and behind her seat.
      api.tank('body', [0, 1.42, 0.0], [0.28, 0.2, 0.32]);
      const tilt = threePoint(lowest(api, 'gearR'), lowest(api, 'tail'));
      console.log('tilt', tilt.toFixed(4));
      const cowlTop = Math.max(...api.heights(api.triList(['body']), 0.12, 2.75));
      return {
        tilt, hinges,
        level: new Set(['prop', 'gearL', 'gearR']),
        ground: ['gearL', 'gearR'],
        budget: { body: 14000, tail: 3000, wingInL: 2500, wingInR: 2500, wingOutL: 2500, wingOutR: 2500, prop: 1500, gearL: 1800, gearR: 1800 },
        lod: { lod: ['body', 'tail', 'wingInL', 'wingInR', 'prop', 'gearL', 'gearR'], lodOutL: ['wingOutL'], lodOutR: ['wingOutR'] },
        lodTris: 2200,
        colours: { 2: 0x1d3a4c },
        meta: ({ F, tilt: t, ground, hinge, r3 }) => {
          const tp = (p) => r3(F(p));
          return {
            remodel: true, span: 11.08, tilt: t, ground, dz: 0,
            cy: Math.round(F([0, 1.6, 0])[1] * 100) / 100,
            prop: hinge('prop'), propR: 1.33,
            gearL: { at: hinge('gearL'), axis: 'z', up: -1.32, tuck: 0.05 },
            gearR: { at: hinge('gearR'), axis: 'z', up: 1.32, tuck: 0.05 },
            // Two MG 17 over her engine, firing through the troughs in the
            // top of her cowling; an MG FF in each wing, where the model's
            // barrels are.
            guns: [tp([-0.12, cowlTop - 0.04, 2.75]), tp([0.12, cowlTop - 0.04, 2.75]), tp([-2.35, 1.435, 2.56]), tp([2.35, 1.435, 2.56])],
            foldL: { at: tp([-cfg.fold, 1.45, 1.2]) }, foldR: { at: tp([cfg.fold, 1.45, 1.2]) },
            breaks: {
              tail: tp([0, 1.9, cfg.tail]),
              wingInL: tp([-cfg.root, 1.3, 1.3]), wingInR: tp([cfg.root, 1.3, 1.3]),
              wingOutL: tp([-cfg.fold, 1.4, 1.2]), wingOutR: tp([cfg.fold, 1.4, 1.2]),
              prop: hinge('prop'),
            },
            exhaust: [tp([-0.3, 1.5, 2.96]), tp([0.3, 1.5, 2.96])],
            tips: [tp([-5.48, 1.62, 1.2]), tp([5.48, 1.62, 1.2])],
          };
        },
      };
    },
  };
}

// ---------------------------------------------------------------------------
// Ju 87: the owner's upload, KojfDiscord's War Thunder Ju 87 D-5, for both
// carrier Stukas (the C dive bomber and the D torpedo bomber are one
// aeroplane). None of the model's pictures are used (their markings and
// stencils are the game's); she is painted in the shader in Trägergruppe
// 186's greens over blue (ju87Model.js), the marks placed off `marks`. Her
// aerial wire, two stray decal faces and the game's damage skeleton are off. Drawn at the D-5's
// 15 m span, her outer panels are drawn in to the C's and D-1's 13.8 m. Her
// SC 500 on its swinging yoke, the SC 250 on the rack under each outer wing
// and the gunner's twin MG 81Z are the model's own; the D's torpedo and
// its crutch are the old sculpt's.
// ---------------------------------------------------------------------------
{
  // The model's metres to her level frame (wheels on y = 0, her length
  // centred on z = 0): +2.319 up, +1.891 forward.
  const cfg = {
    span: 13.8, root: 0.62, fold: 1.7, tail: -2.35, wingZ: [-0.7, 3.4],
    wingTop: () => 9,
    prop: { z: 4.98, hub: [0, 2.319], r: 1.8, spinner: 0.36 },
    cowl: 99,
    frames: [-1.6, -0.75, 0.55, 1.75, 2.9],
    tailFrames: [-3.4],
    engine: { y: 2.38, z0: 3.15, z1: 4.85, r: 0.42, vee: true },
    ribStep: 0.4,
    ribZ: [0.0, 3.0],
  };
  const NODE = { skeleton: 4, wire: 2, decal: 3, gun: [5, 6, 7], rack: 15, bombR: 16, bombL: 17, store: 18, glass: 14, wheels: 23 };
  KINDS.ju87 = {
    src: 'Ju87-balanced-compressed.glb', out: 'ju87', span: 15.06, texture: false,
    stretch: { from: 4.75, span: cfg.span },
    credit: '"Ju 87 D-5 (Custom Payload 1#) (War Thunder)" by KojfDiscord, CC BY 4.0.',
    cuts: [['x', -cfg.fold], ['x', -cfg.root], ['x', cfg.root], ['x', cfg.fold], ['z', cfg.tail]],
    // The game's damage skeleton (her spars, ribs and frames as a cage
    // inside her) is a War Thunder thing: off, and her own insides laid.
    drop: (ctx) => ctx.ni === NODE.wire || ctx.ni === NODE.decal || ctx.ni === NODE.skeleton,
    isGlass: (mi) => mi === 2,
    piece: sorter({
      ...cfg,
      own: (ctx) => {
        const b = ctx.comp, [x, y, z] = ctx.c, ax = Math.abs(x);
        if (NODE.gun.includes(ctx.ni)) return ['gun', TAG.metal];
        // Her airscrew is the spinner and blades (node 8 ahead of the
        // cowling); her cowling's lip, ahead of the same line, stays hers.
        if (z > cfg.prop.z) return ctx.ni === 8 ? ['prop', hyp(x, y - cfg.prop.hub[1]) < cfg.prop.spinner ? TAG.spinner : TAG.blade] : ['body', TAG.skin];
        if (ctx.ni === NODE.store) return ['store', 12];
        if (ctx.ni === NODE.bombR) return ['bombR', 12];
        if (ctx.ni === NODE.bombL) return ['bombL', 12];
        if (ctx.ni === NODE.rack) return [x > 0 ? 'rackR' : 'rackL', TAG.door];
        if (ctx.ni === NODE.glass && ax < 0.5) return ['body', TAG.glass];
        // Her trousered legs and the wheels in their spats go with her inner
        // panels; her tail wheel with her tail.
        // (by the whole piece each face is in, so their tops meet her wing
        // along the model's own seam)
        const bx = Math.abs(b.c[0]);
        if (bx > 1.05 && bx < 1.75 && b.c[1] < 1.45 && b.c[2] > 1.0 && b.c[2] < 3.1 && b.hi[1] < 2.0) {
          return [x > 0 ? 'legR' : 'legL', ctx.ni === NODE.wheels && y < 0.5 ? TAG.tyre : TAG.leg];
        }
        if (ctx.ni === NODE.wheels && z < -2.5) return ['tail', y < 0.25 ? TAG.tyre : TAG.metal];
        // Her exhaust stubs.
        if (ctx.ni === 12 && ax > 0.36 && ax < 0.6 && z > 3.3) return ['body', TAG.metal];
        // Her dive brakes: the slatted bar under each outer wing, laid flat
        // along her chord; it turns about its own length, square to the air.
        if (b.n < 400 && b.hi[0] - b.lo[0] > 1.5 && Math.abs(b.c[0]) > 2 && Math.abs(b.c[0]) < 3.5 && b.hi[1] < 2.0 && b.hi[2] - b.lo[2] < 0.3) {
          return [b.c[0] > 0 ? 'brakeR' : 'brakeL', 8];
        }
        // What hangs under and behind her wing (flaps, hinges, pitot, the
        // brake bars) is held aside while her ribs are measured.
        if (ax > cfg.root && y < cfg.wingTop(ax, z) && z > cfg.wingZ[0] && z < cfg.wingZ[1] && (ctx.ni === 11 || b.n < 700)) {
          return [x > 0 ? 'bitsR' : 'bitsL', TAG.wing];
        }
        return undefined;
      },
    }),
    build(api) {
      const L = api.LEGS.ju87;
      const old = L.meta;
      const c0 = Math.cos(old.tilt), s0 = Math.sin(old.tilt);
      const lvl = (p) => { const y = p[1] + old.ground, z = p[2] - old.dz; return [p[0], y * c0 - z * s0, y * s0 + z * c0]; };
      const lvlN = (n) => [n[0], n[1] * c0 - n[2] * s0, n[1] * s0 + n[2] * c0];
      const hinges = { prop: [0, cfg.prop.hub[1], 5.0] };
      const mid = (seg) => { const b = api.boxOf(seg); return b.lo.map((v, k) => (v + b.hi[k]) / 2); };
      // Each bomb about its own middle (written about it by writeOut).
      for (const k of ['store', 'bombL', 'bombR']) hinges[k] = mid(k);
      // The D's torpedo under her keel, its top a hand under her belly, and
      // its crutch, both as the old sculpt hung them.
      const belly = under(api, ['body'], 0, 1.0) ?? 1.3;
      const of = lvl(old.fish.at);
      hinges.fish = [0, belly - 0.06 - old.fish.r, 0.75];
      const d = [hinges.fish[0] - of[0], hinges.fish[1] - of[1], hinges.fish[2] - of[2]];
      api.borrowLeg('fish', L.pieces.fish, hinges.fish);
      api.borrowLeg('crutch', L.pieces.crutch, [0, 0, 0], (p, n) => (n ? lvlN(p) : api.V3.add(lvl(p), d)));
      // The gunner's twin MG 81Z, laid level and aft about its pivot.
      hinges.gun = layAft(api, 'gun');
      const muz = muzzleOf(api, 'gun', hinges.gun);
      muz[0] = 0;
      // Each brake bar's middle, and the line along it (inboard to outboard).
      const brakes = {};
      for (const k of ['brakeL', 'brakeR']) {
        const g = api.GEO[k];
        if (!g || !g.T.length) throw new Error(`no ${k}`);
        let lo = null, hi = null;
        const m = [0, 0, 0];
        for (let i = 0; i < g.P.length; i += 3) {
          const q = [g.P[i], g.P[i + 1], g.P[i + 2]];
          for (let a = 0; a < 3; a++) m[a] += q[a] / (g.P.length / 3);
          if (!lo || q[0] < lo[0]) lo = q;
          if (!hi || q[0] > hi[0]) hi = q;
        }
        const d = [hi[0] - lo[0], hi[1] - lo[1], hi[2] - lo[2]];
        const l = Math.hypot(...d);
        brakes[k] = { at: m, axis: d.map((v) => v / l) };
        // Its slats are single sheets: given their other face.
        const nv = g.P.length / 3, nt = g.T.length;
        for (let i = 0; i < nv; i++) {
          g.P.push(g.P[i * 3] - g.N[i * 3] * 0.005, g.P[i * 3 + 1] - g.N[i * 3 + 1] * 0.005, g.P[i * 3 + 2] - g.N[i * 3 + 2] * 0.005);
          g.N.push(-g.N[i * 3], -g.N[i * 3 + 1], -g.N[i * 3 + 2]);
          g.U.push(g.U[i * 2], g.U[i * 2 + 1]); g.G.push(g.G[i]); g.K.push(g.K[i]);
        }
        for (let t = 0; t < nt; t += 3) g.T.push(nv + g.T[t], nv + g.T[t + 2], nv + g.T[t + 1]);
      }
      insides(api, cfg);
      // Her legs go with her inner panels, once their ribs are in.
      for (const s of ['L', 'R']) {
        api.move('leg' + s, 'wingIn' + s, () => true);
        api.move('bits' + s, 'wingIn' + s, (c) => Math.abs(c[0]) <= cfg.fold);
        api.move('bits' + s, 'wingOut' + s, () => true);
      }
      // Her fuel: a tank in each inner wing between the spars, outboard of
      // her legs.
      for (const s of [-1, 1]) {
        const seg = 'wingOut' + (s > 0 ? 'R' : 'L');
        const x = s * 2.35, z = 1.45;
        const hs = api.heights(api.triList([seg]), x, z);
        if (hs.length >= 2) api.tank(seg, [x, (hs[0] + hs[hs.length - 1]) / 2, z], [0.3, (hs[hs.length - 1] - hs[0]) * 0.22, 0.4]);
      }
      const tilt = threePoint(lowest(api, 'wingInR'), lowest(api, 'tail'));
      console.log('tilt', tilt.toFixed(4), 'old', old.tilt.toFixed(4));
      const cowlTop = Math.max(...api.heights(api.triList(['body']), 0.0, 4.2));
      console.log('belly', belly.toFixed(3), 'cowl top', cowlTop.toFixed(3));
      return {
        tilt, hinges,
        level: new Set(['prop', 'gun', 'store', 'bombL', 'bombR', 'fish']),
        ground: ['wingInL', 'wingInR'],
        budget: { body: 16000, tail: 3000, wingInL: 3000, wingInR: 3000, wingOutL: 4000, wingOutR: 4000, prop: 1500, gun: 1400, store: 600, bombL: 500, bombR: 500, rackL: 2400, rackR: 2400 },
        lod: { lod: ['body', 'tail', 'wingInL', 'wingInR', 'prop'], lodOutL: ['wingOutL'], lodOutR: ['wingOutR'] },
        lodTris: 2600,
        // Thousands of small loose pieces (bolts, hinges, the gun's every
        // part): pruned where they thin to nothing.
        prune: true, cutLock: true, err: 0.002, errs: { gun: 0.015, store: 0.01, bombL: 0.01, bombR: 0.01, rackL: 0.002, rackR: 0.002 }, lodErr: 0.06,
        meta: ({ F, FN, tilt: t, ground, hinge, r3, boxOf }) => {
          const tp = (p) => r3(F(p));
          const kneeTop = (x) => { const hs = api.heights(api.triList([x < 0 ? 'wingInL' : 'wingInR']), x * 0.99, 1.0); return hs.length ? hs[hs.length - 1] : 2.0; };
          return {
            remodel: true, span: cfg.span, tilt: t, ground, dz: 0,
            cy: Math.round(F([0, 2.3, 0])[1] * 100) / 100,
            prop: hinge('prop'), propR: 1.7,
            store: { at: hinge('store'), len: old.store.len, r: old.store.r },
            bombL: { at: hinge('bombL'), len: old.bombL.len, r: old.bombL.r },
            bombR: { at: hinge('bombR'), len: old.bombR.len, r: old.bombR.r },
            fish: { at: hinge('fish'), len: old.fish.len, r: old.fish.r },
            gun: { at: hinge('gun'), muzzle: muz },
            // The dive brakes, each about the middle of its bar, turning about
            // its length (her own frame): -1.45 stands it square to the air.
            brakeL: { at: tp(brakes.brakeL.at), axis: r3(FN(brakes.brakeL.axis)), open: -1.45 },
            brakeR: { at: tp(brakes.brakeR.at), axis: r3(FN(brakes.brakeR.axis)), open: -1.45 },
            // An MG 17 in each wing, just outboard of her legs: the model's
            // barrels' ends.
            guns: [tp([-1.935, 1.88, 2.66]), tp([1.935, 1.88, 2.66])],
            foldL: { at: tp([-cfg.fold, kneeTop(-cfg.fold), 0.3]) },
            foldR: { at: tp([cfg.fold, kneeTop(cfg.fold), 0.3]) },
            breaks: {
              tail: tp([0, 2.5, cfg.tail]),
              wingInL: tp([-cfg.root, 1.9, 1.3]), wingInR: tp([cfg.root, 1.9, 1.3]),
              wingOutL: tp([-cfg.fold, 1.9, 1.3]), wingOutR: tp([cfg.fold, 1.9, 1.3]),
              prop: hinge('prop'),
            },
            exhaust: [tp([-0.5, 2.2, 4.0]), tp([0.5, 2.2, 4.0])],
            tips: [tp([-6.8, 2.5, 1.2]), tp([6.8, 2.5, 1.2])],
            // Where the shader lays her crosses, in her level frame: on each
            // wing [out, along, size], on her sides [along, up, size].
            marks: { wing: [5.0, 1.15, 0.62], side: [-1.25, 2.45, 0.46], leg: [1.0, 1.8, 1.72] },
          };
        },
      };
    },
  };
}

// ---------------------------------------------------------------------------
// F6F Hellcat: the owner's upload, KojfDiscord's War Thunder F6F-5N. None of
// the model's pictures are used (their markings and stencils are the game's),
// nor its decal sheet, aerial wire or anything else of the game's; she is
// painted in the shader in the 1943 tri-colour (hellcatModel.js), her stars
// placed off `marks`. Drawn flying, with her legs folded away inside her wing
// and her tail wheel in her tail: they are her own, swung down here about
// their pivots to stand on the deck, and fold back to just where the model
// stows them (`axis`, `up` in her meta; `stow` keeps them drawn folded, as
// their doors close her wells). Her engine, her two 20 mm and four fifties
// and the radar pod on her starboard wing are the model's own.
// ---------------------------------------------------------------------------
{
  // The model's metres to her level frame: scaled to her 13.06 m span, her
  // lowest airscrew tip on y = 0, her length centred on z = 0.
  const S = 13.06 / 13.3, OY = 2.083, OZ = 2.048;
  const M = (x, y, z) => [x * S, (y + OY) * S, (z + OZ) * S];
  const cfg = {
    span: 13.06, root: 0.86, fold: 2.25, tail: -2.6, wingZ: [-0.3, 3.8],
    wingTop: () => 9,
    prop: { z: 99, hub: [0, 1.967], r: 2.1, spinner: 0.2 },
    cowl: 99,
    frames: [-1.9, -0.9, 0.05, 1.45, 2.6],
    tailFrames: [-3.4, -4.2],
    ribStep: 0.4,
    ribZ: [0.0, 2.95],
  };
  const NODE = { engine: 2, lamps: [3, 4, 6], wire: 5, main: [7, 8, 9, 10, 11], decals: 12, glass: 13 };
  // Her legs as the model stows them: each main leg's pivot and wheel, and
  // the box (model metres, port side) that holds everything of it.
  const MAIN = { pivot: [1.505, -0.487, 0.23], wheel: [1.548, -0.37, -1.21], lo: [1.1, -0.66, -1.7], hi: [2.3, -0.2, 0.34] };
  const TAILW = { pivot: [0, -0.3, -5.7], wheel: [0, -0.407, -6.0], lo: [-0.15, -0.56, -6.2], hi: [0.15, -0.2, -5.55] };
  const within = (b, lo, hi) => {
    const [l, h] = [M(...lo), M(...hi)];
    return b.lo[0] >= l[0] && b.hi[0] <= h[0] && b.lo[1] >= l[1] && b.hi[1] <= h[1] && b.lo[2] >= l[2] && b.hi[2] <= h[2];
  };
  const mirror = (lo, hi) => [[-hi[0], lo[1], lo[2]], [-lo[0], hi[1], hi[2]]];
  KINDS.hellcat = {
    src: 'f6fhellcat-balanced-compressed.glb', out: 'hellcat', span: cfg.span, texture: false,
    credit: '"F6F-5N Hellcat (War Thunder)" by KojfDiscord, CC BY 4.0.',
    cuts: [['x', -cfg.fold], ['x', -cfg.root], ['x', cfg.root], ['x', cfg.fold], ['z', cfg.tail]],
    // Her decal sheet (stencils, numbers, insignia: the game's) and her
    // aerial wire.
    drop: (ctx) => ctx.ni === NODE.wire || ctx.ni === NODE.decals,
    isGlass: (mi) => mi === 1 || mi === 5,
    piece: sorter({
      ...cfg,
      own: (ctx) => {
        const b = ctx.comp, [x, y, z] = ctx.c, ax = Math.abs(x);
        // Her airscrew: the spinner and three blades ahead of her cowling.
        if (ctx.ni === 7 && b.lo[2] > M(0, 0, 2.3)[2]) {
          const r = hyp(x, y - cfg.prop.hub[1]);
          return ['prop', r < cfg.prop.spinner ? TAG.spinner : r > 1.78 ? TAG.tip : TAG.blade];
        }
        if (ctx.ni === NODE.engine) return ['body', TAG.cowl];
        if (ctx.ni === NODE.glass || NODE.lamps.includes(ctx.ni)) return [ax < 1 ? 'body' : x > 0 ? 'wingOutR' : 'wingOutL', TAG.glass];
        // Her legs and their doors, folded away under her wing.
        if (b.n < 1000 && NODE.main.includes(ctx.ni) && ctx.ni !== 9) {
          for (const [k, [lo, hi], w] of [['gearR', [MAIN.lo, MAIN.hi], MAIN.wheel], ['gearL', mirror(MAIN.lo, MAIN.hi), [-MAIN.wheel[0], MAIN.wheel[1], MAIN.wheel[2]]]]) {
            if (!within(b, lo, hi)) continue;
            // Her tyre: round the wheel's middle, out past its hub (the
            // wheel lies flat, its axle upright).
            const c = M(...w), r = hyp(x - c[0], z - c[2]);
            return [k, r > 0.35 * S && r < 0.45 * S && Math.abs(y - c[1]) < 0.2 ? TAG.tyre : TAG.leg];
          }
          if (within(b, TAILW.lo, TAILW.hi) && b.hi[1] < M(0, -0.2, 0)[1]) {
            const c = M(...TAILW.wheel), r = hyp(y - c[1], z - c[2]);
            return ['gearT', r > 0.09 && r < 0.16 && Math.abs(x) < 0.07 ? TAG.tyre : TAG.leg];
          }
        }
        return undefined;
      },
    }),
    build(api) {
      const hinges = { prop: [0, cfg.prop.hub[1], M(0, 0, 2.6)[2]] };
      // Each leg swung down about its pivot: the turn that takes it from as
      // stowed (`dr` along the leg, `ar` its axle) to standing (`de`, `ae`),
      // and back up again on the deck's call.
      const norm = (v) => { const l = hyp(...v); return v.map((c) => c / l); };
      const cross = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]];
      const dot = (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2];
      const frame = (d, a) => { d = norm(d); a = norm(a.map((c, k) => c - d[k] * dot(a, d))); return [d, a, cross(d, a)]; };
      // Rows: R = E * F^T, so R f_i = e_i.
      const turnOf = (F, E) => [0, 1, 2].map((r) => [0, 1, 2].map((c) => E[0][r] * F[0][c] + E[1][r] * F[1][c] + E[2][r] * F[2][c]));
      const mul = (R, v) => R.map((row) => dot(row, v));
      const swing = (seg, pivot, dr, ar, de, ae) => {
        const R = turnOf(frame(dr, ar), frame(de, ae));
        const g = api.GEO[seg];
        for (let i = 0; i < g.P.length; i += 3) {
          const p = mul(R, [g.P[i] - pivot[0], g.P[i + 1] - pivot[1], g.P[i + 2] - pivot[2]]);
          g.P[i] = p[0] + pivot[0]; g.P[i + 1] = p[1] + pivot[1]; g.P[i + 2] = p[2] + pivot[2];
          const n = mul(R, [g.N[i], g.N[i + 1], g.N[i + 2]]);
          g.N[i] = n[0]; g.N[i + 1] = n[1]; g.N[i + 2] = n[2];
        }
        // Back up: the inverse turn, as an axis and an angle.
        const tr = R[0][0] + R[1][1] + R[2][2];
        const ang = Math.acos(Math.max(-1, Math.min(1, (tr - 1) / 2)));
        const axis = norm([R[2][1] - R[1][2], R[0][2] - R[2][0], R[1][0] - R[0][1]]);
        console.log(seg, 'swung down', (ang * 180 / Math.PI).toFixed(1), 'deg about', axis.map((v) => v.toFixed(3)).join(' '));
        return { axis, up: -ang, R };
      };
      const legs = {};
      // A wheel's middle (about the pivot) and half its width, off the
      // points of her tyre as it stands.
      const tyreOf = (seg, pv) => {
        const g = api.GEO[seg], lo = [Infinity, Infinity, Infinity], hi = [-Infinity, -Infinity, -Infinity];
        for (let i = 0; i < g.G.length; i++) {
          if (g.G[i] !== TAG.tyre) continue;
          for (let a = 0; a < 3; a++) { lo[a] = Math.min(lo[a], g.P[i * 3 + a]); hi[a] = Math.max(hi[a], g.P[i * 3 + a]); }
        }
        return { c: lo.map((v, a) => (v + hi[a]) / 2 - pv[a]), w: (hi[0] - lo[0]) / 2 + 0.005 };
      };
      for (const s of [-1, 1]) {
        const k = s > 0 ? 'gearR' : 'gearL';
        const pv = M(s * MAIN.pivot[0], MAIN.pivot[1], MAIN.pivot[2]);
        const wh = M(s * MAIN.wheel[0], MAIN.wheel[1], MAIN.wheel[2]);
        hinges[k] = pv;
        // Stowed: along her chord, the wheel flat, its leg door under it.
        // Down: raked a little out and ahead, the axle across her, the door
        // outboard.
        legs[k] = swing(k, pv, wh.map((v, i) => v - pv[i]), [0, 1, 0], [s * 0.13, -1, 0.05], [-s, 0, 0]);
        // Her wheel's middle about the pivot, standing: the shader lays her
        // tyre round it (her wheels' sides are fans of long faces).
        legs[k].wheel = { ...tyreOf(k, pv), hub: 0.27 * S, out: 0.45 * S, w: 0.155 * S };
      }
      {
        const pv = M(...TAILW.pivot), wh = M(...TAILW.wheel);
        hinges.gearT = pv;
        legs.gearT = swing('gearT', pv, wh.map((v, i) => v - pv[i]), [1, 0, 0], [0, -1, -0.3], [1, 0, 0]);
        legs.gearT.wheel = { ...tyreOf('gearT', pv), hub: 0.085, out: 0.16 };
      }
      insides(api, cfg);
      // Her main tank under the cockpit floor, and the two in her wing's
      // centre section either side, ahead of her wells.
      api.tank('body', M(0, -0.55, -1.25), [0.34, 0.16, 0.42]);
      for (const s of [-1, 1]) {
        const c = M(s * 1.0, -0.35, 0.45);
        const hs = api.heights(api.triList(['wingInL', 'wingInR']), c[0], c[2]);
        if (hs.length >= 2) api.tank('wingIn' + (s > 0 ? 'R' : 'L'), [c[0], (hs[0] + hs[hs.length - 1]) / 2, c[2]], [0.12, (hs[hs.length - 1] - hs[0]) * 0.3, 0.3]);
      }
      const tilt = threePoint(lowest(api, 'gearR'), lowest(api, 'gearT'));
      console.log('tilt', tilt.toFixed(4));
      return {
        tilt, hinges,
        level: new Set(['prop', 'gearL', 'gearR', 'gearT']),
        ground: ['gearL', 'gearR'],
        budget: { body: 22000, tail: 4000, wingInL: 3000, wingInR: 3000, wingOutL: 4500, wingOutR: 4500, prop: 1500, gearL: 1500, gearR: 1500, gearT: 600 },
        lod: { lod: ['body', 'tail', 'wingInL', 'wingInR', 'prop'], lodGear: ['gearL', 'gearR', 'gearT'], lodOutL: ['wingOutL'], lodOutR: ['wingOutR'] },
        lodTris: 2600,
        prune: true, cutLock: true, err: 0.002, errs: { gearL: 0.004, gearR: 0.004, gearT: 0.004 }, lodErr: 0.06,
        meta: ({ F, FN, tilt: t, ground, hinge, r3 }) => {
          const tp = (p) => r3(F(p));
          const leg = (k) => ({ at: hinge(k), axis: r3(legs[k].axis), up: Math.round(legs[k].up * 1e4) / 1e4, tuck: 0, stow: true });
          // The guns' muzzles, the model's barrels' ends: a 20 mm inboard
          // and two fifties outboard of it in each outer panel.
          const guns = [[2.385, -0.322, 1.694], [2.581, -0.296, 0.715], [2.778, -0.275, 0.632]];
          return {
            remodel: true, span: cfg.span, tilt: t, ground, dz: 0,
            cy: Math.round(F([0, cfg.prop.hub[1], 0])[1] * 100) / 100,
            prop: hinge('prop'), propR: 1.96,
            gearL: leg('gearL'), gearR: leg('gearR'), gearT: leg('gearT'),
            // Each wheel about its leg's pivot (as the leg is drawn, down),
            // its axle across her: [middle, hub radius, tyre radius, half its width].
            wheels: ['gearL', 'gearR', 'gearT'].map((k) => { const w = legs[k].wheel; return [r3(w.c), r3([w.hub, w.out, w.w])]; }),
            guns: [...guns.map(([x, y, z]) => tp(M(-x, y, z))), ...guns.map(([x, y, z]) => tp(M(x, y, z)))].sort((a, b) => a[0] - b[0]),
            // Her sto-wing hinges along the top of her wing, by the rear spar.
            foldL: { at: tp(M(-cfg.fold / S, 0.15, -0.4)) }, foldR: { at: tp(M(cfg.fold / S, 0.15, -0.4)) },
            breaks: {
              tail: tp([0, cfg.prop.hub[1], cfg.tail]),
              wingInL: tp([-cfg.root, 1.75, 1.3]), wingInR: tp([cfg.root, 1.75, 1.3]),
              wingOutL: tp([-cfg.fold, 1.75, 1.3]), wingOutR: tp([cfg.fold, 1.75, 1.3]),
              prop: hinge('prop'),
            },
            exhaust: [tp(M(-0.76, 0.0, 1.2)), tp(M(0.76, 0.0, 1.2))],
            tips: [tp(M(-6.6, 0.2, -0.4)), tp(M(6.6, 0.2, -0.4))],
            // Where the shader lays her stars, in her level frame: on each
            // wing [out, along, size], on her sides [along, up, size]; and
            // the height over which her fin is intermediate blue.
            marks: { wing: [4.45, M(0, 0, -0.35)[2], 0.46], side: [M(0, 0, -3.6)[2], M(0, 0.12, 0)[1], 0.4], fin: M(0, 0.62, 0)[1], finZ: M(0, 0, -5.2)[2] },
          };
        },
      };
    },
  };
}

// ---------------------------------------------------------------------------
// TBD-1 Devastator: the owner's upload, "Douglas TBD-1 Devastator — 1512" by
// mgg8 (CC0), 6-T-12 of Torpedo Six in the spring of 1942, in her own
// pictures. Drawn on her wheels with her Mark 13 slung, her legs down and her
// gunner's thirty stowed: her legs fold back into the fairings under her
// wing, the torpedo drops, the thirty is laid aft on its pivot. Her aerial
// wire is off.
// ---------------------------------------------------------------------------
{
  const cfg = {
    span: 15.24, root: 0.75, fold: 3.69, tail: -2.97, wingZ: [-1.6, 3.4],
    wingTop: () => 9,
    prop: { z: 99, hub: [0, 0], r: 0 },
    cowl: 99,
    frames: [-2.2, -1.2, 0.2, 1.4, 2.6, 3.6],
    tailFrames: [-3.8],
    ribStep: 0.42,
    ribZ: [-1.35, 3.1],
  };
  // In the model's own metres: her airscrew's hub, each main leg's top and
  // wheel, the gunner's thirty as stowed, and her torpedo.
  const HUB = [0, 2.92, 5.07];
  const LEG = { top: [1.67, 1.70, 2.81], wheel: [1.80, 0.382, 2.866] };
  const inB = (p, lo, hi) => p[0] >= lo[0] && p[0] <= hi[0] && p[1] >= lo[1] && p[1] <= hi[1] && p[2] >= lo[2] && p[2] <= hi[2];
  KINDS.devastator = {
    src: 'douglas_tbd-1_devastator__1512-balanced-compressed.glb', out: 'devastator', span: cfg.span,
    // Drawn sitting on her wheels: her thrust line 11 deg up.
    pitch: 0.195,
    credit: '"Douglas TBD-1 Devastator — 1512" by mgg8, CC0 1.0.',
    cuts: [['x', -cfg.fold], ['x', -cfg.root], ['x', cfg.root], ['x', cfg.fold], ['z', cfg.tail]],
    // Her aerial wire, mast to fin, in long thin strips.
    drop: (ctx) => ctx.ni === 4 && ctx.ext[2] > 3 && ctx.ext[0] < 0.01,
    isGlass: (mi) => mi === 1,
    // Her three paint pictures (top, sides, under) at 1024; the palette
    // the fittings are coloured from and the glass need little.
    tileSize: (mi) => (mi >= 2 && mi <= 4 ? 1024 : mi === 0 || mi === 5 ? 256 : 64),
    piece: sorter({
      ...cfg,
      own: (ctx) => {
        const b = ctx.comp, m = ctx.m, ax = Math.abs(m[0]);
        const span = (a) => b.hi[a] - b.lo[a];
        if (ctx.ni === 6) return ['body', TAG.glass];
        if (ctx.ni !== 4) return undefined;
        // Her airscrew: the hub and three blades ahead of her cowling.
        const fromHub = hyp(m[0] - HUB[0], m[1] - HUB[1]);
        if ((m[2] > 4.84 || (m[2] > 4.5 && fromHub > 0.75)) && fromHub < 1.8 && b.n < 3000) {
          return ['prop', hyp(m[0], m[1] - HUB[1]) < 0.18 ? TAG.spinner : TAG.blade];
        }
        // Each main leg: the oleo and the wheel under the front of its
        // fairing (not the fairing, nor the brace back into it).
        if (ax > 1.5 && ax < 2.1 && m[1] < 1.76 && m[2] > 2.3 && m[2] < 3.35 && span(2) < 1.0) {
          return [m[0] > 0 ? 'gearR' : 'gearL', m[1] < 0.8 ? TAG.tyre : TAG.leg];
        }
        // Her torpedo, slung under her belly.
        if (ax < 0.32 && m[1] < 1.52 && m[2] > 0.0 && m[2] < 4.15 && b.n < 3000 && span(0) < 0.62 && span(2) < 4.3) return ['store', 12];
        // The gunner's thirty, stowed in the back of his cockpit.
        if (b.n < 100 && inB(m, [-0.13, 1.95, -0.75], [0.13, 2.4, -0.05])) return ['gun', TAG.metal];
        return undefined;
      },
    }),
    build(api) {
      const L = (p) => api.toLevel(p);
      const hinges = {};
      hinges.prop = L(HUB);
      for (const s of [-1, 1]) hinges[s > 0 ? 'gearR' : 'gearL'] = L([s * LEG.top[0], LEG.top[1], LEG.top[2]]);
      // The torpedo about its middle.
      { const b = api.boxOf('store'); hinges.store = b.lo.map((v, k) => (v + b.hi[k]) / 2); }
      hinges.gun = layAft(api, 'gun');
      const muz = muzzleOf(api, 'gun', hinges.gun);
      muz[0] = 0;
      insides(api, cfg);
      // Her fuel: a tank in her wing's centre section either side, under
      // the pilot.
      for (const s of [-1, 1]) {
        const c = L([s * 1.15, 1.2, 1.0]);
        const hs = api.heights(api.triList(['wingInL', 'wingInR']), c[0], c[2]);
        if (hs.length >= 2) api.tank('wingIn' + (s > 0 ? 'R' : 'L'), [c[0], (hs[0] + hs[hs.length - 1]) / 2, c[2]], [0.3, (hs[hs.length - 1] - hs[0]) * 0.3, 0.45]);
      }
      const tilt = threePoint(lowest(api, 'gearR'), lowest(api, 'tail'));
      console.log('tilt', tilt.toFixed(4));
      return {
        tilt, hinges,
        level: new Set(['prop', 'gearL', 'gearR', 'gun', 'store']),
        ground: ['gearL', 'gearR'],
        budget: { body: 20000, tail: 5000, wingInL: 4000, wingInR: 4000, wingOutL: 5000, wingOutR: 5000, prop: 1500, gearL: 1500, gearR: 1500, gun: 600, store: 1000 },
        lod: { lod: ['body', 'tail', 'wingInL', 'wingInR', 'prop', 'gearL', 'gearR', 'store'], lodOutL: ['wingOutL'], lodOutR: ['wingOutR'] },
        lodTris: 2600,
        prune: true, cutLock: true, err: 0.002, lodErr: 0.06,
        meta: ({ F, tilt: t, ground, hinge, r3 }) => {
          const tp = (p) => r3(F(p));
          const sb = api.boxOf('store');
          return {
            remodel: true, span: cfg.span, tilt: t, ground, dz: 0,
            cy: Math.round(F([0, hinges.prop[1], 0])[1] * 100) / 100,
            prop: hinge('prop'), propR: 1.6,
            gearL: { at: hinge('gearL'), axis: 'x', up: 1.45, tuck: -0.36 },
            gearR: { at: hinge('gearR'), axis: 'x', up: 1.45, tuck: -0.36 },
            store: { at: hinge('store'), len: Math.round((sb.hi[2] - sb.lo[2]) * 100) / 100, r: Math.round((sb.hi[0] - sb.lo[0]) * 50) / 100 },
            gun: { at: hinge('gun'), muzzle: muz },
            // Her one fixed thirty fires through her cowling, starboard of
            // her engine's top.
            guns: [tp(L([0.21, 3.1, 4.6]))],
            foldL: { at: tp(L([-3.7, 1.95, 0.2])) }, foldR: { at: tp(L([3.7, 1.95, 0.2])) },
            breaks: {
              tail: tp([0, hinges.prop[1] - 0.6, cfg.tail]),
              wingInL: tp(L([-cfg.root, 1.4, 1.0])), wingInR: tp(L([cfg.root, 1.4, 1.0])),
              wingOutL: tp(L([-cfg.fold, 1.6, 1.0])), wingOutR: tp(L([cfg.fold, 1.6, 1.0])),
              prop: hinge('prop'),
            },
            exhaust: [tp(L([-0.65, 2.45, 4.0])), tp(L([0.65, 2.45, 4.0]))],
            tips: [tp(L([-7.5, 2.0, 1.4])), tp(L([7.5, 2.0, 1.4]))],
          };
        },
      };
    },
  };
}

// ---------------------------------------------------------------------------
// F4U Corsair: the owner's upload, KojfDiscord's War Thunder F4U-1C. None of
// the model's pictures are used (their markings and stencils are the game's),
// nor anything else of the game's; she is painted in the shader
// (corsairModel.js): Glossy Sea Blue all over, the British Pacific Fleet's
// roundels, as the Illustrious's flew in 1945. Drawn flying, her legs folded
// back flat into her wing, each wheel turned to lie in it, and her tail wheel
// up in her tail: they are her own, swung down here about their pivots to
// stand on the deck, and fold back to where the model stows them. Her four
// 20 mm (the model's barrels) fire from their muzzles. Her outer panels fold
// up over her, as the Corsair's did, about a hinge outboard of her guns.
// ---------------------------------------------------------------------------
{
  // The model's metres to her level frame: scaled to her 12.49 m span, her
  // lowest airscrew tip on y = 0, her length centred on z = 0 (checked against
  // the pipeline's own frame in build()).
  const S = 12.49 / 12.48, OY = 1.05, OZ = 2.205;
  const M = (x, y, z) => [x * S, (y + OY) * S, (z + OZ) * S];
  const cfg = {
    span: 12.49, root: 0.72, fold: 3.05, tail: M(0, 0, -5.0)[2], wingZ: [M(0, 0, -2.6)[2], M(0, 0, 0.8)[2]],
    wingTop: () => 9,
    prop: { z: 99, hub: [0, M(0, 0, 0)[1]], r: 0 },
    cowl: 99,
    frames: [-4.5, -3.6, -2.6, -1.6, -0.6, 0.4].map((z) => M(0, 0, z)[2]),
    tailFrames: [-5.5, -6.2].map((z) => M(0, 0, z)[2]),
    ribStep: 0.4,
    ribZ: [M(0, 0, -1.9)[2], M(0, 0, 0.45)[2]],
  };
  // Her legs as the model stows them (model metres, starboard): each main
  // leg's pivot and wheel, and the box that holds it, its wheel and the
  // doors that ride on it; the tail wheel's likewise.
  const MAIN = { pivot: [1.68, -0.73, 0.42], wheel: [1.68, -0.726, -0.739], lo: [1.2, -0.98, -1.25], hi: [2.17, -0.45, 0.62] };
  // (Node 25, the inboard door over her wheel, is hinged on her wing and
  // stays there.)
  const MAIN_NODES = [13, 19, 23, 24];
  // Her aerial wires (model metres): mast's head to fin, and the lead-in
  // from the fin down into her fuselage.
  const WIRES = [[[-0.294, 1.50, -0.22], [-0.056, 2.06, -4.86]], [[-0.194, 1.00, -3.13], [-0.055, 2.06, -4.86]]];
  const TAILW = { pivot: [0, 0.04, -5.32], wheel: [0, -0.137, -5.874], lo: [-0.08, -0.32, -6.06], hi: [0.08, 0.08, -5.27] };
  const within = (b, lo, hi) => {
    const [l, h] = [M(...lo), M(...hi)];
    return b.lo[0] >= l[0] && b.hi[0] <= h[0] && b.lo[1] >= l[1] && b.hi[1] <= h[1] && b.lo[2] >= l[2] && b.hi[2] <= h[2];
  };
  const mirror = (lo, hi) => [[-hi[0], lo[1], lo[2]], [-lo[0], hi[1], hi[2]]];
  // Her cannon's muzzles, the model's barrels' ends: [x, y, z] starboard.
  const GUNS = [[2.60, -0.66, 1.32], [2.81, -0.645, 1.09]];
  KINDS.corsair = {
    src: 'f4uCorsair-balanced-compressed.glb', out: 'corsair', span: cfg.span, texture: false,
    credit: '"F4U-1C Corsair (War Thunder)" by KojfDiscord, CC BY 4.0.',
    cuts: [['x', -cfg.fold], ['x', -cfg.root], ['x', cfg.root], ['x', cfg.fold], ['z', cfg.tail]],
    // Her aerial wire, mast to fin: a run of long thin strips.
    drop: (ctx) => {
      if (ctx.ni !== 24) return false;
      // Within a few centimetres of a wire's line, between its ends (long
      // faces, the wire's own; not the fittings at its ends).
      const m = ctx.m;
      return WIRES.some(([a, b]) => {
        const d = [b[0] - a[0], b[1] - a[1], b[2] - a[2]], L2 = d[0] * d[0] + d[1] * d[1] + d[2] * d[2];
        const k = ((m[0] - a[0]) * d[0] + (m[1] - a[1]) * d[1] + (m[2] - a[2]) * d[2]) / L2;
        if (k < 0.05 || k > 0.95) return false;
        return hyp(m[0] - a[0] - d[0] * k, m[1] - a[1] - d[1] * k, m[2] - a[2] - d[2] * k) < 0.03;
      });
    },
    // Her canopy, her lamps.
    isGlass: (mi) => mi === 8 || mi === 1 || mi === 7 || mi === 5,
    piece: sorter({
      ...cfg,
      own: (ctx) => {
        const b = ctx.comp, [x, y] = ctx.c, ax = Math.abs(x);
        // Her airscrew: the spinner and three blades ahead of her cowling.
        if (ctx.ni === 12 && b.lo[2] > M(0, 0, 2.3)[2]) {
          const r = hyp(x, y - cfg.prop.hub[1]);
          return ['prop', r < 0.15 ? TAG.spinner : r > 1.82 ? TAG.tip : TAG.blade];
        }
        // Her Double Wasp, in its cowling.
        if (ctx.ni === 7 || ctx.ni === 8) return ['body', TAG.cowl];
        // Her cockpit's insides.
        if (ctx.ni === 5 || ctx.ni === 6) return ['body', 11];
        if (ctx.ni === 9 || ctx.mat === 1 || ctx.mat === 7 || ctx.mat === 5) return [ax < 1 ? 'body' : ax > cfg.fold ? (x > 0 ? 'wingOutR' : 'wingOutL') : (x > 0 ? 'wingInR' : 'wingInL'), TAG.glass];
        // The game's damage model inside her (modules, plates, frames laid
        // against her skin, where they showed through it): ours is laid in.
        // Out in her wings the same node is her skin over the gun bays.
        if (ctx.ni === 11 && Math.abs(ctx.m[0]) < 2.3) return null;
        // Her legs, wheels and their doors, folded flat under her wing.
        if (MAIN_NODES.includes(ctx.ni) && b.n < 1500) {
          for (const [k, [lo, hi], w] of [['gearR', [MAIN.lo, MAIN.hi], MAIN.wheel], ['gearL', mirror(MAIN.lo, MAIN.hi), [-MAIN.wheel[0], MAIN.wheel[1], MAIN.wheel[2]]]]) {
            if (!within(b, lo, hi)) continue;
            // Her tyre: round the wheel's middle, out past its hub (the
            // wheel lies flat, its axle upright).
            const c = M(...w), r = hyp(x - c[0], ctx.c[2] - c[2]);
            return [k, r > 0.31 * S && r < 0.42 * S && Math.abs(y - c[1]) < 0.15 ? TAG.tyre : ctx.ni === 24 || ctx.ni === 25 ? TAG.door : TAG.leg];
          }
        }
        if ((ctx.ni === 18 || ctx.ni === 24) && within(b, TAILW.lo, TAILW.hi)) {
          const c = M(...TAILW.wheel), r = hyp(y - c[1], ctx.c[2] - c[2]);
          return ['gearT', r > 0.1 && r < 0.17 && ax < 0.06 ? TAG.tyre : TAG.leg];
        }
        return undefined;
      },
    }),
    build(api) {
      // The pipeline's own frame against the one written here.
      {
        const a = api.toLevel([1, 0, -1]), b = M(1, 0, -1);
        const off = Math.max(...a.map((v, k) => Math.abs(v - b[k])));
        console.log('frame check', a.map((v) => v.toFixed(3)).join(' '), 'vs', b.map((v) => v.toFixed(3)).join(' '));
        if (off > 0.01) throw new Error(`corsair: M is ${off.toFixed(3)} m off the pipeline's frame`);
      }
      const hinges = { prop: M(0, 0, 2.6) };
      const norm = (v) => { const l = hyp(...v); return v.map((c) => c / l); };
      const cross = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]];
      const dot = (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2];
      const frame = (d, a) => { d = norm(d); a = norm(a.map((c, k) => c - d[k] * dot(a, d))); return [d, a, cross(d, a)]; };
      const turnOf = (F, E) => [0, 1, 2].map((r) => [0, 1, 2].map((c) => E[0][r] * F[0][c] + E[1][r] * F[1][c] + E[2][r] * F[2][c]));
      const mul = (R, v) => R.map((row) => dot(row, v));
      const swing = (seg, pivot, dr, ar, de, ae) => {
        const R = turnOf(frame(dr, ar), frame(de, ae));
        const g = api.GEO[seg];
        for (let i = 0; i < g.P.length; i += 3) {
          const p = mul(R, [g.P[i] - pivot[0], g.P[i + 1] - pivot[1], g.P[i + 2] - pivot[2]]);
          g.P[i] = p[0] + pivot[0]; g.P[i + 1] = p[1] + pivot[1]; g.P[i + 2] = p[2] + pivot[2];
          const n = mul(R, [g.N[i], g.N[i + 1], g.N[i + 2]]);
          g.N[i] = n[0]; g.N[i + 1] = n[1]; g.N[i + 2] = n[2];
        }
        const tr = R[0][0] + R[1][1] + R[2][2];
        const ang = Math.acos(Math.max(-1, Math.min(1, (tr - 1) / 2)));
        const axis = norm([R[2][1] - R[1][2], R[0][2] - R[2][0], R[1][0] - R[0][1]]);
        console.log(seg, 'swung down', (ang * 180 / Math.PI).toFixed(1), 'deg about', axis.map((v) => v.toFixed(3)).join(' '));
        return { axis, up: -ang };
      };
      const tyreOf = (seg, pv) => {
        const g = api.GEO[seg], lo = [Infinity, Infinity, Infinity], hi = [-Infinity, -Infinity, -Infinity];
        for (let i = 0; i < g.G.length; i++) {
          if (g.G[i] !== TAG.tyre) continue;
          for (let a = 0; a < 3; a++) { lo[a] = Math.min(lo[a], g.P[i * 3 + a]); hi[a] = Math.max(hi[a], g.P[i * 3 + a]); }
        }
        return { c: lo.map((v, a) => (v + hi[a]) / 2 - pv[a]), w: (hi[0] - lo[0]) / 2 + 0.005 };
      };
      const legs = {};
      for (const s of [-1, 1]) {
        const k = s > 0 ? 'gearR' : 'gearL';
        const pv = M(s * MAIN.pivot[0], MAIN.pivot[1], MAIN.pivot[2]);
        const wh = M(s * MAIN.wheel[0], MAIN.wheel[1], MAIN.wheel[2]);
        hinges[k] = pv;
        // Stowed: along her chord, the wheel flat. Down: upright, raked a
        // little ahead, the axle across her.
        legs[k] = swing(k, pv, wh.map((v, i) => v - pv[i]), [0, 1, 0], [0, -1, 0.1], [-s, 0, 0]);
        legs[k].wheel = { ...tyreOf(k, pv), hub: 0.25 * S, out: 0.41 * S, w: 0.12 * S };
      }
      {
        const pv = M(...TAILW.pivot), wh = M(...TAILW.wheel);
        hinges.gearT = pv;
        legs.gearT = swing('gearT', pv, wh.map((v, i) => v - pv[i]), [1, 0, 0], [0, -1, -0.3], [1, 0, 0]);
        legs.gearT.wheel = { ...tyreOf('gearT', pv), hub: 0.08, out: 0.16 };
      }
      // Her cockpit's tub, drawn hard against her skin (where it showed
      // through it in patches): drawn in toward her middle a little.
      {
        const g = api.GEO.body, cy = M(0, 0.25, 0)[1];
        for (let i = 0; i < g.G.length; i++) {
          if (g.G[i] !== 11) continue;
          g.P[i * 3] *= 0.94;
          g.P[i * 3 + 1] = cy + (g.P[i * 3 + 1] - cy) * 0.94;
        }
      }
      insides(api, cfg);
      // Her main tank, ahead of her cockpit; and a tank in each wing's
      // centre section, ahead of her wells.
      api.tank('body', M(0, 0.25, -0.45), [0.42, 0.32, 0.38]);
      for (const s of [-1, 1]) {
        const c = M(s * 1.05, -0.5, 0.25);
        const hs = api.heights(api.triList(['wingInL', 'wingInR']), c[0], c[2]);
        if (hs.length >= 2) api.tank('wingIn' + (s > 0 ? 'R' : 'L'), [c[0], (hs[0] + hs[hs.length - 1]) / 2, c[2]], [0.18, (hs[hs.length - 1] - hs[0]) * 0.3, 0.3]);
      }
      // Where her outer panels' hinge lies: on the top of her wing at the fold.
      const topAt = (x, z) => { const hs = api.heights(api.triList(['wingInL', 'wingInR', 'wingOutL', 'wingOutR']), x, z); return hs.length ? hs[hs.length - 1] : M(0, -0.45, 0)[1]; };
      const foldZ = M(0, 0, -0.6)[2];
      const foldY = topAt(cfg.fold - 0.02, foldZ);
      const tipY = (() => { const hs = api.heights(api.triList(['wingOutR']), cfg.span / 2 - 0.3, foldZ); return hs.length ? (hs[0] + hs[hs.length - 1]) / 2 : foldY; })();
      const tilt = threePoint(lowest(api, 'gearR'), lowest(api, 'gearT'));
      console.log('tilt', tilt.toFixed(4), 'fold hinge y', foldY.toFixed(3));
      return {
        tilt, hinges,
        level: new Set(['prop', 'gearL', 'gearR', 'gearT']),
        ground: ['gearL', 'gearR'],
        budget: { body: 40000, tail: 4500, wingInL: 4000, wingInR: 4000, wingOutL: 4500, wingOutR: 4500, prop: 1500, gearL: 1600, gearR: 1600, gearT: 600 },
        lod: { lod: ['body', 'tail', 'wingInL', 'wingInR', 'prop'], lodGear: ['gearL', 'gearR', 'gearT'], lodOutL: ['wingOutL'], lodOutR: ['wingOutR'] },
        lodTris: 2600,
        prune: true, cutLock: true, err: 0.0025, errs: { wingInL: 0.001, wingInR: 0.001, gearL: 0.006, gearR: 0.006, gearT: 0.005 }, lodErr: 0.06,
        meta: ({ F, tilt: t, ground, hinge, r3 }) => {
          const tp = (p) => r3(F(p));
          const leg = (k) => ({ at: hinge(k), axis: r3(legs[k].axis), up: Math.round(legs[k].up * 1e4) / 1e4, tuck: 0, stow: true });
          return {
            remodel: true, span: cfg.span, tilt: t, ground, dz: 0,
            cy: Math.round(F([0, cfg.prop.hub[1], 0])[1] * 100) / 100,
            prop: hinge('prop'), propR: 2.03,
            gearL: leg('gearL'), gearR: leg('gearR'), gearT: leg('gearT'),
            wheels: ['gearL', 'gearR', 'gearT'].map((k) => { const w = legs[k].wheel; return [r3(w.c), r3([w.hub, w.out, w.w])]; }),
            guns: [...GUNS.map(([x, y, z]) => tp(M(-x, y, z))), ...GUNS.map(([x, y, z]) => tp(M(x, y, z)))].sort((a, b) => a[0] - b[0]),
            foldL: { at: tp([-cfg.fold, foldY, foldZ]) }, foldR: { at: tp([cfg.fold, foldY, foldZ]) },
            breaks: {
              tail: tp([0, cfg.prop.hub[1], cfg.tail]),
              wingInL: tp([-cfg.root, M(0, -0.4, 0)[1], foldZ]), wingInR: tp([cfg.root, M(0, -0.4, 0)[1], foldZ]),
              wingOutL: tp([-cfg.fold, foldY, foldZ]), wingOutR: tp([cfg.fold, foldY, foldZ]),
              prop: hinge('prop'),
            },
            exhaust: [tp(M(-0.62, -0.35, 0.9)), tp(M(0.62, -0.35, 0.9))],
            tips: [tp([-cfg.span / 2, tipY, foldZ]), tp([cfg.span / 2, tipY, foldZ])],
            // Where the shader lays her roundels, in her level frame: on each
            // wing [out, along, size], on her sides [along, up, size].
            marks: { wing: [4.3, M(0, 0, -0.65)[2], 0.46], side: [M(0, 0, -3.7)[2], M(0, 0.15, 0)[1], 0.36] },
          };
        },
      };
    },
  };
}

// ---------------------------------------------------------------------------
// D3A1 Val: the owner's upload, "Aichi D3A1 Type 99 Carrier Bomber — AI-208"
// by mgg8 (CC0). Drawn in her own picture, the Akagi's ameiro grey-green with
// her hinomaru. Her legs are fixed in their spats and go with her inner
// panels; her 250 kg bomb drops off its trapeze, her dive brakes swing down
// under her outer wing, and the gunner's Type 92 is laid aft on its pivot.
// Her 60 kg wing bombs (the model hangs only their racks) are the game's
// own bomb of her navy's, hung under them at runtime. Her aerial wire is off.
// ---------------------------------------------------------------------------
{
  const cfg = {
    span: 14.365, root: 0.66, fold: 2.35, tail: -2.85, wingZ: [-0.8, 3.8],
    wingTop: () => 9,
    prop: { z: 99, hub: [0, 0], r: 0 },
    cowl: 99,
    frames: [-2.3, -1.3, -0.3, 0.8, 2.0, 3.0],
    tailFrames: [-3.4, -4.1],
    engine: { y: 2.09, z0: 3.3, z1: 3.95, r: 0.5, rows: 1, per: 14 },
    ribStep: 0.42,
    ribZ: [-0.3, 3.1],
  };
  // In the model's own metres.
  const HUB = [0, 2.355, 4.6];
  const inB = (p, lo, hi) => p[0] >= lo[0] && p[0] <= hi[0] && p[1] >= lo[1] && p[1] <= hi[1] && p[2] >= lo[2] && p[2] <= hi[2];
  KINDS.val = {
    src: 'aichi_d3a1_type_99_carrier_bomber__ai-208-balanced-compressed.glb', out: 'val', span: cfg.span,
    // Drawn sitting on her wheels: her thrust line 10 deg up.
    pitch: 0.18,
    // Her hinomaru, her tail band and some panel strips are drawn inside out
    // in the model: each looks the way the skin it lies on does.
    // (Her skin is her big painted runs, not the small plates of her tail
    // wheel's fork; a decal is a sheet, not a rod such as her hook's bar.)
    decals: {
      skin: (ctx) => ctx.ni >= 8 && ctx.ni <= 10 && ctx.comp.n > 1000,
      on: (ctx) => ctx.ni === 4 && !(ctx.comp.n < 400 && Math.min(...ctx.comp.mhi.map((v, k) => v - ctx.comp.mlo[k])) > 0.03),
    },
    credit: '"Aichi D3A1 Type 99 Carrier Bomber — AI-208" by mgg8, CC0 1.0.',
    cuts: [['x', -cfg.fold], ['x', -cfg.root], ['x', cfg.root], ['x', cfg.fold], ['z', cfg.tail]],
    // Her aerial wire, mast to fin.
    drop: (ctx) => ctx.ni === 4 && ctx.comp.n < 60 && ctx.comp.mhi[2] - ctx.comp.mlo[2] > 3 && ctx.comp.mhi[0] - ctx.comp.mlo[0] < 0.02,
    isGlass: (mi) => mi === 1,
    tileSize: (mi) => (mi >= 2 && mi <= 4 ? 1024 : mi === 0 ? 256 : 64),
    piece: sorter({
      ...cfg,
      own: (ctx) => {
        const b = ctx.comp, m = ctx.m;
        const lo = b.mlo, hi = b.mhi;
        const cx = (lo[0] + hi[0]) / 2, acx = Math.abs(cx);
        if (ctx.ni === 6) return ['body', TAG.glass];
        // Each leg: spat, strut, wheel and hub, all one with her inner panel.
        if (acx > 1.3 && acx < 2.0 && hi[1] < 1.6 && lo[2] > 1.9 && hi[2] < 4.0) {
          return [cx > 0 ? 'legR' : 'legL', ctx.ni === 4 && lo[1] < 0.05 && b.n > 1000 ? TAG.tyre : ctx.ni === 4 ? TAG.metal : TAG.leg];
        }
        if (ctx.ni !== 4) return undefined;
        // Her airscrew: spinner, hub and three blades (not the engine's face).
        if (lo[2] > 4.2 && hi[2] > 4.6) return ['prop', hyp(m[0] - HUB[0], m[1] - HUB[1]) < 0.28 ? TAG.spinner : TAG.blade];
        // Her tail wheel.
        if (hi[2] < -3.3 && hi[1] < 0.5) return ['tail', m[1] < 0.2 ? TAG.tyre : TAG.metal];
        // Her 250 kg bomb (body and fins; its crutch and lugs stay hers).
        if (Math.abs(lo[0]) <= 0.2 && Math.abs(hi[0]) <= 0.2 && lo[2] > 1.1 && hi[2] < 3.0
          && (lo[1] < 1.05 || (lo[1] < 1.13 && hi[1] < 1.22 && hi[0] - lo[0] > 0.25))) return ['store', 12];
        // The gunner's Type 92.
        if (b.n < 200 && inB(lo, [-0.1, 2.12, -0.4], [0.1, 2.4, 0.63]) && inB(hi, [-0.1, 2.12, -0.4], [0.1, 2.4, 0.63])) return ['gun', TAG.metal];
        // Her dive brakes under each outer wing.
        if (Math.abs(lo[0]) > 2.4 && Math.abs(hi[0]) < 4.25 && lo[0] * hi[0] > 0 && lo[1] > 1.2 && hi[1] < 1.56 && lo[2] > 1.7 && hi[2] < 2.25) {
          return [cx > 0 ? 'brakeR' : 'brakeL', 8];
        }
        return undefined;
      },
    }),
    build(api) {
      const L = (p) => api.toLevel(p);
      const hinges = { prop: L(HUB) };
      { const b = api.boxOf('store'); hinges.store = b.lo.map((v, k) => (v + b.hi[k]) / 2); }
      const sb = api.boxOf('store');
      hinges.gun = layAft(api, 'gun');
      const muz = muzzleOf(api, 'gun', hinges.gun);
      muz[0] = 0;
      // Each brake about the middle of its bar, turning about its length.
      const brakes = {};
      for (const k of ['brakeL', 'brakeR']) {
        const g = api.GEO[k];
        if (!g || !g.T.length) throw new Error(`no ${k}`);
        // Its line: the middles of its points within 8 cm of each end.
        let x0 = Infinity, x1 = -Infinity;
        for (let i = 0; i < g.P.length; i += 3) { x0 = Math.min(x0, g.P[i]); x1 = Math.max(x1, g.P[i]); }
        const ends = [[0, 0, 0, 0], [0, 0, 0, 0]];
        for (let i = 0; i < g.P.length; i += 3) {
          const e = g.P[i] < x0 + 0.08 ? ends[0] : g.P[i] > x1 - 0.08 ? ends[1] : null;
          if (e) { e[0] += g.P[i]; e[1] += g.P[i + 1]; e[2] += g.P[i + 2]; e[3]++; }
        }
        const [a, b] = ends.map((e) => [e[0] / e[3], e[1] / e[3], e[2] / e[3]]);
        const d = [b[0] - a[0], b[1] - a[1], b[2] - a[2]];
        const l = Math.hypot(...d);
        brakes[k] = { at: a.map((v, j) => (v + b[j]) / 2), axis: d.map((v) => v / l) };
      }
      // The two alike, mirrored (the model's are a hair apart).
      {
        const R = brakes.brakeR, Lb = brakes.brakeL;
        const at = [(R.at[0] - Lb.at[0]) / 2, (R.at[1] + Lb.at[1]) / 2, (R.at[2] + Lb.at[2]) / 2];
        const ax = [(R.axis[0] + Lb.axis[0]) / 2, (R.axis[1] - Lb.axis[1]) / 2, (R.axis[2] - Lb.axis[2]) / 2];
        const n = Math.hypot(...ax);
        console.log('brakes', JSON.stringify(brakes));
        brakes.brakeR = { at, axis: ax.map((v) => v / n) };
        brakes.brakeL = { at: [-at[0], at[1], at[2]], axis: [ax[0] / n, -ax[1] / n, -ax[2] / n] };
      }
      insides(api, cfg);
      for (const s of ['L', 'R']) api.move('leg' + s, 'wingIn' + s, () => true);
      // Her fuel: a tank in each inner wing, outboard of her legs.
      for (const s of [-1, 1]) {
        const c = L([s * 2.05, 1.3, 1.6]);
        const seg = 'wingIn' + (s > 0 ? 'R' : 'L');
        const hs = api.heights(api.triList([seg]), c[0], c[2]);
        if (hs.length >= 2) api.tank(seg, [c[0], (hs[0] + hs[hs.length - 1]) / 2, c[2]], [0.22, (hs[hs.length - 1] - hs[0]) * 0.28, 0.4]);
      }
      const tilt = threePoint(lowest(api, 'wingInR'), lowest(api, 'tail'));
      console.log('tilt', tilt.toFixed(4), 'store', sb.lo.map((v) => v.toFixed(2)), sb.hi.map((v) => v.toFixed(2)));
      // The 60 kg bombs under the racks at x 4.72.
      const rack = (s) => L([s * 4.72, 1.42, 2.07]);
      return {
        tilt, hinges,
        level: new Set(['prop', 'gun', 'store']),
        ground: ['wingInL', 'wingInR'],
        budget: { body: 24000, tail: 6000, wingInL: 6000, wingInR: 6000, wingOutL: 5000, wingOutR: 5000, prop: 2000, gun: 600, store: 1200, brakeL: 400, brakeR: 400 },
        lod: { lod: ['body', 'tail', 'wingInL', 'wingInR', 'prop', 'store'], lodOutL: ['wingOutL'], lodOutR: ['wingOutR'] },
        lodTris: 2600,
        prune: true, cutLock: true, err: 0.002, errs: { tail: 0.0008 }, lodErr: 0.06,
        meta: ({ F, FN, tilt: t, ground, hinge, r3 }) => {
          const tp = (p) => r3(F(p));
          return {
            remodel: true, span: cfg.span, tilt: t, ground, dz: 0,
            cy: Math.round(F([0, hinges.prop[1], 0])[1] * 100) / 100,
            prop: hinge('prop'), propR: 1.65,
            store: { at: hinge('store'), len: Math.round((sb.hi[2] - sb.lo[2]) * 100) / 100, r: Math.round((sb.hi[0] - sb.lo[0]) * 50) / 100 },
            bombL: { at: tp(rack(-1)), len: 1.2, r: 0.1 },
            bombR: { at: tp(rack(1)), len: 1.2, r: 0.1 },
            gun: { at: hinge('gun'), muzzle: muz },
            brakeL: { at: tp(brakes.brakeL.at), axis: r3(FN(brakes.brakeL.axis)), open: -1.45 },
            brakeR: { at: tp(brakes.brakeR.at), axis: r3(FN(brakes.brakeR.axis)), open: -1.45 },
            // Her two Type 97s fire down troughs over her cowling.
            guns: [tp(L([-0.17, 2.88, 4.14])), tp(L([0.17, 2.88, 4.14]))],
            foldL: { at: tp(L([-cfg.fold, 1.75, 1.2])) }, foldR: { at: tp(L([cfg.fold, 1.75, 1.2])) },
            breaks: {
              tail: tp([0, hinges.prop[1] - 0.3, cfg.tail]),
              wingInL: tp(L([-cfg.root, 1.5, 1.4])), wingInR: tp(L([cfg.root, 1.5, 1.4])),
              wingOutL: tp(L([-cfg.fold, 1.6, 1.4])), wingOutR: tp(L([cfg.fold, 1.6, 1.4])),
              prop: hinge('prop'),
            },
            exhaust: [tp(L([-0.6, 2.2, 3.7])), tp(L([0.6, 2.2, 3.7]))],
            tips: [tp(L([-7.1, 2.05, 1.4])), tp(L([7.1, 2.05, 1.4]))],
          };
        },
      };
    },
  };
}
