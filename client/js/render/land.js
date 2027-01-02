// The land: what the ground is made of, where the sea meets it, and what grows
// on it.
//
//  - landMaterial(): every piece of ground there is -- the islands, a real
//    coast, a gun's earthwork, a crater, the trench a keel cut -- is shaded by
//    the one shader, pixel by pixel, off where it stands: how high, how steep,
//    and what a slow noise says of the place. Sand and its tide line, turf,
//    the floor of a wood, rock, and turned earth, each off a texture with its
//    own relief (build/land/ground.py). So two meshes that meet have the same
//    ground on both sides of the join with nothing done to match them. `aOver`
//    lays a colour over it: burnt country, spoil.
//
//  - ShoreMap: how deep the water is, drawn from above into two maps (all of
//    the battlefield, and close round the eye) for the sea's own shader, which
//    makes the shallows, the breakers and the wash on the beach (shoreAt in
//    ocean.js).
//
//  - Flora: woods, palms, scrub, grass and boulders (build/land/flora.py). The
//    nearest are drawn as the models they are; past that each is a picture of
//    itself that faces the eye, taken from the side nearest to where the eye
//    is; and far off a whole grove is one picture. What a place grows comes
//    from the same noise the ground is shaded by (coverAt), so a wood stands
//    on a wood's floor. It is for looking at only: nothing in the simulation
//    knows a tree is there.
//
// Shell holes, burnt ground, guns, towns and sea walls keep it clear, and
// what a tank drives into or a burst goes off beside comes down (fell).

import * as THREE from '../../../vendor/three.module.js';
import { away } from './seafft.js';
import { drawnGround } from '../../../shared/world.js';
import { surfaceAt, wallAt, SURF } from '../../../shared/works.js';
import { cutLand } from './scars.js';

// ---------------------------------------------------------------------------
// The noise both the shader and the planting read
// ---------------------------------------------------------------------------

const NN = 256;
/** How many metres to a tile the slow noise (r) and the middling one (g) are laid. */
const WIDE = 2300, MID = 520;
let NOISE = null;

/** r, g: slow noises, spread evenly from 0 to 1. b: a rough one, evenly spread. a: white. */
function noiseData() {
  if (NOISE) return NOISE;
  let s = 20260;
  const rnd = () => { s = (Math.imul(s, 1664525) + 1013904223) >>> 0; return s / 4294967296; };
  const fbm = (cells, octs, gain) => {
    const out = new Float32Array(NN * NN);
    for (let o = 0, amp = 1; o < octs && cells <= NN; o++, amp *= gain, cells *= 2) {
      const g = new Float32Array(cells * cells);
      for (let i = 0; i < g.length; i++) g[i] = rnd();
      for (let y = 0; y < NN; y++) {
        const v = (y / NN) * cells, j = Math.floor(v), fy = v - j, wy = fy * fy * (3 - 2 * fy), j2 = (j + 1) % cells;
        for (let x = 0; x < NN; x++) {
          const u = (x / NN) * cells, i = Math.floor(u), fx = u - i, wx = fx * fx * (3 - 2 * fx), i2 = (i + 1) % cells;
          const a = g[j * cells + i] * (1 - wx) + g[j * cells + i2] * wx;
          const b = g[j2 * cells + i] * (1 - wx) + g[j2 * cells + i2] * wx;
          out[y * NN + x] += (a * (1 - wy) + b * wy) * amp;
        }
      }
    }
    // Evened out, so that a level of it is a share of the ground.
    const order = Uint32Array.from(out.keys()).sort((a, b) => out[a] - out[b]);
    const flat = new Uint8Array(NN * NN);
    order.forEach((k, i) => { flat[k] = (i / order.length) * 255.99; });
    return flat;
  };
  const r = fbm(5, 6, 0.5), g = fbm(6, 6, 0.55), b = fbm(8, 6, 0.75);
  const d = new Uint8Array(NN * NN * 4), n = new Uint8Array(NN * NN * 4);
  for (let y = 0; y < NN; y++) {
    for (let x = 0; x < NN; x++) {
      const k = y * NN + x;
      d[k * 4] = r[k]; d[k * 4 + 1] = g[k]; d[k * 4 + 2] = b[k]; d[k * 4 + 3] = rnd() * 255;
      // The lie of b, for lumpy ground.
      const at = (i, j) => b[((j + NN) % NN) * NN + ((i + NN) % NN)];
      n[k * 4] = Math.max(0, Math.min(255, 128 + (at(x + 1, y) - at(x - 1, y)) * 2));
      n[k * 4 + 1] = Math.max(0, Math.min(255, 128 + (at(x, y + 1) - at(x, y - 1)) * 2));
      n[k * 4 + 3] = 255;
    }
  }
  NOISE = { d, n };
  return NOISE;
}

/** One channel of the noise at (x, z), laid `m` metres to a tile: what the card reads there. */
function noiseAt(x, z, m, c) {
  const { d } = noiseData();
  const u = (x / m) * NN - 0.5, v = (z / m) * NN - 0.5;
  const i = Math.floor(u), j = Math.floor(v), f = u - i, g = v - j;
  const at = (a, b) => d[(((j + b) & (NN - 1)) * NN + ((i + a) & (NN - 1))) * 4 + c];
  return ((at(0, 0) * (1 - f) + at(1, 0) * f) * (1 - g) + (at(0, 1) * (1 - f) + at(1, 1) * f) * g) / 255;
}

const step01 = (a, b, v) => { const t = Math.max(0, Math.min(1, (v - a) / (b - a))); return t * t * (3 - 2 * t); };

/** Where the sand gives way to what grows, and the woods' share: the same sums as LAND_GLSL's. */
function coverAt(tropic, x, z, h) {
  const n1 = noiseAt(x, z, WIDE, 0), n2 = noiseAt(x, z, MID, 1);
  const top = (tropic ? 2.3 : 1.9) + (n2 - 0.4) * 1.5;
  const w = n1 * 0.62 + n2 * 0.38;
  return {
    top, n1, n2,
    wood: (tropic ? step01(0.27, 0.40, w) : step01(0.56, 0.66, w)) * step01(top + 0.4, top + 1.8, h),
  };
}

/** Which plants a battlefield has: a warm sea's or a cold one's. */
export function tropicOf(world) {
  // By the chart where the battle has a place on it: Italy grows no jungle.
  if (Number.isFinite(world.lat)) return Math.abs(world.lat) < 30;
  return world.preset !== 'north_atlantic';
}

// ---------------------------------------------------------------------------
// The pictures, fetched once and shared by every scene
// ---------------------------------------------------------------------------

const LAYERS = 5;
/** What each texture comes to on the whole, until it is in. */
const MEAN = [[169, 153, 124], [91, 85, 52], [68, 56, 38], [107, 103, 92], [92, 77, 58]];

function flatArray(cols, srgb) {
  const t = new THREE.DataArrayTexture(new Uint8Array(cols.flatMap((c) => [...c, 255])), 1, 1, cols.length);
  if (srgb) t.colorSpace = THREE.SRGBColorSpace;
  t.needsUpdate = true;
  return t;
}

function noiseTexture(data) {
  const t = new THREE.DataTexture(data, NN, NN);
  t.wrapS = t.wrapT = THREE.RepeatWrapping;
  t.magFilter = THREE.LinearFilter;
  t.minFilter = THREE.LinearMipmapLinearFilter;
  t.generateMipmaps = true;
  t.needsUpdate = true;
  return t;
}

const blank = (r, g, b) => { const t = new THREE.DataTexture(new Uint8Array([r, g, b, 255]), 1, 1); t.needsUpdate = true; return t; };

/** Everything the land's shaders read; `ready` once the pictures are in. */
export const land = { u: null, flora: null, near: null, ready: false, loading: null };

function uniforms() {
  if (land.u) return land.u;
  const { d, n } = noiseData();
  land.u = {
    uGroundC: { value: flatArray(MEAN, true) },
    uGroundN: { value: flatArray(MEAN.map(() => [128, 128, 128]), false) },
    uLandNoise: { value: noiseTexture(d) },
    uLandBump: { value: noiseTexture(n) },
    uFar: { value: blank(60, 70, 40) },
    uFarN: { value: blank(128, 128, 0) },
    uLeaf: { value: blank(60, 70, 40) },
    uLeafA: { value: blank(0, 0, 0) },
  };
  return land.u;
}

async function picture(src, scale) {
  const img = new Image();
  img.src = src;
  await img.decode();
  const c = document.createElement('canvas');
  c.width = Math.round(img.width * scale);
  c.height = Math.round(img.height * scale);
  const g = c.getContext('2d', { willReadFrequently: true });
  g.drawImage(img, 0, 0, c.width, c.height);
  return c;
}

