// The shells, bombs and guided missiles, off models made for this game in
// Blender (build/ordnance/: how each was made, and off what).
//
// Every round is a few rigid parts, each cut three times over for near, middling
// and far, and the rounds of one group wear one picture between them. The shapes
// come in with the aeroplanes (`loadOrdnance`, awaited by ships.js); a group's
// pictures are opened when the first round of it is drawn, so a wartime battle
// never holds the missiles' paint.
//
// Metres, nose +Z, up +Y, about the middle of the round (its wings that swing,
// about their hinge). Shells are one long, whatever their bore.

import * as THREE from '../../../vendor/three.module.js';
import { currentQuality } from '../settings.js';
import { GPU } from './gpusafe.js';

const FETCH = {
  shell: () => import('./ordnanceShell.data.js'),
  ww2: () => import('./ordnanceWw2.data.js'),
  us: () => import('./ordnanceUs.data.js'),
  fr: () => import('./ordnanceFr.data.js'),
  ru: () => import('./ordnanceRu.data.js'),
};

const packs = new Map();     // group -> { ROUNDS, bytes }
const home = new Map();      // round -> group
const wanted = new Map();    // group -> its promise
const geos = new Map();      // 'round/part' -> geometry, filled when its group is in
const sheets = new Map();    // group -> { mat, open }

const bytesOf = (s) => {
  const b = atob(s.slice(3)), out = new Uint8Array(b.length);
  for (let i = 0; i < b.length; i++) out[i] = b.charCodeAt(i);
  return out;
};

function load(group) {
  if (!wanted.has(group)) {
    wanted.set(group, FETCH[group]().then((m) => {
      packs.set(group, { ROUNDS: m.ROUNDS, bytes: bytesOf(m.MESH), COLOUR: m.COLOUR, SURFACE: m.SURFACE });
      for (const id of Object.keys(m.ROUNDS)) home.set(id, group);
      for (const [key, g] of geos) if (!g.index) fill(g, key);
      if (sheets.get(group)?.asked) open(group);
    }).catch((e) => { wanted.delete(group); throw e; }));
  }
  return wanted.get(group);
}
/** The shapes of every round, or of the groups named. */
export const loadOrdnance = (groups = Object.keys(FETCH)) => Promise.all(groups.map(load));
export const ordnanceReady = (group) => packs.has(group);
/** Whether there is a model of this round. Only known once its group is in. */
export const hasRound = (id) => home.has(id);
/** What is known of a round: its length, its parts, where its wings are hinged. */
export const roundOf = (id) => packs.get(home.get(id))?.ROUNDS[id] || null;
/** The group a missile is in, whether or not it has been fetched yet. */
export const groupOf = (id) => home.get(id) || ('BCdijoAyz'.includes(id) ? 'fr' : 'thsebarxqpwukl'.includes(id) ? 'us' : 'ru');
export const roundIds = (group = null) => [...home].filter(([, g]) => !group || g === group).map(([id]) => id);

/** A part's arrays, read out of its group's bytes. */
function read(id, part) {
  const pack = packs.get(home.get(id)), p = pack?.ROUNDS[id].parts[part];
  if (!p) return null;
  const [n, hi, po, no, uo, io, cuts] = p, B = pack.bytes.buffer;
  const q = new Int16Array(B, po, n * 3), pos = new Float32Array(n * 3);
  for (let i = 0; i < pos.length; i++) pos[i] = (q[i] / 32767) * hi;
  const last = cuts[cuts.length - 1];
  return { pos, nor: new Int8Array(B, no, n * 4), uv: new Uint16Array(B, uo, n * 2), idx: new Uint16Array(B, io, last[0] + last[1]), cuts };
}

