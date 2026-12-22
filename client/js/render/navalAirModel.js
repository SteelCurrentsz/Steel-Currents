// The Nimitz's and the Ford's air wings, as the game draws them: the F/A-18
// Super Hornet, the F-35C Lightning II, the E-2D Advanced Hawkeye and the
// SH-60 Seahawk, each off the owner's model of her.
//
// build/naval-air-source.mjs turns each glb into pieces -- her airframe, her
// canopy, her legs, and what turns about its own hub -- painted at every point
// off the model's own textures. This decodes them and puts each together: the
// Hawkeye's two airscrews and the rotodome over her back, which turns slowly
// whenever she is flying; the Seahawk's main and tail rotors; and the legs of
// the two that fold them away.
import * as THREE from '../../../vendor/three.module.js';
import { stripMoulded, cutBays } from './airStores.js';
import { decodePiece } from './sculpt.js';

/** Each kind's data module, fetched by loadNavalAir() and not imported with the game. */
const SOURCES = {
  f18: () => import('./f18Model.data.js').then((m) => [m.F18_PIECES, m.F18_META]),
  e2d: () => import('./e2dModel.data.js').then((m) => [m.E2D_PIECES, m.E2D_META]),
  sh60: () => import('./sh60Model.data.js').then((m) => [m.SH60_PIECES, m.SH60_META]),
  // And the Ka-27 the Sovremenny and the Slava carry.
  ka27: () => import('./ka27Model.data.js').then((m) => [m.KA27_PIECES, m.KA27_META]),
  // And the Implacable's Seafires and Fireflies.
  seafire: () => import('./seafireModel.data.js').then((m) => [m.SEAFIRE_PIECES, m.SEAFIRE_META]),
  firefly: () => import('./fireflyModel.data.js').then((m) => [m.FIREFLY_PIECES, m.FIREFLY_META]),
  // And the Gerald R. Ford's F-35C Lightning II.
  f35: () => import('./f35Model.data.js').then((m) => [m.F35_PIECES, m.F35_META]),
  // And the Charles de Gaulle's Rafale M and NH90 Caiman, off the owner's
  // models of them.
  rafale: () => import('./rafaleModel.data.js').then((m) => [m.RAFALE_PIECES, m.RAFALE_META]),
  nh90: () => import('./nh90Model.data.js').then((m) => [m.NH90_PIECES, m.NH90_META]),
  // And the Admiral Kuznetsov's Su-33, MiG-29K, Su-25 and Ka-52K.
  su33: () => import('./su33Model.data.js').then((m) => [m.SU33_PIECES, m.SU33_META]),
  mig29k: () => import('./mig29kModel.data.js').then((m) => [m.MIG29K_PIECES, m.MIG29K_META]),
  su25: () => import('./su25Model.data.js').then((m) => [m.SU25_PIECES, m.SU25_META]),
  ka52: () => import('./ka52Model.data.js').then((m) => [m.KA52_PIECES, m.KA52_META]),
  // And the Hosho's two: the A5M in her model's own texture, and the B4Y in
  // the texture her paint is drawn on.
  a5m: () => import('./a5mModel.data.js').then((m) => [m.A5M_PIECES, m.A5M_META, m.A5M_TEXTURE]),
  b4y: () => import('./b4yModel.data.js').then((m) => [m.B4Y_PIECES, m.B4Y_META, m.B4Y_TEXTURE]),
  // And the Taiho's torpedo bomber, the Tenzan, in the texture her paint is
  // drawn on.
  tenzan: () => import('./tenzanModel.data.js').then((m) => [m.TENZAN_PIECES, m.TENZAN_META, m.TENZAN_TEXTURE]),
  // And the catapult seaplanes and the Wildcat, off the models made with
  // Meshy for the game, each in the texture her paint is drawn on (see
  // build/meshy-air-kinds.mjs).
  wildcat: () => import('./wildcatModel.data.js').then((m) => [m.WILDCAT_PIECES, m.WILDCAT_META, m.WILDCAT_TEXTURE]),
  arado: () => import('./aradoModel.data.js').then((m) => [m.ARADO_PIECES, m.ARADO_META, m.ARADO_TEXTURE]),
  kingfisher: () => import('./kingfisherModel.data.js').then((m) => [m.KINGFISHER_PIECES, m.KINGFISHER_META, m.KINGFISHER_TEXTURE]),
  besson: () => import('./bessonModel.data.js').then((m) => [m.BESSON_PIECES, m.BESSON_META, m.BESSON_TEXTURE]),
  loire: () => import('./loireModel.data.js').then((m) => [m.LOIRE_PIECES, m.LOIRE_META, m.LOIRE_TEXTURE]),
  walrus: () => import('./walrusModel.data.js').then((m) => [m.WALRUS_PIECES, m.WALRUS_META, m.WALRUS_TEXTURE]),
  kor1: () => import('./kor1Model.data.js').then((m) => [m.KOR1_PIECES, m.KOR1_META, m.KOR1_TEXTURE]),
  ro43: () => import('./ro43Model.data.js').then((m) => [m.RO43_PIECES, m.RO43_META, m.RO43_TEXTURE]),
  // And the De Ruyter's Fokker C.XI-W, off her ship's own model (build/prepare-fokker.mjs).
  cxiw: () => import('./cxiwModel.data.js').then((m) => [m.CXIW_PIECES, m.CXIW_META]),
  jake: () => import('./jakeModel.data.js').then((m) => [m.JAKE_PIECES, m.JAKE_META, m.JAKE_TEXTURE]),
};
const PIECES = {};
/**
 * Each textured kind's texture, decoded before the kinds are called ready, so
 * that no aeroplane is ever drawn in a texture still on its way. Under Node --
 * the tests -- there is no image to decode it into, and she is drawn in a
 * flat colour.
 */
