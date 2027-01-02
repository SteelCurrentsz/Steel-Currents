// The carrier aeroplanes made for the game in Blender with one kit
// (build/airkit/, 23 Dec 2026), to the standard of the Suisei: every one of
// them in her pieces, each part that moves on its own hinge, one painted skin.
//
// What a kind is made of is data: her pieces, her skin and her measurements
// (`KIT[kind]`), written by build/airkit-pack.mjs. `KIT[kind].parts` lists what
// moves and how: airscrew, doors, what she drops, the gunner's gun, her legs
// and the wells they leave, her air brakes, and her crew (drawn in the air).
import * as THREE from '../../../vendor/three.module.js';
import { decodePiece, weldPieces, texturedMaterial, atlasTexture } from './sculptKit.js';
import { bombOf, fitBomb } from './bombModel.js';
import { foldTips } from './tipFold.js';
import { loadOrdnance, meshOf, paintFor, paintOf } from './ordnanceKit.js';

// Fetched by loadKitPlanes() -- which loadShips (ships.js) waits on before a
// battle or the shipyard can want them -- and not imported with the game.
const SOURCES = {
  b5n: () => import('./b5nKit.data.js'),
  tenzan: () => import('./tenzanKit.data.js'),
  wildcat: () => import('./wildcatKit.data.js'),
  avenger: () => import('./avengerKit.data.js'),
  a5m: () => import('./a5mKit.data.js'),
  b4y: () => import('./b4yKit.data.js'),
  seafire: () => import('./seafireKit.data.js'),
  firefly: () => import('./fireflyKit.data.js'),
  d373: () => import('./d373Kit.data.js'),
  ln401: () => import('./ln401Kit.data.js'),
  re2001: () => import('./re2001Kit.data.js'),
  pl7: () => import('./pl7Kit.data.js'),
  mitchell: () => import('./mitchellKit.data.js'),
  // The carriers' first eight, that were other people's models till then (27 Dec 2026).
  zero: () => import('./zeroKit.data.js'),
  hellcat: () => import('./hellcatKit.data.js'),
  corsair: () => import('./corsairKit.data.js'),
  dauntless: () => import('./dauntlessKit.data.js'),
  devastator: () => import('./devastatorKit.data.js'),
  val: () => import('./valKit.data.js'),
  bf109: () => import('./bf109Kit.data.js'),
  ju87: () => import('./ju87Kit.data.js'),
  // The seaplanes the ships carry (23 Dec 2026).
  arado: () => import('./aradoKit.data.js'),
  kingfisher: () => import('./kingfisherKit.data.js'),
  besson: () => import('./bessonKit.data.js'),
  loire: () => import('./loireKit.data.js'),
  walrus: () => import('./walrusKit.data.js'),
  kor1: () => import('./kor1Kit.data.js'),
  ro43: () => import('./ro43Kit.data.js'),
  cxiw: () => import('./cxiwKit.data.js'),
  jake: () => import('./jakeKit.data.js'),
  // The modern ones: jets, the Hawkeye and the helicopters (Dec 2026).
  f18: () => import('./f18Kit.data.js'),
  f35: () => import('./f35Kit.data.js'),
  e2d: () => import('./e2dKit.data.js'),
  rafale: () => import('./rafaleKit.data.js'),
  su33: () => import('./su33Kit.data.js'),
  mig29k: () => import('./mig29kKit.data.js'),
  su25: () => import('./su25Kit.data.js'),
  sh60: () => import('./sh60Kit.data.js'),
  nh90: () => import('./nh90Kit.data.js'),
  ka27: () => import('./ka27Kit.data.js'),
  ka52: () => import('./ka52Kit.data.js'),
};
const DATA = {};
/** Types that are one airframe with another: both Re.2001s, and the Stuka with her bombs (C) or her torpedo (D). */
const SAME = { re2001g: 're2001', ju87c: 'ju87', ju87d: 'ju87' };
export const kitOf = (key) => SAME[key] || key;
/** How far out the wingtips fold on those whose panels do not (see tipFold.js). */
const TIPS = { zero: 5.5, val: 5.45 };
/** Each kind's measurements -- hinges, guns, where she breaks -- once loadKitPlanes() is in. */
export const KIT = {};
export const KIT_KINDS = Object.keys(SOURCES);
let loading = null;

