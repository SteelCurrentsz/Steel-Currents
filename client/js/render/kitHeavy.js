// The heavies made for the game in Blender with the aircraft kit (build/airkit/, Dec 2026).
//
// Each is two files: her outside (<kind>Kit.data.js), fetched with the other aircraft before a
// battle, and, for one a man can walk through, her inside (<kind>InsideKit.data.js), fetched when
// he goes aboard or she is cut away. Frame: nose +z, up +y, the origin where the simulation has her.
import * as THREE from '../../../vendor/three.module.js';
import { airman } from './airman.js';
import { decodePiece, texturedMaterial, atlasTexture } from './sculptKit.js';

const SOURCES = {
  lancaster: [() => import('./lancasterKit.data.js'), () => import('./lancasterInsideKit.data.js')],
  heinkel: [() => import('./heinkelKit.data.js'), () => import('./heinkelInsideKit.data.js')],
  junkers: [() => import('./junkersKit.data.js'), () => import('./junkersInsideKit.data.js')],
  stratofortress: [() => import('./stratofortressKit.data.js'), () => import('./stratofortressInsideKit.data.js')],
  silverplate: [() => import('./silverplateKit.data.js'), () => import('./silverplateInsideKit.data.js')],
  p51: [() => import('./p51Kit.data.js')],
  me262: [() => import('./me262Kit.data.js')],
  me262u4: [() => import('./me262u4Kit.data.js')],
  a10: [() => import('./a10Kit.data.js')],
  ac130: [() => import('./ac130Kit.data.js')],
  fortress: [() => import('./fortressKit.data.js'), () => import('./fortressInsideKit.data.js')],
};
const DATA = {}, INNER = {};
export const KIT_HEAVIES = Object.keys(SOURCES);
/** Whether she can be built as herself now, without waiting for anything. */
export const heavyReady = (kind) => !!DATA[kind];
/** Her measurements, once she is in. */
export const heavyMeta = (kind) => DATA[kind]?.META;
const loading = {}, opening = {};
const once = (held, kind, go, put) => (held[kind] ||= go().then(put, (e) => { held[kind] = null; throw e; }));
/** Fetch the outside of one of them. */
export function loadHeavy(kind) {
  return SOURCES[kind] ? once(loading, kind, SOURCES[kind][0], (m) => { DATA[kind] = m; }) : Promise.resolve();
}
/** Fetch the outsides of all of them: loadShips waits on it with the other aircraft. */
export const loadHeavies = () => Promise.all(KIT_HEAVIES.map(loadHeavy));
/** Whether she has an inside to walk through, and whether it is in. */
export const hasInside = (kind) => !!SOURCES[kind]?.[1];
export const insideReady = (kind) => !hasInside(kind) || !!INNER[kind];
/** Fetch her inside: only when somebody is about to look into her, as it is bigger than she is. */
export function loadInside(kind) {
  return hasInside(kind) ? once(opening, kind, SOURCES[kind][1], (m) => { INNER[kind] = m; }) : Promise.resolve();
}

const GEOS = {};
function geometries(kind) {
  if (GEOS[kind]) return GEOS[kind];
  const g = {};
  for (const [k, v] of Object.entries(DATA[kind].PIECES)) g[k] = decodePiece(v);
  return (GEOS[kind] = g);
}

const MATS = {};
const SHINE = 'vSTag > 6.5 && vSTag < 7.5 ? 1.2 : ';
/** Her paint, one picture for all of her, and her glass. `gloss`: bare metal takes the light as paint does not. */
function materials(kind) {
  if (MATS[kind]) return MATS[kind];
  const m = DATA[kind].META;
  const skin = texturedMaterial(`heavy-${kind}`, {
    map: atlasTexture(DATA[kind].TEXTURE), tiles: [[0, 0, 1, 1]], flat: [], colours: {}, shine: `${SHINE}${(m.gloss || 0.34).toFixed(2)}`,
  });
  if (m.gloss) { skin.specular.set(0x8a9096); skin.shininess = 46; }
  const glass = new THREE.MeshPhongMaterial({
    color: 0x55696f, specular: 0xf2f7fa, shininess: 140, transparent: true, opacity: 0.30, depthWrite: false, side: THREE.DoubleSide,
  });
  for (const x of [skin, glass]) { x.userData.painted = true; x.userData.ownPaint = true; }
  return (MATS[kind] = { skin, glass });
}