const TEXTURES = {};
function textureOf(src) {
  if (!src || typeof Image === 'undefined') return Promise.resolve(null);
  const img = new Image();
  const tex = new THREE.Texture(img);
  // glTF's texture coordinates run down the image, not up it.
  tex.flipY = false;
  tex.colorSpace = THREE.SRGBColorSpace;
  tex.wrapS = tex.wrapT = THREE.RepeatWrapping;
  tex.anisotropy = 4;
  const done = () => { tex.needsUpdate = true; return tex; };
  img.src = src;
  return (img.decode ? img.decode() : new Promise((ok, no) => { img.onload = ok; img.onerror = no; }))
    .then(done, () => (img.complete && img.naturalWidth ? done() : null));
}
/** Each kind's measurements -- span, length, hubs -- once loadNavalAir() is in. */
export const NAVAL_AIR = {};
let loading = null;

export function loadNavalAir() {
  loading ||= Promise.all(Object.entries(SOURCES).map(([k, f]) => f().then(([p, m, src]) => textureOf(src).then((tex) => {
    if (tex) TEXTURES[k] = tex;
    PIECES[k] = p;
    NAVAL_AIR[k] = m;
  })))).catch((e) => { loading = null; throw e; });
  return loading;
}

/** Whether they can be built now, without waiting for anything. */
export function navalAirReady() { return Object.keys(SOURCES).every((k) => !!PIECES[k]); }

const GEOS = {};
/** The F-35C's weapons bay, cut from her body: see cutBays. */
const BAYS = {};
function geometries(kind) {
  if (GEOS[kind]) return GEOS[kind];
  GEOS[kind] = {};
  for (const [k, v] of Object.entries(PIECES[kind])) {
    if (k.endsWith('UV')) continue;
    const geo = decodePiece(v);
    // A piece drawn with her texture carries its place on it.
    const uv = PIECES[kind][`${k}UV`];
    if (uv) {
      const b = Uint8Array.from(atob(uv.slice(4)), (c) => c.charCodeAt(0));
      const a = uv.startsWith('u16:')
        ? Float32Array.from(new Uint16Array(b.buffer), (q) => q / 65535)
        : new Float32Array(b.buffer);
      geo.setAttribute('uv', new THREE.BufferAttribute(a, 2));
      geo.userData.textured = true;
    }
    GEOS[kind][k] = k === 'body' ? stripMoulded(kind, geo) : geo;
  }
  if (kind === 'f35') { BAYS[kind] = cutBays(GEOS[kind].body); GEOS[kind].body = BAYS[kind].skin; }
  return GEOS[kind];
}

let MATS = null;
function materials() {
  if (MATS) return MATS;
  MATS = {
    skin: new THREE.MeshPhongMaterial({ vertexColors: true, specular: 0x30353a, shininess: 18 }),
    blades: new THREE.MeshPhongMaterial({ vertexColors: true, specular: 0x30353a, shininess: 24, side: THREE.DoubleSide }),
    glass: new THREE.MeshPhongMaterial({
      color: 0x6f8794, specular: 0xe6eef2, shininess: 120,
      transparent: true, opacity: 0.45, depthWrite: false, side: THREE.DoubleSide,
    }),
    glassSolid: new THREE.MeshPhongMaterial({ color: 0x34444e, specular: 0xd8e2e8, shininess: 110, side: THREE.DoubleSide }),
  };
  // Painted in their own colours: dressPlane leaves them alone.
  for (const m of Object.values(MATS)) m.userData.painted = true;
  return MATS;
}

/**
 * A textured kind's skin and blades: her texture, or -- with none decoded,
 * under Node -- a flat colour in its place. `textured` says to the weld (see
 * planes.js) that her texture coordinates go through it with her points.
 */
const TEX_MATS = {};
function texturedMaterials(kind) {
  if (TEX_MATS[kind]) return TEX_MATS[kind];
  const map = TEXTURES[kind] || null;
  const skin = new THREE.MeshPhongMaterial({ map, color: map ? 0xffffff : 0xa8a698, specular: 0x30353a, shininess: 22 });
  const blades = new THREE.MeshPhongMaterial({ map, color: map ? 0xffffff : 0x9a9890, specular: 0x30353a, shininess: 28, side: THREE.DoubleSide });
  for (const m of [skin, blades]) { m.userData.painted = true; m.userData.textured = !!map; }
  TEX_MATS[kind] = { skin, blades };
  return TEX_MATS[kind];
}

