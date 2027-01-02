// A round in the air, flown here.
//
// The battle sends where every round is fifteen times a second, to the nearest
// ten centimetres. Drawn from one of those to the next a shell flew a chain of
// short straight lines, turned its nose a little at every joint, and in its
// last moments, when the next word did not have it any more, swung round to
// point north and hung there. So the battle now says how it is going as well
// (`v`, see flightOf in shared/protocol.js), and each round is flown on from
// there along the line the battle itself flies it on: one curve, and a nose that
// lies along it.
//
// And it comes out of the gun. The battle has a muzzle where a sum on the
// ship's plan puts it; the gun on the screen is where her model has it, with
// the ship rolling under it. When a gun is seen to fire (`fired`) the points its
// barrels end at are kept, and the rounds that went with it start there, each
// from its own barrel, and are on the battle's own line a second later.

import { arcTime } from '../../shared/rockets.js';
import { DT } from '../../shared/sim.js';

/** Seconds a round takes to go over from the line out of its barrel to the battle's. */
const JOIN = 1.1;
/** How long a round first seen late takes to make it up: it is let go at the muzzle even so. */
const CATCH_UP = 0.9;

export class ShellFlight {
  constructor() {
    this.tracks = new Map();
    // What a gun seen to fire says of the rounds that went: by round.
    this.births = new Map();
    this.out = { x: 0, y: 0, z: 0, dx: 0, dy: 0, dz: 0, age: 0, hold: false };
  }

  clear() { this.tracks.clear(); this.births.clear(); }

  /** Take in a snapshot of the battle at `st`, `now` being the moment on the screen. */
  read(shells, st, now = st) {
    for (const sh of shells || []) {
      const v = sh.v;
      if (!v) continue;
      let k = this.tracks.get(sh.i);
      if (k && st <= k.st) continue;
      const was = k && k.drawn ? this.point(k, now, {}) : null;
      if (!k) this.tracks.set(sh.i, k = { off: null, drawn: false, late: 0, bm: sh.bm });
      k.st = st;
      [k.x, k.y, k.z, k.vx, k.vy, k.vz, k.g, k.life] = v;
      k.fuse = sh.fz || 0;
      k.ax = sh.w ? sh.w[0] : 0;
      k.az = sh.w ? sh.w[1] : 0;
      k.motor = sh.mo ? { burn: sh.mo[0], from: sh.mo[1] } : null;
      k.born = st - k.life;
      // What the new word moves it by is taken up over the next half second,
      // not in one frame: a gale's gusts, a few centimetres at most.
      if (was) {
        const to = this.point(k, now, {}, true);
        const x = was.x - to.x, y = was.y - to.y, z = was.z - to.z;
        k.slip = Math.hypot(x, y, z) < 40 ? { x, y, z, st: now } : null;
      }
    }
  }

  /**
   * A gun has gone off on the screen: `ids` the rounds that left it, `pts` where
   * its barrels end, at the moment `st`.
   */
  fired(ids, pts, st) {
    if (!ids || !ids.length || !pts || !pts.length) return;
    const lot = { pts: pts.map((p) => ({ x: p.x, y: p.y, z: p.z, taken: 0 })), ids, st, most: Math.ceil(ids.length / pts.length) };
    for (const id of ids) this.births.set(id, lot);
  }

  /** Where the battle's own line has it at `st`, backwards or forwards of the word it came from. */
  point(k, st, out, bare = false) {
    const t = st - k.st;
    let s = t, rate = 1;
    if (k.motor) {
      s = arcTime(k.motor, k.life + t) - arcTime(k.motor, k.life);
      const at = Math.max(0, k.life + t);
      rate = at >= k.motor.burn ? 1 : k.motor.from + ((1 - k.motor.from) * at) / k.motor.burn;
    }
    // The battle goes a tick at a time, so its fall is a hair more than the
    // book's: the same sum here, or a long shot comes out a metre or two high.
    out.x = k.x + k.vx * s + (k.ax * s * (s - DT)) / 2;
    out.z = k.z + k.vz * s + (k.az * s * (s - DT)) / 2;
    out.y = k.y + k.vy * s - (k.g * s * (s + DT * (k.motor ? rate : 1))) / 2;
    out.dx = (k.vx + k.ax * s) * rate;
    out.dy = (k.vy - k.g * s) * rate;
    out.dz = (k.vz + k.az * s) * rate;
    if (k.slip && !bare) {
      const u = (st - k.slip.st) / 0.5;
      if (u >= 1) k.slip = null;
      else if (u >= 0) {
        const w = 1 - u * u * (3 - 2 * u);
        out.x += k.slip.x * w; out.y += k.slip.y * w; out.z += k.slip.z * w;
      }
    }
    return out;
  }

