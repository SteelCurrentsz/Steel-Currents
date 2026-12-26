// The coast batteries, off models made for this game in Blender.
//
// Eight of the ten guns ashore (the other two, the eighty-eight and Schwerer
// Gustav, are other people's models: see flak88.js and gustav.js). Each was
// built from photographs and drawings of the gun that stands or stood there
// (build/batteries/), baked down to one pair of pictures, and packed by
// build/prepare-batteries.mjs: a handful of rigid pieces, each with two
// coarser cuts of itself for when it is far off.
//
// Fetched when one is wanted, never with the page, and let go of again when it
// is not: a pair of these pictures is some thirty megabytes on the card.
//
// Metres, the gun down +Z, the ground at y = 0, the training pivot at the origin.

import * as THREE from '../../../vendor/three.module.js';
import { MeshoptDecoder } from '../../../vendor/meshopt_decoder.module.js';
import { currentQuality } from '../settings.js';
import { GPU } from './gpusafe.js';

const FETCH = {
  merville: () => import('./mervilleBattery.data.js'),
  longues: () => import('./longuesBattery.data.js'),
  katyusha: () => import('./katyushaBattery.data.js'),
  oscarsborg: () => import('./oscarsborgBattery.data.js'),
  drum: () => import('./drumBattery.data.js'),
  todt: () => import('./todtBattery.data.js'),
  townsley: () => import('./townsleyBattery.data.js'),
  karl: () => import('./karlBattery.data.js'),
  // The tanks (tankModel.js), out of build/tanks/ and packed the same way.
  sherman: () => import('./shermanTank.data.js'),
  tiger: () => import('./tigerTank.data.js'),
  chiha: () => import('./chihaTank.data.js'),
  t34: () => import('./t34Tank.data.js'),
};

const data = new Map();
const coming = new Map();
const failed = new Map();
const RETRY = 8000;
const pics = new Map();     // id -> its two pictures, decoded

/** One picture, decoded. None under node (the tests), which draws nothing. */
async function open(uri) {
  if (typeof Image === 'undefined') return null;
  const img = new Image();
  img.src = uri;
  await img.decode();
  return img;
}

/** Whether `id` can be built now: its model is in, or it has none to wait for. */
export const batteryReady = (id) => !FETCH[id] || data.has(id);

/** Bring in the models these batteries need. A fetch that fails is asked for again next time. */
export function loadBatteries(ids = Object.keys(FETCH)) {
  return Promise.all([...new Set(ids)].filter((id) => FETCH[id]).map((id) => {
    if (!coming.has(id)) {
      if (Date.now() - (failed.get(id) || -Infinity) < RETRY) return Promise.reject(new Error(`battery ${id} could not be fetched`));
      coming.set(id, Promise.all([FETCH[id](), MeshoptDecoder.ready]).then(async ([m]) => {
        // Its pictures opened first, so that it never stands there black.
        pics.set(id, await Promise.all([m.COLOUR, m.SURFACE].map(open)));
        data.set(id, m);
      }).catch((e) => {
        coming.delete(id);
        failed.set(id, Date.now());
        throw e;
      }));
    }
    return coming.get(id);
  }));
}

const bytes = (b64) => {
  const s = atob(b64), out = new Uint8Array(s.length);
  for (let i = 0; i < s.length; i++) out[i] = s.charCodeAt(i);
  return out;
};

