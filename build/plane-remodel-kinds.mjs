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
