// The cloud of an atomic burst, drawn as what it is: a volume of dust, water
// and fire that light goes into and comes out of.
//
// It used to be a skin with lumps on it and hundreds of cards of mist. The
// skin looked like plaster and the cards were shaded one over another, dozens
// deep, over the whole screen when the eye was near them: that was the lag.
// Now each pixel's line of sight is walked through the cloud once, on a small
// picture of a fixed size, and that picture is laid into the battle. So a
// burst costs the same from inside it as from ten miles off, and the cost has
// a ceiling (see `rows` and `SCALE`).
//
//   shapeOf   what the cloud's parts are doing at a moment (plain numbers, no
//             graphics: the tests read it)
//   march     along each line of sight: great strides through clear air, short
//             steps in cloud, the sun and the fire's light worked out in it
//   resolve   this frame's picture laid over the last ones', moved to where
//             the camera is now, so a few steps a frame look like hundreds
//   lay       that picture put in the scene at the depth the cloud is, so ships
//             stand in front of it and behind it; close to, in a few layers,
//             so they stand in it
//
// Everything is worked out at the size of the B-29's bomb, about the foot of
// the burst; a burst of another size (`k`) is the same thing scaled.
import * as THREE from '../../../vendor/three.module.js';
import { NUKE, nukeFront } from '../../../shared/nuke.js';
import { away } from './seafft.js';

const smooth = (a, b, x) => {
  const t = Math.min(1, Math.max(0, (x - a) / (b - a)));
  return t * t * (3 - 2 * t);
};
const settle = (t, tau) => 1 - Math.exp(-Math.max(0, t) / tau);

/** How long a mushroom on land hangs there, seconds. (On the sea: NUKE.life.) */
export const MUSHROOM_LIFE = 330;

/**
 * The cloud at `t` seconds, every part of it, in metres at the B-29's size.
 *
 * On land (a surface burst of some 16 kt): a fireball on the ground, white and
 * then yellow, which is off the ground in seconds, rolls over into a ring as
 * hot gas rising through cold air does, and draws a stem of dirt up after it;
 * dust driven out along the ground; for half a minute a white collar of
 * condensation where damp air is lifted. It climbs a hundred metres a second
 * at first and spreads as it slows.
 *
 * On the sea (Baker, 25 July 1946): the white condensation dome in the first
 * second, clearing from the top in ten or so; in it a column of water 600 m
 * across going up a mile with a cauliflower crown on it; and from ten seconds
 * on, as a million tons of it falls back, the base surge rolling out over the
 * water from its foot, which goes on out for minutes as a bank of mist.
 */
export function shapeOf(t, land, S = {}) {
  const front = nukeFront(t, land);
  S.t = t;
  S.land = land;
  S.front = front;
  if (land) {
    const rise = Math.max(0, t - 0.7);
    const ball = 470 * settle(t, 0.32);
    // The ring it rolls into: its radius, how thick it is across and up.
    S.capR = 1020 * settle(rise, 30) + 520 * settle(rise, 170);
    S.capA = ball + 190 * settle(rise, 40);
    S.capB = S.capA * (0.92 - 0.24 * smooth(20, 200, t));
    S.capY = ball * 0.5 + 2950 * settle(rise, 25) + 1250 * settle(rise, 150);
    S.capD = 1;
    S.stem = 40 + 185 * smooth(0.3, 14, t);
    S.stemTop = S.capY;
    S.flare = 0.9;
    S.skirtR = 420 + 1250 * settle(t, 20);
    S.skirtH = (90 + 250 * settle(t, 14)) * smooth(0.2, 2, t);
    S.surgeR = Math.min(front * 0.8, 2700 * settle(t, 24));
    S.surgeH = 70 + 90 * settle(t, 20);
    S.surgeW = 260 + 260 * settle(t, 30);
    S.surgeD = smooth(0.4, 2.5, t) * (1 - smooth(70, 190, t)) * 0.75;
    // Damp air lifted by the rising cap: smooth, thin, white, soon gone.
    const c = t - 4.5;
    S.collarR = 330 + 24 * Math.max(0, c);
    S.collarY = S.capY * 0.60;
    S.collarH = 40 + 55 * settle(c, 12);
    S.collarD = smooth(0, 5, c) * (1 - smooth(20, 42, c));
    S.domeR = 0; S.domeH = 0; S.domeD = 0; S.domeTop = 0;
    // The fire: how hot its heart is (1: white), and how much of it is left.
    S.heat = 1.0 * Math.exp(-t / 2.6) + 0.95 * Math.exp(-t / 30);
    S.glow = (1 - smooth(34, 72, t)) * (0.12 + 0.88 * Math.exp(-t / 13));
    S.flash = Math.exp(-t / 0.5);
    S.fireY = S.capY;
    S.white = smooth(14, 110, t);
    S.gone = smooth(MUSHROOM_LIFE - 130, MUSHROOM_LIFE - 6, t);
    S.up = 60 * t + 900 * settle(t, 12);
  } else {
    const top = 60 + 1720 * settle(t, 2.7);
    const fall = smooth(13, 62, t);
    S.capR = 90 + 380 * smooth(0.6, 14, t) + 120 * fall;
    S.capA = 130 + 240 * smooth(0.3, 11, t);
    S.capB = S.capA * (0.95 - 0.25 * fall);
    S.capY = Math.max(40, top - S.capB * 0.35) * (1 - 0.62 * fall);
    S.capD = 1 - smooth(34, 72, t);
    S.stem = 250 + 70 * smooth(0, 8, t) + 60 * fall;
    S.stemTop = S.capY;
    S.flare = 0.22;
    S.skirtR = 480 + 500 * settle(t, 9);
    S.skirtH = (90 + 260 * smooth(5, 16, t)) * smooth(0.1, 1.2, t) * (1 - 0.7 * smooth(40, 110, t));
    const s = Math.max(0, t - 8);
    S.surgeR = Math.min(front * 0.8, 380 + 3000 * settle(s, 40));
    S.surgeH = 90 + 210 * settle(s, 16) + 90 * smooth(60, 200, t);
    S.surgeW = 240 + 520 * settle(s, 30);
    S.surgeD = smooth(0, 5, s) * (1 - 0.55 * smooth(70, 220, t));
    S.collarR = 0; S.collarY = 0; S.collarH = 1; S.collarD = 0;
    const g = settle(t - 0.12, 0.8);
    S.domeR = 80 + 1420 * g + 6 * t;
    S.domeH = S.domeR * 0.74;
    S.domeD = smooth(0.1, 0.4, t) * (1 - smooth(7, 17, t));
    // Down to where its top has cleared: 1 none of it, 0 all.
    S.domeTop = 1.25 - 1.25 * smooth(3.0, 14, t);
    S.heat = 1.25 * Math.exp(-t / 0.7);
    S.glow = Math.exp(-t / 0.55);
    S.flash = Math.exp(-t / 0.35);
    S.fireY = 120;
    S.white = 1;
    S.gone = smooth(NUKE.life - 130, NUKE.life - 5, t);
    // Water: thrown up, and then coming down again.
    S.up = 1500 * settle(t, 3) - 26 * Math.max(0, t - 9);
  }
  // The wall of dust or spray at the foot of the shock.
  S.ringR = front * 0.985;
  // Tall and thick close in, and next to nothing by the time it is miles out.
  S.ringH = 26 + 0.007 * front;
  S.ringW = 60 + 0.035 * front;
  S.ringD = smooth(0.05, 0.4, t) * (1 - smooth(1900, land ? 4300 : 5000, front)) * 0.6;
  // How far out and up any of it is.
  const a = S.capA;
  S.outR = Math.max((S.capR + a * 1.35) * (S.capD > 0 ? 1 : 0), S.skirtR * 1.5,
    S.surgeD > 0 ? S.surgeR + S.surgeW * 1.3 : 0, S.ringD > 0 ? S.ringR + S.ringW * 2 : 0,
    S.domeD > 0 ? S.domeR * 1.15 : 0, S.collarD > 0 ? S.collarR * 1.3 : 0);
  S.outH = Math.max(S.capD > 0 ? S.capY + S.capB * 1.75 : 0, S.surgeH * 1.8, S.skirtH * 1.6, S.ringH * 3,
    S.domeD > 0 ? S.domeH * 1.15 : 0) + 20;
  return S;
}