/** Fetch it all. `scale` 1, or 0.5 for a device short of memory: the first to ask decides. */
export function loadLand(scale = 1) {
  if (land.loading) return land.loading;
  if (typeof Image === 'undefined' || typeof document === 'undefined') return Promise.resolve();
  const u = uniforms();
  land.loading = import('./land.data.js').then(async ({ LAND_PICS, FLORA, NEAR }) => {
    const layers = async (key, srgb) => {
      const c = await picture(LAND_PICS[key], scale);
      const px = c.getContext('2d').getImageData(0, 0, c.width, c.height).data;
      const t = new THREE.DataArrayTexture(new Uint8Array(px.buffer), c.width, c.height / LAYERS, LAYERS);
      t.wrapS = t.wrapT = THREE.RepeatWrapping;
      t.magFilter = THREE.LinearFilter;
      t.minFilter = THREE.LinearMipmapLinearFilter;
      t.generateMipmaps = true;
      t.anisotropy = scale < 1 ? 2 : 4;
      if (srgb) t.colorSpace = THREE.SRGBColorSpace;
      t.needsUpdate = true;
      return t;
    };
    const flat = async (key, srgb) => {
      const t = new THREE.Texture(await picture(LAND_PICS[key], scale));
      t.flipY = false;
      t.minFilter = THREE.LinearMipmapLinearFilter;
      t.generateMipmaps = true;
      if (srgb) t.colorSpace = THREE.SRGBColorSpace;
      t.needsUpdate = true;
      return t;
    };
    const [c, n, far, farn, leaf, leafa] = await Promise.all([layers('ground', true), layers('groundn', false),
      flat('far', true), flat('farn', false), flat('leaf', true), flat('leafa', false)]);
    u.uGroundC.value = c; u.uGroundN.value = n;
    u.uFar.value = far; u.uFarN.value = farn;
    u.uLeaf.value = leaf; u.uLeafA.value = leafa;
    land.flora = FLORA;
    land.near = NEAR;
    land.ready = true;
  }).catch((e) => { console.warn('Steel Currents: the land\'s textures would not load', e); });
  return land.loading;
}

// ---------------------------------------------------------------------------
// The ground
// ---------------------------------------------------------------------------

/** What is the same for all the land of one battle. */
export function landLook(world, { snow = false, wet = 0, fine = true } = {}) {
  uniforms();
  return {
    fine,
    u: {
      uTropic: { value: tropicOf(world) ? 1 : 0 },
      uFields: { value: world.land?.length && !(world.islands || []).length && !tropicOf(world) ? 1 : 0 },
      uSnow: { value: snow ? 1 : 0 },
      uRainWet: { value: wet },
      uLandTime: { value: 0 },
    },
  };
}

const LAND_GLSL = /* glsl */`
#ifdef LAND_LITE
#define LITE_K 1.0
#else
#define LITE_K 0.0
#endif
precision highp sampler2DArray;
uniform sampler2DArray uGroundC, uGroundN;
uniform sampler2D uLandNoise, uLandBump;
uniform float uTropic, uFields, uSnow, uRainWet, uLandTime;
varying vec3 vLandP;
varying vec4 vOver;
vec3 gLandN; float gLandRough;

vec3 landGround(vec3 P, vec3 N) {
  vec2 p = P.xz;
  float h = P.y, d = length(P - cameraPosition);
  vec2 dx = dFdx(p), dy = dFdy(p);
  // The sea bed, which the sea is nearly always drawn over: plain sand and stones.
  if (h < -1.6) {
    vec4 bed = textureGrad(uLandNoise, p / 61.0, dx / 61.0, dy / 61.0);
    gLandN = N; gLandRough = 0.96;
    return textureGrad(uGroundC, vec3(p / 3.4, bed.g > 0.72 ? 3.0 : 0.0), dx / 3.4, dy / 3.4).rgb * (0.5 + 0.3 * bed.b);
  }
  vec4 wide = texture(uLandNoise, p / ${WIDE.toFixed(1)}), mid = texture(uLandNoise, p / ${MID.toFixed(1)});
  vec4 fine = texture(uLandNoise, p / 61.0);
  // The broad lumps of the ground, which the mesh is too coarse to have.
  vec2 lump = (texture(uLandBump, p / 610.0).xy + texture(uLandBump, p / 143.0 + 0.3).xy - 1.004) * 0.30;
  vec2 lumpF = d < 1200.0 ? (texture(uLandBump, p / 31.0 + 0.7).xy - 0.502) * 0.36 * (1.0 - smoothstep(300.0, 1200.0, d)) : vec2(0.0);
  float slope = length(N.xz) / max(N.y, 0.2);

  // Sand to the storm line, turf over it, woods where they grow (coverAt), and
  // the bones of the place where it is steep or the soil has gone.
  float top = mix(1.9, 2.3, uTropic) + (mid.g - 0.4) * 1.5;
  float w01 = wide.r * 0.62 + mid.g * 0.38;
  float wood = mix(smoothstep(0.56, 0.66, w01), smoothstep(0.27, 0.40, w01), uTropic) * smoothstep(top + 0.4, top + 1.8, h);
  float ragged = (fine.g - 0.5) * 1.1 + (fine.b - 0.5) * 0.5;
  float sand = 1.0 - smoothstep(top - 0.5, top + 0.9, h + ragged);
  float rock = smoothstep(0.33, 0.52, slope + (mid.b - 0.5) * 0.30 + ragged * 0.10);
  rock = max(rock, smoothstep(0.86, 0.93, mid.b * 0.55 + wide.b * 0.25 + fine.b * 0.20 + clamp(h / 900.0, 0.0, 0.08)));
  // Reef and ledge along the water's edge.
  rock = max(rock, smoothstep(0.70, 0.78, mid.r * 0.7 + fine.b * 0.3) * (1.0 - smoothstep(0.6, 1.8, h + ragged)));
  float bare = smoothstep(0.80, 0.92, fine.g * 0.45 + mid.b * 0.55);
  float w[5];
  w[0] = sand; w[1] = (1.0 - sand) * (1.0 - wood); w[2] = (1.0 - sand) * wood;
  w[4] = max(vOver.a, bare * (1.0 - sand) * 0.8);
  w[3] = rock * (1.0 - vOver.a);
  for (int i = 0; i < 3; i++) w[i] *= (1.0 - rock) * (1.0 - w[4]);
  w[4] *= 1.0 - w[3];
  // The two there is most of, and which of those stands higher just here.
  int a = 0, b = 1;
  if (w[1] > w[0]) { a = 1; b = 0; }
  for (int i = 2; i < 5; i++) { if (w[i] > w[a]) { b = a; a = i; } else if (w[i] > w[b]) b = i; }
  float size[5]; size[0] = 3.4; size[1] = 2.6; size[2] = 2.8; size[3] = 5.5; size[4] = 3.2;
  float wa = w[a] / max(w[a] + w[b], 1e-4);
  // Seen from further off a tile would show as a pattern: there it is its own
  // mean, and beyond that nothing finer is looked up at all.
  float tileK = smoothstep(90.0, 420.0, d) * 0.85;
#ifdef LAND_LITE
  // A light device lays one texture and no bumps, and those only close by.
  wa = wa > 0.5 ? 1.0 : 0.0;
  bool closeBy = d < 350.0;
#else
  bool closeBy = d < 700.0;
#endif
  float fade = closeBy ? smoothstep(250.0, 350.0, d) * LITE_K + smoothstep(420.0, 700.0, d) : 1.0;
  vec4 na = vec4(0.5), nb = vec4(0.5);
#ifndef LAND_LITE
  if (closeBy) {
    if (wa > 0.12) na = textureGrad(uGroundN, vec3(p / size[a], float(a)), dx / size[a], dy / size[a]);
    if (wa < 0.88) nb = textureGrad(uGroundN, vec3(p / size[b], float(b)), dx / size[b], dy / size[b]);
  }
#endif
  // Turf meets sand thin and patchy; from afar that is a soft edge.
  float soft = 0.12 + 0.22 * smoothstep(60.0, 700.0, d);
  float k = smoothstep(-soft, soft, (wa - 0.5) * 1.3 + (na.z - nb.z) * 0.45 * (1.0 - abs(wa - 0.5) * 2.0));
  vec3 ca = textureLod(uGroundC, vec3(0.5, 0.5, float(a)), 12.0).rgb, cb = textureLod(uGroundC, vec3(0.5, 0.5, float(b)), 12.0).rgb;
  if (closeBy) {
    float t = 1.0 - max(tileK, fade);
    if (k > 0.01) ca = mix(ca, textureGrad(uGroundC, vec3(p / size[a], float(a)), dx / size[a], dy / size[a]).rgb, t);
    if (k < 0.99) cb = mix(cb, textureGrad(uGroundC, vec3(p / size[b], float(b)), dx / size[b], dy / size[b]).rgb, t);
  }
  // The palm coast's sand is coral, paler than the North's shingle and flint.
  vec3 sandy = mix(vec3(0.80, 0.80, 0.84), vec3(1.22, 1.20, 1.16), uTropic);
  if (a == 0) ca *= sandy; if (b == 0) cb *= sandy;
  // Turf is greener here and bleached there, as the ground holds the wet.
  vec3 turfy = mix(vec3(0.74, 0.90, 0.62), vec3(1.42, 1.24, 1.02), smoothstep(0.15, 0.9, wide.g * 0.5 + mid.r * 0.5));
  if (a == 1) ca *= turfy; if (b == 1) cb *= turfy;
  vec3 c = mix(cb, ca, k);
  vec2 rel = mix(nb.xy, na.xy, k) * 2.0 - 1.0;
  float grain = mix(nb.z, na.z, k);

  // Broad light and dark, at three sizes: no hillside is one colour.
  c *= 0.70 + 0.22 * wide.b + 0.24 * mid.b + 0.18 * fine.b;

  // Farm country: small fields, each its own crop, with their hedges between.
  float inland = uFields * smoothstep(top + 3.5, top + 8.0, h) * (1.0 - wood) * (1.0 - vOver.a);
  if (inland > 0.0) {
    float turn = floor(wide.g * 3.0) * 0.55 + 0.3;
    vec2 f = mat2(cos(turn), -sin(turn), sin(turn), cos(turn)) * p + (vec2(mid.r, mid.g) - 0.5) * 34.0;
    f.x += floor(f.y / 118.0) * 57.0;
    vec2 cell = floor(f / vec2(171.0, 118.0)), at = (fract(f / vec2(171.0, 118.0)) - 0.5) * vec2(171.0, 118.0);
    vec4 hash = texelFetch(uLandNoise, ivec2(int(cell.x) & 255, int(cell.y) & 255), 0);
    float crop = hash.a;
    vec3 hue = crop < 0.34 ? vec3(0.085, 0.112, 0.040) : crop < 0.56 ? vec3(0.225, 0.180, 0.088)
             : crop < 0.74 ? vec3(0.120, 0.128, 0.052) : crop < 0.88 ? vec3(0.115, 0.082, 0.054) : vec3(0.165, 0.160, 0.072);
    // Drilled or mown in rows.
    float rows = 1.0 + 0.10 * sin(at.y * 2.1) * (1.0 - smoothstep(120.0, 500.0, d));
    float lum = dot(c, vec3(0.33)) / 0.085;
    float edge = min(85.5 - abs(at.x), 59.0 - abs(at.y)) + (fine.b - 0.5) * 3.0;
    vec3 fld = hue * rows * mix(0.7, 1.3, clamp(lum * 0.6, 0.0, 1.0));
    fld = mix(vec3(0.030, 0.036, 0.018), fld, smoothstep(1.6, 3.4, edge));
    c = mix(c, fld, inland * 0.88);
  }
  // From far off a wood is its crowns and not its floor.
  float crowns = wood * smoothstep(250.0, 1100.0, d);
  if (crowns > 0.0) {
    float clump = texture(uLandNoise, p / 97.0).b;
    c = mix(c, mix(vec3(0.036, 0.046, 0.022), vec3(0.052, 0.068, 0.026), uTropic) * (0.45 + 1.0 * clump), crowns * 0.9);
    lumpF += (texture(uLandBump, p / 97.0).xy - 0.502) * 1.5 * crowns;
  }

  // What has been burnt or dug: its colour, on turned earth's own grain.
  if (vOver.a > 0.0) {
    vec3 t = closeBy ? textureGrad(uGroundC, vec3(p / size[4], 4.0), dx / size[4], dy / size[4]).rgb : vec3(0.075);
    float g = clamp(dot(t, vec3(0.33)) / 0.082, 0.35, 1.9);
    c = mix(c, vOver.rgb * mix(1.0, g, 0.8) * 0.72, vOver.a);
  }
  float rough = 0.96;
  // The beach: a line of weed and wrack where the last tide left it, and
  // darkened sand under it as far as the wash runs up.
  float run = 0.42 + 0.30 * sin(uLandTime * 0.62 + mid.g * 21.0 + fine.g * 4.0);
  float wrack = exp(-pow((h - 1.38 - (mid.b - 0.5) * 0.9 - (fine.b - 0.5) * 0.35) / 0.085, 2.0)) * smoothstep(0.35, 0.75, fine.g);
  c = mix(c, vec3(0.040, 0.034, 0.022), wrack * 0.62 * sand);
  float damp = (1.0 - smoothstep(0.5, 1.45, h + (fine.g - 0.5) * 0.7)) * (1.0 - vOver.a * 0.5);
  float wash = 1.0 - smoothstep(run, run + 0.22, h + (fine.b - 0.5) * 0.25);
  c *= mix(vec3(1.0), vec3(0.52, 0.50, 0.50), max(damp * 0.72, wash));
  rough = mix(rough, 0.74, wash);
  c *= 1.0 - 0.30 * uRainWet; rough = mix(rough, 0.55, uRainWet * 0.7);
  if (uSnow > 0.0) {
    float lies = smoothstep(0.35, 0.60, N.y - slope * 0.5 + (fine.b - 0.5) * 0.35 + (grain - 0.5) * 0.25) * smoothstep(0.9, 2.2, h + ragged);
    c = mix(c, vec3(0.62, 0.65, 0.70), lies * 0.90 * (1.0 - vOver.a * 0.6));
    rel *= 1.0 - 0.6 * lies;
  }
  float near = 1.0 - smoothstep(60.0, 420.0, d);
  vec2 s = rel * 1.15 * near + (lump + lumpF) * (1.0 - 0.7 * sand);
  gLandN = normalize(N - vec3(s.x, 0.0, s.y) * max(N.y, 0.3));
  gLandRough = rough;
  return c;
}
`;

