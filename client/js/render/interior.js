// The inside of a warship.
//
// Every hull in the game was a shell with nothing behind the plating: open her
// up -- and now that compartments can be blown out of her, you can -- and you
// were looking through her at the sea on the far side. A ship is not a shape,
// she is a box divided into a hundred smaller boxes, and what is in them is
// the reason the shape is that shape: the machinery amidships is why she is
// widest there, the magazines are under the turrets because that is the
// shortest way for a shell to travel, and the steering gear is right aft
// because that is where the rudder is.
//
// This builds that inside for any hull, out of the hull's own lines. It is
// given the three functions every ship in the yard already has -- her
// half-breadth at a station and a height, her keel and her sheer -- and it
// fits her decks, her bulkheads and her machinery to them. So a Fletcher gets
// a destroyer's two boiler rooms and a Hipper gets a cruiser's three, at the
// heights and breadths those ships actually have, without any of it being
// typed out twice.
//
// It is all inside the plating, so none of it is visible until something takes
// the plating off. That is what it is for.

import * as THREE from '../../../vendor/three.module.js';
import { sectionAt } from '../../../shared/sim.js';
import { MODERN_SHIPS, SHIP_CLASSES } from '../../../shared/ships.js';
import { compartmentsOf } from '../../../shared/bulkheads.js';
import { box, cyl, tubeZ, tubeX } from './shipkit.js';
import { interiorModel } from './interiorModel.js';
import { INSIDE_GAPS } from './insideGaps.js';
import { BRIDGES, SAME_BRIDGE } from './bridgeSpots.js';

// The yard's own colours: painted bulkheads, dark deck plating, machinery in
// oiled steel, and the red lead they primed everything with.
const P = {
  deck: 0x4a4f55,          // deck plating, worn
  bulkhead: 0x9aa19f,      // painted white-grey, as every mess deck was
  frame: 0x6b7178,         // frames and beams
  machine: 0x35393e,       // turbines, gearing, condensers
  boiler: 0x25282c,        // boiler casings
  pipe: 0x7d746a,          // steam pipes, lagged
  shell: 0x7a6a3e,         // brass-cased ammunition
  cordite: 0x5c5344,       // charge cases
  cable: 0x2f3338,         // anchor cable
  oil: 0x1a1d20,           // tank tops and bilges
  red: 0x6d3a2c,           // red lead below the waterline
};
const MATS = {};
const mat = (c) => {
  // Both faces: a deck or a bulkhead seen from underneath or from the far
  // side through a hole is still steel, not a window onto the sea.
  if (!MATS[c]) MATS[c] = new THREE.MeshLambertMaterial({ color: c, side: THREE.DoubleSide });
  return MATS[c];
};
const M = new Proxy({}, { get: (_, k) => mat(P[k]) });
// And the one her modelled machinery is drawn with: painted at its corners
// off the model's own colours (see interiorModel.js), lit the same way.
const painted = () => {
  if (!MATS.painted) {
    MATS.painted = new THREE.MeshLambertMaterial({ color: 0xffffff, vertexColors: true, side: THREE.DoubleSide });
  }
  return MATS.painted;
};

/**
 * One of the modelled fittings -- a boiler, a turbine, a rack of shells --
 * stood on the floor at (x, y, z) and fitted inside a room `w` wide, `h` high
 * and `d` long, turned `turn` quarter turns about the vertical first.
 *
 * Kept to its own proportions as far as the room lets it be, and stretched
 * along an axis by no more than `give` over that: a boiler room is the shape
 * it is, and a boiler squeezed into a destroyer's is still a boiler, not a
 * pancake. Returns the size it came out at, [w, h, d], or null if there is no
 * model of that kind -- the caller then builds its own.
 */
function fitted(g, kind, w, h, d, x, y, z, { turn = 0, give = 0.3 } = {}) {
  const m = interiorModel(kind);
  if (!m || w <= 0 || h <= 0 || d <= 0) return null;
  const q = ((turn % 4) + 4) % 4;
  const [ex, ey, ez] = q % 2 ? [m.size[2], m.size[1], m.size[0]] : m.size;
  let sx = w / ex, sy = h / ey, sz = d / ez;
  const s = Math.min(sx, sy, sz);
  sx = Math.min(sx, s * (1 + give));
  sy = Math.min(sy, s * (1 + give));
  sz = Math.min(sz, s * (1 + give));
  const o = new THREE.Mesh(m.geometry, painted());
  const bb = m.geometry.boundingBox;
  // Its own scale is along its own axes, which a quarter turn swaps.
  o.scale.set(q % 2 ? sz : sx, sy, q % 2 ? sx : sz);
  o.rotation.y = (q * Math.PI) / 2;
  o.updateMatrix();
  // Stood on the floor and centred where it was asked for, wherever the
  // model's own box sits about its origin.
  const c = new THREE.Vector3((bb.min.x + bb.max.x) / 2, bb.min.y, (bb.min.z + bb.max.z) / 2)
    .applyMatrix4(o.matrix);
  o.position.set(x - c.x, y - c.y, z - c.z);
  g.add(o);
  return [ex * sx, ey * sy, ez * sz];
}

/** Whether a material is one her insides are drawn with -- they are welded
 *  in with the rest of her, so this is how they are told apart. */
export function isInteriorMaterial(m) {
  if (!m) return false;
  for (const k in MATS) if (MATS[k] === m) return true;
  return false;
}

/** One of the materials her insides are drawn with: every one is the same shader. */
export function interiorMaterial() { return mat(P.red); }

/**
 * A plate cut to the shape of the hull at one height.
 *
 * A deck is not a rectangle: it is the waterplane at that height, and forward
 * it comes to a point. Built as a strip of quads down the centreline out to
 * the shell on each side, so it fills the hull exactly however fine her ends
 * are.
 */
function platform(g, m, hull, y, t0, t1, inset = 0.10, steps = 26) {
  // Clipped to where the hull actually reaches this height. Her keel rises at
  // both ends, so a deck laid at one height from stem to stern runs out under
  // the counter and out through the forefoot -- which is a plate hanging in
  // the water below an undamaged ship.
  const has = (t) => y > hull.keelY(t) + 0.25 && y < hull.sheer(t);
  let ta = t0;
  let tb = t1;
  const step = (t1 - t0) / 400;
  while (ta < t1 && !has(ta)) ta += step;
  while (tb > ta && !has(tb)) tb -= step;
  if (tb - ta < Math.abs(t1 - t0) * 0.02) return null;
  const pos = [];
  const idx = [];
  let n = 0;
  let prev = null;
  const span = (tb - ta) / steps;
  for (let i = 0; i <= steps; i++) {
    const t = ta + ((tb - ta) * i) / steps;
    const z = hull.zAt ? hull.zAt(t, y) : (t * hull.loa) / 2;
    // Held off the shell by a fraction of the breadth rather than a fixed
    // margin, so a deck reads as a deck at any scale -- and so that looking in
    // through a hole in her side you can see the layers of her rather than one
    // solid slab with the edges of the plates flush to the plating.
    //
    // And cut to the narrowest the hull gets between this vertex and the next
    // rather than to the width at the vertex itself. The edge of the plate is
    // a straight line from one vertex to the next, and her waterline aft is
    // hollow: a straight line between two points on a hollow curve lies
    // outside it, which puts the corner of the deck through her quarter.
    const w = narrowBetween(hull, t, y, span);
    const half = Math.max(0, w * (1 - inset));
    // Under her deck all the way across, where the hull says how high her
    // deck is at every point of it: a run of plate that would stand above it
    // -- where her weather deck steps down -- is left out.
    if (hull.roofAt && [-half, -half / 2, 0, half / 2, half].some((x) => hull.roofAt(x, z) < y + 0.3)) { prev = null; continue; }
    const a = n;
    pos.push(-half, y, z, half, y, z);
    n += 2;
    if (prev !== null) idx.push(prev, prev + 1, a, prev + 1, a + 1, a);
    prev = a;
  }
  if (n < 4) return null;
  const geo = new THREE.BufferGeometry();
  geo.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3));
  geo.setIndex(idx);
  geo.computeVertexNormals();
  const o = new THREE.Mesh(geo, m);
  o.material = m;
  // Seen from above and from below: you are looking down into her through a
  // hole in the side, and a single-sided deck is a deck that is not there.
  o.material.side = THREE.DoubleSide;
  g.add(o);
  return o;
}

/**
 * A transverse bulkhead: the ship's section at one station, filled in.
 *
 * These are the divisions the whole damage model is written in terms of -- a
 * compartment is the space between two of them -- so they are put exactly
 * where the simulation's compartment boundaries are rather than wherever looks
 * right. Open her up and the bulkhead you are looking at is the one the
 * flooding stopped at.
 */
function bulkhead(g, m, hull, t, yTop, tris = null, steps = 14) {
  const z = hull.zAt ? hull.zAt(t, 0) : (t * hull.loa) / 2;
  const keel = hull.keelY(t);
  // A transverse bulkhead is a flat plane at one distance along her, but a
  // station is not: her stem and her counter are raked, so the station that
  // stands at this z near the keel is not the one that stands here at the
  // waterline. Each row of the bulkhead is measured at the station its own
  // height belongs to, or the bottom of a bulkhead well aft is cut to the
  // breadth of a part of the ship several metres further forward -- which is
  // wider, and shows through her quarter.
  const stationFor = hull.zAt
    ? (y) => stationAt(hull, z, y)
    : () => t;
  const pos = [];
  const idx = [];
  let prev = null;
  let n = 0;
  const rise = (yTop - keel) / steps;
  const ys = [];
  const halves = [];
  for (let i = 0; i <= steps; i++) {
    const y = keel + ((yTop - keel) * i) / steps;
    // The narrowest she gets between this row of the bulkhead and the next,
    // for the same reason a deck is cut to the narrowest along it: the edge
    // between two rows is a straight line, and her section is not.
    let w = Infinity;
    for (let k = -1; k <= 1; k++) {
      const q = y + (rise * k) / 2;
      w = Math.min(w, hull.shellAt(stationFor(q), q));
    }
    ys.push(y);
    halves.push(Math.max(0, w - 0.2));
  }
  // Below the waterline a hull only widens as it goes up -- that is what a
  // keel is -- so no row down there may be wider than the one above it. It is
  // a last check on the measurement rather than on the ship: right down in the
  // skeg there is so little plating that a ray can miss it altogether, and a
  // guess made where nothing was measured has no business being wider than the
  // place just above where something was.
  for (let i = halves.length - 2; i >= 0; i--) {
    if (ys[i] < 0) halves[i] = Math.min(halves[i], halves[i + 1]);
  }
  // And held to the plating itself, both sides, where her lines are fuller
  // than she is; and begun above any open water under her there. Between a
  // pair of skegs, or in the tunnel of a flat stern, her section is not one
  // shape but two with the sea between them, and a bulkhead cut to the
  // outside of it stood in that sea for anyone alongside to look at.
  let first = 0;
  if (tris) {
    const slab = slabsOf(tris).get(Math.floor(z));
    for (let i = 0; i < halves.length; i++) {
      for (const dy of [-0.25, 0, 0.25]) {
        const sp = spanAt(tris, slab, ys[i] + dy * rise, z);
        if (sp) halves[i] = Math.max(0, Math.min(halves[i], sp.hi - 0.2, -sp.lo - 0.2));
      }
      for (const f of [-0.9, -0.6, -0.3, 0, 0.3, 0.6, 0.9]) {
        if (undersideAt(tris, slab, f * halves[i], z) > ys[i] + 0.15) { first = i + 1; break; }
      }
    }
    if (first > halves.length - 3 || halves[halves.length - 1 - 2] < 0.4) return null;
  }
  for (let i = first; i < halves.length; i++) {
    const y = ys[i];
    const half = halves[i];
    const a = n;
    pos.push(-half, y, z, half, y, z);
    n += 2;
    if (prev !== null) idx.push(prev, prev + 1, a, prev + 1, a + 1, a);
    prev = a;
  }
  const geo = new THREE.BufferGeometry();
  geo.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3));
  geo.setIndex(idx);
  geo.computeVertexNormals();
  const o = new THREE.Mesh(geo, m);
  o.material.side = THREE.DoubleSide;
  g.add(o);
  return o;
}

/**
 * The narrowest the hull gets within half a step either side of a station.
 *
 * Anything drawn as a strip of quads has straight edges between its vertices,
 * and a straight line between two points on a hollow curve -- which is what
 * her run aft is -- lies outside the curve. Cutting each vertex to the
 * narrowest section it is responsible for keeps the whole edge inside her.
 */
function narrowBetween(hull, t, y, span) {
  let w = Infinity;
  for (let k = -2; k <= 2; k++) {
    const q = Math.max(-1, Math.min(1, t + (span * k) / 4));
    w = Math.min(w, hull.shellAt(q, y));
  }
  return Math.max(0, w);
}

/** Where amidships is at a station, in metres, for placing things by eye. */
function zOf(hull, t) {
  return hull.zAt ? hull.zAt(t, 0) : (t * hull.loa) / 2;
}

/**
 * Which station a point belongs to, given how far along her it is and how high.
 *
 * Her stem and her counter are raked, so a point three metres up at the bow is
 * a good deal further forward than a point on the waterline at the same
 * station. Everything inside her that is placed by a fore-and-aft distance has
 * to be turned back into a station at its own height, or it is placed against
 * the wrong part of the hull -- which at the ends means outside it.
 */
function stationAt(hull, z, y) {
  if (!hull.zAt) return Math.max(-1, Math.min(1, z / (hull.loa / 2)));
  let lo = -1.02;
  let hi = 1.02;
  for (let i = 0; i < 26; i++) {
    const mid = (lo + hi) / 2;
    if (hull.zAt(mid, y) < z) lo = mid; else hi = mid;
  }
  return Math.max(-1, Math.min(1, (lo + hi) / 2));
}

/**
 * The widest a box of this height and length can be at this point in her, or
 * zero if it does not fit there at all.
 *
 * Checked at every corner, at the station each corner really belongs to.
 */
function roomAt(hull, z, dz, y0, y1) {
  let w = Infinity;
  // Seven heights rather than three. A frame three metres tall checked at its
  // top, middle and bottom clears the plating at all three and still comes out
  // through the turn of the bilge in between, because that is where the hull
  // stops being a straight line.
  for (let i = 0; i <= 6; i++) {
    const y = y0 + ((y1 - y0) * i) / 6;
    for (const dd of [-dz, 0, dz]) {
      const t = stationAt(hull, z + dd, y);
      if (y < hull.keelY(t) + 0.2 || y > hull.sheer(t) - 0.2) return 0;
      w = Math.min(w, hull.shellAt(t, y));
    }
  }
  return Math.max(0, w);
}

