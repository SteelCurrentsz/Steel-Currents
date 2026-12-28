// The sea.
//
// Three things make water look like water, and this file is built round them.
//
// The shape is Gerstner, not a sum of sines: every particle of the surface
// travels in a circle rather than bobbing straight up and down, which is what
// draws the crests up sharp and leaves the troughs long and flat. The waves
// obey the deep-water dispersion relation — a long wave runs faster than a
// short one — so the pattern never settles into a repeating corrugation.
//
// The mesh is a fan laid out from under the camera over what the camera can
// see of the sea and no more, its rings closing up toward the eye: a couple of
// metres between them at the bow, kilometres at the horizon. A uniform grid
// over twenty kilometres cannot carry a wave shorter than a hundred metres
// however many triangles are spent on it, and spends nearly all of them on
// water too far away to see.
//
// Everything shorter than the swell -- the wind waves, the chop, the ripples,
// and the foam where they break -- is a whole spectrum of waves summed on the
// graphics card every frame (see seafft.js), and read here out of a few small
// pictures. Their mip levels carry how rough the water inside one pixel is, so
// the far sea is an even sheet with the light spread over it as roughness
// spreads it, and there is nothing in it to line up into stripes or to
// shimmer.

import { SHORE_LOW, SHORE_SPAN } from './land.js';
import * as THREE from '../../../vendor/three.module.js';
import { MIRROR_GLSL } from './mirror.js';
import { CLOUD_GLSL } from './cloudsky.js';
import { SEA_VEIL, SEA_UNIFORMS } from './underwater.js';
import { NUKE, MAX_BURSTS } from '../../../shared/nuke.js';
import {
  WAVES, AMP_SCALE, LEAN, PEAK, waveTerms, waveScales, waveDraw, seaSample, seaAttitude,
} from '../../../shared/sea.js';
import { SeaFFT, seaNoise, bakeSeaNoise, windOf, SEA_WIND, CALM } from './seafft.js';

// The wave train, shared by the shader and by heightAt() below. Wavelength in
// metres, amplitude as a fraction of the sea state's, steepness, and heading.
// They have to agree exactly or hulls will ride water the screen is not
// drawing, so both ends read these same numbers.
// Halved in length from what they were, because the train was a swell train:
// waves the better part of a kilometre long, which is an ocean crossing's worth
// of fetch and not a sea anybody fights in. Shorter waves put the same motion
// into a hull at a fraction of the height, which is the point -- the height is
// what was taking a carrier's screws out of the water.
/**
 * The scale that turns a weather preset into metres of wave.
 *
 * At the old value the four components summed to nearly eight metres of
 * amplitude -- a fifteen metre sea, which is a storm nobody launches aircraft
 * in, and which left a carrier's propellers in the air at the bottom of every
 * trough. This is a rough day rather than a gale.
 */
export { AMP_SCALE };

// Eight of them, all running roughly downwind. It used to be four, coming from
// four quarters of the compass and each half the length of the last -- and
// four waves crossing at wide angles on lengths in simple ratios is not a sea,
// it is an egg-crate: the same lattice of crests and hollows printed over and
// over to the horizon, plain as a tiled floor from any height. A wind sea is
// one train spread over a fan of bearings either side of the wind, on lengths
// that share no common measure, so the crests never line up the same way
// twice. The total energy -- the sum of the squared amplitudes -- is what it
// was, so the sea is no rougher and the hulls ride it no harder.
export { WAVES };
const G = 9.81;

// Exported so anything that has to sit on this water -- the wakes above all --
// can be displaced by the very same function, evaluated in its own vertex
// stage. Two shaders reading one piece of code is the only way two surfaces
// ever actually agree; matching one against the other by hand does not survive
// the first change to either.
export const WAVE_GLSL = /* glsl */`
// Deep-water gravity waves. Returns the displaced point; the surface normal and
// the fold of the surface (which is where foam is made) come back in the outs.
uniform float uTime;
uniform float uAmp;
uniform float uSteep;
uniform float uSwellRms;        // how high it runs, root mean square

const int NWAVE = ${WAVES.length};
const float LEAN = ${LEAN.toFixed(4)};    // how far a crest leans the way it runs (shared/sea.js)
uniform vec4 uWave[NWAVE];      // xy = direction, z = wavenumber, w = amplitude
uniform vec3 uWaveB[NWAVE];     // x = angular speed, y = how hard it is drawn up sharp, z = starting phase

// gap is how far apart the points it is being asked for are: a wave the mesh
// has not got three points to is left out of it, or what is drawn is not the
// wave but the beat of it against the mesh -- broad curved stripes, all over
// the far sea.
vec3 gerstner(vec2 p, float gap, out vec3 nrm, out float fold) {
  vec3 disp = vec3(0.0);
  // Partial derivatives of the displaced position, accumulated as we go.
  vec3 ddx = vec3(1.0, 0.0, 0.0);
  vec3 ddz = vec3(0.0, 0.0, 1.0);
  for (int i = 0; i < NWAVE; i++) {
    vec2 d = uWave[i].xy;
    float k = uWave[i].z;
    float a = uWave[i].w * uAmp;
    float w = uWaveB[i].x;
    // Its sideways throw, which is the same however high it stands.
    float t = uWaveB[i].y * (0.7 + 0.3 * uSteep) / k;
    float keep = 1.0 - smoothstep(0.17, 0.36, gap * k * 0.15915494);
    if (keep <= 0.0) continue;
    t *= keep * a / max(a, 1e-4 / k);
    a *= keep;
    float ph = k * dot(d, p) - w * uTime + uWaveB[i].z;
    float c = cos(ph);
    float s = sin(ph);
    float th = t * (c + LEAN * s);
    disp += vec3(d.x * th, a * s, d.y * th);
    float wa = k * a;
    float sq = t * k * (s - LEAN * c);
    ddx += vec3(-sq * d.x * d.x, wa * d.x * c, -sq * d.x * d.y);
    ddz += vec3(-sq * d.x * d.y, wa * d.y * c, -sq * d.y * d.y);
  }
  // The crests stood up and the troughs filled, as shared/sea.js has it.
  if (uSwellRms > 1e-6) {
    float up = 1.0 + ${(2 * PEAK).toFixed(4)} * disp.y / uSwellRms;
    disp.y += ${PEAK.toFixed(4)} * (disp.y * disp.y / uSwellRms - uSwellRms);
    ddx.y *= up;
    ddz.y *= up;
  }
  nrm = normalize(cross(ddz, ddx));
  // The determinant of the horizontal part: it goes to nothing where the crest
  // is about to fold over on itself, and that is where the water breaks.
  fold = ddx.x * ddz.z - ddx.z * ddz.x;
  return disp;
}
`;

/**
 * The wake map, and how the sea reads it.
 *
 * Two square patches of water carried under the camera -- a kilometre across
 * at a metre a texel, and twelve kilometres at twelve -- with what every ship
 * afloat has done to the surface written into them. See wakefield.js. Both
 * stages of this shader read it through here, so the water is displaced by
 * exactly what it is shaded by.
 *
 * Everything in the map is positive so that two wakes crossing can be added:
 * R is how far the surface is lifted, G how far it is pulled down, B how much
 * of it is white with foam, and A how aerated it is -- the water her screws
 * have been through, which is paler and glassier than the sea round it.
 */
/**
 * The sea an atomic burst throws up, as water.
 *
 * burstSwell in shared/nuke.js, line for line: the two have to agree, because
 * one is what is drawn and the other is what a hull is floated on. Up to
 * MAX_BURSTS at once; `uBurst[i]` is where (xy), when on the sea's own clock
 * (z), and whether it went off on the sea at all (w).
 */
/** A number as GLSL wants it written. */
const F = (v) => Number(v).toFixed(4);

export const BURST_GLSL = /* glsl */`
uniform vec4 uBurst[${MAX_BURSTS}];
uniform float uBurstN;

float nkWaveR(float age, float k) { return ${F(NUKE.waveReach)} * k * (1.0 - exp(-age / ${F(NUKE.waveTau)})); }
float nkShockR(float age, float k) { return ${F(NUKE.reach)} * k * (1.0 - exp(-age / ${F(NUKE.tau)})); }
// How much more water a burst of scale k throws up than the B-29's bomb:
// waveHeight in shared/nuke.js, the square up to it and less past it.
float nkGrow(float k) { return k <= 1.0 ? k * k : pow(k, 1.5); }

// x: height, y: d(height)/d(range), z: the wave's own amplitude there.
vec3 nkSwell(float age, float r, float kk) {
  if (age <= 0.0) return vec3(0.0);
  float R = nkWaveR(age, kk);
  float lam = 160.0 + 0.06 * R;
  float s = r - R;
  if (s > lam * 1.2 || s < -lam * 4.2) return vec3(0.0);
  float grow = min(1.0, age / 5.0);
  float fade = clamp((${F(NUKE.life)} - age) / 60.0, 0.0, 1.0);
  float H = ${F(NUKE.waveHigh)} * nkGrow(kk) * exp(-max(0.0, R) / (${F(NUKE.waveFall)} * kk)) + 1.5;
  float A = 0.5 * H * grow * grow * (3.0 - 2.0 * grow) * fade;
  float k = 6.2831853 / lam;
  float sig = s > 0.0 ? 0.3 * lam : 1.25 * lam;
  float env = exp(-(s * s) / (sig * sig));
  float c = cos(k * s);
  float y = A * (c + 0.3 * cos(2.0 * k * s)) * env;
  float dr = A * env * (-k * sin(k * s) - 0.6 * k * sin(2.0 * k * s)) + y * (-2.0 * s / (sig * sig));
  return vec3(y, dr, A);
}

// x: height, yz: slope along x and z.
vec3 burstLift(vec2 p) {
  vec3 o = vec3(0.0);
  for (int i = 0; i < ${MAX_BURSTS}; i++) {
    if (float(i) >= uBurstN) break;
    vec4 b = uBurst[i];
    if (b.w <= 0.0) continue;
    vec2 d = p - b.xy;
    float r = length(d);
    vec3 w = nkSwell(uTime - b.z, r, b.w);
    o.x += w.x;
    if (r > 1e-3) o.yz += w.y * d / r;
  }
  return o;
}
`;

export const WAKE_GLSL = /* glsl */`
uniform sampler2D uWakeNear;
uniform sampler2D uWakeFar;
uniform sampler2D uWakeFine;  // the ship being watched, and the water round her
uniform vec4 uWakeNearAt;    // xy centre, z half-extent
uniform vec4 uWakeFarAt;
uniform vec4 uWakeFineAt;    // the same, w metres to a texel; nothing in it while z is nought
uniform float uWakeScale;    // metres of lift one channel stands for
uniform float uWakeStep;     // one near texel, in metres

// How much of the fine patch there is here: all of it inside, none by its edge.
float fineK(vec2 p) {
  if (uWakeFineAt.z <= 0.0) return 0.0;
  vec2 d = abs(p - uWakeFineAt.xy) / uWakeFineAt.z;
  return 1.0 - smoothstep(0.82, 0.97, max(d.x, d.y));
}
// And what it says, to a pixel \`px\` metres across.
vec4 wakeFine(vec2 p, float px) {
  vec2 u = vec2(p.x - uWakeFineAt.x, uWakeFineAt.y - p.y) / uWakeFineAt.z * 0.5 + 0.5;
  return textureLod(uWakeFine, u, log2(max(px / uWakeFineAt.w, 1.0)));
}
vec4 wakeAt(vec2 p, float px) {
  float fk = fineK(p);
  if (fk >= 1.0) return wakeFine(p, px);
  // The map is drawn by a camera looking straight down, and a camera looking
  // down has its own up: the patch's V axis runs the opposite way to world Z.
  // Sampled without that flip the whole wake comes back mirrored about the
  // ship -- laid out ahead of her instead of astern, offset to one side, with
  // a hole in the water where the bow wave should be.
  vec2 un = vec2(p.x - uWakeNearAt.x, uWakeNearAt.y - p.y) / uWakeNearAt.z * 0.5 + 0.5;
  vec2 uf = vec2(p.x - uWakeFarAt.x, uWakeFarAt.y - p.y) / uWakeFarAt.z * 0.5 + 0.5;
  // Faded out before either patch runs off its own edge, or the edge texel is
  // smeared out across the sea by the clamp and a wake ends in a straight line
  // ruled a kilometre from the ship.
  float en = max(abs(un.x - 0.5), abs(un.y - 0.5)) * 2.0;
  float ef = max(abs(uf.x - 0.5), abs(uf.y - 0.5)) * 2.0;
  vec4 near = texture2D(uWakeNear, un) * (1.0 - smoothstep(0.86, 0.99, en));
  vec4 far = texture2D(uWakeFar, uf) * (1.0 - smoothstep(0.90, 0.99, ef));
  // The near patch wins where it has anything to say, because it has twelve
  // times the detail; the far one carries the rest of the horizon.
  vec4 w = mix(far, near, 1.0 - smoothstep(0.80, 0.96, en));
  return fk > 0.0 ? mix(w, wakeFine(p, px), fk) : w;
}

/**
 * How far the wake has moved the surface at a point, in metres.
 *
 * The near patch only. It is the one with the detail in it -- the far patch is
 * sixteen metres to a texel, where a bow wave is a single sample -- and this
 * is called four times a pixel to get the slope, so halving what each call
 * costs is worth more here than anywhere else in the shader. Past the near
 * patch the wake is carried by its foam, which is all there is to see of one
 * at a kilometre anyway.
 */
vec4 wakeNear(vec2 p, float px) {
  float fk = fineK(p);
  if (fk >= 1.0) return wakeFine(p, px);
  vec2 un = vec2(p.x - uWakeNearAt.x, uWakeNearAt.y - p.y) / uWakeNearAt.z * 0.5 + 0.5;
  float en = max(abs(un.x - 0.5), abs(un.y - 0.5)) * 2.0;
  vec4 w = texture2D(uWakeNear, un) * (1.0 - smoothstep(0.86, 0.99, en));
  return fk > 0.0 ? mix(w, wakeFine(p, px), fk) : w;
}
float wakeLift(vec2 p, float px) {
  vec4 w = wakeNear(p, px);
  return (w.r - w.g) * uWakeScale;
}

/**
 * And the oil, which is read exactly the same way.
 *
 * One patch rather than two: a slick is a few hundred metres of water round a
 * wreck and there is no horizon-scale version of it. R is how much of the
 * surface is covered, G how thick the film is, B whether it is alight. See
 * oil.js. The w of uOilAt is nought when there is no oil anywhere, which is
 * most of every battle, and the whole term is skipped on it.
 */
uniform sampler2D uOilMap;
uniform vec4 uOilAt;         // xy centre, z half-extent, w on/off

vec3 oilAt(vec2 p) {
  if (uOilAt.w < 0.5) return vec3(0.0);
  vec2 uv = vec2(p.x - uOilAt.x, uOilAt.y - p.y) / uOilAt.z * 0.5 + 0.5;
  float e = max(abs(uv.x - 0.5), abs(uv.y - 0.5)) * 2.0;
  return texture2D(uOilMap, uv).rgb * (1.0 - smoothstep(0.88, 0.99, e));
}
`;

