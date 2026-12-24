// What a gun ashore is made of, and what knocking a piece of it about costs.
//
// A battery used to be a number that went down. It is a barrel in a cradle on
// a mounting, laid by men looking through a sight, and what a shell does to it
// depends on which of those it finds: a splinter through the training rack and
// it can only fire where it is pointing; a hit on the tube and that barrel is
// scrap whatever is left of the rest. Every round that reaches one is run
// through her own shape (gunshape.data.js, cut from the model as it is drawn),
// so what is seen to be hit is what is hit.
//
// Used by the battle (sim.js), by the wire, and by the screen (gunwreck.js).

import { GUN_SHAPES } from './gunshape.data.js';

/**
 * The parts of each, in the order they go on the wire. Where two share a cell
 * the earlier is the one struck. `lay` (sights and elevating gear), `crew` and
 * `ammo` (the ready rounds) have no shape of their own: they are where
 * INSIDE says, and are got at by what bursts near them.
 */
export const GUN_PARTS = {
  flak88: ['barrel0', 'breech', 'mount', 'lay', 'crew', 'ammo'],
  merville: ['barrel0', 'breech', 'shield', 'mount', 'lay', 'crew', 'ammo'],
  longues: ['barrel0', 'breech', 'shield', 'mount', 'lay', 'crew', 'ammo'],
  katyusha: ['rockets', 'rack', 'mount', 'cab', 'chassis', 'lay', 'crew'],
  oscarsborg: ['barrel0', 'breech', 'shield', 'mount', 'lay', 'crew', 'ammo'],
  drum: ['barrel0', 'barrel1', 'breech', 'shield', 'mount', 'lay', 'crew', 'ammo'],
  todt: ['barrel0', 'breech', 'shield', 'mount', 'lay', 'crew', 'ammo'],
  townsley: ['barrel0', 'barrel1', 'breech', 'mount', 'lay', 'crew', 'ammo'],
  karl: ['barrel0', 'breech', 'mount', 'chassis', 'lay', 'crew', 'ammo'],
  gustav: ['barrel0', 'breech', 'mount', 'chassis', 'lay', 'crew', 'ammo'],
};

/** Where what has no shape of its own is: [across, up, along] in the mounting's frame, metres. */
const INSIDE = {
  flak88: { lay: [-0.9, 1.7, 0.2], crew: [0.8, 1.2, -1.6], ammo: [-2.2, 0.3, -2.4] },
  merville: { lay: [-0.55, 1.1, 0.0], crew: [0.6, 0.9, -1.4], ammo: [2.1, 0.3, -1.9] },
  longues: { lay: [-0.9, 1.7, 0.4], crew: [0.7, 1.4, -1.2], ammo: [-1.4, 0.3, -2.8] },
  katyusha: { lay: [-0.9, 1.4, -1.4], crew: [0, 1.5, 1.9] },
  oscarsborg: { lay: [-1.5, 2.2, 0.2], crew: [1.2, 1.4, -3.0], ammo: [-1.5, 0.8, -4.6] },
  drum: { breech: [0, 1.9, -2.2], lay: [0, 2.0, -0.4], crew: [0, 1.6, -3.4], ammo: [0, 0.8, -4.2] },
  todt: { mount: [0, 1.0, 0], lay: [-2.2, 2.6, 0.8], crew: [1.8, 1.8, -3.0], ammo: [0, 1.4, -8.5] },
  townsley: { lay: [-1.9, 1.4, 1.2], crew: [1.8, 1.0, -2.4], ammo: [0, 0.6, -4.6] },
  karl: { lay: [-1.1, 3.0, 0.4], crew: [1.0, 2.9, -2.4], ammo: [0, 2.9, -4.4] },
  gustav: { lay: [-2.6, 9.6, 2.0], crew: [2.0, 8.6, -6.0], ammo: [0, 8.6, -12.0] },
};

/** How much more, or less, than its own weight of shell each takes to wreck. */
const TOUGH = {
  barrel0: 1.15, barrel1: 1.15, breech: 1.25, mount: 1.6, shield: 2.4, lay: 0.55, crew: 0.6, ammo: 1.1,
  rockets: 0.5, rack: 0.9, cab: 0.9, chassis: 1.4,
};

