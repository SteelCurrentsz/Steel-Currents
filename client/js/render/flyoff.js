// Flying one off a flight deck: how she is handled up to the line, and how she runs, lifts off and
// goes, for every propeller carrier (carrier.js) and for the Hornet's B-25s (hornet.js).
//
// Off the film and the paper of the day -- the Navy's own colour film of the Yorktown at war (The
// Fighting Lady, 1944), the National Naval Aviation and museum-ship accounts of a deck's drill, and
// the lifts of the Essex class as they are still worked:
//
//   * a lift moves off slowly, runs, and slows onto its stops, and she gives on her tyres as it
//     lands her;
//   * she rolls where her wheels point, and turns by a brake, about one wheel;
//   * at the line she is held on her brakes while the engine is run right up, tail light, shaking;
//   * let go, she swings a little to the airscrew and is caught on the rudder; her tail comes up a
//     third of the way down the run and she goes the rest of it level;
//   * off the wheels she rides the cushion over the planking, drops a little over the bow as it goes
//     from under her, one wing low and caught, and climbs away with her wheels still coming up.
import { G, WIND_OVER_DECK, DeckRun, stallSpeed, clFor, thrust, drag } from './aero.js';

const clamp = (v, lo, hi) => Math.max(lo, Math.min(hi, v));
export const ease = (k) => { const c = clamp(k, 0, 1); return c * c * (3 - 2 * c); };

/**
 * How each stands, off her model: `[z of her main wheels, how far out they are, how far nose up she
 * sits on her tail wheel]`. Every one is modelled as she sits, so to run level she is turned nose
 * down by that last, about her main wheels.
 */
export const STANCE = {
  hellcat: [2.15, 1.68, 0.2018], dauntless: [1.86, 1.6, 0.2036], devastator: [2.18, 1.7, 0.2696],
  corsair: [2.7, 1.86, 0.2328], zero: [2.5, 1.76, 0.2009], val: [2.91, 1.76, 0.2068],
  suisei: [1.61, 2.31, 0.19], bf109: [2.15, 0.95, 0.228], ju87c: [2.61, 1.47, 0.2247], ju87d: [2.61, 1.47, 0.2247],
  avenger: [2.82, 1.74, 0.1607], wildcat: [2.77, 0.96, 0.1977], seafire: [2.7, 0.92, 0.1949],
  firefly: [3.09, 2.12, 0.18], b5n: [2.46, 2.2, 0.1874], tenzan: [2.75, 2.52, 0.1909], a5m: [2.64, 1.28, 0.1638],
  b4y: [2.94, 1.36, 0.2427], d373: [2.1, 1.36, 0.2783], ln401: [2.82, 1.55, 0.2206], pl7: [2.3, 2.03, 0.2308],
  re2001: [2.46, 1.61, 0.2195], re2001g: [2.46, 1.61, 0.2195],
  // On a nose wheel: she sits level, and is rotated about her main wheels.
  mitchell: [1.08, 2.89, 0],
};
/** How far nose up a type sits on a deck, which is in her model whatever she is doing. */
export const sitsUp = (kind) => (STANCE[kind] ? STANCE[kind][2] : 0);

/** How long after she has crossed the bow she is handed to the sky, at the least. */
const AWAY = 2.4;

/**
 * Her run and her first moments off it, integrated once and read off: `rows` of
 * `[distance, height, pitch, off the wheels, speed over the deck, roll, yaw, across]` every `dt`
 * from the brakes, all in her model's own terms. `bow` is when she crosses the bow and `lift` how
 * much deck she used.
 */