function fill(g, key) {
  const [id, part] = key.split('/');
  const r = read(id, part);
  if (!r) return g;
  g.setAttribute('position', new THREE.BufferAttribute(r.pos, 3));
  g.setAttribute('normal', new THREE.BufferAttribute(r.nor, 4, true));
  g.setAttribute('uv', new THREE.BufferAttribute(r.uv, 2, true));
  g.setIndex(new THREE.BufferAttribute(r.idx, 1));
  g.computeBoundingBox();
  g.computeBoundingSphere();
  g.userData.cuts = r.cuts;
  g.userData.len = roundOf(id).len;
  g.setDrawRange(...r.cuts[0]);
  return g;
}

/** A part of a round, shared by all that draw it. Asked for before its group is in, it is empty till then. */
export function roundGeometry(id, part = 'body') {
  const key = `${id}/${part}`;
  let g = geos.get(key);
  if (!g) {
    g = new THREE.BufferGeometry();
    g.boundingSphere = new THREE.Sphere(new THREE.Vector3(), 6);
    if (home.has(id)) fill(g, key);
    geos.set(key, g);
  }
  return g;
}

const joined = new Map();
/**
 * Several parts of a round as one geometry, still in its cuts. `size` its scale,
 * `turn` how each part is moved first (part -> Matrix4), `cut` one cut alone, for
 * what is welded into something else. Shared: clone it before changing it. Null
 * if its group is not in.
 */
export function roundJoined(id, { parts = null, size = 1, turn = null, cut = null, key = '' } = {}) {
  const R = roundOf(id);
  if (!R) return null;
  const name = `${id}|${parts || ''}|${size.toFixed(4)}|${cut}|${key}`;
  if (joined.has(name)) return joined.get(name);
  const pos = [], nor = [], uv = [], idx = [], cuts = [];
  const v = new THREE.Vector3(), n3 = new THREE.Matrix3();
  const each = (parts || Object.keys(R.parts)).map((p) => [read(id, p), turn && turn[p], new Map()]).filter((e) => e[0]);
  for (let c = 0; c < 3; c++) {
    if (cut !== null && c !== cut) continue;
    const from = idx.length;
    for (const [r, m, at] of each) {
      if (m) n3.getNormalMatrix(m);
      const [a, n] = r.cuts[c];
      for (let i = a; i < a + n; i++) {
        const q = r.idx[i];
        let k = at.get(q);
        if (k === undefined) {
          at.set(q, k = pos.length / 3);
          v.fromArray(r.pos, q * 3); if (m) v.applyMatrix4(m); pos.push(v.x * size, v.y * size, v.z * size);
          v.set(r.nor[q * 4], r.nor[q * 4 + 1], r.nor[q * 4 + 2]); if (m) v.applyMatrix3(n3); v.normalize(); nor.push(v.x, v.y, v.z);
          uv.push(r.uv[q * 2] / 65535, r.uv[q * 2 + 1] / 65535);
        }
        idx.push(k);
      }
    }
    cuts.push([from, idx.length - from]);
  }
  const g = new THREE.BufferGeometry();
  g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3));
  g.setAttribute('normal', new THREE.Float32BufferAttribute(nor, 3));
  g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2));
  g.setIndex(idx);
  g.computeBoundingBox();
  g.computeBoundingSphere();
  g.userData = { round: id, len: R.len * size, ...(cut === null ? { cuts } : {}) };
  if (cut === null) g.setDrawRange(...cuts[0]);
  joined.set(name, g);
  return g;
}

// ---------------------------------------------------------------- the paint --

// Until its pictures are open a round is one flat colour. The same texture is given
// the picture when it is, so whatever copy of the paint wears it has it too.
const blank = (css, srgb) => {
  const t = new THREE.Texture();
  if (typeof document !== 'undefined') {
    const c = document.createElement('canvas');
    c.width = c.height = 1;
    const x = c.getContext('2d');
    x.fillStyle = css; x.fillRect(0, 0, 1, 1);
    t.image = c;
    t.needsUpdate = true;
  }
  t.flipY = false;
  if (srgb) t.colorSpace = THREE.SRGBColorSpace;
  return t;
};