/** Ground. `scars` are the holes cut in it for trenches (see scars.js), if it has any. */
export function landMaterial(look, { scars = null, ...more } = {}) {
  const mat = new THREE.MeshStandardMaterial({ roughness: 0.96, metalness: 0, ...more });
  if (scars) cutLand(mat, scars);
  if (!look.fine) mat.defines = { ...mat.defines, LAND_LITE: '' };
  const first = scars ? mat.onBeforeCompile : null;
  mat.onBeforeCompile = (sh) => {
    if (first) first(sh);
    Object.assign(sh.uniforms, uniforms(), look.u);
    sh.vertexShader = sh.vertexShader
      .replace('#include <common>', '#include <common>\nattribute vec4 aOver;\nvarying vec4 vOver;\nvarying vec3 vLandP;')
      .replace('#include <project_vertex>', '#include <project_vertex>\nvLandP = (modelMatrix * vec4(transformed, 1.0)).xyz;\nvOver = aOver;');
    sh.fragmentShader = sh.fragmentShader
      .replace('#include <common>', `#include <common>\n${LAND_GLSL}`)
      .replace('#include <map_fragment>', `vec3 landN0 = inverseTransformDirection(normalize(vNormal), viewMatrix);
diffuseColor.rgb = landGround(vLandP, landN0.y < 0.0 ? -landN0 : landN0);`)
      .replace('#include <roughnessmap_fragment>', 'float roughnessFactor = gLandRough;')
      .replace('#include <normal_fragment_maps>', 'normal = normalize((viewMatrix * vec4(gLandN, 0.0)).xyz);');
  };
  mat.customProgramCacheKey = () => `land${scars ? 'cut' : ''}${look.fine ? '' : 'lite'}`;
  mat.userData.land = true;
  return mat;
}

// ---------------------------------------------------------------------------
// The shore, for the sea
// ---------------------------------------------------------------------------

/** How far down and up the near reading goes, metres: deep enough for all that shows through water. */
export const SHORE_LOW = -14, SHORE_SPAN = 18;

export class ShoreMap {
  constructor(world, { size = 1024 } = {}) {
    const target = (n) => {
      const t = new THREE.WebGLRenderTarget(n, n, { depthBuffer: true, generateMipmaps: false });
      t.texture.minFilter = t.texture.magFilter = THREE.LinearFilter;
      return t;
    };
    this.half = (world.half || 7000) + 600;
    this.far = target(size);
    this.near = target(size);
    /** Half the breadth of the near map: at 1024 a reading every four metres. */
    this.span = 2048;
    this.at = new THREE.Vector4(1e9, 1e9, this.span, 0);
    this.farAt = new THREE.Vector4(0, 0, this.half, 0);
    this.isles = world.islands || [];
    this.scene = new THREE.Scene();
    this.mat = new THREE.ShaderMaterial({
      side: THREE.DoubleSide,
      uniforms: { uAt: { value: new THREE.Vector3() } },
      vertexShader: `uniform vec3 uAt; varying float vH;
        void main() { vH = position.y; gl_Position = vec4((position.xz - uAt.xy) / uAt.z, -position.y / 900.0, 1.0); }`,
      fragmentShader: `varying float vH;
        void main() { gl_FragColor = vec4(clamp((vH - (${SHORE_LOW.toFixed(1)})) / ${SHORE_SPAN.toFixed(1)}, 0.0, 1.0), 0.0, 0.0, 1.0); }`,
    });
    this.camera = new THREE.Camera();
    this.dirty = true;
  }

  /** The ground's own meshes, as they are now. */
  setMeshes(list) {
    this.scene.clear();
    for (const root of list) {
      root?.traverse((o) => {
        if (!o.isMesh) return;
        const m = new THREE.Mesh(o.geometry, this.mat);
        m.frustumCulled = false;
        this.scene.add(m);
      });
    }
    this.dirty = true;
  }

  draw(renderer, target, x, z, half) {
    const was = renderer.getRenderTarget(), auto = renderer.autoClear, sh = renderer.shadowMap.autoUpdate;
    const c = renderer.getClearColor(new THREE.Color()), a = renderer.getClearAlpha();
    renderer.shadowMap.autoUpdate = false;
    renderer.setRenderTarget(target);
    renderer.setClearColor(0x000000, 0);
    renderer.autoClear = true;
    this.mat.uniforms.uAt.value.set(x, z, half);
    renderer.render(this.scene, this.camera);
    renderer.setRenderTarget(was);
    renderer.setClearColor(c, a);
    renderer.autoClear = auto;
    renderer.shadowMap.autoUpdate = sh;
  }