/**
 * The hulls near the eye, as the sea has to know them.
 *
 * The surface used to be one sheet running straight through every ship on
 * it. A crest that stood a hand's breadth higher than her deck edge stood
 * there across the whole of her deck, because there was nothing to say the
 * deck was not sea -- and since a long crest is nearly flat over the width of
 * a ship, slightly over the deck edge meant the entire quarterdeck under water.
 *
 * So each of the hulls close by is described to both stages: where she is,
 * and what she is at each station along her -- how wide at the waterline, how
 * high her deck edge stands, how far out her side is under it. The sea is not
 * drawn inside her at all. Against her it is held down to just under her deck
 * edge: a wave that would have gone over her meets her side and stops there,
 * and what it would have put on her deck is thrown up the side as spray
 * instead (see breakers.js). Where it is being held off her in a gale, it is white.
 */
export const MAX_HULLS = 8;
/** Stations along each hull in the plan, stem to stern. */
export const HULL_STATIONS = 64;
/**
 * How far under her deck edge the sea is stopped, in metres. Under it rather
 * than at it, so the deck plating never has the water standing flush with it.
 */
export const HOLD_MARGIN = 0.35;

/**
 * Where the sea eases off against a hull: unchanged below `top - k`, and
 * closing on `top` from there without ever reaching it. The vertex stage below
 * does exactly this, so the two have to be changed together.
 */
export function heldTo(y, top, k) {
  const over = y - (top - k);
  return over <= 0 ? y : top - k + k * (1 - Math.exp(-over / k));
}

/**
 * How far down her own frame the sea inside her plan is still taken away, in
 * metres: a little under her waterline (a metre up her frame, every hull being
 * floated a metre down) and no deeper. See inHull.
 */
const HULL_CUT_FLOOR = -0.6;

export const HULL_GLSL = /* glsl */`
#define MAX_HULLS ${MAX_HULLS}
uniform float uHullCount;
uniform mat4 uHullInv[MAX_HULLS];  // the world into her own frame
uniform vec4 uHullAt[MAX_HULLS];   // xz of her middle, reach squared, how much she holds the sea off
uniform vec4 uHullDim[MAX_HULLS];  // z of her after end, her length, how far out she is felt, easing
uniform sampler2D uHullPlan;       // two rows a hull: waterline half-breadth, deck edge, side under it;
                                   // then her waterline as the sea meets her, and her underside
uniform float uHoldLeak;           // how much of a sea standing over her deck comes aboard

// What she is at a station, by z in her own frame.
vec4 hullPlan(int i, float z, vec4 dim) {
  float u = clamp((z - dim.x) / dim.y, 0.0, 1.0);
  const float S = ${HULL_STATIONS}.0;
  return texture2D(uHullPlan, vec2((u * (S - 1.0) + 0.5) / S,
                                   (float(i) * 2.0 + 0.5) / float(MAX_HULLS * 2)));
}
// And where the sea meets her there: r her half-breadth at the waterline (the
// middle of several readings, not the least), g the height of her underside.
vec4 hullWet(int i, float z, vec4 dim) {
  float u = clamp((z - dim.x) / dim.y, 0.0, 1.0);
  const float S = ${HULL_STATIONS}.0;
  return texture2D(uHullPlan, vec2((u * (S - 1.0) + 0.5) / S,
                                   (float(i) * 2.0 + 1.5) / float(MAX_HULLS * 2)));
}

// How far a point is from her outline, in plan: abeam of her side, or out
// past her stem or her counter. Inside her it is nothing.
float hullOff(vec3 lp, vec4 pl, vec4 dim) {
  vec2 o = vec2(max(abs(lp.x) - pl.b, 0.0),
                max(max(dim.x - lp.z, lp.z - dim.x - dim.y), 0.0));
  return length(o);
}
`;

/** How the rings close up toward the eye: 1 is evenly in proportion. */
const RING_P = 1.3;

/** The wind sea's maps, as both stages read them. See seafft.js. */
const SEA_GLSL = /* glsl */`
uniform sampler2D uNoise;      // the tile everything is broken up by
uniform vec4 uPatch;           // how wide each patch is, in metres; w texels across one
`;

const VERT = /* glsl */`
uniform float uFade;        // how far out a burst's wave and a wake's are given up
uniform vec4 uFan;          // where the eye is (xz), the way it faces, half how wide it sees
uniform vec3 uRing;         // the first ring, the log of the last over it, how many
uniform float uSectors;
uniform sampler2D uLift0;
uniform sampler2D uLift1;
uniform float uLiftK;
varying vec3 vWorld;
varying vec2 vP;            // where this water started: what the wind sea is laid out on
varying vec2 vSwell;        // the swell's slope
varying vec3 vRide;         // the swell's height here, the wind sea's, and how folded
varying float vHeld;
varying vec2 vSlow;        // the gusts, and which look at a patch is on top: too broad to need a pixel's care
${WAVE_GLSL}
${BURST_GLSL}
${WAKE_GLSL}
${HULL_GLSL}
${SEA_GLSL}

// The sea against the hulls: held down to just under each one's deck edge,
// eased in over a few metres of her side so it slopes up to her rather than
// standing as a step. Returns how hard it was being held off her here.
float holdOff(inout vec3 wp) {
  float held = 0.0;
  for (int i = 0; i < MAX_HULLS; i++) {
    if (float(i) >= uHullCount) break;
    vec4 at = uHullAt[i];
    vec2 dc = wp.xz - at.xy;
    if (at.w <= 0.0 || dot(dc, dc) > at.z) continue;
    vec3 lp = (uHullInv[i] * vec4(wp, 1.0)).xyz;
    vec4 dim = uHullDim[i];
    vec4 pl = hullPlan(i, lp.z, dim);
    float w = (1.0 - smoothstep(0.0, dim.z, hullOff(lp, pl, dim))) * at.w;
    float k = dim.w;
    float top = pl.g - ${HOLD_MARGIN.toFixed(3)};
    float over = lp.y - (top - k);
    if (w <= 0.0 || over <= 0.0) continue;
    float y = top - k + k * (1.0 - exp(-over / k));
    // But not all of it, when the sea is higher than her deck: a wave that
    // stands over her deck edge comes aboard -- green water across the deck --
    // and is held off her only by how far it has to climb.
    y += max(0.0, lp.y - top) * uHoldLeak;
    float drop = (lp.y - y) * w;
    // Her frame is tilted by no more than her roll and her pitch, a few
    // degrees, so a drop along her own vertical is a drop in the world's.
    wp.y -= drop;
    held = max(held, w * smoothstep(0.02, 0.9, drop + over * 0.25));
  }
  return held;
}

// The noise at \`p\`, averaged over \`across\` of it.
float slowNoise(vec2 p, float across) {
  return textureLod(uNoise, p * 0.03125, log2(max(across * 16.0, 1.0))).r;
}

void main() {
  // Laid out here, off nothing but which ring and which spoke this is: over
  // what the camera sees, a little wider close to, where the waves throw
  // water in from outside the picture.
  float t = position.x;
  float r = t <= 0.0 ? 0.0 : uRing.x * exp(uRing.y * pow(t, ${RING_P.toFixed(2)}));
  float wide = min(3.14159265, uFan.w + 20.0 / max(r, 0.5));
  float an = uFan.z + position.y * wide;
  vec4 wp = vec4(uFan.x + sin(an) * r, 0.0, uFan.y + cos(an) * r, 1.0);
  float gap = max(r * uRing.y * ${RING_P.toFixed(2)} * pow(max(t, 1e-3), ${(RING_P - 1).toFixed(2)}) / uRing.z,
                  2.0 * wide * r / uSectors);
  vec2 p0 = wp.xz;
  // Where the swell carries this water to. The wind sea is laid on the water
  // there, most of it, and not on the water at rest: at rest, a storm crest
  // squeezed every wave and thread of foam on it together, and its face came
  // out combed into long lines like hair.
  vec3 nrm;
  float fold;
  vec3 d = gerstner(p0, gap, nrm, fold);
  vP = p0 + d.xz * 0.85;
  // The wind does not blow evenly. It comes in gusts a few hundred metres
  // across that roughen the patch of sea they are crossing and leave the water
  // either side of them smoother -- which is why a real sea seen from a height
  // is mottled darker and lighter. Two fields of it, going different ways, so
  // the patches come and go rather than all sliding across the sea together.
  // Read here and not in the fragment, where these three looks alone were a
  // quarter of what the whole sea costs.
  vSlow.x = slowNoise(vP * 0.0021 + vec2(uTime * 0.0042, uTime * 0.0025), gap * 0.0021) * 0.62
          + slowNoise(vP * 0.0047 + vec2(-uTime * 0.0024, uTime * 0.0039) + 19.3, gap * 0.0047) * 0.38;
#ifdef OCEAN_LITE
  vSlow.y = 0.0;
#else
  vSlow.y = slowNoise(vP * 0.0061 + 3.7, gap * 0.0061);
#endif

  // The wind sea on top of it, as much of it as the mesh is fine enough for
  // here: its mip levels are its own average, and the average of a wave is
  // nothing at all.
  vec3 c0 = textureLod(uLift0, vP / uPatch.x, log2(max(gap * uPatch.w / uPatch.x * 1.3, 1.0))).xyz;
  vec3 c1 = textureLod(uLift1, vP / uPatch.y, log2(max(gap * uPatch.w / uPatch.y * 1.3, 1.0))).xyz;
  vec3 chop = (c0 + c1) * uLiftK;
  wp.xyz += d + chop;
  float far = length(wp.xyz - cameraPosition);
  // And the wall of water off an atomic burst, which is not a short wave and
  // is carried as far out as the sea is drawn at all.
  vec3 bl = uBurstN > 0.0 ? burstLift(wp.xz) : vec3(0.0);
  float bkeep = 1.0 - smoothstep(uFade * 0.9, uFade * 1.4, far);
  wp.y += bl.x * bkeep;
  // And the wake, which is the water and not something laid on it. Displaced
  // here, in the same stage and on the same vertex as the swell: a ship's bow
  // wave is a lump in the sea, and this is where it is put there. Only as far
  // out as the mesh can carry it; past that it is the shading alone.
  float wkeep = 1.0 - smoothstep(5.0, 14.0, gap);
  if (wkeep > 0.0) wp.y += wakeLift(wp.xz, gap) * wkeep;
  // And last, the hulls: everything above has decided where this water wants
  // to be, and a ship's side is where it cannot go.
  vec3 hp = wp.xyz;
  vHeld = holdOff(hp);
  wp.xyz = hp;
  vWorld = wp.xyz;
  vSwell = -nrm.xz / max(nrm.y, 0.2) + bl.yz * bkeep;
  vRide = vec3(d.y, chop.y, fold);
  gl_Position = projectionMatrix * viewMatrix * wp;
}
`;

