// Everybody in the game who is drawn by the crowd: the soldiers ashore
// and the rifle. Modelled for this game (build/people/) and packed
// by build/prepare-people.mjs.
//
// A man is one skin hung on fifteen bones, so his elbow bends and does not come
// apart. There can be hundreds of him, so he is not a scene graph: all the men
// drawn at one fineness are one draw call, each finding his own bones in a row
// of a picture. A `Crowd` is one kind of person at every fineness; put each man
// in it once a frame with his fifteen matrices.
//
// Local frame, as everywhere else: +Z forward, +Y up, his left hand on +X.

import * as THREE from '../../../vendor/three.module.js';
import { MeshoptDecoder } from '../../../vendor/meshopt_decoder.module.js';
import { currentQuality } from '../settings.js';
import { GPU } from './gpusafe.js';
import { sendUsed } from './sent.js';
import { DENT, NOISE, SOAK, WET, WOUNDS } from './gore.js';

const FETCH = {
  soldier: () => import('./peopleSoldier.data.js'),
  garand: () => import('./peopleGarand.data.js'),
  arms: () => import('./peopleArms.data.js'),
  airman: () => import('./peopleAirman.data.js'),
};
export const PEOPLE = Object.keys(FETCH);
const data = new Map(), coming = new Map(), skins = new Map();

async function open(uri) {
  if (typeof Image === 'undefined') return null;
  const img = new Image();
  img.src = uri;
  await img.decode();
  return img;
}

export const peopleReady = (ids) => ids.every((id) => data.has(id));
/** Bring these in. One that could not be fetched is asked for again next time. */
export function loadPeople(ids) {
  return Promise.all(ids.map((id) => {
    if (!coming.has(id)) {
      coming.set(id, Promise.all([FETCH[id](), MeshoptDecoder.ready]).then(async ([m]) => {
        const [colour, relief] = await Promise.all([open(m.COLOUR), open(m.RELIEF)]);
        data.set(id, { cuts: m.CUTS.map(unpack), joints: m.JOINTS, bones: m.BONES, colour, relief });
      }).catch((e) => { coming.delete(id); throw e; }));
    }
    return coming.get(id);
  }));
}
/** His joints as he was modelled, by the rig's names, and his cuts. */
export const personData = (id) => data.get(id);

const bytes = (b64) => {
  const s = atob(b64), out = new Uint8Array(s.length);
  for (let i = 0; i < s.length; i++) out[i] = s.charCodeAt(i);
  return out;
};

function unpack(p) {
  const { nv, lo, hi, n } = p;
  const q = new Uint16Array(nv * 4), normal = new Int8Array(nv * 4), uv = new Uint16Array(nv * 2), full = new Uint32Array(n);
  MeshoptDecoder.decodeVertexBuffer(new Uint8Array(q.buffer), nv, 8, bytes(p.p));
  MeshoptDecoder.decodeVertexBuffer(new Uint8Array(normal.buffer), nv, 4, bytes(p.o), 'OCTAHEDRAL');
  MeshoptDecoder.decodeVertexBuffer(new Uint8Array(uv.buffer), nv, 4, bytes(p.t));
  MeshoptDecoder.decodeIndexBuffer(new Uint8Array(full.buffer), n, 4, bytes(p.i));
  const pos = new Float32Array(nv * 3), zone = new Uint8Array(nv);
  for (let i = 0; i < nv; i++) {
    for (let c = 0; c < 3; c++) pos[i * 3 + c] = lo[c] + (q[i * 4 + c] * (hi[c] - lo[c])) / 65535;
    zone[i] = q[i * 4 + 3];
  }
  const g = new THREE.BufferGeometry();
  g.setAttribute('position', new THREE.BufferAttribute(pos, 3));
  g.setAttribute('normal', new THREE.BufferAttribute(normal, 4, true));
  g.setAttribute('uv', new THREE.BufferAttribute(uv, 2, true));
  g.setIndex(new THREE.BufferAttribute(nv > 65535 ? full : Uint16Array.from(full), 1));
  if (p.b) {
    const b = new Uint8Array(nv * 4), w = new Uint8Array(nv * 4);
    MeshoptDecoder.decodeVertexBuffer(b, nv, 4, bytes(p.b));
    MeshoptDecoder.decodeVertexBuffer(w, nv, 4, bytes(p.w));
    g.setAttribute('skinIndex', new THREE.BufferAttribute(b, 4));
    g.setAttribute('skinWeight', new THREE.BufferAttribute(w, 4, true));
    g.setAttribute('zone', new THREE.BufferAttribute(zone, 1));
  }
  g.boundingBox = new THREE.Box3(new THREE.Vector3(...lo), new THREE.Vector3(...hi));
  g.boundingSphere = g.boundingBox.getBoundingSphere(new THREE.Sphere());
  return g;
}

