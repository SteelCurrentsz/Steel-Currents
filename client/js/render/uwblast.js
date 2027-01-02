// An explosion under the water, as it is seen under the water: a torpedo's
// warhead, a depth charge, a Hedgehog's or an RBU's bomb.
//
// What happens is well known, because navies measured it with pressure gauges
// and high-speed cameras in the 1940s. The charge goes off in a flash, and
// the shock front leaves it at the speed of sound in water, ~1,500 m/s, as a
// thin shell. Behind it the gas of the explosion is a bubble that keeps
// growing long after, overshooting until the water's pressure stops it at
// its greatest radius, then collapses again, faster, to a fraction of that
// size, rebounds, and pulses like that two or three times, each pulse
// smaller and shorter. It climbs at every collapse. Its size and period come
// from the charge W (kg of TNT) and the depth D (m), with the atmosphere's
// 10 m of water added to the depth:
//
//   Rmax = 3.38 (W / (D + 10))^(1/3)  m        T = 2.11 W^(1/3) / (D + 10)^(5/6)  s
//
// so a Mk 6's 136 kg at 30 m makes a bubble ten metres across that pulses
// twice a second, and a torpedo's 300 kg at 4 m a bubble far bigger than the
// depth it went off at: that one does not pulse, it vents straight up
// through the surface, which is the column seen from a bridge. Once it has
// pulsed out (or vented) the gas breaks up into a cloud of bubbles of every
// size, which climb to the surface and leave it boiling white.
//
// What it looks like is what light does at its skin. From water into gas, light
// that comes in at more than 49 degrees off square is thrown back whole, so the
// outer third of a gas bubble is a mirror of the sea round it, bright on top
// and dark below. The skin is rippled fine all over, so the mirror is a frosted
// one: high-speed photographs (Li and others, arXiv 2306.14720) show a pale
// silver ball, brightest on top. When the water drives it in again it wrinkles
// and spikes (Taylor's instability) and its floor comes up through it as a jet.
// It swells a second time, creased and dirty, a tail of torn foam under it, and
// at the end of that is torn to foam altogether. Foam is white because it is nothing but such mirrors, so
// from then on it is a cloud, dirty with soot, that rolls up into a ring as
// it climbs, as hot air does, sheds small bubbles behind it, and boils out in a
// sheet along the surface.
//
//   blastShape  what every part of it is doing at a moment (plain numbers: the
//               tests read it)
//   GAS         the bubble itself, a real mirror and lens in the water's own
//               light (seaGlow, see underwater.js)
//   FOAM        the cloud, walked through along each line of sight on a small
//               picture of a fixed size, and laid into the scene at its depth
//   GLOW        the flash, and the water it lights
//   ROOF        the sea's surface gone white where the shock has torn it
//   BUBBLES     the loose ones: shed, thrown, and strung along the way of
//               every splinter of the case
//
// None of it is drawn unless the eye is in the water: see prepare().

import * as THREE from '../../../vendor/three.module.js';
import { SEA_UNIFORMS, SEA_VEIL } from './underwater.js';
import { NOISE_FRAG } from './nukevolume.js';
import { away } from './seafft.js';

const ATM = 10;                 // metres of water the air above weighs
const SHOCK = 1450;             // m/s, the shock front
export const SHRINK = 0.76;     // each pulse's size (and period) against the last
const PULSES = 3;

/** The bubble of W kg of TNT going off at depth D: its radius and period. */
export function bubbleOf(kg, depth) {
  const W = Math.max(0.5, kg), D = Math.max(0.5, depth);
  return {
    rmax: 3.38 * Math.cbrt(W / (D + ATM)),
    period: (2.11 * Math.cbrt(W)) / Math.pow(D + ATM, 5 / 6),
  };
}

/**
 * The bubble's radius (of its first, greatest size) and how far it has
 * climbed (in its first radius) at time t of a blast, and whether it has
 * pulsed out. A pulse swells fast, lingers at its greatest size and falls in
 * hard; it is at its smallest, a sixth of the size, between pulses.
 */
export function bubbleAt(B, t) {
  let t0 = 0, rise = 0;
  for (let i = 0; i < B.pulses; i++) {
    const q = SHRINK ** i, T = B.period * q;
    if (t < t0 + T) {
      const u = (t - t0) / T;
      const rmin = 0.16 * q;
      const r = rmin + (q - rmin) * Math.pow(Math.sin(Math.PI * u), 0.55);
      // It climbs as it collapses, most of all as it is smallest.
      rise += B.climb * q * smooth((u - 0.55) / 0.45);
      return { r: i === 0 && u < 0.5 ? Math.max(r, 0.08) : r, rise, pulse: i, u, done: false };
    }
    t0 += T;
    rise += B.climb * q;
  }
  return { r: 0.16 * SHRINK ** B.pulses, rise, pulse: B.pulses, u: 1, done: true, over: t - t0 };
}
const smooth = (x) => { const c = Math.min(1, Math.max(0, x)); return c * c * (3 - 2 * c); };

/** How long the cloud a blast leaves can be seen, seconds. */
export const cloudLife = (B) => 15 + 1.6 * B.rmax;

const settle = (t, tau) => 1 - Math.exp(-Math.max(0, t) / tau);
const span = (a, b, x) => smooth((x - a) / (b - a));

/**
 * Every part of a blast at t seconds, metres.
 *
 * `gas` is the bubble: its middle's height, radius, how wrinkled it is, how
 * far its floor has been driven in, and how much of its skin is still whole
 * (1) or foam (0). `foam` is the cloud: its middle, how far out and up it
 * goes, how far it has rolled up into a ring, how thick it is, how much soot is
 * in it, and how far it has gone. `flash` is the light of it.
 */