const load = (kinds) => Promise.all(kinds.map((k) => SOURCES[k]().then((m) => {
  DATA[k] = { pieces: m.PIECES, texture: m.TEXTURE };
  KIT[k] = m.META;
})));
/** Every one of them, or only the `kinds` a tool asks for. Her bombs first: they are fitted to her as she is unpacked. */
export function loadKitPlanes(kinds = null) {
  if (kinds) return loadOrdnance(['ww2']).then(() => load(kinds));
  loading ||= loadOrdnance(['ww2']).then(() => load(KIT_KINDS)).catch((e) => { loading = null; throw e; });
  return loading;
}

/** Whether they can be built now, without waiting for anything. */
export function kitReady() { return KIT_KINDS.every((k) => !!KIT[k]); }

/** The pieces she can lose. */
export const KIT_SEGS = ['body', 'tail', 'wingInL', 'wingInR', 'wingOutL', 'wingOutR'];

const X = new THREE.Vector3(1, 0, 0), Z = new THREE.Vector3(0, 0, 1);
/** The rotation a part of her sits at before it moves: those made level are turned up with her. */
export function kitRest(kind, spec, out = new THREE.Quaternion()) {
  return spec && spec.level ? out.setFromAxisAngle(X, -KIT[kind].tilt) : out.identity();
}
/** One of her moving parts, by name. */
export function kitPart(kind, name) { return KIT[kind].parts.find((q) => q.name === name) || null; }

const GEOS = {};
/** Every piece of her, decoded once and shared by everything that draws her. */
export function kitGeometries(kind) {
  if (GEOS[kind]) return GEOS[kind];
  const raw = {};
  for (const [k, v] of Object.entries(DATA[kind].pieces)) raw[k] = decodePiece(v);
  // Her bombs are the game's own of her navy's (see bombModel.js), where hers hung.
  for (const q of KIT[kind].parts) if (q.bomb) raw[q.name] = fitBomb(raw[q.name], bombOf(kind, !!q.wing));
  GEOS[kind] = raw;
  return raw;
}

const DECK = {};
/** Her pieces as she stands on a deck: her air brakes shut and welded to what carries them. */
function deckGeometries(kind) {
  if (DECK[kind]) return DECK[kind];
  const g = kitGeometries(kind);
  const out = {};
  for (const k of kitSegs(kind)) {
    const on = KIT[kind].parts.filter((q) => q.kind === 'brake' && q.seg === k)
      .map((q) => g[q.name].clone().translate(q.at[0], q.at[1], q.at[2]));
    out[k] = on.length ? weldPieces(g[k], ...on) : g[k];
  }
  DECK[kind] = out;
  return out;
}

const COARSE = {};
/** Her coarse self standing on her wheels: her body, her legs and her airscrews still. */
function coarse(kind) {
  const g = kitGeometries(kind);
  const more = Object.keys(g).filter((k) => k === 'lodGear' || k.startsWith('lod_'));
  COARSE[kind] ||= more.length ? weldPieces(g.lod, ...more.map((k) => g[k])) : g.lod;
  return COARSE[kind];
}

/** The pieces this kind is made in: a helicopter has no wing to lose. */
export const kitSegs = (kind) => KIT_SEGS.filter((k) => !!kitGeometries(kind)[k]);

const MATS = {};
/** The one material every piece of a kind is drawn with. */
export function kitMaterial(kind) {
  MATS[kind] ||= texturedMaterial(`kit-${kind}`, {
    map: atlasTexture(DATA[kind].texture), tiles: [[0, 0, 1, 1]], flat: [], colours: {},
    shine: 'vSTag > 1.5 && vSTag < 2.5 ? 3.2 : (vSTag > 6.5 && vSTag < 7.5 ? 1.2 : 0.34)',
  });
  // Not a ship's paint: a dark ship lifted light keeps her aircraft as they are.
  MATS[kind].userData.ownPaint = true;
  return MATS[kind];
}