async function picture(t, uri, by) {
  const img = new Image();
  img.src = uri;
  await img.decode();
  let pic = img;
  if (by > 1) {
    pic = document.createElement('canvas');
    pic.width = img.width / by; pic.height = img.height / by;
    pic.getContext('2d').drawImage(img, 0, 0, pic.width, pic.height);
  }
  // Its size on the card is fixed: let that go and give it a new one.
  t.dispose();
  t.source = new THREE.Source(pic);
  t.anisotropy = by > 1 ? 2 : 8;
  t.needsUpdate = true;
}

/** Open a group's pictures and put them on its paint. */
function open(group) {
  const s = sheets.get(group), pack = packs.get(group);
  if (!s || s.opening || !pack || typeof Image === 'undefined') return;
  const by = GPU.level > 0 || currentQuality().floor === 0.9 ? 2 : 1;
  s.opening = Promise.all([picture(s.mat.map, pack.COLOUR, by), picture(s.mat.specularMap, pack.SURFACE, by)])
    .catch(() => { s.opening = null; });
}

/**
 * The paint every round of a group wears. Its second picture says how high each
 * place stands (red), how rough it is (green) and how bare its metal (blue);
 * what is smooth also gives back the sky over it and the sea under it.
 */
export function roundMaterial(group) {
  let s = sheets.get(group);
  if (!s) {
    const mat = new THREE.MeshPhongMaterial({ map: blank(group === 'ww2' || group === 'shell' ? 'rgb(110,112,110)' : 'rgb(165,168,167)', true), specularMap: blank('rgb(128,150,0)', false), specular: 0xffffff, shininess: 30 });
    mat.color.setScalar(1.45);
    mat.name = `ordnance-${group}`;
    mat.userData.textured = true;
    mat.userData.ownPaint = true;
    mat.onBeforeCompile = (sh) => {
      sh.fragmentShader = sh.fragmentShader
        .replace('#include <normal_fragment_maps>', `
  {
    vec2 du = dFdx(vSpecularMapUv), dv = dFdy(vSpecularMapUv);
    float h0 = texture2D(specularMap, vSpecularMapUv).r;
    vec2 dh = vec2(texture2D(specularMap, vSpecularMapUv + du).r - h0, texture2D(specularMap, vSpecularMapUv + dv).r - h0) * 0.006;
    vec3 px = dFdx(vViewPosition), py = dFdy(vViewPosition);
    float size = max(length(px), length(py));
    dh = clamp(dh, -size * 0.7, size * 0.7);
    vec3 r1 = cross(py, normal), r2 = cross(normal, px);
    float det = dot(px, r1) * faceDirection;
    vec3 lean = sign(det) * (dh.x * r1 + dh.y * r2);
    normal = normalize(max(abs(det), 1e-12) * normal + lean);
  }`)
        .replace('#include <specularmap_fragment>', `
  vec3 worn = texture2D(specularMap, vSpecularMapUv).rgb;
  float smoothness = 1.0 - clamp(worn.g, 0.0, 1.0);
  float specularStrength = mix(0.05 + 0.24 * smoothness, 0.15 + 0.8 * smoothness, worn.b);`)
        .replace('#include <lights_phong_fragment>', `#include <lights_phong_fragment>
  material.specularShininess = exp2(1.5 + 7.0 * smoothness);
  material.specularColor = mix(vec3(1.0), diffuseColor.rgb * 1.6 + 0.15, worn.b);`)
        .replace('#include <lights_fragment_end>', `#include <lights_fragment_end>
#if NUM_HEMI_LIGHTS > 0
  {
    vec3 back = reflect(-normalize(vViewPosition), normal);
    float up = dot(back, hemisphereLights[0].direction);
    float edge = pow(1.0 - clamp(dot(normalize(vViewPosition), normal), 0.0, 1.0), 4.0);
    float blur = mix(0.12, 0.9, 1.0 - smoothness);
    vec3 round_ = mix(hemisphereLights[0].groundColor * 0.7, hemisphereLights[0].skyColor, smoothstep(-blur, blur, up));
    float give = mix(0.035 + 0.35 * edge * smoothness, 0.42 + 0.3 * smoothness, worn.b);
    reflectedLight.indirectSpecular += round_ * give * mix(vec3(1.0), diffuseColor.rgb * 1.3 + 0.1, worn.b);
    reflectedLight.indirectDiffuse *= 1.0 - 0.45 * worn.b;
  }
#endif`);
    };
    mat.customProgramCacheKey = () => 'ordnance';
    sheets.set(group, s = { mat, opening: null, asked: true });
    open(group);
    // The shapes may be wanted before anybody has asked for them all.
    if (!packs.has(group)) load(group).catch(() => {});
  }
  return s.mat;
}
/** The paint a round wears, once its group is in. */
export const paintOf = (id) => roundMaterial(home.get(id) || 'ww2');
/** Whether a group's pictures are on it: a tool waits for this before it photographs one. */
export const pictured = (group) => sheets.get(group)?.opening || Promise.resolve();

