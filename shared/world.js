// Battlefield generation. Both ends build the identical map from a seed: the
// server for collision and line of sight, the client for the visible islands.

import { makeRng, dist, TAU } from './math.js';
import { coastFor } from './coast.js';
import { raiseWorks, worksGround, worksHard, worksCeiling, pristine, wallAt } from './works.js';

// Default half-width of the battlefield, in metres from centre to border. A
// custom battle sets its own from the sea room where the pin was dropped; this
// is what everything else gets.
export const MAP_HALF = 7000;
// Seventy thousand yards on a side is the largest battlefield the game will
// lay out, which is 32,004 m from the centre to the border.
export const MAP_HALF_MAX = 32004;   // 70,000 yd
export const MAP_HALF_MIN = 3000;
export const SEA_LEVEL = 0;

export const MAP_PRESETS = [
  { id: 'north_atlantic', name: 'North Atlantic', islands: 5, time: 'dusk', sea: 3 },
  { id: 'solomon_narrows', name: 'Solomon Narrows', islands: 11, time: 'night', sea: 1 },
  { id: 'coral_shelf', name: 'Coral Shelf', islands: 8, time: 'day', sea: 2 },
  // Open water, and nothing else: no island, no reef, no coast. A battle set
  // in the open ocean is fought out of sight of land, wherever on the chart it
  // was berthed.
  { id: 'open_ocean', name: 'Open Ocean', islands: 0, time: 'day', sea: 4, open: true },
];

/** Whether a theatre (or a world raised in one) is fought out of sight of land. */
export function isOpenSea(of) {
  const id = typeof of === 'string' ? of : of?.preset ?? of?.id;
  return !!getPreset(id)?.open && getPreset(id).id === id;
}

/**
 * Which way a chart draws the battlefield's x: -1, so world -x (east) is to the
 * right with north up -- which is how the sea itself looks from overhead.
 *
 * A chart drawn with +x to the right is the battle in a mirror: every contact on
 * the wrong side of her, and every bow turned the wrong way round. Anything
 * that puts the battlefield on a flat screen goes through this one number.
 */
export const CHART_X = -1;

export function getPreset(id) {
  return MAP_PRESETS.find((m) => m.id === id) || MAP_PRESETS[0];
}

// ---------------------------------------------------------------------------
// From a place on the chart to a battlefield
// ---------------------------------------------------------------------------
//
// Three numbers turn a spot a captain picked into the battlefield he will fight
// over: which theatre it is, what seed lays the islands out, and how far the
// borders are from the middle. They live here rather than in whichever screen
// happened to need them first, because *every* screen has to agree — the chart
// he chooses on, the plan he lays his fleet out on, and the sea he arrives in.
// A different answer on any of them is a different map.

/** How many metres across the largest battlefield the game will lay out. */
export const BATTLE_MAX_M = MAP_HALF_MAX * 2;

/**
 * Which theatre a stretch of sea is fought as.
 *
 * By sea room rather than by the size of the box the captain drew: a small
 * action in the middle of the Atlantic is still fought in open water.
 */
export function theatreFor({ lat = 0, room, km = 0 } = {}) {
  if (Math.abs(lat) > 48) return 'north_atlantic';
  const m = (room ?? km) * 1000;
  if (m < BATTLE_MAX_M * 0.45) return 'solomon_narrows';
  if (m < BATTLE_MAX_M * 0.85) return 'coral_shelf';
  return 'open_ocean';
}

/** The same berth lays out the same island field every time, so the seed is
 *  the position rather than the clock. */
export function battlefieldSeed(lon, lat) {
  return (Math.round((lon + 180) * 4096) * 131071
    + Math.round((lat + 90) * 4096)) >>> 0;
}

/** Half the width of the battlefield a box of `km` across is fought over. */
export function battlefieldHalf(km) {
  return Math.max(MAP_HALF_MIN, Math.min(MAP_HALF_MAX, ((km || 0) * 1000) / 2));
}

// ---------------------------------------------------------------------------
// Islands
// ---------------------------------------------------------------------------
//
// An island is a shape, not a circle. Its outline is a rim of radii taken at
// even bearings round its middle, and everything that has to know where the
// island is -- the hull that runs aground on it, the shell that lands on it,
// the sight line it breaks, the ground a coast battery is built on, the mesh
// the renderer raises and the outline the chart draws -- reads that one rim.
// So they cannot disagree with each other, which is what a circle for the
// simulation and a jagged silhouette for the renderer used to do.

/** How many bearings the rim is sampled at. */
const RIM_N = 24;

/**
 * A rim of `RIM_N` radii around a mean of `r`.
 *
 * Three harmonics laid over one another: one long axis, one that puts a
 * headland and a bay opposite each other, and a short one for the detail. The
 * radius never falls below two-thirds of the mean, so the outline stays
 * star-shaped about the middle -- which is what lets every query below be a
 * lookup at one bearing instead of a walk round a polygon.
 */
function makeRim(rng, r) {
  const a1 = 0.12 + rng() * 0.15;
  const a2 = 0.07 + rng() * 0.11;
  const a3 = 0.05 + rng() * 0.07;
  const a4 = 0.03 + rng() * 0.05;
  const p1 = rng() * TAU;
  const p2 = rng() * TAU;
  const p3 = rng() * TAU;
  const p4 = rng() * TAU;
  const rim = [];
  for (let i = 0; i < RIM_N; i++) {
    const a = (i / RIM_N) * TAU;
    // Four harmonics: the long axis, a headland against a bay, the points
    // between them, and enough of a seventh to keep the coast from reading as
    // an ellipse from the bridge of a ship standing off it.
    const k = 1 + a1 * Math.sin(2 * a + p1)
      + a2 * Math.sin(3 * a + p2)
      + a3 * Math.sin(5 * a + p3)
      + a4 * Math.sin(7 * a + p4);
    rim.push(r * Math.max(0.66, k));
  }
  return rim;
}

/**
 * The furthest the rim reaches from the middle.
 *
 * Every test below rejects on this before it interpolates, so it has to be the
 * real maximum and not a guess at one: a headland that reached past a guessed
 * radius would be ground a hull sailed straight through.
 */
function rimMax(rim, r) {
  let m = r;
  for (const v of rim) if (v > m) m = v;
  // The rim is sampled at two dozen bearings and read back interpolated, so
  // nothing between two samples can be higher than the higher of them.
  return m;
}

/**
 * The island's radius on a bearing, in metres.
 *
 * Bearings run the way the game's headings do: clockwise from +Z, so
 * `Math.atan2(x - isle.x, z - isle.z)`. Between rim samples the radius is
 * interpolated, so the outline is smooth rather than a two-dozen-sided nut.
 */
export function islandRadius(isle, bearing) {
  const rim = isle.rim;
  if (!rim || !rim.length) return isle.r;
  const t = ((((bearing / TAU) % 1) + 1) % 1) * rim.length;
  const i = Math.floor(t);
  const f = t - i;
  return rim[i] * (1 - f) + rim[(i + 1) % rim.length] * f;
}

/** The outline as a closed ring of [x, z], built once and kept on the island. */
export function islandRing(isle, steps = RIM_N * 3) {
  if (isle._ring && isle._ring.length === steps) return isle._ring;
  const ring = [];
  for (let i = 0; i < steps; i++) {
    const a = (i / steps) * TAU;
    const r = islandRadius(isle, a);
    ring.push([isle.x + Math.sin(a) * r, isle.z + Math.cos(a) * r]);
  }
  isle._ring = ring;
  return ring;
}

/**
 * The relief an island's flanks carry: spurs, gullies and roughness.
 *
 * Numbers rather than a noise field, because both ends of the wire have to
 * raise the same ground out of the same island and a table of eleven
 * coefficients travels where a noise implementation does not. Four terms: two
 * that run down the flanks as ridges and the valleys between them, and two
 * that vary with height as well so the slopes are not smooth sheets.
 */
function makeRelief(rng) {
  return {
    n1: 3 + Math.floor(rng() * 4),        // 3-6 spurs off the summit
    p1: rng() * TAU,
    a1: 0.20 + rng() * 0.12,
    n2: 7 + Math.floor(rng() * 5),        // the gullies between them
    p2: rng() * TAU,
    a2: 0.07 + rng() * 0.07,
    f1: 5 + rng() * 4,                    // benches and steps up the slope
    q1: rng() * TAU,
    n3: 2 + Math.floor(rng() * 3),
    q2: rng() * TAU,
    a3: 0.05 + rng() * 0.04,
  };
}

/**
 * How high the ground stands at a point on an island, in metres. Zero at the
 * water's edge and outside it.
 *
 * A beach for the outer sixth, then the climb, then a summit that flattens
 * off -- which is the shape of the ground a coast battery was actually built
 * on, and the reason a gun placed inland is not standing on a slope.
 *
 * Over that, relief. The renderer used to add its own ridges to the mesh after
 * the fact, which meant the hill on the screen and the hill the simulation was
 * working from were two different hills: a gun pit cut to one of them stood in
 * the air or in the ground of the other. The relief lives here now, so there is
 * one hill, and the shells, the sight lines, the gun platforms and the mesh all
 * read it.
 *
 * It is faded out at both ends -- to nothing at the waterline, so the beach
 * meets the sea exactly where the outline says it does, and to nothing at the
 * summit, so there is level ground up there to build on.
 */