const SEGOF = {};
/** Which piece of her a point in her own frame belongs to. */
export function kitSegOf(kind) {
  if (SEGOF[kind]) return SEGOF[kind];
  const b = KIT[kind].breaks;
  const winged = !!DATA[kind].pieces.wingInR;
  const f = (x, y, z) => {
    if (z < b.tail[2]) return 'tail';
    if (!winged) return 'body';
    const ax = Math.abs(x);
    if (ax > b.wingOutR[0]) return x > 0 ? 'wingOutR' : 'wingOutL';
    if (ax > b.wingInR[0] && y < b.wingInR[1] + KIT[kind].reach) return x > 0 ? 'wingInR' : 'wingInL';
    return 'body';
  };
  f.breaks = b;
  SEGOF[kind] = f;
  return f;
}

/** The loads she can carry, the first the one she is drawn with unless told. */
export function kitLoads(kind) {
  const q = KIT[kind].parts.find((s) => s.loads);
  return q ? q.loads : [];
}

/**
 * Which of her loads she has under her: the one she went out with (`load`),
 * or, when nobody has said, what her job wants -- bombs to dive or to bomb
 * from the level, a fish to go in low. Null for a type with one load.
 */
export function kitLoadFor(kind, role, load = null) {
  const K = KIT[kitOf(kind)];
  const q = K && K.parts.find((s) => s.loads);
  if (!q || (load && q.loads.includes(load))) return load;
  const want = role === 'torpedo' ? 'torpedo' : 'bombs';
  return q.loads.includes(want) ? want : q.loads[0];
}

const ease = (u) => { const k = Math.max(0, Math.min(1, u)); return k * k * (3 - 2 * k); };

const STILL = {};
/**
 * All of her that stands still, welded into one mesh: a scout on her catapult
 * is there the whole battle, and is two things to draw and not twenty. Her
 * coarser copies for afar are made off it like any big mesh's (see lod.js).
 */
function stillGeometry(kind, load, store) {
  const key = `${kind} ${store ? load || '' : '-'}`;
  if (STILL[key]) return STILL[key];
  const deck = deckGeometries(kind), g = kitGeometries(kind);
  const on = kitSegs(kind).map((k) => deck[k]);
  const m = new THREE.Matrix4(), at = new THREE.Vector3(), q4 = new THREE.Quaternion(), one = new THREE.Vector3(1, 1, 1);
  for (const q of KIT[kind].parts) {
    if (q.kind === 'prop' || q.kind === 'brake') continue;
    if (q.kind === 'store' && (q.bomb || !store || (q.load && q.load !== load))) continue;   // bombs: stillBombs
    if (q.kind === 'well') { on.push(g[q.name]); continue; }
    on.push(g[q.name].clone().applyMatrix4(m.compose(at.fromArray(q.at), kitRest(kind, q, q4), one)));
  }
  STILL[key] = weldPieces(...on);
  return STILL[key];
}

