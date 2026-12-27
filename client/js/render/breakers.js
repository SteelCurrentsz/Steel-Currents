// Where the sea meets a ship.
//
// Two things, and they are the same event seen from either side of her
// plating. The sea used to run straight through every hull on it: a crest a
// little higher than her deck edge stood across the whole of her deck, flat,
// because a wave a few hundred metres long is flat over the width of a ship --
// so a sea that had slightly topped her side had her entire quarterdeck under
// a sheet of water. Now the sea is not drawn inside a hull at all, and against
// her it is held down to just under her deck edge (see HULL_GLSL in ocean.js).
//
// What that wave would have put on her deck has to go somewhere, and where it
// goes is up her side. Every ship close to the eye has the sea read off both
// her sides each frame, at stations stem to stern: how near it stands to her
// deck edge, and how fast it is climbing her -- because she is coming down
// into it, or it is coming up her, or her bow is being driven into the face
// of it. Where it is climbing hard and close to the top, it bursts off her
// plating: a curtain thrown up the side the wave struck and out away from
// her, as long as the stretch of her the wave met, shooting up in ropes and
// sheets, tearing into drops and blowing off downwind as mist.
//
// None of it is round. A splash out of a point is a fountain; a wave breaking
// against a ship breaks along a length of her, so the spray is laid along her
// side between the stations that felt it, thickest where the wave hit hardest
// and thinning toward where it did not. The sheets are drawn out along the way
// they are going and torn at the edges; the drops are the streaks they leave.
// And all of it comes and goes on a smooth envelope: the force on each station
// eases up and eases off, so a wave running down her side throws a curtain
// that travels with it rather than one that flickers on and off.

import * as THREE from '../../../vendor/three.module.js';
import { MAX_HULLS, HULL_STATIONS, HOLD_MARGIN } from './ocean.js';
import { noiseTexture, SKIES, SPRAY_TINT } from './muzzleblast.js';

/**
 * Where the sea's surface stands on a hull floating level, in her own frame.
 *
 * Every hull is floated a metre down -- see syncEntities in game.js -- so the
 * sea meets her a metre above the waterline she was drawn to.
 */
export const FLOAT_Y = 1.0;

// What each card is.
export const SHEET = 0;   // water torn off her side, the body of the splash
export const DROP = 1;    // what it comes apart into
export const MIST = 2;    // what blows off the top of it
/** Whether the mist cards are thrown at all. They are not; see throw(). */
const MIST_CARDS = false;

/** How far off the eye a hull is still described to the sea, in metres. */
// Nearer than this, her wake is kept to where her stem meets the sea.
const MEET_RANGE = 2500;
const HULL_RANGE = 9000;
/** And how far off spray off her is still worth throwing. */
const SPRAY_RANGE = 2600;
/** Stations along each side the sea is read at, stem to stern. */
const WATCH = 28;
/**
 * How many bursts a metre of her side throws a second, at full force. Each is
 * a sheet and the drops it breaks into, and now and then a puff of mist.
 */
const BURST_RATE = 2.2;
/** Where her forefoot is read for a slam, as fractions of her length from aft. */
const BOW_AT = [0.82, 0.88, 0.93];

function smooth(a, b, x) {
  const t = Math.min(1, Math.max(0, (x - a) / (b - a)));
  return t * t * (3 - 2 * t);
}

const _box = new THREE.Box3();

// ---------------------------------------------------------------- plan --

/**
 * Read a curve laid out at increasing z, piecewise straight; `outside` is what
 * it is past either end, or null to hold the end value.
 */
function readAt(zs, vs, z, outside) {
  const n = zs.length;
  if (z <= zs[0]) return outside === null ? vs[0] : (z === zs[0] ? vs[0] : outside);
  if (z >= zs[n - 1]) return outside === null ? vs[n - 1] : (z === zs[n - 1] ? vs[n - 1] : outside);
  let lo = 0;
  let hi = n - 1;
  while (hi - lo > 1) {
    const mid = (lo + hi) >> 1;
    if (zs[mid] <= z) lo = mid; else hi = mid;
  }
  const f = (z - zs[lo]) / Math.max(1e-9, zs[hi] - zs[lo]);
  return vs[lo] + (vs[hi] - vs[lo]) * f;
}

/** The least of a curve anywhere between a and b. */
function leastOver(zs, vs, a, b, outside) {
  let m = Math.min(readAt(zs, vs, a, outside), readAt(zs, vs, b, outside));
  for (let i = 0; i < zs.length; i++) if (zs[i] > a && zs[i] < b && vs[i] < m) m = vs[i];
  return m;
}

/**
 * How high her side is drawn, along her: the top of her plating, read off the
 * triangles she is drawn with.
 *
 * Her lines are held to her plating only as high as her plating goes. Above
 * that they say what they always said, and they are generous: the Graf Spee's
 * forecastle side is drawn to five and a half metres where her sheer stands
 * at seven, and asked about six metres there her lines answer with the beam
 * of the ship. So this slices her, at a hand's breadth at a time up from the
 * water, and finds where she stops being as wide as she was -- on both sides
 * at once, the way her insides are fitted, so that a gallery or a gun tub on
 * one side is not taken for her side.
 *
 * Returns the height at each of `bins` lengths of her between z0 and z1, or
 * null if she has nothing to measure.
 *
 * And while it is going through all of her, into `ends` if it is given: how far
 * forward and how far aft her steel reaches on her middle line at each of
 * END_LEVELS about her waterline, which is the line of her stem and her counter
 * as they are drawn. (Her lines say nothing of either: they are read a foot or
 * two inside her, and out at her ends there is no such place.)
 */
export const END_LEVELS = [-3, -2, -1, 0, 1, 2, 3, 4, 5].map((d) => 1 + d);
export function sideTops(group, z0, z1, bins, yTop, ends = null) {
  if (!group) return null;
  if (ends) { ends.fore = END_LEVELS.map(() => -Infinity); ends.aft = END_LEVELS.map(() => Infinity); }
  group.updateMatrixWorld(true);
  const inv = group.matrixWorld.clone().invert();
  const m = new THREE.Matrix4();
  const v = new THREE.Vector3();
  const DY = 0.2;
  const y0 = FLOAT_Y + 0.4;
  const ny = Math.max(2, Math.ceil((yTop - y0) / DY) + 1);
  const dz = (z1 - z0) / bins;
  // Port and starboard limits of her plating, by station and height.
  const lo = new Float32Array(bins * ny).fill(Infinity);
  const hi = new Float32Array(bins * ny).fill(-Infinity);
  const P = [0, 0, 0, 0, 0, 0, 0, 0, 0];
  const cut = (ax, ay, az, bx, by, bz, y, out, o) => {
    const f = (y - ay) / (by - ay);
    out[o] = ax + (bx - ax) * f;
    out[o + 1] = az + (bz - az) * f;
  };
  const seg = [0, 0, 0, 0];
  const mark = (j, xa, za, xb, zb) => {
    // Every station the cut runs through, not only its two ends: a hull's
    // side is drawn in plates many stations long.
    let ia = Math.floor((Math.min(za, zb) - z0) / dz);
    let ib = Math.floor((Math.max(za, zb) - z0) / dz);
    ia = Math.max(0, ia);
    ib = Math.min(bins - 1, ib);
    for (let k = ia; k <= ib; k++) {
      const zc = Math.min(Math.max(z0 + (k + 0.5) * dz, Math.min(za, zb)), Math.max(za, zb));
      const f = Math.abs(zb - za) < 1e-6 ? 0 : (zc - za) / (zb - za);
      const x = xa + (xb - xa) * f;
      const c = k * ny + j;
      if (x < lo[c]) lo[c] = x;
      if (x > hi[c]) hi[c] = x;
    }
  };
  let any = false;
  const walk = (node) => {
    for (const ch of node.children) {
      // Her insides are inside her, and the ring that marks whose she is is
      // not plating.
      if (ch.userData?.inside) continue;
      const geo = ch.isMesh && !ch.isInstancedMesh ? ch.geometry : null;
      const mat = Array.isArray(ch.material) ? ch.material[0] : ch.material;
      m.multiplyMatrices(inv, ch.matrixWorld);
      // Nothing wholly above the heights being cut, or wholly under them: her
      // masts, her funnels and her bridgework are most of her triangles.
      if (geo && !geo.boundingBox && geo.attributes?.position) geo.computeBoundingBox();
      const box = geo?.boundingBox ? _box.copy(geo.boundingBox).applyMatrix4(m) : null;
      if (box && box.max.y >= y0 && box.min.y <= yTop && !(mat && mat.transparent)) {
        const pos = geo.attributes.position;
        const idx = geo.index;
        const n = idx ? idx.count : pos.count;
        for (let i = 0; i + 2 < n; i += 3) {
          for (let k = 0; k < 3; k++) {
            v.fromBufferAttribute(pos, idx ? idx.getX(i + k) : i + k).applyMatrix4(m);
            P[k * 3] = v.x; P[k * 3 + 1] = v.y; P[k * 3 + 2] = v.z;
          }
          const ya = Math.min(P[1], P[4], P[7]);
          const yb = Math.max(P[1], P[4], P[7]);
          if (ends && yb - ya > 1e-4 && yb > END_LEVELS[0] && ya < 6 && Math.min(Math.abs(P[0]), Math.abs(P[3]), Math.abs(P[6])) < 1.2) {
            for (let j = 0; j < END_LEVELS.length; j++) {
              const y = END_LEVELS[j] + 0.01;
              if (y <= ya || y >= yb) continue;
              for (let e = 0; e < 3; e++) {
                const a = e * 3, b = ((e + 1) % 3) * 3;
                if ((P[a + 1] - y) * (P[b + 1] - y) >= 0) continue;
                cut(P[a], P[a + 1], P[a + 2], P[b], P[b + 1], P[b + 2], y, seg, 0);
                if (Math.abs(seg[0]) > 1.2) continue;
                if (seg[1] > ends.fore[j]) ends.fore[j] = seg[1];
                if (seg[1] < ends.aft[j]) ends.aft[j] = seg[1];
              }
            }
          }
          if (yb - ya < 1e-4 || yb < y0 || ya > yTop) continue;
          const j0 = Math.max(0, Math.ceil((ya - y0) / DY));
          const j1 = Math.min(ny - 1, Math.floor((yb - y0) / DY));
          for (let j = j0; j <= j1; j++) {
            const y = y0 + j * DY;
            let c = 0;
            for (let e = 0; e < 3 && c < 4; e++) {
              const a = e * 3;
              const b = ((e + 1) % 3) * 3;
              if ((P[a + 1] - y) * (P[b + 1] - y) < 0) {
                cut(P[a], P[a + 1], P[a + 2], P[b], P[b + 1], P[b + 2], y, seg, c);
                c += 2;
              }
            }
            if (c === 4) { mark(j, seg[0], seg[1], seg[2], seg[3]); any = true; }
          }
        }
      }
      if (ch.children.length) walk(ch);
    }
  };
  walk(group);
  if (!any) return null;

  const tops = new Float32Array(bins);
  for (let k = 0; k < bins; k++) {
    const at = (j) => {
      const c = k * ny + j;
      return hi[c] > lo[c] ? Math.min(-lo[c], hi[c]) : -1;
    };
    let wide = 0;
    let top = y0;
    for (let j = 0; j < ny; j++) {
      const b = at(j);
      if (wide > 0.5 && b < wide * 0.7 && (j + 1 >= ny || at(j + 1) < wide * 0.7)) break;
      if (b > wide) wide = b;
      if (b >= wide * 0.7) top = y0 + j * DY;
    }
    tops[k] = wide > 0.5 ? top : NaN;
  }
  return tops;
}

