// Catapults and their seaplanes, fitted to a ship whose model was not built
// with any of its own working.
//
// A great many of the hulls in the yard came with their catapults and their
// scouts already on them -- a girder amidships with a Jake sitting on it, two
// Kingfishers on the fantail -- drawn into the model as so much more of her
// structure. Nothing on them moves: the scout cannot be thrown off, and when
// she has gone she is still sitting there. This is what turns one of those
// into a working catapult.
//
// For each ship the fit says where her catapult stands and how it works:
//
//   at      [x, railTop, z] of its turntable, or of the middle of a fixed
//           cross-deck girder; railTop is the height of the rails the car
//           runs on -- or null, to stand it `lift` over the deck found under
//           it looking down from `probe`
//   base    the bearing it lies on when stowed, off her bow: 0 ahead, PI
//           astern, +-PI/2 abeam
//   out     how far it trains from there to shoot, radians, towards `sgn`
//           (0 for one fixed on the deck or across it)
//   back, front   the girder's two ends along its own length, from the turntable
//   a       where the car sits at rest along it
//   pair    true for a pair either side of her centreline, mirrored
//   astern  a pair stowed pointing astern (base PI), training out over
//           their own quarters
//   cross   true for a single girder across the ship, shooting either way:
//           two cars, one to each beam (the KGV's and the Bismarck's)
//   on      stood on the roof of a main turret (its number in `turrets`): it
//           trains with her guns, and swings out to its bearing off her bow
//           to shoot whichever way they lie
//   one     with `cross` or `pair`, a scout on the port side alone
//   draw    false where the model's own girder is left to carry the car (one
//           fixed to the deck, which never moves); otherwise the model's
//           girder is cut away with the scout on it and one drawn here that
//           trains: the game's own Type 2 No.5 (catapultModel.js), laid
//           from `back` to `front`, its turntable on the pivot
//   own     with `draw: false`, boxes of the model's own girder that trains: what
//           lies wholly in them is taken off her hull and turns with the car
//   gauge   how far apart the rails of the model's own girder are, middle to
//           middle: the car is drawn that broad, a shoe on each
//   high    how high the car is drawn (1 as modelled): lower under a deck close
//           over her scout's fin, taller to clear the edges of a sunk girder
//   legacy  the old girder of boxes and its car (the Shikishima's and the
//           Satsuma's, finished and checked as they are)
//   deep    how deep that girder is drawn (1 as it is modelled); left out, it is
//           read off the room under her rails, stowed and trained out
//   cut     boxes [x0, x1, y0, y1, z0, z1] of the model to cut away: the scout
//           the model sat on it, and its girder if one is drawn here instead
//
// Only what lies wholly inside a box is cut, so a deck or a bulkhead that
// merely passes through one is left where it is.

import * as THREE from '../../../vendor/three.module.js';
import { box, cyl } from './shipkit.js';
import {
  CATAPULT, girderGeometry, turntableGeometry, carGeometry, girderFoot, restOnCar, floatSpread, CAR_GAUGE,
} from './catapultModel.js';
import { RIG, fitCatapults } from './catapult.js';
import { arado, jake, kingfisher, walrus, loire, kor1, ro43, cxiw, suisei } from './planekit.js';

const P = { steel: 0x6c737b, steelDark: 0x555c64, gunDark: 0x40464d };
const MATS = {};
const M = new Proxy({}, {
  get: (_, k) => (MATS[k] ||= new THREE.MeshLambertMaterial({ color: P[k] })),
});

