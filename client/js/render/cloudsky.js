// The sky of a battle: real cloud, for every graphics mode there is.
//
// Cloud that looks like cloud has to be worked out as a solid: a ray sent
// through it step by step, and from each step another towards the sun to find
// how much of the light gets that far. That is far too much to do for every
// pixel of every frame, on a telephone above all. But a cloud five miles off
// does not change while you look at it. So the whole vault is worked out once,
// as the battle is being laid out, into one picture of it all the way round
// from the horizon to the zenith -- a few tiles of it a frame, so there is
// never a long one -- and from then on the sky costs a pixel one look at that
// picture, which is less than the plain noise Ultra used to draw its cloud
// with. The sea reads the same picture, so the cloud lies in the water too.
//
// The picture holds light (its square root, so eight bits go far enough) and
// how much of the sky behind it the cloud hides. The air, the light
// round the sun and the stars are drawn behind it by the dome's own shader, pixel by pixel.
// It turns a very little with time, as a sky that is drifting does.
import * as THREE from '../../../vendor/three.module.js';
import { NOISE_FRAG } from './nukevolume.js';
import { away } from './seafft.js';

/** How the picture is laid out: right round across it, and up it by a curve that favours the horizon. */
const LAY = 0.6;

/** What reads the picture: the dome, and the sea for its reflection. */
export const CLOUD_GLSL = /* glsl */`
uniform sampler2D uClouds;     // light (rooted) and cover, all round and from horizon to zenith
uniform vec4 uCloudK;          // x how much of it is up, y how far round it has turned, z how bright 1 is
// The cloud along d, light and cover (light already by its cover).
vec4 cloudAt(vec3 d, float lod) {
  if (uCloudK.x <= 0.0 || d.y <= 0.0) return vec4(0.0);
  // asin and atan by the short way: right to a tenth of a texel, and this is
  // asked for nearly every pixel of sky and sea.
  float y = min(d.y, 1.0);
  float el = 1.0 - sqrt(1.0 - y) * (1.0 + y * (-0.1350292 + y * (0.0472810 - y * 0.0119244)));
  vec2 a = abs(d.xz);
  float t = min(a.x, a.y) / max(max(a.x, a.y), 1e-6), t2 = t * t;
  float at = t * (0.15912 + t2 * (-0.052186 + t2 * (0.0268 - t2 * 0.0087332)));
  if (a.x > a.y) at = 0.25 - at;
  if (d.z < 0.0) at = 0.5 - at;
  if (d.x < 0.0) at = -at;
  vec4 c = textureLod(uClouds, vec2(at + uCloudK.y, pow(max(el, 0.0), ${LAY.toFixed(2)})), lod);
  return vec4(c.rgb * c.rgb * uCloudK.z, c.a) * uCloudK.x;
}
`;

const QUAD = /* glsl */`
in vec3 position;
out vec2 vUv;
void main() { vUv = position.xy * 0.5 + 0.5; gl_Position = vec4(position.xy, 0.0, 1.0); }`;