// ------------------------------------------------------------------ shaders

const FULL_VERT = /* glsl */`
out vec2 vUv;
void main() { vUv = position.xy * 0.5 + 0.5; gl_Position = vec4(position.xy, 0.0, 1.0); }`;

// Noise that repeats, in a block: round heads with sharp folds between them
// (r, and finer in b), and smooth drifting noise (g, and finer in a).
export const NOISE_FRAG = /* glsl */`
precision highp float;
in vec2 vUv;
out vec4 o;
uniform float uZ;
uvec3 h3(uvec3 v) {
  v = v * 1664525u + 1013904223u;
  v.x += v.y * v.z; v.y += v.z * v.x; v.z += v.x * v.y;
  v ^= v >> 16u;
  v.x += v.y * v.z; v.y += v.z * v.x; v.z += v.x * v.y;
  return v;
}
vec3 rnd(ivec3 c, int P, int s) {
  c = ((c % P) + P) % P;
  return vec3(h3(uvec3(c + s * 57)) & 0xffffu) / 65535.0;
}
float cells(vec3 p, int P) {
  p *= float(P);
  ivec3 b = ivec3(floor(p)); vec3 f = fract(p);
  float d = 9.0;
  for (int z = -1; z <= 1; z++) for (int y = -1; y <= 1; y++) for (int x = -1; x <= 1; x++) {
    ivec3 q = ivec3(x, y, z);
    vec3 r = vec3(q) + rnd(b + q, P, P) - f;
    d = min(d, dot(r, r));
  }
  return clamp(1.0 - sqrt(d), 0.0, 1.0);
}
float soft(vec3 p, int P) {
  p *= float(P);
  ivec3 b = ivec3(floor(p)); vec3 f = fract(p), u = f * f * f * (f * (f * 6.0 - 15.0) + 10.0);
  float r = 0.0;
  for (int i = 0; i < 8; i++) {
    ivec3 q = ivec3(i & 1, (i >> 1) & 1, (i >> 2) & 1);
    vec3 g = rnd(b + q, P, P + 9) * 2.0 - 1.0;
    vec3 w = mix(1.0 - u, u, vec3(q));
    r += w.x * w.y * w.z * dot(g, f - vec3(q));
  }
  return r;
}
void main() {
  vec3 p = vec3(vUv, uZ);
  float w4 = cells(p, 4), w8 = cells(p, 8), w16 = cells(p, 16), w32 = cells(p, 32);
  float s = soft(p, 3) * 0.55 + soft(p, 6) * 0.3 + soft(p, 12) * 0.15;
  float s2 = soft(p, 8) * 0.55 + soft(p, 16) * 0.3 + soft(p, 31) * 0.15;
  o = vec4(w4 * 0.62 + w8 * 0.27 + w16 * 0.11, clamp(0.5 + s * 1.5, 0.0, 1.0),
    w8 * 0.5 + w16 * 0.32 + w32 * 0.18, clamp(0.5 + s2 * 1.5, 0.0, 1.0));
}`;