/** Each type sat on her car, nose along the girder. */
const SCOUT = {
  arado: (car) => arado(car, 0, 0, 0, 0, false, { spin: true }),
  jake: (car) => jake(car, 0, 0, 0, 0, false, { spin: true }),
  kingfisher: (car) => kingfisher(car, 0, 0, 0, 0, { spin: true }),
  walrus: (car) => walrus(car, 0, 0, 0, 0, { spin: true }),
  loire: (car) => loire(car, 0, 0, 0, 0, { spin: true }),
  kor1: (car) => kor1(car, 0, 0, 0, 0, { spin: true }),
  ro43: (car) => ro43(car, 0, 0, 0, 0, { spin: true }),
  cxiw: (car) => cxiw(car, 0, 0, 0, 0, { spin: true }),
  // A wheeled dive bomber on a catapult car, as the Ise and Hyuga flew theirs.
  suisei: (car) => suisei(car, 0, 0, 0, 0, false, { spin: true }),
};

// How far ahead of each type's own middle her weight is (metres): the car
// stands under that, just ahead of her floats' step, as a cradle does. Put
// under her middle it had her nose hanging out over the rails.
const WEIGHT = {
  arado: 1.8, jake: 1.2, kingfisher: 0.6, walrus: 0.9, loire: 1.1, kor1: 0.9, ro43: 1.1, cxiw: 1.8, suisei: 0.9,
};

// The rails, how far over the catapult's own frame they stand: the frame the
// evolution (catapult.js) moves the car and her scout in.
const RAIL = 1.0;

/** Her fixed structure: nothing that trains or elevates. */
function fixedMeshes(g, roof = null) {
  const out = [];
  // And a turret a catapult stands on, whose roof is cleared for it.
  if (roof) roof.traverse((o) => { if (o.isMesh && o.geometry && o.geometry.attributes.position) out.push(o); });
  g.traverse((o) => {
    if (!o.isMesh || !o.geometry || !o.geometry.attributes.position) return;
    for (let n = o; n && n !== g; n = n.parent) if (n.userData && n.userData.dynamic) return;
    out.push(o);
  });
  return out;
}

/**
 * Take out of the model what lies wholly inside any of `boxes`, in the ship's
 * own frame. Only her fixed structure: nothing that trains or elevates is
 * touched. A geometry the model shares with another ship of her class is not
 * cut in place: she is given her own index into it.
 */
export function cutModel(g, boxes, roof = null) {
  if (!boxes || !boxes.length) return 0;
  g.updateMatrixWorld(true);
  const toShip = new THREE.Matrix4().copy(g.matrixWorld).invert();
  const m = new THREE.Matrix4();
  const v = new THREE.Vector3();
  const all = [0, 1, 2, 3, 4, 5].map((k) => Math[k % 2 ? 'max' : 'min'](...boxes.map((b) => b[k])));
  const inside = (p) => p.x >= all[0] && p.x <= all[1] && p.y >= all[2] && p.y <= all[3]
    && p.z >= all[4] && p.z <= all[5] && boxes.some(([x0, x1, y0, y1, z0, z1]) => p.x >= x0 && p.x <= x1
    && p.y >= y0 && p.y <= y1 && p.z >= z0 && p.z <= z1);
  let cut = 0;
  for (const o of fixedMeshes(g, roof)) {
    const geo = o.geometry;
    const pos = geo.attributes.position;
    m.multiplyMatrices(toShip, o.matrixWorld);
    // Quickly: nothing of hers near any box at all.
    if (!geo.boundingBox) geo.computeBoundingBox();
    const bb = geo.boundingBox.clone().applyMatrix4(m);
    if (!boxes.some(([x0, x1, y0, y1, z0, z1]) => bb.max.x >= x0 && bb.min.x <= x1
      && bb.max.y >= y0 && bb.min.y <= y1 && bb.max.z >= z0 && bb.min.z <= z1)) continue;
    const n = pos.count;
    const keep = new Uint8Array(n);
    for (let i = 0; i < n; i++) keep[i] = inside(v.fromBufferAttribute(pos, i).applyMatrix4(m)) ? 0 : 1;
    const index = geo.index ? geo.index.array : null;
    const tri = index ? index.length / 3 : n / 3;
    const corner = (t, k) => (index ? index[t * 3 + k] : t * 3 + k);
    const groups = geo.groups.length ? geo.groups : [{ start: 0, count: tri * 3, materialIndex: 0 }];
    const out = [];
    const regrouped = [];
    let dropped = 0;
    for (const gr of groups) {
      const start = out.length;
      const end = Math.min(tri * 3, gr.start + gr.count);
      for (let t = gr.start / 3; t < end / 3; t++) {
        const a = corner(t, 0), b = corner(t, 1), c = corner(t, 2);
        if (!keep[a] && !keep[b] && !keep[c]) { dropped++; continue; }
        out.push(a, b, c);
      }
      regrouped.push({ start, count: out.length - start, materialIndex: gr.materialIndex });
    }
    if (!dropped) continue;
    cut += dropped;
    const ng = new THREE.BufferGeometry();
    for (const k in geo.attributes) ng.setAttribute(k, geo.attributes[k]);
    ng.setIndex(n > 65535 ? new THREE.Uint32BufferAttribute(out, 1) : new THREE.Uint16BufferAttribute(out, 1));
    if (geo.groups.length) for (const gr of regrouped) ng.addGroup(gr.start, gr.count, gr.materialIndex);
    ng.boundingBox = geo.boundingBox;
    ng.boundingSphere = geo.boundingSphere;
    ng.userData = { ...geo.userData };
    o.geometry = ng;
  }
  return cut;
}

