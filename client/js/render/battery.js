// The coast guns, at their real size.
//
// There is no concrete here: what is on the screen is the gun and the mounting
// it stands on. Every gun is a model made for this game off photographs and
// drawings (batteryModel.js, and tankModel.js for the tanks). What is built
// here is only the position round one: the boards a crew stands on, the bags,
// the ready rounds and the spent brass, and the track Gustav stands on.
//
// Nothing floats: every part is carried by the part under it, and anything that
// reaches the ground reaches y = 0 exactly.
//
// Metres throughout. The gun points down +Z, and the ground is y = 0.

import * as THREE from '../../../vendor/three.module.js';
import { BATTERIES } from '../../../shared/batteries.js';
import { mergeStatic, mergeMoving } from './merge.js';
import { M13 } from './rockets.js';
import { buildTank } from './tankModel.js';
import { batteryModel, batteryReady } from './batteryModel.js';

// ------------------------------------------------------------- materials --

const MAT = {
  gunDark: new THREE.MeshLambertMaterial({ color: 0x343a40 }),
  brass: new THREE.MeshLambertMaterial({ color: 0x8f7638 }),
  rust: new THREE.MeshLambertMaterial({ color: 0x6a4326 }),
  olive: new THREE.MeshLambertMaterial({ color: 0x5b6150 }),
  steel: new THREE.MeshLambertMaterial({ color: 0x8c8f90 }),
  copper: new THREE.MeshLambertMaterial({ color: 0x8a5236 }),
  shellYellow: new THREE.MeshLambertMaterial({ color: 0x9c8432 }),
  shellBlack: new THREE.MeshLambertMaterial({ color: 0x23262a }),
  crate: new THREE.MeshLambertMaterial({ color: 0x6d6a4a }),
  crateDark: new THREE.MeshLambertMaterial({ color: 0x5c5a40 }),
  rope: new THREE.MeshLambertMaterial({ color: 0x8b7a58 }),
  timber: new THREE.MeshLambertMaterial({ color: 0x6b5c49 }),
  timberPale: new THREE.MeshLambertMaterial({ color: 0x7f715c }),
  // Hessian, filled and stacked. Two tones so a wall of them is a wall of bags
  // rather than a slab: every other course takes the darker one.
  bag: new THREE.MeshLambertMaterial({ color: 0x9a8c66 }),
  bagDark: new THREE.MeshLambertMaterial({ color: 0x817353 }),
};

// ------------------------------------------------------------ primitives --

function box(g, mat, w, h, d, x, y, z, ry = 0) {
  const m = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), mat);
  m.position.set(x, y, z);
  m.rotation.y = ry;
  g.add(m);
  return m;
}

/** A cylinder on its end. */
function cyl(g, mat, rTop, rBot, h, x, y, z, seg = 20) {
  const m = new THREE.Mesh(new THREE.CylinderGeometry(rTop, rBot, h, seg), mat);
  m.position.set(x, y, z);
  g.add(m);
  return m;
}

// ------------------------------------------------------------------- kit --

/** A round of 8.8 cm standing on its base, 0.93 m of it: brass case, driving bands, shell and time fuse. */
function round_(g, bore, x, y, z, body = MAT.shellYellow) {
  const k = bore / 0.088;
  const turn = (mat, line) => {
    const m = new THREE.Mesh(new THREE.LatheGeometry(line.map(([r, h]) => new THREE.Vector2(r * k, h * k)), 18), mat);
    m.position.set(x, y, z); g.add(m);
  };
  turn(MAT.brass, [[0, 0], [0.055, 0], [0.056, 0.006], [0.051, 0.012], [0.052, 0.02], [0.0505, 0.42], [0.0475, 0.47], [0.0455, 0.569], [0.044, 0.57]]);
  turn(MAT.copper, [[0.044, 0.566], [0.0452, 0.572], [0.0452, 0.588], [0.0435, 0.59], [0.0435, 0.6], [0.0452, 0.602], [0.0452, 0.618], [0.0435, 0.62]]);
  turn(body, [[0.0437, 0.6], [0.0437, 0.72], [0.042, 0.77], [0.037, 0.82], [0.029, 0.865]]);
  turn(MAT.steel, [[0.029, 0.863], [0.0295, 0.875], [0.026, 0.88], [0.017, 0.912], [0.011, 0.928], [0, 0.932]]);
}

/** A howitzer's ammunition, shell and charge apart: `n` shells stood on their bases and their short brass cases behind them. */
function bagged(g, bore, n, x, y, z) {
  const k = bore / 0.1;
  const turn = (mat, line, px, pz) => {
    const m = new THREE.Mesh(new THREE.LatheGeometry(line.map(([r, h]) => new THREE.Vector2(r * k, h * k)), 18), mat);
    m.position.set(px, y, pz); g.add(m);
  };
  for (let i = 0; i < n; i++) {
    const sx = x + (i % 2) * 0.17, sz = z - (i >> 1) * 0.18 - (i % 2) * 0.05;
    turn(MAT.shellYellow, [[0, 0], [0.043, 0], [0.047, 0.03], [0.049, 0.05]], sx, sz);
    turn(MAT.copper, [[0.049, 0.05], [0.0515, 0.053], [0.0515, 0.066], [0.049, 0.069]], sx, sz);
    turn(MAT.shellYellow, [[0.049, 0.069], [0.0495, 0.2], [0.048, 0.25], [0.042, 0.315], [0.031, 0.37]], sx, sz);
    turn(MAT.steel, [[0.031, 0.368], [0.0315, 0.38], [0.027, 0.386], [0.015, 0.42], [0.007, 0.432], [0, 0.434]], sx, sz);
    turn(MAT.brass, [[0, 0], [0.058, 0], [0.059, 0.005], [0.054, 0.01], [0.0545, 0.02], [0.0525, 0.2], [0.05, 0.2], [0.05, 0.19], [0, 0.19]], sx + 0.42, sz - 0.03);
  }
}