/**
 * The narrowest the hull gets between two heights at a station.
 *
 * Anything drawn as a box has to fit inside her over the whole of its own
 * height, not just at the middle of it. Sized off the middle -- which is what
 * this is here to stop -- a bulkhead the full breadth of the ship at its waist
 * has its bottom corners out through the plating, because the hull is tucking
 * in towards the keel down there. That is what the pale ticks showing under
 * an undamaged hull were.
 */
function narrowest(hull, t, y0, y1) {
  let w = Infinity;
  for (let i = 0; i <= 6; i++) {
    w = Math.min(w, hull.shellAt(t, y0 + ((y1 - y0) * i) / 6));
  }
  return Math.max(0, w);
}

/**
 * How far aft, and how far forward, she still has this much depth.
 *
 * A shaft, a floor plate or a length of pipe run out to a fixed station goes
 * through the bottom of her at the ends, where the keel is rising towards the
 * counter and the forefoot. Everything long asks this instead.
 */
function reachAt(hull, y, dir, needHalf = 0, thick = 0) {
  let t = 0;
  for (let i = 0; i <= 200; i++) {
    const q = dir * (i / 200);
    if (hull.keelY(q) > y - thick - 0.35) break;
    // And enough breadth for whatever is being run out there. A shaft has
    // depth under it a long way aft and no room beside it, so the keel alone
    // is not the question.
    //
    // `thick` is how deep the thing is, top to bottom: a shaft is a metre and
    // a half through, and her quarter tucks in so fast down there that the
    // bottom of the tube is out through the plating while its axis is still
    // half a metre inside. Measured over its own depth, the way anything else
    // drawn as a solid is.
    const room = thick
      ? narrowest(hull, q, y - thick, y + thick)
      : hull.shellAt(q, y);
    if (needHalf && room < needHalf + 0.4) break;
    t = q;
  }
  return t;
}

/** The same, over a length of her as well as a height: for anything long. */
function fits(hull, t0, t1, y0, y1) {
  let w = Infinity;
  for (let i = 0; i <= 6; i++) {
    w = Math.min(w, narrowest(hull, t0 + ((t1 - t0) * i) / 6, y0, y1));
  }
  return Math.max(0, w);
}

/**
 * Her machinery: boilers forward of the turbines, on the centreline, with the
 * uptakes going up to wherever her funnels are.
 *
 * The arrangement is the one every steam warship of the period had. Boilers
 * make the steam; the uptakes take the smoke up; the turbines take the steam
 * and turn the shafts; the shafts run aft through the after compartments to
 * the screws. It is laid out to the machinery space the hull actually has, so
 * a destroyer gets two boilers to a battleship's eight.
 */
/** Where her machinery (see `machinery`) leaves room for a bulkhead across her, aft to forward. */
function machineryGaps(hull) {
  const z0 = zOf(hull, -0.20), z1 = zOf(hull, 0.20);
  const len = z1 - z0;
  const bz1 = z0 + len * 0.62;
  const rows = Math.max(1, Math.round(Math.max(2, Math.min(8, Math.round(hull.loa / 34))) / 2));
  const out = [];
  for (let i = 0; i < rows; i++) out.push(z0 + ((bz1 - z0) * i) / rows);
  out.push(bz1 + 0.6, z1);
  return out;
}

function machinery(g, hull, sole, top) {
  const t0 = -0.20;
  const t1 = 0.20;
  const z0 = zOf(hull, t0);
  const z1 = zOf(hull, t1);
  const len = z1 - z0;
  // Boilers forward, engines aft: two thirds of the space is boiler rooms in
  // anything smaller than a battleship, which is why the funnels are forward
  // of the mainmast.
  const bz1 = z0 + len * 0.62;
  const head = Math.max(2.2, top - sole);
  // The breadth she has to work in is the narrowest the hull gets anywhere in
  // the machinery space, over the whole of its height -- not the widest.
  const beam = fits(hull, t0, t1, sole, top) * 2;
  const nBoilers = Math.max(2, Math.min(8, Math.round(hull.loa / 34)));
  const rows = Math.max(1, Math.round(nBoilers / 2));
  const pitch = (bz1 - z0) / rows;
  // She has to fit under the deck over her, and two abreast have to fit across
  // her: a boiler drawn taller than the space it stands in comes up through the
  // platform deck, which is how the first attempt at this looked.
  const rBoiler = Math.min(head * 0.34, pitch * 0.36, beam * 0.15);
  const abreast = nBoilers > rows ? 2 : 1;
  const drum = abreast === 1 ? beam * 0.52 : beam * 0.38;

  for (let i = 0; i < rows; i++) {
    const z = z0 + pitch * (i + 0.5);
    for (let s = 0; s < abreast; s++) {
      const x = abreast === 1 ? 0 : (s ? 1 : -1) * beam * 0.24;
      const yc = sole + rBoiler + 0.35;
      // The boiler itself: a drum lying athwartships on its saddles, with the
      // front plate and the row of furnace doors a stoker looks at, its
      // mountings and safety valves on top -- as tall as the room lets it
      // stand, and as deep as the row it is in.
      const b = fitted(g, 'boiler', drum, Math.max(1.2, top - sole - 0.6), Math.min(pitch * 0.85, rBoiler * 4), x, sole + 0.12, z, { give: 0.4 });
      if (b) {
        const roof = sole + 0.12 + b[1] * 0.78;
        const up = Math.max(0.6, top - roof);
        cyl(g, M.pipe, rBoiler * 0.42, rBoiler * 0.52, up, x, roof + up / 2, z, 8);
        tubeZ(g, M.pipe, rBoiler * 0.11, pitch * 0.9, x + b[0] * 0.3, sole + 0.12 + b[1] * 0.66, z + pitch * 0.4, 6);
        continue;
      }
      tubeX(g, M.boiler, rBoiler, drum, x, yc, z, 12);
      for (const e of [-1, 1]) {
        cyl(g, M.frame, rBoiler * 1.04, rBoiler * 1.04, 0.22,
          x + e * drum * 0.5, yc, z, 12).rotation.z = Math.PI / 2;
      }
      box(g, M.frame, drum * 1.02, 0.3, rBoiler * 1.9, x, sole + 0.2, z);
      for (let d = -1; d <= 1; d++) {
        box(g, M.machine, drum * 0.2, rBoiler * 0.42, 0.16,
          x + d * drum * 0.28, sole + rBoiler * 0.7, z - rBoiler * 1.02);
      }
      // The uptake off the top of it, up through the deck to the funnel.
      const up = Math.max(0.6, top - (yc + rBoiler));
      cyl(g, M.pipe, rBoiler * 0.5, rBoiler * 0.62, up, x, yc + rBoiler + up / 2, z, 8);
      // Steam pipe forward along the top of the drum to the engine room.
      tubeZ(g, M.pipe, rBoiler * 0.13, pitch * 0.9, x, yc + rBoiler * 0.9, z + pitch * 0.4, 6);
    }
    // The stokehold between the rows: floor plates and a ladder up.
    if (abreast === 2) {
      box(g, M.deck, beam * 0.16, 0.14, pitch * 0.8, 0, sole + 0.1, z);
    }
  }

  // The engine room: turbine casings either side of the centreline, the
  // condensers under them, and the shafts running aft.
  const ez0 = bz1 + 1.2;
  const shafts = hull.loa > 190 ? 2 : 1;
  const L = Math.max(3, (z1 - ez0) * 0.62);
  for (let i = 0; i < shafts; i++) {
    const x = shafts === 1 ? 0 : (i ? 1 : -1) * beam * 0.22;
    // The turbine sets, the high- and low-pressure casings bolted to their
    // gearcase, as many in tandem down the shaft as the room is long for --
    // a battleship's engine room is two of them end to end.
    const tw = beam * (shafts === 1 ? 0.3 : 0.26);
    const th = Math.max(1.2, head * 0.62);
    const one = interiorModel('turbine');
    const sets = one ? Math.max(1, Math.min(3, Math.round((L + 2.2) / (Math.min(tw / one.size[0], th / one.size[1]) * 1.3)))) : 0;
    const each = (L + 2.2) / Math.max(1, sets);
    let drawn = 0;
    for (let k = 0; k < sets; k++) {
      if (fitted(g, 'turbine', tw, th, each * 0.94, x, sole + 0.12, ez0 + each * (k + 0.5), { turn: k % 2 ? 2 : 0 })) drawn++;
    }
    if (!drawn) {
      // Turbine casing, low and long, with the gearcase abaft it.
      box(g, M.machine, beam * 0.24, head * 0.34, L, x, sole + head * 0.22, ez0 + L * 0.5);
      tubeZ(g, M.machine, beam * 0.085, L * 0.8, x, sole + head * 0.44, ez0 + L * 0.5, 10);
      box(g, M.machine, beam * 0.2, head * 0.42, 2.2, x, sole + head * 0.24, ez0 + L + 1.1);
    }
    // Condenser underneath, and the shaft aft out through the bulkhead.
    tubeZ(g, M.frame, beam * 0.06, L * 0.7, x, sole + 0.5, ez0 + L * 0.5, 8);
    // Aft as far as she still has the depth for a shaft, which is short of the
    // sternpost: the keel is coming up to meet the counter back there.
    const shaftY = sole + 0.55;
    const rad = Math.max(0.16, beam * 0.022);
    // At the shaft's own height, not at the waterline. Her counter overhangs
    // aft up top and tucks in hard below it, so the station where she still
    // has the depth for a shaft is a long way forward of the z that station
    // sits at on the waterline -- and a shaft run to the second one comes out
    // through her quarter under water, where you only see it from below.
    const stop = reachAt(hull, shaftY, -1, Math.abs(x) + rad * 1.2, rad);
    const zEnd = hull.zAt ? hull.zAt(stop, shaftY) : zOf(hull, stop);
    const tail = Math.max(2, (ez0 + L + 2.2) - zEnd);
    tubeZ(g, M.frame, rad, tail, x, shaftY, ez0 + L + 2.2 - tail / 2, 8);
  }
  // The turbo-generators, which make the ship's electricity -- her lights,
  // her fans, her turrets' training gear -- in the room left between the
  // turbines and the forward end of the engine room, one either side.
  const gz0 = ez0 + L + 2.4;
  const room = z1 - 0.6 - gz0;
  if (room > 1.6) {
    for (const s of [-1, 1]) {
      fitted(g, 'generator', beam * 0.2, Math.max(1, head * 0.5), room * 0.9, s * beam * 0.2, sole + 0.12, gz0 + room / 2);
    }
  }
  // Floor plates over the bilge, which is what you stand on down there, and
  // the gratings above them.
  platform(g, M.deck, hull, sole + 0.05, t0, t1, 0.22, 10);
}

/**
 * A magazine: shell rooms with the shells stowed on end, the handing room over
 * them, and the hoist trunk going up to the gunhouse.
 */
function magazine(g, hull, t0, t1, sole, top, cal) {
  const tc = (t0 + t1) / 2;
  const zc = zOf(hull, tc);
  const head = Math.max(2, top - sole);
  const half = fits(hull, t0, t1, sole, top);
  const r = Math.max(0.08, cal * 0.5);
  // Shell rooms below, handing room over them, and the trunk up to the
  // gunhouse. Two tiers of racks against the wing bulkheads with the working
  // space down the middle, which is how a magazine is arranged and why a
  // magazine is the length it is.
  const tier = head * 0.42;
  // The racks themselves, modelled: the shells stood on end in their frames
  // down each wing of the shell room, facing the working space between, as
  // tall as both tiers. Half a dozen to a side at most, kept to their own
  // proportions and spaced down the room -- a battleship carries her insides
  // whether or not anyone has opened her up, and a rack stretched to fill a
  // twenty-metre magazine is a trough, not a rack.
  const Lr = Math.abs(zOf(hull, t1) - zOf(hull, t0)) * 0.7;
  const rack = interiorModel('shells');
  if (rack) {
    const deep = Math.min(half * 0.4, Math.max(r * 7, 1.4));
    // No taller than the two tiers of shelving it stands in for: a magazine
    // forward is where her sides are falling in fastest, and the top of a
    // rack stood any higher is out through the plating of a fine-ended ship.
    const tall = Math.min(tier * 2 - 0.1, tier + r * 5 + 0.3);
    const one = Math.min(deep / rack.size[0], tall / rack.size[1]) * rack.size[2];
    const n = Math.max(1, Math.min(6, Math.floor(Lr / (one * 1.15))));
    for (const s of [-1, 1]) {
      for (let i = 0; i < n; i++) {
        fitted(g, 'shells', deep, tall, Math.min(one * 1.3, (Lr / n) * 0.96), s * (half * 0.58), sole + 0.2,
          zc - Lr / 2 + (Lr * (i + 0.5)) / n, { turn: s > 0 ? 2 : 0, give: 0.4 });
      }
      // And the charge cases outboard of them, in their own racks, both tiers.
      for (let t = 0; t < 2; t++) {
        box(g, M.cordite, r * 1.8, r * 3.2, Lr * 0.9, s * (half * 0.58 + deep * 0.5 + r * 1.2), sole + 0.2 + t * tier + r * 1.7, zc);
      }
    }
  }
  for (const s of rack ? [] : [-1, 1]) {
    for (let t = 0; t < 2; t++) {
      const y = sole + 0.2 + t * tier;
      const x = s * half * 0.58;
      const L = Math.abs(zOf(hull, t1) - zOf(hull, t0)) * 0.7;
      // The rack: a shelf with the shells standing on it, noses up.
      box(g, M.frame, r * 4.4, 0.16, L, x, y, zc);
      const n = Math.max(3, Math.floor(L / (r * 3.0)));
      for (let i = 0; i < n; i++) {
        const z = zc - L / 2 + (L * (i + 0.5)) / n;
        for (let c = -1; c <= 1; c += 2) {
          cyl(g, M.shell, r, r, r * 5.0, x + c * r * 1.4, y + 0.08 + r * 2.5, z, 7);
        }
      }
      // And the charge cases outboard of them, in their own racks.
      box(g, M.cordite, r * 1.8, r * 3.2, L * 0.9, x + s * r * 3.1, y + r * 1.7, zc);
    }
  }
  // The hoist trunk, up the middle of it to the turret above -- which is the
  // whole reason the magazine is under the turret.
  const trunk = Math.max(0.5, half * 0.22);
  cyl(g, M.frame, trunk, trunk, head, 0, sole + head / 2, zc, 10);
  cyl(g, M.machine, trunk * 0.55, trunk * 0.55, head * 0.9, 0, sole + head * 0.5, zc, 8);
  // The handing room floor over the stow.
  platform(g, M.deck, hull, sole + tier * 2 + 0.2, t0, t1, 0.16, 8);
}