/**
 * What the sea has to know about a hull, off the lines she was built to.
 *
 * Every hull in the yard carries her lines -- her half-breadth at a station
 * and a height, held to the plating she is actually drawn with, and her sheer
 * -- for fitting her insides to. They are what this wants too. Three things
 * at each of HULL_STATIONS stations, stem to stern, laid out by z in her own
 * frame:
 *
 *   mask   her half-breadth at the waterline: the narrowest she is anywhere
 *          the sea's surface can stand against her, because she rolls and the
 *          sea runs up and down her side, and the outline it is kept out of
 *          has to be inside her at every one of those heights;
 *   deck   how high her deck edge is. Her sheer says where it was meant to
 *          be; her plating, which her lines are held to, says where it was
 *          drawn -- a quarterdeck a deck lower than the sheer is the plating's
 *          answer, found by climbing her side until she stops being as wide.
 *          Given `group`, the model she is drawn as, her plating is also
 *          measured directly (see sideTops) and the lower answer is kept;
 *   side   how far out her side is just under that edge, which is where a
 *          wave meets her and where its spray leaves her.
 *
 * Every station holds the least of the first two anywhere within a station of
 * it, so reading between two of them -- which the GPU does -- never says she
 * is wider or her deck higher than she is anywhere between them.
 *
 * A submarine has none of this. Her lines are her pressure hull, which is
 * under the water when she is surfaced, and her casing is free-flooding and
 * meant to be swept: a surfaced boat is supposed to have the sea over her.
 */
export function hullPlan(lines, group = null) {
  if (!lines || typeof lines.shellAt !== 'function' || typeof lines.sheer !== 'function') return null;
  const zAt = typeof lines.zAt === 'function'
    ? (t, y) => lines.zAt(t, y)
    : (t) => (t * lines.loa) / 2;
  const FINE = 400;
  const n = FINE + 1;
  const zw = new Float64Array(n);
  const mask = new Float64Array(n);
  const zd = new Float64Array(n);
  const deck = new Float64Array(n);
  const side = new Float64Array(n);
  const wet = new Float64Array(n);
  const bottom = new Float64Array(n);
  // How wide she is at her widest, so the ends of her can be told from her body.
  let widest = 0;
  for (let i = 0; i <= 20; i++) widest = Math.max(widest, lines.shellAt(-1 + i / 10, FLOAT_Y + 1));
  const body = Math.max(1.5, widest * 0.15);
  const inBody = new Uint8Array(n);
  let highest = 0;
  for (let i = 0; i < n; i++) {
    const t = -1 + (2 * i) / FINE;
    const sheer = lines.sheer(t);
    let m = Infinity;
    const top = Math.min(FLOAT_Y + 1.5, sheer - 0.3);
    for (let y = FLOAT_Y - 2; y <= top + 1e-6; y += 0.25) m = Math.min(m, lines.shellAt(t, y));
    mask[i] = Number.isFinite(m) ? Math.max(0, m) : 0;
    // Not where she is narrowing to her stem or her counter and is a few feet
    // across, where any reading of her plating is a step: there her sheer is
    // all there is to go on. And only where she stays narrow, not where one
    // reading between two of her plates comes up short.
    let edge = sheer;
    let wide = 0;
    highest = Math.max(highest, sheer);
    for (let y = FLOAT_Y + 0.4; y <= sheer + 0.6; y += 0.15) {
      const b = lines.shellAt(t, y);
      if (wide > body && b < wide * 0.7 && lines.shellAt(t, y + 0.3) < wide * 0.7) {
        edge = y - 0.15;
        break;
      }
      if (b > wide) wide = b;
    }
    inBody[i] = wide > body ? 1 : 0;
    deck[i] = Math.min(edge, sheer + 0.3);
    // Her breadth at the waterline itself, as the eye sees it where the sea
    // meets her: the middle reading of a few about the waterline, so one bad
    // reading between two of her plates (the mask above takes the least, and
    // on some lines that is a hole) does not pull it in to nothing.
    {
      const r = [];
      for (let y = FLOAT_Y - 0.6; y <= FLOAT_Y + 0.61; y += 0.3) r.push(lines.shellAt(t, y) || 0);
      r.sort((a, b) => a - b);
      wet[i] = Math.max(0, r[r.length >> 1]);
    }
    // And how low she goes here: her bottom at this station, or, where she
    // stands clear of the water (her counter, the flare over her forefoot),
    // the underside of her there. A sea that falls below it is not touching
    // her at this station, and makes no white water against her.
    {
      let y = FLOAT_Y;
      if (!(lines.shellAt(t, y) > 0.1)) {
        while (y < sheer && !(lines.shellAt(t, y) > 0.1)) y += 0.25;
      } else {
        let lastIn = y;
        for (let d = y - 0.25; d >= FLOAT_Y - 20; d -= 0.25) {
          if (lines.shellAt(t, d) > 0.1) lastIn = d;
          else if (lastIn - d > 1.5) break;
        }
        y = lastIn;
      }
      bottom[i] = y;
    }
    zw[i] = zAt(t, FLOAT_Y);
    zd[i] = zAt(t, deck[i]);
  }
  const ends = {};
  // And where her plating is drawn to, which is lower than her lines in
  // places and is the deck edge a sea actually meets.
  if (group) {
    let lo = Infinity;
    let hi = -Infinity;
    for (let i = 0; i < n; i++) {
      lo = Math.min(lo, zd[i], zw[i]);
      hi = Math.max(hi, zd[i], zw[i]);
    }
    lo -= 1;
    hi += 1;
    const bins = Math.min(1000, Math.max(16, Math.ceil((hi - lo) / 0.5)));
    const tops = sideTops(group, lo, hi, bins, highest + 1, ends);
    // Neither end draws in as it goes up: a level read short there missed her.
    if (ends.fore) for (let j = 4; j < END_LEVELS.length; j++) {
      ends.fore[j] = Math.max(ends.fore[j], ends.fore[j - 1]);
      ends.aft[j] = Math.min(ends.aft[j], ends.aft[j - 1]);
    }
    if (tops) {
      for (let i = 0; i < n; i++) {
        if (!inBody[i]) continue;
        const k = Math.min(bins - 1, Math.max(0, Math.floor(((zd[i] - lo) / (hi - lo)) * bins)));
        const top = tops[k];
        if (Number.isFinite(top) && top < deck[i]) deck[i] = Math.max(FLOAT_Y + 0.3, top);
      }
    }
  }
  // A deck does not come and go over a couple of feet of her, so a reading
  // that stands alone is taken for the plating and not for the deck: the
  // middle of seven, each way along her. A step a deck down -- a quarterdeck
  // -- runs for tens of metres and comes through it untouched.
  {
    const was = Float64Array.from(deck);
    const win = [];
    for (let i = 0; i < n; i++) {
      win.length = 0;
      for (let k = Math.max(0, i - 3); k <= Math.min(n - 1, i + 3); k++) win.push(was[k]);
      win.sort((a, b) => a - b);
      deck[i] = win[win.length >> 1];
    }
  }
  for (let i = 0; i < n; i++) {
    const t = -1 + (2 * i) / FINE;
    zd[i] = zAt(t, deck[i]);
    // Out on her plating rather than on the lines, which are held a hand's
    // breadth inside it.
    const b = lines.shellAt(t, deck[i] - 0.35);
    side[i] = b > 0 ? b + 0.55 : 0;
  }
  // Freeboard amidships. A hull whose deck is not well clear of the water is a
  // boat's pressure hull, and the sea is meant to be over her.
  const mid = deck[FINE >> 1];
  if (!(mid > FLOAT_Y + 1.2)) return null;

  const z0 = Math.min(zw[0], zd[0]);
  const z1 = Math.max(zw[n - 1], zd[n - 1]);
  const S = HULL_STATIONS;
  const dz = (z1 - z0) / (S - 1);
  const rows = new Float32Array(S * 4);
  // A second row: her waterline as the sea meets her (half-breadth, and the
  // height of her underside at each station). What the white water against
  // her is laid on -- see hullWake in ocean.js.
  const wetRows = new Float32Array(S * 4);
  let beam = 0;
  let wetBeam = 0;
  for (let k = 0; k < S; k++) {
    const z = z0 + k * dz;
    rows[k * 4] = Math.max(0, leastOver(zw, mask, z - dz, z + dz, 0));
    rows[k * 4 + 1] = leastOver(zd, deck, z - dz, z + dz, null);
    rows[k * 4 + 2] = Math.max(0, readAt(zd, side, z, 0));
    beam = Math.max(beam, rows[k * 4 + 2] * 2);
    // The middle of the readings over the station's own span, for the same
    // reason as above.
    const near = [];
    for (let i = 0; i < n; i++) if (Math.abs(zw[i] - z) <= dz) near.push(wet[i]);
    near.sort((a, b) => a - b);
    wetRows[k * 4] = near.length ? near[near.length >> 1] : Math.max(0, readAt(zw, wet, z, 0));
    wetRows[k * 4 + 1] = readAt(zw, bottom, z, null);
    wetBeam = Math.max(wetBeam, wetRows[k * 4] * 2);
  }
  return {
    z0, z1, span: z1 - z0, rows, beam, deckMid: mid, freeboard: mid - FLOAT_Y,
    ends: ends.fore && ends.fore.every((z, j) => Number.isFinite(z) && z - ends.aft[j] > (z1 - z0) * 0.6) ? ends : null,
    wetRows, wetBeam: wetBeam || beam, wz0: Math.min(zw[0], zw[n - 1]), wz1: Math.max(zw[0], zw[n - 1]),
  };
}