/** What three rounds came up in: boarded sides on battens, a lid on hinges, two catches and rope handles. */
const CRATE = { w: 1.04, h: 0.3, d: 0.42 };
function crate(g, x, y, z, ry) {
  const c = new THREE.Group();
  c.position.set(x, y, z); c.rotation.y = ry;
  const { w, h, d } = CRATE, t = 0.02;
  for (let i = 0; i < 2; i++) {
    const m = i ? MAT.crate : MAT.crateDark, by = 0.03 + 0.115 * i + 0.055;
    for (const s of [-1, 1]) {
      box(c, m, w, 0.11, t, 0, by, s * (d / 2 - t / 2 - 0.02));
      box(c, m, t, 0.11, d - 0.08, s * (w / 2 - t / 2 - 0.001), by, 0);
    }
  }
  box(c, MAT.crateDark, w - 0.02, 0.02, d - 0.06, 0, 0.03, 0);
  for (let i = 0; i < 3; i++) box(c, i % 2 ? MAT.crateDark : MAT.crate, w + 0.02, 0.022, 0.128, 0, 0.271, (i - 1) * 0.132);
  for (const q of [-0.36, 0.36]) {
    box(c, MAT.crateDark, 0.07, 0.03, d - 0.02, q, 0.015, 0);
    box(c, MAT.crateDark, 0.07, 0.018, d - 0.02, q, h - 0.009, 0);
    for (const s of [-1, 1]) box(c, MAT.crateDark, 0.07, 0.24, 0.02, q, 0.14, s * (d / 2 - 0.01));
    box(c, MAT.gunDark, 0.035, 0.1, 0.008, q * 0.55, 0.235, d / 2 - 0.018);
    box(c, MAT.gunDark, 0.05, 0.02, 0.014, q * 0.55, 0.215, d / 2 - 0.014);
    box(c, MAT.gunDark, 0.035, 0.07, 0.008, q * 0.55, 0.245, -d / 2 + 0.018);
  }
  for (const s of [-1, 1]) {
    const rope = new THREE.CatmullRomCurve3([[-0.09, 0.19], [-0.06, 0.13], [0, 0.11], [0.06, 0.13], [0.09, 0.19]].map(([a, b]) => new THREE.Vector3(s * (w / 2 + (Math.abs(a) > 0.08 ? -0.004 : 0.018)), b, a)));
    c.add(new THREE.Mesh(new THREE.TubeGeometry(rope, 10, 0.009, 6), MAT.rope));
  }
  g.add(c);
}

// -------------------------------------------------------------- sandbags --

// A filled bag is about half a metre long and a hand deep. These are laid in a
// bond — every other course offset by half a bag — with each bag turned a
// degree or two off true and settled a centimetre or so, because a revetment
// built of bags all square to one another reads as brickwork. The wobble is
// taken off the bag's own index rather than a random number, so a battery
// looks the same every time it is drawn.

const BAG_W = 0.46;
const BAG_H = 0.2;
const BAG_D = 0.3;
// One filled bag, a metre each way: a cushion, slumped flat where it lies and
// drawn in at its tied ends.
const BAG = (() => {
  const geo = new THREE.BoxGeometry(1, 1, 1, 4, 2, 2);
  const p = geo.attributes.position, n = geo.attributes.normal;
  const v = new THREE.Vector3();
  for (let i = 0; i < p.count; i++) {
    const x = p.getX(i) * 2, y = p.getY(i) * 2, z = p.getZ(i) * 2;
    const end = 1 - 0.34 * x ** 4, side = 1 - 0.22 * z * z;
    v.set(x * (1 - 0.07 * z * z - 0.07 * y * y), y * end * side, z * (1 - 0.2 * x ** 4) * (1 - 0.16 * y * y));
    p.setXYZ(i, v.x / 2, v.y / 2, v.z / 2);
    v.set(x ** 3 * 0.9, y * 1.5, z * 1.1).normalize();
    n.setXYZ(i, v.x, v.y, v.z);
  }
  return geo;
})();

function sandbag(g, x, y, z, ry, i) {
  const m = new THREE.Mesh(BAG, i % 2 ? MAT.bag : MAT.bagDark);
  m.scale.set(
    BAG_W * (1.02 + 0.07 * Math.sin(i * 2.1)),
    BAG_H * (1.08 + 0.1 * Math.sin(i * 1.3)),
    BAG_D * (1.02 + 0.12 * Math.cos(i * 0.7)),
  );
  m.position.set(x, y - 0.012 * Math.sin(i * 3.1), z);
  m.rotation.y = ry + 0.05 * Math.sin(i * 1.7);
  g.add(m);
  m.rotation.z = 0.035 * Math.cos(i * 2.3);
  return m;
}