const MARCH = /* glsl */`
precision highp float;
precision highp sampler3D;
out vec4 o;
uniform sampler3D uVol;
uniform vec2 uRes;
uniform vec3 uSun, uSunCol, uSkyCol, uLowCol, uHaze;
uniform vec4 uDeck;       // base (km), how tall the tallest stands, how much sky it covers, how flat a lid it is
uniform vec4 uAir;        // how far off it is lost in the haze (km), rain under it, high cloud, how bright 1 is
uniform vec2 uSeed;
uniform vec3 uKind;       // shoals of small cloud, mares' tails, long bars and veil
const float PI = 3.14159265;
const float RE = 6371.0;

// How much cloud there is over this piece of sea, before its height is asked.
// The noise is a tile, and laid straight it came round again every few miles: a sky of the same
// clouds the same way apart. So it is read off a map that is itself pushed about by
// miles, at sizes no whole number of one another and each turned its own way; and
// how much there is, how big it grows and how high its foot is all wander across
// the sky, as they do: a crowd here, nothing for ten miles, a few rags beyond.
vec2 gPush;       // how far the air here has been pushed about, km
vec3 gKind;       // how big the cloud grows here, how high its foot stands, how torn it is
float field(vec2 p) {
  vec2 q = mat2(0.86, 0.51, -0.51, 0.86) * p + uSeed * 40.0;
  vec4 w0 = textureLod(uVol, vec3(q / 83.0, uSeed.x), 0.0);
  vec4 w1 = textureLod(uVol, vec3(q.yx / 27.0 + 0.37, uSeed.y), 0.0);
  gPush = (vec2(w0.g, w1.g) - 0.5) * 9.0 + (vec2(w1.a, w0.a) - 0.5) * 1.6;
  vec2 r = q + gPush;
  float big = textureLod(uVol, vec3(r / 61.0, 0.13 + uSeed.x), 0.0).g;
  // Drawn out along the wind, and broken across it.
  float mid = textureLod(uVol, vec3(mat2(0.54, 0.84, -0.84, 0.54) * r * vec2(1.0, 0.72) / 21.0, 0.41), 0.0).a;
  float small = textureLod(uVol, vec3(mat2(0.21, -0.98, 0.98, 0.21) * r / 13.7 + 0.3, 0.83), 0.0).r;
  float crowd = smoothstep(0.28, 0.72, w0.g * 0.6 + w1.g * 0.4);
  gKind = vec3(smoothstep(0.35, 0.75, big * 0.55 + w1.a * 0.45), w0.a - 0.5, smoothstep(0.62, 0.30, big));
  float c = big * 0.40 + mid * 0.42 + small * 0.46 + (crowd - 0.5) * 0.42 * (1.0 - uDeck.w);
  // A lid has no gaps in it; a fair sky is mostly gaps.
  float f = clamp((c - mix(0.92, 0.30, uDeck.z)) / mix(0.30, 0.34, uDeck.w), 0.0, 1.0);
  // Heaped cloud goes up in cells a mile or two across, with sinking air and clear
  // sky round each: a crowd of it is many clouds and never one roof.
  float heap = 1.0 - uDeck.w;
  if (f > 0.0 && heap > 0.0) {
    float cell = textureLod(uVol, vec3(mat2(0.80, 0.60, -0.60, 0.80) * r / 9.3, 0.19), 0.0).r * 0.62
               + textureLod(uVol, vec3(r.yx / 11.9 + 0.5, 0.57), 0.0).a * 0.38;
    float lo = mix(0.47, 0.40, smoothstep(0.55, 0.85, uDeck.z));
    f *= mix(1.0, smoothstep(lo - 0.06, lo + 0.30, cell + (f - 0.5) * 0.16), min(1.0, heap * 1.4));
  }
  // None right over his head: there one cloud is half the sky, and all of it the underside.
  f *= mix(1.0, smoothstep(1.2, 6.5, length(p)), heap);
  return f;
}
// How thick the cloud is at p (km), at height h over the sea. Asked straight after field() of the same place.
float dens(vec3 p, float h, float f, bool fine) {
  float heap = 1.0 - uDeck.w;
  float tall = uDeck.y * mix(0.10 + 0.90 * pow(f, 0.8) * (0.40 + 0.70 * gKind.x), 0.75 + 0.25 * f, uDeck.w);
  // A lid sags and lifts underneath: rolls and pouches, not a ceiling.
  float sag = uDeck.w * 0.62 * textureLod(uVol, vec3(p.xz / 8.5, 0.23), 0.0).a + uDeck.w * 0.20 * textureLod(uVol, vec3(p.zx / 2.9, 0.61), 0.0).r;
  float y = (h - uDeck.x - sag - heap * gKind.y * 0.22) / tall;
  if (y <= 0.0 || y >= 1.0) return 0.0;
  // Nearly flat underneath, where the air reaches its dew point, and heaped on top.
  float prof = smoothstep(0.0, 0.10 + 0.10 * gKind.z, y) * (1.0 - smoothstep(0.22 + 0.42 * f, 1.0, y));
  // The higher the further it leans down the wind.
  vec3 lean = vec3(0.26, 0.0, 0.15) * (h - uDeck.x) * heap;
  vec3 b = p - lean; b.xz += gPush * 0.6;
  vec4 a = textureLod(uVol, b / 5.6 + vec3(0.0, uSeed.y, 0.0), 0.0);
  vec4 a2 = textureLod(uVol, mat3(0.36, 0.48, -0.80, -0.80, 0.60, 0.0, 0.48, 0.64, 0.60) * b / 3.3 + 0.61, 0.0);
  float s = mix(a.r * 0.52 + a2.r * 0.34 + a.b * 0.32, a.a * 0.40 + a2.a * 0.26 + a.r * 0.46, 0.25 + 0.45 * gKind.z * heap);
  // It is the lumps that shape a heap, not the ground plan of it: that made walls.
  s = mix(s, 0.50 + (s - 0.52) * 1.7, heap);
  // Where the cover runs out the cloud has thinned to nothing already: cut off
  // at the edge of it, it ended in a wall.
  float d = s - (1.0 - prof * (0.50 + 0.50 * f) * smoothstep(0.0, 0.32, f)) * 0.98 + 0.10;
  if (d <= 0.0) return 0.0;
  if (fine) {
    // Eaten into, by lumps and by smaller lumps, the more the nearer its edge
    // and its top: hard and knuckled where it is still boiling up, frayed into
    // rags and threads where it is drying out and underneath.
    vec4 e = textureLod(uVol, b.yzx / 2.1 + 0.17, 0.0);
    vec3 z = b + (e.gar - 0.5) * vec3(0.55, 0.30, 0.55);
    vec4 e2 = textureLod(uVol, z.zxy / 0.83, 0.0);
    vec4 e3 = textureLod(uVol, (z + (e2.gar - 0.5) * 0.16) / 0.31, 0.0);
    float rag = clamp(gKind.z * 0.75 + 0.35 * (1.0 - smoothstep(0.0, 0.35, y)), 0.0, 1.0);
    float lump = (1.0 - e.b) * 0.42 + (1.0 - e2.r) * 0.36 + (1.0 - e3.r) * 0.22;
    float torn = abs(e.a - 0.5) * 0.9 + abs(e2.a - 0.5) * 1.0 + e3.a * 0.42;
    float w = mix(lump, torn, rag);
    d -= w * w * mix(1.02, 1.05, rag) * (1.0 - clamp(d * 0.80, 0.0, 0.62));
  }
  return clamp(d * mix(5.0, 2.6, gKind.z * heap), 0.0, 1.0);
}
float hg(float c, float g) { float g2 = g * g; return (1.0 - g2) / (4.0 * PI * pow(1.0 + g2 - 2.0 * g * c, 1.5)); }
float up(vec3 p) { return p.y + dot(p.xz, p.xz) / (2.0 * RE); }

// How far off a sheet h km up is, along a way that climbs s.
float layer(float s, float h) { return -RE * s + sqrt(RE * RE * s * s + 2.0 * RE * h + h * h); }
float shoal(vec2 m) {
  vec4 w = textureLod(uVol, vec3(m / 41.0, 0.45), 0.0), v = textureLod(uVol, vec3(m.yx / 17.0 + 0.2, 0.95), 0.0);
  float where = smoothstep(0.47, 0.74, w.g * 0.62 + v.g * 0.24 + textureLod(uVol, vec3(m / 9.7, 0.52), 0.0).a * 0.14 + (uKind.x - 0.7) * 0.18);
  if (where <= 0.0) return 0.0;
  vec2 q = m + (vec2(w.a, v.g) - 0.5) * 1.3;
  // Ripples lie across the wind, never quite straight nor quite the same way apart, and in places not at all.
  float ph = dot(q, vec2(0.83, 0.56)) * 3.6 + (w.g - 0.5) * 9.0 + (v.g - 0.5) * 2.6;
  float rip = 0.5 + 0.5 * sin(ph), hold = smoothstep(0.38, 0.62, v.a);
  float curd = textureLod(uVol, vec3(q / 5.1, 0.3), 0.0).b * 0.58 + textureLod(uVol, vec3(q.yx / 1.9, 0.65), 0.0).a * 0.42;
  float c = curd + (rip - 0.5) * 0.34 * hold;
  return where * smoothstep(0.62 - 0.30 * where, 0.92 - 0.26 * where, c + 0.06);
}
void main() {
  vec2 uv = gl_FragCoord.xy / uRes;
  float el = pow(uv.y, 1.0 / ${LAY.toFixed(2)}) * PI * 0.5, az = uv.x * 2.0 * PI;
  vec3 d = vec3(sin(az) * cos(el), sin(el), cos(az) * cos(el));
  float mu = dot(d, uSun);
  // In at the bottom of the deck and out at the top of it, over a round sea.
  float sE = max(d.y, 1e-4), lo = uAir.y > 0.0 ? 0.0 : uDeck.x, hi = uDeck.x + uDeck.y;
  float t0 = -RE * sE + sqrt(RE * RE * sE * sE + 2.0 * RE * lo + lo * lo);
  float t1 = min(-RE * sE + sqrt(RE * RE * sE * sE + 2.0 * RE * hi + hi * hi), 95.0);
  vec3 L = vec3(0.0);
  float T = 1.0, far = 0.0, farW = 0.0;
  const float S = 26.0;     // how fast the thickest of it swallows light, a kilometre
  float jit = fract(52.9829189 * fract(dot(gl_FragCoord.xy, vec2(0.06711056, 0.00583715))));
  // Forward through its thin edges, back off its thick ones.
  float ph0 = mix(hg(mu, 0.75), hg(mu, -0.15), 0.45), ph1 = mix(hg(mu, 0.40), hg(mu, -0.08), 0.5), ph2 = 1.0 / (4.0 * PI);
  float t = t0;
  float coarse = max((t1 - t0) / float(STEPS), 0.05);
  t += coarse * jit;
  float last = coarse;
  int near = 0;             // how many more fine steps before it strides again
  float met = 0.0;          // and never before it is past where the cloud was met
  for (int i = 0; i < STEPS * 6; i++) {
    if (t > t1 || T < 0.01) break;
    vec3 p = d * t;
    float h = up(p), f = field(p.xz);
    if (h < uDeck.x) {
      // Rain hanging under it, in shafts.
      float st = max(0.35, t * 0.03);
      float r = smoothstep(0.55, 1.0, f) * uAir.y * (0.25 + 0.75 * smoothstep(0.35, 0.7, textureLod(uVol, vec3(p.xz / 9.0, 0.7), 0.0).g));
      float a = 1.0 - exp(-r * st * 0.30);
      L += T * a * mix(uLowCol, uSkyCol, 0.35) * 0.8;
      far += T * a * t; farW += T * a;
      T *= 1.0 - a;
      t += st;
      continue;
    }
    // Long strides through clear air; and where one lands in cloud, back to
    // where it came from and in again by short ones.
    float st = f > 0.0 ? min(coarse * 0.6, 0.55) : coarse, x = 0.0;
    if (near == 0) {
      if (f > 0.0 && dens(p, h, f, false) > 0.0) { met = t + 0.12; t -= last; near = 7; continue; }
    } else {
      x = dens(p, h, f, true);
      st = max(0.020, t * 0.0042) * (x > 0.0 ? 1.0 : 1.6);
      near = x > 0.0 ? 7 : t < met ? near : near - 1;
    }
    last = st;
    if (x > 0.0) {
      float tau = 0.0, sl = 0.045;
      vec3 q = p;
      for (int k = 0; k < SUNS; k++) {
        q += uSun * sl;
        float qh = up(q);
        tau += dens(q, qh, field(q.xz), k < 2) * sl;
        sl *= 1.75;
      }
      // The last of the looks is a long one, in cloud or out of it: held, or its end is a line across her foot.
      tau = 9.0 * (1.0 - exp(-tau * S / 9.0));
      float a = 1.0 - exp(-x * S * st);
      // Light that has been thrown about inside it many times gets further
      // than light that has come straight: three lots of it, each going
      // further and from less of a direction than the last.
      float sun = ph0 * exp(-tau) + 0.55 * ph1 * exp(-tau * 0.32) + 0.34 * ph2 * exp(-tau * 0.10);
      // And hardly any of it comes back out of a thin edge.
      sun *= mix(1.0, 1.0 - exp(-(x * S * 0.10 + tau) * 2.4), 0.55);
      float y = clamp((h - uDeck.x) / uDeck.y, 0.0, 1.0);
      vec3 amb = mix(uLowCol, uSkyCol, smoothstep(0.0, 0.55, y)) * (0.45 + 0.55 * y) * (1.0 - 0.45 * x);
      // What is deep in it sees little of the sky: the folds between its heads are grey, and so is its foot.
      amb *= 0.72 + 0.28 * exp(-tau * 0.3);
      amb *= 0.80 + 0.40 * textureLod(uVol, vec3(p.xz / 3.7 + gPush * 0.2, 0.47), 0.0).a;
      amb *= mix(1.0, 0.40 + 1.25 * textureLod(uVol, vec3(p.xz / 15.0 + 0.4, 0.77), 0.0).g, uDeck.w);
      L += T * a * (uSunCol * sun * 4.0 * PI + amb);
      far += T * a * t; farW += T * a;
      T *= 1.0 - a;
    }
    t += st;
  }
  float A = 1.0 - T;
  // Over that, the cloud that is too thin to want marching: each a sheet at its own height, lit
  // through and shaded by what of itself lies toward the sun.
  vec2 lit = uSun.xz / max(length(uSun.xz), 1e-3);
  if (T > 0.01 && uKind.x > 0.0) {
    // Small cloud in shoals, three miles up: a mackerel sky, in ripples that bend, part and give out.
    float tm = layer(sE, 4.8);
    vec2 m = d.xz * tm + uSeed.yx * 50.0;
    vec2 e = lit * 0.35;
    float c0 = shoal(m), c1 = shoal(m + e);
    float c = c0 * min(uKind.x, 1.0) * 0.86 * smoothstep(75.0, 30.0, tm);
    vec3 cc = uSunCol * (0.30 + 0.95 * hg(mu, 0.45)) * (0.55 + 0.75 * exp(-c1 * 1.5)) + uSkyCol * 0.55;
    L += T * c * cc; far += T * c * tm * 0.6; farW += T * c; A += T * c; T *= 1.0 - c;
  }
  if (T > 0.01 && uKind.z > 0.0) {
    // Long bars and sheets of grey, smooth as if drawn with a wet brush, and a thin milk between them.
    float tm = layer(sE, 5.8);
    vec2 m = mat2(0.80, 0.60, -0.60, 0.80) * (d.xz * tm) + uSeed * 70.0;
    vec4 w = textureLod(uVol, vec3(m / 58.0, 0.27), 0.0);
    m += (w.gg - 0.5) * vec2(7.0, 2.2);
    float bar = textureLod(uVol, vec3(m * vec2(0.0085, 0.048), 0.62), 0.0).g * 0.60 + textureLod(uVol, vec3(m * vec2(0.021, 0.15) + 0.4, 0.18), 0.0).a * 0.26
              + textureLod(uVol, vec3(m * vec2(0.09, 0.40), 0.9), 0.0).a * 0.14;
    float c = smoothstep(0.50, 0.80, bar + (w.g - 0.5) * 0.35 + (uKind.z - 0.6) * 0.22);
    float body = c;
    c = (c * 0.80 + 0.16 * smoothstep(0.30, 0.65, bar)) * min(uKind.z, 1.0) * smoothstep(120.0, 50.0, tm);
    vec3 cc = uSunCol * (0.26 + 0.9 * hg(mu, 0.6)) * (1.0 - 0.58 * body) + mix(uSkyCol, uLowCol, 0.55 * body) * 0.75;
    L += T * c * cc; far += T * c * tm * 0.55; farW += T * c; A += T * c; T *= 1.0 - c;
  }
  if (T > 0.01 && uAir.z > 0.0) {
    // Ice, five miles up: fibres drawn out one way, in patches with clear sky between.
    float th = layer(sE, 8.5);
    vec2 q = mat2(0.92, 0.39, -0.39, 0.92) * (d.xz * th) + uSeed * 90.0;
    vec2 w = vec2(textureLod(uVol, vec3(q / 70.0, 0.2), 0.0).g, textureLod(uVol, vec3(q / 70.0, 0.7), 0.0).g) - 0.5;
    q += w * vec2(3.0, 1.6);
    vec2 g = q * vec2(0.017, 0.055);
    float n = textureLod(uVol, vec3(g, 0.55), 0.0).g * 0.42 + textureLod(uVol, vec3(g * 2.7, 0.15), 0.0).a * 0.34 + textureLod(uVol, vec3(g * 7.3 + w, 0.85), 0.0).a * 0.24;
    float patchy = textureLod(uVol, vec3(q / 88.0, 0.35), 0.0).g * 0.65 + textureLod(uVol, vec3(q / 31.0, 0.6), 0.0).a * 0.35;
    float c = smoothstep(0.42, 0.95, n + (patchy - 0.52) * 1.5) * uAir.z * 0.62;
    if (uKind.y > 0.0) {
      // Mares' tails: a little head, and a long bent streamer of ice falling out of it.
      vec2 t = q + vec2(0.0, 1.0) * (textureLod(uVol, vec3(q / 130.0, 0.44), 0.0).g - 0.5) * 11.0;
      float wisp = textureLod(uVol, vec3(t * vec2(0.0095, 0.098), 0.33), 0.0).a * 0.50 + textureLod(uVol, vec3(t * vec2(0.024, 0.27) + 0.2, 0.71), 0.0).a * 0.31 + textureLod(uVol, vec3(t * vec2(0.055, 0.66), 0.12), 0.0).a * 0.19;
      float where = textureLod(uVol, vec3(q / 52.0 + 0.6, 0.91), 0.0).g;
      c = max(c * (1.0 - 0.6 * uKind.y), pow(smoothstep(0.50, 0.86, wisp + (where - 0.48) * 0.62), 1.3) * 0.82 * uKind.y);
    }
    c *= smoothstep(125.0, 45.0, th);
    vec3 cc = uSunCol * (0.24 + 0.9 * hg(mu, 0.55)) + uSkyCol * 0.45;
    L += T * c * cc; far += T * c * th * 0.5; farW += T * c; A += T * c;
  }
  // The air between: the further off it stands the more of it is haze.
  float dist = farW > 0.0 ? far / farW : 0.0;
  float k = 1.0 - exp(-pow(dist / uAir.x, 1.35));
  L = mix(L, uHaze * A, k);
  o = vec4(sqrt(clamp(L / uAir.w, 0.0, 1.0)), clamp(A, 0.0, 1.0));
}`;