const MARCH_FRAG = /* glsl */`
precision highp float;
precision highp sampler3D;
in vec2 vUv;
layout(location = 0) out vec4 oCol;   // light, and how much of what is behind it hides (both by its cover)
layout(location = 1) out vec4 oAt;    // how far off, how deep, both by its cover
uniform sampler3D uNoise;
uniform mat4 uInvVP;
uniform vec3 uEye;        // the eye, in the burst's own metres
uniform vec2 uJit;        // this frame's nudge, in pixels
uniform vec2 uRes;
uniform float uFrame;
uniform float uK;
uniform vec4 uCap;        // ring radius, height, half across, half up
uniform vec4 uStem;       // radius, top, flare, cover
uniform vec4 uSkirt;      // radius, height, , how far up the stem has run
uniform vec4 uSurge;      // radius, height, width, cover
uniform vec4 uRing;
uniform vec4 uCollar;     // radius, height, half thickness, cover
uniform vec4 uDome;       // radius, height, how far down it has cleared to, cover
uniform vec4 uHeat;       // heat, glow, flash, height
uniform vec4 uTime;       // phase, seconds, how fast it rolls, gone
uniform vec3 uBox;        // how far out, how high, land
uniform vec2 uLean;       // how far over it leans, by the metre up
uniform vec3 uSunDir, uSun, uSky, uGround, uDust, uCloud;
uniform float uPix;       // how wide a pixel is, a metre off

const float PI = 3.14159265;
float smin(float a, float b, float k) {
  float h = max(k - abs(a - b), 0.0) / k;
  return min(a, b) - h * h * k * 0.25;
}
// How far off a squashed ring is, near enough: told short, a line of sight that
// skims one spends all its steps on it and never gets to what is behind.
float squashed(vec2 p, vec2 r) {
  float a = length(p / r), b = length(p / (r * r));
  return a * (a - 1.0) / max(b, 1e-6);
}
// Where p is in the cloud before its lumps are put on it. x: how far outside
// its surface (metres; inside is less than nothing), y: how big its lumps are
// there, z: which part (0 cap, 1 stem, 2 along the ground, 3 smooth white
// condensation), w: how solid.
vec4 body(vec3 p) {
  float r = length(p.xz), y = p.y;
  vec4 o = vec4(1e5, 1.0, 0.0, 1.0);
  if (uStem.w > 0.0) {
    // The ring rolled over on itself, with the crown domed over it.
    vec2 q = vec2(r - uCap.x, (y - uCap.y) * uCap.z / uCap.w);
    float cap = length(q) - uCap.z;
    vec2 e = vec2(r / (uCap.x + uCap.z * 0.45), (y - uCap.y - uCap.w * 0.10) / (uCap.w * 1.16));
    float crown = (length(e) - 1.0) * uCap.w * (y > uCap.y ? 1.0 : 1.6);
    cap = smin(cap, crown, uCap.z * 0.45);
    // The stem: drawn in at the waist, wide at the foot, opening into the cap.
    float v = clamp(y / max(uStem.y, 1.0), 0.0, 1.0);
    float lo = 1.0 - v;
    float rs = uStem.x * (0.72 + uStem.z * (0.75 * v * v * v + 1.5 * lo * lo * lo * lo * lo) + 0.28 * lo);
    float stem = max(r - rs, y - uStem.y);
    float d = smin(cap, stem, uCap.z * 0.35);
    float s = smoothstep(-0.25 * uCap.z, 0.35 * uCap.z, cap - stem);
    o = vec4(d, mix(uCap.z, uStem.x * 1.15, s), s > 0.5 ? 1.0 : 0.0, uStem.w);
  }
  // Heaped round its foot.
  if (uSkirt.y > 1.0) {
    float x = r / uSkirt.x;
    float d = (y - uSkirt.y * exp(-x * x * 1.6) * 1.25 + uSkirt.y * 0.12) * 0.75;
    // No further out than there is any of it.
    d = max(d, r - uSkirt.x * 1.45);
    if (d < o.x) o = vec4(smin(d, o.x, 80.0), uSkirt.y * 0.95, 2.0, max(o.w * step(o.x, 0.0), 0.85));
  }
  // Rolling out along the ground: a fat rim, and what it leaves lying behind it.
  if (uSurge.w > 0.0) {
    // Further out and higher on some bearings than on others.
    vec2 w = p.xz / max(uSurge.x, 1.0);
    float uneven = 0.5 * sin(w.x * 4.1 + 1.3) * sin(w.y * 3.7 + 0.4) + 0.5 * sin(w.x * 7.3 - w.y * 5.9 + 2.0);
    float H = uSurge.y * (1.0 + 0.55 * uneven), X = uSurge.x * (1.0 + 0.10 * uneven);
    float d = squashed(vec2(r - X, y - H * 0.2), vec2(uSurge.z, H));
    float back = max(y - H * 0.62 * exp(-1.1 * (1.0 - r / X)), r - X);
    d = smin(d, back, H * 0.6);
    if (d < o.x) o = vec4(d, H * 0.95, 2.0, uSurge.w);
  }
  // The foot of the shock.
  if (uRing.w > 0.0) {
    float d = squashed(vec2(r - uRing.x, y), vec2(uRing.z, uRing.y));
    if (d < o.x) o = vec4(d, uRing.y * 1.2, 2.0, uRing.w);
  }
  // Damp air made cloud: the collar, and Baker's dome.
  if (uCollar.w > 0.0) {
    float up = r - uCollar.x;
    vec2 q = vec2(max(abs(up) - uCollar.x * 0.42, 0.0), y - uCollar.y + up * 0.30 + up * up * 0.00022);
    float d = length(q) - uCollar.z * (0.35 + 0.65 * smoothstep(uCollar.x * 1.42, uCollar.x * 0.7, r));
    if (d < o.x) o = vec4(d, uCollar.z * 1.1, 3.0, uCollar.w * 0.55);
  }
  if (uDome.w > 0.0) {
    vec2 q = vec2(r / uDome.x, max(y, 0.0) / uDome.y);
    float l = length(q);
    float d = max((l - 1.0) * uDome.y, -(l - 0.72) * uDome.y);
    // Clearing from the top down.
    d = max(d, (y / uDome.y - uDome.z) * uDome.y * 0.8);
    // The mist it stands in, flat on the water.
    d = min(d, max((y - uDome.y * 0.055) * 0.9, r - uDome.x * 1.12));
    if (d < o.x) o = vec4(d, uDome.y * 0.15, 3.0, uDome.w);
  }
  return o;
}
// The way the cloud is turning over at p, metres a second: up the middle, out
// over the top, down the outside; and out along the ground.
vec3 flow(vec3 p, float part) {
  float r = max(length(p.xz), 1.0);
  vec2 out2 = p.xz / r;
  if (part < 0.5) {
    vec2 d = vec2(r - uCap.x, p.y - uCap.y);
    float w = uTime.z * exp(-dot(d, d) / (uCap.z * uCap.z * 5.0));
    return vec3(out2 * d.y * w * smoothstep(0.0, uCap.x * 0.7 + 60.0, r), -d.x * w).xzy;
  }
  if (part < 1.5) return vec3(-out2.y, 0.0, out2.x) * 5.0;
  if (part < 2.5) return vec3(out2.x, 0.12, out2.y) * 26.0;
  return vec3(0.0);
}
const float T = 9.0;   // how long the lumps are carried before they are let go
// The noise at p, carried along with the cloud: two copies of it, each carried
// a while and swapped for a fresh one while the other is showing.
vec4 lumps(vec3 p, float part, float mul, vec3 fl) {
  vec3 q = p;
  // One size to a part, the same all over it: a size that changed from place
  // to place would comb the lumps out into ripples.
  float size = part < 0.5 ? uCap.z : part < 1.5 ? uStem.x * 1.15 : part < 2.5 ? max(uSurge.y * 1.1, uSkirt.y * 0.7) : uDome.w > 0.0 ? uDome.y * 0.15 : uCollar.z * 1.1;
  float L = size * 2.3;
  if (part < 0.5) q.y -= uCap.y;
  else if (part < 1.5) { q.y = (q.y - uSkirt.w) * mix(0.30, 0.62, uBox.z); }
  else if (part > 2.5) { L = size * 7.0; q.y *= 1.25; }
  float f1 = uTime.x, f2 = fract(uTime.x + 0.5);
  float w = abs(1.0 - 2.0 * f1);
  vec4 a = texture(uNoise, (q - fl * (f1 - 0.5) * T) / L * mul);
  vec4 b = texture(uNoise, (q - fl * (f2 - 0.5) * T) / L * mul + vec3(0.37, 0.71, 0.13));
  // (Blended noise is flatter noise: its contrast is put back.)
  float c = 1.0 / sqrt(w * w + (1.0 - w) * (1.0 - w));
  return (mix(a, b, w) - 0.5) * c + 0.5;
}
// How far its lumps stand out, by its part.
float reachOf(vec4 b) { return b.y * (b.z > 2.5 ? 0.45 : b.z > 1.5 ? 0.72 : b.z > 0.5 ? 0.55 : 0.62); }

// How thick the cloud is at p, 0 to 1. fine: with its small folds. hollow
// comes back as how deep in a fold it is.
float clearBy;   // how far outside the lumps that point was, metres
float thick(vec3 p, bool fine, float far, out vec4 b, out float hollow, out float in01) {
  b = body(p);
  hollow = 0.0; in01 = 0.0;
  float amp = reachOf(b);
  if (b.x > amp) return 0.0;
  vec3 fl = flow(p, b.z);
  vec4 n = lumps(p, b.z, 1.0, fl);
  bool mist = b.z > 2.5;
  float up = mist ? (n.g - 0.5) * 1.5 : (n.r - 0.42) * 1.35 + (n.g - 0.5) * 0.75;
  // Lumps on it, not holes through it.
  if (!mist) up = max(up, -0.42);
  float d = b.x - up * amp;
  hollow = 1.0 - n.r;
  clearBy = d;
  float fuzz = mist ? b.y * 0.9 : max(b.y * 0.07, far * uPix * 1.2);
  if (fine && !mist && d < amp * 0.4) {
    vec4 m = lumps(p, b.z, 3.7, fl);
    // Finer than a pixel, it is left out rather than let sparkle.
    float see = 1.0 - smoothstep(0.02, 0.10, far * uPix / b.y);
    d -= ((m.r - 0.45) * 0.17 + (m.b - 0.40) * 0.13 * see) * b.y;
    hollow = mix(hollow, 1.0 - m.r, 0.45);
  }
  in01 = clamp(-d / b.y, 0.0, 1.0);
  float den = clamp(-d / fuzz, 0.0, 1.0);
  // Going: it thins from its folds, and from its edges in.
  float gone = uTime.w;
  if (gone > 0.0) den *= smoothstep(gone * 1.15 - 0.15, gone * 1.15 + 0.25, n.r * 0.75 + n.g * 0.4 + in01 * 0.35) * (1.0 - gone * 0.6);
  return den * den * (3.0 - 2.0 * den) * b.w;
}
// Burning gas by how hot it is: dull red, orange, yellow, white.
vec3 burning(float h) {
  h = max(h, 0.0);
  return vec3(1.0, 0.34 * h * (0.55 + 0.45 * h), 0.085 * h * h * h) * h * h * 7.0;
}
void main() {
  oCol = vec4(0.0); oAt = vec4(0.0);
  // Every other pixel, like the squares of one colour on a chessboard: this
  // frame's are the ones the last frame left.
  ivec2 at = ivec2(gl_FragCoord.xy);
  vec2 full2 = vec2(float(at.x * 2 + ((at.y + int(uFrame)) & 1)) + 0.5, gl_FragCoord.y);
  vec2 ndc = (full2 + uJit) / uRes * 2.0 - 1.0;
  vec4 f = uInvVP * vec4(ndc, 1.0, 1.0);
  vec3 rd = normalize(f.xyz / f.w);
  // Leaned over on the wind: the line of sight is leaned back instead.
  vec3 ro = uEye - vec3(uLean.x, 0.0, uLean.y) * uEye.y;
  vec3 dir = rd - vec3(uLean.x, 0.0, uLean.y) * rd.y;
  // In and out of the drum it all stands in.
  float a = dot(dir.xz, dir.xz), hb = dot(ro.xz, dir.xz), c = dot(ro.xz, ro.xz) - uBox.x * uBox.x;
  float disc = hb * hb - a * c;
  if (disc <= 0.0) return;
  disc = sqrt(disc);
  float t0 = (-hb - disc) / a, t1 = (-hb + disc) / a;
  float ty0 = -ro.y / dir.y, ty1 = (uBox.y - ro.y) / dir.y;
  t0 = max(max(t0, min(ty0, ty1)), 0.0);
  t1 = min(t1, max(ty0, ty1));
  if (t1 <= t0) return;
  // A different place to start for every pixel and every frame.
  float dith = fract(52.9829189 * fract(dot(full2, vec2(0.06711056, 0.00583715))) + uFrame * 0.61803399);
  float cosA = dot(rd, uSunDir);
  // Light comes on through a cloud more than it is thrown aside.
  float hg = (1.0 - 0.42) / pow(1.0 + 0.42 - 1.296 * cosA, 1.5);
  float phase = 0.82 + 0.30 * hg;
  vec3 sum = vec3(0.0);
  float left = 1.0, dSum = 0.0, d2 = 0.0, wSum = 0.0;
  float t = t0, first = 1.0;
  float land = uBox.z;
  for (int i = 0; i < STEPS; i++) {
    if (t >= t1 || left < 0.03) break;
    vec3 p = ro + dir * t;
    vec4 b = body(p);
    float amp = reachOf(b);
    float least = max(t * uPix * 1.5, 6.0);
    if (b.x > amp) {
      // Clear air: as far as there is nothing.
      float s = max((b.x - amp) * 0.85, least * 2.0);
      t += s;
      continue;
    }
    // A step the size of its lumps' detail, longer the less there is to see.
    float step1 = max(b.y * (b.z > 2.5 ? 0.22 : b.z > 1.5 ? 0.17 : 0.095), least * 2.0) * mix(2.8, 1.0, left);
    if (first > 0.5) { t += step1 * dith; first = 0.0; p = ro + dir * t; }
    float hollow, in01;
    float den = thick(p, true, t, b, hollow, in01);
    // In among its lumps but in the clear: on to the next of them.
    if (den <= 0.0) step1 = max(step1, clearBy * 0.7);
    if (den > 0.004) {
      bool mist = b.z > 2.5;
      float ext = (mist ? 1.4 : b.z > 1.5 ? 2.0 : 6.0) / b.y;
      float da = 1.0 - exp(-den * ext * step1);
      // The sun, through what of the cloud is in its way.
      float tau = 0.0, s0 = 0.0;
      vec3 sd = uSunDir - vec3(uLean.x, 0.0, uLean.y) * uSunDir.y;
      // (Fewer looks at it from what is mostly hidden, or thin anyway.)
      int suns = mist || left * da < 0.06 ? 2 : b.z > 1.5 ? min(SUNS, 3) : SUNS;
      for (int j = 0; j < suns; j++) {
        if (tau > 7.0) break;
        float s1 = b.y * (0.10 + 0.34 * float(j) + 0.20 * float(j * j)) * (1.0 + 0.25 * dith);
        vec4 bb; float hh, ii;
        tau += thick(p + sd * (s0 + s1) * 0.5, false, t, bb, hh, ii) * (s1 - s0) * 2.6 / b.y;
        s0 = s1;
      }
      // It is thrown about inside, and some of it finds a way round.
      float sun = 0.60 * exp(-tau * 1.15) + 0.27 * exp(-tau * 0.30) + 0.13 * exp(-tau * 0.075);
      // The sky's, less in the folds, less on what faces down.
      float open = mix(1.0, 0.42, smoothstep(0.35, 0.85, hollow)) * mix(1.0, 0.55, smoothstep(0.0, 0.5, in01));
      float high = b.z < 0.5 ? smoothstep(-0.9, 0.7, (p.y - uCap.y) / uCap.w) : smoothstep(-0.1, 1.2, p.y / (b.y * 2.0)) * 0.75;
      vec3 amb = mix(uGround, uSky, 0.25 + 0.75 * high) * open;
      // What it is made of: dirt off the ground, and cloud where it has
      // drawn damp air up high enough to freeze.
      float dirty = b.z > 2.5 ? 0.0 : b.z > 0.5 ? 1.0 : mix(0.85, 0.55, high);
      vec3 alb = mix(uCloud, uDust, dirty);
      if (b.z < 0.5) alb = mix(alb, uCloud, uTime.w * 0.3 + uSkirt.z * (0.35 + 0.65 * high));
      alb *= 0.86 + 0.28 * (1.0 - hollow);
      vec3 lit = alb * (uSun * sun * phase + amb);
      // The fire in it.
      if (uHeat.y > 0.003) {
        float rr = length(p.xz);
        vec2 q = vec2(rr - uCap.x * land, p.y - uHeat.w);
        float R = land > 0.5 ? uCap.z : 330.0;
        float dc = length(q) / R;
        // Hottest at the heart of the ring, coming out through the folds of
        // the belly as the skin over it cools to smoke.
        float under = land > 0.5 ? smoothstep(0.9, -0.7, (p.y - uCap.y) / uCap.w) : 1.0;
        float skin = smoothstep(0.44, 0.86, hollow * 0.92 + in01 * 0.55 + uHeat.z * 0.9);
        float h = uHeat.x * (1.28 - 0.62 * dc) * mix(skin, 1.0, clamp(uHeat.x * 1.6 - 1.0, 0.0, 1.0)) * mix(0.55, 1.0, under);
        // Drawn down into the top of the stem.
        if (b.z > 0.5 && b.z < 1.5) h *= 0.35 + 0.65 * smoothstep(uStem.y * 0.45, uStem.y, p.y);
        if (b.z > 1.5) h *= 0.0;
        lit = mix(lit, lit * 0.35, clamp(h, 0.0, 1.0)) + burning(h) * (0.25 + 0.75 * uHeat.y) * (1.0 + 9.0 * uHeat.z);
        // And its light on the smoke, dust and mist round it.
        float dd = max(length(q) - R * 0.45, 0.0) / R;
        lit += alb * vec3(1.0, 0.40 + 0.35 * uHeat.z, 0.13 + 0.5 * uHeat.z) * uHeat.y * (0.85 + 26.0 * uHeat.z) / (1.0 + dd * dd * 2.6) * open * open;
      }
      sum += left * da * lit;
      float w = left * da;
      dSum += w * t; d2 += w * t * t; wSum += w;
      left *= 1.0 - da;
    }
    t += step1;
  }
  float cover = 1.0 - left;
  if (cover < 0.004) return;
  // The last of it: a line all but stopped is stopped.
  float full = min(1.0, cover * 1.032);
  sum *= full / cover;
  float mean = dSum / wSum;
  float spread = sqrt(max(d2 / wSum - mean * mean, 0.0));
  sum = min(sum, vec3(60.0));
#ifdef LDR
  sum = sum / (1.0 + max(sum.r, max(sum.g, sum.b)));
#endif
  oCol = vec4(sum, full);
  oAt = vec4(mean * uK / FAR, spread * uK / FAR, 0.0, 1.0) * full;
}`;