/** What a plan says at z in her own frame, read between stations as the GPU reads it. */
export function planAt(plan, z, out = {}) {
  const S = HULL_STATIONS;
  const u = Math.min(1, Math.max(0, (z - plan.z0) / plan.span)) * (S - 1);
  const k = Math.min(S - 2, Math.floor(u));
  const f = u - k;
  const r = plan.rows;
  out.mask = r[k * 4] + (r[k * 4 + 4] - r[k * 4]) * f;
  out.deck = r[k * 4 + 1] + (r[k * 4 + 5] - r[k * 4 + 1]) * f;
  out.side = r[k * 4 + 2] + (r[k * 4 + 6] - r[k * 4 + 2]) * f;
  return out;
}

/** How far out from her the sea feels her, in metres. */
export function holdReach(plan) { return 6 + 0.3 * plan.beam; }
/** How softly it is eased down to her deck edge, in metres. */
export function holdSoftness(plan) { return Math.min(1.1, Math.max(0.5, plan.freeboard * 0.3)); }

// Worked out once a class. Her lines do not change, and the walk down them and
// over her plating is the better part of a frame for a big ship.
const PLANS = new Map();

export function planOf(view) {
  const cls = view.cls;
  if (!cls || cls.dive) return null;
  const key = view.classId || cls.id;
  if (PLANS.has(key)) return PLANS.get(key);
  const plan = hullPlan(view.group?.userData?.lines, view.group);
  PLANS.set(key, plan);
  return plan;
}

/**
 * How much of her the sea still has to keep off, nought to one.
 *
 * All of it while she floats. As she settles the sea is let in over her --
 * the outline it is kept out of draws in from her sides -- and once she has
 * gone, or broken, or is a boat under the water, none of it.
 */
export function holdStrength(view, plan) {
  if (!view.group || view.group.visible === false) return 0;
  // Blown apart by her magazine or cut in two, her own outline is no longer
  // where her steel is: the pieces have gone their own ways and the plan of
  // her as built would cut a hole in the sea where nothing is, and the sky
  // shows through it.
  if (view.going || view.rupture || view.severed) return 0;
  const settle = (view.sinkY || 0) / Math.max(1, plan.freeboard);
  // Nor once she is laid well over or down by an end: a ship rolling over
  // has her bottom coming up out of the sea, and holding the sea to the
  // waterline she was built to draws a sheet of water across her keel.
  const lay = Math.abs(view.heelBy || 0) + Math.abs(view.trimBy || 0);
  return (1 - smooth(0.25, 0.6, settle)) * (1 - smooth(0.1, 0.6, view.depth || 0))
    * (1 - smooth(0.12, 0.35, lay));
}

// ------------------------------------------------------------- shaders --

const VERT = /* glsl */`
attribute vec4 iCenter;   // where, and the half-width of the card
attribute vec4 iVel;      // which way it is going, and how long a streak that leaves
attribute vec4 iA;        // age, life, seed, what it is
attribute vec4 iB;        // opacity, the sea under it, how hard it was thrown, spare
uniform float uFogDensity;
uniform vec3 uSunDir;
varying vec2 vUv;
varying vec4 vA;
varying vec4 vB;
varying float vAspect;
varying float vKeep;
varying float vFog;
varying float vBack;
varying float vThin;

void main() {
  vUv = position.xy * 2.0;
  vA = iA;
  vB = iB;
  vec4 mv = viewMatrix * vec4(iCenter.xyz, 1.0);
  vec3 vv = (viewMatrix * vec4(iVel.xyz, 0.0)).xyz;
  // Which way it is crossing the screen: its velocity seen from the eye, less
  // the part of it that is only coming toward the eye or going away.
  float depth = min(mv.z, -0.5);
  vec2 sv = vv.xy - mv.xy * (vv.z / depth);
  float sl = length(sv);
  vec2 ax = sl > 1e-4 ? sv / sl : vec2(0.0, 1.0);
  vec2 pe = vec2(-ax.y, ax.x);
  // Drawn out along it by how far it goes in the moment the eye takes it in:
  // water in flight is a streak, not a blob.
  float R = iCenter.w;
  // Never smaller than a pixel or so. A drop a few inches across is a fraction
  // of one from a cable off, and a card that small comes and goes as it
  // crosses the pixel grid -- which is a sparkle, not spray. Kept at a pixel
  // and thinned in proportion, it covers the screen it really covers.
  float least = 0.0022 * -depth / projectionMatrix[1][1];
  vThin = R < least ? (R * R) / (least * least) : 1.0;
  R = max(R, least);
  float along = R + 0.5 * sl * iVel.w;
  vAspect = along / R;
  vec2 off = ax * (position.y * 2.0 * along) + pe * (position.x * 2.0 * R);
  mv.xy += off;
  // Where on the card is in the world, for the sea: going back into the water
  // softly rather than cut off along the swell in a hard line. The rows of the
  // view matrix are the camera's axes, so this is the card's own up and right.
  float wy = iCenter.y + viewMatrix[1][0] * off.x + viewMatrix[1][1] * off.y;
  vKeep = smoothstep(iB.y - 0.3, iB.y + 0.6 + R * 0.35, wy);
  // And thinned as the eye goes into it, or spray over the bridge is one white
  // card across the screen.
  vKeep *= smoothstep(0.6 * R, 2.5 * R + 1.0, -mv.z);
  vec3 sunV = normalize((viewMatrix * vec4(uSunDir, 0.0)).xyz);
  vBack = max(0.0, dot(normalize(mv.xyz), sunV));
  float fd = uFogDensity * length(mv.xyz);
  vFog = 1.0 - exp(-fd * fd);
  gl_Position = projectionMatrix * mv;
}
`;