export function islandHeight(isle, x, z) {
  const dx = x - isle.x;
  const dz = z - isle.z;
  const d = Math.hypot(dx, dz);
  const R = islandRadius(isle, Math.atan2(dx, dz));
  if (d >= R) return 0;
  const u = 1 - d / R;
  // A beach sloping up out of the water, then a long even climb to a
  // summit that flattens off. Gentle all the way, on purpose: a tank has to
  // be able to drive off the beach and over the top of any island anywhere,
  // and an island that stood up out of the sea in a wall behind its strand
  // was a hill no tank could get onto. The steepest of it is a few degrees
  // on the beach and well under twenty on the flanks (see TANK_MAX_GRADE).
  const BEACH = 0.1;
  const SAND = 0.05;
  let h;
  if (u < BEACH) h = isle.height * SAND * (u / BEACH);
  else {
    const v = Math.min(1, (u - BEACH) / ((1 - BEACH) * 0.85));
    // Smoothstep: no steeper at its steepest than half as steep again as
    // the even climb, easing in off the back of the beach and into the top.
    const eased = v * v * (3 - 2 * v);
    // And a little of the even climb in it, so the foot of the hill does not
    // lie flat for a stretch behind the beach.
    h = isle.height * (SAND + (1 - SAND) * (eased * 0.8 + v * 0.2));
  }
  const rel = isle.relief;
  if (!rel) return h;
  const a = Math.atan2(dx, dz);
  // Nothing at the water, nothing on the summit, everything on the flanks.
  const flank = Math.sin(Math.PI * Math.min(1, u / 0.9));
  const k = flank * flank * (1.6 - flank * 0.6);
  const wave = rel.a1 * Math.cos(rel.n1 * a + rel.p1)
    + rel.a2 * Math.cos(rel.n2 * a + rel.p2)
    + rel.a3 * Math.sin(u * rel.f1 + rel.n3 * a + rel.q1)
    + rel.a3 * 0.7 * Math.sin(u * rel.f1 * 1.9 - a + rel.q2);
  // Biased downward, so what the relief mostly does is cut valleys rather than
  // raise peaks. Erosion takes ground away; and it keeps the summit the highest
  // thing on the island, which is what the gun-siting walk inland relies on.
  // Scaled by the height the profile has already reached, so a gully on a low
  // flank is a shallow one.
  const relief = h * k * (wave * 0.85 - 0.24);
  // Two floors and a ceiling. A gully never cuts more than three-quarters of
  // the way down, so the middle of an island cannot open into a hole at sea
  // level; and nothing the relief raises ever stands above the summit, so the
  // walk inland that sites a gun always ends on the top of the island.
  return Math.min(isle.height, Math.max(h * 0.25, h + relief));
}

/**
 * Deterministic island field. Islands are shapes (see above) that block hulls,
 * shells and spotting.
 */
export const TIMES = ['dawn', 'day', 'dusk', 'night'];

/**
 * The weather over the battle.
 *
 * Both ends read this: the server so that a rough sea is rough for everybody's
 * gunnery, the client so that it looks like the sea the server is running. Sea
 * state is added to the theatre's own, so the Solomons in a thunderstorm are
 * still calmer water than the North Atlantic in one.
 *
 *   sea      how much this adds to the sea state.
 *   light    how much of the sun gets through.
 *   fog      how much thicker the air is than a clear day's.
 *   sight    how far a lookout can see, as a fraction. Rain closes a battle
 *            right down, which is a tactical fact and not a filter over it.
 *   fall     what is coming down, if anything.
 *   lightning average seconds between strikes, or 0.
 *   wind     the mean wind, in metres a second; and `blow`, how much of it
 *            the simulation acts on. Short of a typhoon no wind moves a shell
 *            or an aeroplane far enough to be worth working out.
 *   swell    how much taller every wave is than the sea state makes it, and
 *   short    how much more again the short, breaking sea is built up, which
 *            is the part of a storm that comes aboard (see shared/sea.js).
 *   ride     how much of the sea's rise and fall a hull takes up. Nearly all
 *            of it, even in a typhoon: she goes up and down with the seas
 *            and it is her weight -- see seakeeping.js -- that has her late
 *            to each one, so she drives her bow into the next crest rather
 *            than floating over it (see shared/sea.js rideOf).
 *   swamp    false for a sea that is rough but no storm: it throws spray
 *            over her and she pitches into it, but it never stands green
 *            water over her guns.
 *   radar    how much of a clear day's reach a radar set has left in it:
 *            rain, snow, hail and a high sea all send echoes of their own,
 *            and a storm's clutter swallows the blip of a ship inside it.
 *            Fog does nothing to a set; that is what a set is for. How much
 *            of this a set feels depends on the set (radarSet's resist).
 *   dark     what is left of the light after the sky has done with it, on
 *            top of the hour's own: a typhoon is dark at noon, and at night
 *            it is darker than night.
 */
export const WEATHERS = ['sunny', 'cloudy', 'rain', 'rough_seas', 'thunder', 'typhoon', 'super_typhoon', 'snow'];

export const WEATHER = {
  sunny:   { name: 'Sunny',        sea: 0,   light: 1.00, fog: 1.0, sight: 1.00, radar: 1.00, fall: null,   drop: 0,    lightning: 0, wind: 4 },
  cloudy:  { name: 'Cloudy',       sea: 0.6, light: 0.70, fog: 1.5, sight: 0.90, radar: 0.97, fall: null,   drop: 0,    lightning: 0, wind: 7 },
  rain:    { name: 'Rain',         sea: 1.2, light: 0.48, fog: 3.0, sight: 0.62, radar: 0.82, fall: 'rain', drop: 1.0,  lightning: 0, wind: 10 },
  // The day after the rain: the cloud has not lifted, but nothing is coming
  // out of it any more, and the wind that brought the rain has left a big,
  // short, steep sea behind it. Not a storm -- no lightning, no blinding rain
  // -- but the seas are high enough to throw spray over a destroyer's bridge
  // and to put a battleship's bow into them.
  rough_seas: { name: 'Rough Seas', sea: 1.9, light: 0.62, fog: 1.9, sight: 0.84, radar: 0.85, fall: null, drop: 0, lightning: 0,
    wind: 14, swell: 1.25, short: 1.6, steep: 1.08, ride: 1, swamp: false },
  thunder: { name: 'Thunderstorm', sea: 2.2, light: 0.34, fog: 4.2, sight: 0.48, radar: 0.62, fall: 'rain', drop: 1.6,  lightning: 9, wind: 16 },
  typhoon: { name: 'Typhoon',      sea: 3.2, light: 0.22, fog: 5.6, sight: 0.36, radar: 0.48, fall: 'rain', drop: 2.6,  lightning: 6,
    wind: 36, blow: 1, swell: 1.45, short: 3.6, steep: 1.15, dark: 0.55, ride: 0.85 },
  super_typhoon: { name: 'Super Typhoon', sea: 3.8, light: 0.12, fog: 7.4, sight: 0.26, radar: 0.34, fall: 'rain', drop: 3.8, lightning: 4,
    wind: 62, blow: 1, swell: 1.6, short: 4.6, steep: 1.25, dark: 0.32, ride: 0.8 },
  snow:    { name: 'Snow',         sea: 0.8, light: 0.55, fog: 3.4, sight: 0.55, radar: 0.88, fall: 'snow', drop: 1.0,  lightning: 0, wind: 9 },
};

export function getWeather(id) {
  return WEATHER[id] || WEATHER.sunny;
}

/**
 * How far a lookout can see, as a fraction of a clear day's: the weather's,
 * and a fog bank on top of it. Fog shuts a battle down to a few thousand
 * yards whatever else the sky is doing -- which is what made the night actions
 * in the Solomons and the Barents Sea what they were.
 */
export const FOG_SIGHT = 0.4;
export function sightOf(world) {
  return getWeather(world?.weather).sight * (world?.fog ? FOG_SIGHT : 1);
}

/**
 * How much of its clear-day reach a radar set with `resist` (see radarSet in
 * ships.js) has in this weather. Fog does not come into it.
 */
export function radarWeatherOf(world, resist = 0) {
  const r = getWeather(world?.weather).radar ?? 1;
  return 1 - (1 - r) * (1 - Math.max(0, Math.min(1, resist)));
}

/**
 * How much of its flat-calm reach a sonar has in this weather: a sea running
 * is noise all round the set, and its foam and bubbles drown an echo.
 */
export function sonarWeatherOf(world) {
  return 1 - Math.min(0.5, (getWeather(world?.weather).sea || 0) * 0.13);
}

export function generateWorld(seed, presetId, time = null, half = MAP_HALF, place = null,
  weather = null, fog = false, works = null) {
  const preset = getPreset(presetId);
  const rng = makeRng(seed);
  const HALF = Math.max(MAP_HALF_MIN, Math.min(MAP_HALF_MAX, half));

  // A custom battle knows where on the earth it is being fought, and when it
  // does, the land is the land: the coastline off the chart, projected into
  // the battlefield and cut to its borders. Invented islands are for a battle
  // that has no position — dropping them into the Bay of Biscay as well would
  // put shoals where the chart says there is deep water.
  const land = !preset.open && place && Number.isFinite(place.lon) && Number.isFinite(place.lat)
    ? coastFor(place.lon, place.lat, HALF, { seed })
    : [];

  // Islands are scattered at a density rather than a count, so opening the
  // battlefield out to seventy thousand yards does not leave it empty.
  const wanted = land.length || preset.open
    ? 0
    : Math.max(2, Math.round(preset.islands * (HALF / MAP_HALF) ** 1.6));
  const islands = [];
  let guard = 0;
  while (islands.length < wanted && guard++ < 1600) {
    const r = 260 + rng() * 620;
    const x = (rng() * 2 - 1) * (HALF - 1400);
    const z = (rng() * 2 - 1) * (HALF - 1400);
    // Keep the centre lane and both spawn corridors clear.
    if (dist(x, z, 0, 0) < r + 900) continue;
    if (Math.abs(z) > HALF - 2600 && Math.abs(x) < 2200) continue;
    if (islands.some((i) => dist(i.x, i.z, x, z) < i.r + r + 500)) continue;
    islands.push({
      // `r` stays the mean radius: it is what the spacing above is judged on
      // and what a cheap reject test uses. The rim is the actual shape.
      x, z, r,
      ...(() => { const rim = makeRim(rng, r); return { rim, rmax: rimMax(rim, r) }; })(),
      // Height in proportion to size, so an island is the same shape of thing
      // whether it is a rock or a headland: a flat-topped mesa a kilometre
      // across and a hundred metres high is a mine spoil heap, not an island.
      // Low: a tank has to be able to drive up it from the beach (see
      // islandHeight), so a big island is a long rise and not a mountain.
      height: r * (0.06 + rng() * 0.06),
      relief: makeRelief(rng),
      shape: Math.floor(rng() * 100000),
    });
  }

  const wx = WEATHERS.includes(weather) ? weather : 'sunny';
  const world = {
    seed, preset: preset.id, islands, land, half: HALF,
    // Where on the chart it is, for what grows there; null for a sea of its own.
    lat: place && Number.isFinite(place.lat) ? place.lat : null,
    time: TIMES.includes(time) ? time : preset.time,
    weather: wx,
    fog: !!fog,
    // The theatre's own sea, plus whatever the weather is adding to it.
    sea: Math.max(0, Math.min(6, preset.sea + WEATHER[wx].sea)),
  };
  // A town and sea walls, if the plotting board asked for them.
  if (works) raiseWorks(world, works);
  return world;
}

/**
 * Nudge a point until it is clear of the land, searching outward in rings.
 * Returns a copy of `at` moved to water, or null if there is none within the
 * search. Used for the spawn line: a fleet that forms up inside a peninsula is
 * not a fleet.
 */