const FRAG = /* glsl */`
uniform float uTime;
${MIRROR_GLSL}
uniform vec3 uDeep;
uniform vec3 uShallow;
uniform vec3 uSkyTint;
uniform vec3 uZenith;
uniform vec3 uSkySun, uSkyGlow;
uniform float uSkyLow;      // the sky overhead, darker than the sky lower down
uniform vec3 uLightDir;
uniform vec3 uLightColor;
uniform sampler2D uSlope0;
uniform sampler2D uSlope1;
#if SEA_PATCHES > 2
uniform sampler2D uSlope2;
#endif
${SEA_GLSL}
// What counts as a crest's height: the sea's own, which in a storm is not
// uAmp -- the short sea is built up on top of it. See setSeaState.
uniform float uCrest;
uniform float uChop;       // how much of the wind sea's slope is on the water
uniform float uCaps;       // how much of the sea is breaking
uniform float uBreak;      // how readily the big seas break
uniform float uStreaks;    // and how much a gale has combed out into lanes of foam
uniform vec2 uWindDir;
uniform float uRipple;     // the mean squared slope of the smallest patch
uniform float uSpecular;
uniform float uUltraSun;   // Ultra Graphics: how bright the sun's own glitter is (low for the moon)
#ifdef ULTRA
#endif
uniform float uFogDensity;
uniform vec3 uFogColor;
uniform float uFogPatch;
uniform float uRim;        // how far out the sea is drawn
// The searchlights nearest the eye: where each lamp is (w on or off), and
// the way it faces (w the cosine of its edge). See render/searchlights.js.
uniform vec4 uLampPos[3];
uniform vec4 uLampDir[3];
uniform vec4 uNukeAt;       // an atomic burst's fire, and how much light it gives (see Nukes.fireOn)
uniform vec3 uNukeTint;
// The brightest things burning or going off near the eye: where each is, how
// much light it gives (candela, as the lamps on the ships have it) and its
// colour. See Ocean.lightBy.
uniform vec4 uGlowAt[4];
uniform vec3 uGlowCol[4];
uniform float uRain;        // how hard it is raining on the water
uniform float uFlash;       // lightning, as the sky has it
uniform vec2 uGlare;
uniform float uGlareSize;
uniform float uStreak;
uniform float uUnder;
// How deep the water is (ShoreMap in land.js): close round the eye, and the
// whole battlefield. w says whether there is any land at all.
uniform sampler2D uShoreNear, uShoreFar;
uniform vec4 uShoreAt, uShoreFarAt;
uniform float uTropic;
/** The height of the ground under the sea at a point; ${SHORE_LOW} is that deep or deeper. */
float shoreAt(vec2 p) {
  vec2 o = (p - uShoreAt.xy) / uShoreAt.z;
  float in1 = max(abs(o.x), abs(o.y));
  float h = in1 < 0.98 ? textureLod(uShoreNear, o * 0.5 + 0.5, 0.0).r
                       : textureLod(uShoreFar, (p - uShoreFarAt.xy) / uShoreFarAt.z * 0.5 + 0.5, 0.0).r;
  return h * ${F(SHORE_SPAN)} + (${F(SHORE_LOW)});
}
${SEA_VEIL}
${CLOUD_GLSL}
varying vec3 vWorld;
varying vec2 vP;
varying vec2 vSwell;
varying vec3 vRide;
varying float vHeld;
varying vec2 vSlow;        // the gusts, and which look at a patch is on top: too broad to need a pixel's care

// How many metres of sea this pixel covers. Worked out once at the top, and
// every look at a tile below asks for the mip level that goes with it: the
// looks are in branches, where a derivative cannot be asked for.
float gPx = 0.1;
float gSee = 0.1;     // the same, leaning to the pixel's long way over the water
float gFoam = 0.1;    // and leaning further, for foam: black and white, it is the first to sparkle
// The noise (see NOISE_FRAG in seafft.js), at \`p\`, which is the sea's metres
// times \`s\`. It is in the tile already averaged, so it never sparkles.
float ns(vec2 p, float s) {
  return textureLod(uNoise, p * 0.03125, log2(max(gPx * s * 16.0, 1.0))).r;
}
// The foam tile, laid \`m\` metres to a tile: x the noise, y the net of
// threads, z bubbles, w soft.
vec4 tile(vec2 p, float m) {
  return textureLod(uNoise, p / m, log2(max(gFoam * 512.0 / m, 1.0)));
}
/**
 * Foam: how much of this pixel is white, where \`d\` of the water round it is.
 *
 * Foam goes the way it goes on the sea. A little of it is the brightest
 * threads of the net and nothing else; more, and the threads thicken and the
 * holes between them close; and only right up at the top is it a sheet. So the
 * net is a height, and the coverage is a level it is flooded to. The edge is
 * soft close to, as froth is, and past where the threads can be told apart
 * (\`blur\`) it is simply that share of white.
 */
float froth(float d, float net, float blur) {
  float lvl = 1.0 - d;
  float a = smoothstep(lvl - 0.05 - d * 0.18, lvl + 0.20 + d * 0.16, net) * smoothstep(0.0, 0.10, d);
  return mix(a, d * 0.86, blur);
}

uniform vec4 uBurst[${MAX_BURSTS}];
uniform float uBurstN;
float nkWaveR(float age, float k) { return ${F(NUKE.waveReach)} * k * (1.0 - exp(-age / ${F(NUKE.waveTau)})); }
float nkShockR(float age, float k) { return ${F(NUKE.reach)} * k * (1.0 - exp(-age / ${F(NUKE.tau)})); }
// How much more water a burst of scale k throws up than the B-29's bomb:
// waveHeight in shared/nuke.js, the square up to it and less past it.
float nkGrow(float k) { return k <= 1.0 ? k * k : pow(k, 1.5); }

// What a burst has done to the look of the water here: x the white water --
// the crest of the wave breaking, the sea boiling over the burst, the spray
// thrown up where the shock first meets it -- and y the slick: the shock in
// the water darkening the surface in a ring that races out ahead of
// everything else, as every film of Baker shows it.
//
// The white water is laced as a wake's is (the folded noise below, warped so
// it curls), not laid on in blobs: a value noise put through a threshold came
// out as soft-edged squares on a square grid, and over the miles of sea a
// burst whitens that read as the sea turned to a tiled floor. And it is
// worked out only where a burst has reached: the rest of the sea pays nothing.
vec2 burstMarks(vec2 p) {
  vec2 o = vec2(0.0);
  for (int i = 0; i < ${MAX_BURSTS}; i++) {
    if (float(i) >= uBurstN) break;
    vec4 b = uBurst[i];
    if (b.w <= 0.0) continue;
    float age = uTime - b.z;
    if (age <= 0.0) continue;
    vec2 lp = p - b.xy;
    float r = length(lp);
    float Rs = nkShockR(age, b.w);
    float R = nkWaveR(age, b.w);
    float lam = 160.0 + 0.06 * R;
    float big = max(1.0, b.w);
    // The boiling patch over the burst: its column's own footprint, not half
    // the sea inside the wave, and breaking up as it dies.
    float poolR = min(R * 0.9, 1100.0 * sqrt(max(b.w, 0.05))) / big;
    float reachW = max(age < 22.0 ? Rs + 80.0 + 0.05 * Rs : 0.0, max(R + lam * 0.4, poolR));
    if (r > reachW) continue;
    // The lace, in the burst's own frame: warped by a coarse noise so the
    // foam marbles and curls, and folded about its middle so a threshold on
    // it is a net of threads and streaks rather than a field of blots.
    vec2 warp = vec2(ns(lp * 0.011 + age * 0.006, 0.011), ns(lp * 0.011 + 5.3 - age * 0.007, 0.011)) - 0.5;
    vec2 qw = lp + warp * 46.0;
    float n1 = ns(qw * 0.052 + vec2(age * 0.02, -age * 0.013), 0.052);
    float n2 = ns(qw * 0.19 - age * 0.03, 0.19);
    float vein = 1.0 - abs(n1 - 0.47) * 2.6;
    float lace = clamp(mix(n1 * 0.6 + n2 * 0.4, vein * 0.72 + n2 * 0.28, 0.55), 0.0, 1.0);
    // The shock, in the first twenty seconds.
    if (age < 22.0) {
      float w = 60.0 + 0.05 * Rs;
      float s = r - Rs;
      float band = exp(-(s + w * 0.6) * (s + w * 0.6) / (w * w)) * step(s, w);
      o.y = max(o.y, 0.55 * band * (1.0 - age / 22.0));
      float edge = exp(-(s * s) / (14.0 * 14.0 + Rs * 0.4));
      o.x = max(o.x, edge * smoothstep(0.35, 0.7, lace) * (1.0 - smoothstep(2.0, 9.0, age)));
    }
    // The wave: white along its crest, torn into streaks down its back.
    float s = r - R;
    float fade = clamp((${F(NUKE.life)} - age) / 60.0, 0.0, 1.0) * min(1.0, age / 4.0);
    float crest = exp(-(s + lam * 0.05) * (s + lam * 0.05) / (lam * lam * 0.018));
    float back = exp(-(s + lam * 0.55) * (s + lam * 0.55) / (lam * lam * 0.25)) * 0.55;
    float h = clamp((${F(NUKE.waveHigh)} * nkGrow(b.w) * exp(-R / (${F(NUKE.waveFall)} * b.w)) + 1.5) / 14.0, 0.15, 1.0);
    o.x = max(o.x, (crest + back * smoothstep(0.5, 0.82, lace)) * smoothstep(0.3, 0.7, lace + crest * 0.35) * fade * h);
    // And over the burst itself, the sea boiling white -- solid at first,
    // then torn into streaks and patches with dark water between them, and
    // gone in a minute and a half.
    float life = max(0.0, 1.0 - age / 95.0);
    float pool = smoothstep(poolR, poolR * 0.5, r) * life;
    float cut = mix(0.66, 0.34, life * life);
    o.x = max(o.x, pool * smoothstep(cut, cut + 0.2, lace) * mix(0.6, 0.95, life));
  }
  return o;
}


${WAKE_GLSL}
${HULL_GLSL}

// Whether this piece of sea is inside a hull, where there is no sea to draw:
// within her waterline, or standing above her deck anywhere inside her deck
// edge. Either is behind her plating or under her deck if the vertex stage
// has done its work, and where a triangle too long to follow her has not, it
// is the water on her deck that this takes away.
bool inHull(vec3 p) {
  for (int i = 0; i < MAX_HULLS; i++) {
    if (float(i) >= uHullCount) break;
    vec4 at = uHullAt[i];
    vec2 dc = p.xz - at.xy;
    if (at.w <= 0.0 || dot(dc, dc) > at.z) continue;
    vec3 lp = (uHullInv[i] * vec4(p, 1.0)).xyz;
    vec4 dim = uHullDim[i];
    if (lp.z <= dim.x || lp.z >= dim.x + dim.y) continue;
    vec4 pl = hullPlan(i, lp.z, dim);
    // Drawn in from her sides as she stops floating, so a ship settling into
    // the sea has it come in over her rather than appear on her all at once.
    float keep = smoothstep(0.0, 1.0, at.w);
    // Only the water that would be inside her plating: within her waterline
    // and under her deck. A sea standing over her deck is green water coming
    // aboard and is drawn -- taking it away left a hole in every crest that
    // broke over her, and the sea beyond showed through it.
    //
    // And only near her waterline. Her plan is her breadth at the waterline,
    // and she is not that wide all the way down: her forefoot is raked back
    // under her stem and her counter is cut up under her stern, so a trough
    // that drops the sea a few metres down her side at the bow puts the
    // surface inside her plan where there is no plating at all. Taken away
    // there, it opened a window through the sea onto nothing. Anywhere deeper
    // that her hull does stand, her own plating hides the water behind it.
    //
    // And only where her hull is down in the sea at all. Lifted on a crest
    // her forefoot or her counter stands clear of the water, and the sea
    // under it was taken away just the same: a void under her ends, the sky
    // showing through where the sea should have been. Her underside at the
    // station (hullWet's g) says whether there is any of her there.
    if (abs(lp.x) < pl.r * keep && lp.y < pl.g - 0.15 && lp.y > ${HULL_CUT_FLOOR.toFixed(2)}
        && lp.y > hullWet(i, lp.z, dim).g - 0.1) return true;
  }
  return false;
}

uniform vec4 uHullWay[MAX_HULLS];   // her waterline's after and fore ends (z), her way ahead (m/s), her beam there

// What the hulls close by do to their own wake here.
//
// x: over her (inside her waterline, in plan). y: as x, or close alongside
// her with the sea standing above her deck. Neither has a wake drawn on it:
// the wake map has white water laid right across her footprint, never seen
// while she floats, but seen on a sea that has gone over her. Measured from
// her waterline, not from her deck edge: a flared bow or an overhanging
// counter stands out over the water, and the wake used to be taken away
// under all of that and some way past it, which from any angle left a band
// of dark sea between her and her own white water.
//
// z: how much of her wake is kept here. Her white water is made where her
// hull is in the sea, so close round any part of her that the sea has fallen
// away from -- her forefoot lifted clear on a crest, her stern out over a
// trough -- there is none.
//
// There is no white water laid along her side here. There was, a strip of it
// against her plating from stem to quarter whatever she was doing, and it read
// as a line drawn round her (taken off at the owner's asking, 23 Dec 2026).
// And what she does to the light there: how much of the sun she stands before,
// and how much of the sky her side takes the place of in the water. This is
// what sets a ship in the sea rather than on it.
float gShade = 0.0, gSide = 0.0;

vec3 hullWake(vec3 p) {
  vec3 o = vec3(0.0, 0.0, 1.0);
  for (int i = 0; i < MAX_HULLS; i++) {
    if (float(i) >= uHullCount) break;
    vec4 at = uHullAt[i];
    vec2 dc = p.xz - at.xy;
    if (at.w <= 0.0 || dot(dc, dc) > at.z) continue;
    vec3 lp = (uHullInv[i] * vec4(p, 1.0)).xyz;
    vec4 dim = uHullDim[i];
    vec4 way = uHullWay[i];
    vec4 pl = hullPlan(i, lp.z, dim);
    float off = hullOff(lp, pl, dim);
#ifndef OCEAN_LITE
    {
      // Along the light to her near side: is it over her deck by then, and does it
      // meet her at all? Then the same for her upperworks, a block amidships.
      vec3 ld = (uHullInv[i] * vec4(uLightDir, 0.0)).xyz;
      float sx = ld.x < 0.0 ? -1.0 : 1.0, ax = max(abs(ld.x), 0.02), px = lp.x * sx, Bh = max(way.w, 2.0) * 0.5;
      float zIn = lp.z + ld.z * max((-Bh - px) / ax, 0.0);
      vec4 pz = hullPlan(i, zIn, dim);
      float t = max((-pz.b - px) / ax, 0.0);
      float shut = smoothstep(pz.g + 1.0, pz.g - 0.6, lp.y + ld.y * t) * step(px, pz.b)
                 * smoothstep(dim.x, dim.x + 4.0, lp.z + ld.z * t) * smoothstep(dim.x + dim.y, dim.x + dim.y - 4.0, lp.z + ld.z * t);
      float tw = max((-Bh * 0.55 - px) / ax, 0.0), mid = abs(lp.z + ld.z * tw - dim.x - dim.y * 0.52) / dim.y;
      float tall = pz.g + dim.y * 0.085 * (1.0 - mid * 1.4);
      float over = smoothstep(tall + 3.0, tall - 3.0, lp.y + ld.y * tw) * step(px, Bh * 0.55) * smoothstep(0.25, 0.17, mid);
      gShade = max(gShade, max(shut, over * 0.7) * at.w);
      gSide = max(gSide, exp(-off / max(pl.g * 0.9, 1.5)) * at.w);
    }
#endif
    // Further off than anything below reaches: open sea, and most of it.
    if (off > 4.0 + pl.b * 1.5 + max(way.w, 2.0)) continue;
    vec4 wt = hullWet(i, lp.z, dim);
    // Whether she is in the sea is read a little inside her waterline's ends:
    // past them is her counter and the flare over her stem, which stand clear
    // of the water even at rest, and the water astern of her transom is hers
    // as long as the body of her stern is down in it.
    // (And well inside: out at her stem she is too thin to have been measured.)
    float wm = (way.y - way.x) * 0.11;
    float under = hullWet(i, clamp(lp.z, way.x + wm, way.y - wm), dim).g;
    float B = max(way.w, 2.0);
    float s = smoothstep(0.0, 1.0, at.w);
    // From her waterline, in plan.
    vec2 ow = vec2(max(abs(lp.x) - wt.r, 0.0),
                   max(max(way.x - lp.z, lp.z - way.y), 0.0));
    float offW = length(ow);
    float inside = 1.0 - smoothstep(0.0, 0.35, offW);
    float drowned = smoothstep(-0.1, 0.9, lp.y - pl.g) * (1.0 - smoothstep(2.0, 4.0 + pl.b * 1.5, off));
    o.xy = max(o.xy, vec2(inside, max(inside, drowned)) * s);
    // In the sea here, or clear of it.
    // Well clear: a trough that uncovers a foot of her for a moment does not
    // take the white from round her, or there is bare sea between the two.
    float wet = smoothstep(under - 2.4, under - 0.8, lp.y);
    float close = 1.0 - smoothstep(B * 0.25, B * 0.7, offW);
    o.z = min(o.z, mix(1.0, wet, close * s));
  }
  return o;
}

void main() {
  vec2 q = vWorld.xz;
  vec3 toEye = cameraPosition - vWorld;
  float dcam = length(toEye);
  vec3 v = toEye / max(dcam, 1e-4);
  vec3 l = normalize(uLightDir);
  {
    vec2 dx = dFdx(q), dy = dFdy(q);
    gPx = sqrt(max(abs(dx.x * dy.y - dx.y * dy.x), 1e-7));
    float gLong = max(length(dx), length(dy));
    gSee = mix(gPx, gLong, 0.20);
    gFoam = min(mix(gPx, gLong, 0.65), gPx * 4.0);
  }

  // ---- the wind sea --------------------------------------------------------
  // Slope, roughness and foam, a patch at a time. The two bigger patches are
  // looked at a second time, turned and at another size, and the two looks
  // traded for each other from place to place by a slow noise: from a height
  // a patch is laid down a dozen times over within the picture, and this is
  // what stops the eye finding where it begins again.
  //
  // Only the looks a pixel needs are taken: these are the dearest thing in
  // the sea, and over most of it one of the two is all there is to see. A
  // strong machine reads the first look along the pixel's own long shadow on
  // the water (anisotropic), which keeps the far waves crisp; the rest are
  // read at one mip between the pixel's breadth and its length.
  vec3 at = log2(max(gSee * uPatch.w / uPatch.xyz, 1.0));
  const mat2 TURN = mat2(0.9135, 0.4067, -0.4067, 0.9135);
  vec4 s0 = vec4(0.0), s1 = vec4(0.0), s2 = vec4(0.0);
#ifdef SEA_CRISP
  s0 = texture2D(uSlope0, vP / uPatch.x);
  s1 = texture2D(uSlope1, vP / uPatch.y);
#elif defined(OCEAN_LITE)
  s0 = textureLod(uSlope0, vP / uPatch.x, at.x);
  s1 = textureLod(uSlope1, vP / uPatch.y, at.y);
#endif
#ifndef OCEAN_LITE
  {
    float m = 0.0, m1 = 0.0;
    if (dcam > 140.0) {
      float k = smoothstep(140.0, 420.0, dcam);
      // Coming in patch by patch and not all over at once, and with a thin
      // border, so there is hardly a pixel that takes both looks.
      m = smoothstep(0.46, 0.48, vSlow.y - (1.0 - k) * 0.5);
      m1 = 1.0 - smoothstep(0.46, 0.48, vSlow.y + (1.0 - k) * 0.5);
    }
#ifndef SEA_CRISP
    if (m < 0.999) s0 = textureLod(uSlope0, vP / uPatch.x, at.x);
    if (m1 < 0.999) s1 = textureLod(uSlope1, vP / uPatch.y, at.y);
#endif
    if (m > 0.001) {
      vec4 t = textureLod(uSlope0, TURN * vP / (uPatch.x * 0.731) + 0.37, at.x + 0.45);
      s0 = vec4(mix(s0.xy, t.xy * TURN, m) / sqrt(m * m + (1.0 - m) * (1.0 - m)), mix(s0.zw, t.zw, m));
    }
    if (m1 > 0.001) {
      vec4 t = textureLod(uSlope1, TURN * vP / (uPatch.y * 1.377) + 0.61, max(at.y - 0.46, 0.0));
      s1 = vec4(mix(s1.xy, t.xy * TURN, m1) / sqrt(m1 * m1 + (1.0 - m1) * (1.0 - m1)), mix(s1.zw, t.zw, m1));
    }
  }
#endif
#if SEA_PATCHES > 2
  // The ripples: past where one can be seen at all, only how rough they are.
  {
    float fine = 1.0 - smoothstep(0.7, 1.4, gSee);
    if (fine > 0.0) s2 = textureLod(uSlope2, vP / uPatch.z, at.z);
    s2 = vec4(s2.xy * fine, mix(uRipple, s2.z, fine), 0.0);
  }
#endif

  if (uHullCount > 0.0 && inHull(vWorld)) discard;

  float gust = vSlow.x;
  float gustK = mix(0.84, 1.12, smoothstep(0.28, 0.66, gust));

  // ---- what ships have done to it -------------------------------------------
  // Two different things, and a wake is mostly the second of them. B is white
  // water: foam actually on the surface, thick at her stem and under her
  // counter and breaking up into threads astern. A is the water her screws
  // have been through -- full of fine bubbles, which turn it a pale green-blue
  // from underneath, and smoothed, because the turbulence has knocked the
  // ripple off it. That band of paler, glassier water is what a wake mostly
  // is from the air, and it outlasts the foam on it by minutes.
  vec4 wk = wakeAt(q, gFoam);
  float wk0 = wk.r + wk.g + wk.b + wk.a;
  vec3 hidW = uHullCount > 0.0 ? hullWake(vWorld) : vec3(0.0, 0.0, 1.0);
  wk *= (1.0 - hidW.y) * hidW.z;
  float aer = clamp(wk.a, 0.0, 1.0);
  float wkB = clamp(wk.b, 0.0, 1.0);
  // And whether there is oil on this piece of water: the first thing oil does
  // to a sea is stop it rippling.
  vec3 oilS = oilAt(q);
  float oilCov = clamp(oilS.r, 0.0, 1.0);
  if (oilCov > 0.0) {
    // The map's own edge is soft, so the coverage is bitten into by a noise a
    // few metres across: a slick has a ragged margin, and a straight one would
    // give the whole thing away as a texture.
    float oilLace = ns(q * 0.055 + 17.3, 0.055) * 0.62 + ns(q * 0.21 - 4.7, 0.21) * 0.38;
    oilCov *= mix(smoothstep(0.24, 0.66, oilLace), 1.0,
                  smoothstep(0.42, 0.92, oilCov));
  }
  float clean = 1.0 - oilCov * 0.95;

  // ---- the slope of the water -------------------------------------------------
  // Knocked down where a ship has been through it, and all but gone under oil:
  // the film damps the ripple that makes water matt, so a slick lies glassy
  // while the sea round it goes on breaking.
  float calm = (1.0 - 0.55 * max(aer, clamp(wkB * 1.4, 0.0, 1.0))) * (1.0 - 0.88 * oilCov) * gustK * uChop
             * (1.0 + 0.30 * clamp(vRide.x / max(uCrest, 0.05), -1.0, 1.0) * (1.0 - smoothstep(300.0, 1200.0, dcam)));
  vec2 S = (s0.xy + s1.xy + s2.xy) * calm;
  // What is too small for this pixel to show, as roughness: the squared slope
  // that was averaged with it, less what of it is still here to be seen, and
  // the ripples smaller than any patch carries.
  float rough = max(s0.z - dot(s0.xy, s0.xy), 0.0) + max(s1.z - dot(s1.xy, s1.xy), 0.0)
              + max(s2.z - dot(s2.xy, s2.xy), 0.0);
  rough = (rough + 0.0035) * calm * calm + 0.0012;
  // The swell. The long trains are what a ship rides and what is seen from
  // her deck. From a height, or far across the water, real swell is only the
  // faintest undulation under the texture of the wind sea, and a handful of
  // anything line up into stripes: there it is let go of.
  float hgt = max(cameraPosition.y - vWorld.y, 0.0);
  float aloft = max(smoothstep(45.0, 420.0, hgt), smoothstep(350.0, 1700.0, dcam));
  S += vSwell * (1.0 - aloft) * (1.0 - vHeld * 0.3);

  // Rain on it: rings, each off one drop, opening and gone in half a second;
  // and past where a ring can be seen, a sea beaten rough and dull.
  if (uRain > 0.0) {
    rough += uRain * 0.010;
    float seen = (1.0 - smoothstep(0.05, 0.22, gPx)) * uRain;
    if (seen > 0.01) for (int i = 0; i < 3; i++) {
      float fi = float(i), size = 0.75 + fi * 0.55;
      vec2 c = q / size + fi * 7.31, id = floor(c), f = c - id;
      float t = uTime * (1.7 - fi * 0.25) + fract(sin(dot(id, vec2(127.1, 311.7))) * 43758.5);
      float life = fract(t);
      vec2 h2 = fract(sin((id + floor(t) * 3.7) * mat2(127.1, 269.5, 311.7, 183.3)) * 43758.5);
      vec2 d = (f - 0.3 - h2 * 0.4) * size;
      float rr = length(d), at1 = life * 0.30 * size, w = 0.028 + gPx * 0.6;
      float k = (rr - at1) / w;
      S += d / max(rr, 0.02) * k * exp(-k * k) * (1.0 - life) * (1.0 - life) * 0.75 * seen * step(rr, 0.3 * size);
    }
  }

  // And the wake's own shape. Read as the gradient of the height in the map,
  // so the water is shaded as the surface it actually is at every pixel, out
  // beyond where the mesh is fine enough to be displaced at all. Four looks at
  // the near patch, taken only where they can say anything.
  float fineHere = wk0 > 0.0 ? fineK(q) : 0.0;
  float ws = max(mix(uWakeStep, uWakeFineAt.w * 1.2, step(0.5, fineHere)), min(gPx * 1.2, dcam * 0.003));
  vec2 wHeap = vec2(0.0);
  vec2 inNear = abs(q - vec2(uWakeNearAt.x, uWakeNearAt.y));
  // (And only where a ship has been: most of the sea has nothing on it.)
  if (wk0 > 0.0 && max(inNear.x, inNear.y) < uWakeNearAt.z + ws && dcam < 9000.0) {
    vec4 wxp = wakeNear(q + vec2(ws, 0.0), gFoam), wxm = wakeNear(q - vec2(ws, 0.0), gFoam);
    vec4 wzp = wakeNear(q + vec2(0.0, ws), gFoam), wzm = wakeNear(q - vec2(0.0, ws), gFoam);
    float hx = ((wxp.r - wxp.g) - (wxm.r - wxm.g)) * uWakeScale;
    float hz = ((wzp.r - wzp.g) - (wzm.r - wzm.g)) * uWakeScale;
    S += vec2(hx, hz) / (2.0 * ws) * clamp(1.0 - dcam / 9000.0, 0.0, 1.0) * 1.35;
    // And which way the foam on it slopes: it is heaped where it is thick.
    wHeap = vec2(wxp.b - wxm.b, wzp.b - wzm.b) / (2.0 * ws) * min(ws, 1.5);
  }

  // ---- foam, as shape ----------------------------------------------------------
  // Worked out before the light is, because foam stands on the water: it is
  // heaped, and its heaps have a lit side and a shaded one.
  //
  // The sea's own: where the crests have folded over, and the lace they leave
  // (seafft.js), broken up by the net and gathered where the gusts are.
  float nearK = clamp(1.0 - gPx * 1.6, 0.0, 1.0);
#if SEA_PATCHES > 2
  float capD = max(s0.w * s1.w * 2.1 + s0.w * 0.10 - 0.09, 0.0);
#else
  float capD = max(s0.w * 0.62 - 0.30, 0.0);
#endif
  capD *= uCaps * mix(0.35, 1.3, smoothstep(0.34, 0.60, gust));
  // And the big seas themselves, breaking: where the swell has drawn itself up
  // so hard that its face is falling over, which is just ahead of the crest and
  // only ever a short length of it. Torn along by the wind sea riding on it.
  float brk = uBreak > 0.0 ? smoothstep(0.64 + 0.15 * uBreak, 0.38 + 0.12 * uBreak,
                                         vRide.z - (gust - 0.47) * 0.5 - s0.w * 0.12) : 0.0;
  // Gone by the height where the mesh carries the big seas only straight under
  // the eye: past that they stood in a knot in the middle of the picture.
  float near = 1.0 - smoothstep(900.0, 2300.0, dcam);
  brk = min(brk * (0.7 + 1.6 * s0.w + 0.8 * s1.w), 1.0) * near;
  // On the shoulders of the swell sooner than in its hollows.
  capD *= mix(clamp(0.8 + 0.55 * vRide.x / max(uCrest, 0.05), 0.35, 1.5), 1.0, aloft);
  capD = 0.80 * (1.0 - exp(-capD * 1.5)) * clean;
  float capF = 0.0;
  vec4 capT = vec4(0.5);
  if (capD > 0.012 || brk > 0.01) {
    capT = tile(vP + s1.xy * 3.0, 19.0);
    vec4 capU = tile(TURN * vP, 6.1);
    float net = capT.y * 0.68 + capU.y * 0.32;
    capF = froth(capD, net, 1.0 - clamp(1.4 - gFoam * 1.1, 0.0, 1.0));
    capF *= mix(1.0, 0.62 + 0.55 * capU.z, nearK);
    // Far off a whitecap is a fleck the sea nearly swallows, not a snowflake.
    capF *= mix(1.0, 0.42, smoothstep(0.35, 2.4, gPx));
  }
  // Broken water is heaps and holes at every size, so from further off it is a
  // wider net it is torn by, and never a smooth pale smear.
  if (brk > 0.01) {
    float wideK = smoothstep(0.25, 0.9, gFoam);
    float net = (wideK < 1.0 ? (capT.y * 0.68 + capT.z * 0.32) * (1.0 - wideK) : 0.0)
              + (wideK > 0.0 ? (tile(vP + s0.xy * 6.0, 73.0).y * 0.6 + tile(TURN * vP, 31.0).y * 0.4) * wideK : 0.0);
    capF = max(capF, froth(brk * 0.88, net, clamp(gFoam * 0.22 - 0.3, 0.0, 0.8)) * mix(0.95, 0.75, wideK) * clean);
  }
  // A gale combs the foam out into lanes down the wind.
  if (uStreaks > 0.0 && gPx < 2.2) {
    vec2 ax = vec2(dot(vP, uWindDir), dot(vP, vec2(-uWindDir.y, uWindDir.x)));
    // Torn threads, not brush strokes: long only by a few times their breadth,
    // bent by the waves they lie on and broken by the net close to.
    vec2 bend = (s0.xy + s1.xy) * 5.0;
    vec4 l0 = tile(ax * vec2(0.24, 1.0) + bend, 43.0), l1 = tile(ax * vec2(0.42, 1.0) + bend * 0.5 + 7.0, 15.0);
    float sd = uStreaks * mix(0.25, 1.25, smoothstep(0.3, 0.65, gust)) * (1.0 - smoothstep(0.5, 2.2, gPx));
    float lane = l0.y * 0.52 + l1.y * 0.48;
    capF = max(capF, froth(clamp(sd, 0.0, 0.6), lane, clamp(gFoam * 0.5, 0.0, 1.0)) * mix(0.55, 0.25 + 0.5 * l1.z, nearK) * clean);
  }

  // A ship's. The map says how much of the water is white, down to its torn
  // edges and the threads of it; the net here is only what is finer than the
  // map can hold, the lace and the bubbles the froth is made of. It comes in
  // two depths, as froth does: a thin skin of bubbles the green water shows
  // through, broad and soft, and on it the thick of it, heaped, bright and
  // hard-edged.
  float wkF = 0.0, wkH = 0.5, wkL = 0.0, wkSkin = 0.0;
  // Where a wave stands against her deck edge and is held off it the water is
  // white in a gale, where it is a sea breaking on her. In anything less it is
  // left as it is: it was a pale ring that came and went round every ship,
  // lying still too. (The owner's asking, 23 Dec 2026.)
  float dash = vHeld * smoothstep(0.35, 0.9, uBreak);
  if (wkB > 0.004 || dash > 0.004) {
    vec2 st = vec2(ns(q * 0.11 + 3.1 + uTime * 0.012, 0.11), ns(q * 0.11 - 7.7 - uTime * 0.014, 0.11)) - 0.47;
    vec2 qw = q + st * 3.6;
    vec4 n0 = tile(qw, 11.0), n1 = tile(TURN * qw + 5.0, 3.7);
    float net = 0.5 + (n0.y - 0.47) * 0.92 + (n1.y - 0.47) * 0.55;
    float far = 1.0 - clamp(1.25 - gFoam * 1.6, 0.0, 1.0);
    float d = clamp(wkB, 0.0, 1.0);
    float keep = clamp(1.0 - dcam / 9000.0, 0.0, 1.0);
    // The thick of it, flooded into the net, and the skin round it.
    wkF = mix(smoothstep(0.98 - d, 1.24 - d * 0.62, net) * smoothstep(0.0, 0.16, d), d * d * (1.62 - 0.62 * d), far) * keep;
    wkSkin = mix(smoothstep(0.88 - d * 1.35, 1.35 - d * 1.1, net), 1.0, far) * smoothstep(0.0, 0.55, d) * keep;
    // Bubbles, close to: froth with the water showing through it.
    wkF *= mix(1.0, 0.62 + 0.62 * n1.z, nearK * (1.0 - d * 0.6));
    wkSkin *= mix(1.0, 0.45 + 0.95 * n1.z, nearK);
    wkH = mix(net, 0.35 + 0.6 * d, 0.45 + 0.4 * far);
    // Churned water stands up in heaps: the same net looked at again a pace
    // nearer the light, and whichever is the higher is lit or is in its shade.
    vec2 toSun = l.xz / max(length(l.xz), 0.2);
    if (far < 1.0) {
      vec2 sl = toSun * (0.28 + gPx);
      wkL = (net - 0.5 - (tile(qw + sl, 11.0).y - 0.47) * 0.92 - (n1.y - 0.47) * 0.55) * 2.6 * (1.0 - far);
    }
    wkL = clamp(wkL - dot(wHeap, toSun) * 2.4, -1.0, 1.0);
    // And the water a hull is holding off, which has just struck her side and
    // come apart against it.
    if (dash > 0.004) wkF = max(wkF, froth(dash * 0.62, net, far) * 0.8);
    wkF *= clean;
    wkSkin *= clean;
  }
  float white01 = max(capF, wkF);
  float heap = wkF > capF ? wkH : capT.y;

  // ---- the shore ------------------------------------------------------------
  // Where the bottom comes up the swell shortens, stands up and breaks: lines
  // of white water coming in along the depth, one behind another, each with a
  // sharp face to the beach and its foam spread out behind it, and last the
  // wash running up the sand. Nowhere in one unbroken line: a breaker comes in
  // lengths. Outside it the water pales as the bottom shows through.
  float shoal = 0.0, wetD = 99.0;
  if (uShoreFarAt.w > 0.0) {
    float bed = shoreAt(q);
    if (bed > ${F(SHORE_LOW + 0.2)}) {
      wetD = max(vWorld.y - bed, 0.0);
      shoal = 1.0;
      float still = max(-bed, 0.0);
      float heave = clamp(0.35 + uCrest * 0.65, 0.35, 1.7);
      float seaward = 1.6 + 3.4 * heave;
      if (still < seaward) {
        float along = ns(q * 0.016 + 5.0, 0.016), rag = ns(q * 0.075 + uTime * 0.02, 0.075);
        float ph = sqrt(still + 0.05) * 1.55 + uTime / 8.5 + (along - 0.5) * 3.4 + (rag - 0.5) * 0.35;
        float w = fract(ph);
        float set = ns(q * 0.010 + floor(ph) * 7.7, 0.010);
        float line = exp(-w * 4.2) * smoothstep(0.0, 0.035, w) * smoothstep(0.36, 0.56, set + 0.10 * heave);
        float zone = smoothstep(seaward, seaward * 0.45, still);
        float lace = 0.20 * zone * heave * (0.5 + along);
        float edge = (1.0 - smoothstep(0.02, 0.50, wetD)) * (0.16 + 0.34 * rag);
        float d01 = clamp(line * zone * (0.75 + 0.4 * heave) + lace + edge, 0.0, 1.0);
        vec4 s0t = tile(q + S * 2.0, 15.0), s1t = tile(TURN * q, 5.3);
        float net = s0t.y * 0.62 + s1t.y * 0.38;
        float sf = froth(d01, net, 1.0 - clamp(1.5 - gFoam * 0.7, 0.0, 1.0)) * mix(1.0, 0.70 + 0.45 * s1t.z, nearK) * clean;
        if (sf > white01) { white01 = sf; heap = net; }
      }
    }
  }

  // The burst's white water and the slick, which are seen from anywhere.
  vec2 bm = uBurstN > 0.0 ? burstMarks(q) : vec2(0.0);

  // ---- water ---------------------------------------------------------------
  vec3 n = normalize(vec3(-S.x, 1.0, -S.y));
  float ndv = max(dot(n, v), 0.0);
  float sig = sqrt(rough);
  // Schlick's Fresnel about water's 0.02 reflectance, averaged over the slopes
  // inside the pixel (Bruneton). A flat sea at the horizon is a mirror; a
  // rough one never is, because what is seen of it there is the near faces of
  // its waves -- which is why the sea is darker than the sky it meets.
  float fres = 0.02 + 0.98 * pow(1.0 - ndv, 5.0 * exp(-2.69 * sig)) / (1.0 + 22.7 * sig * sqrt(sig));
  fres = clamp(fres, 0.0, 1.0);

  // What is under the surface. Looking down into it, dark: deep water swallows
  // nearly everything. What does come back has been a little way through a
  // wave, and it comes back green, because sea water takes the red out first:
  // from the thin tops of the waves, most of all with the sun behind them.
  float top = clamp((vRide.y * 1.6 * near + vRide.x * 0.35 * (1.0 - aloft)) / max(uCrest, 0.12), -1.0, 1.6);
  float away = max(dot(v, -vec3(l.x, l.y * 0.35, l.z)), 0.0);
  float thin = away * away * max(0.5 - 0.5 * dot(l, n), 0.0);
  float backlit = thin * thin;
  vec3 body = mix(uDeep, uShallow, clamp(0.20 + 0.10 * top + 0.22 * ndv * ndv, 0.0, 0.8));
  body += uLightColor * uShallow * (backlit * max(top, 0.0) * 5.0 + max(top, 0.0) * (1.0 - ndv) * 0.18);
  body *= mix(1.06, 0.93, smoothstep(0.3, 0.65, gust));

  body *= 1.0 - 0.38 * gShade - 0.25 * gSide;

  // Foam is lit by whatever is lighting the sea, so at night it is grey and by
  // day it is white. Painting it white either way puts snow on a night ocean.
  float day = clamp(uSkyTint.r + uSkyTint.g + uSkyTint.b, 0.0, 1.0);
  vec3 white = mix(uSkyTint * 1.30 + uLightColor * 0.085, vec3(0.78, 0.81, 0.83), day * day);
  white = mix(vec3(dot(white, vec3(0.30, 0.59, 0.11))), white, 0.55);
  // Its heaps leaning to the light and away from it, and grey in the hollows.
  vec3 nf = normalize(vec3(-S.x * 1.6, 1.0, -S.y * 1.6));
  float lit = 0.62 + 0.46 * clamp(dot(nf, l), 0.0, 1.0);
  if (wkF > capF) {
    // The side of a heap turned from the sun is lit by the sky and the green
    // water under it, and is blue-grey; the side to it is the white of the sun.
    white *= mix(vec3(0.60, 0.70, 0.78), vec3(1.20, 1.17, 1.11), 0.5 + 0.5 * wkL);
  }
  white *= lit * mix(0.94, 0.62 + 0.46 * clamp(heap, 0.0, 1.0), clamp(1.5 - gPx * 0.6, 0.0, 1.0));
  white *= mix(vec3(1.0), vec3(0.50, 0.56, 0.63), gShade * day);
#ifdef ULTRA
  // Foam in the sun is the brightest thing on the sea: a heap of bubbles
  // facing the light throws nearly all of it back.
  white += uLightColor * clamp(dot(nf, l) * 0.8 + 0.2, 0.0, 1.0) * 0.40 * uUltraSun * (1.0 - gShade);
#endif
  // The water a ship has been through. It is full of fine bubbles, and they
  // throw the light back up out of water that would otherwise swallow it, so
  // the wake is a pale green-blue against the dark sea round it. Not an even
  // milky sheet: the bubbles come up in clouds, with dark sea between them.
  vec3 aqua = mix(uShallow * 1.7, white * vec3(0.44, 0.60, 0.61), 0.42);
  float cloud = aer > 0.003 ? smoothstep(0.22, 0.72, ns(q * 0.085 + vec2(uTime * 0.012, 0.0), 0.085) * 0.6
                                       + ns(q * 0.31 - uTime * 0.02, 0.31) * 0.4) : 0.0;
  float bubbles = clamp(aer * mix(0.34, 0.74, cloud), 0.0, 0.66);
  bubbles = max(bubbles, wkSkin * 0.62);
  // And a breath of the same round every breaking crest.
  bubbles = max(bubbles, capD * 0.30 * nearK);
  body = mix(body, aqua, bubbles * clean);
  if (shoal > 0.0) {
    // The bottom, through the water over it: lit through that much of it and
    // seen through that much more, with the red gone first. Sand, and the dark
    // of reef and weed; green water in the south, grey-green in the north.
    float path = wetD * (1.0 + 1.0 / max(0.45 + 0.55 * ndv, 0.3));
    vec3 loss = mix(vec3(0.62, 0.34, 0.42), vec3(0.40, 0.095, 0.105), uTropic);
    vec3 T = exp(-path * loss);
    float reef = smoothstep(0.50, 0.62, ns(q * 0.019 + 2.0, 0.019) * 0.65 + ns(q * 0.11, 0.11) * 0.35) * smoothstep(0.7, 2.4, wetD);
    // By night the moon hardly reaches the bottom: the sky says how dark it is.
    float skyIn = dot(uSkyTint, vec3(0.33));
    float lightIn = skyIn * 1.1 + dot(uLightColor, vec3(0.33)) * max(l.y, 0.05) * 0.35 * min(1.0, skyIn * 5.0);
    vec3 sandc = mix(mix(vec3(0.34, 0.31, 0.26), vec3(0.56, 0.51, 0.42), uTropic), vec3(0.085, 0.085, 0.055), reef * 0.85);
    vec3 glow = mix(vec3(0.075, 0.125, 0.115), vec3(0.055, 0.30, 0.30), uTropic) * lightIn;
    // Gone before the reading of the bottom stops.
    float deepK = exp(-wetD * 0.26) * smoothstep(13.0, 8.0, wetD);
    T *= smoothstep(13.0, 8.0, wetD);
    body = mix(body, glow, deepK * 0.85) * (1.0 - T) + sandc * lightIn * T;
  }

  // The sky it is reflecting: brighter overhead, and the horizon haze low
  // down. A rough patch of sea reflects a patch of sky, and leans to the part
  // of it that is higher up.
  vec3 r = reflect(-v, n);
  float el = abs(r.y) + sig * 0.75 * (1.0 - abs(r.y));
  vec3 sky = mix(uFogColor, uSkyTint, clamp(el * 4.0, 0.0, 1.0));
  sky = mix(sky, uZenith, smoothstep(0.08, 0.85, el));
  // And the cloud that is up there, as sharp as this piece of water is smooth.
  // (Looked straight down at it hardly mirrors at all, and is not asked. Low
  // asks only where it mirrors well, and Potato not at all.)
#ifndef OCEAN_LITE
#ifdef SEA_LIGHT
  const float ASK = 0.09;
#else
  const float ASK = 0.035;
#endif
  if (uCloudK.x > 0.0 && fres > ASK) {
    float lod = clamp(log2(sig * 700.0 + 7.0), 3.0, 8.0);
#ifdef SEA_LIGHT
    lod = floor(lod + 0.5);
#endif
    vec4 cl = cloudAt(normalize(vec3(r.x, max(el, 0.02), r.z)), lod);
    sky = mix(sky, sky * (1.0 - cl.a) + cl.rgb, smoothstep(0.02, 0.12, el) * smoothstep(ASK, ASK * 1.6, fres));
  }
#endif
#ifdef ULTRA
  // The sky's glow round the sun is in the water too, so the sea under the sun
  // is a sheet of light rather than the same grey-blue.
  float rs = max(dot(r, l), 0.0);
  sky += uLightColor * (pow(rs, 64.0) * 0.5 + pow(rs, 12.0) * 0.04) * uSpecular * uUltraSun;
#endif
#ifdef MIRROR
  // And whatever stands between that sky and the water: her side, her masts, the hills.
  vec4 ship = mirrored(vWorld, r, sig, dcam);
  sky = sky * (1.0 - ship.a) + ship.rgb;
  sky *= 1.0 - 0.55 * gSide * (1.0 - sig) * (1.0 - ship.a);
#else
  sky *= 1.0 - 0.55 * gSide * (1.0 - sig);
#endif
  // The last inch of it over the sand is a wet shine and no mirror.
  vec3 col = mix(body, sky, fres * 0.94 * smoothstep(-0.02, 0.35, wetD));

  // ---- the light on it -----------------------------------------------------
  // The sun, off every ripple whose slope happens to throw it at the eye: how
  // many of them do is the spread of the slopes about this one (Cox and Munk).
  // Close to, most of the slopes are drawn and it is a scatter of points;
  // further off they are inside the pixel and it is a road of light.
  {
    vec3 h = normalize(l + v);
    vec2 zeta = -h.xz / max(h.y, 0.05) - S;
    float s2 = rough + 0.0008;
    float p = exp(-dot(zeta, zeta) / s2) / (3.14159 * s2);
    float f1 = 1.0 - max(dot(h, v), 0.0), f2 = f1 * f1;
    float fh = 0.02 + 0.98 * f2 * f2 * f1;
    float hy2 = h.y * h.y;
    float glint = p * fh / (4.0 * hy2 * hy2 * max(ndv, 0.12)) * clamp(l.y * 4.0, 0.0, 1.0) * (1.0 - gShade);
#ifdef ULTRA
    col += uLightColor * min(glint * 1.6, 30.0) * uSpecular * uUltraSun;
#else
    // Sparks on dark water, not a wash over it: the faint half of it is let go.
    glint = min(glint * 0.9, 2.2);
    col += uLightColor * vec3(0.95, 1.0, 1.04) * (glint * glint / (glint + 0.10)) * uSpecular;
#endif
  }
  // The broad pool of light on the water under the sun or the moon.
  float gd = length(vWorld.xz - uGlare) / uGlareSize;
  col += uLightColor * exp(-gd * gd * 1.6) * 0.03 * uSpecular;

  // ---- the foam on it --------------------------------------------------------
  // Thin foam is bubbles just under and on the surface, and reads as a pale
  // turquoise; only where it is thick and heaped up is it white.
  vec3 fcol = mix(mix(aqua * 1.2, white, 0.62), white, smoothstep(0.15, 0.6, max(wkF * (0.35 + wkB), capF * 0.9)));
  col = mix(col, mix(aqua * 1.15, white, 0.40), wkSkin * 0.42 * (1.0 - white01));
  col = mix(col, fcol, white01 * 0.95);
  col = mix(col, white, bm.x * 0.62 * clean);
  col *= 1.0 - bm.y;

  // For the oil below, which is a mirror of its own.

  // ---- oil -----------------------------------------------------------------
  //
  // Two materials in one, and which of them you are looking at is a matter of
  // how far the slick has spread. Thick, it is black-brown and opaque and it
  // takes the sky as a mirror, because a flat surface with no ripple on it is
  // a mirror. Thin -- and the edge of any slick is thin -- it is a film only
  // a few wavelengths of light deep, and light reflected off the top of a film
  // that thin interferes with light reflected off the bottom of it. That is
  // the rainbow round a wreck: it is not pigment and it is not a dye, it is
  // the thickness of the film beating against the wavelength, which is why it
  // moves as you move and runs in bands along the edges rather than lying in
  // patches.
  if (oilCov > 0.003) {
    float ndh = clamp(dot(n, normalize(l + v)), 0.0, 1.0);
    // The film, in units of a quarter wavelength or so, off the map's own
    // thickness channel and the angle it is being looked at from.
    float th = clamp(oilS.g / max(oilS.r, 1e-3), 0.0, 1.0);
    float ph = th * 7.5 + (1.0 - ndv) * 2.6 + ns(q * 0.13, 0.13) * 1.3;
    vec3 iri = 0.5 + 0.5 * cos(6.2831853 * (ph + vec3(0.0, 0.33, 0.67)));
    // Heavy fuel oil: not black, but very nearly, and warm rather than cold.
    vec3 heavy = vec3(0.028, 0.023, 0.018);
    vec3 film = mix(iri * 0.26 + heavy, heavy, smoothstep(0.08, 0.52, th));
    // Oil's index is higher than water's, so it reflects harder at every
    // angle, and with no ripple to break it the reflection is a real one.
    float ofres = 0.045 + 0.955 * pow(1.0 - ndv, 5.0);
    vec3 oilCol = mix(film, sky, ofres * 0.88);
    // And the sun in it, which on a glassy surface is a hard bright disc
    // rather than the broad glitter path the sea gives.
    oilCol += uLightColor * pow(ndh, 1400.0) * uSpecular * 2.2;
    col = mix(col, oilCol, oilCov * 0.97);
    // Burning oil. Not a fire drawn on top of the water -- the flames
    // themselves are geometry standing on it (see flames.js) -- but the sheet
    // of light under them, which is what a burning slick actually looks like
    // from any distance: the sea itself glowing orange for a hundred yards.
    float burn = clamp(oilS.b / max(oilS.r, 1e-3), 0.0, 1.0) * oilCov;
    if (burn > 0.002) {
      float flick = ns(q * 0.09 + uTime * 0.55, 0.09) * 0.6
                  + ns(q * 0.31 - uTime * 0.9, 0.31) * 0.4;
      col += vec3(1.0, 0.42, 0.11) * burn * (0.35 + 0.65 * flick) * 1.5;
      col = mix(col, vec3(0.08, 0.03, 0.02), burn * 0.25);
    }
  }

  // ---- fires ashore --------------------------------------------------------
  // A reflection is a path, not a pool: widest at the source and narrowing to
  // the viewer's feet, and cut into streaks by the swell.
  if (uStreak > 0.0) {
    float reach = max(0.0, vWorld.z - cameraPosition.z);
    float halfw = 40.0 + 0.30 * reach;
    float off = (vWorld.x - uGlare.x) / halfw;
    float path = exp(-off * off * 2.4);
    path *= smoothstep(0.0, 120.0, reach)
          * (1.0 - smoothstep(uGlare.y, uGlare.y + 900.0, vWorld.z));
    path *= 1.0 - smoothstep(0.0, 1500.0, abs(vWorld.z - uGlare.y));
    vec2 sp = vec2(vWorld.x * 0.0075, vWorld.z * 0.0022 - uTime * 0.8);
    float s = ns(sp * 2.2, 0.01) * 0.65 + ns(sp * 7.0 + 3.1, 0.03) * 0.35;
    float streak = smoothstep(0.36, 0.74, s);
    col += uLightColor * uStreak * path * (streak * 0.92 + 0.08);
    col *= mix(1.0, 0.7 + 0.3 * streak, path * 0.8);
  }

  // The pool a searchlight throws on the water: a hard-edged oval where the
  // beam meets the sea, long when it is trained low, white on the crests
  // that face it and dark in the troughs that do not.
  // Asked once for all three first: a branch on uniforms alone is free, and
  // most of a battle has no lamp burning at all.
  if (uLampPos[0].w + uLampPos[1].w + uLampPos[2].w > 0.5)
  for (int i = 0; i < 3; i++) {
    if (uLampPos[i].w < 0.5) continue;
    vec3 Ls = uLampPos[i].xyz - vWorld;
    float ds = length(Ls);
    vec3 ls = Ls / max(ds, 1e-3);
    float cs = dot(-ls, uLampDir[i].xyz);
    float cut = uLampDir[i].w;
    float inside = smoothstep(cut - (1.0 - cut) * 0.6, cut + (1.0 - cut) * 0.5, cs);
    if (inside <= 0.0) continue;
    float face = clamp(dot(n, ls), 0.0, 1.0);
    float gl = pow(clamp(dot(n, normalize(ls + v)), 0.0, 1.0), 60.0);
    float reach = 1.0 / (1.0 + ds * ds * 1.6e-6);
    col += vec3(1.0, 0.95, 0.84) * inside * reach * (face * 1.5 + gl * 3.0);
  }

  // Fires, bursts and gun flashes: the pool of light each throws on the water
  // round it, and the broken road of it that comes down the sea to the eye.
  if (uGlowAt[0].w > 0.0)
  for (int i = 0; i < 4; i++) {
    float cd = uGlowAt[i].w;
    if (cd <= 0.0) break;
    vec3 Lg = uGlowAt[i].xyz - vWorld;
    // (A fire is some metres across, so near it the light goes no higher.)
    float d2 = dot(Lg, Lg) + 40.0, dg = sqrt(d2);
    float e = cd / d2;
    if (e < 0.0004) continue;
    Lg /= dg;
    vec3 hg = normalize(Lg + v);
    vec2 zg = -hg.xz / max(hg.y, 0.05) - S;
    // Its own breadth spreads the road as well as the ripples do.
    float sg = rough + 0.0025 + 16.0 / d2;
    float road = exp(-dot(zg, zg) / sg) / (3.14159 * sg);
    float fg = 0.02 + 0.98 * pow(1.0 - max(dot(hg, v), 0.0), 5.0);
    float face = max(dot(n, Lg), 0.0) * 0.8 + 0.12;
    vec3 on = mix(body * 0.5 + vec3(0.008, 0.014, 0.014), vec3(0.62), clamp(white01 + bm.x * 0.5, 0.0, 1.0));
    vec3 got = uGlowCol[i] * e;
    // Bright as it likes at the source, but the sea stays the sea.
    vec3 add = got * (min(road * fg / (4.0 * max(ndv, 0.14)), 12.0) * smoothstep(-0.01, 0.02, Lg.y) + on * face * 0.32);
    col += add / (1.0 + dot(add, vec3(0.16)));
  }
  col += (sky * fres + body * 0.6 + white * white01 * 0.5) * uFlash * 0.55;

  // The light of an atomic burst: a road of it down the water to the eye, and
  // a warmth on everything that faces it.
  if (uNukeAt.w > 0.0) {
    vec3 Ln = uNukeAt.xyz - vWorld;
    float dn = length(Ln);
    Ln /= max(dn, 1.0);
    vec3 hn = normalize(Ln + v);
    vec2 zn = -hn.xz / max(hn.y, 0.05) - S;
    float sn = rough * 1.3 + 0.004;
    float road = exp(-dot(zn, zn) / sn) / (3.14159 * sn);
    float fn = 0.02 + 0.98 * pow(1.0 - max(dot(hn, v), 0.0), 5.0);
    float fall = uNukeAt.w / (1.0 + dn * dn * 1.1e-7);
    col += uNukeTint * fall * (min(road * fn * 1.6, 2.5) + mix(vec3(0.03, 0.045, 0.045), white, clamp(white01 + bm.x * 0.5, 0.0, 1.0)) * (0.25 + 0.75 * max(dot(n, Ln), 0.0)) * 0.6);
  }

  // A fog bank is not even: it lies in drifts, thicker here and thinner
  // there, and moves with the air. Varied over a kilometre or so, so the sea
  // goes into it patchily rather than at one ruled distance.
  float fogK = uFogPatch > 0.0
    ? mix(0.72, 1.3, ns(vWorld.xz * 0.0011 + vec2(uTime * 0.006, -uTime * 0.004), 0.0011)) : 1.0;
  float fogT = dcam * uFogDensity * fogK;
  float fog = 1.0 - exp(-fogT * fogT);
  // And wherever the last of the sea is, it is haze by then: from up among the
  // aeroplanes its rim would stand against the sky as a curve.
  fog = max(fog, smoothstep(0.50, 0.96, dcam / uRim));
  // From low down the far sea is all in the last hair's breadth under the sky.
  // There is more air before it the flatter it is looked along, so it pales
  // into the horizon over half a degree or so and not at a ruled line.
  float flat01 = max(cameraPosition.y - vWorld.y, 0.0) / dcam;
  fog = max(fog, 0.72 * exp(-flat01 * 85.0) * smoothstep(900.0, 3500.0, dcam));
  // What it goes into is what the sky is there: warm under a low sun.
  float mu = max(dot(-v, uSkySun), 0.0), mu4 = mu * mu * mu * mu;
  float toward = dot(normalize(-v.xz), normalize(uSkySun.xz + 1e-4)) * 0.5 + 0.5;
  vec3 far1 = uFogColor + uSkyGlow * (mu4 * mu * (0.05 + 0.30 * uSkyLow) + uSkyLow * toward * toward * toward * 0.30 + pow(mu, 60.0) * 0.22);
  col = mix(col, far1, clamp(fog, 0.0, 1.0));

  // Seen from underneath, the surface is not the opaque sheet it is from above:
  // looking steeply up it is a window onto the sky, and towards the horizontal
  // it turns into a mirror.
  // Water bends the light: the whole sky is squeezed into a window overhead
  // (Snell's, 97 degrees across), and outside it the surface throws back the
  // water below. The waves break up the window's edge.
  float alpha = 1.0;
  if (uUnder > 0.0) {
    float up = max(dot(-v, n), 0.0);
    float k = 1.0 - 1.7956 * (1.0 - up * up);
    float soft = 0.05 + sig * 0.7;
    float open = smoothstep(-soft, soft, k);
    vec3 out1 = normalize(-v * 1.34 + n * (sqrt(max(k, 0.0)) - 1.34 * up));
    float oe = max(out1.y, 0.0);
    vec3 over = mix(mix(uFogColor, uSkyTint, clamp(oe * 4.0, 0.0, 1.0)), uZenith, smoothstep(0.3, 1.0, oe) * 0.6);
    float os = max(dot(out1, l), 0.0);
    over = over * 1.5 + uLightColor * uSeaB.w * (pow(os, 500.0) * 12.0 + pow(os, 40.0) * 1.1 + pow(os, 6.0) * 0.18);
    vec3 below = seaGlow(reflect(-v, -n), 0.0, 1e5);
    col = mix(below, over, open);
    // Foam from under it is a cloud of bubbles against the light.
    col = mix(col, uSeaA.rgb * 3.0 + white * 0.12, clamp(white01 * 0.75 + bubbles * 0.35, 0.0, 0.85));
    // What stands over the water shows through the window, and only there.
    alpha = 1.0 - 0.35 * open;
  }

  gl_FragColor = vec4(col, alpha);
  #include <tonemapping_fragment>
  #include <colorspace_fragment>
  if (uUnder > 0.0 && uSeaA.w > 0.0) gl_FragColor.rgb = seaVeil(gl_FragColor.rgb, vWorld - cameraPosition, 1.0);
}
`;


