// The F4U Corsair, as the game draws her.
//
// build/plane-remodel.mjs (KINDS.corsair) cuts the owner's model -- KojfDiscord's
// F4U-1C, none of its pictures used -- into her pieces: her body, her tail,
// each wing in two at the fold, her airscrew and her own three legs, swung
// down off where the model stows them, every point tagged with what it is,
// the structure inside her laid in. This decodes them and paints her in the
// shader, off the point in her own frame: Glossy Sea Blue all over, as the
// British Pacific Fleet's Corsairs were in 1945, with the Fleet's blue and
// white roundels on her wings and her sides (white bars either side of the
// ones on her fuselage), where her meta's `marks` put them.
import * as THREE from '../../../vendor/three.module.js';
import { decodePiece, weldPieces, paintedMaterial, USN, handOver } from './sculptKit.js';

// Fetched by loadCorsair() -- which loadShips (ships.js) waits on before a
// battle or the shipyard can want her -- and not imported with the game.
let PIECES = null;
/** Her measurements -- hinges, guns, where she breaks -- once loadCorsair() is in. */
export let CORSAIR = null;
let loading = null;

export function loadCorsair() {
  loading ||= import('./corsairModel.data.js').then((m) => {
    PIECES = m.CORSAIR_PIECES;
    CORSAIR = m.CORSAIR_META;
  }, (e) => { loading = null; throw e; });
  return loading;
}

/** The pieces a Corsair can lose, and the parts of her that move. */
export const CORSAIR_SEGS = ['body', 'tail', 'wingInL', 'wingInR', 'wingOutL', 'wingOutR'];
export const CORSAIR_PARTS = ['prop', 'gearL', 'gearR', 'gearT'];

/** Every part of her that moves is built level and turned up with her. */
let TILT_Q = null;
const tiltQ = () => (TILT_Q ||= new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(1, 0, 0), -CORSAIR.tilt));

/** The rotation a part of her sits at before it moves. */
export function corsairRest(name, out = new THREE.Quaternion()) {
  return CORSAIR_PARTS.includes(name) ? out.copy(tiltQ()) : out.identity();
}

/** Where each moving part's hinge is, in her own frame. */
export function corsairHinge(name) {
  if (name === 'prop') return CORSAIR.prop;
  const s = CORSAIR[name];
  return s ? s.at : [0, 0, 0];
}

const AXIS = new THREE.Vector3();
let GEOS = null;
/** Every piece of her, decoded once and shared by everything that draws her. */
export function corsairGeometries() {
  if (GEOS) return GEOS;
  GEOS = {};
  for (const [k, b64] of Object.entries(PIECES)) GEOS[k] = decodePiece(b64);
  // The light on her port wing, which the cutter left with her body.
  handOver(GEOS, 'body', 'wingOutR', (x) => x > 3.1);
  GEOS.lodDown = weldPieces(GEOS.lod, GEOS.lodGear);
  return GEOS;
}