function unpack(p) {
  const { nv, lo, hi } = p;
  const q = new Uint16Array(nv * 4), normal = new Int8Array(nv * 4), uv = new Uint16Array(nv * 2);
  MeshoptDecoder.decodeVertexBuffer(new Uint8Array(q.buffer), nv, 8, bytes(p.p));
  MeshoptDecoder.decodeVertexBuffer(new Uint8Array(normal.buffer), nv, 4, bytes(p.o), 'OCTAHEDRAL');
  MeshoptDecoder.decodeVertexBuffer(new Uint8Array(uv.buffer), nv, 4, bytes(p.t));
  const total = p.n.reduce((a, b) => a + b, 0);
  const index = nv > 65535 ? new Uint32Array(total) : new Uint16Array(total);
  const cuts = [];
  let at = 0;
  p.n.forEach((n, k) => {
    if (n) {
      const part = new Uint32Array(n);
      MeshoptDecoder.decodeIndexBuffer(new Uint8Array(part.buffer), n, 4, bytes(p.i[k]));
      index.set(part, at);
    }
    cuts.push([at, n]);
    at += n;
  });
  const pos = new Float32Array(nv * 3);
  const k = [0, 1, 2].map((c) => (hi[c] - lo[c]) / 65535);
  for (let i = 0; i < nv; i++) for (let c = 0; c < 3; c++) pos[i * 3 + c] = lo[c] + q[i * 4 + c] * k[c];
  const geo = new THREE.BufferGeometry();
  geo.setAttribute('position', new THREE.BufferAttribute(pos, 3));
  geo.setAttribute('normal', new THREE.BufferAttribute(normal, 4, true));
  geo.setAttribute('uv', new THREE.BufferAttribute(uv, 2, true));
  geo.setIndex(new THREE.BufferAttribute(index, 1));
  geo.setDrawRange(...cuts[0]);
  geo.boundingBox = new THREE.Box3(new THREE.Vector3(...lo), new THREE.Vector3(...hi));
  geo.boundingSphere = geo.boundingBox.getBoundingSphere(new THREE.Sphere());
  geo.userData.cuts = cuts;
  return geo;
}

/** A picture of the model's, drawn down by `by` for a device that needs it lighter. */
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
  tex.anisotropy = by > 1 ? 2 : 8;
  if (pic) tex.needsUpdate = true;
  return tex;
}

const LIFT = 1.6;

/**
 * Its paint. The second picture says how rough each place is (green) and how
 * bare its metal (blue): worn steel throws the sun back tight and bright,
 * weathered paint hardly at all.
 */
function paint([colour, surface], relief = 0, lift = LIFT) {
  const by = GPU.level > 0 || currentQuality().floor === 0.9 ? 2 : 1;
  const mat = new THREE.MeshPhongMaterial({
    map: picture(colour, true, by),
    specularMap: picture(surface, false, by),
    specular: 0xffffff,
    shininess: 30,
  });
  // The pictures are true colours; the game's film curve and flat sky light
  // draw them darker than they are, so they are printed up to match.
  mat.color.setScalar(lift);
  mat.name = 'battery';
  // How high each place stands (red, half of it the plate itself): cast
  // steel's roughness, welds and rust pits, too fine to be faces.
  const raised = relief && by === 1;
  mat.onBeforeCompile = (s) => {
    s.fragmentShader = s.fragmentShader
      .replace('#include <specularmap_fragment>', `
  vec3 worn = texture2D(specularMap, vSpecularMapUv).rgb;
  float smoothness = 1.0 - clamp(worn.g, 0.0, 1.0);
  float specularStrength = mix(0.035 + 0.16 * smoothness, 0.12 + 0.75 * smoothness, worn.b);`)
      .replace('#include <lights_phong_fragment>', `#include <lights_phong_fragment>
  material.specularShininess = exp2(1.0 + 7.0 * smoothness);
  material.specularColor = mix(vec3(1.0), diffuseColor.rgb * 1.6 + 0.2, worn.b);`);
    if (raised) {
      s.fragmentShader = s.fragmentShader.replace('#include <normal_fragment_maps>', `
  {
    vec2 du = dFdx(vSpecularMapUv), dv = dFdy(vSpecularMapUv);
    float h0 = texture2D(specularMap, vSpecularMapUv).r;
    vec2 dh = vec2(texture2D(specularMap, vSpecularMapUv + du).r - h0, texture2D(specularMap, vSpecularMapUv + dv).r - h0) * ${relief.toFixed(4)};
    vec3 px = dFdx(vViewPosition), py = dFdy(vViewPosition);
    vec3 r1 = cross(py, normal), r2 = cross(normal, px);
    float det = dot(px, r1) * faceDirection;
    vec3 lean = sign(det) * (dh.x * r1 + dh.y * r2);
    normal = normalize(max(abs(det), 1e-9) * normal + lean);
  }`);
    }
  };
  mat.customProgramCacheKey = () => (raised ? 'battery-raised' : 'battery');
  return mat;
}