/**
 * The model's own girder, where it is one that trains: the faces wholly inside
 * `boxes` are lifted off her fixed structure, each mesh's into one of its own in
 * the ship's frame. What they leave behind is exactly what was round them.
 */
export function takeGirder(g, boxes) {
  g.updateMatrixWorld(true);
  const toShip = new THREE.Matrix4().copy(g.matrixWorld).invert();
  const m = new THREE.Matrix4();
  const v = new THREE.Vector3();
  const inside = (p) => boxes.some(([x0, x1, y0, y1, z0, z1]) => p.x >= x0 && p.x <= x1 && p.y >= y0 && p.y <= y1 && p.z >= z0 && p.z <= z1);
  const out = [];
  for (const o of fixedMeshes(g)) {
    const geo = o.geometry;
    const pos = geo.attributes.position;
    m.multiplyMatrices(toShip, o.matrixWorld);
    if (!geo.boundingBox) geo.computeBoundingBox();
    const bb = geo.boundingBox.clone().applyMatrix4(m);
    if (!boxes.some(([x0, x1, y0, y1, z0, z1]) => bb.max.x >= x0 && bb.min.x <= x1
      && bb.max.y >= y0 && bb.min.y <= y1 && bb.max.z >= z0 && bb.min.z <= z1)) continue;
    const at = new Int32Array(pos.count).fill(-1);
    const used = [];
    for (let i = 0; i < pos.count; i++) if (inside(v.fromBufferAttribute(pos, i).applyMatrix4(m))) { at[i] = used.length; used.push(i); }
    const index = geo.index ? geo.index.array : null;
    const n = index ? index.length : pos.count;
    const groups = geo.groups.length ? geo.groups : [{ start: 0, count: n, materialIndex: 0 }];
    const tris = [];
    const laid = [];
    for (const gr of groups) {
      const start = tris.length;
      for (let k = gr.start; k < Math.min(n, gr.start + gr.count); k += 3) {
        const [a, b, c] = [0, 1, 2].map((e) => at[index ? index[k + e] : k + e]);
        if (a >= 0 && b >= 0 && c >= 0) tris.push(a, b, c);
      }
      if (tris.length > start) laid.push({ start, count: tris.length - start, materialIndex: gr.materialIndex });
    }
    if (!tris.length) continue;
    const ng = new THREE.BufferGeometry();
    for (const [k, a] of Object.entries(geo.attributes)) {
      const arr = new (a.array || a.data.array).constructor(used.length * a.itemSize);
      const na = new THREE.BufferAttribute(arr, a.itemSize, a.normalized);
      for (let i = 0; i < used.length; i++) for (let e = 0; e < a.itemSize; e++) na.setComponent(i, e, a.getComponent(used[i], e));
      ng.setAttribute(k, na);
    }
    ng.setIndex(used.length > 65535 ? new THREE.Uint32BufferAttribute(tris, 1) : new THREE.Uint16BufferAttribute(tris, 1));
    if (geo.groups.length) for (const gr of laid) ng.addGroup(gr.start, gr.count, gr.materialIndex);
    ng.applyMatrix4(m);
    const mesh = new THREE.Mesh(ng, o.material);
    mesh.name = 'catapult girder';
    out.push(mesh);
  }
  return out;
}