/**
 * Mark a group as the part of the gun that trains.
 *
 * A coast battery turns its mounting, not its position. The renderer used to
 * rotate the whole built model -- bed, decking, revetment, ammunition and
 * ladders with it -- so a battery coming onto a target dragged its sandbags
 * round with the barrel and its crates orbited the pit. What turns is what the
 * gun turns on and nothing under it.
 *
 * Marked dynamic as well, so the welder that bakes the fixed parts into one
 * mesh per material leaves this and everything under it alone.
 */
function trains(g, node) {
  node.userData.dynamic = true;
  (g.userData.turn || (g.userData.turn = [])).push(node);
  return node;
}

/**
 * The boards a gun crew stands on.
 *
 * A gun pit floors out in mud within a day of being dug, so it is decked --
 * planks on bearers, laid in a ring round the mounting with the pedestal in the
 * middle of it. It is also what stops the ready racks, the crates and the
 * revetment reading as three separate things somebody left on a hillside: they
 * all stand on the same floor, and the floor runs up to the bags.
 */
function duckboards(g, o = {}) {
  const {
    inner = 1.6, outer = 4.2, from = -1.9, to = 1.9, y = 0.035,
  } = o;
  const span = to - from;
  // Short boards laid across the run, in courses out from the mounting -- which
  // is how duckboarding is actually made and, more to the point, how it reads.
  // Laid the other way, as long planks running out from the middle, the deck
  // came out as a fan of wedges: they had to splay to cover the outer edge, and
  // a floor whose boards get wider the further out you go is not a floor.
  const step = Math.max(0.32, (outer - inner) / 11);
  let c = 0;
  for (let r = inner + step * 0.5; r < outer; r += step, c++) {
    const m = Math.max(4, Math.round((span * r) / 0.6));
    const bearer = c % 3 === 0;
    for (let i = 0; i < m; i++) {
      // Every other course offset by half a board, so the joints break.
      const a = from + (span * (i + (c % 2 ? 0.5 : 0.02))) / m;
      if (a > to || a < from) continue;
      const board = box(g, (i + c) % 3 === 1 ? MAT.timber : MAT.timberPale,
        Math.min(0.62, r * span * 0.9 / m), 0.05, step * 0.86,
        Math.sin(a) * r, y, Math.cos(a) * r, a);
      board.rotation.x = 0.008 * Math.sin(i * 1.9 + c);
    }
    // A bearer under every third course, showing at the edge of the boards.
    if (bearer) {
      const n = Math.max(3, Math.round((span * r) / 1.1));
      for (let i = 0; i < n; i++) {
        const a = from + (span * (i + 0.5)) / n;
        box(g, MAT.timber, 0.16, 0.06, step * 1.02,
          Math.sin(a) * r, y - 0.05, Math.cos(a) * r, a);
      }
    }
  }
}

/**
 * Spent cases, thrown clear of the breech and left where they rolled.
 *
 * Fired brass is the one thing that says a gun position has been in action, and
 * at ten metres it is the difference between a model of a gun and a place where
 * men are working one.
 */
function spentCases(g, bore, n, x, z, spread = 1.6, long = 1) {
  // 57 cm of drawn brass, open at the neck and black inside from the charge; a howitzer's is far shorter.
  const k = bore / 0.088, t = k * long, L = 0.57 * t;
  const line = [[0, 0], [0.055, 0], [0.056, 0.006], [0.051, 0.012], [0.052, 0.02], [0.0505, 0.42], [0.0475, 0.47], [0.0455, 0.57], [0.0435, 0.57]];
  const outside = new THREE.LatheGeometry(line.map(([r, h]) => new THREE.Vector2(r * k, h * t - L / 2)), 14);
  const inside = new THREE.LatheGeometry([[0.0435, 0.57], [0.0435, 0.3], [0, 0.3]].map(([r, h]) => new THREE.Vector2(r * k, h * t - L / 2)), 12);
  for (let i = 0; i < n; i++) {
    const a = i * 2.399;
    const rr = spread * Math.sqrt((i + 0.5) / n);
    const c = new THREE.Group();
    c.add(new THREE.Mesh(outside, MAT.brass), new THREE.Mesh(inside, MAT.gunDark));
    c.position.set(x + Math.sin(a) * rr, 0.054 * k, z + Math.cos(a) * rr);
    g.add(c);
    c.rotation.z = Math.PI / 2;
    c.rotation.y = a * 1.7;
  }
}

/**
 * A revetment curved round the front of a mounting: courses of bags on a
 * shrinking radius, so the wall leans back into itself the way a real one does.
 */