function afloat(world, at, pad = 0, ok = null) {
  if (!landAt(world, at.x, at.z, pad) && (!ok || ok(at.x, at.z))) return at;
  for (let step = 1; step <= 24; step++) {
    const r = step * Math.max(400, pad);
    for (let a = 0; a < 12; a++) {
      const th = (a / 12) * Math.PI * 2 + step * 0.37;
      const x = at.x + Math.cos(th) * r;
      const z = at.z + Math.sin(th) * r;
      if (Math.abs(x) > world.half || Math.abs(z) > world.half) continue;
      if (!landAt(world, x, z, pad) && (!ok || ok(x, z))) return { ...at, x, z };
    }
  }
  return null;
}

// ------------------------------------------------- the water to fight on --

/** Water this far off every shore floats the longest and deepest hull in the
 *  game on any heading, with a little over (a test holds it). In metres. */
export const SHIP_ROOM = 375;
/** How far inside the border a hull is laid. */
const BORDER_ROOM = 400;

/**
 * The body of water a battle is fought on: of all the separate waters inside
 * the borders, the one with the most room in it for ships.
 *
 * Any corner of a battlefield may stand on land, so what is inside it can be a
 * bay, both ends of a canal, or nothing but fields. Both fleets are formed up
 * on this one water, never one either side of an isthmus. `roomy` is how many
 * cells of it any ship at all could lie in: nought means no battle here.
 *
 * `mine(x, z)` says whether a point is on it.
 */
export function mainWater(world) {
  const m = landMask(world);
  if (m.water) return m.water;
  if (!m.any) return (m.water = { roomy: Infinity, mine: () => true, id: null, main: 0 });
  const { n, cell, half, grid, dist: off } = m;
  const id = new Int32Array(n * n);
  const stack = [];
  const edge = half - BORDER_ROOM;
  const inside = (i) => Math.abs(-half + (i + 0.5) * cell) <= edge;
  let main = 0;
  let roomy = 0;
  let count = 0;
  for (let k0 = 0; k0 < n * n; k0++) {
    if (grid[k0] || id[k0]) continue;
    count++;
    let room = 0;
    id[k0] = count;
    stack.push(k0);
    while (stack.length) {
      const k = stack.pop();
      const i = k % n;
      const j = (k - i) / n;
      if (off[k] <= -SHIP_ROOM && inside(i) && inside(j)) room++;
      if (i > 0 && !grid[k - 1] && !id[k - 1]) { id[k - 1] = count; stack.push(k - 1); }
      if (i < n - 1 && !grid[k + 1] && !id[k + 1]) { id[k + 1] = count; stack.push(k + 1); }
      if (j > 0 && !grid[k - n] && !id[k - n]) { id[k - n] = count; stack.push(k - n); }
      if (j < n - 1 && !grid[k + n] && !id[k + n]) { id[k + n] = count; stack.push(k + n); }
    }
    if (room > roomy) { roomy = room; main = count; }
  }
  const mine = (x, z) => {
    if (!main) return true;
    const i = Math.floor((x + half) / cell);
    const j = Math.floor((z + half) / cell);
    return i >= 0 && j >= 0 && i < n && j < n && id[j * n + i] === main;
  };
  m.water = { roomy, mine, id, main };
  return m.water;
}

/** Whether there is water inside the borders that any ship could lie in. */
export function hasSeaRoom(world) {
  return mainWater(world).roomy > 0;
}

/**
 * The nearest place to a point, on the water the battle is fought on, where any
 * ship would float -- however far off it is -- or null if there is none. `ok`
 * may turn a place down (another hull is already lying there).
 */
export function nearestSea(world, x, z, ok = null) {
  const m = landMask(world);
  const w = mainWater(world);
  if (!m.any) return !ok || ok(x, z) ? { x, z } : null;
  if (!w.main) return null;
  const { n, cell, half } = m;
  const edge = half - BORDER_ROOM;
  const ci = clampI(Math.floor((x + half) / cell), n);
  const cj = clampI(Math.floor((z + half) / cell), n);
  let best = null;
  let bd = Infinity;
  // Square rings of cells, outward. The first found is not always the nearest
  // (a ring's corners are further off than its sides), so it goes on until no
  // ring to come could better it.
  for (let r = 0; r < n && (r - 1) * cell < bd; r++) {
    for (let j = Math.max(0, cj - r); j <= Math.min(n - 1, cj + r); j++) {
      const step = Math.abs(j - cj) === r ? 1 : Math.max(1, 2 * r);
      for (let i = ci - r; i <= ci + r; i += step) {
        if (i < 0 || i >= n) continue;
        const k = j * n + i;
        if (w.id[k] !== w.main || m.dist[k] > -SHIP_ROOM) continue;
        const px = -half + (i + 0.5) * cell;
        const pz = -half + (j + 0.5) * cell;
        if (Math.abs(px) > edge || Math.abs(pz) > edge) continue;
        const d = dist(px, pz, x, z);
        if (d < bd && (!ok || ok(px, pz))) { bd = d; best = { x: px, z: pz }; }
      }
    }
  }
  return best;
}

// ------------------------------------------------------------ the land ----

/**
 * The land, rasterised.
 *
 * A coastline off the chart is a few hundred points a shape, and asking "is
 * this point ashore" of every one of them for every hull and every shell in
 * flight, twenty times a second, is not something the sim can afford. It is
 * scan-converted once into a grid instead — even-odd fill down each row, which
 * costs one pass over the edges per row and nothing after that — and every
 * question is then a lookup.
 *
 * The mask is the truth about where the land is. The renderer builds its
 * terrain from the same grid, so what is drawn and what a hull runs aground on
 * are the same thing rather than two things that agree most of the time.
 *
 * Held against the world object rather than on it: the world is serialised to
 * every client that joins, and a hundred and eighty kilobytes of mask has no
 * business going over the wire when both ends can raise it from the same
 * coastline in a millisecond.
 */
const MASKS = new WeakMap();
export const MASK_CELL = 150;      // metres

export function landMask(world) {
  // Kept against how much land the world has as well as against the world
  // itself. A battlefield never changes its coastline in play, but a caller
  // that builds one and then takes the islands out of it -- a test setting up
  // open water, a tool -- would otherwise go on colliding with the islands it
  // had removed, because the mask was raised before they went.
  const stamp = (world.land?.length || 0) * 1e6 + (world.islands?.length || 0);
  let m = MASKS.get(world);
  if (m && m.stamp === stamp) return m;
  const half = world.half || MAP_HALF;
  const n = Math.ceil((half * 2) / MASK_CELL) + 1;
  const grid = new Uint8Array(n * n);
  // Both kinds of land go through the same scanline. An island is ground like
  // any other: a fleet should not form up on one, and a battery sited on one
  // wants the same distance-from-the-water the real coast gives.
  const rings = [
    ...(world.land || []),
    ...(world.islands || []).map((i) => islandRing(i)),
  ];

  if (rings.length) {
    // One scanline per row, through the middle of the row's cells.
    const xs = [];
    for (let j = 0; j < n; j++) {
      const z = -half + (j + 0.5) * MASK_CELL;
      xs.length = 0;
      for (const r of rings) {
        for (let i = 0, k = r.length - 1; i < r.length; k = i++) {
          const az = r[k][1];
          const bz = r[i][1];
          if ((az > z) === (bz > z)) continue;
          xs.push(r[k][0] + ((z - az) / (bz - az)) * (r[i][0] - r[k][0]));
        }
      }
      if (xs.length < 2) continue;
      xs.sort((a, b) => a - b);
      for (let p = 0; p + 1 < xs.length; p += 2) {
        let i0 = Math.ceil((xs[p] + half) / MASK_CELL - 0.5);
        let i1 = Math.floor((xs[p + 1] + half) / MASK_CELL - 0.5);
        if (i1 < 0 || i0 > n - 1) continue;
        if (i0 < 0) i0 = 0;
        if (i1 > n - 1) i1 = n - 1;
        grid.fill(1, j * n + i0, j * n + i1 + 1);
      }
    }
  }

  m = { n, cell: MASK_CELL, half, grid, stamp, any: rings.length > 0 };
  m.dist = signedDistance(grid, n, MASK_CELL);
  MASKS.set(world, m);
  return m;
}

/**
 * Signed distance to the shore for every cell: metres inland where it is
 * positive, metres offshore where it is negative.
 *
 * A two-pass chamfer transform, which is the whole field for the price of two
 * sweeps over the grid. Growing a search ring out of each cell instead is
 * about a thousand lookups a time, and the renderer wants the distance at
 * every corner of a hundred and eighty thousand of them.
 */
function signedDistance(grid, n, cell) {
  const BIG = 1e9;
  const D = 1.41421356 * cell;
  const inside = new Float32Array(n * n);
  const outside = new Float32Array(n * n);
  for (let k = 0; k < n * n; k++) {
    inside[k] = grid[k] ? BIG : 0;
    outside[k] = grid[k] ? 0 : BIG;
  }
  const sweep = (f) => {
    for (let j = 0; j < n; j++) {
      for (let i = 0; i < n; i++) {
        const k = j * n + i;
        let v = f[k];
        if (i > 0) v = Math.min(v, f[k - 1] + cell);
        if (j > 0) v = Math.min(v, f[k - n] + cell);
        if (i > 0 && j > 0) v = Math.min(v, f[k - n - 1] + D);
        if (i < n - 1 && j > 0) v = Math.min(v, f[k - n + 1] + D);
        f[k] = v;
      }
    }
    for (let j = n - 1; j >= 0; j--) {
      for (let i = n - 1; i >= 0; i--) {
        const k = j * n + i;
        let v = f[k];
        if (i < n - 1) v = Math.min(v, f[k + 1] + cell);
        if (j < n - 1) v = Math.min(v, f[k + n] + cell);
        if (i < n - 1 && j < n - 1) v = Math.min(v, f[k + n + 1] + D);
        if (i > 0 && j < n - 1) v = Math.min(v, f[k + n - 1] + D);
        f[k] = v;
      }
    }
  };
  sweep(inside);
  sweep(outside);
  const out = new Float32Array(n * n);
  for (let k = 0; k < n * n; k++) out[k] = grid[k] ? inside[k] : -outside[k];
  return out;
}

/** True where the mask says there is land. Outside the box counts as water. */
function maskAt(m, x, z) {
  const i = Math.floor((x + m.half) / m.cell);
  const j = Math.floor((z + m.half) / m.cell);
  if (i < 0 || j < 0 || i >= m.n || j >= m.n) return false;
  return m.grid[j * m.n + i] === 1;
}