  /**
   * Where round `id` is drawn at `st` and the way it is going, or null when the
   * battle has said nothing of its flight. `hold` is set on one that is not
   * out of its barrel yet, or that has burst.
   */
  at(id, st) {
    const k = this.tracks.get(id);
    if (!k) return null;
    const out = this.out;
    out.hold = false;
    if (st < k.born - 1e-6) { out.hold = true; return out; }
    if (k.fuse && st >= k.born + k.fuse) { out.hold = true; return out; }
    if (!k.drawn) {
      k.drawn = true;
      // First seen a frame or so after it went: let go from the muzzle now, and
      // the frame made up on the way.
      const over = st - k.born;
      k.late = over < 0.35 ? over : 0;
      k.seen = st;
      this.leave(id, k);
    }
    let when = st;
    if (k.late) {
      const u = (st - k.seen) / CATCH_UP;
      if (u >= 1) k.late = 0;
      else when = st - k.late * (1 - u) * (1 - u);
    }
    this.point(k, when, out);
    const o = k.off;
    if (o) {
      const u = (when - k.born) / JOIN;
      if (u >= 1) k.off = null;
      else {
        const w = (1 - u) * (1 - u), d = (-2 * (1 - u)) / JOIN;
        out.x += o.x * w; out.y += o.y * w; out.z += o.z * w;
        // And its nose along the line it is drawn on.
        out.dx += o.x * d; out.dy += o.y * d; out.dz += o.z * d;
      }
    }
    out.age = when - k.born;
    return out;
  }

  /** Off the nearest of its gun's barrels that has not sent its round yet. */
  leave(id, k) {
    const lot = this.births.get(id);
    if (!lot) return;
    this.births.delete(id);
    const from = this.point(k, k.born, {});
    // The ship may be drawn a little ahead of where the battle has her, more than
    // one barrel is from the next: the lot of them is laid over the other first.
    if (!lot.shift) {
      const m = { x: 0, y: 0, z: 0 };
      let n = 0;
      for (const i of lot.ids) {
        const q = this.tracks.get(i);
        if (!q) continue;
        const w = this.point(q, q.born, {});
        m.x += w.x; m.y += w.y; m.z += w.z; n++;
      }
      const c = { x: 0, y: 0, z: 0 };
      for (const p of lot.pts) { c.x += p.x; c.y += p.y; c.z += p.z; }
      const L = lot.pts.length;
      lot.shift = { x: c.x / L - m.x / n, y: c.y / L - m.y / n, z: c.z / L - m.z / n };
      lot.ok = Math.hypot(lot.shift.x, lot.shift.y, lot.shift.z) < 120;
    }
    if (!lot.ok) return;
    from.sx = from.x + lot.shift.x; from.sy = from.y + lot.shift.y; from.sz = from.z + lot.shift.z;
    let best = null, bd = Infinity;
    for (const p of lot.pts) {
      if (p.taken >= lot.most) continue;
      const d = (p.x - from.sx) ** 2 + (p.y - from.sy) ** 2 + (p.z - from.sz) ** 2;
      if (d < bd) { bd = d; best = p; }
    }
    if (!best) return;
    best.taken++;
    k.off = { x: best.x - from.x, y: best.y - from.y, z: best.z - from.z };
  }

  /** Let go of the rounds that have come down: `live` says which are still in the air. */
  sweep(live, st) {
    for (const [id, k] of this.tracks) if (!live.has(id) && k.st < st - 1) this.tracks.delete(id);
    for (const [id, lot] of this.births) if (lot.st < st - 3) this.births.delete(id);
  }
}