const f = (v) => v.toFixed(5);
// The paint is laid out in the level frame she was measured in -- see
// build/plane-remodel.mjs -- so her points are turned back down before
// anything is read off them. Her moving parts are written about their own
// hinges and are painted by what they are, not where.
const GSB = 'vec3(0.0137, 0.0232, 0.0467)';
const RBLUE = 'vec3(0.0103, 0.0232, 0.1329)';
const paint = () => /* glsl */`
// A BPF roundel of radius r at p: 2 its blue, 1 its white middle; with
// \`bars\`, the white bar either side of it, edged in its blue.
float bpf(vec2 p, float r, bool bars) {
  float d = length(p);
  if (d < r * 0.42) return 1.0;
  if (d < r) return 2.0;
  if (bars) {
    float o = r * 0.12;
    if (abs(p.x) < r * 2.0 && abs(p.y) < r * 0.3) return 1.0;
    if (abs(p.x) < r * 2.0 + o && abs(p.y) < r * 0.3 + o) return 2.0;
  }
  return 0.0;
}
vec3 f4uPaint(float tag, vec3 q, vec3 n0) {
  float c = ${f(Math.cos(CORSAIR.tilt))}, s = ${f(Math.sin(CORSAIR.tilt))};
  float y = q.y + ${f(CORSAIR.ground)};
  float z = q.z - ${f(CORSAIR.dz)};
  vec3 p = vec3(q.x, y * c - z * s, y * s + z * c);
  vec3 n = vec3(n0.x, n0.y * c - n0.z * s, n0.y * s + n0.z * c);
  float ax = abs(p.x);
  // The blades, black, with yellow tips.
  if (tag > 9.5 && tag < 10.5) return ${USN.TIP};
  if (tag > 2.5 && tag < 4.5) return ${USN.BLADE};
  // Her cockpit, inside: interior green.
  if (tag > 10.5 && tag < 11.5) return ${USN.CAVE};
  // Her tyres, laid round each wheel's middle (her legs are drawn about
  // their pivots; see CORSAIR.wheels).
  if (tag > 4.5 && tag < 6.5) {
${(CORSAIR.wheels || []).map(([c, [hub, out, w]]) => `    { vec3 d = q - vec3(${c.map(f).join(', ')}); float r = length(d.yz);
      if (abs(d.x) < ${f(w)} && r < ${f(out)} && (tag > 5.5 || abs(n0.x) > 0.8)) return r > ${f(hub)} ? ${USN.TYRE} : ${USN.METAL}; }`).join('\n')}
  }
  // Her legs, their doors and her wells: sea blue, as the rest of her.
  if ((tag > 4.5 && tag < 5.5) || (tag > 7.5 && tag < 8.5)) return ${GSB};
  if (tag > 5.5 && tag < 6.5) return ${USN.TYRE};
  if (tag > 6.5 && tag < 7.5) return ${USN.METAL};
  if (tag > 0.5 && tag < 1.5) return ${USN.ENGINE};
  if (tag > 1.5 && tag < 2.5) return ${USN.GLASS};
  vec3 col = ${GSB};
  float k = 0.0;
  if (tag > 8.5 && tag < 9.5) {
    // Her roundels on top of both wings and under both.
    if (abs(p.z - ${f(CORSAIR.marks.wing[1])}) < 1.0) k = bpf(vec2(ax - ${f(CORSAIR.marks.wing[0])}, p.z - ${f(CORSAIR.marks.wing[1])}), ${f(CORSAIR.marks.wing[2])}, false);
  } else if (tag < 0.5) {
    // And on each side of her, abaft the cockpit, with its bars.
    if (abs(n.x) > 0.3 && ax < 0.8) k = bpf(vec2(p.z - ${f(CORSAIR.marks.side[0])}, p.y - ${f(CORSAIR.marks.side[1])}), ${f(CORSAIR.marks.side[2])}, true);
  }
  if (k > 1.5) col = ${RBLUE}; else if (k > 0.5) col = ${USN.STAR};
  return col;
}
`;

let MAT = null;
/** The one material every piece of every Corsair is drawn with. */
export function corsairMaterial() {
  if (MAT) return MAT;
  MAT = paintedMaterial('corsair-paint', 'f4uPaint', paint(),
    'vSTag > 1.5 && vSTag < 2.5 ? 3.2 : (vSTag > 6.5 && vSTag < 7.5 ? 1.4 : 0.8)');
  return MAT;
}

/** Which piece of her a point in her own frame belongs to. */
export function corsairSegOf(x, y, z) {
  if (z < CORSAIR.breaks.tail[2]) return 'tail';
  const ax = Math.abs(x);
  if (ax > Math.abs(CORSAIR.breaks.wingOutR[0])) return x > 0 ? 'wingOutR' : 'wingOutL';
  if (ax > Math.abs(CORSAIR.breaks.wingInR[0]) && y < CORSAIR.breaks.wingInR[1] + 0.5) {
    return x > 0 ? 'wingInR' : 'wingInL';
  }
  return 'body';
}

/**
 * How an outer panel lies folded: swung up about its hinge, along her chord
 * on the top of her wing, over past upright toward her canopy.
 */
function foldQ(side) {
  return new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(0, 0, 1), side * 2.0);
}