  /** Each frame, before the sea is drawn: the near map follows the eye, or what a glass is on. */
  update(renderer, camera, u) {
    // Gone with the graphics card when it let go of everything: drawn again.
    if (away(renderer)) return;
    const card = renderer.properties?.get(this.far.texture)?.__webglTexture;
    if (card !== this.card) this.dirty = true;
    if (!this.scene.children.length) { u.uShoreFarAt.value.w = 0; return; }
    let x = camera.position.x, z = camera.position.z;
    if (camera.fov < 26 && this.isles.length) {
      const f = camera.getWorldDirection(new THREE.Vector3());
      let best = 0.35;
      for (const i of this.isles) {
        const dx = i.x - x, dz = i.z - z, d = Math.hypot(dx, dz);
        const off = Math.abs(Math.atan2(f.x * dz - f.z * dx, f.x * dx + f.z * dz)) - (i.rmax || i.r) / Math.max(d, 1);
        if (off < best) { best = off; this.on = i; }
      }
      if (best < 0.35) { x = this.on.x; z = this.on.z; }
    }
    if (this.dirty) this.draw(renderer, this.far, 0, 0, this.half);
    if (this.dirty || Math.max(Math.abs(x - this.at.x), Math.abs(z - this.at.y)) > this.span * 0.2) {
      const s = (this.span * 2) / this.near.width;
      this.at.set(Math.round(x / s) * s, Math.round(z / s) * s, this.span, 1);
      this.draw(renderer, this.near, this.at.x, this.at.y, this.span);
    }
    this.dirty = false;
    this.card = renderer.properties?.get(this.far.texture)?.__webglTexture;
    this.farAt.w = 1;
    u.uShoreNear.value = this.near.texture;
    u.uShoreFar.value = this.far.texture;
    u.uShoreAt.value.copy(this.at);
    u.uShoreFarAt.value.copy(this.farAt);
  }

  dispose() {
    this.far.dispose();
    this.near.dispose();
    this.mat.dispose();
  }
}

// ---------------------------------------------------------------------------
// What grows there
// ---------------------------------------------------------------------------

// What a plant is drawn with, by how it is seen:
//   iA  x, y, z, size      iB  turn, which kind, how light, its own luck
//   iC  the ground's fall across it (x, z), when it was felled and which way
const FAR_VERT = /* glsl */`
attribute vec4 iA, iB, iC;
uniform vec4 uKind[16];      // half its picture's breadth, its middle's height
uniform vec4 uRing;          // where these come in and go out, metres
uniform float uZoom;
varying vec2 vFarUv;
varying vec3 vFarR, vFarU, vFarF, vFarTint;
`;
const FAR_POSE = /* glsl */`
vec4 kd = uKind[int(iB.y + 0.5)];
vec3 foot = iA.xyz, mid3 = foot + vec3(0.0, kd.y * iA.w, 0.0);
vec3 look = cameraPosition - mid3;
float gone = length(look.xz) / uZoom * (0.88 + 0.24 * iB.w);
float size = iA.w * step(uRing.x, gone) * (1.0 - smoothstep(uRing.y * 0.90, uRing.y, gone)) * step(iC.z, 0.0);
vec3 F = normalize(look);
vec3 R = normalize(cross(vec3(0.0, 1.0, 0.0), F) + vec3(1e-5, 0.0, 0.0));
vec3 U = cross(F, R);
float el = degrees(asin(clamp(F.y, 0.0, 1.0)));
float row = el < 18.0 ? 0.0 : el < 43.0 ? 1.0 : el < 70.0 ? 2.0 : 3.0;
float col = mod(floor((atan(F.x, F.z) - iB.x) / 1.5707963 + 0.5), 4.0);
float slot = iB.y;
vec2 cell = vec2(mod(slot, 4.0) * 4.0 + col, floor(slot / 4.0 + 0.001) * 4.0 + row);
vFarUv = (cell + 0.5 + vec2(position.x, -position.y) * 0.488) / 16.0;
vFarR = R; vFarU = U; vFarF = F;
vFarTint = vec3(iB.z) * mix(vec3(1.05, 1.0, 0.92), vec3(0.94, 1.0, 1.03), iB.w);
vec3 transformed = mid3 + (R * position.x + U * position.y) * kd.x * size;
`;

const farQuad = () => {
  const g = new THREE.InstancedBufferGeometry();
  g.setAttribute('position', new THREE.Float32BufferAttribute([-1, -1, 0, 1, -1, 0, 1, 1, 0, -1, 1, 0], 3));
  g.setAttribute('normal', new THREE.Float32BufferAttribute([0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1], 3));
  g.setIndex([0, 1, 2, 0, 2, 3]);
  return g;
};

/** The leaves' light: from the way they face, but softened, as light goes through them too. */
const LEAFY = 'n0 = normalize(n0 + vec3(0.0, 0.45, 0.0));\nnormal = normalize((viewMatrix * vec4(n0, 0.0)).xyz);';

function farMaterial(ring, zoom, kinds, snow) {
  const m = new THREE.MeshLambertMaterial({ side: THREE.DoubleSide });
  m.onBeforeCompile = (sh) => {
    const u = uniforms();
    Object.assign(sh.uniforms, { uFar: u.uFar, uFarN: u.uFarN, uRing: ring, uZoom: zoom, uKind: kinds, uSnow: snow });
    sh.vertexShader = sh.vertexShader.replace('#include <common>', `#include <common>\n${FAR_VERT}`)
      .replace('#include <begin_vertex>', FAR_POSE);
    sh.fragmentShader = sh.fragmentShader
      .replace('#include <common>', '#include <common>\nuniform sampler2D uFar, uFarN;\nuniform float uSnow;\nvarying vec2 vFarUv;\nvarying vec3 vFarR, vFarU, vFarF, vFarTint;')
      .replace('#include <map_fragment>', `vec4 far = texture2D(uFarN, vFarUv);
if (far.b < 0.36) discard;
diffuseColor.rgb = texture2D(uFar, vFarUv).rgb * vFarTint;`)
      .replace('#include <normal_fragment_maps>', `vec2 nxy = far.rg * 2.0 - 1.0;
vec3 n0 = vFarR * nxy.x + vFarU * nxy.y + vFarF * sqrt(max(1.0 - dot(nxy, nxy), 0.05));
diffuseColor.rgb = mix(diffuseColor.rgb, vec3(0.60, 0.63, 0.68), uSnow * smoothstep(0.35, 0.8, n0.y) * 0.8);
${LEAFY}`);
  };
  m.customProgramCacheKey = () => 'flora-far';
  return m;
}

// The shadow each throws: its own picture, seen from where the sun is, laid
// down the ground away from it.
function shadeMaterial(ring, zoom, kinds, sun, depth) {
  const m = new THREE.MeshBasicMaterial({ transparent: true, depthWrite: false, color: 0x05070a, side: THREE.DoubleSide,
    polygonOffset: true, polygonOffsetFactor: -3, polygonOffsetUnits: -6 });
  m.onBeforeCompile = (sh) => {
    Object.assign(sh.uniforms, { uFarN: uniforms().uFarN, uRing: ring, uZoom: zoom, uKind: kinds, uSun: { value: sun }, uDeep: { value: depth } });
    sh.vertexShader = sh.vertexShader
      .replace('#include <common>', `#include <common>\n${FAR_VERT}\nuniform vec3 uSun;\nvarying float vShade;`)
      .replace('#include <begin_vertex>', `vec4 kd = uKind[int(iB.y + 0.5)];
vec2 off = iA.xz - cameraPosition.xz;
float gone = length(off) / uZoom;
float size = iA.w * step(iC.z, 0.0);
vShade = 1.0 - smoothstep(uRing.y * 0.72, uRing.y * 0.92, gone);
vec2 to = -normalize(uSun.xz);
float el = degrees(asin(uSun.y));
float row = el < 18.0 ? 0.0 : el < 43.0 ? 1.0 : 2.0;
float col = mod(floor((atan(uSun.x, uSun.z) - iB.x) / 1.5707963 + 0.5), 4.0);
vec2 cell = vec2(mod(iB.y, 4.0) * 4.0 + col, floor(iB.y / 4.0 + 0.001) * 4.0 + row);
vFarUv = (cell + 0.5 + vec2(position.x, -position.y) * 0.488) / 16.0;
// A point \`up\` the picture was so high on the sun's own slant: that is how far off its shadow lies.
float along = (kd.y * length(uSun.xz) + position.y * kd.x) / max(uSun.y, 0.22);
vec2 at = (to * along + vec2(to.y, -to.x) * position.x * kd.x) * size;
vec3 transformed = iA.xyz + vec3(at.x, dot(at, iC.xy) + 0.06 + gone * 0.0012, at.y);`);
    sh.fragmentShader = sh.fragmentShader
      .replace('#include <common>', '#include <common>\nuniform sampler2D uFarN;\nuniform float uDeep;\nvarying vec2 vFarUv;\nvarying float vShade;')
      .replace('#include <map_fragment>', 'diffuseColor.a = smoothstep(0.15, 0.75, texture2D(uFarN, vFarUv).b) * uDeep * vShade;\nif (diffuseColor.a < 0.01) discard;');
  };
  m.customProgramCacheKey = () => 'flora-shade';
  return m;
}

