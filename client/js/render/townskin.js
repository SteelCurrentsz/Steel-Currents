// What the towns are made of, as they are drawn.
//
// Every wall, roof and street of a town is one material. What a face is built of -- brick with
// sash windows, stucco with its shutters, slates, setts, broken masonry -- is a layer of three
// picture arrays, each surface modelled whole in Blender (see build/town) and photographed
// square on: its colour, its slope and depth, and what of it is paint, glass and rough. A corner
// of the geometry carries which (`aTag`: layer, how it is laid, damage, luck), so a whole
// neighbourhood goes to the card as one or two draws however many kinds of building are in it.
//
// The rest is worked out where it is seen: which bay has the door, whose blinds are down, whose
// lamps are lit; the plaster fallen off to the brick, the rain's streaks and the street's dirt;
// soot over a window that has had a fire behind it; and in a building burned out, the openings
// themselves, seen through to the sky, with the thickness of the wall in them.

import * as THREE from '../../../vendor/three.module.js';
import { LAYERS, OPENING } from './townLayers.js';
import { Thrown } from './gore.js';

/** The blood on the town's walls. */
export const townThrown = new Thrown();

export const LAYER = Object.fromEntries(LAYERS.map((k, i) => [k, i]));
/** How a face is laid: see TOWN_FRAG. */
export const LAID = { flat: 0, bays: 1, given: 2, shop: 3, cut: 4, paint: 5 };
export const FLAG = { roof: 8, lived: 16, gutted: 32, burnt: 64 };
/** A bay as it was modelled, metres. */
export const TILE = 3.2;

const S = {
  uTownA: { value: null }, uTownB: { value: null },
  uOpen: { value: LAYERS.map((k) => new THREE.Vector4(...(OPENING[k] || [0, 0, 0, 0]))) },
  uGlass: { value: null }, uGlassAt: { value: new THREE.Vector4(0, 0, 0, 0) },
  uTownNight: { value: 0 }, uTownWet: { value: 0 }, uTownSnow: { value: 0 },
};
const town = { ready: false, loading: null };
export const townReady = () => town.ready;

/** Plain stand-ins, until the pictures are in (and where there are none to be had). */
function standIn() {
  if (S.uTownA.value) return;
  const one = (px) => {
    const t = new THREE.DataArrayTexture(new Uint8Array(px), 1, 1, 1);
    t.needsUpdate = true;
    return t;
  };
  S.uTownA.value = one([170, 166, 158, 190]);
  S.uTownB.value = one([128, 128, 56, 230]);
  S.uGlass.value = new THREE.DataTexture(new Uint8Array([0]), 1, 1, THREE.RedFormat);
  S.uGlass.value.needsUpdate = true;
}

/**
 * Where the windows are out: a picture of the towns from overhead, `tex`, how much
 * of the glass is gone at each place, `size` metres a side from (x, z). See shatter.js.
 */
export function townGlass(tex, x = 0, z = 0, size = 0) {
  standIn();
  if (tex) S.uGlass.value = tex;
  S.uGlassAt.value.set(x, z, size > 0 ? 1 / size : 0, tex ? 1 : 0);
}

const decode = async (url, size) => {
  const img = new Image();
  img.src = url;
  await img.decode();
  const cv = document.createElement('canvas');
  cv.width = cv.height = size;
  const g = cv.getContext('2d', { willReadFrequently: true });
  g.drawImage(img, 0, 0, size, size);
  img.src = '';
  return g.getImageData(0, 0, size, size).data;
};