const FRAG = /* glsl */`
uniform sampler2D uNoise;
uniform vec3 uSunDir;
uniform vec3 uSunCol;
uniform vec3 uSkyCol;
uniform vec3 uFogColor;
uniform vec3 uTint;
varying vec2 vUv;
varying vec4 vA;
varying vec4 vB;
varying float vAspect;
varying float vKeep;
varying float vFog;
varying float vBack;
varying float vThin;

float vn(vec3 x) {
  vec3 p = floor(x);
  vec3 f = fract(x);
  f = f * f * (3.0 - 2.0 * f);
  vec2 uv = p.xy + vec2(37.0, 17.0) * p.z + f.xy;
  vec2 rg = texture2D(uNoise, (uv + 0.5) / 256.0).xy;
  return mix(rg.x, rg.y, f.z);
}

void main() {
  vec2 p = vUv;
  float r = length(p);
  float age = vA.x;
  float u = clamp(age / vA.y, 0.0, 1.0);
  float seed = vA.z;
  float kind = vA.w;
  // The card in its own proportions, so the grain of the noise is the same
  // along it as across it however far it has been drawn out.
  vec2 q = vec2(p.x, p.y * vAspect);
  float a;
  float lit = 1.0;
  // How much of what is seen here is foam -- bubbles and torn threads, which
  // are white -- rather than water itself, which is glass: a thick tongue of
  // green sea thrown up her side is grey-green and half see-through, and only
  // its broken edges and the lace through it are white.
  float foamy = 1.0;
  if (kind < 0.5) {
    // A sheet of water thrown up her side. It has no outline of its own: what
    // gives white water its shape is the grain in it -- fine ropes and threads
    // drawn out the way it is going, and the holes between them -- so the
    // card is only a soft envelope, feathered out to nothing well inside its
    // edges, and everything that reads as water is in the fine noise inside
    // it. A card cut to a shape by coarse noise reads as a blob, however the
    // blob is drawn; a hundred soft ones overlapping read as a curtain.
    //
    // It used to be streaked hard along its way, fine across and long along,
    // under a gaussian across and a cut along -- and a curtain of those read
    // as a row of white posts stood up her side. Water thrown up is round:
    // it billows, in lobes that each go on billowing, and its edge is torn
    // into gouts and beads. So the envelope is a blob whose outline is
    // pushed in and out by slow noise round it, the grain in it is only a
    // little longer along its way than across, and the edge is the brightest,
    // most broken part of it.
    float lead = p.y * 0.5 + 0.5;
    float drift = age * 1.2;
    // Warp the card before anything is read off it, so no straight line in
    // it -- its edges, its grain -- survives as a straight line.
    vec2 w = p + 0.32 * vec2(
      vn(vec3(p * 1.7 + seed * 23.0, age * 0.7 + seed * 3.0)) - 0.5,
      vn(vec3(p * 1.7 + seed * 41.0 + 7.3, age * 0.7 + seed * 5.0)) - 0.5);
    vec2 g = vec2(w.x * 1.15, w.y * mix(1.0, vAspect, 0.35) * 0.8);
    float f1 = vn(vec3(g * 2.4 + seed * 17.0 - vec2(0.0, drift), seed * 3.0));
    float f2 = vn(vec3(g * 5.0 + seed * 5.0 - vec2(0.0, drift * 1.6), seed * 9.0 + 1.7));
    float f3 = vn(vec3(g * 10.0 + seed * 11.0 - vec2(0.0, drift * 2.4), seed * 13.0 + 4.1));
    float grain = f1 * 0.5 + f2 * 0.32 + f3 * 0.18;
    // The outline: lobes round it, a few big ones and some small, turning
    // slowly as it billows, and out of it the jets -- thin fingers of water
    // shot out past the body, which are what make it water and not smoke.
    // Fuller toward where it is going.
    float ang = atan(w.y, w.x);
    vec2 cs = vec2(cos(ang), sin(ang));
    float lobe = vn(vec3(cs * 1.6 + seed * 29.0, age * 0.9 + seed * 7.0)) * 0.65
               + vn(vec3(cs * 4.2 + seed * 13.0, age * 1.4 + seed * 2.0)) * 0.35;
    float jet = smoothstep(0.58, 0.8, vn(vec3(cs * 4.5 + seed * 37.0, seed * 11.0)));
    float rim = (0.46 + 0.4 * lobe) * mix(0.82, 1.0, smoothstep(-0.6, 0.6, w.y));
    float rr = length(w) / rim;
    float rj = length(w) / min(1.0, rim * (1.0 + 0.6 * jet));
    // Hard enough at the edge to have one, broken enough not to be a line.
    float body = 1.0 - smoothstep(0.8, 1.0, rr);
    float fingers = jet * (1.0 - smoothstep(0.75, 1.0, rj)) * smoothstep(0.7, 1.0, rr);
    float env = max(body, fingers * 0.85);
    env *= 1.0 - smoothstep(0.85, 1.0, r);
    // Foam: the lace of bubbles and threads through white water, the ridges
    // of the noise rather than its hills.
    float l1 = 1.0 - abs(2.0 * f2 - 1.0);
    float l2 = 1.0 - abs(2.0 * f3 - 1.0);
    float lace = l1 * l1 * 0.6 + l2 * l2 * l2 * 0.4;
    // Coming apart as it climbs and ages, from the edge in: holes open in
    // the thin places first and the lace goes last.
    float edge = smoothstep(0.45, 1.0, rr);
    float thr = 0.12 + (0.05 + 0.6 * u) * (0.5 + 0.7 * edge + 0.2 * lead);
    float keep = smoothstep(thr - 0.08, thr + 0.14, grain * 0.7 + lace * 0.45);
    float dens = env * keep * (0.4 + 0.45 * lace);
    a = min(1.0, dens) * smoothstep(0.0, 0.06, age) * (1.0 - smoothstep(0.55, 1.0, u));
    // Thick water is greyer than the foam on it, which is the white: body
    // inside, lace over it, brightest where it is thinnest at the edge.
    lit = mix(0.78, 1.15, clamp(lace * 0.8 + edge * 0.5, 0.0, 1.0)) * (0.94 + 0.1 * f1);
    // Solid water in the young, thick middle; foam at the edge, in the lace,
    // and more of it the longer it has been in the air and torn apart.
    foamy = clamp(lace * 1.1 + edge * 0.7 + u * 0.9 - 0.35 * env * (1.0 - u), 0.0, 1.0);
    // Lit from above: the tops of the billows bright, their undersides in
    // their own shadow.
    lit *= mix(0.78, 1.12, smoothstep(-0.7, 0.8, w.y + (f1 - 0.5) * 0.8));
    // Never a solid card: water in the air always has the world through it.
    a = min(a, 0.9);
  } else if (kind < 1.5) {
    if (r > 1.0) discard;
    // A drop, drawn as the streak it makes in the moment the eye takes it in,
    // brightest at the head.
    // A teardrop: round and bright at the head, tapering to a thin tail
    // behind it, the way a drop is caught by the eye. Drawn square it read as
    // a scatter of white chips.
    float head = smoothstep(-1.0, 0.9, p.y);
    float half_ = mix(0.18, 0.85, head);
    float across = 1.0 - smoothstep(half_ * 0.45, half_, abs(p.x));
    float along = 1.0 - smoothstep(0.55, 1.0, abs(p.y));
    a = across * along * (0.35 + 0.65 * head);
    foamy = 0.75;
    a *= smoothstep(0.0, 0.05, age) * (1.0 - smoothstep(0.75, 1.0, u));
  } else {
    if (r > 1.0) discard;
    // Mist off the top, in wisps rather than a ball: thickening for a moment
    // as it is thrown clear, then thinning out downwind.
    vec3 m3 = vec3(q * 0.9 + seed * 19.0, seed * 5.0 + age * 0.25);
    float w = vn(m3) * 0.6 + vn(m3 * 2.4 + 3.3) * 0.4;
    a = (1.0 - smoothstep(0.2, 1.0, r)) * smoothstep(0.32, 0.78, w + (1.0 - r) * 0.2);
    a *= smoothstep(0.0, 0.3, age) * (1.0 - smoothstep(0.3, 1.0, u));
    lit = 0.92;
  }
  a *= vB.x * vKeep * vThin;
  if (a < 0.003) discard;
  // White water: the sky in it from every side and the sun on it from one,
  // and looking toward the sun through it, it lights up. The sun is taken
  // half out of its colour first: a low sun puts a warm cast on spray, not a
  // pink one, because so much of what a drop sends back is the sky.
  vec3 sun = mix(uSunCol, vec3(dot(uSunCol, vec3(0.333))), 0.5);
  // As grey a white as the foam it falls into: lit by all the sky, not its blue.
  vec3 air = mix(uSkyCol, vec3(dot(uSkyCol, vec3(0.333))), 0.55);
  vec3 col = 0.80 * uTint * (air * 1.2 + sun * (0.62 + 0.38 * clamp(uSunDir.y, 0.0, 1.0))) * lit * 1.1;
  // Water rather than foam: the sea's own grey-green, darker, and glassy --
  // seen through, so it is drawn thinner too.
  col *= mix(vec3(0.50, 0.66, 0.66), vec3(1.0), foamy);
  a *= mix(0.72, 1.0, foamy);
  col += uSunCol * pow(vBack, 5.0) * (0.35 + 0.65 * (1.0 - a)) * 0.9;
  // Against the sun the water lights up green, as a wave's back does.
  col += uSunCol * vec3(0.30, 0.62, 0.52) * pow(vBack, 3.0) * (1.0 - foamy) * 0.5;
  col = mix(col, uFogColor, vFog);
  gl_FragColor = vec4(col * a, a);
}
`;

// ------------------------------------------------------------ breakers --

const _eye = new THREE.Vector3();

/**
 * Where her screws are, in her own frame: the outer pair, which are the
 * foremost and whose wash breaks out along her side. Null for a ship with none.
 */