// The colour of the water itself, and of the sky it is reflecting.
//
// Open ocean is not blue the way a swimming pool is. Looking down into it you
// see a dark slate with a little green in it -- deep water swallows nearly
// everything -- and what makes it read as blue at all is the sky lying on it
// at a glancing angle. These used to be a bright cerulean body under a
// saturated sky tint, and the sea came out the colour of a poster. The steel of
// a wartime film: grey-green in the water, grey in the sky, and the light on
// the shoulders of the waves doing the rest.
export const OCEAN_PRESETS = {
  night: {
    deep: 0x050c11, shallow: 0x12272c, sky: 0x15293b, zenith: 0x081321,
    light: 0xcfe1f8, specular: 1.0, amp: 2.9, fog: 0.00005, fogColor: 0x0b1a2b,
    lightDir: new THREE.Vector3(0.35, 0.42, -1).normalize(),
  },
  dawn: {
    deep: 0x0a151b, shallow: 0x1f383c, sky: 0x77695f, zenith: 0x2a3644,
    light: 0xe8c39c, specular: 0.9, amp: 2.6, fog: 0.000045, fogColor: 0x5b544f,
    lightDir: new THREE.Vector3(0.75, 0.18, -0.6).normalize(),
  },
  dusk: {
    deep: 0x0a161c, shallow: 0x203a40, sky: 0x665b5c, zenith: 0x272d3c,
    light: 0xe3cdb4, specular: 0.85, amp: 3.2, fog: 0.00005, fogColor: 0x4a4346,
    lightDir: new THREE.Vector3(-0.6, 0.25, -1).normalize(),
  },
  day: {
    deep: 0x08222f, shallow: 0x24535c, sky: 0x82949f, zenith: 0x426078,
    light: 0xe9e7e1, specular: 0.7, amp: 2.4, fog: 0.00004, fogColor: 0x848f96,
    lightDir: new THREE.Vector3(0.4, 0.75, -0.5).normalize(),
  },
};