/**
 * The steering gear: the rudder stock coming up through the counter into the
 * tiller flat, with the quadrant on it and the rams either side.
 *
 * This is the compartment that, opened up, leaves a ship going round in
 * circles -- which is exactly what the simulation does when her after section
 * is gone, so it is worth being able to see the thing that broke.
 */
function steering(g, hull, sole) {
  // As far aft as the tiller flat can be and still be inside her.
  const t = Math.max(-0.92, reachAt(hull, sole + 0.4, -1) + 0.05);
  const z = zOf(hull, t);
  const half = Math.max(1, fits(hull, t - 0.06, t + 0.06, sole, sole + 3.2));
  // Built for a tiller flat three and a half metres high, and squashed to
  // fit one that is not: a motor boat's counter has a metre and a half under
  // her deck, and a rudder stock standing up through it is seen from astern.
  const k = Math.min(1, Math.max(0.2, (hull.sheer(t) - 0.15 - sole) / 3.4));
  // The rudder stock coming up through the counter into the tiller flat, the
  // quadrant keyed to it, and the two rams that swing it.
  cyl(g, M.machine, half * 0.13, half * 0.13, 3.4 * k, 0, sole + 1.7 * k, z, 12);
  // The quadrant, its rams and its motor, modelled, sat on the stock -- on a
  // flat raised as far as it takes to have the breadth for them over their
  // whole height, and no wider than that: right aft a hull is a V at the tank
  // top, half a metre across, and the gear stood on the tank top there has
  // its feet out through the bottom of her.
  const tall = 3.2 * k;
  const along = Math.max(0.4, half * 1.1);
  const ta = stationAt(hull, z + half * 0.3 - along / 2, sole + 0.5);
  const tb = stationAt(hull, z + half * 0.3 + along / 2, sole + 0.5);
  let yb = sole + 0.05;
  let room = fits(hull, Math.min(ta, tb), Math.max(ta, tb), yb, yb + tall);
  for (let up = 0.1; up <= 1.6 && room < half * 0.8; up += 0.1) {
    yb = sole + 0.05 + up;
    room = fits(hull, Math.min(ta, tb), Math.max(ta, tb), yb, yb + tall);
  }
  if (room > 0.5 && yb + tall < hull.sheer(t) - 0.1
    && fitted(g, 'steering', Math.min(half, room) * 1.8, tall, along, 0, yb, z + half * 0.3)) {
    if (yb > sole + 0.1) platform(g, M.deck, hull, yb - 0.05, Math.min(ta, tb) - 0.02, Math.max(ta, tb) + 0.02, 0.2, 4);
    platform(g, M.deck, hull, sole + 0.05, t - 0.1, -0.60, 0.2, 8);
    return;
  }
  cyl(g, M.machine, half * 0.62, half * 0.62, 0.5 * k, 0, sole + 2.6 * k, z, 14);
  box(g, M.machine, half * 1.2, 0.42 * k, 0.7, 0, sole + 2.6 * k, z + half * 0.25);
  for (const s of [-1, 1]) {
    tubeX(g, M.pipe, 0.22 * k, half * 0.7, s * half * 0.55, sole + 2.6 * k, z + half * 0.5, 8);
    box(g, M.machine, half * 0.3, 0.9 * k, 1.2, s * half * 0.72, sole + 1.2 * k, z + half * 0.9);
    // The steering engine and its telemotor pipes, up the side.
    tubeZ(g, M.pipe, 0.12 * k, 6, s * half * 0.8, sole + 2.2 * k, z + 4, 6);
  }
  platform(g, M.deck, hull, sole + 0.05, t - 0.1, -0.60, 0.2, 8);
}

/** Chain lockers: the cable flaked down in the eyes of her. */
function cableLockers(g, hull, sole) {
  // The lockers are three metres long, so the station they are centred on has
  // to be far enough back that their forward end is still inside her. Put at
  // the last station that has depth under it -- which is what the reach is --
  // the front six feet of the locker hangs out through her stem, because her
  // forefoot rises that fast. And they are sized over the whole of their own
  // length rather than at their middle, for the same reason.
  const reach = Math.min(0.86, reachAt(hull, sole + 0.4, 1) - 0.05);
  const z = zOf(hull, reach) - 1.9;
  const t = stationAt(hull, z, sole + 0.4);
  const half = Math.max(0.35, fits(hull, stationAt(hull, z - 1.7, sole),
    stationAt(hull, z + 1.7, sole), sole, sole + 2.4));
  for (const s of [-1, 1]) {
    const x = s * half * 0.45;
    box(g, M.frame, half * 0.5, 0.2, 3.2, x, sole + 0.3, z);
    for (let i = 0; i < 5; i++) {
      cyl(g, M.cable, half * 0.22, half * 0.22, 0.34, x, sole + 0.5 + i * 0.36, z, 8)
        .rotation.x = Math.PI / 2;
    }
  }
}

// How finely the drawn plating is measured, in metres. Fine enough that the
// tuck under the bilge is followed rather than averaged over, coarse enough
// that most cells have a vertex in them.
const ENV_DZ = 0.6;
// How tall a cell of the plating is filed in for the rays, and how far past
// its own heights a triangle is filed: far more than any rounding, so a ray
// never misses a triangle it would have crossed.
const RAY_DY = 0.5;
const RAY_PAD = 1e-3;
const ENV_DY = 0.15;
// And how far inboard of the plating her insides are held. A bulkhead exactly
// flush with the shell shows through it wherever the two disagree by a
// millimetre, which -- with the plating and the frame drawn as separate
// surfaces at the same place -- is everywhere.
const ENV_MARGIN = 0.55;

/**
 * How far above her main deck the deckhouse grid reaches, and how finely.
 *
 * Thirty-four metres is over the top of anything in the yard, which is the
 * Iowa's fire-control tower.
 */
const HOUSE_UP = 34;
// As fine along her as the hull's, because a deckhouse is not one block: there
// is a metre of open deck between a Cleveland's bridge and her forward funnel
// with nothing in it but a mast, and a grid that steps over that gap says she
// has a mess deck out in the open air there. Still a fraction of the hull's
// work, because the grid over her house is a tenth as tall.
const HOUSE_DZ = 0.6;
const HOUSE_DY = 0.3;
const HOUSE_MARGIN = 0.4;
// And how far above the sheer at a station the deckhouse grid starts, so a
// bulwark or a raised forecastle is never mistaken for one.
const HOUSE_FLOOR = 0.9;

/**
 * Measure the plating that is actually drawn, and hold the lines to it.
 *
 * Returns the same lines interface with `shellAt` clamped to how wide the real
 * plating is at that point. Everything inside her -- platforms, bulkheads,
 * machinery, the reach of a shaft, the frames -- goes through `shellAt`, so
 * clamping it once fits the whole interior to the real ship.
 *
 * Measured by shooting a ray out from the centreline at each point of a grid
 * and taking the outermost plating it goes through. That is the only
 * instrument that answers the question being asked -- how far out is her side
 * here -- without assuming anything about how she was drawn. Reading the
 * corners of the plating does not: a hull is lofted through station rows many
 * metres apart, and between two rows there is no corner at all, so the corners
 * say the ship does not exist exactly where her shape is changing fastest.
 * Nor does sampling the faces into cells: a cell holds the widest thing that
 * crossed it, and a mast or a rail crossing an empty cell makes the ship look
 * a metre wide there.
 */
function heldToPlating(g, hull, tris = platingTriangles(g)) {
  if (!tris.length) return hull;

  // Bucketed along her, so a ray only has to try the plating near it.
  let minZ = Infinity;
  let maxZ = -Infinity;
  for (let i = 0; i < tris.length; i += 9) {
    for (let k = 0; k < 3; k++) {
      const z = tris[i + k * 3 + 2];
      if (z < minZ) minZ = z;
      if (z > maxZ) maxZ = z;
    }
  }
  const nz = Math.max(1, Math.ceil((maxZ - minZ) / ENV_DZ) + 1);
  let bucket = new Array(nz);
  for (let i = 0; i < tris.length; i += 9) {
    let lo = Infinity;
    let hi = -Infinity;
    for (let k = 0; k < 3; k++) {
      const z = tris[i + k * 3 + 2];
      if (z < lo) lo = z;
      if (z > hi) hi = z;
    }
    const b0 = Math.max(0, Math.floor((lo - minZ) / ENV_DZ));
    const b1 = Math.min(nz - 1, Math.floor((hi - minZ) / ENV_DZ));
    for (let b = b0; b <= b1; b++) (bucket[b] || (bucket[b] = [])).push(i);
  }
  // And each slice of her by height as well, so a ray at one height tries
  // only the plating that reaches it. A triangle is filed in every cell its
  // own heights overlap, and a hair more, so nothing a ray could cross is
  // left out of the cell the ray is asked in: the answer is the same, only
  // fewer triangles are asked.
  let byHeight = new Array(nz);
  const layer = (b, y) => {
    const list = bucket[b];
    if (!list) return null;
    let cells = byHeight[b];
    if (!cells) {
      cells = new Map();
      for (const i of list) {
        const ya = tris[i + 1], yb = tris[i + 4], yc = tris[i + 7];
        const c0 = Math.floor((Math.min(ya, yb, yc) - RAY_PAD) / RAY_DY);
        const c1 = Math.floor((Math.max(ya, yb, yc) + RAY_PAD) / RAY_DY);
        for (let c = c0; c <= c1; c++) {
          const at = cells.get(c);
          if (at) at.push(i); else cells.set(c, [i]);
        }
      }
      byHeight[b] = cells;
    }
    return cells.get(Math.floor(y / RAY_DY)) || null;
  };

  // The grid: how far out her plating is, at every station and height she has.
  const keelLow = Math.min(hull.keelY(-0.98), hull.keelY(0), hull.keelY(0.98)) - 1;
  const deckHigh = Math.max(hull.sheer(-0.98), hull.sheer(0), hull.sheer(0.98)) + 1;
  const y0 = Math.floor(keelLow / ENV_DY);
  const ny = Math.max(1, Math.ceil((deckHigh - keelLow) / ENV_DY) + 1);
  const grid = new Float32Array(nz * ny).fill(-1);
  for (let zi = 0; zi < nz; zi++) {
    if (!bucket[zi]) continue;
    const z = minZ + zi * ENV_DZ;
    for (let yi = 0; yi < ny; yi++) {
      // The widest she is on BOTH sides at once, not the widest she is on
      // either. Her hull is symmetrical and everything fitted inside it is
      // built symmetrical, but the things hung on her sides are not: a gun
      // gallery four metres out on the starboard quarter is plating, and read
      // as a half-beam it says the ship is four metres wider than she is --
      // to port as well, where there is nothing at all.
      const sp = spanAt(tris, layer(zi, (y0 + yi) * ENV_DY), (y0 + yi) * ENV_DY, z);
      if (!sp) continue;
      const sym = Math.min(-sp.lo, sp.hi);
      grid[zi * ny + yi] = sym > 0 ? sym : -1;
    }
  }

  const zOfT = hull.zAt ? (t, y) => hull.zAt(t, y) : (t) => (t * hull.loa) / 2;
  const at = (z, y) => {
    // The narrowest of the four rays around the point.
    //
    // Not an interpolation between them. Her sections are not all curves: a
    // Cleveland's bottom leaves her topsides at a hard chine, a destroyer's
    // skeg tapers to nothing in a couple of feet, and reading between two rays
    // either side of a step says she is wider there than she is -- which is a
    // frame standing out through her bilge. Taking the narrowest costs a few
    // inches of clearance inside her, which nobody can see.
    const zi = Math.floor((z - minZ) / ENV_DZ);
    const yi = Math.floor(y / ENV_DY - y0);
    if (zi < 0 || zi + 1 >= nz || yi < 0 || yi + 1 >= ny) return -1;
    let best = -1;
    for (let dz = 0; dz <= 1; dz++) {
      for (let dy = 0; dy <= 1; dy++) {
        const v = grid[(zi + dz) * ny + (yi + dy)];
        if (v >= 0 && (best < 0 || v < best)) best = v;
      }
    }
    if (best >= 0) return best;
    // Nothing there at all -- past her stem, under her keel, or in the gap
    // between her counter and her rudder. Nothing of hers belongs there, so
    // she is held to the narrowest plating anywhere near rather than letting
    // the lines have their way.
    for (let r = 1; r <= 3; r++) {
      for (let dz = -r; dz <= r; dz++) {
        for (let dy = -r; dy <= r; dy++) {
          const az = zi + dz;
          const ay = yi + dy;
          if (az < 0 || az >= nz || ay < 0 || ay >= ny) continue;
          const v = grid[az * ny + ay];
          if (v >= 0 && (best < 0 || v < best)) best = v;
        }
      }
      if (best >= 0) return best;
    }
    return -1;
  };
  // And a second grid for everything standing above her main deck.
  //
  // Her deckhouses are plating too -- they are in the same walk -- but the
  // grid above only reaches her sheer, because that is as high as an interior
  // fitted to her hull ever needs to know about. A bridge tower has an inside
  // as well, and the only way to fit one without every hull in the yard having
  // to say where its bridge is, is to measure the tower that was drawn.
  //
  // Coarse in height and fine along her, which is the way a deckhouse is
  // shaped: it steps in and out along the ship every few feet and hardly at
  // all between one deck and the next.
  const hTop = deckHigh + HOUSE_UP;
  const hy0 = Math.floor((deckHigh - 2) / HOUSE_DY);
  const hny = Math.max(1, Math.ceil((hTop - deckHigh + 2) / HOUSE_DY) + 1);
  const hnz = Math.max(1, Math.ceil((maxZ - minZ) / HOUSE_DZ) + 1);
  // Two grids, port and starboard: where the deckhouse plating starts and
  // where it stops, in signed metres off the centreline. A cell with nothing
  // in it holds NaN.
  const houseLo = new Float32Array(hnz * hny).fill(NaN);
  const houseHi = new Float32Array(hnz * hny).fill(NaN);
  const halfL = hull.loa / 2;
  // No wider than she is drawn at that station, ever. A sanity bound and no
  // more: what actually keeps her insides inside her is the span below, which
  // knows which side of the ship the plating was on.
  //
  // It was the hull's own beam at the sheer, which is right for a ship whose
  // deckhouses stand on her upper deck and wrong for a carrier: Enterprise's
  // island stands on a flight deck that overhangs her side by five metres, so
  // her own bridge measured as five metres of thin air.
  const wideAt = new Float32Array(nz).fill(-1);
  for (let i = 0; i < tris.length; i += 9) {
    for (let k = 0; k < 3; k++) {
      const zi = Math.floor((tris[i + k * 3 + 2] - minZ) / ENV_DZ);
      if (zi < 0 || zi >= nz) continue;
      const ax = Math.abs(tris[i + k * 3]);
      if (ax > wideAt[zi]) wideAt[zi] = ax;
    }
  }
  const roof = (z) => {
    const zi = Math.floor((z - minZ) / ENV_DZ);
    return zi < 0 || zi >= nz ? -1 : wideAt[zi];
  };
  for (let zi = 0; zi < hnz; zi++) {
    const z = minZ + zi * HOUSE_DZ;
    const zb = Math.min(nz - 1, Math.max(0, Math.floor((z - minZ) / ENV_DZ)));
    if (!bucket[zb]) continue;
    const cap = roof(z);
    // Her sheer at this station, not amidships.
    //
    // A forecastle deck stands two or three metres above the waist, and the
    // bulwark carrying it is hull plating, not a deckhouse. Read as one -- and
    // a ray at that height goes straight through it -- it says the ship has a
    // twelve-metre-wide deckhouse in the eyes of her, which is where the
    // forward turret trains. So nothing below the sheer at this station
    // counts, however wide the plating there is.
    const floor = hull.sheer(Math.max(-1, Math.min(1, z / halfL))) + HOUSE_FLOOR;
    for (let yi = 0; yi < hny; yi++) {
      const y = (hy0 + yi) * HOUSE_DY;
      if (y < floor) continue;
      const sp = spanAt(tris, layer(zb, y), y, z);
      if (!sp) continue;
      houseLo[zi * hny + yi] = cap >= 0 ? Math.max(sp.lo, -cap) : sp.lo;
      houseHi[zi * hny + yi] = cap >= 0 ? Math.min(sp.hi, cap) : sp.hi;
    }
  }
  const houseSpan = (z, y) => {
    const zi = Math.floor((z - minZ) / HOUSE_DZ);
    const yi = Math.floor(y / HOUSE_DY - hy0);
    if (zi < 0 || zi + 1 >= hnz || yi < 0 || yi + 1 >= hny) return null;
    // The narrowest of the four around it, for the same reason the hull grid
    // takes the narrowest: reading between two rays either side of a step in
    // her deckhouse says it is wider there than it is. Narrowest here means
    // the span they all have in common -- the highest floor and the lowest
    // ceiling -- because that is the only part of it every reading agrees is
    // deckhouse.
    let lo = -Infinity;
    let hi = Infinity;
    for (let dz = 0; dz <= 1; dz++) {
      for (let dy = 0; dy <= 1; dy++) {
        const a = houseLo[(zi + dz) * hny + (yi + dy)];
        const b = houseHi[(zi + dz) * hny + (yi + dy)];
        if (Number.isNaN(a)) return null;
        if (a > lo) lo = a;
        if (b < hi) hi = b;
      }
    }
    return hi <= lo ? null : { lo, hi };
  };
  const houseAt = (z, y) => {
    const sp = houseSpan(z, y);
    return sp ? (sp.hi - sp.lo) / 2 : -1;
  };

  return {
    ...hull,
    shellAt: (t, y) => {
      const said = hull.shellAt(t, y);
      const drawn = at(zOfT(t, y), y);
      if (drawn < 0) return said;
      return Math.max(0, Math.min(said, drawn - ENV_MARGIN));
    },
    // How far out her deckhouse plating is at a station and a height above her
    // main deck, or -1 where there is no deckhouse there at all.
    houseAt,
    // Where it starts and where it stops, which is what anything actually
    // fitted inside it needs: a deckhouse does not have to sit on the
    // centreline, and a carrier's island does not.
    houseSpan,
    // The same question asked exactly, off one ray rather than off the grid.
    //
    // The grid answers where a deckhouse is at all, which is what a sweep up
    // the ship wants. It cannot answer how wide it is at one plate's own
    // faces: the Iowa's 01 deck edge tapers from thirteen metres to four in
    // the last two inches of it, and a grid with rows a foot apart steps over
    // that whether the rows are a foot apart or an inch. What fits a plate is
    // a ray at the plate.
    houseRay: (z, y) => {
      if (y < hull.sheer(Math.max(-1, Math.min(1, z / halfL))) + HOUSE_FLOOR) return null;
      // Let go (see release): the grid's answer instead.
      if (!tris) return houseSpan(z, y);
      const zb = Math.floor((z - minZ) / ENV_DZ);
      if (!bucket[zb]) return null;
      const sp = spanAt(tris, layer(zb, y), y, z);
      if (!sp) return null;
      const cap = roof(z);
      if (cap < 0) return sp;
      const lo = Math.max(sp.lo, -cap);
      const hi = Math.min(sp.hi, cap);
      return hi <= lo ? null : { lo, hi };
    },
    houseTop: hTop,
    // Her plating itself, and the buckets filed over it, let go once her
    // insides are built: everything after asks the grids. Kept, they were
    // some thirty megabytes a ship for as long as the page was open -- the
    // title's battle alone held most of a gigabyte, and an iPad closed the
    // page for it.
    release: () => { tris = null; bucket = null; byHeight = null; },
  };
}