/** The bombs of one standing still, welded into one mesh in their own paint. */
function stillBombs(kind, load) {
  const key = `${kind} ${load || ''} bombs`;
  if (key in STILL) return STILL[key];
  const g = kitGeometries(kind), m = new THREE.Matrix4(), at = new THREE.Vector3(), q4 = new THREE.Quaternion(), one = new THREE.Vector3(1, 1, 1);
  const list = KIT[kind].parts.filter((q) => q.bomb && g[q.name].userData.round && (!q.load || q.load === load));
  if (!list.length) return (STILL[key] = null);
  const pos = [], nor = [], uv = [], idx = [], id = bombOf(kind);
  for (const q of list) {
    const b = g[q.name], P = b.attributes.position, N = b.attributes.normal, U = b.attributes.uv, base = pos.length / 3, seen = new Map();
    m.compose(at.fromArray(q.at), kitRest(kind, q, q4), one);
    const p = new THREE.Vector3(), [a, n] = b.userData.cuts[1];
    for (let i = a; i < a + n; i++) {
      const v = b.index.getX(i);
      let k = seen.get(v);
      if (k === undefined) {
        seen.set(v, k = base + seen.size);
        p.fromBufferAttribute(P, v).applyMatrix4(m); pos.push(p.x, p.y, p.z);
        p.fromBufferAttribute(N, v).applyQuaternion(q4); nor.push(p.x, p.y, p.z);
        uv.push(U.getX(v), U.getY(v));
      }
      idx.push(k);
    }
  }
  const out = new THREE.BufferGeometry();
  out.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3));
  out.setAttribute('normal', new THREE.Float32BufferAttribute(nor, 3));
  out.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2));
  out.setIndex(idx);
  out.computeBoundingSphere();
  return (STILL[key] = { geo: out, mat: paintOf(id) });
}

/**
 * One of them whole as a scene-graph model, for a deck or anything else that
 * draws one aeroplane by herself.
 *
 * `opts.lod` draws her coarse. Otherwise she is in her pieces, with her
 * airscrew on a hub (`userData.prop`, and `userData.props` for them all), her
 * legs on hinges (`userData.gear(u)`, 0 down and locked, 1 up), her bay doors
 * (`userData.bay(u)`), her air brakes (`userData.brake(u)`, 1 out), what she
 * drops (`userData.store`, `opts.load` which) and the gunner's gun
 * (`userData.gun`). A kind that folds does (`userData.fold(u)`), and
 * `opts.folded` puts her down so.
 *
 * `opts.still` is her as she sits on a catapult: her airscrew turns and
 * nothing else of her moves.
 */