const RESOLVE_FRAG = /* glsl */`
precision highp float;
in vec2 vUv;
layout(location = 0) out vec4 oCol;
layout(location = 1) out vec4 oAt;
uniform sampler2D uNowC, uNowD, uWasC, uWasD;
uniform mat4 uInvVP, uWasVP;   // both about the eye as it is now
uniform int uOdd;
uniform float uNew;            // how much of this frame's picture is taken
void main() {
  // The march has every other pixel of this one (see its chessboard).
  ivec2 px = ivec2(gl_FragCoord.xy), top = textureSize(uNowC, 0) - 1;
  int odd = (px.y + uOdd) & 1;
  bool mine = (px.x & 1) == odd;
  ivec2 h = ivec2(px.x >> 1, px.y);
  // Round about: its own neighbours in the half picture.
  vec4 m1 = vec4(0.0), m2 = vec4(0.0), ds = vec4(0.0);
  for (int y = -1; y <= 1; y++) for (int x = -1; x <= 1; x++) {
    ivec2 q = clamp(h + ivec2(x, y), ivec2(0), top);
    vec4 s = texelFetch(uNowC, q, 0);
    m1 += s; m2 += s * s;
    ds += texelFetch(uNowD, q, 0);
  }
  m1 /= 9.0;
  vec4 sg = sqrt(max(m2 / 9.0 - m1 * m1, 0.0)) * 1.6;
  vec4 c, d;
  if (mine) { c = texelFetch(uNowC, h, 0); d = texelFetch(uNowD, h, 0); } else {
    // One the march left out: between the two either side of it.
    ivec2 a = clamp(ivec2((px.x - 1) >> 1, px.y), ivec2(0), top), b = clamp(ivec2((px.x + 1) >> 1, px.y), ivec2(0), top);
    c = 0.5 * (texelFetch(uNowC, a, 0) + texelFetch(uNowC, b, 0));
    d = 0.5 * (texelFetch(uNowD, a, 0) + texelFetch(uNowD, b, 0));
  }
  float k = uNew;
  vec4 wc = vec4(0.0), wd = vec4(0.0);
  if (k < 1.0) {
    k = mine ? min(1.0, k * 1.6) : k * 0.4;
    float far = ds.a > 0.0 ? ds.r / ds.a * FAR : FAR * 0.5;
    vec4 f = uInvVP * vec4(vUv * 2.0 - 1.0, 1.0, 1.0);
    vec4 was = uWasVP * vec4(normalize(f.xyz / f.w) * far, 1.0);
    vec2 uv = was.xy / was.w * 0.5 + 0.5;
    if (was.w <= 0.0 || uv.x < 0.0 || uv.y < 0.0 || uv.x > 1.0 || uv.y > 1.0) k = 1.0;
    else { wc = clamp(texture(uWasC, uv), max(m1 - sg, 0.0), m1 + sg); wd = texture(uWasD, uv); }
  }
  oCol = mix(wc, c, k);
  oAt = mix(wd, d, k);
}`;