export function blastShape(B, t, S = {}) {
  const g = bubbleAt(B, t), T = B.period, R0 = 0.50 * B.rmax;
  // Its first collapse tears some foam off it, but it swells again as a bubble,
  // creased and trailing a tail, and only the second breaks it up (Li and
  // others' photographs, arXiv 2306.14720). One that vents goes at once.
  const from = B.vents ? T * 0.09 : T * 0.80;
  const shed = t - from, end = B.vents ? from : T * (1 + SHRINK * 0.93);
  const tau = t - end, torn = B.vents ? 1 : span(-0.32 * SHRINK * T, 0, tau);
  // Pinched small, it is all but hidden in what has been torn off it.
  const pinch = B.vents ? 0 : span(0.80 * T, 0.99 * T, t) * (1 - span(1.02 * T, 1.30 * T, t));
  // A cloud of foam in water goes up as a warm one does in air: its lift is
  // what it holds and stays the same, so it slows as it takes in water and
  // spreads as it climbs.
  const v0 = 0.8 * Math.sqrt(9.81 * 0.5 * B.rmax), wide = 0.27;
  const r0 = B.vents ? 0.80 * B.rmax : R0;
  const k = Math.max(0, tau);
  const R = Math.sqrt(r0 * r0 + 2 * wide * v0 * r0 * k * (B.vents ? 0.35 : 1));
  const rise = (R - r0) / wide;
  const first = B.y + (g.pulse > 1 ? B.climb * (1 + SHRINK) : g.rise);
  // What the column threw up comes down again, and drives the foam under with it.
  const plunge = B.vents ? 0.45 * B.rmax * span(0.5 * T, 2.2 * T, t) : 0;
  let y = first + rise - plunge;

  // The bubble.
  const falling = g.done ? 1 : span(0.6, 1, g.u);
  S.gasR = g.done ? 0 : g.r * B.rmax;
  S.gasY = g.pulse < 2 ? first : y;
  S.wrinkle = g.pulse === 0 ? 0.16 + 0.10 * span(0, 0.3, g.u) + 0.75 * falling : g.pulse === 1 ? 1.01 - 0.42 * span(0, 0.35, g.u) + 0.42 * falling : 1;
  if (B.vents) S.wrinkle += 0.4 * span(0.1, 0.5, g.u);
  S.jet = B.vents ? 0 : g.pulse === 0 ? 0.9 * span(0.72, 0.98, g.u) : g.pulse === 1 ? 0.9 - 0.75 * span(0, 0.3, g.u) + 0.6 * span(0.75, 0.98, g.u) : 0.5;
  S.whole = B.vents ? (g.done ? 0 : 1 - span(0.09, 0.26, g.u))
    : g.pulse === 0 ? 1 - 0.21 * span(0.75, 0.97, g.u) : g.pulse === 1 ? 0.79 * (1 - span(0.66, 0.97, g.u)) : 0;
  S.whole *= 1 - 0.85 * pinch;
  // (Kept under 0.8 in its second swell: drawn solid there, it came out of the
  // foam in one frame.)

  // The cloud. Never smaller than the gas that is still beating in it.
  // (Off one that vents it comes thickening as that swells.)
  const come = B.vents ? span(0, 0.4 * T, tau) : 1;
  let out = Math.max(R * (0.3 + 0.7 * come), S.gasR > 0 && shed > 0 ? S.gasR * (1.02 + (B.vents ? 0.26 : 0.14) * come) + 0.12 * B.rmax * come : 0), up = out;
  // Come to the surface it can go no higher: it flattens under it, and spreads.
  const over = Math.max(0, y + 0.62 * out) / out;
  out *= 1 + 0.42 * settle(over, 1.4);
  up /= 1 + 0.75 * settle(over, 1.2) * 1.4;
  y = Math.min(y, -0.30 * up);
  S.foamY = y;
  S.foamR = out;
  S.foamH = up;
  S.ring = B.vents ? 0.35 * span(1, 4, tau) : 0.92 * span(0.5, 2.6, tau);
  const life = cloudLife(B);
  S.foam = shed <= 0 ? 0 : span(0, B.vents ? 0.14 : 0.2 * T, shed) * (0.10 + 0.90 * Math.max(torn, 0.7 * pinch)) * Math.min(1, 0.30 + 0.70 * Math.pow(r0 / R, 0.8));
  S.gone = span(life * 0.38, life, t);
  S.soot = 0.72 * Math.exp(-k / 2.6) + 0.10;
  // What it trails behind it, down to where it began.
  S.tail = Math.max(first - 0.4 * R0 + rise * 0.35, B.y - B.rmax);
  S.tailD = B.vents ? 0 : 0.34 * span(0, 1.2, shed) * (1 - span(life * 0.3, life * 0.7, t));

  // Its light: white, then the gas still burning, and a glimmer more as it is
  // squeezed hot again.
  S.flash = Math.exp(-t / 0.045) + 0.30 * Math.exp(-t / 0.16);
  S.fire = Math.exp(-t / (0.03 + 0.014 * Math.cbrt(B.kg)));
  if (!B.vents) S.flash += 0.05 * Math.exp(-(((t - T) / 0.05) ** 2)) + 0.02 * Math.exp(-(((t - T * (1 + SHRINK)) / 0.05) ** 2));
  // (Pulsing a third time, the gas is somewhere in the foam and is not seen.)
  S.skin = S.whole > 0.01 ? S.gasR : 0;
  S.done = t >= life;
  return S;
}

// ---------------------------------------------------------- the shaders --

// The light in the water, for whatever is lit by it here.
const LIGHT = /* glsl */`
uniform vec3 uTop;      // how bright a white thing lying on the surface is
uniform vec3 uSky;
// All that comes to o from the way d: the water's glow, the day through the
// round window straight overhead, and the sun in it.
vec3 seaRound(vec3 o, vec3 d) {
  float h = max(uSeaC.y - o.y, 0.0);
  float s = d.y > 0.0 ? min(h / max(d.y, 1e-4), 2000.0) : 2000.0;
  vec3 c = seaGlow(d, h, s);
  c += uSky * 1.25 * smoothstep(0.58, 0.74, d.y) * exp(-seaBeam() * s);
  float sun = max(dot(d, uSeaB.xyz), 0.0);
  return c + uSeaB.w * (3.5 * pow(sun, 220.0) + 0.30 * pow(sun, 14.0)) * uTop * exp(-seaBeam() * s * 0.7);
}
vec3 seaTop(float y) { return uTop * exp(-seaDim() * 0.85 * max(uSeaC.y - y, 0.0)); }
// Light l, off something r from the eye, as it gets here.
vec3 seaThrough(vec3 l, vec3 r) {
  float s = length(r);
  return l * exp(-seaBeam() * s) + seaGlow(r / max(s, 1e-3), seaDepth(), s);
}
vec3 burning(float h) { return vec3(1.0, 0.16 + 0.26 * h, 0.03 + 0.06 * h * h) * h * h; }
`;

const GAS_SKIN = /* glsl */`
precision highp sampler3D;
uniform sampler3D uNoise;
// How far the skin stands off its sphere, toward n, in radii.
float skinAt(vec3 n, vec4 look, vec4 more) {
  vec3 s = vec3(more.x * 7.1, more.x * 3.7, more.x * 5.3);
  float w = look.x;
  vec4 a = textureLod(uNoise, n * 0.17 + s + vec3(0.0, more.y * 0.05, 0.0), 0.0);
  vec4 b = textureLod(uNoise, n * 0.52 + s.zxy + vec3(more.y * 0.04), 0.0);
  float d = (a.g - 0.5) * (0.10 + 0.34 * w) + (b.r - 0.42) * (0.018 + 0.40 * w * w);
  // Its floor driven up into it.
  float c = clamp(-n.y, -1.0, 1.0), q = acos(c) / 0.62;
  return d - look.y * 0.95 * exp(-q * q);
}
`;

const GAS_VERT = /* glsl */`
attribute vec4 aAt;     // its middle, and its radius
attribute vec4 aLook;   // wrinkled, driven in, whole, fire
attribute vec4 aMore;   // which one, how old
varying vec3 vN;
varying vec3 vWorld;
flat varying vec4 vAt;
flat varying vec4 vLook;
flat varying vec4 vMore;
${GAS_SKIN}
void main() {
  vec3 n = normalize(position);
  vN = n; vAt = aAt; vLook = aLook; vMore = aMore;
  vec4 w = modelMatrix * vec4(aAt.xyz + n * aAt.w * max(0.06, 1.0 + skinAt(n, aLook, aMore)), 1.0);
  vWorld = w.xyz;
  gl_Position = projectionMatrix * viewMatrix * w;
}`;