/**
 * Is this point ashore, allowing `pad` for the beam of whatever is asking?
 * The pad is sampled as a ring rather than dilated into the mask: a hull is
 * tens of metres and the grid is a hundred and fifty, so a handful of lookups
 * round the point is both cheaper and truer than growing the whole coastline.
 */
export function landAt(world, x, z, pad = 0) {
  const m = landMask(world);
  if (!m.any) return false;
  if (maskAt(m, x, z)) return true;
  if (pad <= 0) return false;
  for (let a = 0; a < 8; a++) {
    const th = (a / 8) * Math.PI * 2;
    if (maskAt(m, x + Math.cos(th) * pad, z + Math.sin(th) * pad)) return true;
  }
  return false;
}

/** True when the segment a->b crosses land. Walked over the mask a cell at a
 *  time, so the cost is the length of the sight line and not the length of the
 *  coastline. */
export function landBlocks(world, ax, az, bx, bz) {
  const m = landMask(world);
  if (!m.any) return false;
  const dx = bx - ax;
  const dz = bz - az;
  const steps = Math.ceil(Math.hypot(dx, dz) / (m.cell * 0.75));
  if (steps <= 0) return maskAt(m, ax, az);
  for (let i = 0; i <= steps; i++) {
    const t = i / steps;
    if (maskAt(m, ax + dx * t, az + dz * t)) return true;
  }
  return false;
}

/**
 * Height of the ground at a point, in metres above the waterline. Worked out
 * from how far inside the coast it is, so the shore comes up out of the water
 * rather than standing off it as a wall, and the middle of an island is high
 * ground. Negative offshore, which is what the renderer runs the beach down.
 */
// ---------------------------------------------------------------------------
// Ground that can be knocked about
// ---------------------------------------------------------------------------
//
// Land in this game used to be a function: ask it for the height at a point
// and it worked one out of the island's shape. That makes a coastline that
// cannot be touched, which is wrong twice over -- a sixteen-inch shell into a
// hillside moves a great deal of hillside, and a gun emplacement is not a
// fitting bolted to bedrock, it is a hole dug in whatever is there.
//
// So the height field carries a second term: a list of craters, each a bowl
// taken out of the ground. Every shell that falls ashore digs one, a shell
// that falls in an existing one deepens it rather than adding a second, and
// ground that has taken more than it can stand gives way altogether.
//
// The cost has to be nothing when nothing has been hit, because groundHeight
// is asked for every corner of the terrain mesh and by every shell in flight.
// So an empty crater list is one array-length test, and a full one is a
// lookup in a coarse hash of the battlefield rather than a walk of the lot.

/** The side of a crater bucket, in metres. Bigger than any single crater,
 * rim and all -- an atomic burst's included (see addNukeCrater). */
const CRATER_CELL = 300;
/** How far out an atomic crater's thrown-up rim runs, in crater radii. */
export const LIP_OUT = 1.4;
/** How many craters a battlefield keeps. The oldest shallow one is recycled. */
const CRATER_MAX = 320;

function craterKey(x, z) {
  return `${Math.floor(x / CRATER_CELL)},${Math.floor(z / CRATER_CELL)}`;
}

function craterIndex(world) {
  // Built lazily, and rebuilt from the craters themselves if it is missing.
  // A world that has crossed a socket arrives with its craters -- they are
  // plain data on it -- and without the index, which is a Map and does not
  // survive being turned into JSON. Without this a client joining a battle in
  // progress would have every hole in the list and none of them in the ground.
  // A Map, and it has to be tested for as one: a world that has been through
  // JSON carries `_craterIdx` as an empty object rather than not carrying it,
  // and an empty object answers to neither `get` nor being falsy.
  if (!(world._craterIdx instanceof Map)) {
    world._craterIdx = new Map();
    for (const c of world.craters || []) fileCrater(world, c);
  }
  return world._craterIdx;
}

/** File a crater in the buckets its bowl reaches into. */
function fileCrater(world, c) {
  const idx = craterIndex(world);
  for (let dx = -1; dx <= 1; dx++) {
    for (let dz = -1; dz <= 1; dz++) {
      const k = craterKey(c.x + dx * CRATER_CELL, c.z + dz * CRATER_CELL);
      let list = idx.get(k);
      if (!list) { list = []; idx.set(k, list); }
      if (!list.includes(c)) list.push(c);
    }
  }
}

function refileAll(world) {
  world._craterIdx = new Map();
  for (const c of world.craters) fileCrater(world, c);
}

/**
 * How soft the ground is at a point, from nought (rock) to one (spoil).
 *
 * It is worked out of the shape of the land and nothing else, because that is
 * what actually decides it: a beach and the flat ground behind it are sand and
 * soil and a shell throws them about; a steep flank high up is the rock the
 * island is made of and a shell chips it. Which is also why the guns are
 * always on the high ground and why digging them in there is worth doing.
 */
/** How high up, in metres, the ground is all rock; and how steep a slope is rock. */
const SOIL_HIGH = 50;
const SOIL_STEEP = 0.28;

export function soilAt(world, x, z) {
  const h = baseGround(world, x, z);
  if (h <= 0) return 0.9;                 // the beach and the shoal off it
  // The slope, from two samples either side. Steep is rock.
  const d = 18;
  const gx = (baseGround(world, x + d, z) - baseGround(world, x - d, z)) / (2 * d);
  const gz = (baseGround(world, x, z + d) - baseGround(world, x, z - d)) / (2 * d);
  const slope = Math.hypot(gx, gz);
  // Low ground is soft ground and high ground is what the island is made of,
  // and steep is rock wherever it is -- a slope that stands up is standing up
  // because it is rock. The two multiply rather than adding: a flat summit is
  // not soft just because it is flat, which is what adding them made it.
  // Scaled to the land as it is: low and gently sloping everywhere a tank
  // can drive (see islandHeight), so forty-odd metres up is high ground and
  // a slope of one in four is as steep as any of it stands.
  const byHeight = Math.max(0, 1 - h / SOIL_HIGH);
  const bySlope = 1 - Math.min(1, slope / SOIL_STEEP);
  return Math.max(0.06, Math.min(1, byHeight * (0.35 + 0.65 * bySlope)));
}

/**
 * How far the ground has been knocked down at a point.
 *
 * Each crater is a smooth bowl -- deepest in the middle, nothing at the lip --
 * and where two overlap the deeper one wins rather than the two adding, which
 * is what happens on the ground: a shell into an existing crater makes it a
 * bigger crater, not a hole twice as deep.
 */
export function craterDrop(world, x, z) {
  if (!world.craters || !world.craters.length) return 0;
  const list = craterIndex(world).get(craterKey(x, z));
  if (!list) return 0;
  let worst = 0;
  let lift = 0;
  for (const c of list) {
    const dx = x - c.x;
    const dz = z - c.z;
    const d2 = dx * dx + dz * dz;
    const out = c.lip ? c.r * LIP_OUT : c.r;
    if (d2 >= out * out) continue;
    const d = Math.sqrt(d2);
    let drop = 0;
    if (d < c.r) {
      const u = 1 - d / c.r;
      // Smoothstep in from the lip, so a crater has a rim and not a kerb.
      drop = c.depth * u * u * (3 - 2 * u);
    }
    if (c.lip) {
      // An atomic crater throws its spoil up round itself: a ring bank
      // standing over the old ground, steep on the inside and running out
      // across the land on the outside.
      const w = d < c.r ? c.r * 0.22 : c.r * (LIP_OUT - 1);
      const v = Math.max(0, 1 - Math.abs(d - c.r) / w);
      drop -= c.lip * v * v * (3 - 2 * v);
    }
    if (drop > worst) worst = drop;
    else if (drop < 0 && -drop > lift) lift = -drop;
  }
  // A hole wins over a bank: a shell into the rim takes a piece out of it.
  return worst > 0 ? worst : -lift;
}

/**
 * The hole an atomic burst on the ground leaves.
 *
 * Not a shell crater grown big: a crater of its own, a bowl a few hundred
 * metres across with the spoil heaped round it, and nothing a later round does
 * merges into it or makes it shallower. Its floor may go down to the water;
 * the ground under it is never taken below the sea, so it is a scorched pan
 * at the waterline rather than a new bay.
 */
export function addNukeCrater(world, x, z, r, depth, lip) {
  if (!world.craters) world.craters = [];
  const c = {
    id: (world.craterSeq = (world.craterSeq || 0) + 1),
    x, z, r: Math.min(r, CRATER_CELL / LIP_OUT), depth, wear: depth, lip, nuke: 1, gone: true,
  };
  if (world.craters.length >= CRATER_MAX) {
    let worstI = -1;
    for (let i = 0; i < world.craters.length; i++) {
      const q = world.craters[i];
      if (!q.nuke && (worstI < 0 || q.depth < world.craters[worstI].depth)) worstI = i;
    }
    if (worstI < 0) return null;
    world.craters[worstI] = c;
  } else {
    world.craters.push(c);
  }
  world.groundRev = (world.groundRev || 0) + 1;
  refileAll(world);
  floodCrater(world, c);
  return c;
}

/** Whether a point lies in the bowl of an atomic crater the sea has got into. */
function wetAt(world, x, z) {
  for (const c of world.craters || []) {
    if (c.wet && (x - c.x) ** 2 + (z - c.z) ** 2 < c.r * c.r) return true;
  }
  return false;
}

/**
 * Let the sea into an atomic crater, if it can get there.
 *
 * The ground over the crater and round it is laid out on a grid as the burst
 * left it, without the floor held up out of the water, and the sea is let in
 * from wherever it already is -- the open water, or the edge of the grid where
 * the ground there is under it -- across every cell lying below the waterline.
 * If it reaches the middle of the bowl the rim is breached somewhere: the
 * crater is open to the sea and fills. If it does not, the bowl is a dry pan
 * at the waterline, which is what a crater behind a whole rim is.
 *
 * Asked again whenever the ground near a dry one is knocked about, because a
 * shell through the rim on the seaward side is an opening too.
 */