/** Fetch the pictures, once. A layer at a time, so no frame waits on them all. */
export function loadTown(size = 512) {
  if (town.loading) return town.loading;
  if (typeof Image === 'undefined' || typeof document === 'undefined') return Promise.resolve();
  standIn();
  town.loading = import('./town.data.js').then(async ({ TOWN_PICS }) => {
    const n = LAYERS.length, each = size * size * 4;
    const A = new Uint8Array(each * n), B = new Uint8Array(each * n);
    for (let l = 0; l < n; l++) {
      const [a, b, c] = await Promise.all(TOWN_PICS[LAYERS[l]].map((u) => decode(u, size)));
      // Canvases run top down and the bays bottom up.
      for (let y = 0; y < size; y++) {
        let to = each * l + (size - 1 - y) * size * 4, i = y * size * 4;
        for (let x = 0; x < size; x++, i += 4, to += 4) {
          A[to] = a[i]; A[to + 1] = a[i + 1]; A[to + 2] = a[i + 2]; A[to + 3] = c[i];
          B[to] = b[i]; B[to + 1] = b[i + 1]; B[to + 2] = b[i + 2];
          // Glass is nought, and everything else its roughness over a floor.
          B[to + 3] = c[i + 1] > 127 ? 0 : 90 + c[i + 2] * 0.64;
        }
      }
    }
    const array = (px, srgb) => {
      const t = new THREE.DataArrayTexture(px, size, size, n);
      t.wrapS = t.wrapT = THREE.RepeatWrapping;
      t.magFilter = THREE.LinearFilter;
      t.minFilter = THREE.LinearMipmapLinearFilter;
      t.generateMipmaps = true;
      t.anisotropy = size > 256 ? 6 : 3;
      if (srgb) t.colorSpace = THREE.SRGBColorSpace;
      // The card has them now; the page need not keep them as well.
      t.onUpdate = () => { t.onUpdate = null; };
      t.needsUpdate = true;
      return t;
    };
    const old = [S.uTownA.value, S.uTownB.value];
    S.uTownA.value = array(A, true);
    S.uTownB.value = array(B, false);
    old.forEach((t) => t?.dispose());
    town.ready = true;
  }).catch((e) => { town.loading = null; console.warn('Steel Currents: the town\'s surfaces would not load', e); });
  return town.loading;
}

/** The hour and the weather the towns stand in. */
export function townLook({ night = false, wet = 0, snow = 0 } = {}) {
  S.uTownNight.value = night ? 1 : 0;
  S.uTownWet.value = wet;
  S.uTownSnow.value = snow;
}

const VARY = /* glsl */`
flat varying vec4 vTag;
varying vec2 vLaid;
varying vec2 vMet;
varying vec3 vTint;
varying vec3 vAlong;
varying vec3 vUpward;
varying float vSky;
varying float vBroke;
`;

const TOWN_VERT = /* glsl */`
${VARY}
#ifdef USE_INSTANCING
attribute vec4 iTag;
attribute vec2 iuv;
attribute float aEdge;
attribute vec3 iTint;
#else
attribute vec4 aTag;
attribute vec3 aTint;
#endif
uniform sampler2D uGlass;
uniform vec4 uGlassAt;
void townVertex() {
  vec3 N = normal, P = position;
  #ifdef USE_INSTANCING
    // A piece of a building, in its own measure; its broken edges are bare masonry.
    P *= vec3(length(instanceMatrix[0].xyz), length(instanceMatrix[1].xyz), length(instanceMatrix[2].xyz));
    vTag = aEdge > 0.5 ? vec4(${LAYER.brick}.0, 0.0, iTag.z, iTag.w) : iTag;
    vTint = iTint;
    vLaid = uv * iuv;
  #else
    vTag = aTag;
    vTint = aTint * aTint;
    vLaid = uv;
  #endif
  vec3 T = abs(N.y) > 0.97 ? vec3(1.0, 0.0, 0.0) : normalize(vec3(N.z, 0.0, -N.x));
  vec3 B = cross(N, T);
  vMet = vec2(dot(P, T), dot(P, B)) + vTag.w * 0.37;
  int laid = int(vTag.y + 0.5) & 7;
  if (laid == 0) vLaid = vMet / ${TILE.toFixed(1)};
  vec3 up = N;
  #ifdef USE_INSTANCING
    mat3 im = mat3(normalize(instanceMatrix[0].xyz), normalize(instanceMatrix[1].xyz), normalize(instanceMatrix[2].xyz));
    T = im * T; B = im * B; up = im * N;
  #endif
  vSky = up.y;
  vec4 stands = vec4(position, 1.0);
  #ifdef USE_INSTANCING
    stands = instanceMatrix * stands;
  #endif
  vBroke = uGlassAt.w > 0.5 ? textureLod(uGlass, ((modelMatrix * stands).xz - uGlassAt.xy) * uGlassAt.z, 0.0).r : 0.0;
  vAlong = normalMatrix * T;
  vUpward = normalMatrix * B;
}
`;

