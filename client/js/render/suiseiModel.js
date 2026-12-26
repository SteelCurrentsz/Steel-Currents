// The Yokosuka D4Y Suisei, as the game draws her.
//
// Made for the game in Blender (build/suisei/, 23 Dec 2026) off a scaled
// three-view and photographs of the machine in the Yushukan in Tokyo, and built
// the way the Val is (valModel.js): her body, her tail, each wing in two, her
// airscrew, her bomb doors, the bomb, the gunner's Type 92, her three legs with
// the wells they fold into, and the dive brakes ahead of her flaps, all in one
// painted skin. build/suisei-pack.mjs packs it.
//
// A carrier unit's in 1944: dark green over grey, scalloped along her nose,
// hinomaru above and below and on her sides, yellow inboard leading edges.
import * as THREE from '../../../vendor/three.module.js';
import { decodePiece, weldPieces, texturedMaterial, atlasTexture } from './sculptKit.js';
import { bombOf, fitBomb } from './bombModel.js';
import { loadOrdnance, meshOf } from './ordnanceKit.js';

// Fetched by loadSuisei() -- which loadShips (ships.js) waits on before a
// battle or the shipyard can want her -- and not imported with the game.
let PIECES = null, ATLAS = null, TEXTURE = null;
/** Her measurements -- hinges, guns, where she breaks -- once loadSuisei() is in. */
export let SUISEI = null;
let loading = null;

export function loadSuisei() {
  loading ||= Promise.all([import('./suiseiModel.data.js'), loadOrdnance(['ww2'])]).then(([m]) => {
    PIECES = m.SUISEI_PIECES;
    ATLAS = m.SUISEI_ATLAS;
    TEXTURE = m.SUISEI_TEXTURE;
    SUISEI = m.SUISEI_META;
  }, (e) => { loading = null; throw e; });
  return loading;
}

/** The pieces a Suisei can lose, and the parts of her that move. */
export const SUISEI_SEGS = ['body', 'tail', 'wingInL', 'wingInR', 'wingOutL', 'wingOutR'];
export const SUISEI_PARTS = ['prop', 'bayPort', 'bayStbd', 'store', 'gun', 'gearL', 'gearR', 'gearT'];
/** What is seen of her wheel wells, drawn only while her legs are out of them. */
export const SUISEI_WELLS = ['wellL', 'wellR'];

/**
 * The parts built in the level frame she was measured in, and turned up with
 * her: their own rotation is her tilt. The rest are built standing.
 */
const LEVEL = new Set(['prop', 'bayPort', 'bayStbd', 'store', 'gun']);

/** The rotation a part of her sits at before it moves: see LEVEL. */
export function suiseiRest(name, out = new THREE.Quaternion()) {
  if (LEVEL.has(name)) return out.setFromAxisAngle(new THREE.Vector3(1, 0, 0), -SUISEI.tilt);
  return out.identity();
}

/** Where each moving part's hinge is, in her own frame. */
export function suiseiHinge(name) {
  if (name === 'prop') return SUISEI.prop;
  const s = SUISEI[name];
  return s ? s.at : [0, 0, 0];
}

let GEOS = null;
/** Every piece of her, decoded once and shared by everything that draws her. */
export function suiseiGeometries() {
  if (GEOS) return GEOS;
  const raw = {};
  for (const [k, b64] of Object.entries(PIECES)) raw[k] = decodePiece(b64);
  // Her bomb is the game's bomb (see bombModel.js), where hers hung.
  raw.store = fitBomb(raw.store, bombOf('suisei'));
  // Drawn whole (on a deck), her inner panels carry their brakes; flown, the
  // brakes are parts of their own (see planes.js's suiseiFlightModel).
  raw.deckInL = weldPieces(raw.wingInL, raw.brakeL);
  raw.deckInR = weldPieces(raw.wingInR, raw.brakeR);
  GEOS = raw;
  return GEOS;
}