const GAS_FRAG = /* glsl */`
varying vec3 vN;
varying vec3 vWorld;
flat varying vec4 vAt;
flat varying vec4 vLook;
flat varying vec4 vMore;
${SEA_VEIL}
${LIGHT}
${GAS_SKIN}
void main() {
  if (vWorld.y > uSeaC.y - 0.02) discard;
  vec3 n0 = normalize(vN);
  // The skin's own slope, off how it stands a little to either side.
  vec3 t1 = normalize(cross(n0, abs(n0.y) < 0.9 ? vec3(0.0, 1.0, 0.0) : vec3(1.0, 0.0, 0.0))), t2 = cross(n0, t1);
  float e = 0.035, h0 = skinAt(n0, vLook, vMore);
  vec2 g = vec2(skinAt(normalize(n0 + t1 * e), vLook, vMore), skinAt(normalize(n0 + t2 * e), vLook, vMore)) - h0;
  g /= e * max(0.25, 1.0 + h0);
  // And the ripples too fine to be built.
  vec3 q = n0 * 1.9 + vMore.x * 9.0 + vec3(0.0, vMore.y * 0.12, 0.0);
  vec4 r0 = texture(uNoise, q);
  vec2 fine = vec2(texture(uNoise, q + t1 * 0.012).r, texture(uNoise, q + t2 * 0.012).r) - r0.r;
  g += fine * (0.55 + 2.6 * vLook.x);
  vec3 n = normalize(n0 - t1 * g.x - t2 * g.y);
  vec3 r = vWorld - cameraPosition, v = normalize(r);
  if (dot(n, v) > -0.02) n = normalize(n - v * (dot(n, v) + 0.02));
  float c = clamp(-dot(n, v), 0.0, 1.0);
  // Into the gas: past 48.6 degrees none of it gets in, and the skin is a mirror.
  float s2 = 1.777 * (1.0 - c * c), F = 1.0;
  vec3 mirror = seaRound(vWorld, reflect(v, n)), into = vec3(0.0);
  vec3 top = seaTop(vWorld.y);
  if (s2 < 1.0) {
    float ct = sqrt(1.0 - s2);
    float a = (1.333 * c - ct) / (1.333 * c + ct), b = (c - 1.333 * ct) / (c + 1.333 * ct);
    F = clamp(0.5 * (a * a + b * b), 0.0, 1.0);
    vec3 t = refract(v, n, 1.333);
    float chord = max(0.0, -2.0 * dot(t, n0));
    vec3 n2 = normalize(n0 + t * chord);
    vec4 far = texture(uNoise, n2 * 0.9 + vMore.x * 4.0);
    n2 = normalize(n2 + (far.rgb - 0.45) * (0.25 + 0.8 * vLook.x));
    vec3 d2 = refract(t, -n2, 0.75);
    if (dot(d2, d2) < 0.1) d2 = reflect(t, -n2);
    // The explosive's own smoke hangs in it, thicker here than there.
    float smoke = 1.0 - exp(-chord * (0.35 + 1.5 * smoothstep(0.35, 0.7, r0.g * 0.6 + far.g * 0.4)));
    vec3 soot = vec3(0.30, 0.265, 0.225) * top * (0.30 + 0.45 * smoothstep(-0.8, 0.9, n2.y) + 0.5 * (far.r - 0.4));
    into = mix(seaRound(vWorld, d2), soot, smoke);
    // Still burning.
    float hot = vLook.w * (0.15 + 1.9 * smoothstep(0.25, 0.75, far.r * 0.55 + r0.g * 0.45)) * smoothstep(0.0, 1.1, chord);
    into = mix(into, vec3(0.0), clamp(vLook.w * 1.5, 0.0, 0.75) * smoke) + burning(hot * 1.7) * 1.8;
    // (The skin is never so smooth that the mirror has an edge.)
    F = max(F, smoothstep(0.55, 1.0, s2) * 0.85);
  }
  vec3 col = mix(into, mirror, F);
  // Seen from any way off it is not glass: the skin is all ripples and small
  // bubbles, each a mirror to a different part of the sea, so it is frosted,
  // pale silver, brightest on top. (So it is in the photographs.)
  float grain = 0.80 + 0.9 * (r0.b * 0.5 + r0.r * 0.5 - 0.30);
  float creased = smoothstep(0.0, -0.22, h0) * vLook.x;
  float lie = smoothstep(-0.85, 0.95, n.y * 0.55 + n0.y * 0.45);
  vec3 frost = top * (0.24 + 1.75 * lie * lie + 0.22 * smoothstep(0.6, 0.0, c)) * grain;
  frost = mix(frost, frost * vec3(0.50, 0.47, 0.43), clamp(0.8 * creased + 0.5 * smoothstep(0.58, 0.8, r0.g) * vLook.x, 0.0, 0.7));
  // And here and there a ripple lies just so, and shows the sky.
  frost += (uSky + top) * 1.5 * smoothstep(0.80, 0.97, n.y + 0.55 * (r0.b - 0.4)) * smoothstep(0.35, 0.6, r0.r);
  col = mix(col, frost, 0.78 * (1.0 - clamp(vLook.w * 1.6, 0.0, 0.9)));
  // The fire is seen square on; round the rim the skin only takes its light.
  col += burning(vLook.w * (0.2 + 1.5 * smoothstep(0.3, 0.75, r0.r))) * vLook.w * 0.9 * F;
  col += vec3(1.0, 0.86, 0.62) * 16.0 * pow(vLook.w, 4.5);
  // Foam, first in the creases of the skin and then over all of it.
  // (Pinched, with its floor driven in, it is all but foam.)
  float white = clamp(1.0 - vLook.z + 0.75 * smoothstep(0.35, 0.9, vLook.y), 0.0, 1.0);
  float net = r0.r * 0.55 + r0.b * 0.45;
  float foam = smoothstep(0.08, -0.10, net - 0.27 - white * 0.42);
  vec3 froth = top * (0.52 + 0.48 * smoothstep(-0.9, 0.8, n.y)) * (0.62 + 0.6 * r0.b);
  col = mix(col, froth, foam * clamp(0.35 + white * 1.6, 0.0, 1.0));
#ifdef GOING
  // Under the foam that has come off it, and going.
  float al = smoothstep(0.0, 0.8, vLook.z);
  gl_FragColor = vec4(seaWrite(seaThrough(col, r)) * al, al);
#else
  gl_FragColor = vec4(seaWrite(seaThrough(col, r)), 1.0);
#endif
}`;

// The cloud. Each blast's is the box it is in, drawn by its far side so that it
// is there when the eye is inside it.
const FOAM_VERT = /* glsl */`
in vec4 a0;   // its middle, and how far it has rolled into a ring
in vec4 a1;   // how far out, how far up, the foot of its tail, how thick
in vec4 a2;   // the gas in it: height, radius; its soot; how far it is gone
in vec4 a3;   // which one, age, the tail's thickness, fire
flat out vec4 v0, v1, v2, v3;
out vec3 vAt;
void main() {
  v0 = a0; v1 = a1; v2 = a2; v3 = a3;
  float lo = min(a1.z, a0.y - a1.y * 1.5), hi = a0.y + a1.y * 1.5;
  vec3 p = vec3(a0.x + position.x * a1.x * 1.5, mix(lo, hi, position.y * 0.5 + 0.5), a0.z + position.z * a1.x * 1.5);
  vAt = p;
  gl_Position = projectionMatrix * viewMatrix * vec4(p, 1.0);
  // Never lost off the far end of the view.
  gl_Position.z = min(gl_Position.z, gl_Position.w * 0.9999);
}`;