// The sun's rays, let down through the gaps in the cloud. From each bearing
// the way back to the sun is walked, and what cloud lies along it keeps the
// light off: where it lies thick there is shade, and where there is a gap a
// beam, all of them fanned out from where the sun is. The sun itself is never
// drawn (the owner's asking), only what it does to the air.
const RAYS = /* glsl */`
precision highp sampler3D;
in vec2 vUv;
out vec4 o;
uniform sampler2D uRaw;
uniform sampler3D uVol;
uniform vec3 uSun;
uniform vec4 uRay;        // how much, how far round they reach, how low the sun is, how grey the day
const float PI = 3.14159265;
vec3 way(vec2 uv) {
  float el = pow(uv.y, 1.0 / ${LAY.toFixed(2)}) * PI * 0.5, az = uv.x * 2.0 * PI;
  return vec3(sin(az) * cos(el), sin(el), cos(az) * cos(el));
}
vec2 lay(vec3 d) { return vec2(atan(d.x, d.z) * 0.15915494, pow(asin(clamp(d.y, 0.0, 1.0)) * 0.63661977, ${LAY.toFixed(2)})); }
void main() {
  vec3 d = way(vUv);
  float mu = dot(d, uSun), ang = acos(clamp(mu, -1.0, 1.0));
  // Which beam this is: the bearing round the sun.
  vec3 e = normalize(cross(uSun, vec3(0.0, 1.0, 0.0))), f = cross(e, uSun);
  float turn = atan(dot(d, f), dot(d, e));
  // Cloud nobody can see from here cuts them too: a few broad beams and a few
  // narrow ones, going softly from one to the next.
  vec2 r = vec2(cos(turn), sin(turn));
  float beam = textureLod(uVol, vec3(r * 0.50, 0.31), 0.0).g * 0.72 + textureLod(uVol, vec3(r * 0.62, 0.67), 0.0).a * 0.28;
  // Close in they run together into plain brightness: they never meet in a point.
  beam = mix(0.62, smoothstep(0.30, 0.76, beam), smoothstep(0.07, 0.42, ang));
  float open = 0.0, w = 0.0;
  for (int i = 0; i < 40; i++) {
    float t = (float(i) + 0.5) / 40.0;
    vec3 q = normalize(mix(d, uSun, t));
    float k = 0.35 + t;
    open += (1.0 - textureLod(uRaw, lay(q), 0.0).a) * k; w += k;
  }
  open /= w;
  open = mix(0.72, open, smoothstep(0.02, 0.22, ang));
  float seen = smoothstep(0.12, 0.98, open);
  float fall = exp(-ang * ang / (uRay.y * uRay.y)) + 0.35 * exp(-ang / uRay.y * 1.2);
  // The air low down has more in it to be lit.
  float air = 0.45 + 0.55 * exp(-max(d.y, 0.0) * 2.2);
  o = vec4(vec3(uRay.x * fall * air * seen * (0.42 + 0.58 * beam)), 1.0);
}`;