const TOWN_FRAG = /* glsl */`
precision highp sampler2DArray;
${VARY}
uniform sampler2DArray uTownA, uTownB;
uniform vec4 uOpen[${LAYERS.length}];
uniform float uTownNight, uTownWet, uTownSnow;
vec3 gTownN = vec3(0.0, 0.0, 1.0);
vec3 gTownLit = vec3(0.0);
float gGlass = 0.0;

float townHash(vec2 p) {
  vec3 q = fract(vec3(p.xyx) * 0.1031);
  q += dot(q, q.yzx + 33.33);
  return fract((q.x + q.y) * q.z);
}
float townWear(vec2 p) { return texture(uTownA, vec3(p, ${LAYER.wear}.0)).g; }
bool within(vec2 f, vec4 R) { return f.x > R.x && f.x < R.y && f.y > R.z && f.y < R.w; }

vec3 townColour() {
  int flags = int(vTag.y + 0.5), laid = flags & 7;
  float layer = vTag.x, dmg = vTag.z / 255.0, seed = vTag.w;
  bool roof = (flags & ${FLAG.roof}) != 0, burnt = (flags & ${FLAG.burnt}) != 0;
  float far = length(vViewPosition);
  vec2 q = vLaid, dx = dFdx(q), dy = dFdy(q);
  float w1 = townWear(vMet / 9.0 + seed * 0.013), w2 = townWear(vMet.yx / 37.0);
  if (laid == ${LAID.paint}) {
    vec3 c = vTint * (0.80 + 0.36 * w1);
    return mix(c, vec3(0.80, 0.83, 0.88), uTownSnow * smoothstep(0.55, 0.85, vSky));
  }
  vec3 V = normalize(vViewPosition);
  vec3 T = normalize(vAlong), U = normalize(vUpward), N = cross(T, U);
  vec3 v = vec3(dot(V, T), dot(V, U), max(0.22, dot(V, N)));
  // How far across the face the eye goes for each metre into it.
  vec2 in1 = -v.xy / v.z / ${TILE.toFixed(1)};
  vec2 cell = floor(q);
  float luck = townHash(cell + seed);
  bool bays = laid == ${LAID.bays}, shop = laid == ${LAID.shop};
  if (bays) {
    bool door = cell.y < 0.5 && mod(cell.x, 5.0) == 2.0;
    layer += door ? 2.0 : (luck < 0.2 ? 1.0 : 0.0);
  } else if (shop) layer += luck < 0.5 ? 0.0 : 1.0;
  vec4 R = uOpen[int(layer + 0.5)];
  vec2 f = q - cell;
  #ifdef TOWN_CUT
  if ((bays || shop) && (flags & ${FLAG.gutted}) != 0 && within(f, R)) {
    // Burned out: through the wall and on, or into the side of the opening.
    if (within(f + in1 * 0.36, R)) discard;
    vec3 b = texture(uTownA, vec3(vMet / 1.6, ${LAYER.brick}.0)).rgb;
    return b * mix(vec3(1.0), vTint, 0.3) * (0.10 + 0.22 * w1);
  }
  #endif
  #ifdef TOWN_DEEP
  // What stands proud and what lies back, as the eye goes past it.
  if (far < 130.0 && laid != ${LAID.cut}) {
    float k = smoothstep(130.0, 80.0, far);
    vec2 g = q;
    for (int i = 0; i < 3; i++) {
      float d = textureGrad(uTownB, vec3(g, layer), dx, dy).b * 0.54 - 0.12;
      g = mix(g, q + in1 * d * k, 0.7);
    }
    // Never off the end of its own bay: the next one may be another kind.
    q = (bays || shop) ? cell + clamp(g - cell, 0.002, 0.998) : g;
    f = q - cell;
  }
  #endif
  vec4 a = textureGrad(uTownA, vec3(q, layer), dx, dy);
  if (laid == ${LAID.cut}) {
    #ifdef TOWN_CUT
    if (a.a < 0.5) discard;
    #endif
    a.a = 1.0;
    float g = dot(a.rgb, vec3(0.3, 0.55, 0.15));
    a.rgb = mix(a.rgb, vec3(g), 0.45);
  }
  #ifndef TOWN_LITE
  vec4 b = textureGrad(uTownB, vec3(q, layer), dx, dy);
  gTownN = vec3((b.xy * 2.0 - 1.0) * 1.15, 0.0);
  gTownN.z = sqrt(max(0.04, 1.0 - dot(gTownN.xy, gTownN.xy)));
  gGlass = 1.0 - smoothstep(0.12, 0.34, b.a);
  #else
  gGlass = (bays || shop) && within(f, R) ? 0.6 * step(a.g, 0.12) : 0.0;
  #endif
  if (layer > ${LAYER.rubble_b}.0 - 0.5 && layer < ${LAYER.rubble_b}.0 + 1.5) {
    // Everything in a heap is under its own dust.
    float g = dot(a.rgb, vec3(0.3, 0.55, 0.15));
    a.rgb = mix(a.rgb, vec3(g) * vec3(1.06, 1.0, 0.92), 0.45);
  }
  vec3 c = a.rgb * mix(vec3(1.0), vTint, a.a);

  if (bays || laid == 0) {
    // Plaster that has come away to the brick: a patch here and there in peace, sheets of it
    // where the shells have been.
    bool skim = layer > ${LAYER.stucco_a}.0 - 0.5 && layer < ${LAYER.stucco_g}.0 + 0.5
      || layer > ${LAYER.deco_a}.0 - 0.5 && layer < ${LAYER.deco_g}.0 + 0.5 || layer == ${LAYER.plaster}.0;
    if (skim && a.a > 0.35) {
      float off = w1 * 0.45 + w2 * 0.45 + townWear(vMet / 4.3 + 0.31) * 0.10;
      float lose = smoothstep(0.0, 0.025, off - mix(0.84, 0.42, dmg));
      if (lose > 0.0) {
        vec3 bk = texture(uTownA, vec3(vMet / ${TILE.toFixed(1)}, ${LAYER.brick}.0)).rgb;
        c = mix(c, bk * vec3(0.44, 0.31, 0.25), lose);
        c *= 1.0 - 0.45 * lose * (1.0 - smoothstep(0.02, 0.07, off - mix(0.84, 0.42, dmg)));
      }
    }
    // Splinter scars, pale where the face is newly broken.
    if (dmg > 0.05 && !roof) {
      float p = townWear(vMet / 1.13 + 0.7) * 0.6 + w1 * 0.4;
      c = mix(c, vec3(0.50, 0.46, 0.41) * (0.5 + 0.5 * w2), smoothstep(0.70, 0.76, p) * min(1.0, dmg * 1.6) * 0.4);
    }
  }
  // Weather: broad stains, rain's streaks under the sills, the street's dirt along the foot.
  c *= 0.66 + 0.34 * w1 + 0.30 * w2;
  if (bays || shop) {
    float inBay = smoothstep(R.x - 0.03, R.x + 0.02, f.x) * smoothstep(R.y + 0.03, R.y - 0.02, f.x);
    float run = townWear(vec2(vMet.x / 0.9, vMet.y / 21.0));
    if (bays) c *= 1.0 - 0.34 * inBay * run * smoothstep(R.z, R.z - 0.02, f.y) * smoothstep(-0.10, R.z, f.y);
    if (bays) c *= 1.0 - 0.28 * smoothstep(0.45, 0.0, q.y) * (0.4 + 0.8 * w1);
    // Smoke has come out of the windows of one that has burned.
    if (burnt || dmg > 0.3) {
      float some = townHash(cell + seed + 7.0), below = townHash(cell - vec2(0.0, 1.0) + seed + 7.0);
      float hot = burnt ? 1.0 : smoothstep(0.3, 0.9, dmg);
      float mid = (R.x + R.y) * 0.5, wide = (R.y - R.x) * 0.5;
      float rise = f.y - R.w, off = abs(f.x - mid) + (w1 - 0.5) * 0.12;
      float plume = smoothstep(-0.05, 0.03, rise) * smoothstep(wide + 0.10 + max(0.0, rise) * 0.25, wide * 0.4, off);
      float over = smoothstep(0.55, -0.1, f.y) * smoothstep(wide + 0.18, wide * 0.3, off) * step(below, hot * 0.8);
      float soot = max(plume * step(some, hot * 0.8), over * 0.75 * step(0.5, cell.y));
      c *= 1.0 - 0.90 * soot * (0.75 + 0.35 * w1) * hot;
    }
    if (gGlass > 0.0) {
      vec2 lights = (q - cell) * 9.0;
      float pane = townHash(floor(lights) + cell * 3.0 + seed);
      // A pane that has been blown in leaves its splinters round the frame.
      vec2 edge = abs(fract(lights) - 0.5);
      bool left = far < 160.0 && max(edge.x, edge.y) + 0.45 * min(edge.x, edge.y) > 0.36 + 0.42 * townHash(floor(lights) + sign(fract(lights) - 0.5) * 0.25 + seed) + 0.12 * townWear(lights * 0.6);
      // Broken, and black behind; or somebody at home.
      if (pane < max(dmg * 1.5, vBroke) && !left) { c = mix(c, vec3(0.004), gGlass); gGlass = 0.0; }
      else if ((flags & ${FLAG.lived}) != 0 && uTownNight > 0.5 && townHash(cell + seed + 3.0) < 0.36) {
        float t = townHash(cell + seed + 5.0);
        gTownLit = mix(vec3(1.0, 0.62, 0.26), vec3(1.0, 0.78, 0.48), t) * gGlass * (0.30 + 0.45 * t) * (0.55 + 0.45 * smoothstep(R.z, R.w, f.y));
        gGlass = 0.0;
      }
    }
  }
  if (roof && dmg > 0.12) {
    // Tiles gone, and the laths and the dark under them.
    float n = w1 * 0.7 + townWear(vMet / 3.1 + 0.2) * 0.3, gone = smoothstep(0.0, 0.02, n - mix(0.80, 0.40, dmg));
    float lath = max(step(0.86, fract(vMet.x / 0.45)), step(0.80, fract(vMet.y / 0.34)) * 0.6);
    c = mix(c, vec3(0.012) + vec3(0.10, 0.07, 0.045) * lath, gone);
    c *= 1.0 - 0.5 * dmg * w2;
  }
  if (vSky > 0.4) {
    c *= 1.0 - 0.34 * uTownWet;
    float lie = smoothstep(0.45, 0.75, vSky) * (0.35 + 0.65 * smoothstep(0.12, 0.55, w1 * 0.4 + w2 * 0.6 + (roof ? 0.2 : 0.0)));
    c = mix(c, vec3(0.80, 0.83, 0.88), uTownSnow * lie * (laid == ${LAID.given} ? 0.72 : 0.94));
  }
  return c;
}
`;