const FOAM_FRAG = /* glsl */`
precision highp float;
precision highp sampler3D;
flat in vec4 v0, v1, v2, v3;
in vec3 vAt;
layout(location = 0) out vec4 oCol;
layout(location = 1) out vec4 oAt;
uniform sampler3D uNoise;
uniform float uPix, uFrame, uDense;
${SEA_VEIL}
${LIGHT}
float smin(float a, float b, float k) { float h = max(k - abs(a - b), 0.0) / k; return min(a, b) - h * h * k * 0.25; }
float R;
// How far outside the cloud p is before its lumps are put on, and how much of it
// is the thin stuff trailing after it.
float body(vec3 p, out float thin) {
  vec3 e = p / vec3(v1.x, v1.y, v1.x);
  float r = length(e.xz);
  float d = (length(e) - 0.94) * R;
  if (v0.w > 0.0) {
    float tor = (length(vec2(r - 0.60, e.y + 0.10)) - 0.37) * R;
    float cap = (length(vec2(r / 0.86, (e.y - 0.02) / (e.y > 0.02 ? 0.78 : 0.34))) - 1.0) * R * (e.y > 0.02 ? 0.78 : 0.4);
    d = mix(d, smin(tor, cap, R * 0.4), v0.w);
  }
  thin = 0.0;
  if (v3.z > 0.0) {
    float v = clamp((p.y + v0.y - v1.z) / max(v0.y - v1.z, 0.1), 0.0, 1.0);
    float t = max(length(p.xz) - R * (0.42 * sqrt(v) - 0.12), max(v1.z - p.y - v0.y, p.y));
    thin = smoothstep(-0.05 * R, 0.25 * R, d - t);
    d = smin(d, t, R * 0.25);
  }
  return d;
}
vec3 flow(vec3 p) {
  float r = max(length(p.xz), 0.01), x = r - v1.x * 0.60;
  float w = 1.5 * sqrt(1.0 / max(R, 0.5)) * v0.w * exp(-(x * x + p.y * p.y) / (R * R * 0.5));
  // Up the middle and down the outside; before it has rolled, simply out.
  vec3 roll = vec3(p.xz / r * p.y * w, -x * w).xzy;
  return roll + p * 0.16 * (1.0 - v0.w);
}
vec4 lumps(vec3 p, vec3 fl, float mul) {
  float f1 = fract(v3.y / 3.0), f2 = fract(f1 + 0.5), w = abs(1.0 - 2.0 * f1);
  vec3 s = vec3(v3.x * 3.1, v3.x * 7.7, v3.x * 5.9);
  float L = mul / (R * 1.9);
  vec4 a = textureLod(uNoise, (p - fl * (f1 - 0.5) * 3.0) * L + s, 0.0);
  vec4 b = textureLod(uNoise, (p - fl * (f2 - 0.5) * 3.0) * L + s + vec3(0.37, 0.71, 0.13), 0.0);
  return (mix(a, b, w) - 0.5) / sqrt(w * w + (1.0 - w) * (1.0 - w)) + 0.5;
}
float hollow, clearBy, thinly;
float thick(vec3 p, bool fine, float far) {
  float d = body(p, thinly), amp = 0.40 * R;
  clearBy = d - amp; hollow = 0.5;
  if (d > amp) return 0.0;
  vec3 fl = flow(p);
  vec4 n = lumps(p, fl, 1.0);
  d -= ((n.r - 0.42) * 1.15 + (n.g - 0.5) * 0.85) * amp;
  hollow = 1.0 - n.r;
  clearBy = d;
  float fuzz = max(R * 0.075, far * uPix);
  if (fine && d < amp * 0.6) {
    vec4 m = lumps(p, fl * 0.6, 3.3);
    vec4 k = lumps(p, fl * 0.3, 10.5);
    float see = 1.0 - smoothstep(0.02, 0.09, far * uPix / R);
    d -= ((m.r - 0.42) * 0.42 + ((k.r - 0.4) * 0.22 + (k.b - 0.35) * 0.16) * see) * R;
    hollow = hollow * 0.45 + (1.0 - m.r) * 0.33 + (1.0 - k.r) * 0.22;
  }
  float den = clamp(-d / fuzz, 0.0, 1.0);
  float g = v2.w;
  if (g > 0.0) den *= smoothstep(g * 1.2 - 0.2, g * 1.2 + 0.2, n.r * 0.7 + n.g * 0.45) * (1.0 - g);
  return den * den * (3.0 - 2.0 * den) * mix(v1.w, v3.z, thinly);
}
void main() {
  oCol = vec4(0.0); oAt = vec4(0.0);
  R = min(v1.x, v1.y);
  vec3 rd = normalize(vAt - cameraPosition), ro = cameraPosition - v0.xyz;
  float lo = min(v1.z, v0.y - v1.y * 1.5) - v0.y, hi = min(v1.y * 1.5, uSeaC.y - 0.05 - v0.y);
  vec3 bA = vec3(-v1.x * 1.5, lo, -v1.x * 1.5), bB = vec3(v1.x * 1.5, hi, v1.x * 1.5);
  vec3 iv = 1.0 / (rd + vec3(1e-6)), q0 = (bA - ro) * iv, q1 = (bB - ro) * iv, mn = min(q0, q1), mx = max(q0, q1);
  float t0 = max(max(mn.x, max(mn.y, mn.z)), 0.05), t1 = min(mx.x, min(mx.y, mx.z));
  // The gas, where its skin is whole, hides what is beyond it.
  vec3 go = ro - vec3(0.0, v2.x - v0.y, 0.0);
  if (v2.y > 0.0) {
    float b = dot(go, rd), h = b * b - dot(go, go) + v2.y * v2.y * 0.94;
    if (h > 0.0 && -b - sqrt(h) > 0.0) t1 = min(t1, -b - sqrt(h));
  }
  // (Nor is anything seen past where the water has swallowed it.)
  t1 = min(t1, 6.0 / max(uSeaA.w, 0.004));
  if (t1 <= t0) return;
  float dith = fract(52.9829189 * fract(dot(gl_FragCoord.xy, vec2(0.06711056, 0.00583715))) + uFrame * 0.61803399);
  float toSun = dot(rd, uSeaB.xyz);
  float t = t0, left = 1.0, dSum = 0.0, d2 = 0.0, wSum = 0.0, first = 1.0;
  vec3 sum = vec3(0.0);
  for (int i = 0; i < STEPS; i++) {
    if (t >= t1 || left < 0.03) break;
    vec3 p = ro + rd * t;
    float den = thick(p, true, t);
    float st = max(R * 0.075, t * uPix * 1.5) * mix(2.4, 1.0, left);
    if (den <= 0.003) {
      st = max(st, clearBy * 0.8);
      if (first > 0.5) st *= 0.75 + 0.4 * dith;
    } else {
      first = 0.0;
      float hol = hollow;
      float da = 1.0 - exp(-den * uDense * 7.5 / R * st);
      // The day, coming down through what of the cloud is over it.
      vec3 up = normalize(uSeaB.xyz + vec3(0.0, 0.6, 0.0));
      float tau = 0.0;
      for (int j = 0; j < 2; j++) tau += thick(p + up * R * (0.16 + 0.36 * float(j)), false, t) * (1.5 + 1.5 * float(j));
      float day = 0.85 * exp(-tau * 1.25) + 0.30 * exp(-tau * 0.35) + 0.12 * exp(-tau * 0.08);
      float open = mix(1.18, 0.36, smoothstep(0.32, 0.80, hol));
      float y = p.y + v0.y;
      vec3 top = seaTop(y);
      // The threads of light the waves throw, playing over it.
      float net = 1.0;
      if (uSeaB.w > 0.0) {
        float down = max(uSeaC.y - y, 0.0);
        net += (seaNet((p.xz + v0.xz + uSeaB.xz / uSeaB.y * down) * 0.45, uSeaC.x * 0.8) - 0.35) * 0.9 * uSeaB.w * exp(-down * 0.05) * exp(-tau);
      }
      // White, where it is foam; where the smoke of the charge is in it, the
      // colour of that.
      float dirty = clamp(v2.z * (0.35 + 1.5 * smoothstep(0.35, 0.75, hol)), 0.0, 1.0);
      vec3 alb = mix(vec3(0.94, 0.97, 0.98), vec3(0.34, 0.31, 0.27), dirty);
      vec3 lit = alb * top * (day * net * (1.0 + 0.55 * uSeaB.w * pow(max(toSun, 0.0), 4.0)) + 0.10) * open;
      lit += alb * seaGlow(vec3(0.0, 0.25, 0.0), max(uSeaC.y - y, 0.0), 60.0) * 0.55 * open;
      lit += burning(v3.w * (1.6 - hol)) * v3.w * 2.0;
      vec3 r = rd * t;
      sum += left * da * seaThrough(lit, r);
      float w = left * da, z = t;
      dSum += w * z; d2 += w * z * z; wSum += w;
      left *= 1.0 - da;
    }
    t += st;
  }
  float cover = 1.0 - left;
  if (cover < 0.004) return;
  float full = min(1.0, cover * 1.03);
  sum *= full / cover;
  float mean = dSum / wSum;
  oCol = vec4(sum, full);
  oAt = vec4(mean, sqrt(max(d2 / wSum - mean * mean, 0.0)), 0.0, 1.0) * full;
}`;

const LAY_VERT = /* glsl */`
attribute float slice;
uniform vec4 uRect;
varying vec2 vUv;
varying vec3 vRay;
flat varying float vSlice;
void main() {
  vec2 p = mix(uRect.xy, uRect.zw, position.xy * 0.5 + 0.5);
  vUv = p * 0.5 + 0.5; vSlice = slice;
  vRay = vec3((p.x + projectionMatrix[2][0]) / projectionMatrix[0][0], (p.y + projectionMatrix[2][1]) / projectionMatrix[1][1], -1.0);
  gl_Position = vec4(p, 0.0, 1.0);
}`;
const LAY_FRAG = /* glsl */`
uniform sampler2D uC, uD;
uniform vec2 uTexel, uPZ;
varying vec2 vUv;
varying vec3 vRay;
flat varying float vSlice;
${SEA_VEIL}
void main() {
  // Four looks between the picture's own points: its grain is the march's.
  vec2 o = uTexel * 0.5;
  vec4 c = (texture2D(uC, vUv + o) + texture2D(uC, vUv - o) + texture2D(uC, vUv + vec2(o.x, -o.y)) + texture2D(uC, vUv + vec2(-o.x, o.y))) * 0.25;
  if (c.a < 0.004) discard;
  vec4 d = (texture2D(uD, vUv + o) + texture2D(uD, vUv - o)) * 0.5;
  // Laid in as LAYERS sheets through its thickness, so a hull stands in it.
  float s = max(0.3, (d.x + d.y * (vSlice - float(LAYERS - 1) * 0.5) * -1.3) / max(d.a, 1e-3));
  float z = s / length(vRay);
  gl_FragDepth = clamp((-uPZ.x * z + uPZ.y) / z * 0.5 + 0.5, 0.0, 1.0);
  float a = 1.0 - pow(max(0.0, 1.0 - min(c.a, 0.9999)), 1.0 / float(LAYERS));
  gl_FragColor = vec4(seaWrite(c.rgb / c.a) * a, a);
}`;