function screwsOf(view) {
  if (!view.screws?.length || !view.group) return null;
  view.group.updateWorldMatrix(true, true);
  const inv = view.group.matrixWorld.clone().invert(), v = new THREE.Vector3();
  let best = null;
  for (const o of view.screws) {
    v.setFromMatrixPosition(o.matrixWorld).applyMatrix4(inv);
    if (!best || v.z > best.z + 0.5) best = { z: v.z, x: Math.abs(v.x), r: 2 };
  }
  return best && Number.isFinite(best.z) && best.z < 0 ? best : null;
}

/** The sea against every ship near the eye: held off her, and thrown up her side. */
export class Breakers {
  constructor(scene, ocean, { intensity = 1, max } = {}) {
    this.scene = scene;
    this.ocean = ocean;
    this.intensity = intensity;
    this.max = max ?? Math.round(2000 * Math.min(1.8, Math.max(0.4, intensity)));
    this.parts = [];
    this.wind = { x: 0, z: 0 };
    this.fogColor = new THREE.Color(0, 0, 0);
    // What is being watched on each ship, kept with her and gone with her.
    this.watched = new WeakMap();
    // Which plan is in which row of the sea's plan texture.
    this.slots = new Array(MAX_HULLS).fill(null);
    // The hulls bound to the sea this frame, nearest first.
    this.bound = [];

    const geo = new THREE.InstancedBufferGeometry();
    geo.setAttribute('position', new THREE.Float32BufferAttribute(
      [-0.5, -0.5, 0, 0.5, -0.5, 0, 0.5, 0.5, 0, -0.5, 0.5, 0], 3));
    geo.setIndex([0, 1, 2, 0, 2, 3]);
    const attr = (name) => {
      const a = new THREE.InstancedBufferAttribute(new Float32Array(this.max * 4), 4);
      a.setUsage(THREE.DynamicDrawUsage);
      geo.setAttribute(name, a);
      return a;
    };
    this.aCenter = attr('iCenter');
    this.aVel = attr('iVel');
    this.aA = attr('iA');
    this.aB = attr('iB');
    geo.instanceCount = 0;
    this.geo = geo;

    this.noise = noiseTexture();
    this.mat = new THREE.ShaderMaterial({
      vertexShader: VERT,
      fragmentShader: FRAG,
      uniforms: {
        uNoise: { value: this.noise },
        uSunDir: { value: new THREE.Vector3(0.4, 0.75, -0.5).normalize() },
        uSunCol: { value: new THREE.Color() },
        uSkyCol: { value: new THREE.Color() },
        uFogColor: { value: this.fogColor },
        uFogDensity: { value: 0 },
        uTint: { value: new THREE.Color(...SPRAY_TINT) },
      },
      transparent: true,
      depthWrite: false,
      side: THREE.DoubleSide,
      // Premultiplied, the same as the gun smoke, so the two lie over each
      // other properly when a ship fires into her own spray.
      blending: THREE.CustomBlending,
      blendSrc: THREE.OneFactor,
      blendDst: THREE.OneMinusSrcAlphaFactor,
      blendSrcAlpha: THREE.OneFactor,
      blendDstAlpha: THREE.OneMinusSrcAlphaFactor,
    });
    // Raw colours out, like every other effect shader in the game.
    this.mat.toneMapped = false;
    this.setAtmosphere({});

    this.mesh = new THREE.Mesh(geo, this.mat);
    this.mesh.frustumCulled = false;
    this.mesh.renderOrder = 3;
    this.mesh.visible = false;
    scene.add(this.mesh);

    this._order = [];
  }

  /**
   * The hour, the cloud and the wind, as the gun smoke has them: see
   * MuzzleBlasts.setAtmosphere. Spray is lit by the same sky.
   */
  setAtmosphere({ preset = 'day', overcast = 0, sunDir = null, wind = null } = {}) {
    const k = SKIES[preset] || SKIES.day;
    const u = this.mat.uniforms;
    const sun = new THREE.Color(...k.sun);
    const sky = new THREE.Color(...k.sky);
    const flat = (sun.r + sun.g + sun.b) / 3;
    const grey = (sky.r + sky.g + sky.b) / 3 + flat * 0.4;
    u.uSunCol.value.copy(sun).multiplyScalar(1 - 0.85 * overcast);
    u.uSkyCol.value.copy(sky).lerp(new THREE.Color(grey, grey, grey + flat * 0.02), overcast);
    if (sunDir) u.uSunDir.value.copy(sunDir).normalize();
    if (wind) { this.wind.x = wind.x || 0; this.wind.z = wind.z || 0; }
  }

  /** What is being watched on one ship, set up the first time she is seen. */
  stateOf(view) {
    let st = this.watched.get(view);
    if (st !== undefined) return st;
    const plan = view.group ? planOf(view) : null;
    st = null;
    if (plan) {
      // The stations the sea is read at, and what she is at each of them.
      const zs = new Float32Array(WATCH);
      const deck = new Float32Array(WATCH);
      const side = new Float32Array(WATCH);
      const slope = new Float32Array(WATCH);
      const at = {};
      for (let j = 0; j < WATCH; j++) {
        const z = plan.z0 + plan.span * (0.02 + (0.96 * j) / (WATCH - 1));
        planAt(plan, z, at);
        zs[j] = z;
        deck[j] = at.deck;
        side[j] = at.side;
      }
      // Which way her side faces at each: out, and forward where she narrows
      // to her stem. That is what her way drives into the water.
      for (let j = 0; j < WATCH; j++) {
        const a = Math.max(0, j - 1);
        const b = Math.min(WATCH - 1, j + 1);
        slope[j] = (side[b] - side[a]) / Math.max(1e-6, zs[b] - zs[a]);
      }
      const n = WATCH * 2;
      st = {
        view, plan, zs, deck, side, slope,
        over: new Float32Array(n), rise: new Float32Array(n),
        force: new Float32Array(n), sea: new Float32Array(n), push: new Float32Array(n),
        owed: new Float32Array(n),
        // Her forefoot against the sea, for the slam: how deep it is, how
        // fast it is going in, how far clear it has lately been, and how long
        // until it can slam again.
        bowSub: 0, bowRate: 0, bowDry: 0, bowCool: 0,
        m: new THREE.Matrix4(), primed: false,
        px: 0, pz: 0, vx: 0, vz: 0, strength: 0, dist: 0,
      };
      // And her wake is told where her cutwater is, which it springs from.
      st.screws = screwsOf(view);
      st.sideAt = (z) => {
        const f = Math.min(HULL_STATIONS - 1.001, Math.max(0, ((z - plan.z0) / plan.span) * (HULL_STATIONS - 1))), k = Math.floor(f);
        return plan.wetRows[k * 4] + (plan.wetRows[k * 4 + 4] - plan.wetRows[k * 4]) * (f - k);
      };
      view.wake?.fit?.(plan.wz0, plan.wz1, plan.wetBeam, st.sideAt, st.screws);
    }
    this.watched.set(view, st);
    return st;
  }

  /**
   * One frame of it, for the ships in `views` -- anything with a `group`,
   * a `cls` and the founder's state on it, which is to say a ShipView.
   */
  update(dt, camera, views = []) {
    const eye = camera ? camera.getWorldPosition(_eye) : null;
    const live = [];
    for (const view of views) {
      const st = this.stateOf(view);
      if (!st) continue;
      st.strength = holdStrength(view, st.plan);
      if (st.strength <= 0) { st.primed = false; continue; }
      const g = view.group;
      g.updateMatrix();
      st.m.copy(g.matrix);
      if (g.parent) {
        g.parent.updateWorldMatrix(true, false);
        st.m.premultiply(g.parent.matrixWorld);
      }
      const e = st.m.elements;
      st.dist = eye ? Math.hypot(e[12] - eye.x, e[13] - eye.y, e[14] - eye.z) : 0;
      // Her way ahead through the water, for the white water against her
      // (see hullWake in ocean.js): off where she was last frame, along her
      // own fore-and-aft line, so a ship backing or lying stopped has none.
      if (dt > 0 && st.wayAt) {
        const vx = (e[12] - st.wayAt.x) / dt;
        const vz = (e[14] - st.wayAt.z) / dt;
        const fl = Math.hypot(e[8], e[10]) || 1;
        const ahead = (vx * e[8] + vz * e[10]) / fl;
        // A jump is her being put somewhere, not way.
        if (Math.hypot(vx, vz) < 40) st.way += (Math.max(0, ahead) - st.way) * Math.min(1, dt * 2);
      }
      if (dt > 0 || !st.wayAt) st.wayAt = { x: e[12], z: e[14] };
      if (!(st.way >= 0)) st.way = 0;
      if (st.dist < HULL_RANGE) { live.push(st); if (view.wake?.fit && st.dist < MEET_RANGE) this.meet(st, dt); }
    }
    live.sort((a, b) => a.dist - b.dist);
    this.bind(live.length > MAX_HULLS ? live.slice(0, MAX_HULLS) : live);
    if (dt > 0) {
      for (const st of live) {
        if (st.dist < SPRAY_RANGE) this.watch(st, dt); else st.primed = false;
      }
    }
    this.step(dt, camera);
  }