/** What she is drawn as far off (see Heavies): one coarse piece, less her airscrews. */
export function heavyAfar(kind) {
  if (!DATA[kind]?.PIECES.lod) return null;
  return { geo: geometries(kind).lod, mat: materials(kind).skin };
}

/**
 * One of them, nose +z, in her own group.
 *
 * `userData.props` are her airscrew hubs, each turning about its own z; `userData.parts` her bay
 * doors (`node`, swung about z by `open` times how far the bay is open); `userData.turrets` her gun
 * positions, each a ring that trains and a cradle that elevates (see layTurret), with the arcs `arcs`
 * gives them by name; `userData.bay` where her bay is, `rackAt` and `bombFit` what hangs in it.
 */
export function kitHeavy(kind, arcs = []) {
  const g = geometries(kind), M = materials(kind), meta = DATA[kind].META;
  const p = new THREE.Group();
  const mesh = (name, to = p, mat = M.skin) => { const m = new THREE.Mesh(g[name], mat); m.name = name; to.add(m); return m; };
  const moving = new Map(meta.parts.map((q) => [q.name, q]));
  for (const name of Object.keys(g)) {
    if (moving.has(name) || name.startsWith('lod')) continue;
    const m = mesh(name, p, name === 'glass' ? M.glass : M.skin);
    if (name === 'glass') m.renderOrder = 2;
    if (name === 'bayWell') m.userData.bayWell = true;
  }
  p.userData.props = [];
  p.userData.parts = [];
  p.userData.turrets = [];
  const deg = (v, d) => (((v === undefined ? d : v) * Math.PI) / 180);
  for (const q of meta.parts) {
    if (q.kind === 'prop') {
      const hub = new THREE.Group();
      hub.position.fromArray(q.at);
      hub.rotation.z = p.userData.props.length * 0.7;
      const blades = mesh(q.name, hub);
      // One that is the mirror of its fellow goes round the other way: hung facing aft in a hub
      // that does, so whoever winds the hubs winds them all alike.
      if (q.axis && q.axis[2] < 0) { hub.rotation.y = Math.PI; blades.rotation.y = Math.PI; }
      p.add(hub);
      p.userData.props.push(hub);
    } else if (q.kind === 'door') {
      const hinge = new THREE.Group();
      hinge.position.fromArray(q.at);
      mesh(q.name, hinge);
      p.add(hinge);
      p.userData.parts.push({ name: q.at[0] < 0 ? 'bayPort' : 'bayStbd', node: hinge, axis: 'z', open: q.open });
    } else if (q.kind === 'turret') {
      // Laid as every heavy's is: the ring stood on its head, and what is in it with it, so that a
      // positive elevation lifts the guns (see layTurret).
      const name = q.name.slice(4), o = arcs.find((a) => a.name === name) || {};
      const ring = new THREE.Group();
      ring.position.fromArray(q.at);
      ring.rotation.y = q.home;
      ring.scale.y = -1;
      const cradle = new THREE.Group();
      ring.add(cradle);
      for (const [n, mat] of [[q.name, M.skin], [`glass_${name}`, M.glass]]) {
        if (!g[n]) continue;
        const b = mesh(n, cradle, mat);
        b.rotation.y = -q.home;
        b.scale.y = -1;
        if (mat === M.glass) b.renderOrder = 2;
      }
      p.add(ring);
      p.userData.turrets.push({
        name, ring, cradle, home: q.home, arc: deg(o.arc, 180), up: deg(o.up, 60), down: deg(o.down, 30),
        at: q.at.slice(), r: o.r || 0.5, guns: o.guns || 2, muzzle: q.muzzle, man: q.man || null,
      });
    }
  }
  // In the order the simulation counts her posts.
  const place = (t) => { const i = arcs.findIndex((a) => a.name === t.name); return i < 0 ? 99 : i; };
  p.userData.turrets.sort((a, b) => place(a) - place(b));
  p.userData.parts.sort((a, b) => (a.name < b.name ? -1 : 1));
  p.userData.bay = meta.bay || null;
  p.userData.rackAt = meta.rack || null;
  p.userData.bombFit = meta.bomb || null;
  p.userData.under = meta.under || null;
  p.userData.weapon = meta.weapon || null;
  p.userData.pylons = meta.pylons || null;
  p.userData.kind = kind;
  p.userData.span = meta.span;
  p.userData.length = meta.length;
  p.userData.sculpt = true;
  p.userData.kit = true;
  return p;
}

