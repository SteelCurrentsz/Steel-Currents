// Where a round meets an aeroplane.
//
// Each machine used to be a ball round her middle -- seven metres for a
// fighter, fifteen for a heavy -- so a round through a B-29's outer wing
// (twenty-one metres out) or a B-52's went clean through her, and a round
// passing a fighter's nose a few metres above it was a hit. Now she is her
// own shape: a fuselage, a wing of her own span and chord, a tailplane and a
// fin, laid on her heading, her pitch and her bank, and a round's path is
// walked through them as a line.
//
// Her frame (as `aimOn` in sim.js and PART_BOX in airframe.js read it): x out
// along the wing (+x her port side), y up through her, z forward down her nose.
// Her bank is what the screen draws (planes.js and heavies.js turn her by
// -bank about her nose, which drops +x for a positive bank).

import { AERO, HEAVY_AERO } from './aero.js';
import { BOMBERS } from './bombers.js';

const cache = new Map();

/**
 * Her boxes, in metres in her own frame, padded a little: what is drawn and
 * what the server holds differ by a few centimetres of rounding on the wire,
 * and a round that grazes her skin on the screen should be in it.
 */
export function airShape(span, length, wingArea, heavy = false) {
  const s = Math.max(4, span || 12);
  const L = Math.max(4, length || s * 0.78);
  const chord = Math.max(1, (wingArea || s * s / 6) / s);
  const pad = heavy ? 0.45 : 0.3;
  const fr = heavy ? Math.max(1.1, L * 0.05 + 0.2) : Math.max(0.55, L * 0.06);
  const wingZ = L * 0.04;
  const boxes = [
    // Her fuselage, nose to tail.
    { k: 'body', x: [-fr, fr], y: [-fr * 1.1, fr * 1.1], z: [-L * 0.5, L * 0.5] },
    // Her wing, a little ahead of her middle, root chord to tip: her engines
    // hang under a heavy's.
    { k: 'wing', x: [-s * 0.5, s * 0.5], y: heavy ? [-0.9, 0.45] : [-0.3, 0.3],
      z: [wingZ - chord * 0.62, wingZ + chord * 0.48] },
    // Her tailplane and her fin.
    { k: 'tail', x: [-s * 0.21, s * 0.21], y: [-0.25, 0.35], z: [-L * 0.5, -L * 0.5 + L * 0.14] },
    { k: 'fin', x: [-0.35, 0.35], y: [0, L * 0.2], z: [-L * 0.5, -L * 0.5 + L * 0.17] },
  ];
  for (const b of boxes) {
    b.x[0] -= pad; b.x[1] += pad;
    b.y[0] -= pad; b.y[1] += pad;
    b.z[0] -= pad; b.z[1] += pad;
  }
  let reach = 0;
  for (const b of boxes) {
    for (const x of b.x) for (const y of b.y) for (const z of b.z) {
      reach = Math.max(reach, Math.hypot(x, y, z));
    }
  }
  return { boxes, reach, span: s, length: L };
}

/** A carrier or land-based flight's machine, by her type. */
export function flightShape(type) {
  const key = 'f:' + (type || '');
  let sh = cache.get(key);
  if (sh) return sh;
  const a = AERO[type] || AERO.avenger || { span: 12, wing: 25 };
  // Her length where her table gives it; else off her span, which is near
  // enough three quarters of it for a propeller fighter and more than her span
  // for a modern jet.
  const L = a.length || a.span * (a.vMax > 240 ? 1.3 : 0.8);
  sh = airShape(a.span, L, a.wing, false);
  cache.set(key, sh);
  return sh;
}

/** A heavy's machine, by her kind. */
export function heavyShape(id) {
  const key = 'h:' + (id || '');
  let sh = cache.get(key);
  if (sh) return sh;
  const b = BOMBERS[id] || BOMBERS.lancaster || {};
  const a = HEAVY_AERO[id] || HEAVY_AERO.lancaster || {};
  const span = b.span || a.span || 31;
  sh = airShape(span, b.length || span * 0.7, a.wing || span * span / 8, true);
  cache.set(key, sh);
  return sh;
}

/**
 * A world offset into her frame: off her heading, then her pitch (nose up
 * positive), then her bank.
 */
