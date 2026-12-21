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
// The mesh is a disc carried under the camera with its rings spaced
// geometrically: a couple of metres across at the bow, kilometres at the
// horizon. A uniform grid over twenty kilometres cannot carry a wave shorter
// than a hundred metres however many triangles are spent on it, and spends
// nearly all of them on water too far away to see.
//
// The detail below the mesh — the chop, the ripples, the cat's paws — is
// carried by the fragment stage as normals off six octaves of scrolling noise
// with analytic derivatives, faded out with range so the horizon stays smooth
// instead of boiling.

import * as THREE from '../../../vendor/three.module.js';
import { NUKE, MAX_BURSTS } from '../../../shared/nuke.js';
import {
  WAVES, AMP_SCALE, waveTerms, waveScales, seaSample, seaAttitude,
} from '../../../shared/sea.js';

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

const int NWAVE = ${WAVES.length};
uniform vec4 uWave[NWAVE];      // xy = direction, z = wavenumber, w = amplitude
uniform vec3 uWaveB[NWAVE];     // x = angular speed, y = steepness, z = starting phase

vec3 gerstner(vec2 p, out vec3 nrm, out float fold) {
  vec3 disp = vec3(0.0);
  // Partial derivatives of the displaced position, accumulated as we go.
  vec3 ddx = vec3(1.0, 0.0, 0.0);
  vec3 ddz = vec3(0.0, 0.0, 1.0);
  for (int i = 0; i < NWAVE; i++) {
    vec2 d = uWave[i].xy;
    float k = uWave[i].z;
    float a = uWave[i].w * uAmp;
    float w = uWaveB[i].x;
    float q = uWaveB[i].y * uSteep / max(k * a * float(NWAVE), 1e-4);
    float ph = k * dot(d, p) - w * uTime + uWaveB[i].z;
    float c = cos(ph);
    float s = sin(ph);
    disp += vec3(q * a * d.x * c, a * s, q * a * d.y * c);
    float wa = k * a;
    ddx += vec3(-q * wa * d.x * d.x * s, wa * d.x * c, -q * wa * d.x * d.y * s);
    ddz += vec3(-q * wa * d.x * d.y * s, wa * d.y * c, -q * wa * d.y * d.y * s);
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
uniform vec4 uWakeNearAt;    // xy centre, z half-extent
uniform vec4 uWakeFarAt;
uniform float uWakeScale;    // metres of lift one channel stands for
uniform float uWakeStep;     // one near texel, in metres

vec4 wakeAt(vec2 p) {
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
  return mix(far, near, 1.0 - smoothstep(0.80, 0.96, en));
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
vec4 wakeNear(vec2 p) {
  vec2 un = vec2(p.x - uWakeNearAt.x, uWakeNearAt.y - p.y) / uWakeNearAt.z * 0.5 + 0.5;
  float en = max(abs(un.x - 0.5), abs(un.y - 0.5)) * 2.0;
  return texture2D(uWakeNear, un) * (1.0 - smoothstep(0.86, 0.99, en));
}
float wakeLift(vec2 p) {
  vec4 w = wakeNear(p);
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
 * instead (see breakers.js). Where it is being held off her, it is white.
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

const VERT = /* glsl */`
uniform float uFade;        // how far out the short waves are given up
varying vec3 vWorld;
varying vec3 vNormal;
varying float vCrest;
varying float vFold;
varying float vDist;
varying float vWake;
varying float vHeld;
${WAVE_GLSL}
${BURST_GLSL}
${WAKE_GLSL}
${HULL_GLSL}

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

void main() {
  vec4 wp = modelMatrix * vec4(position, 1.0);
  vec3 nrm;
  float fold;
  vec3 d = gerstner(wp.xz, nrm, fold);
  // The rings are spaced geometrically, so past a few kilometres a wave is
  // shorter than the triangle carrying it. Rather than let it alias, hand it
  // over to the fragment stage: the water flattens with range, which is what
  // it does anyway.
  float far = length(wp.xyz - cameraPosition);
  float keep = 1.0 - smoothstep(uFade * 0.35, uFade, far);
  wp.xyz += d * keep;
  // And the wall of water off an atomic burst, which is not a short wave and
  // is carried as far out as the sea is drawn at all.
  vec3 bl = uBurstN > 0.0 ? burstLift(wp.xz) : vec3(0.0);
  float bkeep = 1.0 - smoothstep(uFade * 0.9, uFade * 1.4, far);
  wp.y += bl.x * bkeep;
  // And the wake, which is the water and not something laid on it. Displaced
  // here, in the same stage and on the same vertex as the swell: a ship's bow
  // wave is a lump in the sea, and this is where it is put there.
  //
  // Only as far out as the mesh can carry it. The disc's rings are spaced
  // geometrically, so a few kilometres away a triangle is longer than the
  // whole bow wave and displacing it would draw a spike; out there the wake is
  // carried by the shading alone, which is what it looks like at that range
  // anyway.
  float wkeep = 1.0 - smoothstep(uFade * 0.10, uFade * 0.30, far);
  wp.y += wakeLift(wp.xz) * wkeep;
  vWake = wkeep;
  // And last, the hulls: everything above has decided where this water wants
  // to be, and a ship's side is where it cannot go.
  vec3 hp = wp.xyz;
  vHeld = holdOff(hp);
  wp.xyz = hp;
  vWorld = wp.xyz;
  vec3 sn = normalize(mix(vec3(0.0, 1.0, 0.0), nrm, keep));
  vNormal = normalize(sn / max(sn.y, 0.2) - vec3(bl.y, 0.0, bl.z) * bkeep);
  vCrest = d.y;
  vFold = fold;
  vDist = far;
  gl_Position = projectionMatrix * viewMatrix * wp;
}
`;

const FRAG = /* glsl */`
uniform float uTime;
uniform vec3 uDeep;
uniform vec3 uShallow;
uniform vec3 uSkyTint;
uniform vec3 uLightDir;
uniform vec3 uLightColor;
uniform float uAmp;
uniform float uFade;
uniform vec4 uWave[${WAVES.length}];
uniform vec3 uWaveB[${WAVES.length}];
// What counts as a crest's height: the sea's own, which in a storm is not
// uAmp -- the short sea is built up on top of it. See setSeaState.
uniform float uCrest;
uniform float uSpecular;
uniform float uUltraSun;   // Ultra Graphics: how bright the sun's own glitter is (low for the moon)
#ifdef ULTRA
uniform samplerCube uSkyCube; // the Ultra sky itself, clouds and all (see scene.js)
#endif
uniform float uFogDensity;
uniform vec3 uFogColor;
uniform float uFogPatch;
// The searchlights nearest the eye: where each lamp is (w on or off), and
// the way it faces (w the cosine of its edge). See render/searchlights.js.
uniform vec4 uLampPos[3];
uniform vec4 uLampDir[3];
uniform vec2 uGlare;
uniform float uGlareSize;
uniform float uStreak;
uniform float uUnder;
uniform float uChop;
// How much of the surface a hard wind has streaked with foam, and which way
// it is blowing. See setSeaState.
varying vec3 vWorld;
varying vec3 vNormal;
varying float vCrest;
varying float vFold;
varying float vDist;
varying float vWake;
varying float vHeld;
uniform vec4 uBurst[${MAX_BURSTS}];
uniform float uBurstN;
float nkWaveR(float age, float k) { return ${F(NUKE.waveReach)} * k * (1.0 - exp(-age / ${F(NUKE.waveTau)})); }
float nkShockR(float age, float k) { return ${F(NUKE.reach)} * k * (1.0 - exp(-age / ${F(NUKE.tau)})); }
// How much more water a burst of scale k throws up than the B-29's bomb:
// waveHeight in shared/nuke.js, the square up to it and less past it.
float nkGrow(float k) { return k <= 1.0 ? k * k : pow(k, 1.5); }
// (Further down; wanted here.)
float onoise(vec2 p);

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
    vec2 warp = vec2(onoise(lp * 0.011 + age * 0.006), onoise(lp * 0.011 + 5.3 - age * 0.007)) - 0.5;
    vec2 qw = lp + warp * 46.0;
    float n1 = onoise(qw * 0.052 + vec2(age * 0.02, -age * 0.013));
    float n2 = onoise(qw * 0.19 - age * 0.03);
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
// w: the white water against her plating itself, laid along her real
// waterline wherever she is in the sea and making way, so the wake meets her
// side and her transom with no gap whatever her lines and the wake's own
// idea of her shape make of it.
vec4 hullWake(vec3 p) {
  vec4 o = vec4(0.0, 0.0, 1.0, 0.0);
  for (int i = 0; i < MAX_HULLS; i++) {
    if (float(i) >= uHullCount) break;
    vec4 at = uHullAt[i];
    vec2 dc = p.xz - at.xy;
    if (at.w <= 0.0 || dot(dc, dc) > at.z) continue;
    vec3 lp = (uHullInv[i] * vec4(p, 1.0)).xyz;
    vec4 dim = uHullDim[i];
    vec4 way = uHullWay[i];
    vec4 pl = hullPlan(i, lp.z, dim);
    vec4 wt = hullWet(i, lp.z, dim);
    // Whether she is in the sea is read a little inside her waterline's ends:
    // past them is her counter and the flare over her stem, which stand clear
    // of the water even at rest, and the water astern of her transom is hers
    // as long as the body of her stern is down in it.
    float wm = (way.y - way.x) * 0.04;
    float under = hullWet(i, clamp(lp.z, way.x + wm, way.y - wm), dim).g;
    float B = max(way.w, 2.0);
    float s = smoothstep(0.0, 1.0, at.w);
    // From her waterline, in plan.
    vec2 ow = vec2(max(abs(lp.x) - wt.r, 0.0),
                   max(max(way.x - lp.z, lp.z - way.y), 0.0));
    float offW = length(ow);
    float inside = 1.0 - smoothstep(0.0, 0.35, offW);
    float off = hullOff(lp, pl, dim);
    float drowned = smoothstep(-0.1, 0.9, lp.y - pl.g) * (1.0 - smoothstep(2.0, 4.0 + pl.b * 1.5, off));
    o.xy = max(o.xy, vec2(inside, max(inside, drowned)) * s);
    // In the sea here, or clear of it.
    float wet = smoothstep(under - 0.5, under + 0.4, lp.y);
    float close = 1.0 - smoothstep(B * 0.25, B * 0.7, offW);
    o.z = min(o.z, mix(1.0, wet, close * s));
    // Against her side. Wider at her bow, where she throws the sea off, than
    // aft; and under her counter the boil of her screws.
    float along = clamp((lp.z - way.x) / max(way.y - way.x, 1.0), 0.0, 1.0);
    float band = (0.8 + 0.07 * B) * mix(1.0, 1.7, smoothstep(0.55, 1.0, along))
               * (lp.z < way.x ? 1.5 : 1.0);
    float drive = smoothstep(0.8, 6.0, way.z);
    float hug = (1.0 - smoothstep(band * 0.3, band, offW)) * mix(0.7, 1.0, along)
              * drive * wet * s * (1.0 - drowned);
    o.w = max(o.w, hug);
  }
  return o;
}

float hash21(vec2 p) {
  p = fract(p * vec2(123.34, 456.21));
  p += dot(p, p + 45.32);
  return fract(p.x * p.y);
}

// Value noise with its gradient, so the chop can be turned into a normal
// without sampling the field four times over.
//
// The lattice is wrapped before it is hashed. A battlefield runs out to thirty
// kilometres, and the finest octave of the chop is a metre a cell, so the cell
// numbers reach the tens of thousands -- and a hash that multiplies those by
// a few hundred has run out of float before it takes the fraction, so the
// ripples far from the middle of the map came out as flat blocks. Wrapped,
// the pattern repeats every few hundred cells, which no eye will ever find.
vec2 wrapCell(vec2 i) { return mod(i, 289.0); }
vec3 dnoise(vec2 p) {
  vec2 i = floor(p), f = fract(p);
  vec2 u = f * f * (3.0 - 2.0 * f);
  vec2 du = 6.0 * f * (1.0 - f);
  float a = hash21(wrapCell(i));
  float b = hash21(wrapCell(i + vec2(1.0, 0.0)));
  float c = hash21(wrapCell(i + vec2(0.0, 1.0)));
  float d = hash21(wrapCell(i + vec2(1.0, 1.0)));
  float k1 = b - a, k2 = c - a, k3 = a - b - c + d;
  return vec3(a + k1 * u.x + k2 * u.y + k3 * u.x * u.y,
              du.x * (k1 + k3 * u.y),
              du.y * (k2 + k3 * u.x));
}

// Four octaves; the lightweight sea (potato mode) gets by on two, with the
// two it leaves out stood in for by their average, so every threshold laid on
// it cuts at the same level it does on the full one.
#ifdef OCEAN_LITE
float onoise(vec2 p) {
  return 0.5 * dnoise(p).x + 0.25 * dnoise(p * 2.11).x + 0.09375;
}
#else
float onoise(vec2 p) {
  float v = 0.0, a = 0.5;
  for (int i = 0; i < 4; i++) { v += a * dnoise(p).x; p *= 2.11; a *= 0.5; }
  return v;
}
#endif

void main() {
  if (uHullCount > 0.0 && inHull(vWorld)) discard;
  vec3 n = normalize(vNormal);
  // Where the sea is being held off a hull it is not the wave it was: the
  // crest has been stopped against her side and lies flatter.
  n = normalize(mix(n, vec3(0.0, 1.0, 0.0), vHeld * 0.3));
  vec3 toEye = cameraPosition - vWorld;
  float dcam = length(toEye);
  // ---- wave groups --------------------------------------------------------
  // A real swell is not an endless corrugation: it comes in groups, a few
  // big crests together and then a stretch of lower ones, and the groups
  // travel at half the speed of the crests -- so each crest grows as it comes
  // up through a group and dies away at the front of it. Seen from a height
  // that is what makes a sea look like a sea; without it the long waves lay
  // the same parallel bands from one horizon to the other. Done here, in the
  // light, for the five longest trains: each gets a slow patchwork of strong
  // and weak a few of its own wavelengths across, carried along its heading
  // at its group speed, and its slope is lent or taken back by that. The
  // water's shape (and what the ships ride) is the wave train itself.
  //
  // Only where it can be seen. From a height, or a couple of kilometres out,
  // the swell's own light is all but given up (see "seen from a height"
  // below), and the groups that shade it are given up with it rather than
  // worked out for every pixel to the horizon and then multiplied away.
  float hgt = max(cameraPosition.y, 0.0);
  float aloft = max(smoothstep(120.0, 900.0, hgt) * smoothstep(150.0, 900.0, dcam),
                    smoothstep(700.0, 2600.0, dcam) * 0.95);
  float keepF = (1.0 - smoothstep(uFade * 0.35, uFade, dcam))
              * smoothstep(0.17, 0.32, 1.0 - 0.88 * aloft);
  if (keepF > 0.0) {
    vec3 sl = n / max(n.y, 0.2);
    vec2 gp = vWorld.xz;
    for (int i = 0; i < 5; i++) {
      vec2 d = uWave[i].xy;
      float k = uWave[i].z;
      float a = uWave[i].w * uAmp;
      float cg = 0.5 * uWaveB[i].x / k;
      vec2 side = vec2(-d.y, d.x);
      // Longer along the crests than across them, as groups are.
      vec2 g = vec2(dot(gp, d) - cg * uTime, dot(gp, side) * 0.45) * k / 24.0;
      // Two octaves: a patchwork this slow has nothing in the finer two
      // worth the eight lookups they cost a pixel. Their mean stands in.
      vec2 gi = g + float(i) * 7.13;
      float gn = 0.5 * dnoise(gi).x + 0.25 * dnoise(gi * 2.11).x + 0.09375;
      float env = mix(0.2, 1.75, smoothstep(0.18, 0.78, gn));
      float c = cos(k * dot(d, gp) - uWaveB[i].x * uTime + uWaveB[i].z);
      vec2 s1 = d * (k * a * c);
      sl.xz -= s1 * (env - 1.0) * keepF;
    }
    n = normalize(vec3(sl.x, 1.0, sl.z));
  }
  // ---- seen from a height --------------------------------------------------
  // From a few hundred metres up the swell's own slopes are what the eye
  // picks out, and a handful of long trains, however they are mixed, line up
  // into stripes and bands from one side of the screen to the other. From an
  // aeroplane a real sea is nothing of the kind: what shows is the texture of
  // the chop and the darker and lighter patches of wind on it, and the swell
  // is only a faint undulation. So the higher the eye, the less of the
  // swell's light there is; down at a ship's deck it is all there.
  // And looking out across it: water a kilometre or two off is seen so
  // nearly edge-on that each swell is a line of sky across it, and a few of
  // them make bands to the horizon. Real distant sea is an even texture.
  // (hgt and aloft are worked out above, where the groups need them.)
  float swellLight = 1.0 - 0.88 * aloft;
  n = normalize(mix(vec3(0.0, 1.0, 0.0), n / max(n.y, 0.2), swellLight));
  vec3 v = toEye / max(dcam, 1e-4);
  vec3 l = normalize(uLightDir);

  // ---- chop ---------------------------------------------------------------
  // Six octaves of travelling noise, from swell-sized down to a ripple, each
  // drifting on its own bearing so the surface never reads as one sliding
  // texture. Every octave is dropped as soon as it is smaller than the pixel
  // it would land in, which is what keeps the horizon from crawling.
  vec2 q = vWorld.xz;
  // What a ship has done to this piece of water. One sample for the foam and
  // the aeration; the slope of the wake comes from four more below.
  //
  // Two different things, and the wake is mostly the second of them. B is
  // white water: foam actually on the surface, thick at her stem and under
  // her counter and breaking up into threads astern. A is the water her screws
  // have been through -- full of fine bubbles, which turn it a pale green-blue
  // from underneath, and smoothed, because the turbulence has knocked the
  // ripple off it. That band of paler, glassier water is what a wake mostly
  // is from the air, and it outlasts the foam on it by minutes.
  vec4 wk = wakeAt(q);
  vec4 hidW = uHullCount > 0.0 ? hullWake(vWorld) : vec4(0.0, 0.0, 1.0, 0.0);
  wk *= (1.0 - hidW.y) * hidW.z;
  if (hidW.w > 0.0) {
    // Broken water, not a painted ring: torn along her by the same kind of
    // noise as the rest of her wake, and turning over as she goes.
    float tear = onoise(q * 0.21 + vec2(uTime * 0.35, -uTime * 0.2));
    float hugB = hidW.w * mix(0.45, 0.85, smoothstep(0.3, 0.7, tear));
    wk.b = max(wk.b, hugB);
    wk.a = max(wk.a, hidW.w * 0.7);
  }
  float aer = clamp(wk.a, 0.0, 1.0);
  float wkB = clamp(wk.b, 0.0, 1.0);
#ifdef ULTRA
  // A warship's wake as it is seen from her own decks: the churned band
  // astern a clearer turquoise, and the white water on it thicker and longer.
  aer = clamp(aer * 1.45, 0.0, 1.0);
  wkB = clamp(wkB * 1.3 + wkB * wkB * 0.4, 0.0, 1.0);
#endif
  // And whether there is oil on this piece of water. Sampled here with the
  // wake because it has to be in hand before the chop is worked out: the first
  // thing oil does to a sea is stop it rippling.
  vec3 oilS = oilAt(q);
  float oilCov = clamp(oilS.r, 0.0, 1.0);
  vec2 slope = vec2(0.0);
  float wl = 62.0;          // wavelength of the first octave, in metres
  float ht = 0.75;          // and its height
  vec2 drift = vec2(0.72, 0.69);
  // Each octave is turned a little more than half a point off the last. Value
  // noise is built on a square grid, and six octaves of it all square to the
  // same axes read as a weave -- ripples lined up north-south and east-west
  // across the whole sea. Turned, no two octaves share a grain.
  mat2 rot = mat2(1.0, 0.0, 0.0, 1.0);
  const mat2 TURN = mat2(0.8, 0.6, -0.6, 0.8);
  for (int i = 0; i < CHOP_OCTAVES; i++) {
    // An octave is kept only while it still covers a few pixels. Below that it
    // is detail the screen cannot resolve and shimmer it certainly can, and a
    // sea that sparkles like television static is the one thing worse than a
    // sea with no ripples on it at all. Each octave is shorter than the last,
    // so once one is gone every one after it is too: the loop stops there
    // rather than working out noise that is multiplied by nothing.
    // (Kept to four pixels' worth or more: a ripple drawn across two pixels
    // is not a ripple but sparkle, and a whole sea of it is static.)
    float lod = clamp(wl * 150.0 / max(dcam, 1.0) - 1.0, 0.0, 1.0);
    if (lod <= 0.0) break;
    float k = 6.2831853 / wl;
    // Deep water again: the short ones run slowly, the long ones fast.
    float sp = sqrt(9.81 / k);
    vec2 at = (rot * q) * k * 0.5 + float(i) * 17.31;
    vec2 mv = drift * uTime * sp * k * 0.16;
    vec3 nz = dnoise(at + mv);
    // The long ones are crossed by a second set of the same waves running
    // some sixty degrees off the first. One layer of noise carried along is a
    // pattern sliding across the sea -- from any height, the whole ocean
    // drifting one way like a picture on a belt. Two crossing make a surface
    // that changes shape where it is, the way crossing seas do.
    if (i < 3) {
      vec2 mv2 = vec2(-mv.y, mv.x) * 0.85 + mv * 0.4;
      vec3 nz2 = dnoise(at * 1.13 + mv2 + 41.7);
      nz = (nz + vec3(nz2.x, nz2.yz * 1.13) * 0.9) * 0.74;
    }
    // Back into the world's own axes: the gradient of f(R p) is R^T grad f,
    // and a row vector times a matrix is the transpose doing exactly that.
    slope += (nz.yz * rot) * ht * k * 0.5 * lod;
    wl *= 0.44;
    ht *= 0.52;
    drift = vec2(drift.y, -drift.x) * 0.98 + vec2(0.08, -0.05);
    rot = TURN * rot;
  }
  // The wind does not blow evenly. It comes in gusts a few hundred metres
  // across that roughen the patch of sea they are crossing and leave the water
  // either side of them smoother -- which is why a real sea seen from a height
  // is mottled darker and lighter, and why one with the chop at the same
  // strength everywhere looks machined. Drifting downwind, slowly.
  // Two fields of it, going different ways, so the patches come and go
  // rather than all sliding across the sea together.
  float gust = onoise(q * 0.0021 + vec2(uTime * 0.0042, uTime * 0.0025)) * 0.62
             + onoise(q * 0.0033 + vec2(-uTime * 0.0024, uTime * 0.0039) + 19.3) * 0.38;
  float gustK = mix(0.70, 1.24, smoothstep(0.24, 0.72, gust));
  slope *= gustK;
  // And eased off with range. Seen at a low angle the chop a few hundred
  // metres off is foreshortened into lines, and at full strength every one
  // of them catches the sky: the sea goes to horizontal static, and the
  // swell -- which is what the eye reads a sea by -- is lost under it.
  slope *= mix(1.0, 0.5, smoothstep(120.0, 1400.0, dcam));
  // Inside a wake the swell is knocked down -- a ship flattens the sea she has
  // been through. Where the water is still white it is rough, a metre of
  // confused water with no pattern in it, so a fine ripple of its own is put
  // in; where it is only aerated it is glassy, and the chop is simply damped.
  float ripLod = clamp(240.0 / max(dcam, 1.0), 0.0, 1.0);
  float wkRough = clamp(wkB * 1.6, 0.0, 1.0);
  vec2 rip = vec2(0.0);
  if (wkRough * ripLod > 0.0) {
    vec2 wp2 = q * 0.55 + vec2(uTime * 0.6, -uTime * 0.45);
    vec3 r1 = dnoise(wp2);
    vec3 r2 = dnoise(wp2 * 2.7 + 5.0);
    rip = r1.yz + r2.yz * 0.5;
  }
  slope = slope * (1.0 - 0.58 * max(aer, wkRough)) + rip * 0.30 * wkRough * ripLod;
  // Oil flattens the sea, and this is the whole reason a slick can be seen at
  // all from anywhere but straight overhead. The film damps out the capillary
  // ripple that makes water matt, so where it lies the surface goes glassy
  // while the sea round it goes on breaking -- and the two together are the
  // shape of the slick. The map's own edge is soft, so the coverage is bitten
  // into by a noise a few metres across: a slick has a ragged margin and a
  // straight one would give the whole thing away as a texture.
  if (oilCov > 0.0) {
    float oilLace = onoise(q * 0.055 + 17.3) * 0.62 + onoise(q * 0.21 - 4.7) * 0.38;
    oilCov *= mix(smoothstep(0.24, 0.66, oilLace), 1.0,
                  smoothstep(0.42, 0.92, oilCov));
  }
  slope *= 1.0 - 0.88 * oilCov;
  n = normalize(n + vec3(-slope.x, 0.0, -slope.y) * uChop);

  // And the wake's own shape. Read as the gradient of the height in the map
  // rather than carried down from the vertex stage, so the water is shaded as
  // the surface it actually is at every pixel -- including out beyond where
  // the mesh is fine enough to be displaced at all, which is most of the sea.
  //
  // Four samples of the near patch, taken only where they can say anything:
  // within reach of the patch (it reads as nothing past its edge), and where
  // either the slope or the drift of the foam is going to be used.
  float ws = max(uWakeStep, dcam * 0.004);
  vec2 wslope = vec2(0.0);
  vec2 wFlow = vec2(0.0);
  vec2 inNear = abs(q - vec2(uWakeNearAt.x, uWakeNearAt.y));
  if (max(inNear.x, inNear.y) < uWakeNearAt.z + ws && (dcam < 9000.0 || wkB > 0.006)) {
    vec4 wxp = wakeNear(q + vec2(ws, 0.0)), wxm = wakeNear(q - vec2(ws, 0.0));
    vec4 wzp = wakeNear(q + vec2(0.0, ws)), wzm = wakeNear(q - vec2(0.0, ws));
    float hx = ((wxp.r - wxp.g) - (wxm.r - wxm.g)) * uWakeScale;
    float hz = ((wzp.r - wzp.g) - (wzm.r - wzm.g)) * uWakeScale;
    wslope = vec2(hx, hz) / (2.0 * ws);
    // Which way the wake's water is spreading here. The aeration is thickest
    // down her track and thins out either side of it, so straight down its
    // gradient is away from her -- the way the wash she has thrown aside is
    // drifting. The same four samples, so it costs nothing.
    vec2 aGrad = vec2(wxp.a - wxm.a, wzp.a - wzm.a) + vec2(wxp.b - wxm.b, wzp.b - wzm.b) * 0.5;
    float aGl = length(aGrad);
    wFlow = -aGrad / max(aGl, 1e-4) * smoothstep(0.004, 0.04, aGl);
    // Held back with range for the same reason every octave of the chop is: a
    // slope resolved finer than the pixel it lands in is not detail, it is
    // sparkle.
    wslope *= clamp(1.0 - dcam / 9000.0, 0.0, 1.0);
    n = normalize(n + vec3(-wslope.x, 0.0, -wslope.y));
  }

  // ---- water ---------------------------------------------------------------
  // Schlick's Fresnel about water's 0.02 reflectance: near vertical you look
  // into the water, near grazing it is a mirror of the sky. Getting this term
  // right is most of what separates sea from painted blue.
  float ndv = clamp(dot(n, v), 0.0, 1.0);
  float fres = 0.02 + 0.98 * pow(1.0 - ndv, 5.0);

  // What is under the surface: dark, with the light of the sky carried down
  // into the backs of the waves. Water scatters green, which is why a wave
  // with the sun behind it glows and the rest of the sea does not.
  float lift = clamp(vCrest / max(uCrest * 1.6, 0.001), -1.0, 1.0);
  // From a height, the crests' glow lines up into bands as the swell's
  // light does (see "seen from a height"), so it goes the same way.
  lift *= 1.0 - 0.85 * aloft;
  vec3 body = mix(uDeep * 0.85, uShallow, smoothstep(-0.9, 1.0, lift));
  float sss = pow(clamp(dot(v, -l) * 0.5 + 0.5, 0.0, 1.0), 3.0)
            * clamp(lift, 0.0, 1.0) * clamp(1.0 - ndv, 0.0, 1.0);
  // Green, not white: what comes back out of the back of a wave has been
  // through a few metres of sea water, and sea water takes the red out first.
  body += uLightColor * vec3(0.52, 0.94, 0.82) * sss * 0.34;
#ifdef ULTRA
  body += uLightColor * vec3(0.40, 0.95, 0.80) * sss * 0.10;
#endif
  // And from every side a little: the thin water at the top of any wave lets
  // the daylight through it, so the crests are a lighter, greener blue than
  // the troughs whichever way they face. That glow, crest against trough, is
  // most of what makes a sea read as a body of water rather than a surface.
  float thinTop = smoothstep(0.15, 1.0, lift) * (0.45 + 0.55 * clamp(1.0 - ndv, 0.0, 1.0));
  body += uShallow * vec3(0.55, 1.05, 0.95) * thinTop * 0.38;
  // Foam is lit by whatever is lighting the sea, so at night it is grey and by
  // day it is white. Painting it white either way puts snow on a night ocean.
  vec3 white = mix(uSkyTint * 1.35 + uLightColor * 0.20, vec3(0.95, 0.98, 1.0),
                   clamp(uSkyTint.r + uSkyTint.g + uSkyTint.b, 0.0, 1.0));
#ifdef ULTRA
  // Foam in the sun is the brightest thing on the sea: a heap of bubbles
  // facing the light throws nearly all of it back.
  white += uLightColor * clamp(dot(n, l) * 0.8 + 0.2, 0.0, 1.0) * 0.55 * uUltraSun;
#endif
  // The water a ship has been through. It is full of fine bubbles, and they
  // throw the light back up out of water that would otherwise swallow it, so
  // the wake is a pale green-blue against the dark sea round it -- the colour
  // of the water, lifted, rather than white. The foam on top of it is the
  // white, and there is a good deal less of that than there is of this.
  vec3 aqua = mix(uShallow * 2.1, white * vec3(0.42, 0.70, 0.72), 0.32);
  // Not an even milky sheet, though -- laid on smooth it was lotion, not
  // water. The bubbles come up in patches and streaks, with the dark sea
  // showing between them.
  float aerPatch = aer > 0.003 ? 0.55 + 0.75 * onoise(q * 0.06 + vec2(uTime * 0.01, 0.0)) : 1.0;
  body = mix(body, aqua, clamp(aer * 0.50 * aerPatch, 0.0, 0.7));

  // The sky it is reflecting: brighter overhead, and the horizon haze low down.
  vec3 r = reflect(-v, n);
  vec3 sky = mix(uFogColor, uSkyTint, clamp(r.y * 3.2 + 0.22, 0.0, 1.0));
#ifdef ULTRA
  // The sky that is actually up there -- its cloud, the colour of a dusk --
  // rather than the two-colour gradient, everywhere but at the very horizon,
  // where the haze the sea fades into still decides it.
  {
    vec3 up = min(textureCube(uSkyCube, vec3(r.x, max(r.y, 0.02), r.z)).rgb, vec3(4.0));
    sky = mix(sky, up, 0.85 * smoothstep(0.0, 0.10, r.y));
  }
  // Ultra Graphics: the sky's glow round the sun is in the water too, so the
  // sea under the sun is a sheet of light rather than the same grey-blue.
  float rs = max(dot(r, l), 0.0);
  sky += uLightColor * (pow(rs, 64.0) * 0.6 + pow(rs, 12.0) * 0.04) * uSpecular * uUltraSun;
#endif
  // A little under the full mirror: the reflected sky is what washes a sea
  // out to grey at a glancing angle, and real water a few hundred metres off
  // still shows the dark blue of its own body through the reflection.
  vec3 col = mix(body, sky, fres * 0.86);

  // ---- the light on it -----------------------------------------------------
  // A rough microfacet lobe rather than a mirror: the sun's disc smeared over
  // the chop is a glitter path, and its width is the roughness of the water.
  vec3 h = normalize(l + v);
  float ndh = clamp(dot(n, h), 0.0, 1.0);
  // Rougher with range: the further off the water is, the more of it is inside
  // one pixel, and a mirror averaged over a hundred ripples is not a mirror.
  float rough = 0.085 + 0.34 * clamp(dcam / 1800.0, 0.0, 1.0);
  float a2 = rough * rough * rough * rough;
  float dgg = a2 / max(3.14159 * pow(ndh * ndh * (a2 - 1.0) + 1.0, 2.0), 1e-5);
  float glint = dgg * clamp(dot(n, l) * 0.5 + 0.5, 0.0, 1.0);
  col += uLightColor * glint * uSpecular * 0.55 * fres * 8.0;
#ifdef ULTRA
  // And the sun itself, broken up on every ripple: a path of hard points of
  // light, far past white, which the frame's bloom turns into glitter.
  {
    float sharp = 0.018 + 0.07 * clamp(dcam / 2500.0, 0.0, 1.0);
    float s2 = sharp * sharp * sharp * sharp;
    float dsun = s2 / max(3.14159 * pow(ndh * ndh * (s2 - 1.0) + 1.0, 2.0), 1e-6);
    float sparkle = 0.55 + 0.9 * step(0.62, onoise(q * 0.9 + vec2(uTime * 0.7, -uTime * 0.5)));
    col += uLightColor * min(dsun * fres, 30.0) * uSpecular * 0.3 * uUltraSun * sparkle * clamp(dot(n, l) * 4.0, 0.0, 1.0);
  }
#endif

  // The broad pool of light on the water under the sun or the moon.
  float gd = length(vWorld.xz - uGlare) / uGlareSize;
  col += uLightColor * exp(-gd * gd * 1.6) * 0.08 * uSpecular;

  // ---- foam ----------------------------------------------------------------
  // Where the Gerstner surface folds over on itself the wave is breaking, and
  // that — not simply "high" — is where a whitecap belongs.
  //
  // Whitecaps are small and scattered and short-lived: a crest here and a
  // crest there tipping over, a few metres of white each. They used to be
  // laid on in floes the size of a wave, on a noise so coarse that from any
  // height the sea was dappled with cloud -- and as the swell was a lattice,
  // so were they. Now they need a crest that is actually folding, a patch of
  // the fine lace to break in, and a gust to be blowing over it.
  //
  // All of it is faded out by seven kilometres, so past that none of it is
  // worked out; and each finer noise is only asked for where the coarser one
  // before it has left something for it to break up.
  float foam = 0.0;
  if (dcam < 7000.0) {
  float breaking = smoothstep(0.32, 0.04, vFold);
  float crest = smoothstep(uCrest * 1.0, uCrest * 1.7, vCrest) * (1.0 - 0.8 * aloft);
  float capLace = 0.0;
  bool haveCap = false;
  float capBase = clamp(breaking + crest * 0.30, 0.0, 1.0) * smoothstep(0.28, 0.70, gust);
  if (capBase > 0.0) {
    float lace = onoise(q * 0.061 + vec2(uTime * 0.05, -uTime * 0.03)) * 0.6
               + onoise(q * 0.23 - uTime * 0.04) * 0.4;
    float laceK = smoothstep(0.48, 0.70, lace);
    if (laceK > 0.0) {
      // And broken up within itself: a whitecap is a spill of streaks and
      // flecks down the face of the crest, not a flat white patch.
      capLace = onoise(q * 0.52 + vec2(uTime * 0.11, uTime * 0.07));
      haveCap = true;
      foam = capBase * laceK
           * mix(1.0, smoothstep(0.36, 0.62, capLace), clamp(260.0 / max(dcam, 1.0), 0.0, 1.0));
    }
  }
  // And the white horses: the scatter of small breaking crests a working sea
  // is covered in, whether or not the swell under them is folding. Each one
  // rides the top of a wave, is drawn out downwind into a streak, and blooms
  // and dies over a few seconds as the noise it lives on drifts and turns
  // over -- so the sea is always breaking somewhere and never in the same
  // place twice.
  {
    vec2 wd = normalize(vec2(0.72, 0.69));
    vec2 ax = vec2(dot(q, wd), dot(q, vec2(-wd.y, wd.x)));
    float bloom = onoise(ax * vec2(0.055, 0.12) + vec2(-uTime * 0.11, uTime * 0.03))
                * 0.6
                + onoise(q * 0.024 + vec2(uTime * 0.035, -uTime * 0.028)) * 0.4;
    float bloomK = smoothstep(0.60, 0.70, bloom);
    if (bloomK > 0.0) {
      float streakW = clamp(1400.0 / max(dcam, 1.0), 0.0, 1.0);
      float streakK = 1.0;
      if (streakW > 0.0) {
        if (!haveCap) capLace = onoise(q * 0.52 + vec2(uTime * 0.11, uTime * 0.07));
        float streak = onoise(ax * vec2(0.16, 0.55) + vec2(-uTime * 0.30, 0.0));
        streakK = mix(1.0, smoothstep(0.42, 0.66, streak * 0.65 + capLace * 0.35), streakW);
      }
      float top = mix(smoothstep(uCrest * 0.35, uCrest * 1.05, vCrest), 0.6, aloft);
      float horse = bloomK * streakK
                  * mix(0.35, 1.0, top)
                  * mix(0.45, 1.0, smoothstep(0.20, 0.60, gust))
                  * clamp(uCrest / 1.4, 0.7, 1.4);
      foam = max(foam, horse);
    }
  }
  foam *= clamp(1.0 - dcam / 7000.0, 0.0, 1.0);
  }
  // The burst's white water and the slick, which are seen from anywhere.
  vec2 bm = uBurstN > 0.0 ? burstMarks(q) : vec2(0.0);
  foam = max(foam, bm.x);
  col *= 1.0 - bm.y;

  // The wake's own white water.
  //
  // What comes out of the map is how much of the surface is foam -- a
  // coverage, not a colour -- and it is turned into foam here, where there is
  // a sample for every pixel. Thick water, under her counter and against her
  // stem, is foam with a few holes in it; thin water, the trail a few hundred
  // metres astern, is threads and flecks on the pale aerated band and nothing
  // more. A threshold walked down a fine noise by the coverage does both:
  // where the map says nine tenths nearly all of the noise is over it, and
  // where it says one tenth only its peaks are.
  //
  // It used to be painted white at ninety-four per cent wherever the map had
  // any, which made a ship's wake a solid white road a mile long.
  //
  // In the world's own frame, so a patch of foam stays where the ship left
  // it and dies there. Faded to the plain coverage with range, because at two
  // miles the threads are smaller than a pixel and all they do is crawl.
  //
  // Half of the noise is folded about its own middle. Plain noise
  // thresholded comes out as blobs with round edges, which is what spilt
  // paint does and foam does not; folded, its middle contour becomes a ridge,
  // and a threshold on a ridge is a net of threads -- the lace a wake's foam
  // actually breaks up into.
  // Warped by a coarser noise first, so the foam curls and marbles the way
  // churned water does instead of lying in a regular net: the eddies off her
  // screws stir it round as it drifts astern.
  //
  // None of it is worked out where there is no white water to draw -- which
  // is nearly all of the sea -- since all of it is multiplied by how much
  // there is.
  float fineLod = clamp(500.0 / max(dcam, 1.0), 0.0, 1.0);
  float clean = 1.0 - oilCov * 0.95;
  col = mix(col, white, foam * 0.62 * clean);
  if ((wkB > 0.0 && dcam < 9000.0) || vHeld > 0.004) {
  vec2 warp = vec2(onoise(q * 0.045 + 3.1 + uTime * 0.01), onoise(q * 0.045 - 7.7 - uTime * 0.012)) - 0.5;
  vec2 qw = q + warp * 30.0 * clamp(wkB * 2.0 + aer, 0.0, 1.0);
  float n1 = onoise(qw * 0.27 + vec2(uTime * 0.03, -uTime * 0.02));
  float n2 = onoise(qw * 0.93 - uTime * 0.045);
  float vein = 1.0 - abs(n1 - 0.47) * 2.6;
  float fine = mix(n1 * 0.6 + n2 * 0.4, vein * 0.72 + n2 * 0.28, 0.55);
  // The wake's own foam is not fixed to the sea: it is carried outward, away
  // from her track, the way the wash off a ship eases out across the water
  // long after she has gone. Two copies of the lace slid along the flow on
  // staggered clocks and cross-faded, so it moves without ever stretching.
  float fineW = fine;
#ifndef OCEAN_LITE
  if (wkB > 0.006 && fineLod > 0.02) {
    const float FLOW_T = 9.0;          // seconds a copy is slid for
    const float FLOW_V = 1.1;          // metres a second, outward
    float ph0 = fract(uTime / FLOW_T);
    float ph1 = fract(uTime / FLOW_T + 0.5);
    vec2 qa = qw - wFlow * (ph0 * FLOW_T * FLOW_V);
    vec2 qb = qw - wFlow * (ph1 * FLOW_T * FLOW_V) + vec2(17.3, -9.1);
    float a1 = onoise(qa * 0.27), a2 = onoise(qa * 0.93);
    float b1 = onoise(qb * 0.27), b2 = onoise(qb * 0.93);
    float fa = mix(a1 * 0.6 + a2 * 0.4, (1.0 - abs(a1 - 0.47) * 2.6) * 0.72 + a2 * 0.28, 0.55);
    float fb = mix(b1 * 0.6 + b2 * 0.4, (1.0 - abs(b1 - 0.47) * 2.6) * 0.72 + b2 * 0.28, 0.55);
    float wA = 1.0 - abs(ph0 * 2.0 - 1.0);
    fineW = mix(fb, fa, wA);
    // Cross-fading two thresholded fields thins the middle of the fade; put
    // back what averaging two noises takes out of their contrast.
    fineW = 0.5 + (fineW - 0.5) * mix(1.0, 1.35, 1.0 - abs(wA * 2.0 - 1.0));
  }
#endif
  // A crisp edge, not a soft one: foam is bubbles that are there or are
  // not, and a wide soft threshold smeared it into cream.
  float thr = mix(0.86, 0.50, wkB);
  float threads = smoothstep(thr - 0.025, thr + 0.06, fineW) * smoothstep(0.015, 0.12, wkB);
#ifndef OCEAN_LITE
  // And full of holes, even where it is thickest: a froth of bubbles with the
  // water showing through between them.
  if (fineLod > 0.02) {
    float cellN = onoise(qw * 3.4 - uTime * 0.11);
    float cellM = onoise(qw * 1.3 + vec2(uTime * 0.05, -uTime * 0.04) + 31.0);
    float holes = max(smoothstep(0.58, 0.66, cellN), smoothstep(0.60, 0.70, cellM) * 0.8)
                * smoothstep(0.15, 0.6, wkB);
    threads *= 1.0 - holes * 0.85 * fineLod;
  }
#endif
  // And a finer speckle of bubbles round the threads, so the edge of the
  // white water is a scatter rather than a line.
#ifndef OCEAN_LITE
  if (wkB > 0.05 && fineLod > 0.0) {
    float speck = smoothstep(0.62, 0.80, onoise(qw * 2.3 + uTime * 0.07)) * smoothstep(0.05, 0.35, wkB) * fineLod;
    threads = max(threads, speck * 0.6);
  }
#endif
  float wkFoam = mix(wkB * 0.45, threads, fineLod)
               * clamp(1.0 - dcam / 9000.0, 0.0, 1.0);
  // Foam will not form on oil. A whitecap running into a slick stops at the
  // edge of it, and the wash off a ship steaming through one goes out the
  // moment she is in it -- which is a thing anybody who has seen a photograph
  // of a torpedoed tanker has seen and nobody ever draws.
  // Never quite opaque: even the boil under her counter is broken water with
  // the sea showing through it, and thin foam is half see-through.
  // Thin foam is bubbles just under and on the surface, and reads as a pale
  // turquoise; only where it is thick and heaped up is it white. And never
  // flat: even the thickest of it is lumps lit on top and greyer in their
  // hollows.
  vec3 froth = mix(mix(aqua * 1.25, white, 0.55), white, smoothstep(0.2, 0.7, wkB));
  // Heaped and lumpy: lit on the tops, grey in the hollows between them.
  froth *= mix(1.0, 0.62 + 0.50 * fineW, fineLod);
  col = mix(col, froth, wkFoam * (0.52 + 0.34 * wkB) * clean);
  // And the water a hull is holding off, which has just hit her side and come
  // apart against it: broken white along her plating where the wave struck,
  // in the same threads the wake breaks into, and thinning outward from her.
  if (vHeld > 0.004) {
    // Never a sheet of white, however hard the sea has come aboard: green
    // water over a deck is water, running, with foam streaming through it in
    // threads and the sea's own colour between them. The threshold stops well
    // short of taking all of it, and holes are kept open in it.
    float hthr = mix(0.80, 0.55, vHeld);
    float hf = smoothstep(hthr - 0.05, hthr + 0.10, fine) * smoothstep(0.02, 0.35, vHeld);
    float hHole = smoothstep(0.55, 0.68, onoise(qw * 2.1 - uTime * 0.25));
    hf *= 1.0 - 0.8 * hHole * fineLod;
    col = mix(col, aqua * 0.9, vHeld * 0.35 * clean);
    col = mix(col, white, mix(vHeld * 0.3, hf, fineLod) * (0.40 + 0.25 * vHeld) * clean);
  }
  }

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
    // The film, in units of a quarter wavelength or so, off the map's own
    // thickness channel and the angle it is being looked at from.
    float th = clamp(oilS.g / max(oilS.r, 1e-3), 0.0, 1.0);
    float ph = th * 7.5 + (1.0 - ndv) * 2.6 + onoise(q * 0.13) * 1.3;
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
      float flick = onoise(q * 0.09 + uTime * 0.55) * 0.6
                  + onoise(q * 0.31 - uTime * 0.9) * 0.4;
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
    float s = onoise(sp * 2.2) * 0.65 + onoise(sp * 7.0 + 3.1) * 0.35;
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

  // A fog bank is not even: it lies in drifts, thicker here and thinner
  // there, and moves with the air. Varied over a kilometre or so, so the sea
  // goes into it patchily rather than at one ruled distance.
  float fogK = uFogPatch > 0.0
    ? mix(0.72, 1.3, onoise(vWorld.xz * 0.0011 + vec2(uTime * 0.006, -uTime * 0.004))) : 1.0;
  float fog = 1.0 - exp(-pow(dcam * uFogDensity * fogK, 2.0));
  col = mix(col, uFogColor, clamp(fog, 0.0, 1.0));

  // Seen from underneath, the surface is not the opaque sheet it is from above:
  // looking steeply up it is a window onto the sky, and towards the horizontal
  // it turns into a mirror.
  float alpha = 1.0;
  if (uUnder > 0.0) {
    float look = clamp(abs(v.y), 0.0, 1.0);
    alpha = mix(0.95, 0.16, pow(look, 0.7));
    col = mix(col * 0.45 + vec3(0.02, 0.09, 0.13), col, look);
  }

  gl_FragColor = vec4(col, alpha);
  #include <tonemapping_fragment>
  #include <colorspace_fragment>
}
`;

// The colour of the water itself, and of the sky it is reflecting.
//
// Open ocean is not blue the way a swimming pool is. Looking down into it you
// see a dark slate with a little green in it -- deep water swallows nearly
// everything -- and what makes it read as blue at all is the sky lying on it
// at a glancing angle. These used to be a bright cerulean body under a
// saturated sky tint, and the sea came out the colour of a poster.
export const OCEAN_PRESETS = {
  night: {
    deep: 0x050d14, shallow: 0x12282f, sky: 0x1c3346,
    light: 0xcfe1f8, specular: 1.0, amp: 2.9, fog: 0.00005, fogColor: 0x0b1a2b,
    lightDir: new THREE.Vector3(0.35, 0.42, -1).normalize(),
  },
  dawn: {
    deep: 0x0a161f, shallow: 0x1d3742, sky: 0x6f6763,
    light: 0xe8c39c, specular: 0.9, amp: 2.6, fog: 0.000045, fogColor: 0x34383f,
    lightDir: new THREE.Vector3(0.75, 0.18, -0.6).normalize(),
  },
  dusk: {
    deep: 0x0a1820, shallow: 0x1f3a46, sky: 0x625c62,
    light: 0xe3cdb4, specular: 0.85, amp: 3.2, fog: 0.00005, fogColor: 0x2c2e36,
    lightDir: new THREE.Vector3(-0.6, 0.25, -1).normalize(),
  },
  day: {
    deep: 0x061626, shallow: 0x183c52, sky: 0x77858f,
    light: 0xe9e7e1, specular: 0.7, amp: 2.4, fog: 0.00004, fogColor: 0x848f96,
    lightDir: new THREE.Vector3(0.4, 0.75, -0.5).normalize(),
  },
};

/**
 * A disc of water carried under the camera, with its rings spaced
 * geometrically so the triangles are where the eye is.
 *
 * `inner` is the spacing at the middle of it and `size` the diameter, so a
 * hundred and sixty rings run from a couple of metres at the bow out to the
 * horizon — which is a tenth of the triangles a uniform grid of the same reach
 * would need, laid where they are actually looked at.
 */
function discGeometry(size, rings, sectors, inner = 3) {
  const outer = size / 2;
  const pos = [];
  const idx = [];
  // The middle, so there is no hole under the camera.
  pos.push(0, 0, 0);
  const ringR = [];
  for (let i = 0; i < rings; i++) {
    const t = i / (rings - 1);
    ringR.push(inner * Math.pow(outer / inner, t));
  }
  for (let i = 0; i < rings; i++) {
    const r = ringR[i];
    for (let j = 0; j < sectors; j++) {
      const a = (j / sectors) * Math.PI * 2;
      pos.push(Math.cos(a) * r, 0, Math.sin(a) * r);
    }
  }
  const at = (i, j) => 1 + i * sectors + ((j % sectors) + sectors) % sectors;
  for (let j = 0; j < sectors; j++) idx.push(0, at(0, j + 1), at(0, j));
  for (let i = 0; i < rings - 1; i++) {
    for (let j = 0; j < sectors; j++) {
      const a = at(i, j);
      const b = at(i, j + 1);
      const c = at(i + 1, j + 1);
      const d = at(i + 1, j);
      idx.push(a, b, c, a, c, d);
    }
  }
  const geo = new THREE.BufferGeometry();
  geo.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3));
  geo.setIndex(idx);
  // It is always under the camera, so it is never off-screen.
  geo.boundingSphere = new THREE.Sphere(new THREE.Vector3(), outer * 2);
  return geo;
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
   * @param size    diameter of the disc in metres.
   * @param detail  triangles to spend on it: the old segment count, reused so
   *                the quality setting still means something.
   */
  constructor(preset = 'night', size = 26000, detail = 260, { lite = false } = {}) {
    const p = OCEAN_PRESETS[preset] || OCEAN_PRESETS.night;
    this.preset = p;

    const rings = Math.max(48, Math.round(detail * 0.62));
    const sectors = Math.max(64, Math.round(detail * 0.72));
    const geo = discGeometry(size, rings, sectors, 2.5);

    // The wave train, precomputed into the form the shader wants.
    const wave = [];
    const waveB = [];
    for (const w of WAVES) {
      const k = (Math.PI * 2) / w.len;
      const len = Math.hypot(w.dir[0], w.dir[1]);
      wave.push(new THREE.Vector4(w.dir[0] / len, w.dir[1] / len, k, w.amp));
      waveB.push(new THREE.Vector3(Math.sqrt(G * k), w.steep, w.phase || 0));
    }

    this.hullPlan = hullPlanTexture();
    this.material = new THREE.ShaderMaterial({
      vertexShader: VERT,
      fragmentShader: FRAG,
      // The lightweight sea, for potato mode: four octaves of chop instead of
      // six and two of each noise instead of four, and the wake's foam drawn
      // without its drift and its speckle. The same water, less finely worked.
      defines: lite ? { CHOP_OCTAVES: 4, OCEAN_LITE: '' } : { CHOP_OCTAVES: 6 },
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
        uChop: { value: 1 },
        uFade: { value: size * 0.34 },
        uWave: { value: wave },
        uWaveB: { value: waveB },
        uDeep: { value: new THREE.Color(p.deep) },
        uShallow: { value: new THREE.Color(p.shallow) },
        uSkyTint: { value: new THREE.Color(p.sky) },
        uLightDir: { value: p.lightDir.clone() },
        uLightColor: { value: new THREE.Color(p.light) },
        uSpecular: { value: p.specular },
        uUltraSun: { value: 1 },
        uSkyCube: { value: null },
        uFogDensity: { value: p.fog },
        uFogPatch: { value: 0 },
        uLampPos: { value: [0, 1, 2].map(() => new THREE.Vector4(0, 0, 0, 0)) },
        uLampDir: { value: [0, 1, 2].map(() => new THREE.Vector4(0, 0, 1, 1)) },
        uFogColor: { value: new THREE.Color(p.fogColor) },
        uGlare: { value: new THREE.Vector2(300, 1400) },
        uGlareSize: { value: 1600 },
        uStreak: { value: 0 },
        uUnder: { value: 0 },
        // The wake map. Empty until a WakeField binds itself to these, and
        // harmless empty: a blank map is water nobody has been through.
        uWakeNear: { value: BLANK },
        uWakeFar: { value: BLANK },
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
    // The crests whiten at the same share of the sea's height whatever is
    // building it, and a storm's a little sooner: a gale is white all over.
    const was = Math.hypot(...WAVES.map((w) => w.amp));
    const now = Math.hypot(...WAVES.map((w, i) => w.amp * scale[i]));
    if (u.uCrest) u.uCrest.value = u.uAmp.value * (now / was) * (this.short ? 0.9 : 1);
    // A calm sea is glassy and a rough one is not: the chop rides the state
    // rather than sitting at one strength whatever the weather.
    // Not straight up with the storm, though: past a point more ripple is
    // not a rougher sea but a sparkling one, and what a gale adds is foam --
    // the streaks below -- rather than finer and finer chop.
    u.uChop.value = 0.5 + Math.min(1.6, k) * 0.75 * Math.sqrt(Math.min(1.6, wx?.swell || 1));
    // Spindrift: none in any ordinary sea, lanes of it in rough water, and
    // the whole sea streaked white in a typhoon.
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

  update(dt, cameraPos) {
    // On somebody else's clock when there is one -- the server's, in a battle,
    // which is what makes it the same sea the simulation is running.
    if (Number.isFinite(this.clock)) this.material.uniforms.uTime.value = this.clock;
    else this.material.uniforms.uTime.value += dt;
    if (this.bursts && this.bursts.length) this.syncBursts();
    if (cameraPos) {
      // Carried with the camera exactly. The wave field is worked out from the
      // world position of each vertex, so the water stays where it is while the
      // triangles slide under it; snapping the disc to a grid instead would
      // make the fine rings visibly crawl.
      this.mesh.position.x = cameraPos.x;
      this.mesh.position.z = cameraPos.z;
    }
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
