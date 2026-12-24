// The Aichi D3A1 Val, as the game draws her.
//
// build/plane-remodel.mjs (KINDS.val) cuts mgg8's "Aichi D3A1 Type 99 Carrier
// Bomber -- AI-208" (CC0) into pieces: her body, her tail, each wing in two
// outboard of her spats, her airscrew, the gunner's Type 92, her 250 kg bomb
// on its trapeze and the dive brake under each outer wing, and packs the
// model's own pictures (the Akagi's ameiro grey-green, her hinomaru) into one
// atlas, which she wears. Her legs are fixed in their spats and go with her
// inner panels. The model hangs only the racks for her 60 kg wing bombs: the
// bombs are her 250 kg one (the game's bomb, see bombModel.js) drawn smaller.
import * as THREE from '../../../vendor/three.module.js';
import { decodePiece, weldPieces, texturedMaterial, atlasTexture } from './sculptKit.js';
import { bombOf, fitBomb } from './bombModel.js';
import { loadOrdnance, meshOf, roundJoined, roundOf } from './ordnanceKit.js';
import { foldTips } from './tipFold.js';

// Fetched by loadVal() -- which loadShips (ships.js) waits on before a battle
// or the shipyard can want her -- and not imported with the game.
let PIECES = null;
let ATLAS = null, TEXTURE = null;
/** Her measurements -- hinges, guns, where she breaks -- once loadVal() is in. */
export let VAL = null;
let loading = null;

export function loadVal() {
  loading ||= Promise.all([import('./valModel.data.js'), loadOrdnance(['ww2'])]).then(([m]) => {
    PIECES = m.VAL_PIECES;
    VAL = m.VAL_META;
    ATLAS = m.VAL_ATLAS || null;
    TEXTURE = m.VAL_TEXTURE || null;
  }, (e) => { loading = null; throw e; });
  return loading;
}

/** The pieces a Val can lose. Her legs are fixed and go with her inner panels. */
export const VAL_SEGS = ['body', 'tail', 'wingInL', 'wingInR', 'wingOutL', 'wingOutR'];

/**
 * The parts built in the level frame she was measured in, and turned up with
 * her: their own rotation is her tilt.
 */
const LEVEL = new Set(['prop', 'gun', 'store', 'bombL', 'bombR']);

let TILT_Q = null;
const tiltQ = () => (TILT_Q ||= new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(1, 0, 0), -VAL.tilt));

/** The rotation a part of her sits at before it moves: see LEVEL. */
export function valRest(name, out = new THREE.Quaternion()) {
  if (LEVEL.has(name)) return out.copy(tiltQ());
  return out.identity();
}

/** Where each moving part's hinge is, in her own frame. */
export function valHinge(name) {
  if (name === 'prop') return VAL.prop;
  const s = VAL[name];
  return s ? s.at : [0, 0, 0];
}

let GEOS = null;
/** Every piece of her, decoded once and shared by everything that draws her. */
export function valGeometries() {
  if (GEOS) return GEOS;
  const raw = {};
  for (const [k, b64] of Object.entries(PIECES)) raw[k] = decodePiece(b64);
  // Her bomb is the game's bomb where hers hung (written about its middle),
  // and each 60 kg bomb the same, drawn to its size.
  raw.store = fitBomb(raw.store, bombOf('val'));
  for (const k of ['bombL', 'bombR']) if (roundOf('jp60')) raw[k] = roundJoined('jp60', { size: VAL[k].len / roundOf('jp60').len });
  GEOS = { ...raw };
  // Drawn whole (on a deck), her outer panels carry their brakes; flown, the
  // brakes are parts of their own (see planes.js's valFlightModel).
  GEOS.deckOutL = weldPieces(raw.wingOutL, raw.brakeL);
  GEOS.deckOutR = weldPieces(raw.wingOutR, raw.brakeR);
  GEOS.lodOutL = weldPieces(raw.lodOutL, raw.brakeL);
  GEOS.lodOutR = weldPieces(raw.lodOutR, raw.brakeR);
  return GEOS;
}

let MAT = null;
/** The one material every piece of every Val is drawn with. */
export function valMaterial() {
  if (MAT) return MAT;
  MAT = texturedMaterial('val-skin', { map: atlasTexture(TEXTURE), ...ATLAS,
    shine: 'vSTag > 1.5 && vSTag < 2.5 ? 3.2 : 0.3' });
  return MAT;
}

/** Which piece of her a point in her own frame belongs to. */
export function valSegOf(x, y, z) {
  if (z < VAL.breaks.tail[2]) return 'tail';
  const ax = Math.abs(x);
  if (ax > Math.abs(VAL.breaks.wingOutR[0])) return x > 0 ? 'wingOutR' : 'wingOutL';
  if (ax > Math.abs(VAL.breaks.wingInR[0]) && y < VAL.breaks.wingInR[1] + 0.5) {
    return x > 0 ? 'wingInR' : 'wingInL';
  }
  return 'body';
}

/** Where her wingtips folded, out from her centreline: 10.9 m across with them up. */
const TIP_X = 5.45;

/**
 * A whole Val as a scene-graph model, for a deck or anything else that draws
 * one aeroplane by herself.
 *
 * `opts.lod` draws her coarse. Otherwise she is in her pieces, with her
 * airscrew on a hub (`userData.prop`) and the gunner's gun on its mounting
 * (`userData.gun`). Either way her 250 kg bomb is `userData.store` and her
 * 60 kg bombs `userData.wingStores`. Her wingtips fold, 1.7 m a
 * side, as hers did: `userData.fold(u)`, and `opts.folded` has them stood up.
 */
export function valModel(opts = {}) {
  const geos = valGeometries();
  const mat = valMaterial();
  const p = new THREE.Group();
  p.userData.dynamic = true;
  p.userData.sculpt = true;
  const hinged = (name) => {
    const h = new THREE.Group();
    h.position.fromArray(valHinge(name));
    const rest = new THREE.Group();
    valRest(name, rest.quaternion);
    h.add(rest);
    const turn = new THREE.Group();
    rest.add(turn);
    const m = meshOf(geos[name], mat);
    m.name = name;
    turn.add(m);
    p.add(h);
    return { h, turn, m };
  };
  const outer = [];
  if (opts.lod) {
    p.add(new THREE.Mesh(geos.lod, mat));
    for (const k of ['lodOutL', 'lodOutR']) { const m = new THREE.Mesh(geos[k], mat); p.add(m); outer.push(m); }
  } else {
    for (const k of VAL_SEGS) {
      const m = new THREE.Mesh(k === 'wingOutL' ? geos.deckOutL : k === 'wingOutR' ? geos.deckOutR : geos[k], mat);
      m.name = k;
      p.add(m);
      if (k === 'wingOutL' || k === 'wingOutR') outer.push(m);
    }
    p.userData.prop = hinged('prop').turn;
    const gun = hinged('gun');
    p.userData.gun = gun.turn;
    gun.turn.rotation.order = 'YXZ';
    gun.turn.rotation.x = 0.25;
  }
  p.userData.store = hinged('store').h;
  p.userData.wingStores = [hinged('bombL').h, hinged('bombR').h];
  foldTips(p, outer, TIP_X);
  if (opts.folded) p.userData.fold(1);
  for (const at of VAL.guns) {
    const o = new THREE.Object3D();
    o.position.fromArray(at);
    o.userData.muzzle = 0.15;
    p.add(o);
  }
  return p;
}