/**
 * How far out her plating is at one point, either side, in metres.
 *
 * A ray out from the centreline at that height and station, and the farthest
 * thing it goes through. Both sides, because she is not always symmetrical and
 * the wider of the two is the one an interior fitted to her has to clear.
 */
function beamAt(tris, list, y, z) {
  let best = -1;
  for (let n = 0; n < list.length; n++) {
    const i = list[n];
    const hit = rayX(tris, i, y, z);
    if (hit > best) best = hit;
  }
  return best;
}

/**
 * Where a ray along the beam, at (y, z), crosses one triangle -- as a distance
 * off the centreline, either side, or -1 if it misses.
 *
 * The ray runs in x, so the crossing is a two-dimensional question in the
 * (y, z) plane: is the point inside the triangle's shadow there, and if it is,
 * what is x on the triangle's plane above it.
 */
function rayX(tris, i, y, z) {
  const ay = tris[i + 1], az = tris[i + 2];
  const by = tris[i + 4], bz = tris[i + 5];
  const cy = tris[i + 7], cz = tris[i + 8];
  // Barycentric in the (y, z) plane.
  const d = (bz - cz) * (ay - cy) + (cy - by) * (az - cz);
  if (d === 0 || (d < 1e-9 && d > -1e-9)) return -1;
  const l1 = ((bz - cz) * (y - cy) + (cy - by) * (z - cz)) / d;
  if (l1 < 0 || l1 > 1) return -1;
  const l2 = ((cz - az) * (y - cy) + (ay - cy) * (z - cz)) / d;
  if (l2 < 0 || l1 + l2 > 1) return -1;
  const l3 = 1 - l1 - l2;
  return Math.abs(tris[i] * l1 + tris[i + 3] * l2 + tris[i + 6] * l3);
}

/**
 * The same crossing, with the side it happened on kept.
 *
 * `rayX` throws the sign away, which is right for a hull: she is symmetrical
 * about her keel and the question there is only how far out her side is. It is
 * wrong for everything standing on her deck. Enterprise's island is nine
 * metres to starboard of the centreline and four metres wide, and a reading
 * that says "fourteen metres from the middle" describes a twenty-eight-metre
 * deckhouse she does not have -- which is how her chart house came to be drawn
 * hanging out over the port catwalk in mid-air.
 */
function rayXSigned(tris, i, y, z) {
  const ay = tris[i + 1], az = tris[i + 2];
  const by = tris[i + 4], bz = tris[i + 5];
  const cy = tris[i + 7], cz = tris[i + 8];
  const d = (bz - cz) * (ay - cy) + (cy - by) * (az - cz);
  if (d === 0 || (d < 1e-9 && d > -1e-9)) return NaN;
  const l1 = ((bz - cz) * (y - cy) + (cy - by) * (z - cz)) / d;
  if (l1 < 0 || l1 > 1) return NaN;
  const l2 = ((cz - az) * (y - cy) + (ay - cy) * (z - cz)) / d;
  if (l2 < 0 || l1 + l2 > 1) return NaN;
  const l3 = 1 - l1 - l2;
  return tris[i] * l1 + tris[i + 3] * l2 + tris[i + 6] * l3;
}

/**
 * How far a deckhouse reaches at one point, port side and starboard, in metres
 * off the centreline -- or null if there is nothing there.
 *
 * Two numbers rather than one, because a deckhouse does not have to straddle
 * the keel and a carrier's does not.
 */
function spanAt(tris, list, y, z) {
  if (!list) return null;
  let lo = Infinity;
  let hi = -Infinity;
  for (let n = 0; n < list.length; n++) {
    const x = rayXSigned(tris, list[n], y, z);
    if (Number.isNaN(x)) continue;
    if (x < lo) lo = x;
    if (x > hi) hi = x;
  }
  return hi < lo ? null : { lo, hi };
}

/** Her plating filed by the metre of her length it stands in, once. */
function slabsOf(tris) {
  if (!tris.slabs) {
    const m = new Map();
    for (let i = 0; i < tris.length; i += 9) {
      const a = tris[i + 2], b = tris[i + 5], c = tris[i + 8];
      for (let k = Math.floor(Math.min(a, b, c)); k <= Math.floor(Math.max(a, b, c)); k++) {
        let l = m.get(k);
        if (!l) m.set(k, l = []);
        l.push(i);
      }
    }
    tris.slabs = m;
  }
  return tris.slabs;
}

/** How low her plating comes straight under one spot of her: -Infinity where there is none to say. */
function undersideAt(tris, list, x, z) {
  let low = Infinity;
  for (const i of list || []) {
    const ax = tris[i], az = tris[i + 2], bx = tris[i + 3], bz = tris[i + 5], cx = tris[i + 6], cz = tris[i + 8];
    const d = (bz - cz) * (ax - cx) + (cx - bx) * (az - cz);
    if (Math.abs(d) < 1e-9) continue;
    const u = ((bz - cz) * (x - cx) + (cx - bx) * (z - cz)) / d;
    const v = ((cz - az) * (x - cx) + (ax - cx) * (z - cz)) / d;
    if (u < 0 || v < 0 || u + v > 1) continue;
    const y = u * tris[i + 1] + v * tris[i + 4] + (1 - u - v) * tris[i + 7];
    if (y < low) low = y;
  }
  return low === Infinity ? -Infinity : low;
}

/**
 * Whether her plating closes round a block standing from `x0` to `x1` across
 * her, at heights `ys` and stations `zs` -- asked of the plating itself, both
 * sides, because her lines say how wide she is and not whether she is plated
 * there: a ship whose side is open at some deck has nothing to hold a block
 * of bunks in, and the bunks are left out rather than stood in the air.
 */
function enclosed(tris, x0, x1, ys, zs) {
  const slabs = slabsOf(tris);
  for (const z of zs) {
    for (const y of ys) {
      const sp = spanAt(tris, slabs.get(Math.floor(z)), y, z);
      if (!sp || sp.lo > x0 - 0.25 || sp.hi < x1 + 0.25) return false;
    }
  }
  return true;
}

/**
 * Every triangle of plating in the group, in her own frame, as a flat array of
 * nine numbers apiece.
 *
 * Everything already built is plating: this runs before her insides exist and
 * before her guns go on, so what is in the group is her hull, her decks and
 * her upperworks and nothing else. (`shellOnly`: less her armour, her hangar
 * and whatever else already in the group is inside her.)
 */
function platingTriangles(g, shellOnly = false) {
  g.updateMatrixWorld(true);
  const inv = g.matrixWorld.clone().invert();
  // Found first and counted, then written straight into one typed array: a
  // big hull is a few hundred thousand triangles, and pushed a number at a
  // time through a vector apiece this was most of what it cost to build a
  // second ship of a class. The arithmetic is applyMatrix4's, to the bit.
  const meshes = [];
  let total = 0;
  const walk = (node) => {
    for (const child of node.children) {
      if (shellOnly && child.userData.inside) continue;
      const geo = child.isMesh ? child.geometry : null;
      if (geo?.attributes?.position) {
        const idx = geo.index;
        const n = idx ? idx.count : geo.attributes.position.count;
        meshes.push(child);
        total += Math.floor(n / 3) * 9;
      }
      if (child.children.length) walk(child);
    }
  };
  walk(g);
  const out = new Float64Array(total);
  const m = new THREE.Matrix4();
  let w = 0;
  for (const child of meshes) {
    const geo = child.geometry;
    const pos = geo.attributes.position;
    const idx = geo.index;
    m.multiplyMatrices(inv, child.matrixWorld);
    const e = m.elements;
    const n = idx ? idx.count : pos.count;
    for (let i = 0; i + 2 < n; i += 3) {
      for (let k = 0; k < 3; k++) {
        const j = idx ? idx.getX(i + k) : i + k;
        const x = pos.getX(j), y = pos.getY(j), z = pos.getZ(j);
        const q = 1 / (e[3] * x + e[7] * y + e[11] * z + e[15]);
        out[w++] = (e[0] * x + e[4] * y + e[8] * z + e[12]) * q;
        out[w++] = (e[1] * x + e[5] * y + e[9] * z + e[13]) * q;
        out[w++] = (e[2] * x + e[6] * y + e[10] * z + e[14]) * q;
      }
    }
  }
  return out;
}

/**
 * One of the bridge fittings on the deck at (x, y, z), as big as it is made --
 * its middle there, turned `ry` -- or no higher than `most`.
 */
function stands(g, kind, x, y, z, ry = 0, most = Infinity) {
  // For the checks: what was stood where.
  globalThis.__BRIDGE_TRACE?.push([kind, x, y, z]);
  const m = interiorModel(kind);
  if (!m) return;
  const o = new THREE.Mesh(m.geometry, painted());
  o.scale.setScalar(Math.min(1, most / m.size[1]));
  o.rotation.y = ry;
  o.position.set(x, y, z);
  g.add(o);
}

/** Which of them a navy fitted: the same as stand in the bridge a man walks into (bridgeroom.js). */
function bridgeOf(cls) {
  if (cls && MODERN_SHIPS.has(cls.id)) return { helm: 'helm_modern', bell: 'telegraph_modern', compass: 'pelorus', side: 'pelorus', chair: 'chair_modern' };
  const own = {
    usa: { helm: 'helm_us', bell: 'telegraph_twin', compass: 'pelorus' },
    ger: { helm: 'helm_button' },
    jpn: { helm: 'helm_wood', compass: 'binnacle_wood', side: 'bigbino' },
  }[cls?.nation];
  return { helm: 'helm_brass', bell: 'telegraph', compass: 'binnacle', side: 'pelorus', chair: 'chair', ...own };
}