export function floodCrater(world, c) {
  if (!c.nuke || c.wet) return false;
  const R = c.r * LIP_OUT * 1.15;
  const step = Math.max(8, R / 28);
  const N = Math.ceil((2 * R) / step) + 1;
  const h = new Float32Array(N * N);
  const x0 = c.x - R;
  const z0 = c.z - R;
  const hard = world.works && !pristine();
  for (let j = 0; j < N; j++) {
    for (let i = 0; i < N; i++) {
      const x = x0 + i * step;
      const z = z0 + j * step;
      const base = baseGround(world, x, z);
      h[j * N + i] = base <= 0 || (hard && worksHard(world, x, z)) ? base : base - craterDrop(world, x, z);
    }
  }
  // Water stands at the sea's level; a breach a few hand-breadths under it
  // still lets it through.
  const LEVEL = -0.3;
  const seen = new Uint8Array(N * N);
  const q = [];
  for (let j = 0; j < N; j++) {
    for (let i = 0; i < N; i++) {
      const k = j * N + i;
      const edge = i === 0 || j === 0 || i === N - 1 || j === N - 1;
      const x = x0 + i * step;
      const z = z0 + j * step;
      if (h[k] < LEVEL && (edge || baseGround(world, x, z) <= 0)) { seen[k] = 1; q.push(k); }
    }
  }
  const mid = (c.r * 0.5) ** 2;
  while (q.length) {
    const k = q.pop();
    const i = k % N;
    const j = (k - i) / N;
    const dx = x0 + i * step - c.x;
    const dz = z0 + j * step - c.z;
    if (dx * dx + dz * dz < mid) {
      c.wet = 1;
      world.groundRev = (world.groundRev || 0) + 1;
      return true;
    }
    for (const [a, b] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) {
      const ii = i + a;
      const jj = j + b;
      if (ii < 0 || jj < 0 || ii >= N || jj >= N) continue;
      const kk = jj * N + ii;
      if (seen[kk] || !(h[kk] < LEVEL)) continue;
      seen[kk] = 1;
      q.push(kk);
    }
  }
  return false;
}

/** Ask every dry atomic crater near a piece of ground just changed. */
export function floodNear(world, x, z, reach = 0) {
  let any = false;
  for (const c of world.craters || []) {
    if (!c.nuke || c.wet) continue;
    if (Math.hypot(x - c.x, z - c.z) > c.r * LIP_OUT + reach + 40) continue;
    if (floodCrater(world, c)) any = true;
  }
  return any;
}

/**
 * How badly the ground at a point has been burnt by an atomic burst on it:
 * one in the glassed floor of the crater, falling away across the rim and the
 * blackened ground round it to nothing.
 */
export function nukeScorch(world, x, z) {
  let s = 0;
  for (const c of world.craters || []) {
    if (!c.nuke) continue;
    const d = Math.hypot(x - c.x, z - c.z) / c.r;
    if (d < 3.2) s = Math.max(s, d < 1 ? 1 : 1 - (d - 1) / 2.2);
  }
  return s;
}

/**
 * Take a bite out of the ground.
 *
 * A strike inside an existing crater widens and deepens that one instead of
 * stacking a second on top of it, which is both what happens and what keeps
 * the list short enough to be worth indexing.
 */
export function addCrater(world, x, z, r, depth, cap = Infinity) {
  if (!world.craters) world.craters = [];
  if (!(r > 0) || !(depth > 0)) return null;
  // The deepest this hole may ever go.
  //
  // A crater is a shallow bowl: about two fifths as deep as it is wide, and no
  // amount of shelling makes it deeper than that, because what a burst does is
  // throw the lip further out rather than sink a shaft. Without this the
  // merge below just added a little every round for ever, and forty rounds
  // into one hillside dug through it to the waterline.
  const lim = (c2) => Math.min(cap, Math.max(c2, r) * 0.42);
  const list = craterIndex(world).get(craterKey(x, z));
  if (list) {
    for (const c of list) {
      // An atomic crater is its own: a shell into it digs a hole of its own.
      if (c.nuke) continue;
      if (dist(x, z, c.x, c.z) > Math.max(c.r, r) * 0.6) continue;
      // Deepen, and widen a little: the second shell throws out the lip of
      // the first. The widening is what actually carries on happening once the
      // hole is as deep as a hole of that width gets.
      c.r = Math.min(Math.max(c.r, r) * 1.16, Math.max(c.r, r) + 14);
      c.depth = Math.min(c.depth + depth * 0.45, lim(c.r));
      // What the ground here has taken, which carries on counting after the
      // hole has stopped getting deeper -- that is the whole point of it.
      c.wear += depth;
      world.groundRev = (world.groundRev || 0) + 1;
      refileAll(world);
      floodNear(world, c.x, c.z, c.r);
      return c;
    }
  }
  const c = {
    id: (world.craterSeq = (world.craterSeq || 0) + 1),
    x, z, r, depth: Math.min(depth, lim(r)), wear: depth,
  };
  if (world.craters.length >= CRATER_MAX) {
    // Recycle the shallowest: the oldest scrapes matter least and something
    // has to give, or a long action grows the list without bound.
    let worstI = 0;
    for (let i = 1; i < world.craters.length; i++) {
      if (world.craters[i].depth < world.craters[worstI].depth) worstI = i;
    }
    world.craters[worstI] = c;
  } else {
    world.craters.push(c);
  }
  world.groundRev = (world.groundRev || 0) + 1;
  refileAll(world);
  floodNear(world, c.x, c.z, c.r);
  return c;
}

/** A crater as it goes on the wire. */
export function craterWire(c) {
  return {
    i: c.id, x: Math.round(c.x), z: Math.round(c.z),
    r: Math.round(c.r * 10) / 10, d: Math.round(c.depth * 10) / 10,
    ...(c.nuke ? { n: 1, l: Math.round(c.lip * 10) / 10, ...(c.wet ? { w: 1 } : {}) } : {}),
  };
}

/** Every crater, for a client joining a battle already in progress. */
export function craterList(world) {
  return (world.craters || []).map(craterWire);
}

/**
 * Put a crater on to a battlefield, from the wire.
 *
 * By its own number, and that is the point: a standalone build hands the
 * client the very same world object the simulation is digging into, so the
 * crater is already there by the time the message about it arrives. Keyed by
 * number this is a no-op in that case and a dig in every other -- rather than
 * a second hole beside the first one every time anybody fires ashore.
 */
export function applyCrater(world, c) {
  if (!world.craters) world.craters = [];
  const had = world.craters.find((q) => q.id === c.i);
  if (had) {
    if (had.r === c.r && had.depth === c.d && (!c.w || had.wet)) return false;
    had.x = c.x; had.z = c.z; had.r = c.r; had.depth = c.d;
    if (c.w) had.wet = 1;
  } else {
    world.craters.push(c.n
      ? { id: c.i, x: c.x, z: c.z, r: c.r, depth: c.d, wear: c.d, lip: c.l, nuke: 1, gone: true, ...(c.w ? { wet: 1 } : {}) }
      : { id: c.i, x: c.x, z: c.z, r: c.r, depth: c.d, wear: c.d });
    world.craterSeq = Math.max(world.craterSeq || 0, c.i);
  }
  world.groundRev = (world.groundRev || 0) + 1;
  refileAll(world);
  // The same ground as the simulation's, so the same answer about the sea.
  floodNear(world, c.x, c.z, c.r);
  return true;
}

/** And a whole battlefield's worth of them at once. */
export function setCraters(world, list) {
  world.craters = [];
  world._craterIdx = new Map();
  for (const c of list || []) applyCrater(world, c);
}

// ---------------------------------------------------------------------------
// Keel scars
// ---------------------------------------------------------------------------
//
// A ship that goes up a beach does not sit on top of it like a model on a
// table. Her bottom is ten thousand tons of steel pressed into sand, and what
// she leaves behind her is a trench the width of her bilges with the spoil
// thrown up either side of it -- which is how a beaching is read from the air
// for weeks afterwards.
//
// So the height field carries a third term besides the land and its craters:
// a list of gouges, each a straight run of trench with a depth at either end.
// A ship ploughing on extends the one she is cutting rather than starting
// another, so a beaching is a handful of them and not a thousand.
//
// They are not craters, and they differ in the two ways that matter. A gouge
// can go below the waterline -- most of a beaching is -- because the keel that
// cut it is down there. And it is not in the mesh the land is drawn with,
// because that mesh is a hundred metres between vertices and a trench is
// fifteen across: it is drawn on its own (see render/scars.js), at its own
// detail, over a hole cut in the land for it. Nor does a ship's own keel test
// read it -- the trench is the shape of her bottom; she is lying in it, not
// falling into it.

/** How many scars a battlefield keeps. The oldest is recycled. */
const GOUGE_MAX = 192;
/** How far out from a trench's centre line its spoil is thrown, as a multiple of its half-width. */
export const GOUGE_BERM = 1.8;

function gougeIndex(world) {
  // Rebuilt from the list when it is missing or has been through JSON, the
  // same as the craters' (see craterIndex).
  if (!(world._gougeIdx instanceof Map)) refileGouges(world);
  return world._gougeIdx;
}

function refileGouges(world) {
  const idx = (world._gougeIdx = new Map());
  for (const g of world.gouges || []) {
    const reach = g.w * GOUGE_BERM;
    const i0 = Math.floor((Math.min(g.x0, g.x1) - reach) / CRATER_CELL);
    const i1 = Math.floor((Math.max(g.x0, g.x1) + reach) / CRATER_CELL);
    const j0 = Math.floor((Math.min(g.z0, g.z1) - reach) / CRATER_CELL);
    const j1 = Math.floor((Math.max(g.z0, g.z1) + reach) / CRATER_CELL);
    for (let i = i0; i <= i1; i++) {
      for (let j = j0; j <= j1; j++) {
        const k = `${i},${j}`;
        let list = idx.get(k);
        if (!list) { list = []; idx.set(k, list); }
        list.push(g);
      }
    }
  }
}

/**
 * How far the scars move the ground at a point: down, in a trench, or up, on
 * the spoil beside one. Where trenches cross the deeper wins, and spoil is
 * never piled into somebody else's trench.
 */
export function gougeShift(world, x, z) {
  if (!world.gouges || !world.gouges.length) return 0;
  const list = gougeIndex(world).get(craterKey(x, z));
  if (!list) return 0;
  let cut = 0;
  let heap = 0;
  for (const g of list) {
    const ex = g.x1 - g.x0;
    const ez = g.z1 - g.z0;
    const L2 = ex * ex + ez * ez;
    let t = L2 > 1e-6 ? ((x - g.x0) * ex + (z - g.z0) * ez) / L2 : 0;
    t = t < 0 ? 0 : t > 1 ? 1 : t;
    const dx = x - (g.x0 + ex * t);
    const dz = z - (g.z0 + ez * t);
    const reach = g.w * GOUGE_BERM;
    const d2 = dx * dx + dz * dz;
    if (d2 >= reach * reach) continue;
    const u = Math.sqrt(d2) / g.w;
    const depth = g.d0 + (g.d1 - g.d0) * t;
    if (u < 1) {
      // Flat across her bottom and rounding up at the turn of her bilge.
      const s = u < 0.55 ? 1 : 1 - (u - 0.55) / 0.45;
      const drop = depth * s * s * (3 - 2 * s);
      if (drop > cut) cut = drop;
    } else {
      // The spoil: a low bank, highest a little way out from the edge.
      const b = (u - 1) / (GOUGE_BERM - 1);
      const up = Math.min(2.5, depth * 0.3 + 0.15) * Math.sin(Math.PI * Math.sqrt(b));
      if (up > heap) heap = up;
    }
  }
  return cut > 0.01 ? -cut : heap;
}

