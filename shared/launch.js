// How each guided missile leaves its launcher and gets up to speed.
//
// As the real ones do (the owner's asking, 27 Dec 2026; for five days before it
// every one of them was thrown out cold):
//
//   hot   the motor is lit in the cell, the box or the canister, and the missile
//         flies out on it. The Mk 41 (its exhaust turns round in a plenum under
//         the cells and comes up between the two rows of them in a sheet of
//         flame), the Tomahawk's box, the Harpoon's canister, the Sylver, the
//         Mk 29 and Mk 49, the Moskit's and Vulkan's containers, and the Granit,
//         whose tube is first flooded with sea water, so that what comes out
//         round it is steam.
//   cold  a charge of gas throws the missile up out of its tube like a cork with
//         nothing burning, it slows against its own weight clear of the ship, and
//         only then does its motor light: the S-300F and the Kinzhal. And the
//         Mistral, whose little first motor is burnt out before it leaves the
//         tube, at 40 m/s, and whose real one lights some fifteen metres off.
//
// Timed frame by frame off two Russian Defence Ministry films of ships firing
// Redut cells, the frigate Admiral Golovko (Barents Sea, 24 Sep 2024) and the
// corvette Stoikiy (Baltic, 20 Sep 2023): the round goes out of the cell at
// close to 50 m/s on a thick column of dark brown gas, is already leaning over
// at the top of it, and lights about 0.9 s after it left. The
// Kinzhal here is near that; the heavier S-300F is thrown slower.
//
// Off an arm (Uragan, Osa) the motor lights on the rail.
//
// From there it is a rocket: thrust along its body, its own weight, and the
// air turning it to go the way it points -- hardly at all at ten metres a
// second and very firmly at two hundred. So a Tomahawk, which weighs a ton and
// a half and has a booster that barely beats that, wallows up and leans over
// while a Standard is gone.
//
// Everything is in metres, seconds and radians. The figures are rounded from
// what is published or can be worked out from published weights and thrusts.

const G = 9.81;

/**
 * Each kind off a ship.
 *   open    seconds its lid takes to open before anything moves
 *   eject   cold: the speed it is thrown out at
 *   light   cold: seconds after it clears the mouth that the motor lights
 *   push    what the booster gives it, m/s2 (thrust over weight)
 *   burn    seconds the booster burns
 *   clear   seconds after clearing the mouth before it starts to turn over
 *   tip     how fast it turns over, rad/s
 *   wet     hot, out of a flooded tube: steam
 *   climb   the pitch it climbs out at, for a missile that is not going for
 *           something in the air
 *   sep     its booster drops off when it is out
 *   wings   seconds after launch that its wings come out
 *   sustain m/s2 its engine gives it after the booster
 *   coast   it has no engine after the booster: it slows from there
 */