// ------------------------------------------------------------- near and far --

const _at = new THREE.Vector3(), eye = new THREE.Vector3();
/** Draw the cut that suits how long the round is on the screen, the nearest of a batch deciding for all. */
function choose(renderer, scene, camera, geo) {
  const cuts = geo.userData.cuts;
  if (!cuts) return;
  let k = 0;
  if (camera.isPerspectiveCamera) {
    const e = this.matrixWorld.elements;
    let near = Infinity, size = Math.hypot(e[0], e[1], e[2]);
    eye.setFromMatrixPosition(camera.matrixWorld);
    if (this.isInstancedMesh) {
      const M = this.instanceMatrix.array;
      for (let i = 0; i < this.count; i++) {
        const o = i * 16, s = Math.hypot(M[o + 8], M[o + 9], M[o + 10]) || 1;
        const d = _at.set(M[o + 12], M[o + 13], M[o + 14]).distanceTo(eye) / s;
        if (d < near) near = d;
      }
    } else near = _at.setFromMatrixPosition(this.matrixWorld).distanceTo(eye) / size;
    const px = (renderer.domElement.height / (2 * Math.tan((camera.getEffectiveFOV() * Math.PI) / 360))) * (geo.userData.len / Math.max(near, 0.05));
    k = px > 150 ? 0 : px > 38 ? 1 : 2;
  }
  geo.setDrawRange(...cuts[k]);
}
function shade(renderer, scene, camera, shadowCamera, geo) {
  if (geo.userData.cuts) geo.setDrawRange(...geo.userData.cuts[1]);
}
export const cutBySight = (m) => { m.onBeforeRender = choose; m.onBeforeShadow = shade; m.userData.noLod = true; return m; };

/** One part of a round, by itself. */
export const roundPart = (id, part, group = home.get(id)) => cutBySight(new THREE.Mesh(roundGeometry(id, part), roundMaterial(group)));
/** What a geometry made here is painted with, or `or` if it is no round. */
export const paintFor = (geo, or) => (geo?.userData.round ? paintOf(geo.userData.round) : or);
/** A mesh of any geometry: a round in its own paint and cuts, anything else in `mat`. */
export function meshOf(geo, mat) {
  const m = new THREE.Mesh(geo, paintFor(geo, mat));
  return geo.userData.round ? cutBySight(m) : m;
}
/** One part of a round, many times over. */
export function roundBatch(id, part, group, max) {
  const m = cutBySight(new THREE.InstancedMesh(roundGeometry(id, part), roundMaterial(group), max));
  m.instanceMatrix.setUsage(THREE.DynamicDrawUsage);
  m.frustumCulled = false;
  m.count = 0;
  m.visible = false;
  return m;
}
/** A whole round as it is drawn close to. `size` its scale. */
export function roundNode(id, { parts = null, size = 1 } = {}) {
  const g = new THREE.Group();
  for (const part of parts || Object.keys(roundOf(id)?.parts || {})) g.add(roundPart(id, part));
  g.scale.setScalar(size);
  return g;
}