// The flash, and the water round it lit by it: brightest at the heart, and
// gone green-blue with every metre it has come.
const GLOW_VERT = /* glsl */`
attribute vec4 aAt;      // middle, and how bright
attribute float aBig;
varying vec2 vP;
flat varying vec4 vAt;
flat varying float vBig;
void main() {
  vP = position.xy * aBig; vAt = aAt; vBig = aBig;
  vec4 mv = viewMatrix * vec4(aAt.xyz, 1.0);
  mv.xy += vP;
  gl_Position = projectionMatrix * mv;
}`;
const GLOW_FRAG = /* glsl */`
varying vec2 vP;
flat varying vec4 vAt;
flat varying float vBig;
${SEA_VEIL}
void main() {
  float r = length(vP), e = clamp(1.0 - r / vBig, 0.0, 1.0);
  float s = length(vAt.xyz - cameraPosition);
  vec3 c = vec3(0.075, 0.034, 0.030) * 1.5;
  vec3 g = exp(-c * r) / (0.6 + r * 0.55 + r * r * 0.012) * exp(-seaBeam() * s * 0.6);
  vec3 col = g * vec3(1.0, 0.97, 0.86) * vAt.w * e * e;
  gl_FragColor = vec4(seaWrite(col), 1.0);
}`;

// The surface torn white from below, where the shock front has come back off it.
const ROOF_VERT = /* glsl */`
attribute vec4 aAt;      // x, z, how far out, how white
attribute vec4 aMore;
varying vec2 vP;
varying vec3 vWorld;
flat varying vec4 vAt;
flat varying vec4 vMore;
uniform vec4 uSeaC;
void main() {
  vP = position.xy; vAt = aAt; vMore = aMore;
  vWorld = vec3(aAt.x + vP.x * aAt.z, uSeaC.y - 0.55, aAt.y + vP.y * aAt.z);
  gl_Position = projectionMatrix * viewMatrix * vec4(vWorld, 1.0);
}`;
const ROOF_FRAG = /* glsl */`
precision highp sampler3D;
uniform sampler3D uNoise;
varying vec2 vP;
varying vec3 vWorld;
flat varying vec4 vAt;
flat varying vec4 vMore;
${SEA_VEIL}
${LIGHT}
void main() {
  float l = length(vP);
  if (l > 1.0 || cameraPosition.y > uSeaC.y - 0.6) discard;
  vec4 a = texture(uNoise, vec3(vWorld.xz * 0.030, vMore.x * 7.0 + vMore.y * 0.05));
  vec4 b = texture(uNoise, vec3(vWorld.xz * 0.115, vMore.x * 3.0 + vMore.y * 0.09));
  float n = a.r * 0.45 + b.r * 0.35 + b.b * 0.35 + (a.g - 0.5) * 0.3;
  float k = vAt.w * (1.0 - l * l);
  float w = smoothstep(0.92 - k * 0.75, 1.12 - k * 0.55, n + k * 0.25);
  vec3 r = vWorld - cameraPosition;
  float al = w * clamp(k * 1.6, 0.0, 0.92);
  if (al < 0.004) discard;
  gl_FragColor = vec4(seaWrite(seaThrough(uTop * (0.55 + 0.55 * b.r), r)) * al, al);
}`;

const SHOCK_FRAG = /* glsl */`
varying vec3 vN;
varying vec3 vWorld;
flat varying vec4 vAt;
flat varying vec4 vLook;
flat varying vec4 vMore;
${SEA_VEIL}
${LIGHT}
void main() {
  if (vWorld.y > uSeaC.y - 0.02) discard;
  vec3 r = vWorld - cameraPosition, v = normalize(r);
  float rim = pow(1.0 - abs(dot(normalize(vN), v)), 7.0);
  float a = rim * vLook.z;
  gl_FragColor = vec4(seaWrite(seaThrough(seaRound(vWorld, normalize(v + vN * 0.35)) * 1.5 + uTop * 0.15, r)) * a, a);
}`;

const CLOUD_VERT = /* glsl */`
uniform float uTime;
uniform float uPix;
uniform vec4 uSeaC;
attribute vec3 aVel;
attribute vec4 aBorn;   // x: when, y: how long, z: radius, w: seed
varying float vFade;
varying float vPx;
varying float vBig;
varying vec3 vWorld;
void main() {
  float t = uTime - aBorn.x;
  gl_Position = vec4(2.0, 2.0, 2.0, 1.0); gl_PointSize = 0.0;
  if (t < 0.0 || t > aBorn.y) return;
  float r = aBorn.z, seed = aBorn.w;
  // Thrown out a little and stopped by the water at once; then climbing at
  // the speed its size gives it, a big one fastest, wobbling as it goes.
  float k = 2.2;
  float e = 1.0 - exp(-k * t);
  vec3 p = position + aVel * e / k;
  p.y += (0.16 + 2.2 * sqrt(r)) * t;
  float sway = (r * 1.6 + 0.05) * smoothstep(0.0, 1.5, t);
  p.x += sin(t * (3.0 + seed * 4.0) + seed * 40.0) * sway;
  p.z += cos(t * (2.5 + seed * 3.0) + seed * 17.0) * sway;
  if (p.y > uSeaC.y - 0.05) return;
  // Swelling as the weight of water comes off it.
  float d0 = max(uSeaC.y - position.y, 0.0), d1 = max(uSeaC.y - p.y, 0.0);
  r *= pow((d0 + 10.0) / (d1 + 10.0), 0.333);
  vWorld = p;
  vec4 mv = viewMatrix * vec4(p, 1.0);
  gl_Position = projectionMatrix * mv;
  float px = 2.0 * r * uPix / max(0.4, -mv.z);
  vPx = min(px, 160.0);
  vBig = smoothstep(0.10, 0.26, r);
  gl_PointSize = clamp(px, 1.5, 160.0);
  // One too small for a pixel is that much fainter instead.
  vFade = smoothstep(0.0, 0.12, t) * (1.0 - smoothstep(aBorn.y * 0.7, aBorn.y, t)) * min(1.0, (px / 1.5) * (px / 1.5) + 0.12);
}
`;

const CLOUD_FRAG = /* glsl */`
varying float vFade;
varying float vPx;
varying float vBig;
varying vec3 vWorld;
${SEA_VEIL}
${LIGHT}
void main() {
  vec2 q = vec2(gl_PointCoord.x, 1.0 - gl_PointCoord.y) * 2.0 - 1.0;
  // The big ones go up as caps: round above, flat and ragged below.
  q.y = q.y * mix(1.0, 1.75, vBig) + 0.25 * vBig;
  if (vBig > 0.0 && q.y < 0.0) q.y *= 1.0 + 1.6 * vBig;
  float l = length(q);
  if (l > 1.0) discard;
  vec3 r = vWorld - cameraPosition, v = normalize(r), top = seaTop(vWorld.y);
  float a;
  vec3 col;
  if (vPx < 3.0) { a = 0.85; col = top * 0.8; }
  else {
    vec3 n = (vec4(q, sqrt(max(0.0, 1.0 - l * l)), 0.0) * viewMatrix).xyz;
    // A mirror from three quarters of the way out; a lens inside of that.
    float edge = smoothstep(0.62, 0.80, l);
    vec3 mirror = seaRound(vWorld, reflect(v, n)), lens = seaRound(vWorld, normalize(v - n * 0.55));
    col = mix(lens * 1.05 + top * 0.10, mirror * 1.25 + top * 0.26, edge);
    col += top * 1.6 * smoothstep(0.30, 0.10, length(q - vec2(-0.18, 0.55)));
    a = mix(0.26, 0.92, edge) * smoothstep(1.0, 1.0 - 3.0 / vPx, l);
  }
  a *= vFade;
  gl_FragColor = vec4(seaWrite(seaThrough(col, r)) * a, a);
}
`;

// ----------------------------------------------------------- the module --

const premul = {
  transparent: true,
  depthWrite: false,
  blending: THREE.CustomBlending,
  blendSrc: THREE.OneFactor,
  blendDst: THREE.OneMinusSrcAlphaFactor,
  blendSrcAlpha: THREE.OneFactor,
  blendDstAlpha: THREE.OneMinusSrcAlphaFactor,
};