/**
 * What stands in a wheelhouse, about her wheel at (bx, bz) on a floor at `by`;
 * `bw` its half breadth. For a ship whose bridge is not measured, or is an open
 * one steered from the wheelhouse under it (fitBridge does the rest).
 */
function wheelhouse(inside, bx, by, bz, bw) {
  const K = bridgeOf(SHIP_CLASSES[buildingClass]);
  // The wheel, where the quartermaster stands behind it looking forward, and a
  // telegraph to each hand.
  stands(inside, K.helm, bx, by, bz);
  const wing = Math.min(1.35, Math.max(0.95, bw * 0.6));
  for (const sx of [-1, 1]) stands(inside, K.bell, bx + sx * wing, by, bz + 0.05);
  // The compass right forward of it, and what a watch is kept with either
  // side: a bearing sight, or a Japanese ship's great binoculars.
  stands(inside, K.compass, bx, by, bz + 1.35);
  for (const sx of [-1, 1]) stands(inside, K.side, bx + sx * Math.min(1.5, bw - 0.35), by, bz + 1.3);
  // The chart table against the after bulkhead, and the captain's chair
  // forward on the other side.
  stands(inside, 'chart', bx + Math.min(1.6, bw - 0.7), by, bz - 1.85, Math.PI);
  stands(inside, K.chair, bx - Math.min(1.6, bw - 0.4), by, bz - 0.75);
}

/** Her bridge as it was measured (bridgeSpots.js), if it is a shut room and not a boat's. */
function measuredBridge(cls) {
  const b = cls && BRIDGES[SAME_BRIDGE[cls.id] || cls.id];
  return b && !b.o && !cls.dive ? b : null;
}

/**
 * Her own bridge fitted out, where it really is: the room a man walks into
 * (bridgeroom.js), as a shell that opens it shows it. Each thing goes to the
 * first of its places that is inside the room's outline, clear of what else
 * stands there and clear of her plating.
 */
function fitBridge(inside, tris, b) {
  const K = bridgeOf(SHIP_CLASSES[buildingClass]);
  const P = [];
  for (let i = 0; i < b.p.length; i += 2) P.push([b.p[i], b.p[i + 1]]);
  const xs = P.map((p) => p[0]), zs = P.map((p) => p[1]);
  const x0 = Math.min(...xs), x1 = Math.max(...xs), back = Math.min(...zs), front = Math.max(...zs);
  const cx = (x0 + x1) / 2, D = front - back, top = (b.r || b.f + 3.6) - 0.1;
  let area = 0;
  for (let i = 0; i < P.length; i++) { const [ax, az] = P[i], [bx, bz] = P[(i + 1) % P.length]; area += (ax * bz - bx * az) / 2; }
  area = Math.abs(area);
  let floor = 0;
  // Her plating in and about the room.
  const near = [];
  const room = new THREE.Box3(new THREE.Vector3(x0, b.f - 0.25, back), new THREE.Vector3(x1, top, front));
  for (let i = 0; i < tris.length; i += 9) {
    if (Math.min(tris[i], tris[i + 3], tris[i + 6]) > x1 || Math.max(tris[i], tris[i + 3], tris[i + 6]) < x0) continue;
    if (Math.min(tris[i + 2], tris[i + 5], tris[i + 8]) > front || Math.max(tris[i + 2], tris[i + 5], tris[i + 8]) < back) continue;
    const t = new THREE.Triangle(...[0, 3, 6].map((k) => new THREE.Vector3(tris[i + k], tris[i + k + 1], tris[i + k + 2])));
    if (room.intersectsTriangle(t)) near.push(t);
  }
  // How far across the room reaches at a station, either side.
  const across = (z) => {
    let lo = Infinity, hi = -Infinity;
    for (let i = 0; i < P.length; i++) {
      const [ax, az] = P[i], [bx, bz] = P[(i + 1) % P.length];
      if (Math.min(az, bz) > z || Math.max(az, bz) < z || az === bz) continue;
      const x = ax + ((bx - ax) * (z - az)) / (bz - az);
      lo = Math.min(lo, x); hi = Math.max(hi, x);
    }
    return hi > lo ? [lo, hi] : null;
  };
  // The deck stood on: her model's flats at that height, or where they come to
  // less than half the room, one laid under it all.
  const nrm = new THREE.Vector3();
  let flat = [], bare = false;
  // Its height just there, or null where it does not reach.
  const over = (x, z) => {
    for (const { a, b: q, c } of flat) {
      const d = (q.z - c.z) * (a.x - c.x) + (c.x - q.x) * (a.z - c.z);
      const u = ((q.z - c.z) * (x - c.x) + (c.x - q.x) * (z - c.z)) / d;
      const v = ((c.z - a.z) * (x - c.x) + (a.x - c.x) * (z - c.z)) / d;
      if (!(u >= 0 && v >= 0 && u + v <= 1)) continue;
      const y = u * a.y + v * q.y + (1 - u - v) * c.y;
      if (Math.abs(y - floor) < 0.12) return y;
    }
    return null;
  };
  const deckAt = (y) => {
    floor = y;
    flat = near.filter((t) => Math.abs(t.getNormal(nrm).y) > 0.95 && Math.abs(t.a.y - y) < 0.6);
    let on = 0, n = 0;
    for (let v = 0.5; v < 9; v++) {
      const z = back + (D * v) / 9, e = across(z);
      if (e) for (let u = 0.5; u < 7; u++) { n++; if (over(e[0] + ((e[1] - e[0]) * u) / 7, z) !== null) on++; }
    }
    bare = on < n * 0.5;
  };
  const under = (x, z) => (bare ? floor : over(x, z));
  deckAt(b.f + 0.02);
  const put = [];
  const box3 = new THREE.Box3();
  // The room it would take at (x, z), or null where it can't stand.
  const fits = (m, x, z, ry, k) => {
    const c = m.geometry.boundingBox, f = ry ? -1 : 1;
    const a = [x + f * c.min.x * k, x + f * c.max.x * k].sort((u, v) => u - v);
    const d = [z + f * c.min.z * k, z + f * c.max.z * k].sort((u, v) => u - v);
    const ends = d.map(across);
    if (d[0] < back + 0.08 || d[1] > front - 0.08 || ends.some((e) => !e || a[0] < e[0] + 0.1 || a[1] > e[1] - 0.1)) return null;
    if (under(x, z) === null) return null;
    if (put.some((q) => a[0] < q[1] && a[1] > q[0] && d[0] < q[3] && d[1] > q[2])) return null;
    // From the shin up: a deck is never quite flat.
    box3.min.set(a[0], floor + 0.2, d[0]);
    box3.max.set(a[1], floor + m.size[1] * k, d[1]);
    return near.some((t) => box3.intersectsTriangle(t)) ? null : [a[0] - 0.05, a[1] + 0.05, d[0] - 0.05, d[1] + 0.05];
  };
  // Each of `places` is one spot or more: it goes to the first where all of them will do.
  const stand = (kind, places, ry = 0, most = Math.min(2.4, top - floor)) => {
    const m = interiorModel(kind);
    if (!m) return null;
    const k = Math.min(1, most / m.size[1]);
    for (const at of places) {
      const spots = Array.isArray(at[0]) ? at : [at];
      const rooms = spots.map(([x, z]) => fits(m, x, z, ry, k));
      if (rooms.some((q) => !q)) continue;
      put.push(...rooms);
      for (const [x, z] of spots) stands(inside, kind, x, under(x, z), z, ry, most);
      return spots[0];
    }
    return null;
  };
  // One either side of `mid`, or where the room is not alike both sides, one alone.
  const pair = (kind, mid, places) => stand(kind, places.map(([x, z]) => [[mid + x, z], [mid - x, z]]))
    || stand(kind, places.flatMap(([x, z]) => [[mid + x, z], [mid - x, z]]));
  // The wheel far enough back to walk along under the windows before it.
  const hz = front - Math.max(1.15, Math.min(2.1, D * 0.42));
  const places = [];
  for (let k = 0; k < 7; k++) for (const dz of k ? [-1, 1] : [1]) for (const dx of [0, 0.3, -0.3]) places.push([cx + dx, hz + dz * k * 0.15]);
  // On the deck as it was measured, or on the one her model draws over it: the
  // room was measured to the foot of its windows' wall, and some models lay a
  // flat across it higher up.
  let helm = stand(K.helm, places);
  if (!helm) {
    const flats = new Map();
    const n = new THREE.Vector3();
    for (const t of near) {
      if (Math.abs(t.getNormal(n).y) < 0.95) continue;
      const y = Math.round(Math.max(t.a.y, t.b.y, t.c.y) * 10) / 10;
      flats.set(y, (flats.get(y) || 0) + Math.min(area, t.getArea()));
    }
    const decks = [...flats].filter(([y, a]) => a > area * 0.35 && y > b.f - 0.2 && y + interiorModel(K.helm).size[1] * 0.85 < top).sort((u, v) => u[0] - v[0]);
    for (const [y] of decks) {
      deckAt(y + 0.03);
      helm = stand(K.helm, places);
      if (helm) break;
    }
    // Nor there: the model has its own wheel and telegraphs in the room (the
    // Suzuya's, the Yugumo's), or a tower through the middle of it. What there
    // is still space for goes round them, on the widest deck there is.
    if (!helm) {
      const wide = decks.reduce((u, v) => (v[1] > (u ? u[1] : 0) * 1.2 ? v : u), null);
      deckAt(wide ? wide[0] + 0.03 : b.f + 0.02);
      helm = [cx, hz];
    }
  }
  // A deck under it all, where her model draws none.
  if (bare) {
    const mx = cx, mz = (front + back) / 2;
    // A foot short of her walls all round: measured to the outside of them, a
    // hand's breadth showed along the front of the Bogue's island.
    const kx = 1 - Math.max(0.04, 0.5 / (x1 - x0)), kz = 1 - Math.max(0.04, 0.5 / D);
    const shape = new THREE.Shape(P.map(([x, z]) => new THREE.Vector2(mx + (x - mx) * kx, -(mz + (z - mz) * kz))));
    const deck = new THREE.Mesh(new THREE.ShapeGeometry(shape), M.deck);
    deck.rotation.x = -Math.PI / 2;
    deck.position.y = floor - 0.01;
    inside.add(deck);
  }
  // Nothing where the quartermaster stands.
  put.push([helm[0] - 0.32, helm[0] + 0.32, helm[1] - 1.1, helm[1] - 0.2]);
  pair(K.bell, helm[0], [0.95, 0.8, 1.1, 1.25].flatMap((x) => [0.05, -0.2, -0.45, 0.25].map((z) => [x, helm[1] + z])));
  stand(K.compass, [0.45, 0.55, 0.7, 0.85].flatMap((z) => [0, 0.4, -0.4].map((x) => [helm[0] + x, front - z])));
  // Along the windows toward each side, and against the after end.
  const toward = (sx, from, half) => {
    const out = [];
    for (let z = from; z > back + 0.3; z -= 0.2) {
      const e = across(z);
      if (e) for (let k = 0; k < 5; k++) out.push([sx > 0 ? e[1] - half - 0.14 - k * 0.15 : e[0] + half + 0.14 + k * 0.15, z]);
    }
    return out;
  };
  pair(K.side, cx, toward(1, front - 0.5, 0.22).map(([x, z]) => [x - cx, z]));
  stand(K.chair, toward(-1, hz + 0.4, 0.32));
  const aft = [];
  for (let z = back + 0.55; z < hz - 0.4; z += 0.2) for (const x of [0.75, 1.0, 1.4]) for (const sx of [1, -1]) aft.push([sx > 0 ? x1 - x : x0 + x, z]);
  if (!stand('chart', aft, Math.PI)) stand('plot', aft, 0, 0.8);
}

/**
 * The inside of a bridge structure given by hand (`house`), for a ship whose
 * decks fall between the flats the walk in upperworks tries: the Matsu's
 * wheelhouse is a short one standing on a narrow deckhouse, and the walk went
 * by both and left her hollow. Read off her drawn plating:
 *   cabins   { z: [aft, fore], y: [deck, deckhead], half, bulkheads: [z, ...] }
 *   pipes    { z, top }: her voice pipes and wiring, up to her bridge
 * Her wheelhouse is her own (fitBridge).
 */
function houseInside(inside, { cabins: C, pipes: V }) {
  const [y0, y1] = C.y;
  const hgt = y1 - y0;
  const ends = [C.z[0], ...C.bulkheads, C.z[1]];
  for (const z of C.bulkheads) {
    box(inside, M.bulkhead, C.half * 2, hgt, 0.12, 0, (y0 + y1) / 2, z);
    // A door through it.
    box(inside, M.frame, 0.7, hgt * 0.8, 0.17, C.half * 0.45, y0 + hgt * 0.42, z);
  }
  // Each space a cabin: a bunk down one side, a locker and a desk down the other.
  for (let i = 0; i + 1 < ends.length; i++) {
    const zc = (ends[i] + ends[i + 1]) / 2;
    const long = Math.min(2.0, ends[i + 1] - ends[i] - 0.5);
    if (long < 1) continue;
    fitted(inside, 'bunks', 0.75, hgt * 0.8, long, C.half - 0.42, y0 + 0.02, zc, { turn: 2, give: 0.6 });
    box(inside, M.machine, 0.5, hgt * 0.75, 0.6, -C.half + 0.28, y0 + hgt * 0.375, zc - long * 0.32);
    box(inside, M.frame, 0.6, 0.06, long * 0.5, -C.half + 0.33, y0 + 0.76, zc + long * 0.22);
    box(inside, M.machine, 0.5, 0.73, long * 0.46, -C.half + 0.28, y0 + 0.365, zc + long * 0.22);
  }
  cyl(inside, M.frame, 0.3, 0.3, V.top - y0, 0, (y0 + V.top) / 2, V.z, 14);
}

/**
 * The inside of her upperworks.
 *
 * A ship's bridge tower was a hollow shell in this game: shoot the front off a
 * Cleveland's bridge and you were looking through her at the sky on the other
 * side, which is worse than looking at an undamaged bridge. Her hull has had
 * an inside for a while (see buildInterior); this is the other two-thirds of
 * her, and it is built the same way -- measured off the deckhouse plating that
 * was actually drawn, so the Fletcher's little deckhouse, the Hipper's tower
 * and the Iowa's fire-control tower all get an inside that fits them without
 * any of the five hulls in the yard saying a word about it.
 *
 * What goes in: a deck every eight feet, athwartships bulkheads making the
 * cabins and offices a deckhouse is full of, a trunk of uptakes and cable runs
 * going up through the middle of it, and -- at the highest, widest place
 * forward, which is where every ship in history put it -- the bridge itself,
 * with a wheel, a binnacle, a chart table and the telegraphs.
 */