// The grain of the march taken out, and the picture its mip levels are made from.
const FINISH = /* glsl */`
precision highp float;
in vec2 vUv;
out vec4 o;
uniform sampler2D uRaw, uRays;
uniform vec2 uRes;
uniform vec3 uRayCol;
uniform float uBright;
void main() {
  vec2 e = 1.0 / uRes;
  vec4 c = vec4(0.0);
  float w = 0.0;
  for (int y = -2; y <= 2; y++) for (int x = -2; x <= 2; x++) {
    float k = exp(-float(x * x + y * y) * 0.75);
    c += texture(uRaw, vUv + vec2(float(x), float(y)) * e) * k; w += k;
  }
  c /= w;
  // Kept as its root, so squared to be added to and rooted again.
  float r = texture(uRays, vUv).r;
  vec3 L = c.rgb * c.rgb + uRayCol * r * (1.0 - 0.55 * c.a) / uBright;
  o = vec4(sqrt(min(L, vec3(1.0))), c.a);
}`;

const CAM = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1);
const NONE = new THREE.DataTexture(new Uint8Array(4), 1, 1);
NONE.needsUpdate = true;
const CLEAR = new THREE.Color();
const VOL = 64;

function pass(frag, uniforms, defines = {}) {
  const mat = new THREE.RawShaderMaterial({
    glslVersion: THREE.GLSL3, vertexShader: QUAD, fragmentShader: `precision highp float;\nprecision highp int;\n${frag}`, uniforms, defines,
    depthTest: false, depthWrite: false, blending: THREE.NoBlending, toneMapped: false,
  });
  const mesh = new THREE.Mesh(new THREE.PlaneGeometry(2, 2), mat);
  mesh.frustumCulled = false;
  const scene = new THREE.Scene();
  scene.matrixWorldAutoUpdate = false;
  scene.add(mesh);
  return { mat, mesh, scene, u: uniforms };
}
const onCard = (r, tex) => { try { return r.properties.get(tex).__webglTexture || null; } catch { return null; } };

