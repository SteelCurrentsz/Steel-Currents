// The way a ship is taken in to a quay, as a track over the water.
//
// She comes in under her own engines and her own rudder, so the way in has to
// be one she can steam: a turn off the course she is on, a straight run, and
// a last turn that brings her out parallel to the quay, a little way off its
// face, with her way coming off her until she lies stopped abreast of her
// berth. That is the shortest track between two headings for anything that
// can only turn so tightly (Dubins, 1957), and it is worked out here, away
// from the battle, as plain geometry.
//
// Headings are the game's: 0 is +Z, and a heading grows toward +X.

const TAU = Math.PI * 2;
const mod = (a) => ((a % TAU) + TAU) % TAU;

/** How far abreast of a berth a stop is made, face to side, with nobody else at the quay. */
export const STAND_OFF = 14;

/** The tightest circle she turns on at harbour speed, with a good margin in hand. */
export function harbourTurn(cls) {
  return Math.max(cls.hull.length * 1.1, (cls.maxSpeed / cls.turnRate) * 1.65);
}

/**
 * Every track from one position and heading to another with one turn, a
 * straight and one turn, on circles of `R`, shortest first.
 */
export function tracks(ax, az, ah, bx, bz, bh, R) {
  const out = [];
  for (const s1 of [1, -1]) {
    for (const s2 of [1, -1]) {
      const c1x = ax + R * s1 * Math.cos(ah), c1z = az - R * s1 * Math.sin(ah);
      const c2x = bx + R * s2 * Math.cos(bh), c2z = bz - R * s2 * Math.sin(bh);
      const dx = c2x - c1x, dz = c2z - c1z;
      const D = Math.hypot(dx, dz);
      const k = R * (s2 - s1);
      if (D < Math.abs(k)) continue;
      const L = Math.sqrt(Math.max(0, D * D - k * k));
      const h = D < 1e-6 ? ah : Math.atan2(dx, dz) - Math.atan2(k, L);
      let t1 = mod(s1 * (h - ah));
      let t2 = mod(s2 * (bh - h));
      // (A hair short of no turn at all is no turn, not a whole circle.)
      if (t1 > TAU - 1e-6) t1 = 0;
      if (t2 > TAU - 1e-6) t2 = 0;
      out.push({ ax, az, ah, R, s1, s2, t1, L, t2, len: (t1 + t2) * R + L });
    }
  }
  return out.sort((p, q) => p.len - q.len);
}

/** A track with `run` metres of straight on the end of it. */
export function withRun(t, run) { return { ...t, run, len: t.len + run }; }

/** Where a track is `s` metres along: `{ x, z, h, k }`, `k` its curvature there. */
export function trackAt(t, s) {
  let x = t.ax, z = t.az, h = t.ah;
  const arc = (sg, d) => {
    const h2 = h + (sg * d) / t.R;
    x += t.R * sg * (Math.cos(h) - Math.cos(h2));
    z -= t.R * sg * (Math.sin(h) - Math.sin(h2));
    h = h2;
  };
  const a1 = t.t1 * t.R;
  arc(t.s1, Math.min(Math.max(0, s), a1));
  if (s < a1) return { x, z, h, k: t.s1 / t.R };
  const d = Math.min(s - a1, t.L);
  x += Math.sin(h) * d; z += Math.cos(h) * d;
  if (s < a1 + t.L) return { x, z, h, k: 0 };
  const a2 = t.t2 * t.R;
  arc(t.s2, Math.min(s - a1 - t.L, a2));
  if (s < a1 + t.L + a2) return { x, z, h, k: t.s2 / t.R };
  const e = s - a1 - t.L - a2;
  return { x: x + Math.sin(h) * e, z: z + Math.cos(h) * e, h, k: 0 };
}