function upperworks(inside, hull, bridged) {
  if (!hull.houseAt) return;
  const loa = hull.loa;
  const half = loa / 2;
  const deck = hull.sheer(0);
  const step = Math.max(2.3, Math.min(3.2, loa / 70));

  // How wide the house is at a station over a whole height, not at one height.
  //
  // Everything fitted in here has a height: a bulkhead is eight feet tall and
  // a trunk is thirty. A tower steps in as it goes up, so the width at the
  // middle of a bulkhead is not the width at the top of it, and the bulkhead
  // measured at its middle stands out through the plating at its head. The
  // narrowest anywhere it passes through is the only figure that fits.
  const roomAt = (z, ylo, yhi, zTo) => {
    const z1 = zTo === undefined ? z : zTo;
    // Finely enough that a plate's own faces are measured rather than stepped
    // over. The gap between the underside of a flight deck and the deck plate
    // itself is a couple of inches, and a sample spacing of a foot walks
    // straight past it -- which is a mess deck hanging in that gap.
    const nz = Math.max(1, Math.round(Math.abs(z1 - z) / (ENV_DZ * 0.5)));
    // An inch at a time up it: a deckhouse wall that stops an inch and a half
    // short of the deck it stands on leaves a slit a plate's lower face, laid
    // at that height, would stand out through.
    const ny = Math.max(4, Math.round((yhi - ylo) / 0.02));
    let lo = -Infinity;
    let hi = Infinity;
    for (let j = 0; j <= nz; j++) {
      const az = z + ((z1 - z) * j) / nz;
      for (let k = 0; k <= ny; k++) {
        const sp = hull.houseRay(az, ylo + ((yhi - ylo) * k) / ny);
        if (!sp) return null;
        if (sp.lo > lo) lo = sp.lo;
        if (sp.hi < hi) hi = sp.hi;
      }
    }
    // Held in off the plating on both sides, and it has to leave a room.
    const a = lo + HOUSE_MARGIN;
    const b = hi - HOUSE_MARGIN;
    return b - a < 0.8 ? null : { lo: a, hi: b, mid: (a + b) / 2, half: (b - a) / 2 };
  };

  // Where her deckhouse is, deck by deck: the run of stations that has plating
  // standing at that height, and how wide it is.
  const levels = [];
  for (let y = deck + step; y < hull.houseTop; y += step) {
    let z0 = Infinity;
    let z1 = -Infinity;
    let wide = 0;
    for (let z = -half * 0.98; z <= half * 0.98; z += HOUSE_DZ) {
      const w = hull.houseAt(z, y);
      if (w < 1.4) continue;
      if (z < z0) z0 = z;
      if (z > z1) z1 = z;
      if (w > wide) wide = w;
    }
    if (z1 - z0 < 4 || wide < 1.6) continue;
    levels.push({ y, z0, z1, wide });
  }
  if (!levels.length) return;

  for (const lv of levels) {
    // Not over a hull whose houses are not closed boxes (`openTop`): there
    // its flats and its bulkheads show through the gaps.
    if (hull.openTop && lv.y + step * 0.9 > hull.openTop((lv.z0 + lv.z1) / 2)) continue;
    // A flat between the two, cut to the width of the house at each station.
    // Built as a strip rather than one box, so a deckhouse that narrows as it
    // goes aft gets a deck that narrows with it.
    const n = Math.max(3, Math.round((lv.z1 - lv.z0) / 3));
    for (let i = 0; i < n; i++) {
      const za = lv.z0 + ((lv.z1 - lv.z0) * i) / n;
      const zb = lv.z0 + ((lv.z1 - lv.z0) * (i + 1)) / n;
      const zm = (za + zb) / 2;
      // The plate's own band, and separately a room standing over it: a deck
      // is cut to what fits where the deck is, and laid only where there is
      // somewhere to stand on it.
      const r = roomAt(za, lv.y - 0.12, lv.y + 0.12, zb);
      if (!r || !roomAt(za, lv.y + 0.25, lv.y + step * 0.5, zb)) continue;
      // And only under a roof: a ship drawn off a model whose decks step down
      // between her towers says how high her roof is everywhere, and a flat
      // laid above it would show through.
      if (hull.roofAt && [r.lo + 0.2, r.mid, r.hi - 0.2].some((x) => [za, zm, zb].some((z) => hull.roofAt(x, z) < lv.y + 0.4))) continue;
      box(inside, M.deck, r.half * 2, 0.18, zb - za, r.mid, lv.y, zm);
    }
    // The bulkheads that make it cabins and offices instead of one long space.
    const bhStep = Math.max(5, loa / 26);
    for (let z = lv.z0 + bhStep * 0.5; z < lv.z1; z += bhStep) {
      const r = roomAt(z - 0.1, lv.y, lv.y + step * 0.92, z + 0.1);
      if (!r || r.half < 1.2) continue;
      box(inside, M.bulkhead, r.half * 2, step * 0.86, 0.14, r.mid, lv.y + step * 0.47, z);
      // A door through it.
      box(inside, M.frame, r.half * 0.3, step * 0.55, 0.18,
        r.mid + r.half * 0.42, lv.y + step * 0.34, z);
    }
    // And the fore-and-aft passage, which is what a deckhouse is arranged
    // round. Down the middle of the house rather than down the middle of the
    // ship: on a carrier those are nine metres apart.
    if (lv.z1 - lv.z0 > 10) {
      const r = roomAt(lv.z0, lv.y, lv.y + step * 0.9, lv.z1);
      if (r) {
        box(inside, M.bulkhead, 0.14, step * 0.86, (lv.z1 - lv.z0) * 0.8,
          r.mid, lv.y + step * 0.47, (lv.z0 + lv.z1) / 2);
      }
    }
  }

  // The trunk: her uptakes and her cable runs, going up through the middle of
  // the house from the boiler rooms to the funnel. It is the reason a
  // deckhouse is the shape it is.
  const mid = levels[0];
  const zc = (mid.z0 + mid.z1) / 2;
  const foot = mid.y - step * 0.6;
  // As high as the house is still standing over this station, and no higher.
  // The uptakes stop at the funnel, and above the funnel there is a mast,
  // which is not a room and has nothing inside it.
  let top = foot;
  let room = null;
  for (const lv of levels) {
    const here = roomAt(zc - HOUSE_DZ * 1.2, foot, lv.y + step * 0.4, zc + HOUSE_DZ * 1.2);
    if (!here || here.half < 0.5) break;
    top = lv.y + step * 0.4;
    room = here;
  }
  if (room && hull.roofAt) {
    // Under the roof the model draws over it, and the foot over the deck under it.
    const t0 = Math.min(2.2, Math.max(0.4, room.half * 0.6));
    for (const x of [room.mid - t0, room.mid, room.mid + t0]) {
      for (const z of [zc - t0 * 1.2, zc, zc + t0 * 1.2]) top = Math.min(top, hull.roofAt(x, z) - 0.3);
    }
  }
  // A hull whose deckhouses are not closed boxes -- a model's, open under its
  // platforms and round its funnel's foot -- says how high a trunk may stand
  // without showing (`openTop`).
  if (room && hull.openTop) top = Math.min(top, hull.openTop(zc));
  if (room && top > foot + step * 0.6) {
    const trunk = Math.min(2.2, Math.max(0.4, room.half * 0.6));
    box(inside, M.machine, trunk * 2, top - foot, trunk * 2.4, room.mid, (foot + top) / 2, zc);
    for (let y = foot + 1.4; y < top; y += 2.2) {
      cyl(inside, M.pipe, 0.16, 0.16, 2.0, room.mid + trunk * 1.2, y, zc + trunk * 0.9, 6);
      cyl(inside, M.pipe, 0.16, 0.16, 2.0, room.mid - trunk * 1.2, y, zc - trunk * 0.9, 6);
    }
  }

  // The bridge.
  //
  // The forward end of the highest deck that is still a room rather than a
  // mast: that is where it was on every ship that ever had one, because it is
  // the place a captain can see over his own bow from.
  //
  // A director platform and a topmast are up there too, and they are neither:
  // a pillar a metre and a half across with a rangefinder on it is not a
  // wheelhouse, and a wheel built into one stands out in the open air with the
  // ship's plating nowhere near it. So the bridge has to be a level with a
  // room's worth of house standing over the whole height of it.
  let bridge = null;
  let bz = 0;
  let bw = 0;
  // Where athwartships the wheelhouse is. Nought on anything with her bridge
  // on the centreline, and nine metres to starboard on a carrier.
  let bx = 0;
  for (const lv of levels) {
    if (lv.wide < 2.2) continue;
    if (bridge && lv.y <= bridge.y) continue;
    // Walking aft from the forward end of the level for the first station
    // with a room over the whole of the bridge -- not over the middle of it.
    // The chart table is two metres abaft the wheel and the telegraphs a metre
    // forward of it, and a wheelhouse that only fits where the wheel is puts
    // the chart table out over her side.
    const back = Math.max(2.2, loa / 90);
    let found = null;
    let at = 0;
    for (let z = lv.z1 - back; z > lv.z0 + 1; z -= HOUSE_DZ) {
      const r = roomAt(z - 2.4, lv.y, lv.y + step * 0.8, z + 1.9);
      if (!r || r.half < 1.6) continue;
      found = r;
      at = z;
      break;
    }
    if (!found) continue;
    bridge = lv;
    bz = at;
    bw = found.half;
    bx = found.mid;
  }
  if (!bridge) return;
  const by = bridge.y + 0.12;
  // One set: if any of it would be looked at from outside, all of it goes
  // (`clipToPlating`), not a binnacle sawn through and a wheel left standing.
  if (!bridged) {
    const fit = new THREE.Group();
    fit.userData.fit = true;
    inside.add(fit);
    wheelhouse(fit, bx, by, bz, bw);
  }
  // And the armoured conning tower under it: the one place on the bridge that
  // is not a shell, going down through the house to the deck.
  //
  // Held to the house all the way down, not to the bridge alone: a tower steps
  // out as it comes down to the deck, but not always, and a conning tower
  // standing out through the front of the bridge structure is worse than none.
  // It follows the house athwartships too, because on a carrier the deck it
  // has to reach is nine metres off the ship's own centreline.
  // And only as far down as the house goes. It used to run to her main deck
  // whatever was in the way, which on a carrier is a tube from the island down
  // through the flight deck and out through her side into the sea, because the
  // island stands over the water and the main deck does not reach it.
  let lo = bx - bw;
  let hi = bx + bw;
  let base = by;
  for (let i = levels.length - 1; i >= 0; i--) {
    const lv = levels[i];
    if (lv.y > by) continue;
    const r = roomAt(bz + 0.4, lv.y, lv.y + step * 0.5);
    if (!r) break;
    base = lv.y;
    if (r.lo > lo) lo = r.lo;
    if (r.hi < hi) hi = r.hi;
  }
  if (hi - lo < 0.8 || by - base < step * 0.5) return;
  const cx = (lo + hi) / 2;
  const ct = Math.min(1.7, Math.max(0.4, ((hi - lo) / 2) * 0.55));
  cyl(inside, M.frame, ct, ct, by - base, cx, (base + by) / 2, bz + 0.4, 14);
  cyl(inside, M.machine, ct * 0.62, ct * 0.62, (by - base) * 0.9, cx,
    (base + by) / 2, bz + 0.4, 12);
}

// How finely her plating is felt over to keep her insides behind it (see
// `behindPlating`), how far behind it they are kept, and how small a plate
// that stands half out of her is cut before the part outside is left off.
const FEEL = 0.25;
const STEP = 4 * FEEL;
const BEHIND = 0.08;
const CUT_TO = 0.4;
// The biggest thing taken for a fitting, and left off whole, where it shows.
const FITTING = 4;
// How much of a fitting may be in sight from outside before it goes.
const MOSTLY = 0.4;

/**
 * Whether a point is inside her: with plating over it, under it, and to
 * either side of it.
 *
 * Everything inside her is fitted to her lines, or to her breadth at one
 * height and station, and neither knows a skeg from the water beside it, a
 * tunnel stern from the hull over it, or how fast she fines away between two
 * readings. This asks the steel itself, everywhere, in four directions, and
 * is the last word (see `clipToPlating`).
 *
 * Her plating is drawn twice onto a grid, once from above and once from
 * abeam, each node keeping the nearest and the farthest plate over it; a
 * point is inside her when the four nodes round it say so, both ways. A
 * shaft, a strut or a skeg under her is no bottom of hers, and is left out.
 * `open`: a carrier, whose flight deck is laid after her insides are fitted, so
 * that nothing is over them yet.
 */