const WITHIN = {};

/**
 * Her inside, in a group to hang in her.
 * `walk` is where a man can go in her, `lining` what a cutaway leaves off, and `cutOpen(true)` puts by
 * the part of her outside that her inside has a fuller one of, while there is a man aboard.
 */
export function kitInside(kind, p) {
  const D = INNER[kind], m = D.META;
  WITHIN[kind] ||= (() => {
    const mat = texturedMaterial(`within-${kind}`, {
      map: atlasTexture(D.TEXTURE), tiles: [[0, 0, 1, 1]], flat: [], colours: {}, shine: `${SHINE}0.22`,
    });
    // Lit a little from everywhere: daylight comes in by more windows than there are lamps for.
    const own = mat.onBeforeCompile;
    mat.onBeforeCompile = (sh) => {
      own(sh);
      sh.fragmentShader = sh.fragmentShader.replace('#include <emissivemap_fragment>', '#include <emissivemap_fragment>\ntotalEmissiveRadiance += diffuseColor.rgb * 0.30;');
    };
    mat.userData.painted = mat.userData.ownPaint = true;
    return { mat, geos: Object.fromEntries(Object.entries(D.PIECES).map(([k, v]) => [k, decodePiece(v)])) };
  })();
  const { mat, geos } = WITHIN[kind];
  const group = new THREE.Group(), lining = new THREE.Group();
  group.userData.interior = lining.userData.interior = true;
  for (const [k, geo] of Object.entries(geos)) {
    const mesh = new THREE.Mesh(geo, mat);
    mesh.userData.inside = true;
    (k.startsWith('lin') ? lining : group).add(mesh);
  }
  group.add(lining);
  const crew = (m.crew || []).map((c, i) => {
    const man = airman({ pose: c.pose, seed: 11 + i * 7, scale: c.scale });
    man.position.fromArray(c.at);
    man.rotation.y = c.yaw;
    man.name = c.name;
    group.add(man);
    return man;
  });
  const along = (t) => (z) => {
    if (z <= t[0][0]) return t[0][1];
    for (let i = 1; i < t.length; i++) {
      if (z <= t[i][0]) { const [a, b] = [t[i - 1], t[i]]; return a[1] + ((b[1] - a[1]) * (z - a[0])) / Math.max(1e-6, b[0] - a[0]); }
    }
    return t[t.length - 1][1];
  };
  const w = m.walk;
  const walk = {
    z0: w.z0, z1: w.z1, floorAt: along(w.floor), half: along(w.half), ceil: along(w.ceil), start: w.start,
    walls: w.walls.map(([z, door]) => ({ z, door })), things: w.things.map(([x, z, r]) => ({ x, z, r })),
    humps: w.humps.map(([z, h, len]) => ({ z, h, len })),
  };
  const well = p.children.filter((o) => o.name === 'bayWell' || o.name === 'plug');
  return { group, lining, walk, crew, cutOpen: (on) => { for (const o of well) o.visible = !on; } };
}