/** How big the picture is and how finely it is marched, by how much a preset draws. */
export function skyGrade(q) {
  if (q.oceanLite) return { w: 1536, h: 512, steps: 40, suns: 4 };
  if (q.ultra === true) return { w: 4096, h: 1280, steps: 72, suns: 6 };
  if (q.ultra || q.particles > 1.4) return { w: 3584, h: 1024, steps: 64, suns: 6 };
  if (q.particles >= 1) return { w: 3072, h: 896, steps: 56, suns: 5 };
  return { w: 2048, h: 640, steps: 48, suns: 5 };
}

export class CloudSky {
  constructor(grade = skyGrade({ particles: 1 })) {
    this.grade = grade;
    /** What the dome and the sea both read it by; the same objects in each. */
    this.uniforms = { uClouds: { value: NONE }, uCloudK: { value: new THREE.Vector4(0, 0, 1, 0) } };
    this.uFray = { value: NONE };
    this.at = -1;           // which tile is next; -1 is nothing asked for yet
    this.vol = 0;
    this.dead = false;
    this.look = null;
  }

  /**
   * The weather and the hour. Colours are light as the scene has it, before the
   * tone mapping.
   * @param o.sun      which way the sun (or moon) is
   * @param o.sunCol   its light on a cloud; @param o.sky the light from overhead; @param o.low from under it
   * @param o.haze     what the air far off is
   * @param o.cover    0 a few fair-weather clouds .. 1 none of the sky showing
   * @param o.lid      0 heaped cloud .. 1 a flat grey deck
   * @param o.base,o.tall how high its foot is and how tall it stands, km
   * @param o.air      how far off cloud is lost in the haze, km
   * @param o.rain     how much hangs under it; @param o.high how much ice cloud over it
   * @param o.shoal,o.tails,o.bars how much there is of each other kind (SKIES)
   * @param o.bright   the brightest it can hold
   */
  set(o) {
    this.look = { cover: 0.3, lid: 0, base: 0.8, tall: 1.9, air: 48, rain: 0, high: 0.6, shoal: 0, tails: 0, bars: 0, bright: 2.4, seed: 0.37, rays: 0, reach: 0.6, rayCol: 0xffffff, ...o };
    this.at = 0;
    return this;
  }

  build(renderer) {
    if (this.march || this.dead) return;
    const gl = renderer.getContext();
    if (typeof WebGL2RenderingContext !== 'undefined' && !(gl instanceof WebGL2RenderingContext)) { this.dead = true; return; }
    const G = this.grade, most = renderer.capabilities?.maxTextureSize || 4096;
    const k = Math.min(1, most / G.w);
    this.w = Math.round(G.w * k); this.h = Math.round(G.h * k);
    const c = this.cube = new THREE.WebGL3DRenderTarget(VOL, VOL, VOL, { depthBuffer: false });
    c.texture.format = THREE.RGBAFormat; c.texture.type = THREE.UnsignedByteType;
    c.texture.wrapS = c.texture.wrapT = c.texture.wrapR = THREE.RepeatWrapping;
    c.texture.minFilter = c.texture.magFilter = THREE.LinearFilter;
    c.texture.generateMipmaps = false;
    this.vol = 0;
    // One slice of the noise kept, for the dome to fray the edges with.
    this.fray ||= new THREE.WebGLRenderTarget(256, 256, {
      type: THREE.UnsignedByteType, format: THREE.RGBAFormat, depthBuffer: false, wrapS: THREE.RepeatWrapping, wrapT: THREE.RepeatWrapping,
      magFilter: THREE.LinearFilter, minFilter: THREE.LinearMipmapLinearFilter, generateMipmaps: true,
    });
    this.slice = pass(`${NOISE_FRAG}`, { uZ: { value: 0 } });
    const L = this.look, col = (v) => ({ value: new THREE.Color(v) });
    this.march = pass(MARCH, {
      uVol: { value: c.texture }, uRes: { value: new THREE.Vector2(this.w, this.h) }, uSun: { value: new THREE.Vector3(0, 1, 0) },
      uSunCol: col(1), uSkyCol: col(1), uLowCol: col(1), uHaze: col(1), uKind: { value: new THREE.Vector3() }, uDeck: { value: new THREE.Vector4() }, uAir: { value: new THREE.Vector4() },
      uSeed: { value: new THREE.Vector2(L.seed, L.seed * 0.61) },
    }, { STEPS: G.steps, SUNS: G.suns });
    this.finish = pass(FINISH, {
      uRaw: { value: null }, uRays: { value: null }, uRes: { value: new THREE.Vector2(this.w, this.h) }, uRayCol: col(1), uBright: { value: 1 },
    });
    this.beams = pass(RAYS, { uRaw: { value: null }, uVol: { value: c.texture }, uSun: { value: new THREE.Vector3(0, 1, 0) }, uRay: { value: new THREE.Vector4() } });
    this.raw = this.picture(false);
    this.rays = this.picture(false, Math.round(this.w / 4), Math.round(this.h / 4));
  }

  picture(mips, w = this.w, h = this.h) {
    const rt = new THREE.WebGLRenderTarget(w, h, {
      type: THREE.UnsignedByteType, format: THREE.RGBAFormat, depthBuffer: false, stencilBuffer: false,
      wrapS: THREE.RepeatWrapping, wrapT: THREE.ClampToEdgeWrapping, magFilter: THREE.LinearFilter,
      minFilter: mips ? THREE.LinearMipmapLinearFilter : THREE.LinearFilter, generateMipmaps: mips,
    });
    return rt;
  }

