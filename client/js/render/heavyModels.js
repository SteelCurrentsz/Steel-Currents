// The owner's Second World War heavies, as the game draws them: the
// Lancaster, the Fortress, the Heinkel, the Junkers and the Betty.
//
// build/heavy-source.mjs turns each model into pieces -- her airframe, her
// glass, one airscrew, the two doors of her bomb bay and the inside of it,
// and the barrels of each of her powered gun positions -- each painted at
// every point off the model's own textures. This decodes them and puts her
// together: airscrews on their hubs, doors on their hinges and guns in
// mountings that train, in the frame the hand-built heavies are drawn in
// (nose +z, her fuselage's centreline `cl` metres up). What she carries in
// her bay is hung there by planekit, which has the bombs.
import * as THREE from '../../../vendor/three.module.js';
import { decodePiece } from './sculpt.js';
import { KIT_HEAVIES, kitHeavy, kitHeavyReady, loadKitHeavies, loadKitHeavy } from './kitHeavy.js';

/** The kinds drawn off a model of their own, rather than lofted. */
export const MODEL_HEAVIES = ['lancaster', 'fortress', 'heinkel', 'junkers', 'p51', 'me262', 'me262u4', 'a10', 'ac130'];

// All four in the one file, fetched together -- loadShips waits on it with
// the other aircraft before a battle or the bomber yard can want them -- and
// not imported with the game: it is three megabytes. One file rather than
// four because the published build is held to so many by its host.
let DATA = {};
let loading = null;

/**
 * Fetch them all. A file from an older build, kept by the browser or the
 * offline store, can come without the newest of them (the Me 262s did); it is
 * asked for once more, past every cache, and whatever is still missing is
 * drawn as its stand-in.
 */
export function loadHeavies() {
  return Promise.all([loadOld(), loadKitHeavies()]);
}
function loadOld() {
  loading ||= import('./heavyModel.data.js').then(async (m) => {
    DATA = m.HEAVIES || {};
    if (MODEL_HEAVIES.every((k) => DATA[k])) return;
    try {
      const fresh = await import(`./heavyModel.data.js?fresh=${Date.now()}`);
      if (fresh.HEAVIES) DATA = { ...DATA, ...fresh.HEAVIES };
    } catch {
      // Keep what came: the stand-ins draw the rest.
    }
    // Still short: the old offline worker is answering for the file until the
    // new one takes over. Asked again the next time something wants them.
    if (!MODEL_HEAVIES.every((k) => DATA[k])) loading = null;
  }, (e) => { loading = null; throw e; });
  return loading;
}

/** Fetch one of them -- which is to say all four. */
export function loadHeavy(kind) {
  if (KIT_HEAVIES.includes(kind)) return loadKitHeavy(kind);
  return MODEL_HEAVIES.includes(kind) ? loadHeavies() : Promise.resolve();
}

/** Whether she can be built off her model now, without waiting for anything. */
export function heavyReady(kind) { return KIT_HEAVIES.includes(kind) ? kitHeavyReady(kind) : !!DATA[kind]; }

const GEOS = {};
/** Every piece of her, decoded once and shared by everything that draws her. */
function geometries(kind) {
  if (GEOS[kind]) return GEOS[kind];
  const g = {};
  for (const [k, v] of Object.entries(DATA[kind].pieces)) {
    if (v === null) g[k] = null;
    else g[k] = Array.isArray(v) ? v.map(decodePiece) : decodePiece(v);
  }
  GEOS[kind] = g;
  return g;
}

// How each is finished. The Fortress is bare alloy and polished; the other
// three are painted, and a painted aeroplane has a soft sheen at most.
const FINISH = {
  lancaster: { specular: 0x1c1f22, shininess: 12 },
  fortress: { specular: 0x80868c, shininess: 60 },
  heinkel: { specular: 0x2a2e32, shininess: 16 },
  junkers: { specular: 0x2a2e32, shininess: 16 },
  betty: { specular: 0x2a2e32, shininess: 16 },
  // Bare polished alloy, as the Eighth Air Force's Mustangs were.
  p51: { specular: 0x6a7076, shininess: 48 },
  me262: { specular: 0x2a2e32, shininess: 18 },
  me262u4: { specular: 0x2a2e32, shininess: 18 },
  // Low-visibility grey over a matt finish: the Warthog's and the gunship's
  // paint is made not to shine.
  a10: { specular: 0x24282c, shininess: 14 },
  ac130: { specular: 0x1e2226, shininess: 12 },
};