export function toBody(dx, dy, dz, h, p = 0, b = 0, out = { x: 0, y: 0, z: 0 }) {
  const sh = Math.sin(h), ch = Math.cos(h);
  const sp = Math.sin(p), cp = Math.cos(p);
  // Level axes: forward, port (+x), up.
  const fx = sh * cp, fy = sp, fz = ch * cp;
  const lx = ch, ly = 0, lz = -sh;
  const ux = -sh * sp, uy = cp, uz = -ch * sp;
  // Banked: +b drops her port wing.
  const sb = Math.sin(b), cb = Math.cos(b);
  const px = lx * cb - ux * sb, py = ly * cb - uy * sb, pz = lz * cb - uz * sb;
  const qx = ux * cb + lx * sb, qy = uy * cb + ly * sb, qz = uz * cb + lz * sb;
  out.x = dx * px + dy * py + dz * pz;
  out.y = dx * qx + dy * qy + dz * qz;
  out.z = dx * fx + dy * fy + dz * fz;
  return out;
}

/**
 * Where a line (a to b, in her frame) first goes into her, as the share of
 * the way along it and the point; null if it misses her. The slab test, box
 * by box.
 */
export function lineIntoShape(sh, ax, ay, az, bx, by, bz) {
  const dx = bx - ax, dy = by - ay, dz = bz - az;
  let best = Infinity, part = null;
  for (const bx2 of sh.boxes) {
    let t0 = 0, t1 = 1;
    let ok = true;
    for (let i = 0; i < 3 && ok; i++) {
      const o = i === 0 ? ax : i === 1 ? ay : az;
      const d = i === 0 ? dx : i === 1 ? dy : dz;
      const r = i === 0 ? bx2.x : i === 1 ? bx2.y : bx2.z;
      if (Math.abs(d) < 1e-9) {
        if (o < r[0] || o > r[1]) ok = false;
        continue;
      }
      let u = (r[0] - o) / d, v = (r[1] - o) / d;
      if (u > v) { const w = u; u = v; v = w; }
      if (u > t0) t0 = u;
      if (v < t1) t1 = v;
      if (t0 > t1) ok = false;
    }
    if (ok && t0 < best) { best = t0; part = bx2.k; }
  }
  if (part === null) return null;
  return { t: best, k: part, x: ax + dx * best, y: ay + dy * best, z: az + dz * best };
}

/**
 * A point in her frame put back into a level offset off her middle, turned
 * only by her heading -- what `aimOn` (sim.js) and `hurtBomber` read a way in
 * by -- so the part it lands on is the part of her the round went into.
 */
export function levelAt(e, h) {
  const c = Math.cos(h || 0), s = Math.sin(h || 0);
  return { dx: e.x * c + e.z * s, dy: e.y, dz: -e.x * s + e.z * c };
}

/**
 * A round's path over a tick against one machine.
 *
 * `m` is where she is ({x, y, z}), `v` her velocity, `pose` {h, p, b}. The
 * path ran from (ax, ay, az) to (bx, by, bz) over `dt`, while she stood at m
 * at its start and m + v dt at its end (the aeroplanes move after the
 * rounds), and `lag` is how far in the past the man who fired it saw her: his
 * screen draws everybody else that far behind the battle, so it is where she
 * was then that his sight was on. Returns the hit, in her frame, or null.
 */
export function roundIntoMachine(sh, m, v, pose, ax, ay, az, bx, by, bz, dt, lag = 0) {
  const ox = m.x - v.x * lag, oy = m.y - v.y * lag, oz = m.z - v.z * lag;
  // Off her, as she moves: the round's start off where she was, its end off
  // where she got to.
  const sx = ax - ox, sy = ay - oy, sz = az - oz;
  const ex = bx - (ox + v.x * dt), ey = by - (oy + v.y * dt), ez = bz - (oz + v.z * dt);
  // Cheap first: does the line come within her reach at all?
  const lx = ex - sx, ly = ey - sy, lz = ez - sz;
  const L2 = lx * lx + ly * ly + lz * lz;
  let u = L2 > 0 ? -(sx * lx + sy * ly + sz * lz) / L2 : 0;
  u = u < 0 ? 0 : u > 1 ? 1 : u;
  const cx = sx + lx * u, cy = sy + ly * u, cz = sz + lz * u;
  if (cx * cx + cy * cy + cz * cz > sh.reach * sh.reach) return null;
  const A = toBody(sx, sy, sz, pose.h || 0, pose.p || 0, pose.b || 0);
  const B = toBody(ex, ey, ez, pose.h || 0, pose.p || 0, pose.b || 0);
  return lineIntoShape(sh, A.x, A.y, A.z, B.x, B.y, B.z);
}