export function flyoffProfile(aero, deckAhead, kind = null) {
  const dt = 1 / 120;
  const [wz, , sit] = STANCE[kind] || [2, 1.6, 0];
  const run = new DeckRun(aero);
  // Which way she swings and which wing drops, the same every time for one type.
  const hand = (kind || '').length % 2 ? 1 : -1;
  const rows = [[0, 0, 0, 0, 0, 0, 0, 0]];
  let t = 0, s = 0, v = 0, y = 0, vy = 0, bow = -1, off = -1, lift = 0;
  let up = 0, upV = 0;          // how far her nose is from where she sat, as an angle, and how fast it goes
  let yaw = 0, x = 0;
  const level = -(sit - 0.035); // her tail up: not quite level, which is how they were held down
  while (t < 30) {
    t += dt;
    let want, stiff = 3.4, damp = 0.85;
    if (off < 0) {
      run.step(dt);
      s = run.run; v = run.airspeed;
      const q = v / run.vr;
      // On her tail until the elevator has the air to lift it; then up, and level to the end of it.
      if (sit > 0) want = level * ease((q - 0.6) / 0.16);
      // On a nose wheel: down on it, and lifted off it at the end.
      else { want = 0.1 * ease((q - 0.9) / 0.1); stiff = 4; }
      // The jerk of the brakes coming off: her nose lifts and comes back.
      want += 0.012 * Math.exp(-t * 2.2) * Math.sin(t * 7);
      if (run.flying || s >= deckAhead) { off = t; lift = s; }
      // The airscrew swings her, and the rudder has her back.
      yaw = hand * 0.035 * Math.sin(Math.min(Math.PI * 2, t * 1.7)) * Math.exp(-t * 0.75);
    } else {
      const cl = clFor(aero, v), T = thrust(aero, v), D = drag(aero, v, cl);
      const best = Math.max(0.02, (T - D) / (aero.mass * G));
      if (s < deckAhead) {
        // Off the wheels with deck still under her: held down a couple of metres over it for the
        // speed, unless there is so much of it that she is away before she comes to the end.
        want = -sit + 0.115;
        const held = (1.9 - y) * 1.5;
        vy += ((t - off > 3.2 ? Math.max(1.4, v * Math.min(0.07, best)) : held) - vy) * Math.min(1, dt * (t - off > 3.2 ? 1.2 : 2.6));
      } else {
        if (bow < 0) bow = t;
        const k = t - bow;
        // The cushion goes with the bow: she sinks a little, more if she went off slow, and flies out of it.
        const slow = clamp((run.vr - v) / run.vr, 0, 0.3);
        want = -sit + 0.13 + 0.05 * ease(k / 1.5);
        if (k < 1.5 && y < 3.2) vy += (-(2.2 + 14 * slow) * Math.sin(Math.PI * Math.min(1, k / 1.5)) - vy) * Math.min(1, dt * 4);
        else vy += (Math.max(1.8, v * Math.min(0.2, best)) - vy) * Math.min(1, dt * 1.8);
        yaw += (0 - yaw) * Math.min(1, dt * 2);
      }
      v += ((T - D) / aero.mass - G * (vy / Math.max(1, v))) * dt;
      v = Math.max(stallSpeed(aero) * 0.95, v);
      // Over the deck, which has the wind she is running into with it.
      s += Math.max(0, Math.sqrt(Math.max(0, v * v - vy * vy)) - WIND_OVER_DECK) * dt;
      y += vy * dt;
      stiff = 2.6; damp = 1;
    }
    upV += ((want - up) * stiff * stiff - upV * 2 * damp * stiff) * dt;
    up += upV * dt;
    const ground = off < 0 ? run.v : v - WIND_OVER_DECK;
    x += Math.sin(yaw) * ground * dt * 0.35;
    // The torque leans her a little on the run; in the air one wing goes down and is caught.
    const a = off < 0 ? 0 : t - off;
    const roll = off < 0 ? -hand * 0.008 * ease(t / 0.6) * (1 - ease((v / run.vr - 0.6) / 0.4))
      : hand * 0.085 * Math.sin(Math.min(Math.PI * 2, a * 1.9)) * Math.exp(-a * 0.35);
    // Turned about her main wheels while they are on the deck, and about herself once they are not.
    const pivot = wz * Math.sin(-up);
    rows.push([s, y + pivot, up, off < 0 ? 0 : 1, ground, roll, yaw, x]);
    if (vy > 0.9 && ((bow >= 0 && t - bow > AWAY) || (off >= 0 && (t - off > 6.5 || (t > 14.5 && t - off > 2.8))))) break;
  }
  // When her pilot starts her wheels up: off the bow, or well up over the deck.
  const legs = Math.min(bow < 0 ? Infinity : bow, off + 1.6);
  return { dt, rows, vr: run.vr - WIND_OVER_DECK, bow, lift, off, legs, kind };
}