/**
 * The fan of water in front of the eye: rings by spokes, a bare lattice of
 * numbers (which ring, 0 to 1, and which spoke, -1 to 1) that the vertex stage
 * lays out on the sea over whatever the camera can see (see Ocean.aim).
 *
 * It used to be a disc all the way round, and five triangles in six of it were
 * behind the camera or off to the side. The same number of them, put where the
 * eye is looking, is a mesh several times as fine.
 */
function fanGeometry(rings, sectors) {
  const pos = new Float32Array((rings + 1) * (sectors + 1) * 3);
  let o = 0;
  for (let i = 0; i <= rings; i++) {
    for (let j = 0; j <= sectors; j++) {
      pos[o++] = i / rings;
      pos[o++] = (j / sectors) * 2 - 1;
      pos[o++] = 0;
    }
  }
  const idx = [];
  const at = (i, j) => i * (sectors + 1) + j;
  for (let i = 0; i < rings; i++) {
    for (let j = 0; j < sectors; j++) {
      const p = at(i, j), r = at(i, j + 1), c = at(i + 1, j + 1), d = at(i + 1, j);
      // The first ring is the one point under the eye.
      if (i > 0) idx.push(p, c, r);
      idx.push(p, d, c);
    }
  }
  const geo = new THREE.BufferGeometry();
  geo.setAttribute('position', new THREE.BufferAttribute(pos, 3));
  geo.setIndex(idx);
  // Wherever the eye is, there it is: it is never off-screen.
  geo.boundingSphere = new THREE.Sphere(new THREE.Vector3(), 1e6);
  return geo;
}