function foldable(p, geo, mat, spec, side) {
  const at = new THREE.Vector3().fromArray(spec.at);
  const hinge = new THREE.Group();
  hinge.position.copy(at);
  const swing = new THREE.Group();
  hinge.add(swing);
  const m = new THREE.Mesh(geo, mat);
  m.position.copy(at).negate();
  swing.add(m);
  p.add(hinge);
  return { swing, q: foldQ(side), slide: -side * 0.36, mesh: m };
}

/**
 * A whole Corsair as a scene-graph model, for a deck or anything else that
 * draws one aeroplane by herself.
 *
 * `opts.lod` draws her coarse, legs down. Otherwise she is in her pieces, with
 * her airscrew on a hub (`userData.prop`) and her legs on hinges
 * (`userData.gear(u)`, 0 down and locked, 1 up). Either way her outer panels
 * fold (`userData.fold(u)`), and `opts.folded` puts her down with them folded.
 */
export function corsairModel(opts = {}) {
  const geos = corsairGeometries();
  const mat = corsairMaterial();
  const p = new THREE.Group();
  p.userData.dynamic = true;
  p.userData.sculpt = true;
  let outer;
  if (opts.lod) {
    p.add(new THREE.Mesh(geos.lodDown, mat));
    outer = [foldable(p, geos.lodOutL, mat, CORSAIR.foldL, -1), foldable(p, geos.lodOutR, mat, CORSAIR.foldR, 1)];
  } else {
    for (const k of CORSAIR_SEGS) {
      if (k === 'wingOutL' || k === 'wingOutR') continue;
      const m = new THREE.Mesh(geos[k], mat);
      m.name = k;
      p.add(m);
    }
    outer = [foldable(p, geos.wingOutL, mat, CORSAIR.foldL, -1), foldable(p, geos.wingOutR, mat, CORSAIR.foldR, 1)];
    outer[0].mesh.name = 'wingOutL';
    outer[1].mesh.name = 'wingOutR';
    const hinged = (name) => {
      const h = new THREE.Group();
      h.position.fromArray(corsairHinge(name));
      const rest = new THREE.Group();
      corsairRest(name, rest.quaternion);
      h.add(rest);
      const turn = new THREE.Group();
      rest.add(turn);
      const m = new THREE.Mesh(geos[name], mat);
      m.name = name;
      turn.add(m);
      p.add(h);
      return { h, turn, m };
    };
    p.userData.prop = hinged('prop').turn;
    const legs = [];
    for (const k of ['gearL', 'gearR', 'gearT']) {
      const spec = CORSAIR[k];
      const { h, turn, m } = hinged(k);
      legs.push({ hinge: h, turn, spec });
      m.userData.legFoot = { x: spec.at[0], z: spec.at[2], skin: spec.at[1], top: spec.at[1] };
    }
    p.userData.gear = (u) => {
      const k = Math.max(0, Math.min(1, u));
      const e = k * k * (3 - 2 * k);
      for (const { hinge, turn, spec } of legs) {
        if (Array.isArray(spec.axis)) turn.quaternion.setFromAxisAngle(AXIS.fromArray(spec.axis).normalize(), spec.up * e);
        else turn.rotation.set(spec.up * e, 0, 0);
        hinge.position.fromArray(spec.at);
        hinge.position.y += (spec.tuck || 0) * e;
        // Her own legs fold into her wing, their doors closing her wells.
        hinge.visible = k < 0.985 || !!spec.stow;
      }
    };
  }
  p.userData.fold = (u) => {
    const k = Math.max(0, Math.min(1, u));
    const e = k * k * (3 - 2 * k);
    // Up on her hinges' links, in over her inner panels: 5 m high and narrow
    // enough for the Illustrious's lifts.
    for (const o of outer) { o.swing.quaternion.identity().slerp(o.q, e); o.swing.position.x = o.slide * e; }
    p.userData.folded = k > 0.5;
  };
  p.userData.fold(opts.folded ? 1 : 0);
  for (const at of CORSAIR.guns) {
    const o = new THREE.Object3D();
    o.position.fromArray(at);
    o.userData.muzzle = 0.15;
    p.add(o);
  }
  return p;
}