/** What each is called when its own crew report it. */
export const GUN_PART_NAMES = {
  barrel0: 'barrel', barrel1: 'second barrel', breech: 'breech and recoil gear', mount: 'training gear',
  shield: 'shield', lay: 'sights and elevating gear', crew: 'crew', ammo: 'ready ammunition',
  rockets: 'rockets', rack: 'launching rails', cab: 'cab', chassis: 'chassis',
};

/** Hurt, out of action until it is mended, wrecked for good. */
export const HURT = 0.18, OUT = 0.55, WRECKED = 1;
export const gunLevel = (d) => (d >= WRECKED ? 3 : d >= OUT ? 2 : d >= HURT ? 1 : 0);

/** What a crew can put right in the middle of an action: never steel that has split. */
const MENDS = { breech: 95, mount: 80, lay: 60, crew: 110, rack: 90, rockets: 0 };

const LETTER = 65;
const grids = new Map();
/** Her shape, opened out of its run lengths once and kept. */
export function gunShape(id) {
  if (!grids.has(id)) {
    const S = GUN_SHAPES[id];
    grids.set(id, S ? {
      bores: S.bores,
      grids: S.grids.map((g) => {
        const a = new Uint8Array(g.n[0] * g.n[1] * g.n[2]);
        let at = 0;
        for (const m of g.d.matchAll(/([A-Z])([0-9a-z]*)/g)) {
          const n = m[2] ? parseInt(m[2], 36) : 1;
          const v = m[1].charCodeAt(0) - LETTER;
          if (v) a.fill(v, at, at + n);
          at += n;
        }
        return { ...g, a };
      }),
    } : null);
  }
  return grids.get(id);
}

/**
 * What of one mounting (`g`, a grid) the line from `p` to `q` meets first, both
 * in its own frame. The walk goes cell by cell, so nothing thinner than a cell
 * is stepped over.
 */
function meet(g, p, q) {
  const d = [q[0] - p[0], q[1] - p[1], q[2] - p[2]];
  let t0 = 0, t1 = 1;
  for (let k = 0; k < 3; k++) {
    const lo = g.lo[k], hi = lo + g.n[k] * g.cell;
    if (Math.abs(d[k]) < 1e-9) { if (p[k] < lo || p[k] > hi) return null; continue; }
    let a = (lo - p[k]) / d[k], b = (hi - p[k]) / d[k];
    if (a > b) [a, b] = [b, a];
    if (a > t0) t0 = a;
    if (b < t1) t1 = b;
    if (t0 > t1) return null;
  }
  const c = [0, 0, 0], step = [0, 0, 0], next = [0, 0, 0], per = [0, 0, 0];
  for (let k = 0; k < 3; k++) {
    const at = (p[k] + d[k] * t0 - g.lo[k]) / g.cell;
    c[k] = Math.min(g.n[k] - 1, Math.max(0, Math.floor(at)));
    step[k] = Math.sign(d[k]);
    per[k] = d[k] ? g.cell / Math.abs(d[k]) : Infinity;
    next[k] = d[k] ? (g.lo[k] + (c[k] + (d[k] > 0 ? 1 : 0)) * g.cell - p[k]) / d[k] : Infinity;
  }
  for (let t = t0; ;) {
    const v = g.a[c[0] + g.n[0] * (c[1] + g.n[1] * c[2])];
    if (v) return { f: t, part: v - 1 };
    const k = next[0] < next[1] ? (next[0] < next[2] ? 0 : 2) : (next[1] < next[2] ? 1 : 2);
    t = next[k];
    if (t > t1) return null;
    c[k] += step[k];
    if (c[k] < 0 || c[k] >= g.n[k]) return null;
    next[k] += per[k];
  }
}