  /**
   * Some more of it, before the scene is drawn: `much` tiles, 1 to a frame when
   * frames are long, a good many while nobody is looking yet. Costs nothing once
   * it is done.
   */
  prepare(renderer, much = 3) {
    if (this.dead || !this.look || away(renderer)) return;
    // A card that has let go of everything has let go of this too.
    if (this.out && this.at < 0) {
      if (onCard(renderer, this.out.texture) === this.card) {
        const k = this.uniforms.uCloudK.value;
        if (k.x < 1) k.x = Math.min(1, k.x + 0.04);
        return;
      }
      this.at = 0;
      this.free();
    }
    if (this.at < 0) return;
    // Let go of half way through, what was drawn of it is gone: from the beginning, or
    // the rest of it is marched through noise that is not there and the sky is bare.
    if (this.march && this.vol && onCard(renderer, this.cube.texture) !== this.half) { this.shed(); this.at = 0; }
    this.build(renderer);
    if (this.dead) return;
    const target = renderer.getRenderTarget(), auto = renderer.autoClear, alpha = renderer.getClearAlpha();
    const sh = renderer.shadowMap, was = sh && [sh.autoUpdate, sh.needsUpdate];
    renderer.getClearColor(CLEAR);
    renderer.autoClear = false;
    if (sh) { sh.autoUpdate = false; sh.needsUpdate = false; }
    try {
      if (this.vol < VOL) {
        if (!this.vol) {
          this.slice.u.uZ.value = 0.37;
          renderer.setRenderTarget(this.fray);
          renderer.render(this.slice.scene, CAM);
          this.uFray.value = this.fray.texture;
        }
        for (let i = 0; i < much * 8 && this.vol < VOL; i++, this.vol++) {
          this.slice.u.uZ.value = (this.vol + 0.5) / VOL;
          renderer.setRenderTarget(this.cube, this.vol);
          renderer.render(this.slice.scene, CAM);
        }
        this.half = onCard(renderer, this.cube.texture);
        return;
      }
      if (this.at === 0) this.aim();
      const across = 8, down = 32;     // small, so that a frame's share of it is never felt
      for (let i = 0; i < much && this.at < across * down; i++, this.at++) {
        const x = this.at % across, y = Math.floor(this.at / across), rt = this.raw;
        const x0 = Math.floor(this.w * x / across), y0 = Math.floor(this.h * y / down);
        rt.scissorTest = true;
        rt.scissor.set(x0, y0, Math.ceil(this.w / across) + 1, Math.ceil(this.h / down) + 1);
        renderer.setRenderTarget(rt);
        renderer.render(this.march.scene, CAM);
      }
      if (this.at < across * down) return;
      this.out ||= this.picture(true);
      this.beams.u.uRaw.value = this.finish.u.uRaw.value = this.raw.texture;
      renderer.setRenderTarget(this.rays);
      renderer.render(this.beams.scene, CAM);
      this.finish.u.uRays.value = this.rays.texture;
      renderer.setRenderTarget(this.out);
      renderer.render(this.finish.scene, CAM);
      this.at = -1;
      this.uniforms.uClouds.value = this.out.texture;
      this.uniforms.uCloudK.value.z = this.look.bright;
      this.card = onCard(renderer, this.out.texture);
      // What it was made with is not wanted again.
      this.shed();
    } finally {
      renderer.autoClear = auto;
      renderer.setClearColor(CLEAR, alpha);
      if (sh) { sh.autoUpdate = was[0]; sh.needsUpdate = was[1]; }
      renderer.setRenderTarget(target);
    }
  }

  aim() {
    const L = this.look, u = this.march.u;
    u.uSun.value.copy(L.sun).normalize();
    u.uSunCol.value.set(L.sunCol); u.uSkyCol.value.set(L.sky); u.uLowCol.value.set(L.low); u.uHaze.value.set(L.haze);
    u.uDeck.value.set(L.base, L.tall, L.cover, L.lid);
    u.uAir.value.set(L.air, L.rain, L.high, L.bright);
    u.uKind.value.set(L.shoal, L.tails, L.bars);
    u.uSeed.value.set(L.seed, L.seed * 0.61);
    const b = this.beams.u, f = this.finish.u;
    b.uSun.value.copy(u.uSun.value);
    b.uRay.value.set(L.rays, L.reach, 0, 0);
    f.uRayCol.value.set(L.rayCol); f.uBright.value = L.bright;
  }

  /** Whether all of it is drawn. */
  get done() { return this.dead || this.at < 0; }

  /** It drifts round, slowly: a real sky five miles off goes by at about this. */
  update(dt) { this.uniforms.uCloudK.value.y += dt * 0.000012; }

  shed() {
    for (const p of [this.slice, this.march, this.beams, this.finish]) if (p) { p.mat.dispose(); p.mesh.geometry.dispose(); }
    this.cube?.dispose(); this.raw?.dispose(); this.rays?.dispose();
    this.slice = this.march = this.beams = this.finish = this.cube = this.raw = this.rays = null;
  }

  free() {
    this.shed();
    this.out?.dispose();
    this.out = null;
    this.fray?.dispose();
    this.fray = null;
    this.uFray.value = NONE;
    this.uniforms.uClouds.value = NONE;
    this.uniforms.uCloudK.value.x = 0;
  }

  dispose() { this.free(); this.look = null; this.at = -1; }
}

// ------------------------------------------------------------------ the dome

const SKY_VERT = /* glsl */`
varying vec3 vDir;
void main() {
  vDir = position;
  gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0);
}`;