// The cloud's picture, by how much the preset throws about: so many rows, so
// many steps along a line of sight, so fine a block of noise.
const GRADES = [
  { upTo: 0.3, rows: 150, steps: 18, cube: 32, layers: 1, ball: 12 },    // potato
  { upTo: 0.6, rows: 200, steps: 24, cube: 48, layers: 2, ball: 16 },    // low
  { upTo: 1.2, rows: 280, steps: 32, cube: 64, layers: 3, ball: 24 },    // medium
  { upTo: 1.5, rows: 320, steps: 34, cube: 64, layers: 3, ball: 28 },    // Ultra Lite
  { upTo: 2.0, rows: 400, steps: 40, cube: 64, layers: 3, ball: 32 },    // high
  { upTo: Infinity, rows: 500, steps: 48, cube: 96, layers: 3, ball: 40 }, // Ultra
];
const CLOUDS = 12;     // clouds drawn at once; past that, the oldest and faintest are left
const CAM = new THREE.Camera();
const CLEAR = new THREE.Color();
const BUF = new THREE.Vector2();
const V = new THREE.Vector4();

export class UnderwaterBlasts {
  constructor(scene, { max = 24, cloud = 4096, flash = null, particles = 1 } = {}) {
    this.scene = scene;
    this.grade = GRADES.find((g) => particles <= g.upTo);
    // The flash lights the water round it for a moment: lent a light by the
    // effects' pool, so no light is added to the scene (which would rebuild
    // every material).
    this.flash = flash;
    this.max = max;
    this.time = 0;
    this.frame = 0;
    this.scale = 1;
    this.list = [];
    this.shape = {};
    this.light = { uTop: { value: new THREE.Color(0.6, 0.78, 0.8) }, uSky: { value: new THREE.Color(0.3, 0.4, 0.45) } };
    this.noise = { value: null };
    const G = this.grade;
    const shared = () => ({ ...SEA_UNIFORMS, ...this.light, uNoise: this.noise });
    // So many of a thing in one draw, each with these numbers of its own.
    const pool = (base, sizes, material, order, n = max) => {
      const geo = new THREE.InstancedBufferGeometry();
      geo.index = base.index;
      geo.setAttribute('position', base.attributes.position);
      for (const [k, size] of Object.entries(sizes)) {
        geo.setAttribute(k, new THREE.InstancedBufferAttribute(new Float32Array(n * size), size).setUsage(THREE.DynamicDrawUsage));
      }
      geo.instanceCount = 0;
      const m = new THREE.Mesh(geo, material);
      m.frustumCulled = false;
      m.userData.alwaysDraw = true;
      m.renderOrder = order;
      m.visible = false;
      m.raycast = () => {};
      return m;
    };
    const plain = { fog: false, toneMapped: false };
    const ball = new THREE.IcosahedronGeometry(1, G.ball), quad = new THREE.PlaneGeometry(2, 2);
    this.gas = pool(ball, { aAt: 4, aLook: 4, aMore: 4 }, new THREE.ShaderMaterial({
      vertexShader: GAS_VERT, fragmentShader: GAS_FRAG, uniforms: shared(), ...plain,
    }), 0);
    // One turning to foam is faint, and hides nothing.
    this.going = pool(ball, { aAt: 4, aLook: 4, aMore: 4 }, new THREE.ShaderMaterial({
      vertexShader: GAS_VERT, fragmentShader: GAS_FRAG, uniforms: shared(), defines: { GOING: '' }, ...plain, ...premul,
    }), 6);
    this.shocks = pool(new THREE.IcosahedronGeometry(1, 10), { aAt: 4, aLook: 4, aMore: 4 }, new THREE.ShaderMaterial({
      vertexShader: GAS_VERT, fragmentShader: SHOCK_FRAG, uniforms: shared(), side: THREE.DoubleSide, ...plain, ...premul,
    }), 8);
    this.roof = pool(quad, { aAt: 4, aMore: 4 }, new THREE.ShaderMaterial({
      vertexShader: ROOF_VERT, fragmentShader: ROOF_FRAG, uniforms: shared(), side: THREE.DoubleSide, ...plain, ...premul,
    }), 5, max * 2);
    this.glow = pool(quad, { aAt: 4, aBig: 1 }, new THREE.ShaderMaterial({
      vertexShader: GLOW_VERT, fragmentShader: GLOW_FRAG, uniforms: shared(),
      transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, ...plain,
    }), 9);
    this.glow.material.userData.hdr = true;
    // The clouds are drawn aside, into a picture; this lays it in the scene.
    this.foam = pool(new THREE.BoxGeometry(2, 2, 2), { a0: 4, a1: 4, a2: 4, a3: 4 }, new THREE.ShaderMaterial({
      glslVersion: THREE.GLSL3, vertexShader: FOAM_VERT, fragmentShader: FOAM_FRAG, defines: { STEPS: G.steps },
      uniforms: { ...shared(), uPix: { value: 0.002 }, uFrame: { value: 0 }, uDense: { value: 1 } },
      side: THREE.BackSide, depthTest: false, ...plain, ...premul,
    }), 0, CLOUDS);
    this.foamScene = new THREE.Scene();
    this.foamScene.matrixWorldAutoUpdate = false;
    this.foamScene.add(this.foam);
    this.lay = pool(quad, { slice: 1 }, new THREE.ShaderMaterial({
      vertexShader: LAY_VERT, fragmentShader: LAY_FRAG, defines: { LAYERS: G.layers },
      uniforms: { ...SEA_UNIFORMS, uC: { value: null }, uD: { value: null }, uTexel: { value: new THREE.Vector2() },
        uPZ: { value: new THREE.Vector2() }, uRect: { value: new THREE.Vector4(-1, -1, 1, 1) } },
      ...plain, ...premul,
    }), 7, G.layers);
    for (let i = 0; i < G.layers; i++) this.lay.geometry.attributes.slice.array[i] = i;
    this.lay.geometry.instanceCount = G.layers;

    // The loose bubbles.
    this.cloudMax = cloud;
    this.next = 0;
    this.lo = Infinity;
    this.hi = -1;
    const geo = new THREE.BufferGeometry();
    const at = (k, fill = 0) => {
      const a = new THREE.BufferAttribute(new Float32Array(cloud * k).fill(fill), k);
      a.setUsage(THREE.DynamicDrawUsage);
      return a;
    };
    geo.setAttribute('position', at(3));
    geo.setAttribute('aVel', at(3));
    geo.setAttribute('aBorn', at(4, -1e9));
    this.cloudGeo = geo;
    this.cloudMat = new THREE.ShaderMaterial({
      vertexShader: CLOUD_VERT, fragmentShader: CLOUD_FRAG,
      uniforms: { ...SEA_UNIFORMS, ...this.light, uTime: { value: 0 }, uPix: { value: 900 } }, ...plain, ...premul,
    });
    this.cloud = new THREE.Points(geo, this.cloudMat);
    this.cloud.frustumCulled = false;
    this.cloud.userData.alwaysDraw = true;
    this.cloud.renderOrder = 8;
    this.cloud.visible = false;
    this.lastBorn = -1e9;
    this.shown = [this.gas, this.going, this.shocks, this.roof, this.glow, this.lay, this.cloud];
    for (const m of this.shown) scene.add(m);
  }

  /**
   * A charge of `kg` (TNT) going off at (x, y, z), y under the sea.
   */
  blast(x, y, z, kg) {
    if (!Number.isFinite(x) || !Number.isFinite(y) || !Number.isFinite(z)) return;
    const depth = Math.max(0.5, -y);
    const b = bubbleOf(kg, depth);
    // A bubble that would reach the surface in its first swell vents there
    // and does not pulse again.
    const vents = b.rmax > depth * 0.85;
    const B = {
      x, y: -depth, z, kg, depth, rmax: b.rmax, period: b.period,
      pulses: vents ? 1 : PULSES,
      climb: vents ? 0 : Math.min(depth * 0.25, 0.45 * b.rmax),
      vents, t: 0, seed: Math.random(), shed: 0,
    };
    if (this.list.length >= this.max) this.list.shift();
    this.list.push(B);
    this.splinters(B);
    // A flash bright enough to light the hull of a submarine fifty metres off.
    if (this.flash) this.flash(x, -depth, z, Math.min(2.5, 0.4 + Math.cbrt(kg) * 0.25));
  }