export function kitModel(kind, opts = {}) {
  const K = KIT[kind];
  const geos = kitGeometries(kind);
  const mat = kitMaterial(kind);
  const p = new THREE.Group();
  p.userData.dynamic = true;
  p.userData.sculpt = true;
  p.userData.kind = kind;
  p.userData.span = K.span;
  const mesh = (geo, name, to = p) => { const m = meshOf(geo, mat); m.name = name; to.add(m); return m; };
  const swings = [], flips = [];      // flips: tailplanes and rotor blades that fold with her wings
  // An outer panel hangs on its fold, and swings back or up about it.
  const outer = (geo, name, side) => {
    const F = K.fold;
    if (!F) return mesh(geo, name);
    const at = new THREE.Vector3(side * F.at[0], F.at[1], F.at[2]);
    const swing = new THREE.Group();
    swing.position.copy(at);
    p.add(swing);
    mesh(geo, name, swing).position.copy(at).negate();
    // The other side's is the same turn seen in a mirror.
    swings.push({ swing, axis: new THREE.Vector3(F.axis[0], side * F.axis[1], side * F.axis[2]).normalize(), up: (side < 0 && F.upL) || F.up });
    return swing;
  };
  if (opts.lod) {
    mesh(coarse(kind), 'lod');
    if (K.fold) { outer(geos.lodOutL, 'wingOutL', -1); outer(geos.lodOutR, 'wingOutR', 1); }
  } else if (opts.still) {
    mesh(stillGeometry(kind, opts.load || kitLoads(kind)[0], opts.store !== false), 'body');
    const bombs = opts.store !== false && stillBombs(kind, opts.load || kitLoads(kind)[0]);
    if (bombs) { const m = new THREE.Mesh(bombs.geo, bombs.mat); m.name = 'bombs'; p.add(m); }
    p.userData.props = K.parts.filter((q) => q.kind === 'prop').map((q) => {
      const h = new THREE.Group();
      h.position.fromArray(q.at);
      kitRest(kind, q, h.quaternion);
      const hub = new THREE.Group();
      h.add(hub);
      mesh(geos[q.name], q.name, hub);
      p.add(h);
      return hub;
    });
    p.userData.prop = p.userData.props[0];
    p.userData.gear = () => {};
  } else {
    const deck = opts.brakes ? geos : deckGeometries(kind);
    for (const k of kitSegs(kind)) if (!k.startsWith('wingOut')) mesh(deck[k], k);
    if (deck.wingOutL) { outer(deck.wingOutL, 'wingOutL', -1); outer(deck.wingOutR, 'wingOutR', 1); }
    // What lies in a panel that folds goes with it.
    const panel = { wingOutL: 0, wingOutR: 1 };
    const hinged = (q) => {
      const h = new THREE.Group();
      h.position.fromArray(q.at);
      const rest = new THREE.Group();
      kitRest(kind, q, rest.quaternion);
      h.add(rest);
      const turn = new THREE.Group();
      rest.add(turn);
      mesh(geos[q.name], q.name, turn);
      const s = K.fold && q.seg in panel ? swings[panel[q.seg]].swing : null;
      if (s) h.position.sub(s.position);
      (s || p).add(h);
      return { h, turn, q, axis: q.axis ? new THREE.Vector3().fromArray(q.axis) : null };
    };
    const onPanel = (q) => {
      if (!K.fold || !(q.seg in panel)) return mesh(geos[q.name], q.name);
      const s = swings[panel[q.seg]].swing, m = mesh(geos[q.name], q.name, s);
      m.position.copy(s.position).negate();
      return m;
    };
    const load = opts.load || kitLoads(kind)[0];
    const legs = [], wells = [], doors = [], brakes = [];
    p.userData.props = [];
    for (const q of K.parts) {
      if (q.kind === 'prop') {
        const { turn, axis } = hinged(q);
        turn.userData.axis = axis;      // null: about her own length, as an airscrew goes
        turn.userData.rate = q.rate ?? 1;
        if (q.name === 'rotorD') p.userData.dome = turn;
        p.userData.props.push(turn);
      }
      else if (q.kind === 'door') doors.push(hinged(q));
      else if (q.kind === 'brake') { if (opts.brakes) brakes.push(hinged(q)); }
      else if (q.kind === 'flip') flips.push(hinged(q));
      else if (q.kind === 'gear') {
        const l = hinged(q);
        legs.push(l);
        if (!q.stay) l.turn.children[0].userData.legFoot = { x: q.at[0], z: q.at[2], skin: q.at[1], top: q.at[1] };
      } else if (q.kind === 'well') wells.push(onPanel(q));
      else if (q.kind === 'gun') {
        p.userData.gun = hinged(q).turn;
        p.userData.gun.rotation.order = 'YXZ';
      } else if (q.kind === 'store' && opts.store !== false && (!q.load || q.load === load)) {
        const d = hinged(q), { h } = d;
        if (q.open) doors.push(d);      // on a yoke that swings it clear of her airscrew
        if (!p.userData.store) p.userData.store = h;
        (p.userData.stores ||= []).push(h);
      }
    }
    p.userData.prop = p.userData.props[0];
    // Wound on by `a` radians of airscrew, each at its own pace: rotors, and a rotodome, go slower.
    p.userData.turn = (a) => { for (const h of p.userData.props) h.rotateOnAxis(h.userData.axis || Z, a * h.userData.rate); };
    if (doors.length) p.userData.bay = (u) => { for (const d of doors) d.turn.quaternion.setFromAxisAngle(d.axis, d.q.open * Math.max(0, Math.min(1, u))); };
    p.userData.brake = (u) => { for (const d of brakes) d.turn.quaternion.setFromAxisAngle(d.axis, d.q.open * ease(u)); };
    p.userData.gear = (u) => {
      const e = ease(u);
      for (const w of wells) w.visible = u < 0.985;
      for (const { h, turn, q, axis } of legs) {
        turn.quaternion.setFromAxisAngle(axis, q.up * e);
        h.position.set(q.at[0] + (q.slide || 0) * e, q.at[1] + (q.tuck || 0) * e, q.at[2]);
        h.visible = !!q.stow || u < 0.985;
      }
    };
  }
  // Where something hung at `x` across her goes: on the panel that folds, or on her.
  p.userData.panelAt = (x) => (K.fold && swings.length && Math.abs(x) > K.fold.at[0] ? swings[x < 0 ? 0 : 1].swing : p);
  if (K.fold && !opts.still) {
    p.userData.fold = (u) => {
      for (const s of swings) s.swing.quaternion.setFromAxisAngle(s.axis, s.up * ease(u));
      for (const d of flips) d.turn.quaternion.setFromAxisAngle(d.axis, d.q.open * ease(u));
      p.userData.folded = u > 0.5;
    };
    p.userData.fold(opts.folded ? 1 : 0);
  } else if (TIPS[kind] && !opts.still) {
    foldTips(p, p.children.filter((m) => m.name === 'lod' || m.name.startsWith('wingOut')), TIPS[kind]);
    p.userData.fold(opts.folded ? 1 : 0);
  }
  for (const at of K.guns) {
    const o = new THREE.Object3D();
    o.position.fromArray(at);
    o.userData.muzzle = 0.15;
    p.add(o);
  }
  return p;
}