const SKY_FRAG = /* glsl */`
uniform vec3 top;
uniform vec3 bottom;
uniform vec3 haze;          // what the sea fades to, lying along the horizon
uniform float hazeK;
uniform vec3 uSunDir;
uniform vec3 uSunCol;
uniform vec4 uSunK;         // z how much glow the air has round where it is (the sun itself is never drawn), w how low it is
uniform float uFlash;       // lightning, lighting the cloud from inside
uniform vec3 uFlashDir;
uniform float uHide;        // a fog bank: no sun, no cloud, only the grey
uniform float uNight;
varying vec3 vDir;
#ifdef FRAY
uniform sampler2D uFray;
#endif
${CLOUD_GLSL}

float hash(vec3 p) { p = fract(p * 0.3183099 + 0.1); p *= 17.0; return fract(p.x * p.y * p.z * (p.x + p.y + p.z)); }
#ifdef STARS
// Stars, by the cell: each its own brightness and a little of its own colour.
vec3 stars(vec3 d) {
  vec3 q = d * 118.0, i = floor(q), f = fract(q) - 0.5;
  float h = hash(i);
  if (h < 0.972) return vec3(0.0);
  vec3 off = (vec3(hash(i + 7.1), hash(i + 3.7), hash(i + 9.2)) - 0.5) * 0.6;
  float r = length(f - off);
  float m = (h - 0.972) / 0.028;
  return mix(vec3(0.75, 0.85, 1.1), vec3(1.1, 0.95, 0.8), hash(i + 5.5)) * smoothstep(0.16, 0.02, r) * (0.05 + 0.75 * m * m * m * m);
}
#endif

void main() {
  vec3 d = normalize(vDir);
  float h = clamp(d.y * 0.5 + 0.5, 0.0, 1.0), rise = max(d.y, 0.0);
  float mu = max(dot(d, uSunDir), 0.0), mu2 = mu * mu, mu4 = mu2 * mu2, mu8 = mu4 * mu4, mu24 = mu8 * mu8 * mu8;
  float low = uSunK.w;
  // The air: deep overhead, pale low down where there is so much more of it.
  vec3 c = mix(bottom, top, pow(h, 0.65));
  c = mix(c, top, smoothstep(0.10, 0.95, rise) * 0.55);
  // Round a low sun the whole side of the sky is warm, and the side away from
  // it cooler and darker.
  vec3 side = vec3(d.x, 0.0, d.z) / max(length(d.xz), 1e-3);
  float toward = dot(side, normalize(vec3(uSunDir.x, 0.0, uSunDir.z) + 1e-4)) * 0.5 + 0.5;
  float band = exp(-rise * 5.5);
  c *= mix(1.0, 0.74 + 0.36 * toward, low);
  vec3 glow = uSunCol * (mu4 * mu * (0.05 + 0.30 * low) * (0.35 + 0.65 * band)
                       + low * toward * toward * toward * exp(-rise * 9.0) * 0.30
                       + mu24 * mu24 * mu8 * mu4 * 0.22) * uSunK.z;
#ifdef FRAY
  // The picture is a few texels to a degree. What is finer than that is put on here: its edges
  // pulled about by threads of a tile of noise, and thinned by them, only where it has edges.
  vec4 cl = cloudAt(d, 0.0);
  if (cl.a > 0.004 && uCloudK.x > 0.0) {
    vec2 ft = vec2(atan(d.x, d.z), d.y + 0.35 * d.y * d.y) * vec2(1.9098593, 3.1);
    vec4 fw = textureLod(uFray, ft.yx * vec2(0.37, 0.5) + 0.7, 0.0);
    vec4 f0 = textureLod(uFray, ft + (fw.ga - 0.5) * 0.22, 0.0), f1 = textureLod(uFray, ft.yx * vec2(2.9, 3.0) + (f0.ga - 0.5) * 0.35 + 0.31, 0.0);
    float body = smoothstep(0.30, 0.85, cl.a);
    vec3 push = vec3(f0.g - 0.5, (f0.a - 0.5) * 0.7, f1.g - 0.5) * 0.010 + vec3(f1.a - 0.5, f1.g - 0.5, f0.a - 0.5) * 0.005;
    vec4 c2 = cloudAt(normalize(d + push * smoothstep(0.0, 0.12, d.y)), 0.0);
    float edge = 4.0 * c2.a * (1.0 - c2.a);
    float bite = clamp(1.0 - edge * (0.55 - (f0.b * 0.5 + f1.r * 0.6)) * mix(0.35, 1.5, body), 0.35, 1.35);
    float a2 = min(1.0, c2.a * bite);
    // (The sun's rays are in the picture too, where there is no cloud at all: those stay.)
    cl = vec4(c2.rgb * mix(1.0, a2 / max(c2.a, 1e-3), smoothstep(0.01, 0.06, c2.a)) * mix(1.0, 0.93 + 0.16 * (f1.r * 0.6 + f0.b * 0.4), body), a2);
  }
#else
  vec4 cl = cloudAt(d, 0.0);
#endif
  // Cloud lies in the same haze as everything else along the horizon.
#ifdef STARS
  c += stars(d) * (1.0 - cl.a) * smoothstep(0.02, 0.35, d.y) * (1.0 - uHide);
#endif
  c += glow * (1.0 - 0.75 * cl.a);
  // The silver lining: light come through where the cloud is thin.
  c = c * (1.0 - cl.a) + cl.rgb + uSunCol * cl.a * (1.0 - cl.a) * mu24 * 1.6 * uSunK.z;
  // Lightning, inside the cloud: brightest where it is thickest, on the side it struck.
  if (uFlash > 0.0) c += vec3(0.62, 0.72, 1.0) * uFlash * (0.10 + cl.a * (0.25 + 1.6 * pow(max(dot(d, uFlashDir), 0.0), 18.0))) * 0.42;
  // A fog bank swallows all of it.
  c = mix(c, mix(bottom, top, pow(h, 0.65)), uHide);
  // The haze over the horizon, cloud and all: the sea goes into the same.
  c = mix(c, haze + glow * (1.0 - uHide) * 0.8, hazeK * exp(-rise * (15.0 + rise * 40.0)));
  // Eight bits show steps in a sky this smooth: broken up by less than one.
  c *= 1.0 + (hash(vec3(gl_FragCoord.xy, 3.0)) - 0.5) * 0.014;
  gl_FragColor = vec4(c, 1.0);
  #include <tonemapping_fragment>
  #include <colorspace_fragment>
}`;

/**
 * The kinds of sky a weather may bring, one of them drawn for each battle: what stands low (cover, lid,
 * base, tall), and what lies over it. Real skies are seldom one kind of cloud, so each is a mixture.
 */