/** How high her deck is under each of `pts` ([x, z] in her frame), looking down from `from`. */
function decksUnder(g, pts, from) {
  g.updateMatrixWorld(true);
  const meshes = fixedMeshes(g);
  // Both faces: a model's girders and decks are not all wound the same way
  // up, and a deck seen from underneath is still the deck.
  const sides = new Map();
  for (const o of meshes) {
    for (const mt of [].concat(o.material)) {
      if (!sides.has(mt)) { sides.set(mt, mt.side); mt.side = THREE.DoubleSide; }
    }
  }
  const ray = new THREE.Raycaster();
  ray.far = 80;
  const down = new THREE.Vector3(0, -1, 0);
  const out = pts.map(([x, z]) => {
    ray.set(new THREE.Vector3(x, from, z), down);
    const hit = ray.intersectObjects(meshes, false)[0];
    return hit ? hit.point.y : -Infinity;
  });
  for (const [mt, s] of sides) mt.side = s;
  return out;
}

/** How high her deck is under a point, looking down from over it. */
function deckUnder(g, x, z, from) {
  const [y] = decksUnder(g, [[x, z]], from);
  return Number.isFinite(y) ? y : from - 2;
}

// Along the girder, how many stations the room under it is read at.
const STATIONS = 10;

/**
 * How deep the girder may be drawn (1 as it is modelled) so that, stowed and
 * trained out, it stands clear of what is under it, and its turntable with
 * it: a girder over a deck close under its rails is drawn shallower, and one
 * over the model's own turntable (left on her deck when her girder was taken
 * off) sits on it. Where something stands nearly up to the rails (a rail, a
 * bollard) no depth would clear it, and that reading is left out; and each
 * station goes by the middle of its readings across, not a lone thin piece.
 */
export function girderDepth(g, fit, railTop, back, front) {
  const foot = girderFoot(back, front, STATIONS);
  const sides = (fit.pair || fit.cross) && !fit.one ? [1, -1] : [fit.sgn ?? 1];
  const [x0, , z0] = fit.at;
  // Readings in threes (across the girder, or round the turntable's rim and
  // middle), each wanting `need` metres under the rails.
  const pts = [];
  const sets = [];
  for (const side of sides) {
    const sgn = fit.pair && fit.astern ? -side : side;
    const x = fit.pair ? x0 * side : x0;
    const b = fit.cross ? sgn * Math.PI / 2 : fit.pair && side < 0 ? -fit.base : fit.base;
    for (const train of fit.cross ? [0] : [fit.rest ?? 0, fit.out ?? 0]) {
      const r = b + sgn * train;
      for (let k = 0; k < STATIONS; k++) {
        const along = back + (k + 0.5) * (front - back) / STATIONS;
        sets.push({ at: pts.length, n: 3, need: -foot[k] });
        for (const across of [-0.6, 0, 0.6]) {
          pts.push([x + across * Math.cos(r) + along * Math.sin(r), z0 - across * Math.sin(r) + along * Math.cos(r)]);
        }
      }
    }
    // Its turntable, round the pivot.
    if (!fit.cross || side > 0) {
      sets.push({ at: pts.length, n: 5, need: -CATAPULT.foot });
      for (const [dx, dz] of [[0, 0], [1.2, 0], [-1.2, 0], [0, 1.2], [0, -1.2]]) pts.push([x + dx, z0 + dz]);
    }
  }
  const decks = decksUnder(g, pts, railTop - 0.05);
  let deep = 1;
  for (const { at, n, need } of sets) {
    // The middle reading of each set: a lone stanchion or deck-edge rail
    // under one line of it is no deck, and a girder is not squashed for it.
    const rooms = [];
    for (let i = at; i < at + n; i++) {
      const y = decks[i];
      const room = railTop - y - 0.03;
      rooms.push(Number.isFinite(y) && room >= 0.3 ? room : Infinity);
    }
    rooms.sort((p, q) => p - q);
    const room = rooms[n >> 1];
    if (Number.isFinite(room)) deep = Math.min(deep, room / need);
  }
  return Math.max(0.3, +deep.toFixed(3));
}