/**
 * Her moving parts as planes.js's flights draw them. `disc(geo, R)` gives an
 * airscrew the faint ring a turning one is.
 */
export function kitFlightParts(kind, disc, discMat) {
  const geos = kitGeometries(kind);
  const mat = kitMaterial(kind);
  const parts = [];
  for (const q of KIT[kind].parts) {
    const s = {
      name: q.name, axis: 'z', open: 0, at: new THREE.Vector3().fromArray(q.at), rot: kitRest(kind, q), geo: geos[q.name], mats: [paintFor(geos[q.name], mat)],
    };
    if (q.axis) s.axisV = new THREE.Vector3().fromArray(q.axis).normalize();
    // A rotor's blades are seen going round: only an airscrew smears into a disc.
    if (q.kind === 'prop') Object.assign(s, { spin: true, rate: q.rate ?? 1, far: geos[`lod_${q.name}`] || null }, q.name.startsWith('prop') ? { geo: disc(s.geo, q.R), mats: [mat, discMat] } : {});
    else if (q.kind === 'door') s.open = q.open;
    else if (q.kind === 'store') {
      // Rockets go one by one with the shells that take them over; the rest falls.
      Object.assign(s, { open: q.open || 0, seg: q.seg || 'body', ...(q.load ? { load: q.load, loads: q.loads || kitLoads(kind) } : {}) }, q.load === 'rockets' ? { fired: true } : { fall: true });
    }
    else if (q.kind === 'gun') Object.assign(s, { axis: 'y', turret: true });
    else if (q.kind === 'gear') Object.assign(s, { open: q.up, gear: true, stay: !!q.stay, stow: !!q.stow, tuck: q.tuck || 0, slide: q.slide || 0 });
    else if (q.kind === 'well') Object.assign(s, { at: new THREE.Vector3(), rot: new THREE.Quaternion(), seg: q.seg, well: true, gear: true });
    else if (q.kind === 'flip') Object.assign(s, { open: 0, seg: q.seg, brake: true, always: true });
    else if (q.kind === 'brake') Object.assign(s, { open: q.open, seg: q.seg, brake: true, always: true });
    parts.push(s);
  }
  // Her crew, where they sit in the open: in the air, not on the deck.
  if (geos.crew) parts.push({ name: 'crew', seg: 'body', crew: true, axis: 'z', open: 0, at: new THREE.Vector3(), rot: new THREE.Quaternion(), geo: geos.crew, mats: [mat] });
  return parts;
}

const AFAR = {};
/** Her whole airframe coarse, wings spread and legs up, for one seen from far off; null for a kind baked without. */
export function kitAfar(kind) {
  const g = kitGeometries(kind);
  if (!g.lodGear && !Object.keys(g).some((k) => k.startsWith('lod_'))) return null;
  AFAR[kind] ||= g.lodOutL ? weldPieces(g.lod, g.lodOutL, g.lodOutR) : g.lod;
  return AFAR[kind];
}