/** A point of the battle in the frame of mounting `s` of a battery laid as `bat` is. */
export function intoGun(bat, s, x, y, z) {
  const g = gunShape(bat.batteryId).grids[s];
  const a = bat.heading + bat.angle, sn = Math.sin(a), cs = Math.cos(a);
  // One that turns as a whole turns about the middle of its ground.
  const dx = x - bat.x - g.at[0], dz = z - bat.z - g.at[1];
  return [dx * cs - dz * sn, y - bat.y, dx * sn + dz * cs];
}
/** And back. */
export function outOfGun(bat, s, [x, y, z]) {
  const g = gunShape(bat.batteryId).grids[s];
  const a = bat.heading + bat.angle, sn = Math.sin(a), cs = Math.cos(a);
  return { x: bat.x + g.at[0] + x * cs + z * sn, y: bat.y + y, z: bat.z + g.at[1] - x * sn + z * cs };
}

/** The first thing of hers a round meets between `from` and `to`, or null. */
export function strikeGun(bat, from, to) {
  const S = gunShape(bat.batteryId);
  if (!S) return null;
  let best = null;
  for (let s = 0; s < S.grids.length; s++) {
    const p = intoGun(bat, s, from.x, from.y, from.z), q = intoGun(bat, s, to.x, to.y, to.z);
    const h = meet(S.grids[s], p, q);
    if (!h || (best && best.f <= h.f)) continue;
    const l = Math.hypot(q[0] - p[0], q[1] - p[1], q[2] - p[2]) || 1;
    best = {
      f: h.f, s, part: h.part, at: p.map((v, k) => v + (q[k] - v) * h.f), way: p.map((v, k) => (q[k] - v) / l),
    };
  }
  return best;
}

export const freshGun = (id) => (GUN_PARTS[id] || []).map(() => 0);

/** Where a part of hers is, in the frame of mounting `s`; null if it is not on that one. */
export function partMiddle(id, k, s) {
  const name = GUN_PARTS[id][k];
  return gunShape(id).grids[s].mids[k] || INSIDE[id][name] || null;
}

/**
 * A burst on her or by her: `at` in the frame of mounting `s`, `bore` in
 * millimetres, `on` the part it struck (-1: none, it burst near her), `through`
 * whether it beat the plate it met. Returns what got worse, `[part, level]`s.
 *
 * What is struck takes it square; the rest by how far off they are. Behind
 * armour that held, only what stands out in the open feels it at all.
 */
export function burstOnGun(bat, own, { at, s, on = -1, bore, through = true, k = 1, rng }) {
  const id = bat.batteryId, parts = GUN_PARTS[id], G = bat.gp;
  if (!G) return [];
  // How big a shell it is beside the gun it has struck. A big gun is heavy
  // steel, though not in proportion to its bore.
  const size = (bore / (60 + own * 0.62)) ** 1.25 * k;
  const reach = 1.2 + bore * 0.021 * Math.min(1.5, k);
  const worse = [];
  for (let i = 0; i < parts.length; i++) {
    const name = parts[i];
    let share = 0;
    if (i === on) share = through ? 1 : 0.22;
    else {
      const m = partMiddle(id, i, s);
      if (!m) continue;
      const d = Math.hypot(m[0] - at[0], m[1] - at[1], m[2] - at[2]);
      share = 0.62 * Math.max(0, 1 - d / reach) ** 1.3;
      const housed = id === 'drum' && !/^(barrel|shield|mount)/.test(name);
      if (housed && !(through && on >= 0)) share = 0;
      else if (!through) share *= 0.3;
    }
    if (share <= 0.01) continue;
    // Steel splinters go where they like.
    const hurt = (share * size * (0.7 + rng() * 0.6)) / (TOUGH[name] || 1);
    if (hurt < 0.01) continue;
    const was = gunLevel(G[i]);
    G[i] = Math.min(1.5, G[i] + hurt);
    const now = gunLevel(G[i]);
    if (now > was) worse.push([i, now]);
  }
  return worse;
}