const mats = new Set();

/**
 * The town's material. `cut`: with holes in it (ruins, breaches). `grade`: 'lite', 'mid' or
 * 'deep' (bays with depth to them, close to).
 */
export function townMaterial({ cut = false, grade = 'mid', ...rest } = {}) {
  standIn();
  const m = new THREE.MeshLambertMaterial(rest);
  m.defines = { ...(cut ? { TOWN_CUT: 1 } : {}), ...(grade === 'lite' ? { TOWN_LITE: 1 } : {}), ...(grade === 'deep' ? { TOWN_DEEP: 1 } : {}) };
  m.onBeforeCompile = (sh) => {
    Object.assign(sh.uniforms, S);
    sh.vertexShader = sh.vertexShader
      .replace('#include <common>', `#include <common>\n${TOWN_VERT}`)
      .replace('#include <begin_vertex>', '#include <begin_vertex>\ntownVertex();');
    sh.fragmentShader = sh.fragmentShader
      .replace('void main() {', `${TOWN_FRAG}\nvoid main() {`)
      .replace('#include <map_fragment>', 'diffuseColor.rgb = townColour();')
      .replace('#include <color_fragment>', '')
      .replace('#include <normal_fragment_maps>', `
        #ifndef TOWN_LITE
        normal = normalize(normalize(vAlong) * gTownN.x + normalize(vUpward) * gTownN.y + normal * gTownN.z);
        #endif`)
      .replace('#include <opaque_fragment>', `
        {
          // The sky in the glass.
          vec3 e = normalize(vViewPosition), g = normalize(normal + (vec3(townHash(floor(vLaid * 2.0)), townHash(floor(vLaid * 2.0) + 9.0), 0.5) - 0.5) * 0.05);
          float seen = 0.16 + 0.70 * pow(1.0 - clamp(dot(e, g), 0.0, 1.0), 4.0);
          vec3 r = inverseTransformDirection(reflect(-e, g), viewMatrix);
          vec3 sky = vec3(0.35);
          #ifdef USE_FOG
          sky = fogColor;
          #endif
          outgoingLight += gGlass * seen * sky * (r.y > 0.0 ? 1.15 - 0.45 * r.y : 0.30) + gTownLit;
        }
        #include <opaque_fragment>`);
  };
  m.customProgramCacheKey = () => `town-${JSON.stringify(m.defines)}`;
  townThrown.paint(m);
  mats.add(m);
  return m;
}