function nearMaterial(ring, zoom, clock, snow) {
  const m = new THREE.MeshLambertMaterial({ side: THREE.DoubleSide });
  m.onBeforeCompile = (sh) => {
    const u = uniforms();
    Object.assign(sh.uniforms, { uLeaf: u.uLeaf, uLeafA: u.uLeafA, uGroundC: u.uGroundC, uGroundN: u.uGroundN, uRing: ring, uZoom: zoom, uClock: clock, uSnow: snow });
    sh.vertexShader = sh.vertexShader
      .replace('#include <common>', `#include <common>
attribute vec4 iA, iB, iC;
attribute vec4 aTint;
attribute vec3 aLeafN;
uniform vec4 uRing;
uniform float uZoom, uClock;
varying vec2 vLeafUv; varying vec4 vLeafC; varying vec3 vLeafN; varying vec4 vStone;`)
      .replace('#include <begin_vertex>', `float gone = length(cameraPosition.xz - iA.xz) / uZoom * (0.88 + 0.24 * iB.w);
float size = iA.w * (1.0 - step(uRing.x, gone));
float cy = cos(iB.x), sy = sin(iB.x);
vec3 q = position * size, n9 = aLeafN;
q = vec3(q.x * cy + q.z * sy, q.y, q.z * cy - q.x * sy);
n9 = vec3(n9.x * cy + n9.z * sy, n9.y, n9.z * cy - n9.x * sy);
// The wind in it: the whole of it swaying, and the leaves on their own.
float sway = q.y * q.y * 0.0011 * step(0.5, aTint.a + q.y);
float ph = iA.x * 0.07 + iA.z * 0.05;
q.xz += vec2(0.9, 0.44) * sway * (0.6 + sin(uClock * 1.1 + ph) + 0.4 * sin(uClock * 2.7 + ph * 3.0));
q += aTint.a * 0.035 * sin(uClock * vec3(3.1, 3.7, 2.9) + position.zxy * 3.0 + ph * 9.0) * min(1.0, q.y);
if (iC.z > 0.0) {
  // Knocked over: it goes as a tree goes, slowly and then all at once.
  float t = clamp((uClock - iC.z) / 2.3, 0.0, 1.0);
  float a = 1.50 * t * t * t;
  vec2 dir = vec2(sin(iC.w), cos(iC.w));
  float s = dot(q.xz, dir), side = dot(q.xz, vec2(-dir.y, dir.x));
  float y2 = q.y * cos(a) - s * sin(a) + 0.35 * t, s2 = s * cos(a) + q.y * sin(a);
  q = vec3(dir.x * s2 - dir.y * side, max(y2, 0.05) + dot(dir, iC.xy) * s2 * t, dir.y * s2 + dir.x * side);
}
vec3 transformed = q + iA.xyz;
vLeafUv = uv; vLeafN = n9;
vStone = vec4(position * iA.w, step(9.5, iB.y) * step(iB.y, 10.5) + step(14.5, iB.y));
vLeafC = vec4(aTint.rgb * 1.25 * iB.z * mix(vec3(1.05, 1.0, 0.92), vec3(0.94, 1.0, 1.03), iB.w), aTint.a);`);
    sh.fragmentShader = sh.fragmentShader
      .replace('#include <common>', `#include <common>
precision highp sampler2DArray;
uniform sampler2D uLeaf, uLeafA;
uniform sampler2DArray uGroundC, uGroundN;
uniform float uSnow;
varying vec2 vLeafUv; varying vec4 vLeafC; varying vec3 vLeafN; varying vec4 vStone;`)
      .replace('#include <map_fragment>', `vec3 leafC = texture2D(uLeaf, vLeafUv).rgb;
float leafA = texture2D(uLeafA, vLeafUv).r;
if (vLeafC.a > 0.5 && leafA < 0.38) discard;
diffuseColor.rgb = vLeafC.a > 0.5 ? leafC * vLeafC.rgb * 1.12 : vLeafC.rgb;
vec3 stoneN = vec3(0.0);
if (vStone.w > 0.5) {
  // A boulder is the ground's own rock, laid on from its three sides.
  vec3 w3 = pow(abs(normalize(cross(dFdx(vStone.xyz), dFdy(vStone.xyz)))), vec3(3.0));
  w3 /= w3.x + w3.y + w3.z;
  vec3 P3 = vStone.xyz / 2.6;
  vec3 st = texture(uGroundC, vec3(P3.zy, 3.0)).rgb * w3.x + texture(uGroundC, vec3(P3.xz, 3.0)).rgb * w3.y + texture(uGroundC, vec3(P3.xy, 3.0)).rgb * w3.z;
  vec2 sx = texture(uGroundN, vec3(P3.zy, 3.0)).xy - 0.502, sy = texture(uGroundN, vec3(P3.xz, 3.0)).xy - 0.502, sz = texture(uGroundN, vec3(P3.xy, 3.0)).xy - 0.502;
  stoneN = vec3(0.0, sx.y, sx.x) * w3.x + vec3(sy.x, 0.0, sy.y) * w3.y + vec3(sz.x, sz.y, 0.0) * w3.z;
  diffuseColor.rgb *= st * 4.6;
} else if (vLeafC.a <= 0.5) {
  // Bark: the rock's grain drawn out up the trunk.
  float t = atan(vLeafN.x, vLeafN.z) * 0.32;
  float g = dot(texture(uGroundC, vec3(t, vStone.y * 0.16, 3.0)).rgb, vec3(0.33)) / 0.13;
  diffuseColor.rgb *= vec3(0.56, 0.50, 0.42) * clamp(g * g, 0.25, 1.7);
}`)
      .replace('#include <normal_fragment_maps>', `vec3 n0 = normalize(normalize(vLeafN) - stoneN * 1.6);
diffuseColor.rgb = mix(diffuseColor.rgb, vec3(0.60, 0.63, 0.68), uSnow * smoothstep(0.35, 0.8, n0.y) * 0.8);
if (vLeafC.a > 0.5) { ${LEAFY} } else normal = normalize((viewMatrix * vec4(n0, 0.0)).xyz);`);
  };
  m.customProgramCacheKey = () => 'flora-near';
  return m;
}

const fromB64 = (s) => { const b = atob(s), a = new Uint8Array(b.length); for (let i = 0; i < b.length; i++) a[i] = b.charCodeAt(i); return a.buffer; };

/** What a place grows. Each: how often, which kind, smallest and largest, and how deep it is set. */
function plan(tropic) {
  return tropic ? {
    strand: [[0.62, 'palm', 0.8, 1.15], [0.30, 'palm2', 0.8, 1.2], [0.08, 'scrubT', 0.7, 1.2]],
    wood: [[0.38, 'jungle', 0.75, 1.15], [0.40, 'jungle2', 0.75, 1.2], [0.16, 'palm', 0.95, 1.25], [0.06, 'palm2', 0.9, 1.2]],
    under: [[0.45, 'fern', 0.8, 1.6], [0.55, 'scrubT', 0.7, 1.3]],
    open: [[0.60, 'scrubT', 0.6, 1.4], [0.28, 'fern', 0.7, 1.3], [0.12, 'palm', 0.8, 1.1]],
    grove: 'groveT',
  } : {
    strand: [[0.85, 'hedge', 0.5, 0.95], [0.15, 'pine', 0.4, 0.65]],
    wood: [[0.52, 'pine', 0.75, 1.25], [0.40, 'oak', 0.7, 1.05], [0.08, 'hedge', 0.8, 1.3]],
    under: [[1, 'hedge', 0.5, 0.95]],
    open: [[0.90, 'hedge', 0.5, 1.15], [0.07, 'pine', 0.55, 0.9], [0.03, 'oak', 0.7, 0.95]],
    grove: 'groveM',
  };
}

const hash = (a, b, c) => {
  let h = Math.imul(a, 374761393) ^ Math.imul(b, 668265263) ^ Math.imul(c, 1274126177);
  h = Math.imul(h ^ (h >>> 13), 1274126177);
  return ((h ^ (h >>> 16)) >>> 0) / 4294967296;
};
const choose = (list, r) => { for (const e of list) { if (r < e[0]) return e; r -= e[0]; } return list[list.length - 1]; };

/** Room for what is drawn as a model: how many of each kind at once. */
const NEAR_ROOM = 220;