function behindPlating(tris, open = false) {
  let x0 = Infinity, x1 = -Infinity, y0 = Infinity, y1 = -Infinity, z0 = Infinity, z1 = -Infinity;
  for (let i = 0; i < tris.length; i += 3) {
    const x = tris[i], y = tris[i + 1], z = tris[i + 2];
    if (x < x0) x0 = x; if (x > x1) x1 = x;
    if (y < y0) y0 = y; if (y > y1) y1 = y;
    if (z < z0) z0 = z; if (z > z1) z1 = z;
  }
  const nz = Math.ceil((z1 - z0) / FEEL) + 2;
  // One grid: across `u` (her breadth, or her height) by her length, keeping
  // the least and the most of the third way.
  const laid = (cu, cw, u0, u1, under = false) => {
    const nu = Math.ceil((u1 - u0) / FEEL) + 2;
    const lo = new Float32Array(nu * nz).fill(Infinity), hi = new Float32Array(nu * nz).fill(-Infinity);
    for (let i = 0; i < tris.length; i += 9) {
      const au = (tris[i + cu] - u0) / FEEL, az = (tris[i + 2] - z0) / FEEL, aw = tris[i + cw];
      const bu = (tris[i + 3 + cu] - u0) / FEEL, bz = (tris[i + 5] - z0) / FEEL, bw = tris[i + 3 + cw];
      const eu = (tris[i + 6 + cu] - u0) / FEEL, ez = (tris[i + 8] - z0) / FEEL, ew = tris[i + 6 + cw];
      const d = (bz - ez) * (au - eu) + (eu - bu) * (az - ez);
      if (d < 1e-9 && d > -1e-9) continue;
      const k0 = Math.max(0, Math.ceil(Math.min(az, bz, ez) - 1e-3)), k1 = Math.min(nz - 1, Math.floor(Math.max(az, bz, ez) + 1e-3));
      const j0 = Math.max(0, Math.ceil(Math.min(au, bu, eu) - 1e-3)), j1 = Math.min(nu - 1, Math.floor(Math.max(au, bu, eu) + 1e-3));
      for (let k = k0; k <= k1; k++) {
        for (let j = j0; j <= j1; j++) {
          const p = ((bz - ez) * (j - eu) + (eu - bu) * (k - ez)) / d;
          if (p < -1e-4) continue;
          const q = ((ez - az) * (j - eu) + (au - eu) * (k - ez)) / d;
          if (q < -1e-4 || p + q > 1.0001) continue;
          const w = p * aw + q * bw + (1 - p - q) * ew, at = j * nz + k;
          if (w < lo[at]) lo[at] = w;
          if (w > hi[at]) hi[at] = w;
        }
      }
    }
    // A line of nodes that fell in a crack between two plates (the halves of a
    // bottom, down her keel) reads what is far beyond it: it is the plate
    // either side of it. Left so, her centreline bulkhead went, end to end.
    for (const step of [nz, 1]) {
      const wasLo = lo.slice(), wasHi = hi.slice();
      for (let j = step === nz ? 1 : 0; j < (step === nz ? nu - 1 : nu); j++) {
        for (let k = step === 1 ? 1 : 0; k < (step === 1 ? nz - 1 : nz); k++) {
          const at = j * nz + k;
          const l = Math.max(wasLo[at - step], wasLo[at + step]), h = Math.min(wasHi[at - step], wasHi[at + step]);
          if (wasLo[at] > l + STEP) lo[at] = l;
          if (wasHi[at] < h - STEP) hi[at] = h;
        }
      }
    }
    // What hangs under her in a strip narrower than a metre is no bottom of
    // hers: raised to what is round it (the most of the nodes about each, and
    // the least of those).
    if (under) {
      const row = new Float32Array(Math.max(nu, nz) + 4);
      for (const most of [true, false]) {
        for (const [lines, first, count, step] of [[nu, nz, nz, 1], [nz, 1, nu, nz]]) {
          for (let l = 0; l < lines; l++) {
            const at = l * first;
            row.fill(Infinity, 0, count + 4);
            for (let i = 0; i < count; i++) row[i + 2] = lo[at + i * step];
            for (let i = 0; i < count; i++) {
              const p = row[i], q = row[i + 1], r = row[i + 2], s = row[i + 3], t = row[i + 4];
              lo[at + i * step] = most ? Math.max(p, q, r, s, t) : Math.min(p, q, r, s, t);
            }
          }
        }
      }
    }
    return (u, z, w) => {
      const j = Math.floor((u - u0) / FEEL), k = Math.floor((z - z0) / FEEL);
      if (j < 0 || j + 1 >= nu || k < 0 || k + 1 >= nz) return false;
      // The plate itself between the four, not the worst of them: under a
      // sloping bottom that took a strip of her a hand or more deep.
      const fu = (u - u0) / FEEL - j, fz = (z - z0) / FEEL - k;
      let least = 0, most = 0, deep = -Infinity, near = Infinity, low = Infinity, far = -Infinity;
      for (let a = 0; a < 2; a++) {
        for (let b = 0; b < 2; b++) {
          const at = (j + a) * nz + k + b, of = (a ? fu : 1 - fu) * (b ? fz : 1 - fz);
          // (No plate at all there. Not `hi < lo`: raised to what is round it,
          // the only plate over a lift's well is a hair over itself.)
          if (!Number.isFinite(hi[at]) || !Number.isFinite(lo[at])) return false;
          least += lo[at] * of; most += hi[at] * of;
          if (lo[at] > deep) deep = lo[at]; if (lo[at] < low) low = lo[at];
          if (hi[at] < near) near = hi[at]; if (hi[at] > far) far = hi[at];
        }
      }
      // But where she steps (a sponson's end, a counter), there is no plate
      // between the four, and the worst of them it is.
      if (deep - low > STEP) least = deep;
      if (far - near > STEP) most = near;
      return w > least + BEHIND && (w < most - BEHIND || (under && open));
    };
  };
  const over = laid(0, 1, x0, x1, true), abeam = laid(1, 0, y0, y1);
  globalThis.__why = (x, y, z) => (over(x, z, y) ? '' : 'over' + over.why) + (abeam(y, z, x) ? '' : ' abeam');
  return (x, y, z) => over(x, z, y) && abeam(y, z, x);
}

/**
 * Leave off every part of her insides that is not behind her plating (see
 * `behindPlating`): a plate wholly outside her goes, one that stands half
 * out of her is cut small and loses the half that does.
 */
function clipToPlating(g, list, behind, shown = null) {
  let within = behind;
  g.updateMatrixWorld(true);
  const inv = g.matrixWorld.clone().invert(), m = new THREE.Matrix4(), v = new THREE.Vector3();
  const gone = [];
  // Whether a face is inside her all over: 1 all of it, -1 none, 0 some.
  const asked = (ax, ay, az, bx, by, bz, cx, cy, cz) => {
    const far = Math.max((ax - bx) ** 2 + (ay - by) ** 2 + (az - bz) ** 2, (bx - cx) ** 2 + (by - cy) ** 2 + (bz - cz) ** 2, (cx - ax) ** 2 + (cy - ay) ** 2 + (cz - az) ** 2);
    // A fitting's own small faces: asked at their middles.
    if (far < 0.06) return within((ax + bx + cx) / 3, (ay + by + cy) / 3, (az + bz + cz) / 3) ? 1 : -1;
    const n = Math.max(1, Math.min(60, Math.ceil(Math.sqrt(far) / CUT_TO)));
    let yes = false, no = false;
    for (let i = 0; i <= n; i++) {
      for (let j = 0; i + j <= n; j++) {
        const p = i / n, q = j / n, r = 1 - p - q;
        if (within(ax * p + bx * q + cx * r, ay * p + by * q + cy * r, az * p + bz * q + cz * r)) yes = true; else no = true;
        if (yes && no) return 0;
      }
    }
    return no ? -1 : 1;
  };
  const meshes = [];
  for (const o of list) o.traverse((q) => { if (q.isMesh && !q.userData.ownRoom && q.geometry?.attributes?.position) meshes.push(q); });
  // A fitting that stands for the most part where it would be looked at from
  // outside through an opening of hers (`shown`): not drawn at all. One of
  // which only a corner shows is what a man would see there, and stays whole.
  const fittings = new Set();
  if (shown) {
    const seen = (o) => {
      const pos = o.geometry.attributes.position, box = new THREE.Box3();
      m.multiplyMatrices(inv, o.matrixWorld);
      const at = [];
      for (let i = 0; i < pos.count; i++) { v.fromBufferAttribute(pos, i).applyMatrix4(m); box.expandByPoint(v); at.push(v.x, v.y, v.z); }
      box.getSize(v);
      if (Math.max(v.x, v.y, v.z) > FITTING) return false;
      let on = 0, of = 0;
      const idx = o.geometry.index, n = idx ? idx.count : pos.count;
      for (let i = 0; i + 2 < n; i += 3) {
        const [a, b, c] = [0, 1, 2].map((k) => 3 * (idx ? idx.getX(i + k) : i + k));
        for (let j = 0; j <= 4; j++) for (let k = 0; j + k <= 4; k++) {
          const p = j / 4, q = k / 4, r = 1 - p - q;
          of++;
          if (shown(at[a] * p + at[b] * q + at[c] * r, at[a + 1] * p + at[b + 1] * q + at[c + 1] * r, at[a + 2] * p + at[b + 2] * q + at[c + 2] * r)) on++;
        }
      }
      fittings.add(o);
      return on > of * MOSTLY;
    };
    const out = new Set();
    for (const o of meshes) if (!out.has(o) && seen(o)) { const set = o.parent?.userData.fit ? o.parent.children : [o]; for (const q of set) out.add(q); }
    for (const o of out) o.removeFromParent();
    for (let i = meshes.length - 1; i >= 0; i--) if (out.has(meshes[i])) meshes.splice(i, 1);
  }
  for (const o of meshes) {
    within = shown && !fittings.has(o) ? (x, y, z) => behind(x, y, z) && !shown(x, y, z) : behind;
    const geo = o.geometry, idx = geo.index, pos = geo.attributes.position;
    m.multiplyMatrices(inv, o.matrixWorld);
    const P = new Float64Array(pos.count * 3);
    for (let i = 0; i < pos.count; i++) v.fromBufferAttribute(pos, i).applyMatrix4(m).toArray(P, i * 3);
    // For build/prune-gaps.mjs, which asks what of this could be seen.
    globalThis.__insideCut?.(o, P, idx, behind, fittings.has(o) ? null : shown);
    const n = idx ? idx.count : pos.count, says = new Int8Array(n / 3);
    let whole = true;
    for (let i = 0; i + 2 < n; i += 3) {
      const a = 3 * (idx ? idx.getX(i) : i), b = 3 * (idx ? idx.getX(i + 1) : i + 1), c = 3 * (idx ? idx.getX(i + 2) : i + 2);
      const is = asked(P[a], P[a + 1], P[a + 2], P[b], P[b + 1], P[b + 2], P[c], P[c + 1], P[c + 2]);
      if (is < 1) whole = false;
      says[i / 3] = is;
    }
    if (whole) continue;
    const names = Object.keys(geo.attributes), A = names.map((k) => geo.attributes[k]), out = names.map(() => []);
    const read = (i) => A.map((at) => { const r = []; for (let c = 0; c < at.itemSize; c++) r.push(at.array[i * at.itemSize + c]); return r; });
    const lay = (t) => { for (const c of t) c[1].forEach((vals, k) => out[k].push(...vals)); };
    const cut = (t, a) => {
      if (a < 0) return;
      if (a > 0) { lay(t); return; }
      const e = [0, 1, 2].map((k) => t[k][0].distanceTo(t[(k + 1) % 3][0])), far = Math.max(...e);
      if (far < CUT_TO) return;
      const k = e.indexOf(far), p = t[k], q = t[(k + 1) % 3], r = t[(k + 2) % 3];
      const mid = [p[0].clone().add(q[0]).multiplyScalar(0.5), p[1].map((vals, j) => vals.map((x, c) => (x + q[1][j][c]) / 2))];
      for (const h of [[p, mid, r], [mid, q, r]]) cut(h, asked(...h[0][0].toArray(), ...h[1][0].toArray(), ...h[2][0].toArray()));
    };
    for (let i = 0; i + 2 < n; i += 3) {
      if (says[i / 3] < 0) continue;
      cut([0, 1, 2].map((k) => { const j = idx ? idx.getX(i + k) : i + k; return [new THREE.Vector3().fromArray(P, j * 3), read(j)]; }), says[i / 3]);
    }
    if (!out[0].length) { gone.push(o); continue; }
    const made = new THREE.BufferGeometry();
    names.forEach((k, j) => made.setAttribute(k, new THREE.BufferAttribute(new A[j].array.constructor(out[j]), A[j].itemSize, A[j].normalized)));
    o.geometry = made;
  }
  for (const o of gone) o.removeFromParent();
}

/** Her armour, built before her insides were, that is to be kept behind her plating as they are. */
function heldIn(g) {
  const out = [];
  g.traverse((o) => { if (o.isMesh && o.userData.held) out.push(o); });
  return out;
}

/** The insides already worked out, by the plating they were fitted to. */
const INSIDES = new Map();

/**
 * A key for a set of plating: every coordinate of it, hashed, and the lines it
 * was drawn to. Two ships share insides only if they share every triangle.
 */
function insideKey(tris, hull) {
  let h1 = 0x811c9dc5 | 0, h2 = 0x01000193 | 0;
  const f = new Float32Array(1);
  const u = new Uint32Array(f.buffer);
  for (let i = 0; i < tris.length; i++) {
    f[0] = tris[i];
    h1 = Math.imul(h1 ^ u[0], 16777619);
    h2 = Math.imul(h2 + u[0], 2246822519) ^ (h2 >>> 13);
  }
  return `${tris.length}:${h1 >>> 0}:${h2 >>> 0}:${hull.loa}:${hull.keelY(0)}:${hull.sheer(0)}`;
}

/**
 * Her own copy of a set of insides: her own meshes, on the same geometry and
 * the same materials.
 *
 * The geometry is not copied. Every hull that has insides welds them into her
 * own buffers the moment they are fitted (mergeStatic, straight after
 * buildInterior), and the weld only reads what it is given: what a battle
 * marks, cuts and scorches is the weld's own copy. A copy of every bulkhead
 * and platform here as well was the best part of half a second a ship, for
 * buffers that were read once and thrown away.
 */
function copyInside(src) {
  return src.clone(true);
}

// (Her bulkheads are her class's, and the lines do not say which that is: see insideOf.)
let buildingClass = null;
/** Say which class the ship now being built is, so she is given her own bulkheads. */
export function insideOf(classId) { buildingClass = classId; }

/**
 * Build the whole of the inside of a hull.
 *
 * `hull` wants `loa`, `shellAt(t, y)`, `keelY(t)`, `sheer(t)`, and optionally
 * `zAt(t, y)` if her stem and counter are raked -- which is the same interface
 * every hull in the yard already has for building her plating.
 */