const AIM = { c: new THREE.Vector3(), d: new THREE.Vector3(), q: new THREE.Vector3(), s: new THREE.Vector2() };

/**
 * How much of the sea a camera can see: which way it faces (`yaw`), how far
 * either side of that its picture reaches (`half`, all the way round when it is
 * looking down or up steeply enough to have the point under or over it in
 * view), and how near the nearest water in the picture is.
 */
export function fanOf(camera, height) {
  const { c, d, q } = AIM;
  const m = camera.matrixWorld.elements;
  const ty = 1 / camera.projectionMatrix.elements[5];
  const tx = 1 / camera.projectionMatrix.elements[0];
  let fx = -m[8], fz = -m[10];
  // Looking straight down, her up is the way she faces.
  if (Math.hypot(fx, fz) < 1e-3) { fx = m[4]; fz = m[6]; }
  const yaw = Math.atan2(fx, fz);
  let half = 0, steep = 0;
  // The point straight down (or up), in the camera's own frame: in the picture
  // if it is in front of her and inside the frame. A little over, for the edge.
  for (const s of [-1, 1]) {
    const x = m[1] * s, y = m[5] * s, z = m[9] * s;
    if (-z > 1e-4 && Math.abs(x / -z) < tx * 1.08 && Math.abs(y / -z) < ty * 1.08) half = Math.PI;
  }
  for (const [sx, sy] of [[-1, -1], [1, -1], [-1, 1], [1, 1], [0, -1], [0, 1]]) {
    const x = m[0] * sx * tx + m[4] * sy * ty - m[8];
    const y = m[1] * sx * tx + m[5] * sy * ty - m[9];
    const z = m[2] * sx * tx + m[6] * sy * ty - m[10];
    let a = Math.atan2(x, z) - yaw;
    a = Math.abs(a - Math.round(a / (2 * Math.PI)) * 2 * Math.PI);
    half = Math.max(half, a);
    steep = Math.max(steep, -y / Math.max(Math.hypot(x, z), 1e-4));
  }
  const near = half >= Math.PI || steep <= 1e-4 ? 0 : height / steep;
  return { yaw, half: Math.min(Math.PI, half + 0.04), near: steep <= 1e-4 ? Math.max(0, height) : near };
}