export const SKIES = {
  // Fair-weather heaps, small and great, and a little ice over them.
  heaps: { cover: 0.55, lid: 0, base: 0.95, tall: 2.6, high: 0.55, shoal: 0.35 },
  // Mares' tails right across the sky, and hardly anything low.
  tails: { cover: 0.38, lid: 0, base: 1.0, tall: 1.3, high: 0.5, tails: 1 },
  // A mackerel sky.
  mackerel: { cover: 0.36, lid: 0, base: 1.0, tall: 1.2, high: 0.35, shoal: 1.1 },
  // Low rolls and flat-topped patches, broken, blue between.
  rolls: { cover: 0.68, lid: 0.5, base: 1.15, tall: 0.95, high: 0.3, tails: 0.4 },
  // Long smooth bars, one behind another, and a thin veil.
  bars: { cover: 0.42, lid: 0, base: 0.9, tall: 1.2, high: 0.3, bars: 0.85 },
  // Grey over most of it: heaps run together, rolls, or bars over rolls.
  crowded: { cover: 0.74, lid: 0.25, base: 0.85, tall: 1.9, high: 0.4, shoal: 0.4 },
  lumpy: { cover: 0.80, lid: 0.6, base: 1.0, tall: 1.0, high: 0.2, shoal: 0.5 },
  sheets: { cover: 0.60, lid: 0.30, base: 0.8, tall: 1.4, high: 0.2, bars: 1.15 },
  gale: { cover: 0.84, lid: 0.35, base: 0.7, tall: 2.2, high: 0.2, bars: 0.5 },
  wet: { cover: 1.1, lid: 0.75, base: 0.65, tall: 2.0, rain: 0.75, high: 0 },
  storm: { cover: 1.02, lid: 0.45, base: 0.6, tall: 4.2, rain: 1, high: 0 },
  typhoon: { cover: 1.15, lid: 0.7, base: 0.5, tall: 3.4, rain: 1, high: 0 },
  super: { cover: 1.25, lid: 0.7, base: 0.42, tall: 3.6, rain: 1, high: 0 },
  snow: { cover: 1.2, lid: 0.9, base: 0.7, tall: 1.5, rain: 0.35, high: 0 },
};
/** Which of them each weather draws from. */
export const SKIES_OF = {
  sunny: ['heaps', 'tails', 'mackerel', 'rolls', 'bars'],
  cloudy: ['crowded', 'lumpy', 'sheets'],
  rough_seas: ['gale', 'sheets'],
  rain: ['wet'], thunder: ['storm'], typhoon: ['typhoon'], super_typhoon: ['super'], snow: ['snow'],
};

/** The light on the cloud by the hour: sun on it, sky over it, sea under it. */
const LIGHT = {
  day: { sun: [0.86, 0.81, 0.725], sky: [0.27, 0.345, 0.43], low: [0.27, 0.305, 0.335], bright: 2.0, glow: [0.90, 0.88, 0.82], rays: 0.27, reach: 0.95 },
  dawn: { sun: [1.22, 0.74, 0.44], sky: [0.20, 0.235, 0.31], low: [0.13, 0.115, 0.125], bright: 2.0, glow: [1.0, 0.66, 0.40], rays: 0.55, reach: 0.66 },
  dusk: { sun: [1.30, 0.56, 0.25], sky: [0.16, 0.18, 0.26], low: [0.12, 0.10, 0.12], bright: 2.0, glow: [1.0, 0.56, 0.28], rays: 0.55, reach: 0.66 },
  night: { sun: [0.048, 0.060, 0.082], sky: [0.010, 0.015, 0.026], low: [0.005, 0.008, 0.014], bright: 0.25, glow: [0.55, 0.68, 0.90], rays: 0.03, reach: 0.6 },
};

/**
 * Hang the real sky on a plain dome (skyDome in scene.js), keeping its `top`,
 * `bottom`, `haze` and `hazeK` uniforms -- the very same objects, so whatever
 * changes them before or after still does.
 */
export function dressSky(sky, { preset, weather = 'sunny', lightDir, overcast = 0, dark = 1, fog = false, grade, kind = null }) {
  const old = sky.material, night = preset === 'night';
  const L = LIGHT[preset] || LIGHT.night;
  const clouds = new CloudSky(grade);
  const of = (c, k) => new THREE.Color(c[0] * k, c[1] * k, c[2] * k);
  // Under an overcast the light has come through all of it and is grey.
  const grey = (c, k) => { const g = c.r * 0.3 + c.g * 0.59 + c.b * 0.11; return c.lerp(new THREE.Color(g, g * 1.03, g * 1.07), k); };
  const mixes = SKIES_OF[weather] || SKIES_OF.sunny;
  if (!fog) {
    clouds.set({
      ...(SKIES[kind] || SKIES[mixes[Math.min(mixes.length - 1, Math.floor(Math.random() * mixes.length))]]),
      sun: lightDir, sunCol: grey(of(L.sun, (1 - 0.55 * overcast) * dark), overcast * 0.8),
      sky: grey(of(L.sky, (1 - 0.32 * overcast) * dark), overcast * 0.7), low: grey(of(L.low, (1 - 0.62 * overcast) * dark), overcast * 0.7),
      haze: old.uniforms.haze.value.clone(), air: 46 - 22 * overcast, bright: L.bright,
      rays: L.rays * Math.max(0, 1 - overcast * 0.9) * dark, reach: L.reach, rayCol: grey(of(L.glow, 1), overcast * 0.6),
      seed: 0.11 + Math.random() * 0.8,
    });
  }
  const mat = new THREE.ShaderMaterial({
    side: THREE.BackSide, depthWrite: false, defines: { ...(night && overcast < 0.5 ? { STARS: '' } : {}), ...(clouds.grade.w > 2048 ? { FRAY: '' } : {}) },
    uniforms: {
      top: old.uniforms.top, bottom: old.uniforms.bottom, haze: old.uniforms.haze, hazeK: old.uniforms.hazeK,
      ...clouds.uniforms, uFray: clouds.uFray,
      uSunDir: { value: lightDir.clone().normalize() },
      uSunCol: { value: grey(of(L.glow, 1), overcast * 0.6) },
      uSunK: { value: new THREE.Vector4(
        0, 0,
        (night ? 0.16 : preset === 'day' ? 0.75 : 1) * Math.max(0, 1 - overcast * 0.85) * dark,
        1 - Math.min(1, Math.max(0, lightDir.y) / Math.max(1e-3, lightDir.length()) * 1.7)) },
      uFlash: { value: 0 }, uFlashDir: { value: new THREE.Vector3(0, 0.2, 1).normalize() },
      uHide: { value: fog ? 1 : 0 }, uNight: { value: night ? 1 : 0 },
    },
    vertexShader: SKY_VERT, fragmentShader: SKY_FRAG,
  });
  // What the sky's glow round the sun is along the horizon, for the sea to go into.
  const k = mat.uniforms.uSunK.value;
  Object.assign(clouds.uniforms, {
    uSkySun: { value: mat.uniforms.uSunDir.value.clone() },
    uSkyGlow: { value: mat.uniforms.uSunCol.value.clone().multiplyScalar(fog ? 0 : k.z * 0.8) },
    uSkyLow: { value: k.w },
  });
  sky.material = mat;
  // Drawn after everything solid, so none of it is worked out where the sea or a
  // ship will cover it.
  sky.renderOrder = 50;
  old.dispose();
  return { mat, clouds };
}