/**
 * The girder, its turntable and its pedestal, the game's own (catapultModel.js),
 * laid along +Z in the turntable's frame from `back` to `front`, the rails'
 * top `RAIL` over the frame.
 */
function girder(g, cat, fit, { back, front, deep, x, z, railTop, turntable }) {
  const rails = new THREE.Group();
  rails.position.y = RAIL;
  cat.add(rails);
  const span = new THREE.Mesh(girderGeometry(back, front, deep), M.steel);
  span.name = 'catapult girder';
  rails.add(span);
  if (!turntable) return;
  // Its turntable, no wider than the girder's after end leaves room for (a
  // cross-deck girder's two arms meet over the middle of it).
  const r = fit.cross ? 1 : Math.max(0.6, Math.min(1, (Math.max(-back, 0) + 0.3) / CATAPULT.radius));
  const tt = new THREE.Mesh(turntableGeometry(r, deep), M.steelDark);
  tt.name = 'catapult turntable';
  rails.add(tt);
  // And under it, down to her deck, the pedestal it turns on, where her deck
  // stands below it.
  const under = railTop + CATAPULT.foot * deep;
  const deck = deckUnder(g, x, z, under - 0.02);
  const h = under - deck;
  if (h > 0.04) {
    const rr = CATAPULT.radius * r;
    cyl(g, M.steelDark, rr * 0.72, rr * 0.8, h + 0.05, x, deck + h / 2, z, 18);
  }
}

/**
 * The car on the rails and her scout in its cradle. `high` is how
 * high the car is drawn (1 as modelled);
 * `gauge` how far apart the rails it runs on are, middle to middle.
 */
function carAndScout(cat, aero, a, high = 1, gauge = CAR_GAUGE) {
  const wide = gauge / CAR_GAUGE;
  const car = new THREE.Group();
  car.position.set(0, 0, a + WEIGHT[aero]);
  car.userData.dynamic = true;
  cat.add(car);
  const plane = SCOUT[aero](car);
  plane.position.z -= WEIGHT[aero];
  // Sat down on the car, resting on it wherever it first comes up under her:
  // a float in its V cradle, a flying boat's keel, a twin-float scout's float
  // struts across its arms (her floats either side of it, clear of the
  // rails). Read off her points, not her pieces' boxes, which reach lower
  // than anything in them once turned.
  car.updateMatrixWorld(true);
  const toCar = new THREE.Matrix4().copy(car.matrixWorld).invert();
  const v = new THREE.Vector3();
  const pts = [];
  plane.updateMatrixWorld(true);
  plane.traverse((o) => {
    if (!o.isMesh || !o.visible || !o.geometry.attributes.position) return;
    const m = new THREE.Matrix4().multiplyMatrices(toCar, o.matrixWorld);
    const pa = o.geometry.attributes.position;
    for (let i = 0; i < pa.count; i++) {
      v.fromBufferAttribute(pa, i).applyMatrix4(m);
      pts.push(v.x, (v.y - RAIL) / high, v.z);
    }
  });
  // A scout on two floats has the car's arms spread out under them.
  const spread = floatSpread(pts, wide);
  const body = new THREE.Mesh(carGeometry(spread, wide), M.gunDark);
  body.name = 'catapult car';
  body.position.y = RAIL;
  body.scale.y = high;
  car.add(body);
  plane.position.y += restOnCar(pts, spread, wide) * high;
  return { car, plane, planeY: plane.position.y, planeZ: plane.position.z };
}