/** A single transparent texel, for a sea nobody has sailed on yet. */
const BLANK = new THREE.DataTexture(new Uint8Array(4), 1, 1);
BLANK.needsUpdate = true;

/**
 * The plans of the hulls the sea is being told about: a row of stations for
 * each slot, in half floats so they can be read between stations. Empty until
 * something binds hulls to it -- see breakers.js.
 */
function hullPlanTexture() {
  const tex = new THREE.DataTexture(new Uint16Array(HULL_STATIONS * MAX_HULLS * 2 * 4),
    HULL_STATIONS, MAX_HULLS * 2, THREE.RGBAFormat, THREE.HalfFloatType);
  tex.magFilter = tex.minFilter = THREE.LinearFilter;
  tex.wrapS = tex.wrapT = THREE.ClampToEdgeWrapping;
  tex.generateMipmaps = false;
  tex.needsUpdate = true;
  return tex;
}

export class Ocean {
  /**
   * @param size    how far across the sea is, for the camera that has no far
   *                plane further out than that.
   * @param detail  triangles to spend on it.
   * @param lite    potato mode: two patches of wind sea, not three
   */
  constructor(preset = 'night', size = 26000, detail = 260, { lite = false } = {}) {
    const p = OCEAN_PRESETS[preset] || OCEAN_PRESETS.night;
    this.preset = p;

    this.rings = Math.max(64, Math.round(Math.min(detail * 0.74, 110 + detail * 0.32)));
    this.sectors = Math.max(64, Math.round(Math.min(detail * 0.72, 100 + detail * 0.3)));
    this.size = size;
    // How far out it is drawn. Whoever hangs a sky dome round it says how far
    // off that stands: the sea goes just to it, and is haze by then.
    this.reach = size;
    const geo = fanGeometry(this.rings, this.sectors);
    // The wind sea (seafft.js). A finer one, in bigger patches, where there is
    // the machine for it.
    this.fft = new SeaFFT({
      n: detail >= 500 ? 256 : 128, count: lite ? 2 : 3, anisotropy: detail >= 500 ? 8 : 1,
    });
    const sizes = this.fft.cascades.map((c) => c.size);

    // The wave train, precomputed into the form the shader wants.
    const wave = [];
    const waveB = [];
    const draw = waveDraw(waveScales(0));
    for (const [i, w] of WAVES.entries()) {
      const k = (Math.PI * 2) / w.len;
      const len = Math.hypot(w.dir[0], w.dir[1]);
      wave.push(new THREE.Vector4(w.dir[0] / len, w.dir[1] / len, k, w.amp));
      waveB.push(new THREE.Vector3(Math.sqrt(G * k), draw[i], w.phase || 0));
    }

    this.hullPlan = hullPlanTexture();
    this.material = new THREE.ShaderMaterial({
      vertexShader: VERT,
      fragmentShader: FRAG,
      defines: lite ? { SEA_PATCHES: 2, OCEAN_LITE: '' }
        : detail >= 500 ? { SEA_PATCHES: 3, SEA_CRISP: '' } : detail <= 150 ? { SEA_PATCHES: 3, SEA_LIGHT: '' } : { SEA_PATCHES: 3 },
      uniforms: {
        // The hulls the sea has to keep out of. None until something says
        // there are; see breakers.js.
        uHullCount: { value: 0 },
        uHullInv: { value: Array.from({ length: MAX_HULLS }, () => new THREE.Matrix4()) },
        uHullAt: { value: Array.from({ length: MAX_HULLS }, () => new THREE.Vector4()) },
        uHullDim: { value: Array.from({ length: MAX_HULLS }, () => new THREE.Vector4(0, 1, 1, 1)) },
        uHullPlan: { value: this.hullPlan },
        uHullWay: { value: Array.from({ length: MAX_HULLS }, () => new THREE.Vector4(0, 1, 0, 10)) },
        uHoldLeak: { value: 0.6 },
        uTime: { value: 0 },
        uAmp: { value: p.amp },
        uCrest: { value: p.amp },
        uSteep: { value: 1 },
        uSwellRms: { value: 1 },
        uChop: { value: 1 },
        uFade: { value: size * 0.34 },
        uFan: { value: new THREE.Vector4(0, 0, 0, Math.PI) },
        uRing: { value: new THREE.Vector3(2, Math.log(size / 4), this.rings) },
        uSectors: { value: this.sectors },
        // The wind sea's maps, flat until the first of them is drawn.
        uNoise: { value: CALM },
        // The cloud in it, once there is a sky (see cloudsky.js).
        uClouds: { value: CALM },
        uCloudK: { value: new THREE.Vector4() },
        uPatch: { value: new THREE.Vector4(sizes[0], sizes[1], sizes[2] || 1, this.fft.n) },
        uLift0: { value: CALM },
        uLift1: { value: CALM },
        uSlope0: { value: CALM },
        uSlope1: { value: CALM },
        uSlope2: { value: CALM },
        uLiftK: { value: 1 },
        uCaps: { value: 1 },
        uBreak: { value: 0 },
        uStreaks: { value: 0 },
        uRipple: { value: 0.02 },
        uWindDir: { value: new THREE.Vector2(SEA_WIND[0], SEA_WIND[1]) },
        uWave: { value: wave },
        uWaveB: { value: waveB },
        uDeep: { value: new THREE.Color(p.deep) },
        uShallow: { value: new THREE.Color(p.shallow) },
        uSkyTint: { value: new THREE.Color(p.sky) },
        uZenith: { value: new THREE.Color(p.zenith) },
        // The sky's glow round the sun along the horizon (dressSky in cloudsky.js hands its own over).
        uSkySun: { value: new THREE.Vector3(0, 1, 0) },
        uSkyGlow: { value: new THREE.Color(0, 0, 0) },
        uSkyLow: { value: 0 },
        uLightDir: { value: p.lightDir.clone() },
        uLightColor: { value: new THREE.Color(p.light) },
        uSpecular: { value: p.specular },
        uUltraSun: { value: 1 },
        uFogDensity: { value: p.fog },
        uFogPatch: { value: 0 },
        uRim: { value: size },
        uLampPos: { value: [0, 1, 2].map(() => new THREE.Vector4(0, 0, 0, 0)) },
        uLampDir: { value: [0, 1, 2].map(() => new THREE.Vector4(0, 0, 1, 1)) },
        uGlowAt: { value: [0, 1, 2, 3].map(() => new THREE.Vector4(0, 0, 0, 0)) },
        uGlowCol: { value: [0, 1, 2, 3].map(() => new THREE.Color(1, 0.6, 0.3)) },
        uRain: { value: 0 },
        uFlash: { value: 0 },
        uNukeAt: { value: new THREE.Vector4(0, 0, 0, 0) },
        uNukeTint: { value: new THREE.Color(1, 0.5, 0.2) },
        uFogColor: { value: new THREE.Color(p.fogColor) },
        // The ships and the land in it, where that is drawn (mirror.js).
        uMirror: { value: null },
        uMirrorVP: { value: new THREE.Matrix4() },
        uMirrorK: { value: 0 },
        uGlare: { value: new THREE.Vector2(300, 1400) },
        uGlareSize: { value: 1600 },
        uStreak: { value: 0 },
        uUnder: { value: 0 },
        uShoreNear: { value: BLANK },
        uShoreFar: { value: BLANK },
        uShoreAt: { value: new THREE.Vector4(1e9, 1e9, 1, 0) },
        uShoreFarAt: { value: new THREE.Vector4(0, 0, 1, 0) },
        uTropic: { value: 1 },
        ...SEA_UNIFORMS,
        // The wake map. Empty until a WakeField binds itself to these, and
        // harmless empty: a blank map is water nobody has been through.
        uWakeNear: { value: BLANK },
        uWakeFar: { value: BLANK },
        uWakeFine: { value: BLANK },
        uWakeFineAt: { value: new THREE.Vector4(0, 0, 0, 1) },
        // The oil map. Empty, and switched off by the w of uOilAt, until an
        // OilField binds itself to these -- see oil.js.
        uOilMap: { value: BLANK },
        uOilBlank: { value: BLANK },
        uOilAt: { value: new THREE.Vector4(0, 0, 2048, 0) },
        uWakeNearAt: { value: new THREE.Vector4(0, 0, 512, 0) },
        uWakeFarAt: { value: new THREE.Vector4(0, 0, 6144, 0) },
        uWakeScale: { value: 5 },
        uWakeStep: { value: 1 },
        // Atomic bursts on the sea: see BURST_GLSL.
        uBurst: { value: Array.from({ length: MAX_BURSTS }, () => new THREE.Vector4()) },
        uBurstN: { value: 0 },
      },
    });
    this.mesh = new THREE.Mesh(geo, this.material);
    this.mesh.renderOrder = -1;
    this.mesh.frustumCulled = false;
    // Laid out afresh for whichever camera is about to draw it.
    this.mesh.onBeforeRender = (renderer, scene, camera) => this.aim(camera);
  }