const MATS = {};
/** What she is made of: her paint, her airscrews, her glass, her guns and the dark inside of her bay. */
function materials(kind) {
  if (MATS[kind]) return MATS[kind];
  const f = FINISH[kind];
  const m = {
    skin: new THREE.MeshPhongMaterial({ vertexColors: true, specular: f.specular, shininess: f.shininess }),
    // Thin blades, seen edge-on as often as not: both faces drawn.
    prop: new THREE.MeshPhongMaterial({
      vertexColors: true, specular: 0x30353a, shininess: 30, side: THREE.DoubleSide,
    }),
    glass: new THREE.MeshPhongMaterial({
      color: 0x6f8794, specular: 0xe6eef2, shininess: 120,
      transparent: true, opacity: 0.42, depthWrite: false, side: THREE.DoubleSide,
    }),
    bay: new THREE.MeshLambertMaterial({ vertexColors: true, side: THREE.DoubleSide }),
    gun: new THREE.MeshPhongMaterial({ vertexColors: true, specular: 0x444a50, shininess: 40 }),
  };
  // Painted in their own colours: dressPlane leaves them alone.
  for (const x of Object.values(m)) x.userData.painted = true;
  MATS[kind] = m;
  return m;
}

/**
 * One of them, nose +z, in her own group with her centreline `cl` up.
 *
 * `userData.props` are her airscrew hubs, each turning about its own z;
 * `userData.parts` her bay doors (`node`, swung about z by `open` times how
 * far the bay is open); `userData.turrets` her powered gun positions, each a
 * ring that trains and a cradle that elevates, as every heavy's are (see
 * layTurret), with the arcs `arcs` gives them by name; `userData.bay` where
 * her bay is, for whatever hangs a stick in it.
 */
export function heavyModel(kind, arcs = []) {
  if (KIT_HEAVIES.includes(kind)) return kitHeavy(kind, arcs);
  const g = geometries(kind);
  const M = materials(kind);
  const meta = DATA[kind].meta;
  const p = new THREE.Group();
  for (const geo of g.body) p.add(new THREE.Mesh(geo, M.skin));
  // Her glazing, where the model has any of its own: a Meshy model's is
  // painted on her (the Betty).
  if (g.glass && g.glass.attributes.position.count) {
    const glass = new THREE.Mesh(g.glass, M.glass);
    glass.renderOrder = 2;
    p.add(glass);
  }
  if (g.bay) {
    const well = new THREE.Mesh(g.bay, M.bay);
    // The inside of her bay: what a man walking her catwalk sees round him.
    well.userData.bayWell = true;
    p.add(well);
  }
  // Her airscrews, all the one shape, each a little round from the last so
  // they do not stand in step.
  p.userData.props = meta.hubs.map((h, i) => {
    const hub = new THREE.Group();
    hub.position.fromArray(h);
    hub.rotation.z = i * 0.7;
    hub.add(new THREE.Mesh(g.prop, M.prop));
    p.add(hub);
    return hub;
  });
  // The bay doors, each on the hinge along the top of it, swinging down and
  // out: the port one (on -x) the other way round from the starboard.
  p.userData.parts = [];
  const bay = meta.bay;
  if (bay && g.doorL) {
    const zc = (bay.z0 + bay.z1) / 2;
    for (const [side, name, sx] of [['L', 'bayPort', -1], ['R', 'bayStbd', 1]]) {
      const hinge = new THREE.Group();
      hinge.position.set(sx * bay.x, bay.y, zc);
      hinge.add(new THREE.Mesh(side === 'L' ? g.doorL : g.doorR, M.skin));
      p.add(hinge);
      p.userData.parts.push({ name, node: hinge, axis: 'z', open: sx * bay.open });
    }
  }
  p.userData.bay = bay;
  // Her guns, in their mountings. Each set of barrels is drawn where the
  // model has it, in a cradle inside a ring turned to the bearing it lies on;
  // the ring is stood on its head, and the barrels inside the cradle with
  // it, so that a positive elevation lifts them -- the sense every gunner in
  // the game lays his guns in (see layTurret).
  const deg = (v, d) => (((v === undefined ? d : v) * Math.PI) / 180);
  p.userData.turrets = meta.guns.map((q, k) => {
    const o = arcs.find((a) => a.name === q.name) || {};
    const ring = new THREE.Group();
    ring.position.fromArray(q.at);
    ring.rotation.y = q.home;
    ring.scale.y = -1;
    const cradle = new THREE.Group();
    ring.add(cradle);
    const barrels = new THREE.Mesh(g.guns[k], M.gun);
    barrels.rotation.y = -q.home;
    barrels.scale.y = -1;
    cradle.add(barrels);
    p.add(ring);
    return {
      name: q.name, ring, cradle, home: q.home,
      arc: deg(o.arc, 180), up: deg(o.up, 60), down: deg(o.down, 30),
      at: q.at.slice(), r: o.r || 0.5, guns: o.guns || 2,
    };
  });
  p.userData.kind = kind;
  // Where her pylons hang their stores, off the model (the A-10's).
  p.userData.pylons = meta.pylons || null;
  p.userData.span = meta.span;
  p.userData.length = meta.length;
  p.userData.sculpt = true;
  return p;
}