// ---- the old drawn catapult ------------------------------------------------
// Kept only for the Shikishima and the Satsuma (`legacy` in their fits), which
// are finished and checked as they are (donotredo): a girder of boxes and a
// plain car, and her scout sat by her box's lowest point.
const OLD_CRADLE = 0.42;

/** The old girder, drawn along +Z in its turntable's frame from `back` to `front`. */
function legacyGirder(g, cat, x, z0, railTop, back, front, cross) {
  if (!cross) {
    // On a pedestal down to her deck, and a turntable on that.
    const deck = deckUnder(g, x, z0, railTop - 0.6);
    const h = Math.max(0.2, railTop - RAIL - deck);
    cyl(g, M.steelDark, 1.3, 1.5, h + 0.05, x, deck + h / 2, z0, 18);
    cyl(cat, M.steelDark, 1.6, 1.75, 0.4, 0, 0.2, 0, 20);
  }
  const len = front - back;
  const mid = (front + back) / 2;
  for (const rail of [-0.6, 0.6]) {
    box(cat, M.steel, 0.24, 0.42, len, rail, RAIL - 0.27, mid);
    box(cat, M.steelDark, 0.3, 0.1, len, rail, RAIL - 0.04, mid);
  }
  const bays = Math.max(2, Math.floor(len / 1.9));
  const bay = (len - 0.6) / bays;
  for (let i = 0; i <= bays; i++) box(cat, M.steel, 1.45, 0.18, 0.24, 0, RAIL - 0.5, back + 0.3 + i * bay);
  for (let i = 0; i < bays; i++) {
    const br = box(cat, M.steel, 0.12, 0.1, bay * 1.15, 0, RAIL - 0.62, back + 0.3 + (i + 0.5) * bay);
    br.rotation.x = i % 2 ? 0.35 : -0.35;
  }
  // The powder charge house at the breech end, and the buffer at the muzzle.
  box(cat, M.steel, 1.7, 1.0, 1.8, 0, RAIL + 0.2, back + 0.9);
  box(cat, M.steelDark, 0.8, 0.6, 0.8, 0, RAIL + 0.9, back + 0.9);
  box(cat, M.gunDark, 0.5, 0.35, 0.7, 0, RAIL + 0.1, front - 0.35);
}

/** The old car on the rails, and her scout on it. */
function legacyCarAndScout(cat, aero, a) {
  const car = new THREE.Group();
  car.position.set(0, 0, a + WEIGHT[aero]);
  car.userData.dynamic = true;
  cat.add(car);
  box(car, M.gunDark, 1.5, 0.2, 2.8, 0, RAIL + 0.1, 0);
  for (const dz of [-1.0, 1.0]) {
    box(car, M.steelDark, 2.2, 0.14, 0.3, 0, RAIL + OLD_CRADLE - 0.07, dz);
    for (const sx of [-1, 1]) box(car, M.steelDark, 0.1, OLD_CRADLE - 0.2, 0.1, sx * 0.95, RAIL + 0.1 + (OLD_CRADLE - 0.2) / 2, dz);
  }
  const plane = SCOUT[aero](car);
  plane.position.z -= WEIGHT[aero];
  car.updateMatrixWorld(true);
  const bb = new THREE.Box3().setFromObject(plane);
  bb.applyMatrix4(new THREE.Matrix4().copy(car.matrixWorld).invert());
  plane.position.y += RAIL + OLD_CRADLE - bb.min.y;
  return { car, plane, planeY: plane.position.y, planeZ: plane.position.z };
}

/**
 * Fit a ship with working catapults and their scouts, off her `fit`. Returns
 * the deck fitCatapults made, or null for a ship with no fit.
 */