const LAY_VERT = /* glsl */`
attribute float slice;
uniform float uLayers;
uniform vec4 uRect;
varying vec2 vAt;
flat varying float vS;
void main() {
  vec2 q = mix(uRect.xy, uRect.zw, position.xy + 0.5);
  vAt = q * 0.5 + 0.5;
  // From the back of the cloud (0) to its front (1).
  vS = (slice + 0.5) / uLayers;
  gl_Position = vec4(q, 0.0, 1.0);
}`;
const LAY_FRAG = /* glsl */`
uniform sampler2D uC, uD;
uniform vec2 uSize;
uniform mat4 uIP;         // out of the screen, into the eye's own frame
uniform mat4 projectionMatrix;
uniform mat4 uCamW;
uniform vec3 uHaze;
uniform float uHazeD;
uniform float uLayers;
varying vec2 vAt;
flat varying float vS;
// Between the small picture's points on a curve, not a straight line: a
// straight one shows them as little diamonds along every edge.
vec4 look(sampler2D s, vec2 uv) {
  vec2 p = uv * uSize, c = floor(p - 0.5) + 0.5, f = p - c;
  vec2 w0 = f * (-0.5 + f * (1.0 - 0.5 * f)), w1 = 1.0 + f * f * (-2.5 + 1.5 * f);
  vec2 w2 = f * (0.5 + f * (2.0 - 1.5 * f)), w3 = f * f * (-0.5 + 0.5 * f);
  vec2 w12 = w1 + w2, a = (c - 1.0) / uSize, b = (c + w2 / w12) / uSize, d = (c + 2.0) / uSize;
  vec4 r = texture2D(s, vec2(b.x, a.y)) * w12.x * w0.y + texture2D(s, vec2(a.x, b.y)) * w0.x * w12.y
    + texture2D(s, b) * w12.x * w12.y + texture2D(s, vec2(d.x, b.y)) * w3.x * w12.y
    + texture2D(s, vec2(b.x, d.y)) * w12.x * w3.y;
  return max(r / (w12.x * w0.y + w0.x * w12.y + w12.x * w12.y + w3.x * w12.y + w12.x * w3.y), 0.0);
}
#include <common>
void main() {
  vec4 at = texture2D(uD, vAt);
  if (at.a < 0.004) discard;
  // Down in it, it is soft and there are layers of it: the plain look will do.
  vec4 c = uLayers > 1.5 ? texture2D(uC, vAt) : look(uC, vAt);
  float A = min(c.a, 0.9999);
  if (A < 0.004) discard;
  vec3 col = c.rgb / c.a;
#ifdef LDR
  col = min(col, vec3(0.985));
  col = col / (1.0 - max(col.r, max(col.g, col.b)));
#endif
  float mean = at.r / at.a * FAR, deep = at.g / at.a * FAR;
  vec4 f = uIP * vec4(vAt * 2.0 - 1.0, 1.0, 1.0);
  vec3 rd = normalize(f.xyz / f.w);
  // The haze lies low: the top of a cloud miles high stands out of it.
  float up = max((uCamW * vec4(rd, 0.0)).y * mean, 1.0) / 1500.0;
  float hz = mean * uHazeD * (1.0 - exp(-up)) / up;
  col = mix(col, uHaze, 0.88 * (1.0 - exp(-hz * hz)));
  float a = 1.0 - pow(1.0 - A, 1.0 / uLayers);
  // Each layer at its own depth, from the back: what is in the cloud is seen
  // through as much of it as is in front.
  float dist = max(mean + deep * 1.25 * (1.0 - 2.0 * vS), 3.0);
  float z = rd.z * dist;
  float n = (projectionMatrix[2][2] * z + projectionMatrix[3][2]) / -z;
  gl_FragDepth = clamp(n * 0.5 + 0.5, 0.0, 0.9999995);
  gl_FragColor = vec4(col, 1.0);
  #include <tonemapping_fragment>
  #include <colorspace_fragment>
  gl_FragColor = vec4(gl_FragColor.rgb * a, a);
}`;