  /** One loose bubble, `after` seconds from now. */
  bubble(x, y, z, vx, vy, vz, r, life, after = 0) {
    const g = this.cloudGeo.attributes, j = this.next;
    this.next = (j + 1) % this.cloudMax;
    g.position.setXYZ(j, x, y, z);
    g.aVel.setXYZ(j, vx, vy, vz);
    g.aBorn.setXYZW(j, this.time + after, life, r, Math.random());
    if (j < this.lo) this.lo = j;
    if (j > this.hi) this.hi = j;
    this.lastBorn = Math.max(this.lastBorn, this.time + after + life);
  }

  /** n bubbles from a ball of radius r about (x, y, z), flattened to h of its height. */
  release(x, y, z, r, n, life = 10, big = 0.35, h = 1, up = 0) {
    for (let i = 0; i < n; i++) {
      const u = Math.random(), th = Math.random() * Math.PI * 2, ph = Math.acos(2 * Math.random() - 1);
      const d = r * Math.cbrt(u);
      const sx = Math.sin(ph) * Math.cos(th), sy = Math.cos(ph), sz = Math.sin(ph) * Math.sin(th);
      const out = 0.4 + Math.random() * 1.8;
      // Most bubbles small, a few big ragged ones.
      const rad = 0.018 + big * Math.pow(Math.random(), 4.5);
      this.bubble(x + sx * d, y + sy * d * h, z + sz * d, sx * out, sy * out * 0.6 + up, sz * out, rad,
        life * (0.5 + Math.random() * 0.7), Math.random() * 0.12);
    }
  }

  /**
   * The case, in splinters: each goes off through the water faster than the
   * bubble after it, with a string of bubbles torn out behind it, and is
   * stopped in a few metres.
   */
  splinters(B) {
    const few = Math.min(1, this.cloudMax / 4096) / Math.sqrt(1 + this.list.length / 3);
    const rays = Math.round(Math.min(38, 9 + 4.4 * Math.cbrt(B.kg)) * few);
    for (let i = 0; i < rays; i++) {
      const th = Math.random() * Math.PI * 2, c = 2 * Math.random() - 1, s = Math.sqrt(1 - c * c);
      const dx = s * Math.cos(th), dy = c, dz = s * Math.sin(th);
      const far = B.rmax * (1.25 + 1.1 * Math.random() ** 1.6), bend = (Math.random() - 0.5) * 0.16;
      const n = Math.round(28 + 34 * Math.random());
      for (let j = 0; j < n; j++) {
        const f = 0.62 + 0.37 * ((j + Math.random()) / n), d = far * f, w = 0.03 + 0.05 * Math.random();
        const j1 = () => (Math.random() - 0.5) * 2 * w;
        this.bubble(B.x + dx * d + dz * bend * d * f + j1(), B.y + dy * d + j1(), B.z + dz * d - dx * bend * d * f + j1(),
          dx * 0.5, dy * 0.5, dz * 0.5, 0.014 + 0.06 * Math.random() ** 4 + 0.035 * (1 - f), 3 + 5 * Math.random(), -Math.log(1 - f) * 0.045);
      }
    }
  }

  update(dt) {
    this.time += dt;
    this.dt = dt;
    const keep = [], S = this.shape;
    const share = 1 / Math.max(1, Math.sqrt(this.list.length));
    for (const B of this.list) {
      B.t += dt;
      blastShape(B, B.t, S);
      const pulse = B.t < B.period ? 0 : bubbleAt(B, B.t).pulse;
      // Each collapse throws off some of it as small bubbles.
      if (pulse > B.shed) {
        B.shed = pulse;
        this.release(B.x, S.foamY, B.z, S.foamR * 1.15, Math.round((60 + 26 * B.rmax) * share), 9, 0.22);
      }
      // And the cloud goes on losing them, out of its sides and its foot.
      if (S.foam > 0 && S.gone < 0.75) {
        B.owed = (B.owed || 0) + dt * (60 + 30 * B.rmax) * share * (1 - S.gone);
        const n = Math.floor(B.owed);
        B.owed -= n;
        if (n) this.release(B.x, S.foamY - S.foamH * 0.25, B.z, S.foamR * 1.08, n, 6, 0.30, S.foamH / S.foamR, 0.8);
      }
      if (!S.done) keep.push(B);
    }
    this.list = keep;
  }

  // ------------------------------------------------------------- drawing --

  /** The block of noise, made on the card; again after it has lost everything. */
  bake(renderer) {
    if (away(renderer)) return;
    const n = this.grade.cube;
    if (!this.cube) {
      this.cube = new THREE.WebGL3DRenderTarget(n, n, n, { depthBuffer: false });
      const T = this.cube.texture;
      T.format = THREE.RGBAFormat; T.type = THREE.UnsignedByteType;
      T.wrapS = T.wrapT = T.wrapR = THREE.RepeatWrapping;
      T.minFilter = T.magFilter = THREE.LinearFilter;
      T.generateMipmaps = false;
      this.noise.value = T;
      const mesh = new THREE.Mesh(new THREE.PlaneGeometry(2, 2), new THREE.RawShaderMaterial({
        glslVersion: THREE.GLSL3, fragmentShader: NOISE_FRAG, uniforms: { uZ: { value: 0 } }, depthTest: false, depthWrite: false,
        vertexShader: 'in vec3 position; out vec2 vUv; void main() { vUv = position.xy * 0.5 + 0.5; gl_Position = vec4(position.xy, 0.0, 1.0); }',
      }));
      mesh.frustumCulled = false;
      this.bakeScene = new THREE.Scene();
      this.bakeScene.add(mesh);
      this.bakeMesh = mesh;
      const gl = renderer.getContext();
      this.half = !!(gl.getExtension('EXT_color_buffer_float') || gl.getExtension('EXT_color_buffer_half_float'));
    }
    const card = () => renderer.properties?.get(this.cube.texture)?.__webglTexture || null;
    if (this.card && card() === this.card) return;
    for (let i = 0; i < n; i++) {
      this.bakeMesh.material.uniforms.uZ.value = (i + 0.5) / n;
      renderer.setRenderTarget(this.cube, i);
      renderer.render(this.bakeScene, CAM);
    }
    this.card = card();
  }

  /** A smaller picture of the clouds if the frames are coming too slowly. */
  pace() {
    const now = performance.now(), ms = now - (this.last || now);
    this.last = now;
    if (!(ms > 0 && ms < 400)) return;
    this.ema = this.ema ? this.ema * 0.9 + ms * 0.1 : ms;
    this.slow = this.ema > 34 ? (this.slow || 0) + ms : 0;
    if (this.slow > 600 && this.scale > 0.6) { this.scale = Math.max(0.6, this.scale * 0.82); this.slow = 0; }
  }

  /**
   * Before each frame is drawn, between the water's begin() and end(). `water`
   * is the scene's Underwater; out of the water nothing here is drawn at all.
   */
  prepare(renderer, camera, water) {
    // The first time the eye goes under, everything is drawn once with nothing
    // in it: compiled then, and not in the frame a charge goes off.
    const warm = !this.warmed && !!(water && water.on);
    const live = this.list, any = live.length > 0 || this.time < this.lastBorn;
    const under = !!(water && water.on) && (any || warm) && !this.dead;
    if (!under) { for (const m of this.shown) m.visible = false; this.scale = 1; this.ema = 0; return; }
    const target = renderer.getRenderTarget(), auto = renderer.autoClear, alpha = renderer.getClearAlpha();
    const shadow = renderer.shadowMap.autoUpdate, need = renderer.shadowMap.needsUpdate;
    renderer.getClearColor(CLEAR);
    renderer.autoClear = false;
    renderer.shadowMap.autoUpdate = false; renderer.shadowMap.needsUpdate = false;
    try {
      this.bake(renderer);
      this.pace();
      camera.updateMatrixWorld();
      this.frame++;
      const day = water.light.g / 0.068;
      this.light.uTop.value.setRGB(0.60, 0.76, 0.78).multiplyScalar(day * (0.72 + 0.38 * water.shine));
      this.light.uSky.value.copy(water.back.material.uniforms.uSky.value);
      this.fill(camera);
      if (warm) {
        this.warmed = true;
        for (const m of this.shown) m.visible = true;
        this.rect ||= [-0.01, -0.01, 0.01, 0.01];
      }
      this.sendCloud();
      renderer.getDrawingBufferSize(BUF);
      this.cloudMat.uniforms.uTime.value = this.time;
      this.cloudMat.uniforms.uPix.value = BUF.y * camera.projectionMatrix.elements[5] / 2;
      this.cloud.visible = true;
      this.drawFoam(renderer, camera);
    } finally {
      renderer.autoClear = auto;
      renderer.setClearColor(CLEAR, alpha);
      renderer.shadowMap.autoUpdate = shadow; renderer.shadowMap.needsUpdate = need;
      renderer.setRenderTarget(target);
    }
  }