export function fitSeaplanes(g, fit, run, clear = null, turrets = null) {
  if (!fit) return null;
  const roof = fit.on == null ? null : (turrets && turrets[fit.on]) || null;
  const own = fit.own ? takeGirder(g, fit.own) : null;
  cutModel(g, [...(fit.cut || []), ...(fit.own || []), ...(clear || [])], roof);
  const [x0, atY, z0] = fit.at;
  // Rails at a height given, or stood on a pedestal over whatever deck is
  // under the turntable once the model's own catapult is out of the way.
  const railTop = atY ?? deckUnder(g, x0, z0, fit.probe ?? 30) + (fit.lift ?? 1.5);
  const front = fit.front;
  const back = fit.cross ? 0 : fit.back ?? -3;
  // Where her middle is along it; the car is under her weight, ahead of that.
  const a = fit.a ?? (fit.cross ? front * 0.45 : back + 3.6);
  const A = a + WEIGHT[fit.aero];
  const sides = (fit.pair || fit.cross) && !fit.one ? [1, -1] : [fit.sgn ?? 1];
  // How deep her girders are drawn: given (`deep`), or read off what is
  // under them.
  const deep = fit.draw === false || fit.legacy ? 1 : fit.deep ?? girderDepth(g, fit, railTop, back, front);
  const cats = [];
  let planeY = 0;
  let planeZ = 0;
  for (const side of sides) {
    // A pair stowed pointing astern (`astern`) trains out the other way
    // about to come out over its own quarter.
    const sgn = fit.pair && fit.astern ? -side : side;
    const x = fit.pair ? x0 * side : x0;
    const cat = new THREE.Group();
    // The rails stand `RAIL` over the catapult's own frame.
    cat.position.set(x, railTop - RAIL, z0);
    // A pair is each other's mirror image; a cross-deck girder points both
    // ways at once.
    const base = fit.cross ? sgn * Math.PI / 2 : fit.pair && side < 0 ? -fit.base : fit.base;
    cat.rotation.y = base + sgn * (fit.rest ?? 0);
    cat.userData.dynamic = true;
    cat.userData.name = 'catapult';
    cat.userData.deep = deep;
    // On a turret's roof she is the turret's, laid where she stood with the
    // turret as it was built.
    if (roof) {
      g.updateMatrixWorld(true);
      const at = new THREE.Vector3(x, railTop - RAIL, z0).applyMatrix4(g.matrixWorld);
      roof.updateWorldMatrix(true, false);
      cat.position.copy(roof.worldToLocal(at));
      roof.add(cat);
    } else g.add(cat);
    if (fit.legacy) legacyGirder(g, cat, x, z0, railTop, back, front, fit.cross);
    else if (fit.draw !== false) {
      // A cross-deck girder's two arms meet over the one turntable.
      girder(g, cat, fit, { back, front, deep, x, z: z0, railTop, turntable: !fit.cross || side > 0 });
    }
    // Her own girder, hung as it stood when she was built.
    if (own) {
      const hang = new THREE.Group();
      hang.rotation.y = -base;
      for (const mesh of own) { mesh.position.set(-x, -(railTop - RAIL), -z0); hang.add(mesh); }
      cat.add(hang);
    }
    const s = (fit.legacy ? legacyCarAndScout : carAndScout)(cat, fit.aero, a, fit.high, fit.gauge);
    planeY = s.planeY;
    planeZ = s.planeZ;
    cats.push({
      group: cat, car: s.car, plane: s.plane, prop: s.plane.userData.prop, sgn, base, roof, laid: roof ? roof.rotation.y : 0,
    });
    if (roof) cat.rotation.y -= roof.rotation.y;
  }
  const rig = {
    ...RIG, BACK: back, FRONT: front, A,
    STROKE: +(front - 0.7 - A).toFixed(2),
    REST: fit.rest ?? 0, OUT: fit.out ?? 0, PLANE_Y: planeY, PLANE_Z: planeZ,
  };
  return fitCatapults(g, {
    cats, rig, deckY: railTop, catX: x0, catZ: z0, run, aero: fit.aero,
  });
}