export class Flora {
  /**
   * @param q    the graphics preset
   * @param sun  the way to the sun, and `shade` how black its shadows are
   * @param ground  how high the ground is at (x, z), where it is not the world's own (the gun park's)
   */
  constructor(scene, world, q, { sun, shade = 0.5, snow = false, ground = null } = {}) {
    this.ground = ground;
    this.scene = scene;
    this.world = world;
    this.tropic = tropicOf(world);
    this.plan = plan(this.tropic);
    const k = q.particles;
    /** How far the models reach, how far each plant is its own, how far the woods are drawn at all. */
    this.near = k < 0.4 ? 45 : k < 0.8 ? 75 : k < 1.2 ? 110 : 150;
    this.thick = k < 0.4 ? 0.5 : k < 0.8 ? 0.7 : 1;
    const far = k < 0.4 ? 5000 : k < 0.8 ? 7000 : k < 1.2 ? 9000 : 12000;
    const one = k < 0.8 ? 420 : 640, two = k < 0.8 ? 1500 : 2300;
    this.rings = [
      { from: this.near, to: one, cell: 7.2 / Math.sqrt(this.thick), tile: 230 },
      { from: one * 0.9, to: two, cell: 15 / Math.sqrt(this.thick), tile: 760 },
      { from: two * 0.9, to: far, cell: 34 / Math.sqrt(this.thick), tile: 2280 },
    ];
    this.zoom = { value: 1 };
    this.clock = { value: 1 };
    this.snow = { value: snow ? 1 : 0 };
    this.kinds = { value: Array.from({ length: 16 }, () => new THREE.Vector4(1, 0, 0, 0)) };
    this.sun = sun;
    this.shade = shade;
    this.group = new THREE.Group();
    this.group.name = 'flora';
    scene.add(this.group);
    /** `level|i|j` -> what stands on that square of ground. */
    this.tiles = new Map();
    /** Ground kept clear: a gun's, chiefly. */
    this.clear = [];
    /** What people have planted: a town's street trees and garden hedges, by the finest squares. See plant(). */
    this.planted = new Map();
    this.pools = null;
    this.poolAt = null;
    this.rev = world.groundRev || 0;
    /** The craters already dealt with. */
    this.seen = new Set((world.craters || []).map((c) => `${c.id ?? ''}|${c.x}|${c.z}|${c.r}`));
    this.grass = q.particles >= 0.9;
    this.box = this.bounds();
    this.frustum = new THREE.Frustum();
    this.m = new THREE.Matrix4();
  }

  /** The land there is, as rounds a tile can be asked against; null for a real coast, which is anywhere. */
  bounds() {
    if ((this.world.islands || []).length) return this.world.islands.map((i) => ({ x: i.x, z: i.z, r: i.rmax || i.r }));
    return this.world.land?.length ? null : [];
  }

  begin() {
    const F = land.flora;
    this.slot = Object.fromEntries(F.slots.map((k, i) => [k, i]));
    F.slots.forEach((k, i) => { const m = F.kinds[k]; if (m) this.kinds.value[i].set(m.half, m.cy, m.h, 0); });
    for (const r of this.rings) {
      r.u = { value: new THREE.Vector4(r.from, r.to, 0, 0) };
      r.mat = farMaterial(r.u, this.zoom, this.kinds, this.snow);
    }
    this.shadeMat = this.shade > 0.05 ? shadeMaterial(this.rings[0].u, this.zoom, this.kinds, this.sun, this.shade) : null;
    this.nearMat = nearMaterial(this.rings[0].u, this.zoom, this.clock, this.snow);
    this.grassU = { value: new THREE.Vector4(46, 0, 0, 0) };
    this.grassMat = nearMaterial(this.grassU, this.zoom, this.clock, this.snow);
    this.pools = {};
    const P = this.plan;
    const wanted = new Set([...P.strand, ...P.wood, ...P.under, ...P.open].map((e) => e[1]).concat('rock', 'rocks', 'snag'));
    const grass = this.grass ? ['dune', 'meadow'] : [];
    for (const key of [...wanted, ...grass]) {
      const d = land.near[key];
      const g = new THREE.InstancedBufferGeometry();
      const f = new Float32Array(d.n * 3), p = new Int16Array(fromB64(d.p));
      for (let i = 0; i < d.n; i++) for (let a = 0; a < 3; a++) f[i * 3 + a] = p[i * 4 + a] * d.s;
      g.setAttribute('position', new THREE.BufferAttribute(f, 3));
      const n4 = new THREE.BufferAttribute(new Int8Array(fromB64(d.q)), 4, true);
      g.setAttribute('normal', n4);
      g.setAttribute('aLeafN', n4);
      g.setAttribute('uv', new THREE.BufferAttribute(new Uint16Array(fromB64(d.uv)), 2, true));
      g.setAttribute('aTint', new THREE.BufferAttribute(new Uint8Array(fromB64(d.c)), 4, true));
      g.setIndex(new THREE.BufferAttribute(new Uint16Array(fromB64(d.f)), 1));
      const room = grass.includes(key) ? 2600 : this.planted.size ? NEAR_ROOM * 2 : NEAR_ROOM;
      for (const a of ['iA', 'iB', 'iC']) {
        const at = new THREE.InstancedBufferAttribute(new Float32Array(room * 4), 4);
        at.setUsage(THREE.DynamicDrawUsage);
        g.setAttribute(a, at);
      }
      g.instanceCount = 0;
      const mesh = new THREE.Mesh(g, grass.includes(key) ? this.grassMat : this.nearMat);
      mesh.frustumCulled = false;
      mesh.name = `flora ${key}`;
      this.group.add(mesh);
      this.pools[key] = { mesh, g, room, n: 0, slot: this.slot[key] };
    }
  }

  /** Whether anything may grow here: not in a town or on a sea wall, a gun's ground or a shell hole. */
  open(x, z, pad = 0) {
    const w = this.world;
    if (w.works) {
      if (w.works.cities?.length && surfaceAt(w, x, z) !== SURF.none) return false;
      if (w.works.walls?.length && wallAt(w, x, z, 9 + pad)) return false;
    }
    for (const c of this.clear) if (Math.hypot(x - c.x, z - c.z) < c.r + pad) return false;
    for (const c of this.near_ || []) if (Math.hypot(x - c.x, z - c.z) < c.r * (c.nuke ? 1.45 : 1.05) + pad) return false;
    return true;
  }

  /** The craters that touch a square of ground, kept for open() while it is planted. */
  craters(x, z, half) {
    this.near_ = (this.world.craters || []).filter((c) => Math.abs(c.x - x) < half + c.r * 3 && Math.abs(c.z - z) < half + c.r * 3);
  }

  /**
   * Trees somebody planted: `list` of { x, y, z, t, luck }, t 'tree', 'bigtree' or
   * 'hedge'. They stand where they are put, are drawn with the woods, and `gone`
   * and `felled` (a heading) are kept on each, for a square planted afresh.
   */
  plant(list) {
    const T = this.rings[0].tile;
    for (const e of list) {
      const l = e.luck;
      e.key = e.t === 'hedge' ? (this.tropic ? 'scrubT' : 'hedge')
        : this.tropic ? (l < 0.5 ? 'palm' : l < 0.75 ? 'palm2' : 'jungle2') : 'oak';
      e.size = e.t === 'hedge' ? 0.36 + 0.06 * l : (e.t === 'bigtree' ? 0.76 : 0.50) + 0.16 * hash(Math.round(e.x), Math.round(e.z), 7);
      const k = `${Math.floor(e.x / T)}|${Math.floor(e.z / T)}`;
      if (!this.planted.has(k)) this.planted.set(k, []);
      this.planted.get(k).push(e);
    }
  }

  /** Every planted tree within `r` of a point. */
  *plantedNear(x, z, r) {
    const T = this.rings[0].tile;
    for (let i = Math.floor((x - r) / T); i <= Math.floor((x + r) / T); i++) {
      for (let j = Math.floor((z - r) / T); j <= Math.floor((z + r) / T); j++) {
        for (const e of this.planted.get(`${i}|${j}`) || []) if ((e.x - x) ** 2 + (e.z - z) ** 2 < r * r) yield e;
      }
    }
  }