export const LAUNCH = {
  // ---- the Mk 41 and the Mk 143 box
  tomahawk: { open: 0.9, push: 17.5, burn: 12, clear: 0.9, tip: 0.24, climb: 0.2, sep: true, wings: 12.6, sustain: 4, turbine: true },
  sm2: { open: 0.8, push: 190, burn: 4.5, clear: 0.25, tip: 1.9, climb: 0.6, coast: true },
  sm2er: { open: 0.8, push: 130, burn: 6, clear: 0.3, tip: 1.6, climb: 0.7, sep: true, sustain: 60, coast: true },
  sm3: { open: 0.8, push: 130, burn: 6, clear: 0.3, tip: 1.6, climb: 0.9, sep: true, sustain: 90, coast: true },
  asroc: { open: 0.8, push: 90, burn: 6, clear: 0.4, tip: 0.9, climb: 0.76 },
  // ---- Sylver A43: the quickest off the deck of any of them
  aster15: { open: 0.7, push: 330, burn: 2.6, clear: 0.15, tip: 3.4, climb: 0.6, sep: true, sustain: 40, coast: true },
  // ---- canisters, cocked up over the side
  harpoon: { open: 0.15, push: 92, burn: 2.9, clear: 0.35, tip: 0.35, climb: 0.3, sep: true, wings: 0.15, sustain: 12, turbine: true },
  sunburn: { open: 1.6, push: 150, burn: 4, clear: 0.35, tip: 0.35, climb: 0.2, wings: 0.25, sustain: 60 },
  vulcan: { open: 2.0, push: 55, burn: 8, clear: 0.6, tip: 0.3, climb: 0.22, sep: true, wings: 0.4, sustain: 50, turbine: true },
  granit: { open: 2.0, push: 55, burn: 8, clear: 0.7, tip: 0.4, climb: 0.22, sep: true, wings: 0.5, sustain: 60, turbine: true, wet: true },
  // ---- the revolving drums under her deck, thrown out cold
  s300: { open: 1.1, eject: 32, light: 1.1, push: 260, burn: 8, clear: 1.0, tip: 1.5, climb: 0.7, wings: 0.2, coast: true },
  kinzhal: { open: 0.8, eject: 30, light: 0.9, push: 300, burn: 4, clear: 0.5, tip: 2.6, climb: 0.6, wings: 0.2, coast: true },
  // ---- off an arm or out of a trained launcher
  uragan: { open: 0, push: 210, burn: 4.5, clear: 0.15, tip: 1.6, climb: 0.5, rail: 3.5, coast: true },
  osa: { open: 1.4, push: 260, burn: 2, clear: 0.15, tip: 1.8, climb: 0.5, rail: 2.2, wings: 0.1, sustain: 30, coast: true },
  essm: { open: 0, push: 280, burn: 3, clear: 0.15, tip: 2, climb: 0.5, rail: 3.8, coast: true },
  ram: { open: 0, push: 330, burn: 2.1, clear: 0.12, tip: 2.4, climb: 0.5, rail: 2.9, wings: 0.05, coast: true },
  mistral: { open: 0, eject: 40, light: 0.35, push: 420, burn: 2.4, clear: 0.4, tip: 2.6, climb: 0.5, rail: 1.8, wings: 0.05, coast: true },
};

/**
 * Each kind off an aeroplane. `drop` is how long it falls before its motor
 * lights: a Sidewinder runs straight off its rail burning, an anti-ship
 * missile is shoved clear of the pylon and falls away under the wing first.
 * `push` and `sustain` as above.
 */
const RAIL = { drop: 0, coast: true };
export const AIR_LAUNCH = {
  aim9: { ...RAIL, push: 230, burn: 3 },
  aim120: { drop: 0.35, push: 170, burn: 6, coast: true },
  meteor: { drop: 0.35, push: 180, burn: 3, sustain: 40, turbine: true },
  micair: { ...RAIL, push: 260, burn: 3 },
  micaem: { drop: 0.3, push: 260, burn: 3, coast: true },
  r27er: { ...RAIL, push: 170, burn: 7 },
  r27et: { ...RAIL, push: 170, burn: 7 },
  r77: { drop: 0.4, push: 190, burn: 5, coast: true },
  r73: { ...RAIL, push: 230, burn: 3 },
  r60: { ...RAIL, push: 240, burn: 3 },
  iglav: { drop: 0.25, push: 260, burn: 2, tube: true, coast: true },
  agm65: { drop: 0, push: 75, burn: 3 },
  kh25: { drop: 0, push: 70, burn: 4 },
  kh29: { drop: 0.5, push: 60, burn: 4 },
  kh38: { drop: 0.5, push: 70, burn: 5 },
  kh31a: { drop: 0.55, push: 160, burn: 3.5, sustain: 70 },
  kh31p: { drop: 0.55, push: 160, burn: 3.5, sustain: 70 },
  vikhr: { drop: 0, push: 260, burn: 2, tube: true, wings: 0.1 },
  ataka: { drop: 0, push: 240, burn: 2, tube: true, wings: 0.1 },
  penguin: { drop: 0.7, push: 90, burn: 2.5, wings: 0.5 },
  agm84: { drop: 1.0, push: 14, burn: 0, sustain: 14, turbine: true },
  am39: { drop: 1.0, push: 60, burn: 3, sustain: 15 },
  anl: { drop: 0.8, push: 60, burn: 3, sustain: 15 },
  kh35: { drop: 1.0, push: 14, burn: 0, sustain: 14, turbine: true },
  hammer: { drop: 0.9, push: 40, burn: 5, wings: 0.5 },
  scalp: { drop: 1.4, push: 12, burn: 0, sustain: 12, wings: 0.8, turbine: true },
  agm86: { drop: 1.8, push: 10, burn: 0, sustain: 10, wings: 0.9, turbine: true },
};