/** A row `k` seconds in, between the two either side of it. */
export function rowAt(pr, k, out = []) {
  const f = clamp(k / pr.dt, 0, pr.rows.length - 1), i = Math.min(pr.rows.length - 2, Math.floor(f)), u = f - i;
  const a = pr.rows[i], b = pr.rows[i + 1];
  for (let j = 0; j < a.length; j++) out[j] = a[j] + (b[j] - a[j]) * u;
  out[3] = a[3];
  return out;
}

/** Her legs, `k` seconds after her pilot has started them (`legs` of her profile): left down for a moment, then up, one after the other in time with the rest. */
export const legsUp = (k) => clamp((k - 0.5) / 3.4, 0, 1);

/**
 * `d` metres from a stand to a stand: worked up to at `acc`, held at no more than `vmax`, taken off
 * at `dec`. `at(t)` says how far she has got, how fast she is going, and how hard she is braking.
 */
export function roll(d, vmax, acc = 1.0, dec = 1.5) {
  const v = Math.min(vmax, Math.sqrt((2 * d * acc * dec) / (acc + dec)));
  const ta = v / acc, td = v / dec, tc = Math.max(0, d - (v * ta) / 2 - (v * td) / 2) / Math.max(1e-6, v);
  const T = ta + tc + td;
  return {
    T, v,
    at(t) {
      if (t <= 0) return { s: 0, v: 0, b: 0 };
      if (t < ta) return { s: (acc * t * t) / 2, v: acc * t, b: -acc };
      if (t < ta + tc) return { s: (v * ta) / 2 + v * (t - ta), v, b: 0 };
      if (t < T) { const r = T - t; return { s: d - (dec * r * r) / 2, v: dec * r, b: dec }; }
      return { s: d, v: 0, b: 0 };
    },
  };
}

/** A way over the deck from a to b, heading `ha` leaving and `hb` arriving, walked by the metre. */
export function way(a, ha, b, hb, reach = 0.42) {
  const d = Math.hypot(b[0] - a[0], b[1] - a[1]) * reach;
  const p1 = [a[0] + Math.sin(ha) * d, a[1] + Math.cos(ha) * d], p2 = [b[0] - Math.sin(hb) * d, b[1] - Math.cos(hb) * d];
  const pts = [], run = [0], N = 40;
  for (let i = 0; i <= N; i++) {
    const u = i / N, w = 1 - u;
    const f = (k) => w * w * w * a[k] + 3 * w * w * u * p1[k] + 3 * w * u * u * p2[k] + u * u * u * b[k];
    const g = (k) => 3 * w * w * (p1[k] - a[k]) + 6 * w * u * (p2[k] - p1[k]) + 3 * u * u * (b[k] - p2[k]);
    let h = Math.atan2(g(0), g(1));
    if (i) { const was = pts[i - 1][2]; h = was + Math.atan2(Math.sin(h - was), Math.cos(h - was)); }
    pts.push([f(0), f(1), h]);
    if (i) run.push(run[i - 1] + Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]));
  }
  const length = run[N];
  return {
    length,
    at(s) {
      let i = 1;
      while (i < N && run[i] < s) i++;
      const u = clamp((s - run[i - 1]) / Math.max(1e-6, run[i] - run[i - 1]), 0, 1), p = pts[i - 1], q = pts[i];
      return { x: p[0] + (q[0] - p[0]) * u, z: p[1] + (q[1] - p[1]) * u, yaw: p[2] + (q[2] - p[2]) * u };
    },
  };
}