/**
 * Cut, or carry on cutting, a scar.
 *
 * `prev` is the scar the same part of the same keel was cutting last time.
 * If the new run carries straight on from its end it is lengthened rather
 * than a second one started. Returns the scar that holds the run, or null.
 */
export function addGouge(world, x0, z0, x1, z1, w, depth, prev = null) {
  if (!world.gouges) world.gouges = [];
  if (!(w > 0) || !(depth > 0)) return null;
  const run = Math.hypot(x1 - x0, z1 - z0);
  const g0 = prev && world.gouges.includes(prev) ? prev : null;
  if (g0 && Math.hypot(g0.x1 - x0, g0.z1 - z0) < 2) {
    const ex = g0.x1 - g0.x0;
    const ez = g0.z1 - g0.z0;
    const L = Math.hypot(ex, ez);
    // Straight on: the same trench, longer. Bent: a new length of it.
    const bent = L > 1 && run > 0.1
      ? 1 - (ex * (x1 - x0) + ez * (z1 - z0)) / (L * run) : 0;
    if (L + run < 70 && bent < 0.002 && Math.abs(g0.w - w) < 0.5) {
      g0.x1 = x1; g0.z1 = z1;
      g0.d1 = depth;
      world.scarRev = (world.scarRev || 0) + 1;
      refileGouges(world);
      return g0;
    }
  }
  const g = {
    id: (world.gougeSeq = (world.gougeSeq || 0) + 1),
    x0, z0, x1, z1, w, d0: g0 ? Math.max(g0.d1, depth) : depth, d1: depth,
  };
  if (world.gouges.length >= GOUGE_MAX) world.gouges.shift();
  world.gouges.push(g);
  world.scarRev = (world.scarRev || 0) + 1;
  refileGouges(world);
  return g;
}

/** A scar as it goes on the wire. */
export function gougeWire(g) {
  const q = (v) => Math.round(v * 10) / 10;
  return { i: g.id, a: [q(g.x0), q(g.z0), q(g.x1), q(g.z1)], w: q(g.w), d: [q(g.d0), q(g.d1)] };
}

/**
 * Put a scar on to a battlefield, from the wire. By its number, for the same
 * reason a crater is (see applyCrater): a standalone build shares the very
 * world the keel is cutting.
 */
export function applyGouge(world, m) {
  if (!world.gouges) world.gouges = [];
  let g = world.gouges.find((q) => q.id === m.i);
  if (!g) {
    g = { id: m.i };
    if (world.gouges.length >= GOUGE_MAX) world.gouges.shift();
    world.gouges.push(g);
    world.gougeSeq = Math.max(world.gougeSeq || 0, m.i);
  } else if (g.x1 === m.a[2] && g.z1 === m.a[3] && g.d1 === m.d[1] && g.d0 === m.d[0]) {
    return false;
  }
  [g.x0, g.z0, g.x1, g.z1] = m.a;
  g.w = m.w;
  [g.d0, g.d1] = m.d;
  world.scarRev = (world.scarRev || 0) + 1;
  refileGouges(world);
  return true;
}

/**
 * The shape of the land as it was made, before anything was fired at it.
 *
 * Everything that decides where the land IS reads this; everything that draws
 * it or stands on it reads groundHeight, which is this less whatever has been
 * blown out of it. Keeping them apart matters: a crater must not move the
 * coastline or turn a hill into a lagoon that ships can sail into.
 */
function baseGround(world, x, z) {
  const b = rawGround(world, x, z);
  // The town levelled into it and the sea walls along it: see works.js.
  return world.works ? worksGround(world, x, z, b) : b;
}

/** The ground as nature made it, before anybody built on it. */
export function rawGround(world, x, z) {
  // A real coastline is the grid it is drawn on: see coastBase.
  if (world.land?.length && !(world.islands || []).length) return coastBase(world, x, z);
  // An island's own relief, which is a shape rather than a distance field: a
  // three-hundred-metre island is four mask cells across, and a chamfer over
  // four cells is a pyramid, not a hill.
  let top = 0;
  let near = -Infinity;
  for (const i of world.islands) {
    const L = shelfRun(i);
    const reach = (i.rmax || i.r) + L * SHELF_OUT;
    if (Math.abs(x - i.x) > reach || Math.abs(z - i.z) > reach) continue;
    const h = islandHeight(i, x, z);
    if (h > top) top = h;
    // The shelf an island stands on: the seabed comes up to meet it rather
    // than the island rising out of deep water like a post.
    const d = Math.hypot(x - i.x, z - i.z);
    const R = islandRadius(i, Math.atan2(x - i.x, z - i.z));
    // From the waterline itself (d == R) out: a point exactly on the
    // outline -- every vertex of an island's beach ring is one -- is neither
    // on the island (islandHeight gives it nothing) nor past it, and used to
    // fall through to the coarse shore field below and come back as anything
    // from thirty metres under water to a few metres of hill.
    if (d >= R && d < R + L * SHELF_OUT) near = Math.max(near, shelfAt(d - R, L));
  }
  if (top > 0) return top;
  if (near > -Infinity) return near;

  const d = shoreDistance(world, x, z);
  // Offshore: the beach runs on under the water for a little way rather than
  // stopping at the waterline, so the shore is a shore and not a kerb.
  if (d <= 0) return Math.max(-SHELF_DEEP, d * COAST_SEA);
  return coastProfile(d);
}

/** How deep the open sea is off every coast, in metres. */
export const SHELF_DEEP = 40;
/** How high a real coast's land climbs inland, in metres. */
const COAST_TOP = 160;
/** How steeply a real coast's seabed falls away off the beach, as fall over run. */
const COAST_SEA = 0.2;
/** How many of its own lengths an island's shelf runs out before it is open sea. */
const SHELF_OUT = 6.5;

/**
 * How far off an island's beach the seabed takes to fall most of the way to
 * the open sea: the shelf's own length, in metres.
 *
 * A fifth of the island across, within limits. The shelf used to be nine
 * tenths of the island's radius at any size, coming up flat at the end, so a
 * battleship touched bottom a hundred and thirty metres off a beach she could
 * not see and stopped there in what looked like open water.
 */
function shelfRun(isle) {
  return Math.max(110, Math.min(240, isle.r * 0.2));
}

/**
 * The seabed `s` metres off an island's beach: steepest at the waterline, as
 * steep as the beach above it, and easing out to the deep. So a ship meets the
 * bottom close in under the beach -- a destroyer twenty metres off it, a
 * battleship sixty -- and the ground she meets climbs on up out of the water.
 */
function shelfAt(s, L) {
  // The beach goes on down under the water at a gentle slope before the
  // shelf drops away, so the shore is sloped -- a landing craft's tank
  // drives up it -- rather than a step down into deep water.
  return Math.max(-SHELF_DEEP * (1 - Math.exp(-s / L)), -s * COAST_SEA);
}

/** Ashore on a real coast, `d` metres inland. */
function coastProfile(d) {
  // Offshore: the beach runs on down under the water as a slope, so the
  // shore is a sloping beach a tank can drive out of the sea onto, and not a
  // bank; down to the deep within a couple of hundred metres.
  if (d <= 0) return Math.max(-SHELF_DEEP, d * COAST_SEA);
  // Ashore: a gentle rise off the beach, easing inland -- low, rolling
  // ground a tank can drive anywhere on, not a range of hills behind the
  // shore. A hundred and sixty metres a couple of miles in.
  return COAST_TOP * (1 - Math.exp(-d / 2400));
}

/**
 * The ground on a real coast: the coast's profile at the vertices of the grid
 * it is drawn on, and flat between them, split the way the renderer splits it.
 *
 * It used to be the profile read straight off the collision mask, whose
 * distances come in steps of a hundred and fifty metres -- so the bottom off a
 * coast was a staircase, and at the shoreline a single step from forty metres
 * down to twenty-five up. The picture lofted the same numbers across a
 * three-hundred-metre grid and drew a ramp. A ship ran into a cliff nobody
 * could see, short of a beach everybody could, and was lifted bodily by the
 * height of it. Now the ground is the ramp.
 */
function coastBase(world, x, z) {
  const g = coastGrid(world);
  if (!g.m.any) return -SHELF_DEEP;
  const fi = (x - g.o) / g.cell;
  const fj = (z - g.o) / g.cell;
  const i = Math.floor(fi);
  const j = Math.floor(fj);
  const at = (a, b) => coastVertex(world, g, a, b);
  return coastLerp(at(i, j), at(i + 1, j), at(i + 1, j + 1), at(i, j + 1), fi - i, fj - j);
}

/**
 * The grid a real coast is drawn on: a vertex at the middle of every cell of
 * the land mask, and a ring of them round the outside.
 *
 * At the middle of the cells and not at their corners, and on every one of
 * them rather than every other. Drawn every other cell, from the corners, the
 * picture was a coarser thing than the mask the hulls run aground on: it stood
 * half a cell off it, every land cell it missed was ground a ship hit and
 * nobody could see, and a spit or an isthmus one cell wide came out as a row
 * of islets with the sea showing through between them. A vertex in each cell
 * is the mask exactly, and the shore falls where the land cells end.
 *
 * `o` is where vertex 0 stands, on both axes; `n` is the last vertex.
 */
export function coastGrid(world) {
  const m = landMask(world);
  if (!m.coast) {
    const n = m.n + 1;
    // The distance to the shore at every vertex, kept with the mask: a
    // lookup for every question asked of the ground rather than nine.
    const d = new Float32Array((n + 1) * (n + 1));
    const raw = (i, j) => {
      const v = m.any ? m.dist[clampI(j - 1, m.n) * m.n + clampI(i - 1, m.n)] : -1e9;
      // The distance is to the far side of the nearest cell of the other
      // kind; the shore itself is the edge between the two, half a cell nearer.
      return v > 0 ? v - m.cell / 2 : v + m.cell / 2;
    };
    // Eased a little across its neighbours, so the shore runs round in
    // curves rather than in the hundred-and-fifty-metre steps of the cells
    // it was rasterised on -- but only ever out to sea, and never across the
    // waterline. A vertex on a land cell keeps all its height, so every bit
    // of ground a hull can run onto is drawn and a spit one cell wide is
    // still a spit; one on a water cell is let up towards the land round it,
    // which fills the shore's inside corners, and stays under the water.
    const keep = m.cell / 4;
    for (let j = 0; j <= n; j++) {
      for (let i = 0; i <= n; i++) {
        let sum = 0;
        for (let b = -1; b <= 1; b++) {
          for (let a = -1; a <= 1; a++) sum += raw(i + a, j + b) * (a ? 1 : 2) * (b ? 1 : 2);
        }
        const v = sum / 16;
        const r = raw(i, j);
        d[j * (n + 1) + i] = r > 0 ? Math.max(r, v) : Math.min(-keep, v);
      }
    }
    m.coast = { m, cell: m.cell, n, o: -m.half - m.cell / 2, d };
  }
  return m.coast;
}