function sandbagArc(g, o) {
  const {
    r = 4.0, from = -1.2, to = 1.2, courses = 5, y0 = 0, setback = 0.075,
    z = 0, x = 0, taper = 1,
  } = o;
  let k = 0;
  for (let c = 0; c < courses; c++) {
    const rc = r - c * setback;
    // Each course a bag shorter at each end than the one under it, so the wall
    // walks down to the ground where it finishes. Built with every course the
    // same length it ended in a sheer stack of bags standing in the open with
    // nothing either side of it -- which is what made a revetment read as a
    // piece of wall somebody had dropped rather than as part of the pit.
    const cut = (c * BAG_W * 0.92 * taper) / rc;
    const a0 = from + cut;
    const a1 = to - cut;
    if (a1 - a0 < BAG_W / rc) break;
    const n = Math.max(2, Math.round(((a1 - a0) * rc) / BAG_W));
    for (let i = 0; i <= n; i++) {
      const a = a0 + ((a1 - a0) * (i + (c % 2 ? 0.5 : 0))) / n;
      if (a > a1 + 0.001 || a < a0 - 0.001) continue;
      sandbag(g, x + Math.sin(a) * rc, y0 + BAG_H / 2 + c * (BAG_H - 0.018),
        z + Math.cos(a) * rc, a, k++);
    }
  }
}

// -------------------------------------------------------------- the guns --

/**
 * 8.8 cm Flak 37 on its cruciform platform: the platform stays where it was
 * dug in, the mounting trains on it, and the gun is laid up at readiness for
 * the sky.
 */
function buildFlak88(g, b) {
  const bore = b.caliber / 1000;
  standUp(g, 'flak88', { train: 0.34 });

  // Ready rounds stood in their rack, and the crates more came up in, all of
  // it standing on the ground.
  const rack = new THREE.Group();
  rack.position.set(-2.35, 0, 2.55); rack.rotation.y = 0.72;
  for (const [y, d] of [[0.05, 0.36], [0.42, 0.3]]) {
    for (const s of [-1, 1]) box(rack, MAT.timber, 1.42, 0.07, 0.04, 0, y + 0.02, s * d / 2);
    for (let i = 0; i <= 5; i++) box(rack, MAT.timber, 0.035, 0.06, d, -0.66 + i * 0.264, y + 0.02, 0);
  }
  for (const x of [-0.69, 0.69]) for (const z of [-0.15, 0.15]) box(rack, MAT.timber, 0.06, 0.5, 0.06, x, 0.25, z);
  box(rack, MAT.timber, 1.42, 0.03, 0.36, 0, 0.025, 0);
  for (let i = 0; i < 5; i++) if (i !== 3) round_(rack, bore, -0.528 + i * 0.264, 0.04, 0, i % 2 ? MAT.shellYellow : MAT.shellBlack);
  g.add(rack);
  crate(g, 2.75, 0, -1.55, 0.35);
  crate(g, 3.3, 0, -2.2, 0.2);
  crate(g, 3.0, CRATE.h, -1.88, 0.3);
  // The pit floor, the bags round it, and the brass on the boards. The
  // decking is what ties the ready rack, the crates and the revetment to the
  // gun: they all stand on one floor instead of on bare ground beside it.
  duckboards(g, { inner: 1.5, outer: 4.3, from: -1.95, to: 1.95 });
  sandbagArc(g, { r: 4.35, from: -1.85, to: 1.85, courses: 5 });
  spentCases(g, bore, 9, -1.5, -1.9, 1.5);
}

/**
 * The guns off the models made for this game (batteryModel.js): what trains,
 * what elevates on it, and what runs back when it fires, by the model's own
 * names; how far it is laid up on the gun park; and its stroke in metres.
 */
const MODELLED = {
  // A field howitzer: the whole carriage comes round, trail and all.
  merville: { turn: 'mer_carriage', arm: 'mer_cradle', guns: ['mer_gun'], up: 6, stroke: 0.6, foot: 3.7 },
  longues: { turn: 'lon_mount', arm: 'lon_cradle', guns: ['lon_gun'], up: 4, stroke: 0.45, foot: 1.6 },
  oscarsborg: { turn: 'osc_carriage', guns: ['osc_gun'], slide: 'osc_top', up: 4, stroke: 0.8, foot: 7.1 },
  drum: { turn: 'drum_house', guns: ['drum_gun0', 'drum_gun1'], up: 4, stroke: 1.0, foot: 5.3 },
  todt: { turn: 'todt_house', arm: 'todt_cradle', guns: ['todt_barrel'], up: 4, stroke: 1.05, foot: 12 },
  townsley: { turn: 'tow_carriage', arm: 'tow_cradle', guns: ['tow_gun'], up: 6, stroke: 1.2, foot: 5.9 },
  flak88: { turn: 'flak_mount', arm: 'flak_cradle', guns: ['flak_gun'], up: 26, stroke: 0.7, foot: 3 },
  // No traverse of its own: it was trained by running it round a curve.
  gustav: { arm: 'gus_cradle', guns: ['gus_gun'], up: 11.5, stroke: 1.35, foot: 5.2 },
  // Sixty degrees: where it was fought. It has no training gear to speak of,
  // so nothing on it turns: the vehicle does.
  karl: { arm: 'karl_cradle', guns: ['karl_barrel'], up: 60, stroke: 0.8, foot: 6.4 },
};