/** What is lighter on a small device: half the picture's side. */
const light = () => GPU.level > 0 || currentQuality().floor === 0.9;
function picture(img, srgb, by) {
  let pic = img;
  if (img && by > 1) {
    pic = document.createElement('canvas');
    pic.width = img.width / by; pic.height = img.height / by;
    pic.getContext('2d').drawImage(img, 0, 0, pic.width, pic.height);
  }
  const tex = new THREE.Texture(pic);
  tex.flipY = false;
  if (srgb) tex.colorSpace = THREE.SRGBColorSpace;
  tex.anisotropy = by > 1 ? 1 : 4;
  if (pic) tex.needsUpdate = true;
  return tex;
}
/** A person's pictures, one pair however many crowds there are. */
export function skinOf(id) {
  if (!skins.has(id)) {
    const d = data.get(id), by = light() ? 2 : 1;
    skins.set(id, { map: picture(d.colour, true, by), relief: picture(d.relief, false, by) });
  }
  return skins.get(id);
}

// Printed up to suit the game's film curve and flat sky light, as the guns are.
const LIFT = 1.75;

/**
 * The paint of a person or his rifle. The second picture holds which way each
 * place faces (red, green) and how rough it is (blue); a rifle's holds how rough
 * (green) and how bare its metal (blue).
 */
export function personPaint(id, { metal = false, fine = true, lift = LIFT } = {}) {
  const { map, relief } = skinOf(id);
  const mat = fine ? new THREE.MeshPhongMaterial({ map, specularMap: relief, specular: 0xffffff, shininess: 20 }) : new THREE.MeshLambertMaterial({ map });
  mat.color.setScalar(lift);
  mat.name = 'people';
  mat.userData.painted = true;
  mat.userData.finish = (s) => {
    if (!fine) return;
    s.fragmentShader = s.fragmentShader.replace('#include <specularmap_fragment>', `
  vec3 worn = texture2D(specularMap, vSpecularMapUv).rgb;
  float smoothness = 1.0 - ${metal ? 'worn.g' : 'worn.b'};
  float specularStrength = ${metal ? 'mix(0.035 + 0.16 * smoothness, 0.10 + 0.6 * smoothness, worn.b)' : '0.02 + 0.22 * smoothness * smoothness'};`)
      .replace('#include <lights_phong_fragment>', `#include <lights_phong_fragment>
  material.specularShininess = exp2(1.0 + 7.0 * smoothness);`);
    if (!metal) {
      s.fragmentShader = s.fragmentShader.replace('#include <normal_fragment_maps>', `
  {
    vec3 q0 = dFdx(-vViewPosition), q1 = dFdy(-vViewPosition);
    vec2 st0 = dFdx(vSpecularMapUv), st1 = dFdy(vSpecularMapUv);
    // The picture's foot is its last row, so what climbs in it goes down in v.
    st0.y = -st0.y; st1.y = -st1.y;
    vec3 q1p = cross(q1, normal), q0p = cross(normal, q0);
    vec3 tt = q1p * st0.x + q0p * st1.x, bb = q1p * st0.y + q0p * st1.y;
    float big = max(dot(tt, tt), dot(bb, bb));
    float inv = big == 0.0 ? 0.0 : inversesqrt(big);
    vec2 lean = worn.rg * 2.0 - 1.0;
    normal = normalize(tt * inv * lean.x + bb * inv * lean.y + normal * sqrt(max(0.05, 1.0 - dot(lean, lean))));
  }`);
    }
  };
  mat.onBeforeCompile = mat.userData.finish;
  mat.customProgramCacheKey = () => `people-${metal ? 1 : 0}${fine ? 1 : 0}`;
  return mat;
}