  /**
   * Where her stem goes into the sea just now and where she comes out of it
   * aft, for her wake to spring from. A stem is raked, and so is a counter: as
   * she pitches, or a crest runs up her, both places move by metres. Taken from
   * her lines at rest, there was a stretch of bare sea between her steel and
   * where the white began.
   */
  meet(st, dt) {
    const { plan, view } = st, e = st.m.elements, L = END_LEVELS, n = L.length;
    if (!plan.ends || typeof this.ocean?.heightAt !== 'function') return;
    const up = Math.max(0.3, e[5]);
    // The end of her where the sea stands: `line` is z at each of the levels.
    const where = (line, z) => {
      const sea = (this.ocean.heightAt(e[12] + e[8] * z, e[14] + e[10] * z) - e[13] - e[9] * z) / up;
      const f = Math.min(n - 1.001, Math.max(1, (sea - L[0]) / (L[n - 1] - L[0]) * (n - 1)));
      const j = Math.floor(f);
      return line[j] + (line[j + 1] - line[j]) * (f - j);
    };
    const fore = where(plan.ends.fore, st.fore ?? plan.ends.fore[3]);
    const aft = where(plan.ends.aft, st.aft ?? plan.ends.aft[3]);
    if (!Number.isFinite(fore + aft)) return;
    const k = st.fore == null || !(dt > 0) ? 1 : 1 - Math.exp(-dt / 0.1);
    st.fore = (st.fore ?? fore) + (fore - (st.fore ?? fore)) * k;
    st.aft = (st.aft ?? aft) + (aft - (st.aft ?? aft)) * k;
    view.wake.fit(st.aft, st.fore, plan.wetBeam, st.sideAt, st.screws);
  }

  /** Describe the nearest hulls to the sea, so it keeps out of them. */
  bind(list) {
    this.bound = list;
    const u = this.ocean?.material?.uniforms;
    if (!u || !u.uHullCount) return;
    u.uHullCount.value = list.length;
    const tex = this.ocean.hullPlan;
    let dirty = false;
    for (let i = 0; i < list.length; i++) {
      const st = list[i];
      const plan = st.plan;
      const e = st.m.elements;
      u.uHullInv.value[i].copy(st.m).invert();
      const zc = (plan.z0 + plan.z1) / 2;
      const reach = Math.hypot(plan.span / 2, plan.beam / 2) + holdReach(plan) + 2;
      u.uHullAt.value[i].set(e[12] + e[8] * zc, e[14] + e[10] * zc, reach * reach, st.strength);
      u.uHullDim.value[i].set(plan.z0, plan.span, holdReach(plan), holdSoftness(plan));
      if (u.uHullWay) u.uHullWay.value[i].set(st.aft ?? plan.wz0, st.fore ?? plan.wz1, st.way || 0, plan.wetBeam);
      if (tex && this.slots[i] !== plan) {
        const row = tex.image.data;
        // Two rows a hull: her plan, and her waterline as the sea meets her.
        const o = 2 * i * HULL_STATIONS * 4;
        for (let k = 0; k < HULL_STATIONS * 4; k++) {
          row[o + k] = THREE.DataUtils.toHalfFloat(plan.rows[k]);
          row[o + HULL_STATIONS * 4 + k] = THREE.DataUtils.toHalfFloat(plan.wetRows[k]);
        }
        this.slots[i] = plan;
        dirty = true;
      }
    }
    if (dirty) tex.needsUpdate = true;
  }

  /**
   * Read the sea off both her sides, and throw what climbs her.
   *
   * The force at each station is how near the sea stands to her deck edge,
   * times how hard it is coming at her there: climbing her side, or being
   * driven into by her bow. It eases up quickly and off slowly, which is what
   * a wave does against a ship -- it strikes, and then falls away.
   */
  watch(st, dt) {
    const e = st.m.elements;
    const ocean = this.ocean;
    // Her way through the water, off where she was a frame ago. A jump of
    // more than a ship's speed is not way, it is her being put somewhere.
    if (st.primed) {
      const vx = (e[12] - st.px) / dt;
      const vz = (e[14] - st.pz) / dt;
      if (Math.hypot(vx, vz) > 40) st.primed = false;
      else {
        const k = 1 - Math.exp(-dt / 0.25);
        st.vx += (vx - st.vx) * k;
        st.vz += (vz - st.vz) * k;
      }
    }
    // Coming back into sight of the eye, or put somewhere new: nothing she was
    // doing when last watched carries over.
    const fresh = !st.primed;
    if (fresh) {
      st.vx = 0;
      st.vz = 0;
      st.force.fill(0);
      st.owed.fill(0);
    }
    st.px = e[12];
    st.pz = e[14];
    st.primed = true;

    const kRise = 1 - Math.exp(-dt / 0.12);
    for (let j = 0; j < WATCH; j++) {
      const z = st.zs[j];
      const deck = st.deck[j];
      const side = st.side[j];
      const fb = deck - FLOAT_Y;
      for (let s = 0; s < 2; s++) {
        const i = j * 2 + s;
        const sign = s ? 1 : -1;
        // A metre off her side at the height of her deck edge.
        const lx = sign * (side + 1);
        const wx = e[12] + e[0] * lx + e[4] * deck + e[8] * z;
        const wy = e[13] + e[1] * lx + e[5] * deck + e[9] * z;
        const wz = e[14] + e[2] * lx + e[6] * deck + e[10] * z;
        const h = ocean.heightAt(wx, wz);
        // How far over her deck edge the sea stands there, in her own frame.
        const over = e[5] * (h - wy);
        if (fresh) st.rise[i] = 0;
        else st.rise[i] += ((over - st.over[i]) / dt - st.rise[i]) * kRise;
        st.over[i] = over;
        // What the sea is there as it is drawn: held under her deck edge.
        st.sea[i] = Math.min(h, wy - HOLD_MARGIN);
        // Out at the very point of her stem or her counter there is no side
        // for a sea to strike.
        if (side < 0.4) { st.force[i] *= Math.exp(-dt / 0.3); st.push[i] = 0; continue; }
        // Her side driven into the water: her way, along the way her side faces.
        const nx = e[0] * sign - e[8] * st.slope[j];
        const nz = e[2] * sign - e[10] * st.slope[j];
        const nl = Math.hypot(nx, nz) || 1;
        const ram = Math.max(0, (st.vx * nx + st.vz * nz) / nl);
        const push = Math.max(0, st.rise[i]) + 0.55 * ram;
        st.push[i] = push;
        // Close to the top and coming at her hard: that is the blow, and what
        // throws a sea up a ship's side is how fast it arrives, not how high
        // it ends up -- a metre a second or so at the most here, her own
        // motion and the wave's together. It is struck while it arrives at
        // her deck edge; once the sea is well over it, that length of her is
        // in the sea and is not being struck any more.
        // Only while it is coming up her side: once it is over her deck edge
        // it is green water on her deck, which runs and does not burst, so
        // nothing is thrown off it.
        const near = smooth(-1.0 - 0.15 * fb, 0.1, over) * (1 - smooth(0.0, 0.5, over));
        let want = near * smooth(0.05, 1.2, push);
        // Her bow put into the face of a sea throws it up her flare even
        // when the crest is well under her deck edge.
        want = Math.max(want, smooth(-0.55 * fb, -0.1 * fb, over) * smooth(1.5, 4.5, push) * 0.7);
        // Only her bow driven forward into a sea throws water: a wave that
        // merely strikes her side or comes up under her quarter throws none.
        want *= smooth(0.6, 0.78, (z - st.plan.z0) / st.plan.span) * smooth(0.3, 1.5, ram);
        want = Math.min(1, want) * st.strength;
        const tau = want > st.force[i] ? 0.08 : 0.45;
        st.force[i] += (want - st.force[i]) * (1 - Math.exp(-dt / tau));
      }
    }

    this.watchBow(st, dt, fresh);

    // And what all that throws. Laid along her side between each pair of
    // stations, in proportion to how hard each was struck, so a wave that hit
    // a stretch of her throws spray along that stretch and nowhere else.
    //
    // No more of it at once than a sea front can strike along her, which is
    // a few tens of metres however much of her is under it: a quarterdeck
    // pooped from end to end is a ship in green water, not a ship inside a
    // cloud.
    let struck = 0;
    for (let j = 0; j + 1 < WATCH; j++) {
      const len = st.zs[j + 1] - st.zs[j];
      for (let s = 0; s < 2; s++) struck += (st.force[j * 2 + s] + st.force[(j + 1) * 2 + s]) * 0.5 * len;
    }
    const most = 18 + 0.12 * st.plan.span;
    const lod = Math.min(1, Math.max(0.35, 1.3 - st.dist / 1800)) * Math.min(1, most / Math.max(1e-6, struck));
    for (let j = 0; j + 1 < WATCH; j++) {
      const len = st.zs[j + 1] - st.zs[j];
      for (let s = 0; s < 2; s++) {
        const a = st.force[j * 2 + s];
        const b = st.force[(j + 1) * 2 + s];
        const mean = (a + b) / 2;
        const i = j * 2 + s;
        if (mean < 0.015) { st.owed[i] = 0; continue; }
        st.owed[i] += mean * BURST_RATE * len * dt * this.intensity * lod;
        while (st.owed[i] >= 1) {
          st.owed[i] -= 1;
          this.burst(st, j, s ? 1 : -1, a, b);
        }
      }
    }
  }