/** Stand one up in `g`, its pieces hung so that each moves as it should. */
function standUp(g, id, { train = 0 } = {}) {
  const spec = MODELLED[id];
  const bore = BATTERIES[id].caliber / 1000;
  const model = batteryModel(id);
  const { node, roots } = model;
  for (const r of roots) g.add(r);
  g.userData.foot = Math.max(g.userData.foot || 0, spec.foot);
  if (spec.turn) trains(g, node[spec.turn]).rotation.y = train;
  const up = (spec.up * Math.PI) / 180;
  for (const name of spec.guns) {
    const gun = node[name];
    let arm = spec.arm && node[spec.arm];
    if (!arm) {
      // A gun on trunnions of its own: a cradle for it there, and with it
      // whatever lifts with the gun but does not run back (a turret's buckler).
      arm = new THREE.Group();
      arm.position.copy(gun.position);
      gun.parent.add(arm);
      const stays = node[name.replace('gun', 'buckler')];
      if (stays !== gun && stays) { stays.position.set(0, 0, 0); arm.add(stays); }
    }
    arm.rotation.x = -up;
    // What runs back, on the bore's own line from the trunnions.
    const run = new THREE.Group();
    run.userData.dynamic = true;
    let mouth = run;
    if (spec.slide) {
      // The whole top carriage goes back with the gun, up a slide that rises
      // as it goes: its own line is the slide's, not the bore's.
      const way = new THREE.Group();
      way.rotation.x = SLIDE;
      node[spec.turn].add(way);
      way.add(run);
      const level = new THREE.Group();
      level.rotation.x = -SLIDE;
      run.add(level);
      level.add(node[spec.slide]);
      level.add(arm);
      mouth = new THREE.Group();
      arm.add(mouth);
      gun.position.set(0, 0, 0);
      mouth.add(gun);
    } else {
      gun.position.set(0, 0, 0);
      arm.add(run);
      run.add(gun);
    }
    const box_ = gun.children[0].geometry.boundingBox;
    g.userData.guns.push({ node: run, mouth, arm, muzzleZ: box_.max.z, bore, stroke: spec.stroke });
  }
  return model;
}
// The Oscarsborg carriage's slide, falling a twelfth forward.
const SLIDE = Math.atan(0.083);

/** 10 cm leFH 14/19(t), in the pit its crew dug it into. */
function buildMerville(g, b) {
  const bore = b.caliber / 1000;
  standUp(g, 'merville');
  // The position round it: boards for the crew, the revetment carried round
  // both flanks, and the ammunition on the decking with the rest of it.
  duckboards(g, { inner: 1.3, outer: 3.3, from: -2.2, to: 2.2, y: 0.03 });
  bagged(g, bore, 4, 2.1, 0.03, -1.45);
  box(g, MAT.timber, 0.9, 0.34, 0.44, -2.1, 0.23, -1.5, -0.25);
  crate(g, -2.25, 0.06, 1.15, 0.18);
  sandbagArc(g, { r: 3.85, from: -1.55, to: 1.55, courses: 4 });
  spentCases(g, bore, 5, -1.7, -2.2, 0.8, 0.34);
}

/** 15 cm Tbts KC/36 on its naval centre-pivot mounting. */
function buildLongues(g, b) {
  const bore = b.caliber / 1000;
  standUp(g, 'longues', { train: 0.16 });
  duckboards(g, { inner: 1.0, outer: 3.45, from: -1.95, to: 1.95 });
  sandbagArc(g, { r: 3.6, from: -1.85, to: 1.85, courses: 5 });
  spentCases(g, bore, 7, -1.5, -2.6, 1.0);
}

/** 28 cm Krupp of 1892 on its front-pivot carriage. */
function buildOscarsborg(g) { standUp(g, 'oscarsborg', { train: 0.2 }); }

/** Fort Drum's twin 14-inch turret. */
function buildDrum(g) {
  standUp(g, 'drum');
  // The floor of the well the turret stands in, seen down past its skirt.
  cyl(g, MAT.gunDark, 4.6, 4.6, 0.04, 0, 0.02, 0, 48);
}

/** 38 cm SK C/34 "Siegfried" on its Bettungsschiessgerüst. */
function buildTodt(g) { standUp(g, 'todt'); }

/** Two 16-inch guns on barbette carriages, side by side. */
function buildTownsley(g) {
  for (const s of [-1, 1]) {
    const gun = new THREE.Group();
    gun.position.x = s * 7.2;
    gun.userData.guns = [];
    g.add(gun);
    standUp(gun, 'townsley', { train: -s * 0.03 });
    (g.userData.turn ||= []).push(...gun.userData.turn);
    g.userData.guns.push(...gun.userData.guns);
  }
  g.userData.foot = 7.2 + MODELLED.townsley.foot;
}

// Where the heads of Gustav's rails lie: two ordinary tracks side by side.
const RAILHEAD = 0.74, TRACKS = [-2.05, 2.05], GAUGE = 1.435;

/** A flat-bottomed rail `long` metres long, its head at y = 0. */
function railBar(long) {
  const half = [[0.0625, -0.148], [0.0625, -0.138], [0.012, -0.124], [0.007, -0.11], [0.007, -0.045], [0.033, -0.034], [0.036, -0.006], [0.028, 0]];
  const s = new THREE.Shape([...half, ...half.slice().reverse().map(([x, y]) => [-x, y])].map(([x, y]) => new THREE.Vector2(x, y)));
  return new THREE.ExtrudeGeometry(s, { depth: long, bevelEnabled: false }).translate(0, 0, -long / 2);
}