// The air itself lit by the fire: brightest where the eye looks closest past
// it, falling away with no edge anywhere.
const GLOW_VERT = /* glsl */`
varying vec2 vN;
uniform vec3 uAt;        // the fire, in the eye's frame
void main() {
  vN = position.xy * 2.0;
  vec4 c = projectionMatrix * vec4(uAt, 1.0);
  gl_Position = vec4(vN, clamp(c.z / c.w, -1.0, 0.999999), 1.0);
}`;
const GLOW_FRAG = /* glsl */`
uniform mat4 uIP;
uniform vec3 uAt;
uniform vec3 uGlow;
uniform float uR;
varying vec2 vN;
#include <common>
#include <dithering_pars_fragment>
void main() {
  vec4 f = uIP * vec4(vN, 1.0, 1.0);
  vec3 rd = normalize(f.xyz / f.w);
  float along = dot(uAt, rd);
  float h = sqrt(max(dot(uAt, uAt) - along * along, 0.0) + uR * uR);
  float e = (1.5707963 + atan(along / h)) * uR / h;
  gl_FragColor = vec4(uGlow * e * (0.35 + 0.65 * e), 1.0);
  #include <tonemapping_fragment>
  #include <colorspace_fragment>
  #include <dithering_fragment>
}`;

// ------------------------------------------------------------------ drawing

const FAR = '40000.0';
/** The picture's height in pixels at each preset, steps along a line of sight, and to the sun. */
const GRADES = [
  { upTo: 0.3, rows: 200, steps: 60, suns: 3, cube: 48, layers: 2 },   // potato
  { upTo: 0.6, rows: 250, steps: 72, suns: 3, cube: 64, layers: 2 },   // low
  { upTo: 1.2, rows: 320, steps: 90, suns: 4, cube: 64, layers: 3 },   // medium
  { upTo: 1.5, rows: 360, steps: 96, suns: 4, cube: 64, layers: 3 },   // Ultra Lite
  { upTo: 2.0, rows: 460, steps: 112, suns: 4, cube: 96, layers: 3 },   // high
  { upTo: Infinity, rows: 560, steps: 132, suns: 5, cube: 96, layers: 3 }, // Ultra
];
export const gradeFor = (particles = 1) => GRADES.find((g) => particles <= g.upTo);

const V = new THREE.Vector3(), V2 = new THREE.Vector2(), M = new THREE.Matrix4(), M2 = new THREE.Matrix4();
const CLEAR = new THREE.Color();
const CAM = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1);
const halton = (i, b) => { let f = 1, r = 0; for (; i > 0; i = Math.floor(i / b)) { f /= b; r += f * (i % b); } return r; };

function pass(frag, uniforms, defines = {}) {
  const mat = new THREE.ShaderMaterial({
    glslVersion: THREE.GLSL3, vertexShader: FULL_VERT, fragmentShader: frag, uniforms,
    defines: { FAR, ...defines }, depthTest: false, depthWrite: false, blending: THREE.NoBlending, toneMapped: false,
  });
  const mesh = new THREE.Mesh(new THREE.PlaneGeometry(2, 2), mat);
  mesh.frustumCulled = false;
  const scene = new THREE.Scene();
  scene.add(mesh);
  scene.matrixWorldAutoUpdate = false;
  return { scene, u: mat.uniforms, mat, mesh };
}
const v4 = () => ({ value: new THREE.Vector4() });
const col = () => ({ value: new THREE.Color() });
const tex = () => ({ value: null });

/** Draws every burst's cloud: one of these to a battle. */
export class NukeVolumes {
  constructor(grade = gradeFor(1)) {
    this.grade = grade;
    this.frame = 0;
    // Cut down while a burst is up if the frames are coming too slowly.
    this.scale = 1;
    this.slow = 0;
    this.last = 0;
    this.dead = false;
  }

  /** Can this card draw into half-float pictures? If not, plain ones do. */
  build(renderer) {
    if (this.march || this.dead) return;
    const gl = renderer.getContext();
    if (typeof WebGL2RenderingContext !== 'undefined' && !(gl instanceof WebGL2RenderingContext)) { this.dead = true; return; }
    this.half = !!(gl.getExtension('EXT_color_buffer_float') || gl.getExtension('EXT_color_buffer_half_float'));
    const G = this.grade, ldr = this.half ? {} : { LDR: '' };
    this.cube = new THREE.WebGL3DRenderTarget(G.cube, G.cube, G.cube, { depthBuffer: false });
    const T = this.cube.texture;
    T.format = THREE.RGBAFormat; T.type = THREE.UnsignedByteType;
    T.wrapS = T.wrapT = T.wrapR = THREE.RepeatWrapping;
    T.minFilter = T.magFilter = THREE.LinearFilter;
    T.generateMipmaps = false;
    this.baked = 0;
    this.bakePass = pass(NOISE_FRAG, { uZ: { value: 0 } });
    this.march = pass(MARCH_FRAG, {
      uNoise: { value: T }, uInvVP: { value: new THREE.Matrix4() }, uEye: { value: new THREE.Vector3() },
      uJit: { value: new THREE.Vector2() }, uRes: { value: new THREE.Vector2() }, uFrame: { value: 0 }, uK: { value: 1 },
      uCap: v4(), uStem: v4(), uSkirt: v4(), uSurge: v4(), uRing: v4(), uCollar: v4(), uDome: v4(), uHeat: v4(), uTime: v4(),
      uBox: { value: new THREE.Vector3() }, uLean: { value: new THREE.Vector2() }, uSunDir: { value: new THREE.Vector3() },
      uSun: col(), uSky: col(), uGround: col(), uDust: col(), uCloud: col(), uPix: { value: 0.002 },
    }, { STEPS: G.steps, SUNS: G.suns, ...ldr });
    this.mix = pass(RESOLVE_FRAG, {
      uNowC: tex(), uNowD: tex(), uWasC: tex(), uWasD: tex(),
      uInvVP: { value: new THREE.Matrix4() }, uWasVP: { value: new THREE.Matrix4() }, uNew: { value: 1 }, uOdd: { value: 0 },
    });
    this.now = this.picture(4, 4);
  }

  picture(w, h) {
    return new THREE.WebGLRenderTarget(w, h, {
      count: 2, type: this.half ? THREE.HalfFloatType : THREE.UnsignedByteType, format: THREE.RGBAFormat,
      depthBuffer: false, stencilBuffer: false, minFilter: THREE.LinearFilter, magFilter: THREE.LinearFilter, generateMipmaps: false,
    });
  }