function clampI(i, n) {
  return i < 0 ? 0 : i >= n ? n - 1 : i;
}

/** The profile at vertex (i, j) of the coast's grid: the ground at the middle of its cell. */
function coastVertex(world, g, i, j) {
  return coastProfile(g.d[clampI(j, g.n + 1) * (g.n + 1) + clampI(i, g.n + 1)]);
}

/**
 * Which way a quad of the coast's grid is split: true for the diagonal from
 * (0, 0) to (1, 1). Along whichever diagonal stands higher, so where the land
 * runs corner to corner between two cells the two are joined by a strip of
 * ground rather than cut apart by a strip of sea.
 */
export function coastSplit(h00, h10, h11, h01) {
  return h00 + h11 >= h10 + h01;
}

/** The height at (u, w) across a quad of the coast's grid, split as coastSplit splits it. */
function coastLerp(h00, h10, h11, h01, u, w) {
  if (coastSplit(h00, h10, h11, h01)) {
    return u >= w
      ? h00 + u * (h10 - h00) + w * (h11 - h10)
      : h00 + w * (h01 - h00) + u * (h11 - h01);
  }
  return u + w <= 1
    ? h00 + u * (h10 - h00) + w * (h01 - h00)
    : h11 + (1 - u) * (h01 - h11) + (1 - w) * (h10 - h11);
}

/**
 * The highest the land gets anywhere on this battlefield.
 *
 * Worked out once and kept, because it is the cheap way past a question that
 * is otherwise asked of every shell and every round in the air on every tick:
 * is this thing low enough to have hit the ground? Above this it cannot have,
 * whatever is under it, and the whole of groundHeight -- which walks the
 * islands -- can be skipped.
 */
export function landCeiling(world) {
  if (world._ceiling !== undefined) return world._ceiling;
  let top = 0;
  for (const i of world.islands || []) top = Math.max(top, i.height * 1.05);
  // A real coastline has no island list to read: it climbs off the shore
  // distance field, and groundHeight tops out at COAST_TOP.
  if (world.land && world.land.length) top = Math.max(top, COAST_TOP + 10);
  // And what is built on it: a church spire on a low island stands higher
  // than the island.
  if (world.works) top = Math.max(top, worksCeiling(world));
  world._ceiling = top;
  return top;
}

/**
 * The height of the ground as it is now: the shape it was made with, less
 * whatever has been blown out of it.
 *
 * Craters only ever take ground away and never below the waterline -- a hole
 * in a beach fills with sea and stops being a hole, and a crater that dug
 * through an island would open a channel through it that the collision field
 * knows nothing about, so ships would sail into a hill.
 */
export function groundHeight(world, x, z) {
  const h = keelGround(world, x, z);
  return world.gouges && world.gouges.length ? h + gougeShift(world, x, z) : h;
}

/**
 * The ground with its craters and without the trenches keels have cut in it:
 * what a keel is tested against (she is lying in her own trench, not sinking
 * into it), and what the land's mesh is lofted through (the trenches are drawn
 * on their own, at their own detail).
 */
export function keelGround(world, x, z) {
  const base = baseGround(world, x, z);
  if (base <= 0) return base;
  // Paving and concrete take a shell as damage to what is built on them, not
  // as a hole: see blastWorks.
  if (world.works && (pristine() || worksHard(world, x, z))) return base;
  const g = base - craterDrop(world, x, z);
  // Ground is never dug below the sea -- unless it is the floor of an atomic
  // crater the sea has got into, which is under the water like any seabed.
  if (g < 0.2) return wetAt(world, x, z) ? g : 0.2;
  return g;
}

// ---------------------------------------------------------------------------
// The ground as it is drawn
// ---------------------------------------------------------------------------
//
// groundHeight is exact. The terrain on the screen is not: it is a mesh lofted
// through that field, a radial one a hundred-odd metres between vertices on an
// island and a grid a hundred and fifty metres across on a real coast, and between
// its vertices it is flat. On a hillside that can be metres off the true
// height either way -- which is nothing to a ship and everything to a gun pit
// forty metres across, cut to the true ground and drawn on the mesh: half of it
// stands in the air and the other half is under the hill. So the mesh's own
// layout lives here, the renderer builds from it, and anything that has to sit
// on the ground the captain can see asks drawnGround.

/** Where the rings of an island's mesh fall inside its beach, as a fraction of its radius. */
export const ISLE_RINGS = [
  0, 0.07, 0.14, 0.21, 0.28, 0.35, 0.42, 0.49, 0.56, 0.63,
  0.70, 0.76, 0.82, 0.87, 0.91, 0.935, 0.955, 0.97, 0.98, 0.988, 0.995, 1,
];

// Out over the shelf, in its own lengths off the beach.
const SHELF_RINGS = [0.03, 0.06, 0.1, 0.15, 0.21, 0.28, 0.36, 0.45, 0.56, 0.68, 0.83, 1, 1.45, 2.05, 2.9, 4, 5.3, SHELF_OUT];
const RINGS = new WeakMap();

/**
 * Every ring of an island's mesh, as a fraction of its radius: close together
 * across the beach, where the ground turns from sea to land and a ship comes
 * up it, and then out over the whole of the shelf. The mesh used to stop a
 * third of a radius out at a made-up depth that was not the seabed the keels
 * were tested against.
 */
export function isleRings(isle) {
  let r = RINGS.get(isle);
  if (!r) {
    const L = shelfRun(isle) / isle.r;
    r = [...ISLE_RINGS, ...SHELF_RINGS.map((k) => 1 + L * k)];
    RINGS.set(isle, r);
  }
  return r;
}

/** How many spokes an island's mesh is built with. */
export function isleSpokes(isle) {
  // A whole number of spokes to every one of the outline's own samples
  // (RIM_N), so a spoke stands on each of them. The outline turns a corner
  // at every sample, and a spoke count that did not land on them drew a
  // straight edge across the corner: a beach the mesh had up to sixteen
  // metres inside the outline every hull and shell was tested against.
  const want = Math.max(48, Math.min(120, Math.round(isle.r / 8)));
  return Math.round(want / RIM_N) * RIM_N;
}

// The mesh's vertices, kept once they have been worked out. Each is the true
// ground at a fixed point, so it only changes when the ground does -- a
// crater, a breach, a crater flooding -- and every one of those moves
// `groundRev` (a battlefield's craters put down at once replace the list
// itself). A ship's keel is tested against the drawn mesh at a dozen points
// along her every tick, and each of those points is a triangle of vertices:
// worked out fresh, that was a tenth of the whole simulation in a fleet
// action. Held off the world in a WeakMap so it never goes down the wire.
const VERTS = new WeakMap();
function vertStore(world) {
  const rev = world.groundRev || 0;
  const w = world.works;
  // The works too, as they stand: they are raised a site at a time.
  const sites = w ? w.cities.length : -1;
  const walls = w ? w.walls : null;
  let c = VERTS.get(world);
  if (!c || c.rev !== rev || c.craters !== world.craters || c.works !== w || c.ruin !== world.ruin
    || c.sites !== sites || c.walls !== walls) {
    c = { rev, craters: world.craters, works: w, ruin: world.ruin, sites, walls, isles: new Map(), coast: new Map() };
    VERTS.set(world, c);
  }
  return c;
}

/** A vertex of an island's mesh: spoke `i`, ring `j`. */
export function isleVertex(world, isle, spokes, i, j) {
  // While the works are being read as built the ground is not the ground
  // the battle has, and nothing read then is kept.
  if (pristine()) return makeIsleVertex(world, isle, spokes, i, j);
  const c = vertStore(world);
  let row = c.isles.get(isle);
  if (!row || row.spokes !== spokes) {
    row = { spokes, v: new Array(spokes * isleRings(isle).length) };
    c.isles.set(isle, row);
  }
  const k = j * spokes + i;
  return row.v[k] || (row.v[k] = makeIsleVertex(world, isle, spokes, i, j));
}

function makeIsleVertex(world, isle, spokes, i, j) {
  const a = (i / spokes) * TAU;
  const R = islandRadius(isle, a);
  const f = isleRings(isle)[j];
  const x = isle.x + Math.sin(a) * R * f;
  const z = isle.z + Math.cos(a) * R * f;
  // The ground itself, out over the shelf as much as on the hill: the beach
  // and the bottom a ship can see are the ones she runs onto. Out past its
  // own beach it stays under the water: where its shelf runs in under a
  // neighbour's hill, the neighbour's mesh is the one that draws that hill.
  const y = keelGround(world, x, z);
  if (f <= 1) return [x, y, z];
  // Out over its shelf it is its own shelf and no higher: where it runs in
  // over a neighbour's, the neighbour's own mesh -- finer there, close in
  // under its beach -- is the one that draws that ground. Lofted between
  // its own few far rings over a neighbour's slope instead, it drew a shoal
  // nine metres high in water twelve deep, and a keel touched it.
  return [x, Math.min(y, -0.3, shelfAt(R * (f - 1), shelfRun(isle))), z];
}

// Height inside triangle abc at (x, z), or NaN when the point is outside it.
function inTri(a, b, c, x, z) {
  const d = (b[2] - c[2]) * (a[0] - c[0]) + (c[0] - b[0]) * (a[2] - c[2]);
  if (Math.abs(d) < 1e-9) return NaN;
  const l1 = ((b[2] - c[2]) * (x - c[0]) + (c[0] - b[0]) * (z - c[2])) / d;
  const l2 = ((c[2] - a[2]) * (x - c[0]) + (a[0] - c[0]) * (z - c[2])) / d;
  const l3 = 1 - l1 - l2;
  const e = -1e-6;
  if (l1 < e || l2 < e || l3 < e) return NaN;
  return l1 * a[1] + l2 * b[1] + l3 * c[1];
}