/** Broken stone from above, 1.4 m square and the same on every edge: each stone a tone of its own, lit from one side, dark between. */
function stones() {
  const N = 256, CELLS = 26, px = new Uint8Array(N * N * 4);
  const rnd = (i, j, k) => { const v = Math.sin(((i + CELLS) % CELLS) * 127.1 + ((j + CELLS) % CELLS) * 311.7 + k * 74.7) * 43758.5453; return v - Math.floor(v); };
  for (let y = 0; y < N; y++) {
    for (let x = 0; x < N; x++) {
      const u = (x / N) * CELLS, v = (y / N) * CELLS, cu = Math.floor(u), cv = Math.floor(v);
      let a = 9, b = 9, s = 0, dx = 0, dy = 0;
      for (let j = -1; j <= 1; j++) {
        for (let i = -1; i <= 1; i++) {
          const ex = cu + i + 0.15 + 0.7 * rnd(cu + i, cv + j, 1) - u, ey = cv + j + 0.15 + 0.7 * rnd(cu + i, cv + j, 2) - v;
          const d = Math.hypot(ex, ey) * (0.8 + 0.5 * rnd(cu + i, cv + j, 3));
          if (d < a) { b = a; a = d; s = rnd(cu + i, cv + j, 4); dx = ex; dy = ey; } else if (d < b) b = d;
        }
      }
      const gap = Math.min(1, (b - a) * 3.2), t = (0.42 + 0.5 * s) * (0.18 + 0.82 * gap) * (1 + 0.45 * (dx - dy));
      px.set([t * 250, t * (238 - 14 * s), t * (222 - 26 * s), 255].map((q) => Math.max(0, Math.min(255, q))), (y * N + x) * 4);
    }
  }
  const tex = new THREE.DataTexture(px, N, N);
  tex.wrapS = tex.wrapT = THREE.RepeatWrapping;
  tex.colorSpace = THREE.SRGBColorSpace;
  tex.magFilter = THREE.LinearFilter; tex.minFilter = THREE.LinearMipmapLinearFilter;
  tex.generateMipmaps = true; tex.anisotropy = 8; tex.needsUpdate = true;
  return tex;
}

/** A bank of it `long` by `wide`, its top at `y`, falling to the ground all round. */
function ballast(long, wide, y) {
  const nx = 40, nz = 210, run = 1.1;
  const geo = new THREE.PlaneGeometry(wide + run * 2, long + run * 2, nx, nz).rotateX(-Math.PI / 2);
  const p = geo.attributes.position, uv = geo.attributes.uv, c = new Float32Array(p.count * 3);
  const rnd = (i, k) => { const v = Math.sin(i * 127.1 + k * 311.7) * 43758.5453; return v - Math.floor(v); };
  for (let i = 0; i < p.count; i++) {
    const x = p.getX(i), z = p.getZ(i);
    const out = Math.max(Math.abs(x) - wide / 2, Math.abs(z) - long / 2) / run;
    const edge = out > 0.999;
    uv.setXY(i, x / 1.4, z / 1.4);
    p.setXYZ(i, x, edge ? -0.06 : y * (1 - Math.max(0, out)) + (rnd(i, 2) - 0.6) * 0.05, z);
    // Browner where brake dust and oil fall between the rails, earthier at the foot.
    const oil = Math.max(...TRACKS.map((t) => Math.exp(-(((x - t) / 0.75) ** 2)))), foot = Math.max(0, out);
    const v = 0.72 + 0.16 * rnd(Math.floor(i / 7), 4);
    c.set([v * (1 - 0.3 * oil - 0.25 * foot), v * (0.97 - 0.42 * oil - 0.3 * foot), v * (0.9 - 0.5 * oil - 0.42 * foot)], i * 3);
  }
  geo.setAttribute('color', new THREE.BufferAttribute(c, 3));
  geo.computeVertexNormals();
  return geo;
}
let STONE = null;
const SHINE = new THREE.MeshPhongMaterial({ color: 0x8d9092, specular: 0x9aa0a4, shininess: 60 });

/**
 * Schwerer Gustav: eighty centimetres of bore on eighty wheels, on two tracks
 * laid side by side. Its carriage gave the barrel no traverse, so nothing here
 * turns; the barrel is laid up as she stood at Sevastopol.
 */