/**
 * How fast each thing that turns goes against her airscrews' own rate: a
 * rotodome goes round six times a minute, and a helicopter's rotors are
 * wound on at a quarter of an airscrew's pace -- they are long, and a
 * blade's tip goes nearly as fast as a propeller's. A Ka-27's lower rotor
 * turns the other way from her upper one, which is why she needs no tail rotor.
 */
const RATE = { dome: 0.012, rotor: 0.22, tail: 1.1, lower: -0.22, prop: 1 };

/** How far each kind's legs rise into her as they come up. */
const GEAR_UP = { wildcat: 1.1, f18: 1.2, e2d: 1.4, seafire: 1.3, firefly: 1.45, f35: 1.2, tenzan: 1.3, rafale: 1.3, nh90: 0.6 };
// (The A5M's and the B4Y's legs are fixed, in their spats: they have no `gear`.)

/**
 * One of the three, nose +z, wheels on y = 0, her length centred on her
 * origin. `opts.solidGlass` glazes her solid, for a model welded into one.
 * `userData.props` are her turning hubs; `userData.gear(u)` puts her legs
 * down (0) or up (1); `userData.dome` is the Hawkeye's rotodome;
 * `userData.parts` the moving parts in the form a flight model takes them
 * (see planes.js flightModels).
 */
export function navalAirModel(kind, opts = {}) {
  const g = geometries(kind);
  const M = materials();
  const meta = NAVAL_AIR[kind];
  const T = g.body.userData.textured ? texturedMaterials(kind) : null;
  const p = new THREE.Group();
  p.add(new THREE.Mesh(g.body, T ? T.skin : M.skin));
  if (g.glass) {
    const glass = new THREE.Mesh(g.glass, opts.solidGlass ? M.glassSolid : M.glass);
    glass.renderOrder = 2;
    p.add(glass);
  }
  p.userData.parts = [];
  if (BAYS[kind]) {
    p.add(new THREE.Mesh(BAYS[kind].well, BAYS[kind].wellMat));
    const doors = BAYS[kind].doors.map((d, i) => {
      const node = new THREE.Group();
      node.position.fromArray(d.at);
      node.add(new THREE.Mesh(d.geo, M.blades));
      p.add(node);
      // Swung down and right round past the vertical, clear of what drops.
      const open = -d.side * 1.75;
      p.userData.parts.push({ name: `bayDoor${i}`, node, axis: 'z', open });
      return [node, open];
    });
    p.userData.bay = (u) => { for (const [node, open] of doors) node.rotation.z = open * u; };
  }
  p.userData.props = meta.spins.map((s) => {
    const hub = new THREE.Group();
    hub.position.fromArray(s.hub);
    hub.add(new THREE.Mesh(g[s.name], g[s.name].userData.textured ? texturedMaterials(kind).blades : M.blades));
    p.add(hub);
    hub.userData.axis = s.axis;
    hub.userData.rate = RATE[s.name] ?? 1;
    p.userData.parts.push({ name: s.name, node: hub, axis: s.axis, open: 0, spin: true, rate: hub.userData.rate });
    if (s.name === 'dome') p.userData.dome = hub;
    return hub;
  });
  p.userData.prop = p.userData.props[0] || null;
  if (g.gear) {
    const legs = new THREE.Group();
    legs.add(new THREE.Mesh(g.gear, M.skin));
    p.add(legs);
    const up = GEAR_UP[kind] || 1;
    p.userData.parts.push({ name: 'gear', node: legs, axis: 'x', open: 0, gear: true, tuck: up });
    p.userData.gear = (u) => {
      const k = Math.max(0, Math.min(1, u));
      legs.position.y = up * k * k * (3 - 2 * k);
      legs.visible = k < 0.985;
    };
  } else p.userData.gear = () => {};
  // What she carries that leaves her -- the B4Y's torpedo -- each about its
  // own middle where it hangs, in her own paint. Whoever builds her says
  // which load it is and hangs it on her as a part (see planekit's b4y).
  p.userData.stores = {};
  for (const [name, at] of Object.entries(meta.stores || {})) {
    const s = new THREE.Group();
    s.position.fromArray(at);
    s.add(new THREE.Mesh(g[name], M.skin));
    p.add(s);
    p.userData.stores[name] = s;
  }
  // Turn whatever turns by `rate` radians of airscrew: each at its own pace.
  p.userData.turn = (rate) => {
    for (const h of p.userData.props) {
      const a = rate * h.userData.rate;
      if (h.userData.axis === 'y') h.rotation.y += a;
      else if (h.userData.axis === 'x') h.rotation.x += a;
      else h.rotation.z += a;
    }
  };
  for (const at of meta.guns) {
    const o = new THREE.Object3D();
    o.position.fromArray(at);
    o.userData.muzzle = 0.15;
    p.add(o);
  }
  p.userData.kind = kind;
  p.userData.span = meta.span;
  p.userData.length = meta.length;
  p.userData.sculpt = true;
  return p;
}