// Which cut is drawn: the coarsest whose faces stand off the true ones by less
// than this many pixels from where it is being looked at.
const PIXELS = 0.6;
const at = new THREE.Vector3(), eye = new THREE.Vector3(), scale = new THREE.Vector3();
function choose(renderer, scene, camera, geo) {
  let k = 0;
  if (camera.isPerspectiveCamera) {
    // A batch by the whole of it: all its pieces are cut alike.
    const ball = this.boundingSphere || geo.boundingSphere;
    at.copy(ball.center).applyMatrix4(this.matrixWorld);
    eye.setFromMatrixPosition(camera.matrixWorld);
    const d = Math.max(0.1, at.distanceTo(eye) - ball.radius);
    const px = renderer.domElement.height / (2 * Math.tan((camera.getEffectiveFOV() * Math.PI) / 360)) / d;
    const off = this.userData.off;
    while (k + 1 < off.length && off[k + 1] * px < PIXELS) k++;
  }
  geo.setDrawRange(...geo.userData.cuts[k]);
}
function shade(renderer, scene, camera, shadowCamera, geo) {
  geo.setDrawRange(...geo.userData.cuts[geo.userData.cuts.length - 2]);
}

const built = new Map();   // id -> { mat, geos }

/**
 * One of them, stood up at the origin.
 *
 * @returns {{ node: Object<string, THREE.Group>, roots: THREE.Group[], seats: Object<string, number[][]> }}
 *   every piece by name, hung on the piece that carries it; and, for a piece
 *   that is there many times over (a rocket on its rail), where each stands.
 */
export function batteryModel(id) {
  const m = data.get(id);
  if (!built.has(id)) built.set(id, { mat: paint(pics.get(id), m.RELIEF || 0, m.LIFT), geos: {} });
  const own = built.get(id);
  const node = {}, roots = [];
  for (const [name, p] of Object.entries(m.PIECES)) {
    // One there many times over is drawn in one go: see `many`.
    if (m.TANK?.many.includes(name)) continue;
    const g = new THREE.Group();
    g.name = name;
    g.position.set(...p.at);
    g.add(piece(m, own, name));
    node[name] = g;
  }
  for (const [name, p] of Object.entries(m.PIECES)) {
    if (!node[name]) continue;
    if (p.in && node[p.in]) node[p.in].add(node[name]); else roots.push(node[name]);
  }
  return {
    node, roots, seats: m.SEATS, tank: m.TANK, copy: (name) => piece(m, own, name),
    many: (name, n) => {
      const mesh = new THREE.InstancedMesh(own.geos[name] ||= unpack(m.PIECES[name]), own.mat, n);
      return dress(mesh, m);
    },
  };
}

function piece(m, own, name) {
  return dress(new THREE.Mesh(own.geos[name] ||= unpack(m.PIECES[name]), own.mat), m);
}

function dress(mesh, m) {
  // Never folded into the welds that make one mesh of everything about it.
  mesh.userData.dynamic = true;
  mesh.userData.off = m.CUTS;
  mesh.onBeforeRender = choose;
  mesh.onBeforeShadow = shade;
  return mesh;
}

/** Let go of what is on the card for these (all, given none): built afresh if wanted again. */
export function releaseBatteries(ids = [...built.keys()]) {
  for (const id of ids) {
    const own = built.get(id);
    if (!own) continue;
    built.delete(id);
    own.mat.map.dispose();
    own.mat.specularMap.dispose();
    own.mat.dispose();
    for (const g of Object.values(own.geos)) g.dispose();
  }
}