function buildGustav(g) {
  const LONG = 62;
  const add = (geo, mat, x, y, z) => { const m = new THREE.Mesh(geo, mat); m.position.set(x, y, z); g.add(m); return m; };
  STONE ||= new THREE.MeshLambertMaterial({ vertexColors: true, map: stones() });
  add(ballast(LONG, 7.6, 0.47), STONE, 0, 0, 0);
  const bar = railBar(LONG);
  for (const t of TRACKS) {
    for (let i = 0; i < 100; i++) {
      const z = (i - 49.5) * 0.61, k = i * 1.7 + t;
      // One in three was a new one: the tracks were laid for her in a few weeks.
      box(g, i % 3 ? MAT.timber : MAT.timberPale, 2.55 + 0.05 * Math.sin(k * 3), 0.17, 0.25, t + 0.02 * Math.sin(k * 5), RAILHEAD - 0.248, z, 0.008 * Math.sin(k));
      for (const s of [-1, 1]) box(g, MAT.rust, 0.34, 0.018, 0.16, t + (s * (GAUGE + 0.066)) / 2, RAILHEAD - 0.156, z);
    }
    for (const s of [-1, 1]) {
      const x = t + (s * (GAUGE + 0.066)) / 2;
      add(bar, MAT.rust, x, RAILHEAD, 0);
      // The way the wheels have polished along the head.
      box(g, SHINE, 0.05, 0.004, LONG, x, RAILHEAD, 0);
      // Fishplates where the lengths are joined.
      for (let z = -27; z <= 27; z += 13.5) for (const q of [-1, 1]) box(g, MAT.gunDark, 0.022, 0.07, 0.72, x + q * 0.02, RAILHEAD - 0.08, z);
    }
  }
  const her = new THREE.Group();
  her.position.y = RAILHEAD;
  g.add(her);
  her.userData.guns = g.userData.guns;
  const { seats, copy } = standUp(her, 'gustav');
  g.userData.foot = her.userData.foot;
  for (const at of seats.gus_bogie.slice(1)) {
    const b = copy('gus_bogie');
    b.name = 'gus_bogie';
    b.position.set(...at);
    her.add(b);
  }
}

/** 60 cm Mörser Gerät 040, "Karl", on its own tracks. */
function buildKarl(g) { standUp(g, 'karl'); }

// ----------------------------------------------------------- the Katyusha --

// The elevating screw: its foot on the turning frame and its head on the rack,
// each in the frame of the piece that carries it (y up, z forward).
const SCREW = { foot: [0.2, 1.09], head: [0.529, 1.944] };

/**
 * BM-13-16 on the ZiS-6: eight guide rails over the back of a lorry, a rocket
 * above and below each.
 *
 * The lorry trains as a whole, because the rails only swing ten degrees on it.
 * The rack lifts on its hinge by one long screw, whose two halves are laid in
 * line between their pins every time it moves; and each rocket is a part of
 * its own, because each one leaves on its own.
 */
function buildKatyusha(g) {
  const { node, roots, seats, copy } = batteryModel('katyusha');
  for (const r of roots) g.add(r);
  const car = node.kat_truck, arm = node.kat_rack;
  trains(g, car);
  g.userData.foot = 3.4;

  arm.remove(node.kat_rocket);
  const rockets = seats.kat_rocket.map(([x, y, z], i) => {
    const r = new THREE.Group();
    r.userData.dynamic = true;
    r.position.set(x, y, z + M13.length / 2);
    const body = copy('kat_rocket');
    body.position.z = -M13.length / 2;
    r.add(body);
    arm.add(r);
    return { node: r, home: r.position.clone(), studs: i < 8 ? -1 : 1, rail: i % 8, top: i < 8 };
  });
  // The order they go in: from the outside rails inward, alternating sides,
  // top before bottom -- so the pack never takes all its recoil on one side.
  const order = [];
  for (const top of [true, false]) {
    for (const r of [0, 7, 1, 6, 2, 5, 3, 4]) order.push(rockets.findIndex((q) => q.rail === r && q.top === top));
  }

  const front = arm.children[0].geometry.boundingBox.max.z;
  const launcher = {
    root: car,
    arm,
    rockets,
    order,
    // Rail elevation on the march and to fire, in radians.
    travel: (3.8 * Math.PI) / 180,
    fire: 0.55,
    rail: front,
    /** How far a rocket has to run from where it sits to the end of its rail. */
    railAhead: (r) => front - r.home.z + M13.length * 0.2,
    /** One rocket, for the one that is away. */
    round: () => {
      const r = new THREE.Group();
      const body = copy('kat_rocket');
      body.position.z = -M13.length / 2;
      r.add(body);
      return r;
    },
    /** Lay the rails at `elev`. */
    pose(elev) {
      arm.rotation.x = -elev;
      const [hy, hz] = SCREW.head, [fy, fz] = SCREW.foot;
      const c = Math.cos(elev), s = Math.sin(elev);
      const lean = Math.atan2(arm.position.y + hy * c + hz * s - fy, arm.position.z + hz * c - hy * s - fz);
      node.kat_screw.rotation.x = -lean;
      node.kat_rod.rotation.x = elev - lean;
    },
  };
  launcher.pose(launcher.travel);
  g.userData.launcher = launcher;
}

const BUILDERS = {
  // The tanks, made in Blender for the game (see tankModel.js).
  sherman: buildTank('sherman'),
  tiger: buildTank('tiger'),
  chiha: buildTank('chiha'),
  t34: buildTank('t34'),
  flak88: buildFlak88,
  merville: buildMerville,
  longues: buildLongues,
  katyusha: buildKatyusha,
  oscarsborg: buildOscarsborg,
  drum: buildDrum,
  todt: buildTodt,
  townsley: buildTownsley,
  karl: buildKarl,
  gustav: buildGustav,
};

/**
 * Build one gun, ready to be stood on the ground at y = 0.
 *
 * @returns {{group: THREE.Group, span: number, focusY: number}}
 */