// ---------------------------------------------------------------------------
// The crowd
// ---------------------------------------------------------------------------

export const JOINTS = ['pelvis', 'torso', 'head', 'uarmL', 'uarmR', 'farmL', 'farmR', 'handL', 'handR', 'thighL', 'thighR', 'shinL', 'shinR', 'footL', 'footR'];
const NB = JOINTS.length;
// Three to a bone, and after them where he is hit.
const BASE = NB * 3, WIDE = BASE + WOUNDS;

const HEAD = `
uniform highp sampler2D uBones;
attribute vec4 skinIndex; attribute vec4 skinWeight; attribute float zone;
varying float vGone;
mat4 boneRow(float b) {
  int x = int(b + 0.5) * 3, y = gl_InstanceID;
  vec4 a = texelFetch(uBones, ivec2(x, y), 0), c = texelFetch(uBones, ivec2(x + 1, y), 0), d = texelFetch(uBones, ivec2(x + 2, y), 0);
  return mat4(a.x, c.x, d.x, 0.0, a.y, c.y, d.y, 0.0, a.z, c.z, d.z, 0.0, a.w, c.w, d.w, 1.0);
}
`;
const BONES = `
mat4 bA = boneRow(skinIndex.x), bB = boneRow(skinIndex.y), bC = boneRow(skinIndex.z), bD = boneRow(skinIndex.w);
mat4 skinned = bA * skinWeight.x + bB * skinWeight.y + bC * skinWeight.z + bD * skinWeight.w;
// Where a limb has gone, its flesh is drawn in to the joint, and that is raw.
vGone = skinWeight.x * step(dot(bA[0].xyz, bA[0].xyz), 1e-6) + skinWeight.y * step(dot(bB[0].xyz, bB[0].xyz), 1e-6)
  + skinWeight.z * step(dot(bC[0].xyz, bC[0].xyz), 1e-6) + skinWeight.w * step(dot(bD[0].xyz, bD[0].xyz), 1e-6);
`;
const START = '#include <begin_vertex>';
function skinShader(s, bones, colours) {
  s.uniforms.uBones = bones;
  s.vertexShader = `${HEAD}${colours ? 'attribute vec3 aCoat; varying vec3 vDye; varying vec3 vBody; flat varying int vRow;\n#define WOUND(i) texelFetch(uBones, ivec2(' + BASE + ' + i, gl_InstanceID), 0)\n' : ''}${s.vertexShader}`
    .replace(colours ? '#include <beginnormal_vertex>' : '#include <no_normals>', `${BONES}
  vec3 objectNormal = mat3(skinned) * normal;`)
    .replace(START, `${colours ? '' : BONES}
  vec3 laid = position;
  ${colours ? DENT : ''}
  vec3 transformed = (skinned * vec4(laid, 1.0)).xyz;
  ${colours ? 'vDye = zone < 0.5 ? vec3(1.0) : aCoat; vBody = position; vRow = gl_InstanceID;' : ''}`);
  if (colours) {
    s.fragmentShader = `varying vec3 vDye; varying float vGone; varying vec3 vBody; flat varying int vRow; uniform highp sampler2D uBones; float soaked = 0.0;\n#define WOUND(i) texelFetch(uBones, ivec2(${BASE} + i, vRow), 0)\n${NOISE}\n${s.fragmentShader}`
      .replace('#include <map_fragment>', `#include <map_fragment>
  diffuseColor.rgb *= vDye;
  diffuseColor.rgb = mix(diffuseColor.rgb, vec3(0.10, 0.006, 0.004), smoothstep(0.15, 0.45, vGone));
${SOAK}`)
      .replace('#include <normal_fragment_begin>', WET);
  }
}