/**
 * Launchers that train: a Mk 29's box of eight, a Mk 49's of twenty-one, a
 * Sadral's six. Told to fire, one swings onto the bearing and tilts up first,
 * and the missile goes out of one of its cells, never past it.
 *   up     its trunnions, metres over the height her datasheet gives its rail
 *   lay    how far it is tilted up to fire
 *   face   from its trunnions to the front of its cells, and to the back of them
 *   cells  each cell, across and up from its trunnions
 */
const rows = (dy, dx, ...n) => n.flatMap((k, j) => Array.from({ length: k }, (_, i) => [(i - (k - 1) / 2) * dx, (j - (n.length - 1) / 2) * dy]));
export const TRAINED = {
  essm: { up: -1.15, lay: 0.62, face: 2.0, back: 1.95, cells: rows(0.59, 0.57, 4, 4) },
  ram: { up: -0.68, lay: 0.45, face: 1.54, back: 1.38, cells: rows(0.29, 0.31, 3, 5, 5, 5, 3) },
  mistral: { up: -0.49, lay: 0.62, face: 0.97, back: 0.96, cells: rows(0.96, 0.23, 2, 2, 2).map(([x, y]) => [x, y + 0.07]) },
};
/** How fast a launcher trains and tilts, rad/s, and how long it settles before it fires. */
export const TRAIN_RATE = 1.6, TILT_RATE = 1.1, SETTLE = 0.2;
/** How long a launcher takes to come onto `b` from `from`, tilting up `lift` as it goes. */
export const trainTime = (from, b, lift) => Math.max(Math.abs(Math.atan2(Math.sin(b - from), Math.cos(b - from))) / TRAIN_RATE, lift / TILT_RATE) + SETTLE;
/**
 * Cell `c` of a launcher standing at rail [x, y, z] and laid on `b`, in her
 * frame: `at` the middle of the round in it, `mouth` where it comes out, the
 * unit vector `d` it goes along, and how long the cell is.
 */
export function cellOf(kind, [x, y, z], b, c = 0) {
  const T = TRAINED[kind];
  if (!T) return null;
  const [cx, cy] = T.cells[((c % T.cells.length) + T.cells.length) % T.cells.length];
  const sb = Math.sin(b), cb = Math.cos(b), se = Math.sin(T.lay), ce = Math.cos(T.lay);
  const d = { x: sb * ce, y: se, z: cb * ce };
  const at = { x: x + cb * cx - sb * se * cy, y: y + T.up + ce * cy, z: z - sb * cx - cb * se * cy };
  const mouth = { x: at.x + d.x * T.face, y: at.y + d.y * T.face, z: at.z + d.z * T.face };
  return { at, mouth, d, elev: T.lay, len: T.face + T.back };
}

const PLAIN = { open: 0.3, push: 90, burn: 3, clear: 0.3, tip: 0.8, climb: 0.3, sustain: 40 };
const PLAIN_AIR = { drop: 0.5, push: 90, burn: 3 };
/** How a kind leaves a ship. */
export const launchOfKind = (kind) => LAUNCH[kind] || PLAIN;
/** How it leaves an aeroplane. */
export const dropOfKind = (kind) => AIR_LAUNCH[kind] || PLAIN_AIR;

/** What is coming out of its tail: 0 nothing, 1 its booster, 2 a sustainer's flame, 3 a turbine's or ramjet's heat. */
export function burning(kind, air, t) {
  const P = air ? dropOfKind(kind) : launchOfKind(kind);
  const lit = air ? P.drop : P.eject ? P.light : 0;
  if (t < lit) return 0;
  if (t < lit + P.burn) return 1;
  if (P.turbine) return 3;
  return P.sustain && !P.coast ? 2 : 0;
}