  /** Plant one square of ground. */
  sow(level, i, j) {
    const ring = this.rings[level], T = ring.tile, S = ring.cell, W = this.world, P = this.plan;
    const x0 = i * T, z0 = j * T, n = Math.round(T / S), s = T / n;
    this.craters(x0 + T / 2, z0 + T / 2, T / 2);
    const burnt = this.near_.filter((c) => c.nuke);
    const A = [], B = [], C = [];
    let lo = 1e9, hi = -1e9;
    const g = this.ground || ((x, z) => drawnGround(W, x, z));
    const put = (key, x, y, z, size, luck, light, gx = 0, gz = 0) => {
      A.push(x, y, z, size);
      B.push(hash(Math.round(x * 8), Math.round(z * 8), 3) * 6.2832, this.slot[key], light, luck);
      const flat = this.gales && key !== 'rock' && key !== 'rocks' ? this.laid(x, z, luck) : null;
      C.push(gx, gz, flat === null ? 0 : Math.max(0.01, this.clock.value - 60), flat === null ? 0 : flat + (luck - 0.5) * 0.7);
      lo = Math.min(lo, y); hi = Math.max(hi, y);
    };
    const isles = this.box;
    for (let b = 0; b < n; b++) {
      for (let a = 0; a < n; a++) {
        const ci = i * n + a, cj = j * n + b;
        const x = x0 + (a + 0.06 + 0.88 * hash(ci, cj, 11 + level)) * s;
        const z = z0 + (b + 0.06 + 0.88 * hash(ci, cj, 23 + level)) * s;
        if (isles && !isles.some((k) => (x - k.x) ** 2 + (z - k.z) ** 2 < (k.r + 30) ** 2)) continue;
        // Asked of the noise before the ground, which is the dear one.
        const r = hash(ci, cj, 41 + level), luck = hash(ci, cj, 57 + level);
        const cv = coverAt(this.tropic, x, z, 99);
        const wet = noiseAt(x, z, MID, 0) * 0.7 + noiseAt(x, z, 61, 2) * 0.3 > 0.68;
        const y = g(x, z);
        if (y < -1.2) continue;
        const light = 0.80 + 0.42 * hash(ci, cj, 71 + level);
        if (y < cv.top - 0.4) {
          // Boulders on a rocky shore.
          if (wet && y < 1.9 && level < 2 && r < (level ? 0.5 : 0.30) && this.open(x, z)) {
            const big = level > 0 || luck > 0.55;
            put(big ? 'rocks' : 'rock', x, y - 0.25, z, 0.55 + 0.9 * hash(ci, cj, 83), luck, light);
          }
          continue;
        }
        if (!this.open(x, z, level ? 6 : 0)) continue;
        const e = level ? 8 : 4;
        const gx = (g(x + e, z) - y) / e, gz = (g(x, z + e) - y) / e;
        const steep = Math.hypot(gx, gz);
        if (steep > 0.62) continue;
        let bd = 9;
        for (const c of burnt) bd = Math.min(bd, Math.hypot(x - c.x, z - c.z) / c.r);
        if (bd < 2.6) {
          if (level < 2 && r < 0.25) put('snag', x, y - 0.1, z, 0.6 + 0.6 * luck, luck, 0.4 + 0.2 * light, gx, gz);
          continue;
        }
        const wood = cv.wood * (y > cv.top + 0.4 ? step01(cv.top + 0.4, cv.top + 1.8, y) : 0);
        const fringe = 1 - step01(cv.top + 0.8, cv.top + (this.tropic ? 3.4 : 2.2), y);
        const sink = steep * 0.3 + 0.05;
        const plant = (list, grow = 1) => {
          const p = choose(list, hash(ci, cj, 91 + level));
          put(p[1], x, y - sink, z, (p[2] + (p[3] - p[2]) * luck) * grow, hash(ci, cj, 97), light, gx, gz);
        };
        if (level === 2 || (level === 1 && wood > 0.8)) {
          // Whole groves, where the wood is thick.
          if (wood > 0.45 && r < (level === 2 ? 0.92 : 0.36)) {
            put(P.grove, x, y - 1.2 - steep * 9, z, (level === 2 ? 1.15 : 0.85) + 0.3 * luck, hash(ci, cj, 97), light);
          } else if (level === 1 && r > 0.72) plant(P.wood);
          else if (level === 2 && fringe > 0.4 && r < 0.5) plant(P.strand, 1.5);
          continue;
        }
        if (r < fringe * (this.tropic ? 0.34 * (0.35 + cv.n2) : 0.10)) plant(P.strand);
        else if (r < wood * (level ? 0.85 : 0.62)) plant(P.wood);
        else if (!level && r < wood * 0.92) plant(P.under);
        else if (r > 1 - (this.tropic ? 0.10 : 0.055) * (1 - fringe) * (0.4 + 1.2 * cv.n2)) plant(P.open);
        else if (r > 0.86 && noiseAt(x, z, MID, 2) > 0.86) put(luck > 0.5 ? 'rocks' : 'rock', x, y - 0.3, z, 0.5 + 0.8 * luck, luck, light);
      }
    }
    if (level < 2 && this.planted.size) {
      const T0 = this.rings[0].tile;
      for (let a = Math.floor(x0 / T0); a <= Math.floor((x0 + T) / T0); a++) {
        for (let b = Math.floor(z0 / T0); b <= Math.floor((z0 + T) / T0); b++) {
          for (const e of this.planted.get(`${a}|${b}`) || []) {
            if (e.gone || e.x < x0 || e.x >= x0 + T || e.z < z0 || e.z >= z0 + T || (level && e.t === 'hedge')) continue;
            put(e.key, e.x, e.y - 0.06, e.z, e.size, e.luck, 0.78 + 0.3 * e.luck);
            if (e.felled !== undefined) { C[C.length - 2] = 0.01; C[C.length - 1] = e.felled; }
          }
        }
      }
    }
    const t = { level, i, j, n: A.length / 4, used: this.frame, mesh: null, shadow: null, A: null, B: null, C: null };
    if (t.n) {
      const geo = farQuad();
      t.A = new Float32Array(A); t.B = new Float32Array(B); t.C = new Float32Array(C);
      geo.setAttribute('iA', new THREE.InstancedBufferAttribute(t.A, 4));
      geo.setAttribute('iB', new THREE.InstancedBufferAttribute(t.B, 4));
      geo.setAttribute('iC', new THREE.InstancedBufferAttribute(t.C, 4));
      geo.instanceCount = t.n;
      const mid = new THREE.Vector3(x0 + T / 2, (lo + hi) / 2 + 8, z0 + T / 2);
      geo.boundingSphere = new THREE.Sphere(mid, Math.hypot(T * 0.71, (hi - lo) / 2 + 12) + 25);
      t.mesh = new THREE.Mesh(geo, ring.mat);
      t.mesh.renderOrder = -1;
      this.group.add(t.mesh);
      if (!level && this.shadeMat) {
        t.shadow = new THREE.Mesh(geo, this.shadeMat);
        t.shadow.renderOrder = 0;
        this.group.add(t.shadow);
      }
    }
    return t;
  }

  drop(t) {
    if (!t.mesh) return;
    this.group.remove(t.mesh);
    if (t.shadow) this.group.remove(t.shadow);
    t.mesh.geometry.dispose();
  }

  /** Keep the ground round a point clear: a gun and its field of fire. */
  keepClear(x, z, r) {
    if (this.clear.some((c) => Math.hypot(c.x - x, c.z - z) < 1 && c.r >= r)) return;
    this.clear.push({ x, z, r });
    this.uproot(x, z, r);
  }

  /** The squares of ground a round touches. */
  touched(x, z, r) {
    return [...this.tiles.values()].filter((t) => {
      const T = this.rings[t.level].tile;
      return Math.hypot(Math.max(t.i * T - x, 0, x - (t.i + 1) * T), Math.max(t.j * T - z, 0, z - (t.j + 1) * T)) < r;
    });
  }

  /** Take away what stands within `r` of a point: a cleared field of fire, a shell hole. */
  uproot(x, z, r) {
    for (const e of this.plantedNear(x, z, r)) e.gone = true;
    for (const t of this.touched(x, z, r)) {
      let hit = false;
      for (let k = 0; k < t.n; k++) {
        if (!t.A[k * 4 + 3] || (t.A[k * 4] - x) ** 2 + (t.A[k * 4 + 2] - z) ** 2 > r * r) continue;
        t.A[k * 4 + 3] = 0;
        hit = true;
      }
      if (hit) { t.mesh.geometry.attributes.iA.needsUpdate = true; this.poolAt = null; }
    }
  }

  /** Have a round of ground planted afresh (an atomic burst's), a square at a time as the frames allow. */
  replant(x, z, r) { 
    for (const e of this.plantedNear(x, z, r)) e.gone = true;
    for (const t of this.touched(x, z, r)) t.stale = true;
  }

  /**
   * An atomic burst's front, gone through every wood within `r` of it: what is
   * planted there from now on lies flat, away from it, fewer the further out.
   */
  gale(x, z, r) {
    (this.gales || (this.gales = [])).push({ x, z, r });
    for (const t of this.touched(x, z, r)) t.stale = true;
  }

  /** Whether one at (x, z) was laid flat by such a front, and which way: a heading, or null. */
  laid(x, z, luck) {
    for (const g of this.gales || []) {
      const dx = x - g.x, dz = z - g.z, d = Math.hypot(dx, dz) / g.r;
      if (d < 1 && luck > d * d * d) return Math.atan2(dx, dz);
    }
    return null;
  }

  /** Knock down what stands within `r` of a point: away from it, or `dir` (a heading) if given. */
  fell(x, z, r, dir = null) {
    for (const e of this.plantedNear(x, z, r)) e.felled ??= dir ?? Math.atan2(e.x - x, e.z - z);
    if (!this.pools) return;
    const T = this.rings[0].tile;
    for (let i = Math.floor((x - r) / T); i <= Math.floor((x + r) / T); i++) {
      for (let j = Math.floor((z - r) / T); j <= Math.floor((z + r) / T); j++) {
        const t = this.tiles.get(`0|${i}|${j}`);
        if (!t || !t.n) continue;
        let hit = false;
        for (let k = 0; k < t.n; k++) {
          const dx = t.A[k * 4] - x, dz = t.A[k * 4 + 2] - z;
          if (dx * dx + dz * dz > r * r || t.C[k * 4 + 2] > 0 || !t.A[k * 4 + 3]) continue;
          const key = land.flora.slots[t.B[k * 4 + 1]];
          if (key === 'rock' || key === 'rocks') continue;
          t.C[k * 4 + 2] = this.clock.value;
          t.C[k * 4 + 3] = (dir ?? Math.atan2(dx, dz)) + (t.B[k * 4 + 3] - 0.5) * 0.7;
          hit = true;
        }
        if (hit) { t.mesh.geometry.attributes.iC.needsUpdate = true; this.poolAt = null; }
      }
    }
  }