// How far off each cut begins to be drawn, in metres, and how many of each there may be.
const OUT = [13, 42, 150, Infinity];
const _s = new THREE.Vector3();

const SKINS = {};
/** His skin as points, and which bone each is on, for where he is hit: `{ p, on }`. */
export function pointsOf(name) {
  return (SKINS[name] ||= (() => {
    const g = personData(name).cuts[1], ix = g.attributes.skinIndex, w = g.attributes.skinWeight, on = new Uint8Array(ix.count), at = g.attributes.position, p = new Float32Array(ix.count * 3);
    for (let i = 0; i < ix.count; i++) {
      let k = 0;
      for (let c = 1; c < 4; c++) if (w.getComponent(i, c) > w.getComponent(i, k)) k = c;
      on[i] = ix.getComponent(i, k); p[i * 3] = at.getX(i); p[i * 3 + 1] = at.getY(i); p[i * 3 + 2] = at.getZ(i);
    }
    return { p, on };
  })());
}
/** The place on his skin nearest a point near bone `i`, both as he was modelled. */
export function skinNear({ p, on }, i, at, out) {
  let best = Infinity;
  for (let k = 0; k < on.length; k++) {
    if (on[k] !== i) continue;
    const x = p[k * 3] - at.x, y = p[k * 3 + 1] - at.y, z = p[k * 3 + 2] - at.z, d = x * x + y * y + z * z;
    if (d < best) { best = d; out.set(p[k * 3], p[k * 3 + 1], p[k * 3 + 2]); }
  }
  return best < Infinity ? out : out.copy(at);
}

export class Crowd {
  /** `who` a person; `room` how many of him at once; `shadow` whether the near ones throw one. */
  constructor(scene, who, room = 1200, { shadow = true, near = 40 } = {}) {
    this.scene = scene;
    this.who = who;
    this.room = room;
    const lite = light();
    this.out = OUT.map((d) => d * (lite ? 0.6 : 1));
    const fine = personPaint(who), plain = personPaint(who, { fine: false });
    this.mats = [fine, plain];
    this.sets = data.get(who).cuts.map((geo, k) => {
      const g = new THREE.InstancedBufferGeometry();
      g.index = geo.index;
      Object.assign(g.attributes, geo.attributes);
      g.instanceCount = 0;
      const set = { k, n: 0, rows: 0, most: k ? room : near, geo: g, bones: { value: null }, seen: 0 };
      const mat = (k < 2 ? fine : plain).clone();
      const finish = (k < 2 ? fine : plain).userData.finish;
      mat.onBeforeCompile = (s) => { finish(s); skinShader(s, set.bones, true); };
      mat.customProgramCacheKey = () => `crowd-${k < 2 ? 1 : 0}`;
      const mesh = new THREE.Mesh(g, mat);
      mesh.frustumCulled = false;
      mesh.visible = false;
      mesh.receiveShadow = k < 2;
      if (shadow && k < 2) {
        mesh.castShadow = true;
        const depth = new THREE.MeshDepthMaterial({ depthPacking: THREE.RGBADepthPacking });
        depth.onBeforeCompile = (s) => skinShader(s, set.bones, false);
        depth.customProgramCacheKey = () => 'crowd-depth';
        mesh.customDepthMaterial = depth;
      }
      set.mesh = mesh;
      scene.add(mesh);
      this.grow(set, 32);
      return set;
    });
  }

  /** Room for `rows` men at this fineness. */
  grow(set, rows) {
    const bones = new Float32Array(rows * WIDE * 4);
    if (set.data) bones.set(set.data);
    set.bones.value?.dispose();
    const t = new THREE.DataTexture(bones, WIDE, rows, THREE.RGBAFormat, THREE.FloatType);
    t.needsUpdate = true;
    set.bones.value = t;
    set.data = bones;
    const a = new THREE.InstancedBufferAttribute(new Float32Array(rows * 3), 3);
    a.setUsage(THREE.DynamicDrawUsage);
    if (set.aCoat) a.array.set(set.aCoat.array);
    set.geo.setAttribute('aCoat', a);
    set.aCoat = a;
    // Bound to the old arrays by the card: asked for afresh.
    if (set.rows) set.geo.dispose();
    set.rows = rows;
  }