export function buildInterior(g, hull) {
  const given = hull;
  // Fitted to the plating she is actually drawn with, not to the lines alone.
  //
  // Every hull carries a set of lines -- shellAt, keelY, sheer -- and the
  // plating is lofted through them. But a warship is not her lines: she is
  // built out of the lines plus everything the yard did on top of them, and
  // the two do not agree everywhere. A hull that tucks in under the waterline
  // faster than shellAt says, a counter that narrows towards the sternpost, a
  // forefoot that is finer than the curve it was drawn from -- the lines are
  // generous there by a metre in a cruiser and by six in the Hipper, and an
  // interior built to the generous number stands outside the plating.
  //
  // That is the bulkhead you can see from alongside, and it is worst below the
  // waterline because that is where the difference is worst.
  //
  // So the plating already in the group is measured -- it is all built before
  // this runs -- and the lines are held to it: never wider than the ship
  // actually is at that point, less a hand's breadth so nothing is flush with
  // the shell.
  //
  // All of that is measured off her plating and nothing else, so two ships
  // drawn with the same plating have the same insides to the last bolt -- and
  // working them out is most of the time it takes to build a ship: three and a
  // half seconds for the Fuso, which is a battle that stops dead whenever one
  // joins it. So the insides are worked out once for each set of plating and
  // every later ship of the class is given her own copy of them.
  const tris = platingTriangles(g);
  const cls = SHIP_CLASSES[buildingClass];
  const bulkheads = cls ? compartmentsOf(cls).heads.map((h) => h.z)
    : [0.87, 0.6, 0.4, 0.2, 0, -0.2, -0.41, -0.62, -0.92].map((t) => (t * hull.loa) / 2);
  const key = globalThis.__INSIDE_TRACE ? null : `${insideKey(tris, hull)}:${cls ? bridgeOf(cls).helm : ''}:${bulkheads.map((z) => z.toFixed(1))}${INSIDE_GAPS[buildingClass] ? buildingClass : ''}`;
  const kept = key && INSIDES.get(key);
  if (kept) {
    const inside = copyInside(kept.inside);
    g.add(inside);
    g.userData.lines = kept.lines;
    heldIn(g).forEach((o, i) => { if (kept.held[i]) o.geometry = kept.held[i]; else o.removeFromParent(); });
    return inside;
  }
  hull = heldToPlating(g, hull, tris);

  const inside = new THREE.Group();
  inside.userData.inside = true;
  g.add(inside);
  // The lines she was built to, kept on her. Anything that wants to know where
  // her plating is -- the check that nothing inside her sticks out through it,
  // the flooding, the way she settles -- asks her rather than working it out
  // again from a copy of the numbers.
  g.userData.lines = hull;

  if (globalThis.__INSIDE_TRACE) globalThis.__INSIDE_TRACE(inside, hull);

  const keel = hull.keelY(0);
  const deck = hull.sheer(0);
  const depth = deck - keel;

  // The double bottom, and the tank top you walk on above it. Every warship of
  // the period had one: it is the difference between grounding and sinking.
  platform(inside, M.red, hull, keel + Math.max(0.5, depth * 0.06), -0.94, 0.94, 0.15, 30);
  const sole = keel + Math.max(0.7, depth * 0.10);
  platform(inside, M.oil, hull, sole, -0.94, 0.94, 0.3, 30);

  // Platform deck, lower deck, and the underside of the main deck: three of
  // them in anything cruiser-sized, two in a destroyer.
  const levels = [];
  let bunked = 0;
  const n = hull.loa > 150 ? 3 : 2;
  for (let i = 1; i <= n; i++) {
    const y = sole + ((deck - sole) * i) / (n + 1);
    levels.push(y);
    platform(inside, M.deck, hull, y, -0.96, 0.96, 0.25, 30);
  }
  const machTop = levels[0];

  // Her bulkheads, every one she is divided by: the same ones that hold the
  // sea back in the battle and stand on the damage board (bulkheads.js). One
  // that comes in the middle of a boiler or a turbine set is drawn at the end
  // of it, a metre or two along, as the men who built her would have put it.
  // Measured off her plating, which for a ship in a painted skin is not in
  // the group yet: she hands her plain hull over to be measured instead.
  const side = given.plating ? platingTriangles(given.plating()) : tris;
  const gaps = machineryGaps(hull);
  const stood = [];
  for (const at of bulkheads) {
    let z = at;
    if (gaps.length && z > gaps[0] - 1 && z < gaps[gaps.length - 1] + 1) z = gaps.reduce((a, b) => (Math.abs(b - z) < Math.abs(a - z) ? b : a));
    if (stood.some((q) => Math.abs(q - z) < 1)) continue;
    const t = stationAt(hull, z, 0);
    if (t <= -0.985 || t >= 0.985) continue;
    // Not where she has no depth to stand one in: over her counter.
    if (hull.sheer(t) - hull.keelY(t) < 1.5) continue;
    stood.push(z);
    // As high as the lower deck where her deck breaks beside it: to the higher
    // one its head came up through the other (the New Orleans's well deck).
    const head = Math.min(...[-0.6, 0, 0.6].map((dz) => hull.sheer(stationAt(hull, z + dz, 0))));
    bulkhead(inside, M.bulkhead, hull, t, head, side);
  }

  // What is between her decks everywhere else: the minor bulkheads that make
  // mess decks, stores and passageways out of one long space, and the ladders
  // between one deck and the next. Without them a ship opened up is a hollow
  // box with a boiler in it.
  for (let li = 0; li < levels.length; li++) {
    const y0 = li === 0 ? sole : levels[li - 1];
    const y1 = levels[li];
    const hgt = y1 - y0;
    if (hgt < 1.2) continue;
    const step = Math.max(8, hull.loa / 16);
    const lo = Math.max(-0.94, reachAt(hull, y0, -1)) * (hull.loa / 2);
    const hi = Math.min(0.94, reachAt(hull, y0, 1)) * (hull.loa / 2);
    for (let z = lo; z <= hi; z += step) {
      const t = stationAt(hull, z, (y0 + y1) / 2);
      // Not through the machinery: that space is one space from the tank top
      // to the deck over it, which is why it is the one that sinks her.
      if (li === 0 && t > -0.22 && t < 0.22) continue;
      // As wide as she is the narrower side of it: where her bow fines away
      // a plate cut to her breadth at its middle stands out of her.
      const half = Math.min(...[-0.6, 0, 0.6].map((dz) => roomAt(hull, z + dz, 0.12, y0 + 0.1, y1 - 0.1))) * 0.94;
      if (half < 0.6) continue;
      box(inside, M.bulkhead, half * 2, hgt * 0.94, 0.16, 0, (y0 + y1) / 2, z);
      // A door through it, so it reads as a bulkhead and not a wall.
      box(inside, M.frame, half * 0.28, hgt * 0.6, 0.2, half * 0.4, y0 + hgt * 0.3, z);
      // And the men who live there: a block of bunks and lockers either side
      // of the centreline bulkhead in the mess deck abaft it, on the decks
      // above the machinery -- every third, which is still a ship's
      // company's worth, and is what her insides can afford.
      if (li > 0 && bunked++ % 3 === 0 && hgt > 1.9) {
        const zb = z - Math.min(step * 0.3, 3);
        const hb = roomAt(hull, zb, 1.6, y0 + 0.1, y1 - 0.1) * 0.94;
        const deep = Math.min(hb * 0.42, 1.7);
        if (deep > 0.6) {
          const lb = Math.min(step * 0.42, 4.2);
          for (const sd of [-1, 1]) {
            const xa = sd > 0 ? 0.1 : -0.1 - deep;
            const nz = Math.ceil(lb / 0.5);
            const zs = Array.from({ length: nz + 1 }, (_, i) => zb - lb / 2 + (lb * i) / nz);
            if (!enclosed(tris, xa, xa + deep, [y0 + 0.3, y0 + hgt * 0.45, y0 + hgt * 0.86], zs)) continue;
            fitted(inside, 'bunks', deep, hgt * 0.86, lb, sd * (0.1 + deep / 2), y0 + 0.06, zb,
              { turn: sd > 0 ? 0 : 2, give: 0.6 });
          }
        }
      }
    }
    // The centreline bulkhead, fore and aft, that the flats are either side of.
    // Stopped short of where her keel comes up to meet the counter and the
    // forefoot: run out to a fixed station it hangs below the bottom of her.
    const aft = Math.max(-0.92, reachAt(hull, y0, -1));
    const fwd = Math.min(0.92, reachAt(hull, y0, 1));
    // In lengths, each no higher than the deck over it: toward her ends her
    // deck comes down below the flat it was struck from amidships, and a
    // bulkhead run out at the height of that flat stands up through it.
    for (const [ca, cb] of [[aft, -0.24], [0.24, fwd]]) {
      if (cb - ca < 0.08) continue;
      const za = zOf(hull, ca);
      const zb = zOf(hull, cb);
      const n = Math.max(1, Math.ceil((zb - za) / 6));
      for (let k = 0; k < n; k++) {
        const z0 = za + ((zb - za) * k) / n, z1 = za + ((zb - za) * (k + 1)) / n;
        const top = Math.min(y0 + hgt * 0.97, ...[z0, (z0 + z1) / 2, z1].map((z) => hull.sheer(Math.max(-1, Math.min(1, z / (hull.loa / 2)))) - 0.12));
        if (top - y0 < 0.6) continue;
        // Nor out through her where she is too fine to hold it: at her stem
        // her two sides close on her centreline.
        const tz = (z) => Math.max(-1, Math.min(1, z / (hull.loa / 2)));
        if ([z0, z1].some((z) => [y0 + hgt * 0.03, top].some((y) => hull.shellAt(tz(z), y) < 0.35))) continue;
        box(inside, M.bulkhead, 0.16, top - y0 - hgt * 0.03, z1 - z0, 0, (y0 + hgt * 0.03 + top) / 2, (z0 + z1) / 2);
      }
    }
    // And a ladder down to the deck below, abaft the machinery.
    const zl = zOf(hull, -0.34);
    const hl = narrowest(hull, -0.34, y0, y1) * 0.5;
    const lad = new THREE.Mesh(new THREE.BoxGeometry(1.0, hgt, 0.14), M.frame);
    lad.position.set(hl, (y0 + y1) / 2, zl);
    lad.rotation.x = 0.45;
    inside.add(lad);
  }

  // Her upperworks have an inside too. Built after the hull's, because it is
  // measured off the same plating walk and wants the held lines.
  //
  // Unless she is a ship whose upperworks are not a deckhouse. This walk finds
  // the plating standing above the deck it was given and furnishes it with
  // mess decks, cabins and passages, which is right for a bridge tower and
  // badly wrong for a carrier: the thing standing above a carrier's hangar
  // deck is the hangar, and the thing standing above that is the flight deck.
  // Furnished, she gets cabin bulkheads through the middle of the hangar and
  // deck plates cutting up through the runway -- forty metres of accommodation
  // in the one part of the ship that is deliberately empty. A hull that models
  // that space itself says so with `hollow`.
  // Her bridge itself is fitted out where it was measured, a carrier's in her
  // island like anybody else's.
  const own = measuredBridge(cls);
  if (own) {
    const n = inside.children.length;
    fitBridge(inside, tris, own);
    // Stood clear of her own steel in a room measured off it, so they need no
    // clipping: her windows would have cost her the whole bridge. A bridge open
    // to the sky is one with its gear in sight, but no modern ship has one: hers
    // was measured on the roof (the Guangzhou's).
    if (own.r || !MODERN_SHIPS.has(cls.id)) for (const o of inside.children.slice(n)) o.userData.ownRoom = true;
  }
  if (hull.house) houseInside(inside, hull.house);
  else if (!hull.hollow) upperworks(inside, hull, !!own);

  machinery(inside, hull, sole, machTop);
  // Magazines under where the turrets are: forward between the collision
  // bulkhead and the machinery, aft between the machinery and the steering.
  const cal = Math.min(0.42, Math.max(0.13, hull.loa / 800));
  magazine(inside, hull, 0.26, 0.54, sole, levels[0], cal);
  magazine(inside, hull, -0.56, -0.28, sole, levels[0], cal);
  steering(inside, hull, sole);
  cableLockers(inside, hull, sole);

  // Frames: the ribs she is built on, showing between the decks where the
  // plating has come off.
  const rib = Math.max(2, Math.round(hull.loa / 26));
  for (let i = 0; i <= rib; i++) {
    const t = -0.96 + (1.92 * i) / rib;
    const y0 = hull.keelY(t) + 0.25;
    const y1 = hull.sheer(t) - 0.25;
    if (y1 - y0 < 1) continue;
    for (let j = 0; j < 5; j++) {
      const ya = y0 + ((y1 - y0) * j) / 5;
      const yb = y0 + ((y1 - y0) * (j + 1)) / 5;
      // Each length of rib is drawn at the station its own height belongs to,
      // and sized to fit at every corner of itself. A frame is a plate with
      // thickness and height, so it stands at several stations at once, and
      // one fitted to the station at its middle has its corners through the
      // plating anywhere the hull is curving -- which at the ends is
      // everywhere.
      const z = hull.zAt ? hull.zAt(t, (ya + yb) / 2) : zOf(hull, t);
      const half = roomAt(hull, z, 0.16, ya, yb);
      if (half < 0.5) continue;
      for (const s of [-1, 1]) {
        // Set in far enough that the frame is behind the plating rather than
        // flush with it. Flush, the two surfaces are at the same place and
        // which one is drawn is down to the last decimal place of the depth
        // buffer -- so the frame shows through her side in patches.
        box(inside, M.frame, 0.14, yb - ya, 0.3, s * (half - 0.4), (ya + yb) / 2, z);
      }
    }
  }
  // And whatever of all that still stands out of her, left off: her insides
  // are never seen from outside a hull that is whole.
  const held = heldIn(g);
  // Nor where she is open by design and they would be looked at (insideGaps.js).
  const behind = behindPlating(platingTriangles(given.plating ? given.plating() : g, true), given.hollow);
  const cells = INSIDE_GAPS[buildingClass] && new Set(INSIDE_GAPS[buildingClass].split(' '));
  const shown = cells && ((x, y, z) => cells.has(`${Math.floor(x * 2)},${Math.floor(y * 2)},${Math.floor(z * 2)}`));
  clipToPlating(g, [inside, ...held], behind, shown);
  hull.release?.();
  // Kept for the next of her class, before anything welds it into her.
  if (key) INSIDES.set(key, { inside: copyInside(inside), lines: hull, held: held.map((o) => (o.parent ? o.geometry : null)) });
  return inside;
}

/**
 * A splitter for `mergeStatic`, so a hull is welded one mesh per compartment
 * per material instead of one per material.
 *
 * It costs a handful of extra draw calls and it buys the whole of this: a
 * compartment blown out of her can have its plating taken away, and what is
 * behind the plating is the inside of the ship.
 */
export function bySection(loa) {
  const half = loa / 2;
  return (mesh, cx, cy, cz) => {
    for (let o = mesh; o; o = o.parent) {
      // Her insides are never taken away -- they are what you are meant to be
      // looking at -- so they all go in one buffer whatever compartment they
      // are in, and the split costs nothing there.
      if (o.userData && o.userData.inside) return 'in';
    }
    return `out:${sectionAt(cz / half)}`;
  };
}

/**
 * Which compartment's plating a welded mesh is, or null if it is not plating.
 *
 * This is the whole interface the renderer needs to open a ship up: hide the
 * plating of a compartment that is gone and what is behind it -- her decks,
 * her frames, her machinery -- is already there to be seen.
 */
export function meshSection(mesh) {
  const key = mesh.userData.mergeKey;
  if (!key || !key.startsWith('out:')) return null;
  return key.slice(4);
}