/** What she can still do. Everything that lays, loads or fires her asks this. */
export function gunCan(bat) {
  const parts = GUN_PARTS[bat.batteryId], G = bat.gp;
  const o = { load: 1, train: 1, spread: 1, barrels: null, fires: true, jammed: false, fixed: false, lost: 0 };
  if (!G || !parts) return o;
  const of = (n) => { const i = parts.indexOf(n); return i < 0 ? 0 : G[i]; };
  const ease = (d) => Math.min(1, d);
  const guns = parts.filter((n) => n.startsWith('barrel'));
  if (guns.length) {
    o.barrels = guns.map((n) => of(n) < WRECKED);
    o.lost = o.barrels.filter((q) => !q).length;
    o.spread += 0.7 * ease(Math.max(...guns.map((n, i) => (o.barrels[i] ? of(n) : 0))));
    if (o.lost === guns.length) o.fires = false;
  }
  // A breech that will not close, or rails off their hinge: nothing goes till it is mended.
  if (of('breech') >= OUT || of('rack') >= OUT) o.fires = false;
  o.load += 0.9 * ease(of('breech')) + 1.6 * ease(of('crew')) + 0.7 * (of('ammo') >= WRECKED ? 1 : 0);
  o.spread += 1.3 * ease(of('lay')) + 0.6 * ease(of('rack'));
  o.jammed = of('mount') >= OUT || of('chassis') >= WRECKED;
  o.train = o.jammed ? 0 : 1 - 0.7 * ease(of('mount'));
  // With her elevating gear gone she fires at the range she was last laid for.
  o.fixed = of('lay') >= OUT;
  return o;
}

/** Whether there is a gun there at all any more. */
export function gunDone(bat) {
  const parts = GUN_PARTS[bat.batteryId], G = bat.gp;
  if (!G || !parts) return false;
  const gone = (n) => { const i = parts.indexOf(n); return i >= 0 && G[i] >= WRECKED; };
  if (gone('breech') || gone('rack')) return true;
  const guns = parts.filter((n) => n.startsWith('barrel'));
  return guns.length > 0 && guns.every(gone);
}

/** Her crew at it with spanners: the worst thing they can mend, a little better. Returns the part put back in action, or -1. */
export function mendGun(bat, dt) {
  const parts = GUN_PARTS[bat.batteryId], G = bat.gp;
  if (!G || !parts) return -1;
  let worst = -1;
  for (let i = 0; i < parts.length; i++) {
    if (!MENDS[parts[i]] || G[i] < HURT || G[i] >= WRECKED) continue;
    if (worst < 0 || G[i] > G[worst]) worst = i;
  }
  if (worst < 0) return -1;
  const c = parts.indexOf('crew'), men = c < 0 ? 1 : 1 - 0.8 * Math.min(1, G[c]);
  const was = gunLevel(G[worst]);
  G[worst] = Math.max(HURT * 0.9, G[worst] - (dt / MENDS[parts[worst]]) * men);
  return was === 2 && gunLevel(G[worst]) < 2 ? worst : -1;
}

/** For the wire: a figure a part, or nothing at all while she is whole. */
export function gunWire(bat) {
  if (!bat.gp || bat.gp.every((d) => d < HURT)) return undefined;
  return bat.gp.map(gunLevel).join('');
}

/** What her crew say is wrong with her, off the wire's figures, the worst first. */
export function gunReport(id, gd) {
  const parts = GUN_PARTS[id];
  if (!gd || !parts) return [];
  const say = [];
  for (let i = 0; i < parts.length; i++) {
    const l = +gd[i] || 0, n = parts[i];
    if (l < 2) continue;
    const word = n === 'crew' ? (l === 3 ? 'Crew killed, relief serving her' : 'Crew hard hit')
      : n === 'mount' ? (l === 3 ? 'Cannot train' : 'Training gear jammed')
        : n === 'lay' ? 'Elevating gear and sights out'
          : n === 'ammo' ? 'Ready ammunition gone'
            : `${GUN_PART_NAMES[n][0].toUpperCase()}${GUN_PART_NAMES[n].slice(1)} ${l === 3 ? 'wrecked' : 'out of action'}`;
    say.push([l, word]);
  }
  return say.sort((a, b) => b[0] - a[0]).map((q) => q[1]);
}