  begin() { for (const s of this.sets) s.n = 0; }

  /** The cut for a man this far off: null when there is no more room for him. */
  cut(d) {
    for (let k = 0; k < this.sets.length; k++) {
      const s = this.sets[k];
      if (d < this.out[k] && s.n < s.most) return s;
    }
    return null;
  }

  /**
   * One man: `m` his fifteen matrices (THREE.Matrix4, null for one that is gone, its
   * flesh drawn in to `at[i]`), what his cloth is dyed, and his `wounds`
   * (Vector4s: gore.js, `woundOf`).
   */
  put(set, m, coat, wounds = null) {
    if (set.n >= set.rows) this.grow(set, Math.min(set.most, set.rows * 2));
    const n = set.n++;
    let o = n * WIDE * 4;
    const d = set.data;
    for (let i = 0; i < NB; i++) {
      const e = m[i].elements;
      d[o] = e[0]; d[o + 1] = e[4]; d[o + 2] = e[8]; d[o + 3] = e[12];
      d[o + 4] = e[1]; d[o + 5] = e[5]; d[o + 6] = e[9]; d[o + 7] = e[13];
      d[o + 8] = e[2]; d[o + 9] = e[6]; d[o + 10] = e[10]; d[o + 11] = e[14];
      o += 12;
    }
    for (let i = 0; i < WOUNDS; i++, o += 4) {
      const w = wounds && wounds[i];
      d[o + 3] = w ? w.w : 0;
      if (w) { d[o] = w.x; d[o + 1] = w.y; d[o + 2] = w.z; }
    }
    set.aCoat.setXYZ(n, coat.r, coat.g, coat.b);
    return n;
  }

  end() {
    for (const s of this.sets) {
      s.mesh.visible = s.n > 0;
      s.geo.instanceCount = s.n;
      if (!s.n) continue;
      s.bones.value.needsUpdate = true;
      sendUsed(s.aCoat, s.n);
    }
  }

  dispose() {
    for (const s of this.sets) {
      this.scene.remove(s.mesh);
      s.bones.value.dispose();
      s.geo.dispose();
      s.mesh.material.dispose();
      s.mesh.customDepthMaterial?.dispose();
    }
    for (const m of this.mats) m.dispose();
  }
}

/** The rifles: one batch a cut, each placed by one matrix. */
export class Rifles {
  constructor(scene, room = 1200, near = 40) {
    this.scene = scene;
    this.mats = [personPaint('garand', { metal: true }), personPaint('garand', { metal: true, fine: false })];
    this.sets = data.get('garand').cuts.map((geo, k) => {
      const most = k ? room : near;
      const mesh = new THREE.InstancedMesh(geo, this.mats[k < 2 ? 0 : 1], most);
      mesh.instanceMatrix.setUsage(THREE.DynamicDrawUsage);
      mesh.count = 0;
      mesh.frustumCulled = false;
      mesh.castShadow = k < 2;
      scene.add(mesh);
      return { mesh, most };
    });
  }

  begin() { for (const s of this.sets) s.mesh.count = 0; }

  put(k, m) {
    const s = this.sets[k];
    if (s.mesh.count < s.most) s.mesh.setMatrixAt(s.mesh.count++, m);
  }

  end() {
    for (const { mesh } of this.sets) {
      mesh.visible = mesh.count > 0;
      if (!mesh.count) continue;
      mesh.instanceMatrix.clearUpdateRanges();
      mesh.instanceMatrix.addUpdateRange(0, mesh.count * 16);
      mesh.instanceMatrix.needsUpdate = true;
    }
  }

  dispose() {
    for (const { mesh } of this.sets) { this.scene.remove(mesh); mesh.dispose(); }
    for (const m of this.mats) m.dispose();
  }
}