let MAT = null;
/** The one material every piece of every Suisei is drawn with. */
export function suiseiMaterial() {
  if (MAT) return MAT;
  MAT = texturedMaterial('suisei-skin', { map: atlasTexture(TEXTURE), ...ATLAS,
    shine: 'vSTag > 1.5 && vSTag < 2.5 ? 3.2 : (vSTag > 6.5 && vSTag < 7.5 ? 1.2 : 0.34)' });
  return MAT;
}

/** Which piece of her a point in her own frame belongs to. */
export function suiseiSegOf(x, y, z) {
  if (z < SUISEI.breaks.tail[2]) return 'tail';
  const ax = Math.abs(x);
  if (ax > Math.abs(SUISEI.breaks.wingOutR[0])) return x > 0 ? 'wingOutR' : 'wingOutL';
  if (ax > Math.abs(SUISEI.breaks.wingInR[0]) && y < SUISEI.breaks.wingInR[1] + 0.5) {
    return x > 0 ? 'wingInR' : 'wingInL';
  }
  return 'body';
}

/**
 * A whole Suisei as a scene-graph model, for a deck or anything else that
 * draws one aeroplane by herself.
 *
 * `opts.lod` draws her in the one coarse piece. Otherwise she is in her
 * pieces, with her airscrew on a hub (`userData.prop`), her legs on hinges
 * (`userData.gear(u)`, 0 down and locked, 1 up), her bomb doors
 * (`userData.bay(u)`, 0 shut, 1 open) and her bomb on the crutch
 * (`userData.store`).
 */
export function suiseiModel(opts = {}) {
  const geos = suiseiGeometries();
  const mat = suiseiMaterial();
  const p = new THREE.Group();
  p.userData.dynamic = true;
  p.userData.sculpt = true;
  if (opts.lod) {
    p.add(new THREE.Mesh(geos.lod, mat));
  } else {
    for (const k of SUISEI_SEGS) {
      const m = new THREE.Mesh(k === 'wingInL' ? geos.deckInL : k === 'wingInR' ? geos.deckInR : geos[k], mat);
      m.name = k;
      p.add(m);
    }
    const hinged = (name) => {
      const h = new THREE.Group();
      h.position.fromArray(suiseiHinge(name));
      const rest = new THREE.Group();
      suiseiRest(name, rest.quaternion);
      h.add(rest);
      const turn = new THREE.Group();
      rest.add(turn);
      const m = meshOf(geos[name], mat);
      m.name = name;
      turn.add(m);
      p.add(h);
      return { h, turn, m };
    };
    p.userData.prop = hinged('prop').turn;
    const doors = ['bayPort', 'bayStbd'].map((k) => ({ k, ...hinged(k) }));
    p.userData.bay = (u) => {
      const k = Math.max(0, Math.min(1, u));
      for (const d of doors) d.turn.rotation.z = SUISEI[d.k].open * k;
    };
    p.userData.store = hinged('store').h;
    const gun = hinged('gun');
    p.userData.gun = gun.turn;
    gun.turn.rotation.order = 'YXZ';
    const wells = SUISEI_WELLS.map((k) => {
      const m = new THREE.Mesh(geos[k], mat);
      m.name = k;
      p.add(m);
      return m;
    });
    const legs = [];
    for (const k of ['gearL', 'gearR', 'gearT']) {
      const spec = SUISEI[k];
      const { h, turn, m } = hinged(k);
      legs.push({ hinge: h, turn, spec, dir: new THREE.Vector3().fromArray(spec.dir).normalize() });
      m.userData.legFoot = { x: spec.at[0], z: spec.at[2], skin: spec.at[1], top: spec.at[1] };
    }
    p.userData.gear = (u) => {
      const k = Math.max(0, Math.min(1, u));
      const e = k * k * (3 - 2 * k);
      for (const w of wells) w.visible = k < 0.985;
      for (const { hinge, turn, spec, dir } of legs) {
        turn.quaternion.setFromAxisAngle(dir, spec.up * e);
        hinge.visible = k < 0.985;
      }
    };
  }
  for (const at of SUISEI.guns) {
    const o = new THREE.Object3D();
    o.position.fromArray(at);
    o.userData.muzzle = 0.15;
    p.add(o);
  }
  return p;
}