  /** Put every blast's numbers where the card reads them. */
  fill(camera) {
    const S = this.shape, c = camera.position;
    const n = { gas: 0, going: 0, shocks: 0, roof: 0, glow: 0, foam: 0 };
    const put = (m, i, name, x, y, z, w) => m.geometry.attributes[name].setXYZW(i, x, y, z, w);
    const far = (B) => Math.hypot(B.x - c.x, B.y - c.y, B.z - c.z);
    // The furthest first, so the nearer clouds are laid over them.
    const order = [...this.list].sort((a, b) => far(b) - far(a));
    const clouds = [];
    for (const B of order) {
      const t = B.t;
      blastShape(B, t, S);
      const age = t + B.seed * 50;
      if (S.skin > 0.05) {
        const k = S.whole < 0.8 ? 'going' : 'gas', i = n[k]++, m = this[k];
        put(m, i, 'aAt', B.x, S.gasY, B.z, S.gasR);
        put(m, i, 'aLook', Math.min(1.1, S.wrinkle), S.jet, S.whole, S.fire);
        put(m, i, 'aMore', B.seed, age, 0, 0);
      }
      if (t < 0.09) {
        const i = n.shocks++;
        put(this.shocks, i, 'aAt', B.x, B.y, B.z, Math.max(0.5, SHOCK * t));
        put(this.shocks, i, 'aLook', 0, 0, (1 - t / 0.09) * 0.9, 0);
        put(this.shocks, i, 'aMore', B.seed, 0, 0, 0);
      }
      // The shock gets to the surface, and the sea there goes white and stands
      // up in spray; and later the cloud comes up under it.
      const hit = t - B.depth / SHOCK;
      const boil = S.foam > 0 && S.foamY + S.foamH > -1 ? 0.95 * span(-1, 2, S.foamY + S.foamH) * (1 - S.gone) * Math.min(1, S.foam * 1.5) : 0;
      const torn = hit > 0 ? Math.min(1, 2.2 * Math.cbrt(B.kg) / (B.depth + 4)) * span(0, 0.05, hit) * Math.exp(-hit / 0.9) : 0;
      const wide = 6 + 3.2 * Math.cbrt(B.kg) + 0.7 * B.depth;
      for (const [white, r] of [[torn, wide * settle(hit, 0.06) + 1], [boil, S.foamR * 1.7]]) {
        if (white < 0.02) continue;
        const i = n.roof++;
        put(this.roof, i, 'aAt', B.x, B.z, r, white);
        put(this.roof, i, 'aMore', B.seed, age, 0, 0);
      }
      if (S.flash > 0.012) {
        const i = n.glow++;
        put(this.glow, i, 'aAt', B.x, S.gasY, B.z, S.flash * Math.cbrt(B.kg) * 1.5);
        this.glow.geometry.attributes.aBig.setX(i, 30 + 9 * Math.cbrt(B.kg));
      }
      if (S.foam > 0.01 && S.gone < 0.99) {
        clouds.push([S.foam * (1 - S.gone) * S.foamR / (4 + far(B)), B.x, S.foamY, B.z, S.ring, S.foamR, S.foamH, S.tailD > 0 ? S.tail : S.foamY, S.foam,
          S.gasY, S.whole >= 0.8 ? S.gasR : 0, S.soot, S.gone, B.seed, age, S.tailD, B.vents ? S.fire : 0]);
      }
    }
    // The ones that show most, if there are too many.
    const least = clouds.length > CLOUDS ? clouds.map((q) => q[0]).sort((a, b) => b - a)[CLOUDS - 1] : 0;
    this.rect = null;
    for (const q of clouds) {
      if (q[0] < least || n.foam >= CLOUDS) continue;
      const i = n.foam++;
      for (let k = 0; k < 4; k++) put(this.foam, i, `a${k}`, q[1 + k * 4], q[2 + k * 4], q[3 + k * 4], q[4 + k * 4]);
      this.cover(camera, q[1], q[2], q[3], q[5] * 1.5, Math.min(q[7], q[2] - q[6] * 1.5), Math.min(0.5, q[2] + q[6] * 1.5));
    }
    for (const k of Object.keys(n)) {
      const m = this[k];
      m.geometry.instanceCount = n[k];
      if (k !== 'foam') m.visible = n[k] > 0;
      if (!n[k]) continue;
      for (const [name, a] of Object.entries(m.geometry.attributes)) {
        if (name === 'position') continue;
        a.clearUpdateRanges();
        a.addUpdateRange(0, n[k] * a.itemSize);
        a.needsUpdate = true;
      }
    }
  }

  /** Let the picture's part of the screen take in this box. */
  cover(camera, x, y, z, r, lo, hi) {
    const q = this.rect || (this.rect = [1, 1, -1, -1]);
    for (let i = 0; i < 8; i++) {
      V.set(x + (i & 1 ? r : -r), i & 2 ? hi : lo, z + (i & 4 ? r : -r), 1).applyMatrix4(camera.matrixWorldInverse).applyMatrix4(camera.projectionMatrix);
      if (V.w < 0.1) { q[0] = q[1] = -1; q[2] = q[3] = 1; return; }
      q[0] = Math.max(-1, Math.min(q[0], V.x / V.w)); q[1] = Math.max(-1, Math.min(q[1], V.y / V.w));
      q[2] = Math.min(1, Math.max(q[2], V.x / V.w)); q[3] = Math.min(1, Math.max(q[3], V.y / V.w));
    }
  }

  drawFoam(renderer, camera) {
    const q = this.rect;
    this.lay.visible = !!q && this.half && q[2] > q[0] && q[3] > q[1];
    if (!this.lay.visible) return;
    const h = Math.max(48, Math.round(Math.min(BUF.y, this.grade.rows * this.scale) / 8) * 8);
    const w = Math.max(48, Math.round(h * BUF.x / Math.max(1, BUF.y)));
    if (!this.picture) {
      this.picture = new THREE.WebGLRenderTarget(w, h, {
        count: 2, type: THREE.HalfFloatType, format: THREE.RGBAFormat, depthBuffer: false, stencilBuffer: false,
        minFilter: THREE.LinearFilter, magFilter: THREE.LinearFilter, generateMipmaps: false,
      });
    }
    const P = this.picture;
    if (P.width !== w || P.height !== h) P.setSize(w, h);
    const u = this.foam.material.uniforms, pe = camera.projectionMatrix.elements;
    u.uPix.value = 2 / (pe[5] * h);
    u.uFrame.value = this.frame % 64;
    this.foam.visible = true;
    renderer.setRenderTarget(P);
    renderer.setClearColor(0x000000, 0);
    renderer.clear(true, false, false);
    renderer.render(this.foamScene, camera);
    const l = this.lay.material.uniforms;
    l.uC.value = P.textures[0]; l.uD.value = P.textures[1];
    l.uTexel.value.set(1 / w, 1 / h);
    l.uPZ.value.set(pe[10], pe[14]);
    l.uRect.value.fromArray(q);
  }

  /** The bubbles made since the last frame drawn. */
  sendCloud() {
    if (this.hi < 0) return;
    for (const k of ['position', 'aVel', 'aBorn']) {
      const a = this.cloudGeo.attributes[k];
      a.clearUpdateRanges();
      a.addUpdateRange(this.lo * a.itemSize, (this.hi - this.lo + 1) * a.itemSize);
      a.needsUpdate = true;
    }
    this.lo = Infinity;
    this.hi = -1;
  }

  dispose() {
    this.dead = true;
    for (const m of [...this.shown, this.foam, this.bakeMesh]) {
      if (!m) continue;
      m.parent?.remove(m);
      m.geometry.dispose();
      m.material.dispose();
    }
    this.cube?.dispose();
    this.picture?.dispose();
    this.cube = this.picture = null;
    this.noise.value = null;
  }
}