// The island's mesh height at a point, or NaN off it.
function isleDrawn(world, isle, x, z) {
  const dx = x - isle.x;
  const dz = z - isle.z;
  const d = Math.hypot(dx, dz);
  const rings = isleRings(isle);
  const last = rings.length - 1;
  if (d > (isle.rmax || isle.r) * rings[last] + 1) return NaN;
  const spokes = isleSpokes(isle);
  const bearing = Math.atan2(dx, dz);
  const t = (((bearing / TAU) % 1) + 1) % 1 * spokes;
  const i = Math.floor(t) % spokes;
  const i2 = (i + 1) % spokes;
  const v = (s, j) => isleVertex(world, isle, spokes, s, j);
  // Which ring it is in, as the mesh has it: the rings are drawn as straight
  // chords between the spokes, so a point's place between them is its
  // weights on the two spokes' rim points (p = α·A + β·B; on ring r,
  // α + β = r) -- not its distance over the outline's radius on its own
  // bearing, which bows out between the spokes. Read that way, a point on
  // the beach, where the rings are half a percent of the radius apart, was
  // looked for several rings from where it was, not found on its own
  // island, and given the depth of a neighbour's shelf.
  const a0 = (i / spokes) * TAU, a1 = (i2 / spokes) * TAU;
  const R0 = islandRadius(isle, a0), R1 = islandRadius(isle, a1);
  const Ax = Math.sin(a0) * R0, Az = Math.cos(a0) * R0;
  const Bx = Math.sin(a1) * R1, Bz = Math.cos(a1) * R1;
  const det = Ax * Bz - Az * Bx;
  const f = Math.abs(det) > 1e-9
    ? ((dx * Bz - dz * Bx) + (Ax * dz - Az * dx)) / det
    : d / islandRadius(isle, bearing);
  let k = 0;
  while (k < last && rings[k + 1] <= f) k++;
  // The summit fan, then ring by ring outward: the same triangles the
  // renderer puts down, in the same winding.
  let h = NaN;
  if (k <= 1) {
    h = inTri(v(i, 0), v(i, 1), v(i2, 1), x, z);
    if (!Number.isNaN(h)) return h;
  }
  const quad = (j) => {
    const a = v(i, j);
    const b = v(i, j + 1);
    const c = v(i2, j);
    const e = v(i2, j + 1);
    const q = inTri(a, b, e, x, z);
    return Number.isNaN(q) ? inTri(a, e, c, x, z) : q;
  };
  for (let j = Math.max(1, k - 1); j < Math.min(last, k + 2); j++) {
    h = quad(j);
    if (!Number.isNaN(h)) return h;
  }
  // Rounding on a quad's edge: the rest of this wedge, nearest first.
  for (let s = 2; s < last; s++) {
    for (const j of [k - s, k + s]) {
      if (j < 1 || j >= last) continue;
      h = quad(j);
      if (!Number.isNaN(h)) return h;
    }
  }
  if (k > 1) {
    h = inTri(v(i, 0), v(i, 1), v(i2, 1), x, z);
    if (!Number.isNaN(h)) return h;
  }
  return NaN;
}

// The coast mesh's height at a point, or NaN where no quad is drawn.
function coastDrawn(world, x, z) {
  const g = coastGrid(world);
  if (!g.m.any) return NaN;
  const fi = (x - g.o) / g.cell;
  const fj = (z - g.o) / g.cell;
  const i = Math.floor(fi);
  const j = Math.floor(fj);
  const store = pristine() ? null : vertStore(world).coast;
  const at = (a, b) => {
    if (!store) return keelGround(world, g.o + a * g.cell, g.o + b * g.cell);
    const k = a * 131072 + b;
    let h = store.get(k);
    if (h === undefined) { h = keelGround(world, g.o + a * g.cell, g.o + b * g.cell); store.set(k, h); }
    return h;
  };
  return coastLerp(at(i, j), at(i + 1, j), at(i + 1, j + 1), at(i, j + 1), fi - i, fj - j);
}

/**
 * The height of the terrain as it is drawn, in metres.
 *
 * Where two islands' meshes overlap the higher one is what shows. Off every
 * mesh it is the true ground, which out there is the seabed.
 */
export function drawnGround(world, x, z) {
  let top = -Infinity;
  for (const i of world.islands || []) {
    const h = isleDrawn(world, i, x, z);
    if (h > top) top = h;
  }
  if (world.land?.length) {
    const h = coastDrawn(world, x, z);
    if (h > top) top = h;
  }
  if (top === -Infinity) top = keelGround(world, x, z);
  // A sea wall is drawn as itself, not lofted on the terrain's coarse mesh:
  // along its width the ground as drawn is its walkway.
  if (world.works?.walls?.length) {
    const on = wallAt(world, x, z);
    if (on) top = Math.max(top, keelGround(world, x, z));
  }
  return top;
}

/** Signed distance to the shore in metres: positive inland, negative at sea.
 *  Read off the field, so it agrees with the collision to within a cell. */
export function shoreDistance(world, x, z) {
  const m = landMask(world);
  if (!m.any) return -9999;
  const i = Math.min(m.n - 1, Math.max(0, Math.floor((x + m.half) / m.cell)));
  const j = Math.min(m.n - 1, Math.max(0, Math.floor((z + m.half) / m.cell)));
  return m.dist[j * m.n + i];
}

/** Where a hull stands in her team's line, whatever is there. */
function linePoint(world, team, index) {
  const sign = team === 0 ? -1 : 1;
  const spacing = 420;
  // Fleets form up at gun range of one another rather than on the border. On a
  // fifty-thousand-yard battlefield the borders are forty-four kilometres
  // apart, which at thirty knots is three-quarters of an hour before anybody
  // sights anybody — the sea room is there to manoeuvre in, not to steam across.
  const half = Math.min(world?.half || MAP_HALF, MAP_HALF) - 900;
  const x = ((index % 8) - 3.5) * spacing;
  const z = sign * half - sign * Math.floor(index / 8) * 500;
  return { x, z };
}

/** Spawn line for a team: team 0 starts south (-Z), team 1 north (+Z). */
export function spawnPoint(world, team, index) {
  // A hull berthed by hand is told no place in the line: hers is the first.
  index = Math.max(0, Math.floor(index) || 0);
  const { x, z } = linePoint(world, team, index);
  const heading = team === 0 ? 0 : Math.PI;
  if (!world || !landMask(world).any) return { x, z, heading };
  // The line may fall on a headland now that the land is real, or miles inland.
  // Walk it to water with sea room to get under way: the water the battle is
  // on, and not on top of a hull walked there before her. Both lines are worked
  // out in one order and kept, so the answer never hangs on who asks first.
  const m = landMask(world);
  const kept = (m.berths ||= []);
  const want = index * 2 + (team === 0 ? 0 : 1);
  while (kept.length <= want) {
    const k = kept.length;
    const at = linePoint(world, k % 2, Math.floor(k / 2));
    const free = (gap) => (px, pz) => kept.every((o) => dist(o.x, o.z, px, pz) >= gap);
    const { mine } = mainWater(world);
    const nudge = free(250);
    // A place on her line that is already good stays hers.
    const clear = (!landAt(world, at.x, at.z, 400) && mine(at.x, at.z) ? at : null)
      || afloat(world, at, 400, (px, pz) => mine(px, pz) && nudge(px, pz))
      || nearestSea(world, at.x, at.z, free(420))
      || nearestSea(world, at.x, at.z, free(150))
      || nearestSea(world, at.x, at.z) || at;
    kept.push({ x: clear.x, z: clear.z });
  }
  return { x: kept[want].x, z: kept[want].z, heading };
}

/**
 * True when the segment a->b is broken by land.
 *
 * `ignore` takes one island out of the test. A gun standing on a hill is not
 * blocked by the hill it is standing on — that is the whole reason it was put
 * there — and a flat test run from a point inside an island would otherwise
 * say every bearing from it was closed.
 */
export function blockedByLand(world, ax, az, bx, bz, ignore = null) {
  if (landBlocks(world, ax, az, bx, bz)) return true;
  for (const i of world.islands) {
    if (i === ignore) continue;
    // Closest approach of the segment to the island centre, tested against the
    // rim on that bearing rather than against a circle: a sight line down a bay
    // is open and one over a headland is not, and a circle cannot tell them
    // apart.
    const dx = bx - ax, dz = bz - az;
    const len2 = dx * dx + dz * dz;
    let t = len2 > 0 ? ((i.x - ax) * dx + (i.z - az) * dz) / len2 : 0;
    if (t < 0) t = 0; else if (t > 1) t = 1;
    const cx = ax + dx * t, cz = az + dz * t;
    if (dist(cx, cz, i.x, i.z) < islandRadius(i, Math.atan2(cx - i.x, cz - i.z))) return true;
  }
  return false;
}

export function islandAt(world, x, z, pad = 0) {
  for (const i of world.islands) {
    const dx = x - i.x;
    const dz = z - i.z;
    const d = Math.hypot(dx, dz);
    // Cheap reject first, against the island's own longest reach.
    if (d > (i.rmax || i.r) + pad) continue;
    if (d < islandRadius(i, Math.atan2(dx, dz)) + pad) return i;
  }
  // Real coastline. Nothing above needs to know which shape it hit, only that
  // it is aground, so the whole shore answers as one piece of land.
  //
  // Only asked when there is a coastline to ask about. The mask carries the
  // islands as well now, and its cells are a hundred and fifty metres across —
  // so a shell a few metres off a small island's beach would come back ashore
  // from the mask after the exact test above had already said it was in the
  // water. The rim is the answer for an island; the mask is the answer for a
  // coast; a battlefield never has both.
  if (world.land?.length && coastLand(world, x, z, pad)) return SHORE;
  return null;
}

/**
 * Ashore on a real coast: the ground itself above the water, here or
 * anywhere round the pad. The ground, and not the hundred-and-fifty-metre
 * cells of the land mask it is drawn from: the shore as drawn runs between
 * the cells' middles, and a point half a cell either side of it was land to
 * one test and sea to the other.
 */
function coastLand(world, x, z, pad) {
  if (!landAt(world, x, z, pad + MASK_CELL)) return false;
  if (rawGround(world, x, z) > 0) return true;
  if (pad <= 0) return false;
  for (let a = 0; a < 8; a++) {
    const th = (a / 8) * Math.PI * 2;
    if (rawGround(world, x + Math.cos(th) * pad, z + Math.sin(th) * pad) > 0) return true;
  }
  return false;
}

/** What islandAt hands back for the real coastline. */
const SHORE = { x: 0, z: 0, r: 0, shore: true, height: 120 };