  /** Lay the fan out over what this camera can see of the sea. */
  aim(camera) {
    if (!camera.isPerspectiveCamera) return;
    const u = this.material.uniforms;
    const e = camera.matrixWorld.elements;
    const swell = 1.2 + u.uCrest.value * 1.6;
    const h = Math.max(0, Math.abs(e[13]) - swell);
    const { yaw, half: seen, near } = fanOf(camera, h);
    // An eye down among the crests (a periscope's): the swell carries the mesh a
    // few metres to and fro, so the fan starts that far behind the eye, or its
    // point stands in the picture as a gap in the sea.
    const low = h <= 0 && !u.uUnder.value && seen < Math.PI;
    const back = low ? 12 : 0, half = low ? Math.max(seen, 0.4) : seen;
    // The first ring a little inside the nearest water in the picture.
    // (From under it, overhead is in the picture as often as not.)
    const inner = u.uUnder.value ? 1.5 : Math.min(4000, Math.max(1.5, near * 0.55 - 6));
    const outer = Math.min(this.reach, camera.far * 0.999);
    u.uFan.value.set(e[12] - Math.sin(yaw) * back, e[14] - Math.cos(yaw) * back, yaw, half);
    u.uRing.value.set(inner, Math.log(outer / inner), this.rings);
    u.uRim.value = outer;
    this.material.uniformsNeedUpdate = true;
  }

  /**
   * Bring the wind sea up to this moment, once a frame, before anything is
   * drawn with it: it is drawn into pictures of its own (see seafft.js).
   */
  /**
   * The lights that fall on the water: whichever four of `lights` (point
   * lights, as Effects keeps them) do the most for what the eye is looking at.
   */
  lightBy(lights, camera) {
    const u = this.material.uniforms, best = this.glows || (this.glows = []);
    best.length = 0;
    const c = camera.position;
    for (const { light: l } of lights) {
      if (!(l.intensity > 1)) continue;
      const d = Math.hypot(l.position.x - c.x, l.position.y - c.y, l.position.z - c.z);
      if (d < 6000) best.push({ l, v: l.intensity / (400 + d) });
    }
    best.sort((a, b) => b.v - a.v);
    for (let i = 0; i < 4; i++) {
      const at = u.uGlowAt.value[i], b = best[i];
      if (!b) { at.w = 0; continue; }
      at.set(b.l.position.x, b.l.position.y, b.l.position.z, b.l.intensity);
      u.uGlowCol.value[i].copy(b.l.color);
    }
    best.length = 0;
  }

  prepare(renderer) {
    const u = this.material.uniforms;
    bakeSeaNoise(renderer);
    u.uNoise.value = seaNoise();
    this.fft.update(renderer, u.uTime.value);
    const { lift, slope } = this.fft;
    u.uLift0.value = lift[0];
    u.uLift1.value = lift[1];
    u.uSlope0.value = slope[0];
    u.uSlope1.value = slope[1];
    if (slope[2]) u.uSlope2.value = slope[2];
    u.uRipple.value = this.fft.rough;
  }

  dispose() {
    this.fft.dispose();
    this.hullPlan.dispose();
    this.mesh.geometry.dispose();
    this.material.dispose();
  }

  /** Put the moon/sun pool where the light actually comes from. */
  setGlare(x, z, size = 2200) {
    this.material.uniforms.uGlare.value.set(x, z);
    this.material.uniforms.uGlareSize.value = size;
  }

  /** Strength of a broken fire reflection over the glare pool; 0 turns it off. */
  setStreak(v) {
    this.material.uniforms.uStreak.value = v;
  }

  /** Switch the surface to how it looks from underneath it. */
  setUnder(on) {
    this.material.uniforms.uUnder.value = on ? 1 : 0;
    this.material.transparent = !!on;
    this.material.depthWrite = !on;
    this.material.side = on ? THREE.DoubleSide : THREE.FrontSide;
    this.material.needsUpdate = true;
    // Drawn after the hull, so the ship still occludes the water beyond her.
    this.mesh.renderOrder = on ? 1 : -1;
  }

  /**
   * How rough it is. `wx` is the weather out of shared/world.js: a storm
   * puts more height on every wave than the sea state does and builds the
   * short sea up further still, which is what comes aboard a ship.
   */
  setSeaState(state, wx = null) {
    const k = 0.4 + state * 0.28;
    const u = this.material.uniforms;
    u.uAmp.value = this.preset.amp * k * AMP_SCALE * (wx?.swell || 1);
    u.uSteep.value = wx?.steep || 1;
    this.short = wx?.short || 0;
    // In a storm a sea that stands over her deck comes over it nearly whole
    // -- onto the deck and against the superstructure -- rather than being
    // shaved off at her deck edge.
    if (u.uHoldLeak) u.uHoldLeak.value = this.short ? 0.95 : 0.6;
    const scale = waveScales(this.short);
    u.uWave.value.forEach((w, i) => { w.w = WAVES[i].amp * scale[i]; });
    if (u.uWaveB) { const draw = waveDraw(scale); u.uWaveB.value.forEach((w, i) => { w.y = draw[i]; }); }
    // The crests whiten at the same share of the sea's height whatever is
    // building it, and a storm's a little sooner: a gale is white all over.
    const was = Math.hypot(...WAVES.map((w) => w.amp));
    const now = Math.hypot(...WAVES.map((w, i) => w.amp * scale[i]));
    if (u.uSwellRms) u.uSwellRms.value = u.uAmp.value * now / Math.SQRT2;
    if (u.uCrest) u.uCrest.value = u.uAmp.value * (now / was) * (this.short ? 0.9 : 1);
    // The wind sea is whatever a wind that raised this swell would raise with
    // it, down to the ripples; and how much of it is breaking goes up with the
    // wind far faster than the waves do.
    const U = windOf(state, wx);
    this.fft?.setWind(U);
    u.uChop.value = 1.12;
    if (u.uCaps) u.uCaps.value = Math.min(1.5, Math.max(0, (U - 3.5) / 7));
    // The big seas break from a fresh gale up, and in a calm never.
    if (u.uBreak) u.uBreak.value = Math.min(1.25, Math.max(0, (U - 11) / 7));
    // Lanes of foam down the wind: none in any ordinary sea, and a gale's sea
    // streaked with them.
    if (u.uStreaks) u.uStreaks.value = Math.min(0.42, Math.max(0, (U - 14.5) * 0.06));
  }

  /**
   * An atomic burst on the sea at (x, z), set off at `t0` on the sea's own
   * clock: its wave is the water from here on, for the shader and for every
   * hull floated on it (see burstSwell). Gone again when it has run out.
   */
  addBurst(x, z, t0, k = 1) {
    const list = this.bursts || (this.bursts = []);
    list.push({ x, z, t0, k });
    if (list.length > MAX_BURSTS) list.shift();
    this.syncBursts();
  }

  syncBursts() {
    const list = this.bursts || [];
    const u = this.material.uniforms;
    const now = u.uTime.value;
    for (let i = list.length - 1; i >= 0; i--) {
      if (now - list[i].t0 > NUKE.life + 5) list.splice(i, 1);
    }
    list.forEach((b, i) => u.uBurst.value[i].set(b.x, b.z, b.t0, b.k || 1));
    u.uBurstN.value = list.length;
    if (this.terms) this.terms.bursts = list;
  }

  /** Run the sea on a clock of somebody else's -- the server's, in a battle. */
  setTime(t) {
    this.material.uniforms.uTime.value = t;
  }

  update(dt) {
    // On somebody else's clock when there is one -- the server's, in a battle,
    // which is what makes it the same sea the simulation is running.
    if (Number.isFinite(this.clock)) this.material.uniforms.uTime.value = this.clock;
    else this.material.uniforms.uTime.value += dt;
    if (this.bursts && this.bursts.length) this.syncBursts();
  }

  /**
   * The wave parameter that lands on a world point: feed this to `gerstner()`
   * in a vertex shader and the vertex comes out at (x, z) on the surface. What
   * rides the water is placed by where it is, not by where the water started.
   */
  paramAt(x, z, time = this.material.uniforms.uTime.value) {
    const s = this.sample(x, z, time);
    return { x: s.px, z: s.pz };
  }

  /**
   * Where the surface is at a world point, and which way it is tilted.
   *
   * This mirrors `gerstner()` in the vertex shader, so hulls ride the water the
   * screen is drawing; the two have to be changed together. Gerstner waves move
   * the surface sideways as well as up, so the sample point is walked back to
   * the parameter that lands on the point asked about — three passes is inside
   * a centimetre at these steepnesses.
   */
  sample(x, z, time = this.material.uniforms.uTime.value) {
    const u = this.material.uniforms;
    return seaSample(this.waveTerms(u.uAmp.value, u.uSteep.value), x, z, time);
  }

  /**
   * What each wave is, worked out once for the sea state rather than three
   * times a wave on every call. See shared/sea.js, which the server reads too.
   */
  waveTerms(amp, steep) {
    const c = this.terms;
    const short = this.short || 0;
    if (c && c.amp === amp && c.steep === steep && c.short === short) return c;
    this.terms = waveTerms(amp, steep, short);
    this.terms.bursts = this.bursts || [];
    return this.terms;
  }

  /**
   * How far below the mean the deepest trough this sea can make goes: every
   * wave in the train at the bottom of its own trough at once. Anything held
   * below this is under water whatever the surface is doing.
   */
  deepest() {
    const u = this.material.uniforms;
    const W = this.waveTerms(u.uAmp.value, u.uSteep.value);
    let d = 0;
    for (let i = 0; i < W.n; i++) d += W.a[i];
    return d;
  }

  /** Wave height at a world point. */
  heightAt(x, z, time = this.material.uniforms.uTime.value) {
    // The height alone: the same number, without the slope worked out to go
    // with it and thrown away. Thousands of these are asked for a frame.
    const u = this.material.uniforms;
    return seaSample(this.waveTerms(u.uAmp.value, u.uSteep.value), x, z, time, false).y;
  }

  /**
   * The attitude a hull of this length and beam takes on the sea here.
   *
   * Averaged over her whole waterplane rather than read off four corners of it.
   * That is what a hull actually does: she displaces the water under the whole
   * of her, so what lifts her is the mean level under her bottom, and a wave
   * much shorter than she is has a crest under one part of her and a trough
   * under another and lifts her not at all. Out of that one change comes both
   * halves of the behaviour -- a destroyer rides every wave because she is
   * shorter than most of them, and a carrier goes through the short ones and
   * lifts only to the long swell.
   *
   * It has to be the mean and not a fraction of a sample, because the number is
   * a water level: draw her at some damped fraction of it and the sea leaves
   * her, which puts her screws in the air at the bottom of every trough.
   */
  attitude(x, z, heading, length, beam, time = this.material.uniforms.uTime.value) {
    const u = this.material.uniforms;
    return seaAttitude(this.waveTerms(u.uAmp.value, u.uSteep.value),
      x, z, heading, length, beam, time);
  }

}