  /** What one burst holds of its own: its layers in the scene, its glow, and its last two pictures. */
  part() {
    const G = this.grade, n = G.layers;
    const g = new THREE.InstancedBufferGeometry();
    g.setAttribute('position', new THREE.Float32BufferAttribute([-0.5, -0.5, 0, 0.5, -0.5, 0, 0.5, 0.5, 0, -0.5, 0.5, 0], 3));
    g.setIndex([0, 1, 2, 0, 2, 3]);
    g.setAttribute('slice', new THREE.InstancedBufferAttribute(Float32Array.from({ length: n }, (_, i) => i), 1));
    g.instanceCount = n;
    const lay = new THREE.Mesh(g, new THREE.ShaderMaterial({
      vertexShader: LAY_VERT, fragmentShader: LAY_FRAG,
      defines: { FAR, ...(this.half === false ? { LDR: '' } : {}) },
      uniforms: {
        uC: tex(), uD: tex(), uSize: { value: new THREE.Vector2(1, 1) }, uRect: { value: new THREE.Vector4(-1, -1, 1, 1) },
        uIP: { value: new THREE.Matrix4() }, uCamW: { value: new THREE.Matrix4() }, uHaze: col(), uHazeD: { value: 0 }, uLayers: { value: 1 },
      },
      transparent: true, depthWrite: false,
      blending: THREE.CustomBlending, blendEquation: THREE.AddEquation,
      blendSrc: THREE.OneFactor, blendDst: THREE.OneMinusSrcAlphaFactor,
      blendSrcAlpha: THREE.OneFactor, blendDstAlpha: THREE.OneMinusSrcAlphaFactor,
    }));
    const glow = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), new THREE.ShaderMaterial({
      vertexShader: GLOW_VERT, fragmentShader: GLOW_FRAG,
      uniforms: { uIP: { value: new THREE.Matrix4() }, uAt: { value: new THREE.Vector3(0, 0, -1) }, uGlow: col(), uR: { value: 100 } },
      transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, dithering: true,
    }));
    for (const m of [lay, glow]) {
      m.frustumCulled = false;
      m.visible = false;
      m.userData.alwaysDraw = true;
    }
    lay.renderOrder = 3;
    glow.renderOrder = 4;
    return { lay, glow, was: null, now: null, seen: 0, wasVP: new THREE.Matrix4(), wasEye: new THREE.Vector3(), shape: {} };
  }

  /** Draw with the renderer's own settings put back after. */
  aside(renderer, f) {
    const target = renderer.getRenderTarget(), auto = renderer.autoClear, xr = renderer.xr?.enabled;
    const shadow = renderer.shadowMap?.autoUpdate, need = renderer.shadowMap?.needsUpdate;
    const alpha = renderer.getClearAlpha();
    renderer.getClearColor(CLEAR);
    renderer.autoClear = false;
    renderer.setClearColor(0x000000, 0);
    if (renderer.xr) renderer.xr.enabled = false;
    if (renderer.shadowMap) { renderer.shadowMap.autoUpdate = false; renderer.shadowMap.needsUpdate = false; }
    try { f(); } finally {
      renderer.autoClear = auto;
      renderer.setClearColor(CLEAR, alpha);
      if (renderer.xr) renderer.xr.enabled = xr;
      if (renderer.shadowMap) { renderer.shadowMap.autoUpdate = shadow; renderer.shadowMap.needsUpdate = need; }
      renderer.setRenderTarget(target);
    }
  }

  /**
   * The block of noise, some of it a frame: made on the graphics card while
   * the battle is starting, not in the frame a bomb goes off.
   */
  bake(renderer, layers) {
    const n = this.grade.cube;
    // A graphics context lost and given back has none of it any more.
    const card = () => renderer.properties?.get(this.cube.texture)?.__webglTexture || null;
    if (away(renderer)) return;
    if (this.baked >= n) {
      if (card() === this.card) return;
      this.baked = 0;
    } else if (this.baked && card() !== this.part) this.baked = 0;
    this.aside(renderer, () => {
      for (let i = 0; i < layers && this.baked < n; i++, this.baked++) {
        this.bakePass.u.uZ.value = (this.baked + 0.5) / n;
        renderer.setRenderTarget(this.cube, this.baked);
        renderer.render(this.bakePass.scene, CAM);
      }
    });
    this.part = card();
    if (this.baked >= n) this.card = this.part;
  }

  /** Compile what the clouds are drawn with, in the background. */
  compile(renderer) {
    this.build(renderer);
    if (this.dead) return;
    for (const p of [this.march, this.mix]) {
      try { (renderer.compileAsync ? renderer.compileAsync(p.scene, CAM) : renderer.compile(p.scene, CAM))?.catch?.(() => {}); } catch { /* when first drawn */ }
    }
  }

  /** How fast the frames are coming, and a smaller picture if that is too slowly. */
  pace(now) {
    const ms = now - this.last;
    this.last = now;
    if (!(ms > 0 && ms < 400)) return;
    this.ema = this.ema ? this.ema * 0.92 + ms * 0.08 : ms;
    this.slow = this.ema > 34 ? this.slow + ms : 0;
    if (this.slow > 700 && this.scale > 0.55) { this.scale = Math.max(0.55, this.scale * 0.82); this.slow = 0; }
  }

  /**
   * Draw each burst's picture for this frame. Before the scene is drawn, with
   * the camera where it will be for it. `light` is the sun and sky.
   */
  prepare(renderer, camera, live, light, { fog = null, wind = null, off = false } = {}) {
    if (!live.length) {
      this.scale = 1; this.ema = 0; this.slow = 0;
      if (this.march && !this.dead) this.bake(renderer, 4);
      return;
    }
    this.build(renderer);
    if (this.dead || off) { for (const n of live) n.vol.lay.visible = n.vol.glow.visible = false; return; }
    this.bake(renderer, this.grade.cube);
    this.pace(performance.now());
    camera.updateMatrixWorld();
    this.frame++;
    const buf = renderer.getDrawingBufferSize(V2);
    // Several in the sky share what one would be drawn with.
    const rows = Math.min(buf.y, this.grade.rows * this.scale / Math.sqrt(Math.min(4, live.length)));
    const h = Math.max(32, Math.round(rows / 4) * 4), w = Math.max(32, Math.round(h * buf.x / Math.max(1, buf.y) / 2) * 2);
    // Where the camera looks, about the eye itself: miles from the middle of
    // the map the numbers would run out otherwise.
    M.copy(camera.matrixWorldInverse).setPosition(0, 0, 0);
    const vp = M2.multiplyMatrices(camera.projectionMatrix, M).clone();
    const inv = vp.clone().invert();
    const ip = camera.projectionMatrixInverse;
    const eye = camera.position;
    this.aside(renderer, () => {
      for (const n of live) this.one(renderer, camera, n, { w, h, vp, inv, ip, eye, light, fog, wind });
    });
  }

  /** The part of the screen a burst can be on, as clip space x0, y0, x1, y1; null when none of it. */
  rect(n, S, lean, vp, eye) {
    const k = n.k, R = S.outR * k, H = S.outH * k;
    const lx = lean.x * H, lz = lean.y * H;
    let x0 = 1, y0 = 1, x1 = -1, y1 = -1, ahead = 0;
    const e = vp.elements;
    for (let i = 0; i < 8; i++) {
      const up = i & 4 ? 1 : 0;
      const x = n.x + (i & 1 ? R : -R) + lx * up - eye.x, y = n.y + H * up - eye.y, z = n.z + (i & 2 ? R : -R) + lz * up - eye.z;
      const cw = e[3] * x + e[7] * y + e[11] * z + e[15];
      if (cw < 1) continue;
      ahead++;
      const cx = (e[0] * x + e[4] * y + e[8] * z + e[12]) / cw, cy = (e[1] * x + e[5] * y + e[9] * z + e[13]) / cw;
      x0 = Math.min(x0, cx); y0 = Math.min(y0, cy); x1 = Math.max(x1, cx); y1 = Math.max(y1, cy);
    }
    if (!ahead) return null;
    if (ahead < 8) return [-1, -1, 1, 1];
    x0 = Math.max(-1, x0); y0 = Math.max(-1, y0); x1 = Math.min(1, x1); y1 = Math.min(1, y1);
    return x1 > x0 && y1 > y0 ? [x0, y0, x1, y1] : null;
  }

  one(renderer, camera, n, { w, h, vp, inv, ip, eye, light: L, fog, wind }) {
    const P = n.vol, S = shapeOf(n.t, n.land, P.shape), t = n.t, k = n.k;
    // Leaning on the wind, the more the longer it has been up.
    const lean = P.lean || (P.lean = new THREE.Vector2());
    lean.set(wind?.x || 0, wind?.z || 0).multiplyScalar(Math.min(0.02, t / 9000));
    if (lean.length() > 0.3) lean.setLength(0.3);

    // The air lit by the fire.
    const lum = S.glow * (n.land ? 1 : 0.8);
    P.glow.visible = lum > 0.05;
    if (P.glow.visible) {
      const u = P.glow.material.uniforms;
      u.uAt.value.set(n.x, n.y + S.fireY * k, n.z).applyMatrix4(camera.matrixWorldInverse);
      if (u.uAt.value.z > -5 && u.uAt.value.length() > 3000 * k) P.glow.visible = false;
      u.uIP.value.copy(ip);
      u.uR.value = (260 + 200 * S.flash) * k;
      u.uGlow.value.setRGB(1, 0.42 + 0.45 * S.flash, 0.16 + 0.7 * S.flash).multiplyScalar(lum * (0.030 + 1.3 * S.flash));
    }

    const box = this.rect(n, S, lean, vp, eye);
    P.lay.visible = !!box;
    if (!box) { P.seen = 0; return; }
    if (this.now.width !== w / 2 || this.now.height !== h) this.now.setSize(w / 2, h);
    if (!P.now) { P.now = this.picture(w, h); P.was = this.picture(w, h); }
    if (P.now.width !== w || P.now.height !== h) { P.now.setSize(w, h); P.was.setSize(w, h); P.seen = 0; }

    // Only the part of the picture it is on is worked out.
    const px = Math.max(0, Math.floor((box[0] * 0.5 + 0.5) * w) - 2), py = Math.max(0, Math.floor((box[1] * 0.5 + 0.5) * h) - 2);
    const pw = Math.min(w, Math.ceil((box[2] * 0.5 + 0.5) * w) + 2) - px, ph = Math.min(h, Math.ceil((box[3] * 0.5 + 0.5) * h) + 2) - py;
    const draw = (target, p, by) => {
      target.scissorTest = false;
      renderer.setRenderTarget(target);
      renderer.clear(true, false, false);
      target.scissor.set(Math.floor(px / by), py, Math.ceil(pw / by) + (by > 1 ? 1 : 0), ph);
      target.scissorTest = true;
      renderer.setRenderTarget(target);
      renderer.render(p.scene, CAM);
      target.scissorTest = false;
    };

    const u = this.march.u;
    const i = this.frame % 16 + 1;
    u.uInvVP.value.copy(inv);
    u.uEye.value.set(eye.x - n.x, eye.y - n.y, eye.z - n.z).divideScalar(k);
    u.uJit.value.set(halton(i, 2) - 0.5, halton(i, 3) - 0.5);
    u.uRes.value.set(w, h);
    u.uFrame.value = this.frame % 64;
    u.uK.value = k;
    u.uPix.value = 2 / (camera.projectionMatrix.elements[5] * h);
    u.uCap.value.set(S.capR, S.capY, S.capA, S.capB);
    u.uStem.value.set(S.stem, S.stemTop, S.flare, S.capD);
    u.uSkirt.value.set(S.skirtR, S.skirtH, S.white, S.up);
    u.uSurge.value.set(S.surgeR, S.surgeH, S.surgeW, S.surgeD);
    u.uRing.value.set(S.ringR, S.ringH, S.ringW, S.ringD);
    u.uCollar.value.set(S.collarR, S.collarY, S.collarH, S.collarD);
    u.uDome.value.set(S.domeR, S.domeH, S.domeTop, S.domeD);
    u.uHeat.value.set(S.heat, S.glow, S.flash, S.fireY);
    u.uTime.value.set((t / 9) % 1, t, n.land ? 0.05 + 0.20 * Math.exp(-t / 45) : 0.10 * Math.exp(-t / 20), S.gone);
    u.uBox.value.set(S.outR, S.outH, n.land ? 1 : 0);
    u.uLean.value.copy(lean);
    u.uSunDir.value.copy(L.dir);
    u.uSun.value.copy(L.sun).multiplyScalar(0.40);
    u.uSky.value.copy(L.sky).multiplyScalar(0.36);
    u.uGround.value.copy(L.ground).multiplyScalar(0.34);
    if (n.land) { u.uDust.value.setRGB(0.36, 0.285, 0.215); u.uCloud.value.setRGB(0.80, 0.77, 0.74); } else {
      u.uDust.value.setRGB(0.70, 0.73, 0.75); u.uCloud.value.setRGB(0.90, 0.92, 0.93);
    }
    draw(this.now, this.march, 2);

    const m = this.mix.u;
    [P.now, P.was] = [P.was, P.now];
    m.uNowC.value = this.now.textures[0]; m.uNowD.value = this.now.textures[1];
    m.uWasC.value = P.was.textures[0]; m.uWasD.value = P.was.textures[1];
    m.uInvVP.value.copy(inv);
    // The last camera, about the eye as it is now.
    V.copy(eye).sub(P.wasEye);
    m.uWasVP.value.copy(P.wasVP).multiply(M.makeTranslation(V.x, V.y, V.z));
    // Fast at first, when nothing is where it was a frame ago.
    m.uNew.value = P.seen ? (t < 1.5 ? 0.5 : t < 6 ? 0.2 : 0.1) : 1;
    m.uOdd.value = this.frame % 64;
    draw(P.now, this.mix, 1);
    P.wasVP.copy(vp);
    P.wasEye.copy(eye);
    P.seen++;

    const q = P.lay.material.uniforms;
    q.uC.value = P.now.textures[0]; q.uD.value = P.now.textures[1];
    q.uSize.value.set(w, h);
    q.uRect.value.fromArray(box);
    q.uIP.value.copy(ip);
    q.uCamW.value.copy(camera.matrixWorld);
    q.uHaze.value.copy(fog?.color || L.sky);
    q.uHazeD.value = fog?.density || 0;
    // In it or near it, ships stand among the mist: it is laid in layers. From
    // miles off once will do, and drawn sharper.
    const off = Math.hypot(eye.x - n.x, eye.z - n.z) - Math.max(S.surgeD > 0.02 ? S.surgeR + S.surgeW : 0, S.skirtR * 1.4) * k;
    const passing = S.ringD > 0.02 && Math.abs(Math.hypot(eye.x - n.x, eye.z - n.z) - S.ringR * k) < 900 * k;
    const layers = off < 700 * k || passing ? this.grade.layers : 1;
    P.lay.geometry.instanceCount = layers;
    q.uLayers.value = layers;
  }

  /** A burst has gone: its pictures are let go, its layers kept for the next. */
  rest(P) {
    P.lay.visible = P.glow.visible = false;
    P.now?.dispose(); P.was?.dispose();
    P.now = P.was = null;
    P.seen = 0;
    P.lay.material.uniforms.uC.value = P.lay.material.uniforms.uD.value = null;
  }

  disposePart(P) {
    this.rest(P);
    for (const m of [P.lay, P.glow]) { m.geometry.dispose(); m.material.dispose(); }
  }

  dispose() {
    this.now?.dispose(); this.cube?.dispose();
    for (const p of [this.march, this.mix, this.bakePass]) { p?.mat.dispose(); p?.mesh.geometry.dispose(); }
    this.now = this.cube = this.march = this.mix = this.bakePass = null;
    this.dead = true;
  }
}