/**
 * Every piece of a gun, unwelded, with its box in the gun's own frame.
 *
 * `buildBattery` welds the whole thing down to one mesh per material, which is
 * what you want on a battlefield and useless for asking whether any single
 * piece of it is standing in mid-air. This builds the same gun and hands back
 * the parts, so that question can be asked -- and answered in a check that runs
 * every time, rather than by somebody noticing a floating sandbag.
 */
export function batteryParts(id) {
  const b = BATTERIES[id] || BATTERIES.longues;
  const group = new THREE.Group();
  group.userData.guns = [];
  (BUILDERS[id] || buildLongues)(group, b);
  group.updateMatrixWorld(true);
  const parts = [];
  group.traverse((o) => {
    if (!o.isMesh || !o.geometry) return;
    o.geometry.computeBoundingBox();
    // A tank's wheels and links are one mesh a kind, stood in many places.
    const seat = new THREE.Matrix4();
    for (let i = 0; i < (o.isInstancedMesh ? o.count : 1); i++) {
      const bb = o.geometry.boundingBox.clone();
      if (o.isInstancedMesh) { o.getMatrixAt(i, seat); bb.applyMatrix4(seat); }
      bb.applyMatrix4(o.matrixWorld);
      parts.push({
        name: o.name || o.parent?.name || '',
        min: [bb.min.x, bb.min.y, bb.min.z],
        max: [bb.max.x, bb.max.y, bb.max.z],
      });
    }
  });
  return parts;
}

export function buildBattery(id) {
  const b = BATTERIES[id] || BATTERIES.longues;
  const group = new THREE.Group();
  group.userData.guns = [];
  // Its model still on the way down: the ground it will stand on, for now.
  if (!batteryReady(id)) {
    return { group, foot: b.span * 0.3, turn: [], guns: [], launcher: null, span: b.span, focusY: 2, pending: true };
  }
  (BUILDERS[id] || buildLongues)(group, b);
  // Nothing on these moves once it is built, so the whole gun welds down to one
  // mesh per material — several hundred pieces becoming a dozen draw calls.
  mergeStatic(group);
  // And inside every part of her that moves. A mounting is welded in its own
  // frame, so it goes on training and elevating exactly as it did and costs
  // two draw calls instead of a hundred. See mergeMoving.
  mergeMoving(group);
  // And inside the parts that ask for it: a lorry that trains as a whole, and
  // its rails, shutters and rockets, each welded in its own frame and the
  // innermost first, so each goes on moving as it did and costs a few draw
  // calls instead of a few hundred.
  const welds = [];
  group.traverse((o) => { if (o.userData.weld) welds.push(o); });
  const depth = (o) => { let k = 0; for (let p = o; p; p = p.parent) k++; return k; };
  welds.sort((p, q) => depth(q) - depth(p));
  for (const w of welds) mergeStatic(w);
  group.updateMatrixWorld(true);
  let bb = new THREE.Box3().setFromObject(group);
  // Shift the whole gun so its middle is over the origin. The camera orbits
  // that origin, and a gun whose muzzle reaches twelve metres one way and five
  // the other is framed off-centre otherwise — which is how a barrel ends up
  // running off the side of the screen.
  const cx = (bb.min.x + bb.max.x) / 2;
  const cz = (bb.min.z + bb.max.z) / 2;
  // Not a tank: it is drawn about the middle of its hull, which is the
  // point it drives and turns about, whatever its gun reaches out to.
  if (!group.userData.tank) for (const child of group.children) { child.position.x -= cx; child.position.z -= cz; }
  group.updateMatrixWorld(true);
  bb = new THREE.Box3().setFromObject(group);
  // What the gun stands on, in metres from its middle: the furthest anything
  // low enough to be resting on the ground reaches out. The barrel is left out
  // of it -- a twenty-metre muzzle is in the air, and the platform under the
  // gun has no business being twenty metres wide because of it.
  let foot = group.userData.foot || 0;
  const low = Math.max(2.5, (bb.max.y - bb.min.y) * 0.45);
  for (const child of group.children) {
    const a = child.geometry?.attributes?.position;
    if (!a) continue;
    for (let i = 0; i < a.count; i++) {
      if (a.getY(i) > low) continue;
      const d = Math.hypot(a.getX(i) + child.position.x, a.getZ(i) + child.position.z);
      if (d > foot) foot = d;
    }
  }
  return {
    group,
    foot,
    // What turns when the battery trains: the mounting above the racer, and
    // nothing under it. Two of them on a two-gun emplacement.
    turn: group.userData.turn || [],
    // The recoiling masses, for the scene to fire and to run back.
    guns: group.userData.guns,
    // A rocket launcher's rails, rockets and shutters, or null.
    launcher: group.userData.launcher || null,
    // A tank's tracks: how far each has gone, left and right, in metres.
    roll: group.userData.roll || null,
    // The gun's real extent now that there is no concrete round it to inflate
    // the box: whichever of the declared span and the measured one is larger,
    // so a barrel that runs out further than expected is still in the frame.
    span: Math.max(b.span, bb.max.x - bb.min.x, bb.max.z - bb.min.z),
    // Looked at a little above the middle of it, which for most of these is the
    // trunnions and for the railway gun is its deck.
    focusY: bb.min.y + (bb.max.y - bb.min.y) * 0.45,
  };
}