  /**
   * Her bow coming back down into the sea.
   *
   * A ship pitching in a seaway lifts her forefoot clear on the back of one
   * sea and drops it into the face of the next, and what that does is not a
   * wave climbing her side: it is the whole flare of her bow arriving in the
   * water at once, which throws it out to both sides of her in two great
   * wings and up over her forecastle. So the sea is read under her forefoot,
   * on her centreline, and when it has been well clear and goes back in hard
   * -- by her own pitch or the sea's rise, it is the same blow -- she slams.
   */
  watchBow(st, dt, fresh) {
    const e = st.m.elements;
    const plan = st.plan;
    let sub = 0;
    for (const t of BOW_AT) {
      const z = plan.z0 + plan.span * t;
      const wy = e[13] + e[5] * FLOAT_Y + e[9] * z;
      const wx = e[12] + e[4] * FLOAT_Y + e[8] * z;
      const wz = e[14] + e[6] * FLOAT_Y + e[10] * z;
      sub += this.ocean.heightAt(wx, wz) - wy;
    }
    sub /= BOW_AT.length;
    if (fresh) {
      st.bowSub = sub;
      st.bowRate = 0;
      st.bowDry = 0;
      st.bowCool = 1;
      return;
    }
    st.bowRate += ((sub - st.bowSub) / dt - st.bowRate) * (1 - Math.exp(-dt / 0.08));
    st.bowSub = sub;
    st.bowDry = Math.max(st.bowDry * Math.exp(-dt / 1.6), -sub);
    st.bowCool -= dt;
    if (st.bowCool > 0 || sub < -0.35 || st.bowRate < 0.6 || st.bowDry < 0.25) return;
    const speed = Math.hypot(st.vx, st.vz);
    const f = Math.min(1, smooth(0.6, 2.6, st.bowRate) * (0.5 + 0.5 * smooth(0.25, 1.6, st.bowDry))
      * (0.6 + 0.4 * smooth(2, 12, speed)) * 1.3) * st.strength
      // A ship lying still in an ordinary sea only nods in it, and throws
      // nothing. It takes way on her, or a gale to drop her into it: read off a
      // few slow frames, any sea at all looked like one.
      * Math.max(smooth(1, 5, speed), (this.ocean.material?.uniforms?.uBreak?.value ?? 1) > 0 ? smooth(3, 6, st.bowRate) : 0);
    st.bowDry = 0;
    st.bowCool = 1.0;
    if (f > 0.08) this.slam(st, f);
  }

  /** The water her bow throws when it comes down: see watchBow. */
  slam(st, f) {
    const e = st.m.elements;
    const plan = st.plan;
    const at = (lx, ly, lz) => ({
      x: e[12] + e[0] * lx + e[4] * ly + e[8] * lz,
      y: e[13] + e[1] * lx + e[5] * ly + e[9] * lz,
      z: e[14] + e[2] * lx + e[6] * ly + e[10] * lz,
    });
    const way = (vx, vy, vz, share = 0.6) => ({
      x: e[0] * vx + e[4] * vy + e[8] * vz + st.vx * share,
      y: e[1] * vx + e[5] * vy + e[9] * vz,
      z: e[2] * vx + e[6] * vy + e[10] * vz + st.vz * share,
    });
    const scale = Math.min(1.6, Math.max(0.8, Math.sqrt(plan.freeboard / 4)));
    const fb = plan.freeboard;
    const n = Math.max(0.35, this.intensity);
    const row = {};
    // Where her flare meets the sea: the forward part of her, not the very
    // point of her stem, which is a knife and throws little.
    const z0 = plan.z0 + plan.span * 0.8;
    const z1 = plan.z0 + plan.span * 0.95;
    const c = at(0, FLOAT_Y, plan.z0 + plan.span * 0.88);
    const sea = this.ocean.heightAt(c.x, c.z);
    for (const sign of [-1, 1]) {
      // The wings: big gouts of water flung out and up off both bows,
      // spreading as they go and falling back as a fan.
      const wings = Math.round((10 + 18 * f) * n);
      for (let k = 0; k < wings; k++) {
        const z = z0 + (z1 - z0) * Math.pow(Math.random(), 0.7);
        planAt(plan, z, row);
        const side = Math.max(0.6, row.side);
        const p = at(sign * (side + 0.2 + Math.random() * 0.8),
          FLOAT_Y - 0.2 + Math.random() * fb * 0.55, z);
        const out = (3 + 7 * f) * (0.5 + Math.random());
        const up = (4 + 11 * f) * (0.55 + 0.6 * Math.random());
        const v = way(sign * out, up, (Math.random() - 0.2) * (2 + 3 * f));
        this.add({
          kind: SHEET, x: p.x, y: p.y, z: p.z, vx: v.x, vy: v.y, vz: v.z,
          r0: (0.7 + 0.9 * f) * scale,
          r1: (2.2 + 3.8 * f) * (0.7 + 0.6 * Math.random()) * scale, rg: 1.4,
          life: 1.7 + 1.2 * f + 0.6 * Math.random(),
          drag: 0.45, grav: 1, windK: 0.35, stretch: 0.05,
          op: 0.45 + 0.35 * f, base: sea, force: f,
        });
      }
      // The skirt: the sea shoved out flat from under her, a low white wall
      // running out from her bow along the water.
      const skirt = Math.round((6 + 10 * f) * n);
      for (let k = 0; k < skirt; k++) {
        const z = z0 + (z1 - z0) * Math.random();
        planAt(plan, z, row);
        const side = Math.max(0.6, row.side);
        const p = at(sign * (side + 0.4 + Math.random()), FLOAT_Y - 0.4, z);
        const v = way(sign * (6 + 8 * f) * (0.6 + 0.6 * Math.random()), (1.5 + 3 * f) * (0.6 + 0.8 * Math.random()),
          (Math.random() - 0.5) * 3);
        this.add({
          kind: SHEET, x: p.x, y: p.y, z: p.z, vx: v.x, vy: v.y, vz: v.z,
          r0: (0.8 + 0.8 * f) * scale,
          r1: (2.0 + 3.0 * f) * (0.7 + 0.6 * Math.random()) * scale, rg: 1.6,
          life: 1.2 + 0.8 * f + 0.4 * Math.random(),
          drag: 1.2, grav: 0.8, windK: 0.2, stretch: 0.04,
          op: 0.5 + 0.3 * f, base: sea, force: f,
        });
      }
      // And the drops it comes apart into, thrown harder than the gouts.
      const drops = Math.round((18 + 34 * f) * n);
      for (let k = 0; k < drops; k++) {
        const z = z0 + (z1 - z0) * Math.random();
        planAt(plan, z, row);
        const side = Math.max(0.6, row.side);
        const p = at(sign * (side + 0.2 + Math.random() * 0.8),
          FLOAT_Y + Math.random() * fb * 0.6, z);
        const v = way(sign * (4 + 9 * f) * (0.4 + Math.random()), (5 + 13 * f) * (0.5 + 0.7 * Math.random()),
          (Math.random() - 0.3) * (3 + 4 * f));
        const rad = (0.04 + 0.08 * Math.random()) * scale;
        this.add({
          kind: DROP, x: p.x, y: p.y, z: p.z, vx: v.x, vy: v.y, vz: v.z,
          r0: rad, r1: rad, rg: 1,
          life: 2.0 + 1.4 * Math.random(),
          drag: 0.1, grav: 1, windK: 0.25, stretch: 0.1,
          op: 0.55, base: sea, force: f,
        });
      }
    }
    // Up over her stem: what the flare could not throw aside goes up the
    // middle and comes down on her forecastle.
    if (f > 0.35) {
      const plume = Math.round((4 + 8 * f) * n);
      for (let k = 0; k < plume; k++) {
        const z = plan.z0 + plan.span * (0.9 + 0.08 * Math.random());
        const p = at((Math.random() - 0.5) * 2, FLOAT_Y + fb * (0.5 + 0.5 * Math.random()), z);
        const v = way((Math.random() - 0.5) * 3, (6 + 10 * f) * (0.6 + 0.5 * Math.random()),
          -(1 + 2 * Math.random()), 0.3);
        this.add({
          kind: SHEET, x: p.x, y: p.y, z: p.z, vx: v.x, vy: v.y, vz: v.z,
          r0: (0.8 + 0.8 * f) * scale,
          r1: (2.5 + 3 * f) * (0.7 + 0.6 * Math.random()) * scale, rg: 1.3,
          life: 1.6 + f + 0.5 * Math.random(),
          drag: 0.5, grav: 1, windK: 0.5, stretch: 0.05,
          op: 0.4 + 0.3 * f, base: sea, force: f,
        });
      }
    }
  }