  /** New holes in the ground since last time: the trees in them go, those round them come down. */
  watchGround() {
    const rev = this.world.groundRev || 0;
    if (rev === this.rev) return;
    this.rev = rev;
    for (const c of this.world.craters || []) {
      const k = `${c.id ?? ''}|${c.x}|${c.z}|${c.r}`;
      if (this.seen.has(k)) continue;
      this.seen.add(k);
      if (c.nuke) this.replant(c.x, c.z, c.r * 2.8);
      else { this.uproot(c.x, c.z, c.r * 1.05); this.fell(c.x, c.z, c.r * 2.2 + 3); }
    }
  }

  /**
   * Each frame. `budget` is how many milliseconds may go on planting: a square
   * is planted the first time it comes near enough to be seen.
   */
  update(camera, time, budget = 2.5) {
    if (!land.ready || (this.box && !this.box.length)) return false;
    if (!this.pools) this.begin();
    this.frame = (this.frame || 0) + 1;
    this.clock.value = Math.max(0.01, time);
    // A glass brings the far shore near, and its trees with it.
    const zoom = this.zoom.value = Math.max(1, Math.min(7, Math.tan(29 * Math.PI / 180) / Math.tan((camera.fov || 58) * Math.PI / 360)));
    this.watchGround();
    camera.updateMatrixWorld();
    this.frustum.setFromProjectionMatrix(this.m.multiplyMatrices(camera.projectionMatrix, camera.matrixWorldInverse));
    const ex = camera.position.x, ez = camera.position.z;
    const want = [];
    const ball = new THREE.Sphere();
    for (let level = 0; level < 3; level++) {
      const ring = this.rings[level], T = ring.tile, R = Math.min(ring.to * zoom * 1.14, 16000), r0 = ring.from * zoom * 0.88;
      const near = Math.ceil(R / T);
      const ci = Math.floor(ex / T), cj = Math.floor(ez / T);
      for (let i = ci - near; i <= ci + near; i++) {
        for (let j = cj - near; j <= cj + near; j++) {
          const mx = (i + 0.5) * T, mz = (j + 0.5) * T;
          const dx = Math.max(Math.abs(mx - ex) - T / 2, 0), dz = Math.max(Math.abs(mz - ez) - T / 2, 0);
          const d = Math.hypot(dx, dz);
          if (d > R) continue;
          if (level && Math.hypot(Math.abs(mx - ex) + T / 2, Math.abs(mz - ez) + T / 2) < r0) continue;
          if (this.box && !this.box.some((k) => Math.hypot(Math.max(Math.abs(mx - k.x) - T / 2, 0), Math.max(Math.abs(mz - k.z) - T / 2, 0)) < k.r)) continue;
          ball.center.set(mx, 40, mz); ball.radius = T * 0.75 + 90;
          const seen = this.frustum.intersectsSphere(ball);
          // Behind the eye only what is close by is kept planted.
          if (!seen && d > 260) continue;
          want.push({ k: `${level}|${i}|${j}`, level, i, j, d: d / zoom + (seen ? 0 : 400) });
        }
      }
    }
    want.sort((a, b) => a.d - b.d);
    const until = performance.now() + budget;
    let short = false;
    for (const t of this.tiles.values()) if (t.mesh) { t.mesh.visible = false; if (t.shadow) t.shadow.visible = false; }
    for (const w of want) {
      let t = this.tiles.get(w.k);
      if (!t || t.stale) {
        if (performance.now() > until) { short = true; if (!t) continue; } else {
          const old = t;
          t = this.sow(w.level, w.i, w.j);
          if (old) {
            // What had already been felled there lies where it fell.
            for (let k = 0; k < old.n; k++) {
              if (!(old.C[k * 4 + 2] > 0)) continue;
              for (let m = 0; m < t.n; m++) if (t.A[m * 4] === old.A[k * 4] && t.A[m * 4 + 2] === old.A[k * 4 + 2]) t.C.set(old.C.subarray(k * 4 + 2, k * 4 + 4), m * 4 + 2);
            }
            this.drop(old);
          }
        }
        this.tiles.set(w.k, t);
        if (!w.level) this.poolAt = null;
      }
      t.used = this.frame;
      if (t.mesh) { t.mesh.visible = true; if (t.shadow) t.shadow.visible = true; }
    }
    // Ground not looked at for a good while is let go of.
    if (this.tiles.size > 420) {
      for (const [k, t] of [...this.tiles].sort((a, b) => a[1].used - b[1].used).slice(0, 100)) {
        if (this.frame - t.used < 300) break;
        this.drop(t);
        this.tiles.delete(k);
      }
    }
    this.fillPools(camera);
    return short;
  }

  /** The nearest plants, drawn as the models they are. */
  fillPools(camera) {
    const x = camera.position.x, z = camera.position.z, reach = this.near * this.zoom.value;
    if (this.poolAt && Math.hypot(x - this.poolAt.x, z - this.poolAt.z) < 6 && this.poolAt.reach === reach) return;
    this.poolAt = { x, z, reach };
    const by = Object.values(this.pools);
    const of = [];
    for (const p of by) { p.n = 0; p.list = []; of[p.slot] = p; }
    const R = reach * 1.14 + 8, T = this.rings[0].tile;
    for (let i = Math.floor((x - R) / T); i <= Math.floor((x + R) / T); i++) {
      for (let j = Math.floor((z - R) / T); j <= Math.floor((z + R) / T); j++) {
        const t = this.tiles.get(`0|${i}|${j}`);
        if (!t) continue;
        for (let k = 0; k < t.n; k++) {
          const d = Math.hypot(t.A[k * 4] - x, t.A[k * 4 + 2] - z);
          if (d < R && t.A[k * 4 + 3]) of[t.B[k * 4 + 1]]?.list.push([d, t, k]);
        }
      }
    }
    for (const p of by) {
      const a = p.g.attributes;
      if (p.list.length > p.room) p.list.sort((u, v) => u[0] - v[0]).length = p.room;
      for (const [, t, k] of p.list) {
        for (let c = 0; c < 4; c++) {
          a.iA.array[p.n * 4 + c] = t.A[k * 4 + c];
          a.iB.array[p.n * 4 + c] = t.B[k * 4 + c];
          a.iC.array[p.n * 4 + c] = t.C[k * 4 + c];
        }
        p.n++;
      }
      p.list = null;
    }
    if (this.grass) this.fillGrass(x, z);
    for (const p of by) {
      p.g.instanceCount = p.n;
      p.mesh.visible = p.n > 0;
      if (p.n) for (const k of ['iA', 'iB', 'iC']) { p.g.attributes[k].clearUpdateRanges(); p.g.attributes[k].addUpdateRange(0, p.n * 4); p.g.attributes[k].needsUpdate = true; }
    }
  }

  /** Grass underfoot, only ever round the eye. */
  fillGrass(x, z) {
    const high = this.ground || ((a, b) => drawnGround(this.world, a, b));
    const eye = this.scene && high(x, z);
    if (!(eye > -3)) return;
    const S = 1.55, R = 50, cache = new Map();
    // The ground is flat between the mesh's points: read every six metres and eased between.
    const g = (px, pz) => {
      const G = 6, i = Math.floor(px / G), j = Math.floor(pz / G), u = px / G - i, v = pz / G - j;
      const at = (a, b) => { const k = `${a},${b}`; let h = cache.get(k); if (h === undefined) cache.set(k, h = high(a * G, b * G)); return h; };
      return (at(i, j) * (1 - u) + at(i + 1, j) * u) * (1 - v) + (at(i, j + 1) * (1 - u) + at(i + 1, j + 1) * u) * v;
    };
    this.craters(x, z, R);
    for (let i = Math.floor((x - R) / S); i <= (x + R) / S; i++) {
      for (let j = Math.floor((z - R) / S); j <= (z + R) / S; j++) {
        const r = hash(i, j, 131), px = (i + hash(i, j, 137)) * S, pz = (j + hash(i, j, 139)) * S;
        if (Math.hypot(px - x, pz - z) > R) continue;
        const y = g(px, pz);
        if (y < 1.4) continue;
        const cv = coverAt(this.tropic, px, pz, y);
        const p = this.pools[y < cv.top + 0.9 && cv.wood < 0.3 ? 'dune' : 'meadow'];
        if (p.n >= p.room || r > (y < cv.top ? 0.05 + 0.5 * step01(cv.top - 0.9, cv.top, y) : 0.85) * (1 - cv.wood * 0.85)) continue;
        if (!this.open(px, pz)) continue;
        const o = p.n++ * 4, a = p.g.attributes, l = hash(i, j, 149);
        a.iA.array.set([px, y - 0.03, pz, 0.6 + 0.8 * l], o);
        a.iB.array.set([r * 40, p.slot, (y < cv.top + 0.9 ? 0.75 : 0.46) + 0.3 * hash(i, j, 151), l], o);
        a.iC.array.set([0, 0, 0, 0], o);
      }
    }
  }

  /** Plant everything in view now, however long it takes: for a photograph. */
  fill(camera, time = 1) { for (let i = 0; i < 400 && this.update(camera, time, 200); i++); }

  dispose() {
    for (const t of this.tiles.values()) this.drop(t);
    this.tiles.clear();
    if (this.pools) for (const p of Object.values(this.pools)) p.g.dispose();
    for (const r of this.rings) r.mat?.dispose();
    this.shadeMat?.dispose();
    this.nearMat?.dispose();
    this.grassMat?.dispose();
    this.scene.remove(this.group);
  }
}