/** A unit vector along a heading and a pitch. */
export const along = (h, p) => ({ x: Math.sin(h) * Math.cos(p), y: Math.sin(p), z: Math.cos(h) * Math.cos(p) });
/** Its heading, or `was` for a line standing on end, which has none. */
const headingOf = (v, was) => (Math.hypot(v.x, v.z) < 0.04 * Math.hypot(v.x, v.y, v.z) ? was : Math.atan2(v.x, v.z));

/** Turn the unit vector `b` toward `w` by no more than `a` radians. */
function swing(b, w, a) {
  const dot = Math.max(-1, Math.min(1, b.x * w.x + b.y * w.y + b.z * w.z));
  const off = Math.acos(dot);
  if (off <= a || off < 1e-4) return { ...w };
  // The part of `w` square to `b`: the way it turns.
  let x = w.x - b.x * dot, y = w.y - b.y * dot, z = w.z - b.z * dot;
  const n = Math.hypot(x, y, z) || 1;
  const c = Math.cos(a), s = Math.sin(a) / n;
  x = b.x * c + x * s; y = b.y * c + y * s; z = b.z * c + z * s;
  const l = Math.hypot(x, y, z) || 1;
  return { x: x / l, y: y / l, z: z / l };
}

/** How firmly the air makes it go the way it points, a second, at `v` metres a second. */
const grip = (v) => Math.min(7, v * 0.022);

/**
 * One tick of a missile still in its tube, sliding up it from `m.in` metres
 * under the mouth. Returns true once its middle is out at the mouth.
 */
export function slideOut(m, P, dt, elev) {
  // Thrown out, the gas has it at its full speed by the mouth; lit, it has
  // its thrust less its own weight along the tube.
  const a = P.eject ? (P.eject * P.eject) / (2 * m.run) : Math.max(2, P.push - G * Math.sin(elev));
  m.speed += a * dt;
  m.in -= m.speed * dt;
  return m.in <= 0;
}

/** Let it go from the mouth: its own way along the tube, and the ship's. */
export function letGo(m, vx, vz) {
  const b = along(m.heading, m.pitch);
  m.b = b;
  m.v = { x: b.x * m.speed + vx, y: b.y * m.speed, z: b.z * m.speed + vz };
}

/**
 * One tick of a missile clear of its tube and still being got onto its way:
 * `want` the unit vector it is to point along, `t` the seconds since it
 * cleared. Moves it, and leaves its heading, pitch and speed as the way it is
 * going, which is not yet the way it points (`m.b`).
 */
export function boost(m, P, want, t, dt, top) {
  const lit = !P.eject || t >= P.light;
  if (want && t >= P.clear) m.b = swing(m.b, want, P.tip * dt);
  const b = m.b, v = m.v;
  const a = lit && t < (P.eject ? P.light : 0) + P.burn ? P.push : 0;
  v.x += b.x * a * dt; v.y += (b.y * a - G) * dt; v.z += b.z * a * dt;
  const on = v.x * b.x + v.y * b.y + v.z * b.z;
  if (on > 0) {
    const k = 1 - Math.exp(-grip(on) * dt);
    v.x += (b.x * on - v.x) * k; v.y += (b.y * on - v.y) * k; v.z += (b.z * on - v.z) * k;
  }
  let s = Math.hypot(v.x, v.y, v.z);
  if (s > top) { const f = top / s; v.x *= f; v.y *= f; v.z *= f; s = top; }
  m.x += v.x * dt; m.y += v.y * dt; m.z += v.z * dt;
  m.speed = s;
  m.travelled += s * dt;
  m.heading = headingOf(v, m.heading);
  m.pitch = Math.asin(Math.max(-1, Math.min(1, v.y / Math.max(0.1, s))));
}

/** The way it points, for drawing it: along its body while it is being turned over, along its way after. */
export function nose(m) {
  if (!m.b) return { h: m.heading, p: m.pitch };
  return { h: headingOf(m.b, m.heading), p: Math.asin(Math.max(-1, Math.min(1, m.b.y))) };
}

/** How far off the way it is going the way it points still is, in radians. */
export function skew(m) {
  const s = Math.max(0.1, Math.hypot(m.v.x, m.v.y, m.v.z));
  return Math.acos(Math.max(-1, Math.min(1, (m.v.x * m.b.x + m.v.y * m.b.y + m.v.z * m.b.z) / s)));
}