  /**
   * One burst off her side, somewhere between stations j and j + 1: a sheet,
   * the drops it comes apart into and sometimes a puff of mist.
   */
  burst(st, j, sign, fa, fb) {
    // Where along the stretch: more of it toward whichever end was struck
    // harder, so the curtain thickens and thins smoothly along her.
    const r = Math.random();
    const t = Math.abs(fb - fa) < 1e-4 ? r
      : (Math.sqrt(fa * fa + (fb * fb - fa * fa) * r) - fa) / (fb - fa);
    const f = fa + (fb - fa) * t;
    const z = st.zs[j] + (st.zs[j + 1] - st.zs[j]) * t;
    const deck = st.deck[j] + (st.deck[j + 1] - st.deck[j]) * t;
    const side = st.side[j] + (st.side[j + 1] - st.side[j]) * t;
    const i0 = j * 2 + (sign > 0 ? 1 : 0);
    const sea = st.sea[i0] + (st.sea[i0 + 2] - st.sea[i0]) * t;
    const push = st.push[i0] + (st.push[i0 + 2] - st.push[i0]) * t;
    const e = st.m.elements;
    // Out of her frame into the world: a point, and a direction.
    const at = (lx, ly, lz) => ({
      x: e[12] + e[0] * lx + e[4] * ly + e[8] * lz,
      y: e[13] + e[1] * lx + e[5] * ly + e[9] * lz,
      z: e[14] + e[2] * lx + e[6] * ly + e[10] * lz,
    });
    // Thrown with a share of her way: the sea it came out of was standing
    // still, but it came off her plating.
    const way = (vx, vy, vz) => ({
      x: e[0] * vx + e[4] * vy + e[8] * vz + st.vx * 0.45,
      y: e[1] * vx + e[5] * vy + e[9] * vz,
      z: e[2] * vx + e[6] * vy + e[10] * vz + st.vz * 0.45,
    });
    // A big ship's spray is bigger: the same sea against more of her.
    const scale = Math.min(1.5, Math.max(0.8, Math.sqrt(st.plan.freeboard / 4)));
    const shove = Math.min(3, push * 0.3);

    // The sheets: off her plating just under the deck edge, where the water
    // that climbed her side leaves it, going up and out away from her. Three
    // to a burst, smaller and fainter than one would be, a little apart along
    // her: soft cards overlapping are what make it one body of water.
    // Thrown out as much as up, so the curtain leans away from her in a fan
    // rather than standing up her side in posts.
    for (let k = 0; k < 3; k++) {
      const p = at(sign * (side + 0.15 + Math.random() * 0.4),
        deck - 0.2 - Math.random() * (0.5 + 0.6 * f), z + (Math.random() - 0.5) * 1.6);
      const up = (3.4 + 8.0 * f + shove) * (0.7 + 0.55 * Math.random());
      const v = way(sign * (1.0 + 3.2 * f) * (0.5 + Math.random()), up,
        (Math.random() - 0.5) * (1.2 + 2.2 * f));
      this.add({
        kind: SHEET, x: p.x, y: p.y, z: p.z, vx: v.x, vy: v.y, vz: v.z,
        r0: (0.35 + 0.4 * f) * scale,
        r1: (1.0 + 1.7 * f) * (0.75 + 0.5 * Math.random()) * scale, rg: 1.8,
        life: 1.0 + 0.9 * f + 0.4 * Math.random(),
        drag: 0.55, grav: 1, windK: 0.35, stretch: 0.06,
        op: 0.38 + 0.32 * f, base: sea, force: f,
      });
    }
    // The drops: thrown harder and wider, and falling back through the rest.
    // A hard hit throws far more fine spray than a glancing one.
    const drops = 4 + (Math.random() < 0.3 + 0.5 * f ? 2 : 0) + (f > 0.6 ? 2 : 0) + (f > 0.45 ? 3 : 0);
    for (let k = 0; k < drops; k++) {
      const p = at(sign * (side + 0.1 + Math.random() * 0.6),
        deck - 0.1 - Math.random() * 0.7, z + (Math.random() - 0.5) * 1.5);
      const up = (3.4 + 8.8 * f + shove) * (0.6 + 0.75 * Math.random());
      const v = way(sign * (0.9 + 3.2 * f) * (0.4 + Math.random()), up,
        (Math.random() - 0.5) * (1.4 + 2.6 * f));
      const rad = (0.03 + 0.05 * Math.random()) * scale;
      this.add({
        kind: DROP, x: p.x, y: p.y, z: p.z, vx: v.x, vy: v.y, vz: v.z,
        r0: rad, r1: rad, rg: 1,
        life: 1.6 + 1.2 * Math.random(),
        drag: 0.12, grav: 1, windK: 0.2, stretch: 0.10,
        op: 0.5, base: sea, force: f,
      });
    }
    // The mist off the top of a hard one, which the wind takes. Not drawn:
    // a card of soft mist reads as a grey ball hanging beside her, which is
    // not what spray does -- the sheets and the drops are the spray.
    if (MIST_CARDS && f > 0.25 && Math.random() < 0.12 + 0.3 * f) {
      const p = at(sign * (side + 0.5 + Math.random() * 1.0),
        deck + 0.5 + f * (1.5 + 2 * Math.random()), z);
      const v = way(sign * (0.4 + 0.8 * f), 0.8 + 2.2 * f, (Math.random() - 0.5) * 1.2);
      this.add({
        kind: MIST, x: p.x, y: p.y, z: p.z, vx: v.x, vy: v.y, vz: v.z,
        r0: (0.9 + 1.2 * f) * scale,
        r1: (3.0 + 4.0 * f) * (0.8 + 0.4 * Math.random()) * scale, rg: 0.9,
        life: 2.4 + 1.6 * Math.random(),
        drag: 1.8, grav: 0.12, windK: 1, stretch: 0,
        op: 0.12 + 0.14 * f, base: sea, force: f,
      });
    }
  }

  /** One card into the pool, recycling the most nearly gone if it is full. */
  add(p) {
    if (this.parts.length >= this.max) {
      let worst = 0;
      let k = -1;
      for (let i = 0; i < this.parts.length; i++) {
        const q = this.parts[i];
        const g = q.age / q.life;
        if (g > worst) { worst = g; k = i; }
      }
      if (k < 0) return null;
      this.parts[k] = this.parts[this.parts.length - 1];
      this.parts.pop();
    }
    p.age = 0;
    p.r = p.r0;
    p.seed = Math.random();
    this.parts.push(p);
    return p;
  }

  /** Fly everything already thrown, and hand it to the GPU back to front. */
  step(dt, camera) {
    const u = this.mat.uniforms;
    const fog = this.scene.fog;
    if (fog && fog.isFogExp2) {
      // Fog colours live in linear space; these shaders write display colours.
      this.fogColor.copy(fog.color).convertLinearToSRGB();
      u.uFogDensity.value = fog.density;
    } else {
      u.uFogDensity.value = 0;
    }

    const parts = this.parts;
    const wx = this.wind.x;
    const wz = this.wind.z;
    for (let i = parts.length - 1; i >= 0; i--) {
      const p = parts[i];
      p.age += dt;
      if (p.age >= p.life || (p.kind !== MIST && p.vy < 0 && p.y < p.base - 0.6)) {
        parts[i] = parts[parts.length - 1];
        parts.pop();
        continue;
      }
      // The air takes it toward the wind's own speed, slowly for a drop and
      // at once for mist; and it falls.
      const damp = Math.exp(-p.drag * dt);
      const ax = wx * p.windK;
      const az = wz * p.windK;
      p.vx = ax + (p.vx - ax) * damp;
      p.vy = p.vy * damp - 9.81 * p.grav * dt;
      p.vz = az + (p.vz - az) * damp;
      p.x += p.vx * dt;
      p.y += p.vy * dt;
      p.z += p.vz * dt;
      p.r = p.r0 + (p.r1 - p.r0) * (1 - Math.exp(-p.age * p.rg));
    }

    const count = parts.length;
    this.geo.instanceCount = count;
    this.mesh.visible = count > 0;
    if (!count) return;

    // Back to front: the white of a sheet in front is laid over the one
    // behind it rather than the other way about.
    const order = this._order;
    order.length = count;
    for (let i = 0; i < count; i++) order[i] = i;
    if (camera) {
      const eye = camera.getWorldPosition(_eye);
      for (const p of parts) {
        const dx = p.x - eye.x, dy = p.y - eye.y, dz = p.z - eye.z;
        p.depth = dx * dx + dy * dy + dz * dz;
      }
      order.sort((a, b) => parts[b].depth - parts[a].depth);
    }

    const C = this.aCenter.array, V = this.aVel.array, A = this.aA.array, B = this.aB.array;
    for (let j = 0; j < count; j++) {
      const p = parts[order[j]];
      const o = j * 4;
      C[o] = p.x; C[o + 1] = p.y; C[o + 2] = p.z; C[o + 3] = p.r;
      V[o] = p.vx; V[o + 1] = p.vy; V[o + 2] = p.vz; V[o + 3] = p.stretch;
      A[o] = p.age; A[o + 1] = p.life; A[o + 2] = p.seed; A[o + 3] = p.kind;
      B[o] = p.op; B[o + 1] = p.base; B[o + 2] = p.force; B[o + 3] = 0;
    }
    for (const a of [this.aCenter, this.aVel, this.aA, this.aB]) {
      a.clearUpdateRanges();
      a.addUpdateRange(0, count * 4);
      a.needsUpdate = true;
    }
  }

  dispose() {
    this.mesh.removeFromParent();
    this.geo.dispose();
    this.mat.dispose();
    this.noise.dispose();
  }
}