/** The moments of a launch before the run, in the drill's own seconds. */
const DOWN = 1.8, RISE = 4.6, START = 1.5, SETTLE = 0.5, RUNUP = 2.6, TURN = 3.4;

/** A lift's way up: off slowly, running, slowed onto its stops, and a hand's give as it takes them. */
export function liftRise(u) {
  const a = 0.24, b = 0.3, v = 1 / (1 - a / 2 - b / 2);
  if (u <= 0) return 0;
  if (u >= 1) return 1;
  if (u < a) return (v * u * u) / (2 * a);
  if (u < 1 - b) return v * (u - a / 2);
  return 1 - (v * (1 - u) * (1 - u)) / (2 * b);
}

/**
 * Everything a launch does before the brakes come off, as one timetable: `raw` seconds of it from
 * `start` (nought is the lift leaving the bottom), and `pose(w)` where she is at any moment.
 *
 * `from` is where she stands on her lift, `yaw` which way; `to` the line, dead down the deck.
 * `mode` is how she gets there: 'on' ahead to it under her own power, 'pushed' back to it by hand
 * tail first, or 'back' down the deck nose aft and about on one wheel.
 */
export function handling({ from, yaw, to, mode, kind, folds = true, path = null }) {
  const [wz, track] = STANCE[kind] || [2, 1.6];
  const legs = [];
  const own = mode !== 'pushed';
  // One of a deckload is on the deck already, and has only a `path` to taxi.
  const rise = path ? 0 : RISE, start = path ? 2.8 : START;
  let w = rise + (own ? start : 0.4);
  const leg = (T, at, o = {}) => { legs.push({ w0: w, T, at, ...o }); w += T; };
  if (path) {
    const r = roll(Math.max(0.01, path.length), 3.4, 0.8, 1.2);
    leg(r.T, (t) => { const q = r.at(t); return { ...path.at(q.s), v: q.v, b: q.b }; });
    const p = path.at(0);
    from = [p.x, p.z]; yaw = p.yaw;
  } else if (mode === 'back') {
    // About on her port wheel, so that she ends with her nose down the line: aft to where that wheel is.
    const stop = [to[0] + 2 * track, to[1] + 2 * wz];
    const p = way(from, yaw, stop, Math.PI), r = roll(p.length, 4.6);
    leg(r.T, (t) => { const q = r.at(t); return { ...p.at(q.s), v: q.v, b: q.b }; });
    const P = [to[0] + track, to[1] + wz];
    leg(TURN, (t) => {
      const h = Math.PI * (1 - ease(t / TURN));
      const c = Math.cos(h), n = Math.sin(h);
      return { x: P[0] - (track * c + wz * n), z: P[1] - (-track * n + wz * c), yaw: h, v: 1.6 * Math.sin((Math.PI * t) / TURN), b: 0 };
    }, { turn: true });
  } else if (mode === 'pushed') {
    if (yaw) leg(2.0, (t) => ({ x: from[0], z: from[1], yaw: yaw * (1 - ease(t / 2.0)), v: 0.4, b: 0 }));
    const d = Math.hypot(to[0] - from[0], to[1] - from[1]), r = roll(d, 2.6, 0.9, 1.2);
    leg(r.T, (t) => { const q = r.at(t), u = d > 0 ? q.s / d : 1; return { x: from[0] + (to[0] - from[0]) * ease(u), z: from[1] + (to[1] - from[1]) * u, yaw: 0, v: q.v, b: -q.b * 0.5 }; });
  } else {
    const p = way(from, yaw, to, 0), r = roll(p.length, 4.2);
    leg(r.T, (t) => { const q = r.at(t); return { ...p.at(q.s), v: q.v, b: q.b }; });
  }
  const stopped = w, first = legs[0].w0;
  const last = legs[legs.length - 1];
  const settle = own ? SETTLE : START;
  const line = stopped + settle, end = line + RUNUP;
  // Her wings go out once she is clear of the lift, and not before she has slowed for it.
  const out0 = mode === 'back' ? last.w0 + 0.4 * last.T : first + 0.45 * (stopped - first), out1 = Math.max(out0 + 2.6, stopped + 0.3);
  const engine = path ? 0 : own ? RISE - 0.9 : stopped - 0.4;
  return {
    start: path ? 0 : -DOWN, rise, wait: rise + (own ? start : 0), line, end, engine, clear: path ? 0 : first + 1.2, mode, kind,
    pose(k, o = {}) {
      o.x = from[0]; o.z = from[1]; o.yaw = yaw; o.pitch = 0; o.roll = 0; o.speed = 0; o.power = 0.14;
      o.lift = path ? 1 : k <= 0 ? 0 : liftRise(k / RISE);
      o.wings = folds && !path ? ease((k - out0) / (out1 - out0)) : 1;
      // On her tyres: as the lift lands her on its stops, each time she is braked, and as she is let go.
      const nod = (since, a, f = 8.5) => (since > 0 ? a * Math.exp(-since * 2.8) * Math.sin(since * f) : 0);
      o.bob = -0.035 * (k > RISE && !path ? Math.exp(-(k - RISE) * 4) * Math.sin((k - RISE) * 11) : 0);
      for (const l of legs) {
        if (k < l.w0) break;
        const t = Math.min(l.T, k - l.w0), q = l.at(t);
        o.x = q.x; o.z = q.z; o.yaw = q.yaw;
        if (k < l.w0 + l.T) {
          o.speed = q.v;
          // Down on her nose as the brakes bite, and never quite still over the planking.
          o.pitch = -0.009 * clamp(q.b, -1, 1.5) + 0.0025 * Math.sin((q.x + q.z) * 2.3);
          o.roll = 0.004 * Math.sin((q.x - q.z) * 1.7) + (l.turn ? 0.014 * Math.sin((Math.PI * t) / l.T) : 0);
          o.power = l.turn ? 0.42 : own ? 0.2 + 0.18 * Math.exp(-t * 0.9) : 0;
        }
      }
      o.pitch += nod(k - stopped, -0.016);
      if (k > line) {
        const u = (k - line) / RUNUP;
        // Right up, on her brakes: her tail light, shaking, leant to the airscrew.
        o.power = Math.max(o.power, 0.14 + 0.86 * ease(u / 0.55));
        const f = o.power * ease(u / 0.4), tk = k * 6.283;
        o.pitch += -0.014 * f + f * (0.0022 * Math.sin(tk * 5.1) + 0.0016 * Math.sin(tk * 7.7 + 1));
        o.roll += f * (0.006 + 0.0015 * Math.sin(tk * 6.3));
        o.bob += f * 0.006 * Math.sin(tk * 5.9);
      }
      return o;
    },
  };
}

/**
 * The clock of one launch. `dur` is how long the simulation gives her from the order (`t0`) to being
 * put in the air; the run is flown in its own time at the end of it, and what comes before is worked
 * at whatever pace is left -- but never dawdled over: time to spare is spent held at the line.
 * `w0` is how far on she already was when the order came.
 */
export function timetable(H, flown, dur, w0 = H.start) {
  const before = Math.max(Math.min(5, dur * 0.4), dur - flown);
  const fly = flown / Math.max(0.5, dur - before);
  const raw = H.end - w0;
  const pace = Math.max(0.92, raw / before);
  const toLine = Math.max(0, H.line - w0) / pace, runUp = (H.end - Math.max(w0, H.line)) / pace;
  const spare = Math.max(0, before - toLine - runUp);
  return {
    before, pace, dur,
    /** `[seconds of the drill, seconds of the run]`, the run -1 until she is let go. */
    at(el) {
      if (el >= before) return [H.end, (el - before) * fly];
      if (el < toLine) return [w0 + Math.max(0, el) * pace, -1];
      if (el < toLine + spare) return [Math.max(w0, H.line), -1];
      return [Math.max(w0, H.line) + (el - toLine - spare) * pace, -1];
    },
  };
}
