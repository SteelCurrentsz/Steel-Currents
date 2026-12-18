// The inside of a heavy bomber: the space her crew lived in for eight hours,
// built to her own shape so a man can walk through it.
//
// Every bomber in the game is drawn off a model of her outside and nothing
// else. Her inside is made here, off that outside: her fuselage is sliced
// across every quarter metre of her length, and each slice gives the shape
// of her inside there -- where her skin is, all the way round, and which of
// it is glass. Out of those come:
//
//   the lining      her inner skin, painted the way the inside of an
//                   aeroplane was, with her glazing left open to see out of
//   the structure   a frame every half metre round her, stringers along her
//   the floor       laid across her at a height her belly allows, raised over
//                   a bay low in her belly (the Lancaster's, the Fortress's)
//                   and narrowed to a catwalk through one that is not
//   the spars       humps across the floor where the wing goes through her,
//                   to be stepped over
//   the bulkheads   walls across her, each with a door in it
//   her stations    the flight deck and its panel, the bomb aimer's couch in
//                   her nose, the navigator's table, the wireless rack, the
//                   oxygen bottles, the ammunition -- and her crew at them
//
// Where each station goes is the hand-built heavies' own catalogue of her
// (HEAVY[kind].inside), stretched from the loft's length onto the model's.
//
// What comes back carries `walk`: the floor's height, how wide it is and how
// high the deckhead is at any point along her, the bulkheads and their doors,
// and what stands on the floor -- everything the bomber yard needs to let a
// player walk through her (see BomberScene.walkAboard).

import * as THREE from '../../../vendor/three.module.js';
import { airman } from './airman.js';

const STEP = 0.25;       // metres between slices
const RAYS = 32;         // directions round each slice
const LINE = 0.05;       // how far in from her skin the lining is

let MAT = null;
function mats() {
  if (MAT) return MAT;
  // A little light of their own on everything: the inside of a fuselage is lit
  // by what comes through her windows and by a lamp or two, and none of that
  // is a sun overhead. Without it her deckhead, facing down, was black.
  const lam = (color, glow = 0.26, extra = {}) => {
    const c = new THREE.Color(color);
    return new THREE.MeshLambertMaterial({ color: c, emissive: c.clone().multiplyScalar(glow), side: THREE.DoubleSide, ...extra });
  };
  MAT = {
    // The inside of an aeroplane of the war: zinc chromate over bare alloy,
    // a dull green-grey, and darker where it is structure.
    lining: lam(0x7b8466, 0.3, { vertexColors: true }),
    frame: lam(0x5c654f, 0.22),
    floor: lam(0x80704f, 0.26),
    tread: lam(0x46413a, 0.2),
    metal: lam(0x8a9197),
    dark: lam(0x2c2f32, 0.15),
    panel: lam(0x1f2224, 0.12),
    dial: lam(0xe2dcc6, 0.45),
    seat: lam(0x5a4431),
    oxygen: lam(0xc2a73a),
    red: lam(0x9a2219),
    chart: lam(0xe3dbc0, 0.4),
    canvas: lam(0x7a7452),
    olive: lam(0x56604a, 0.24),
    rail: lam(0x9aa1a6, 0.3),
    armour: lam(0x50565a, 0.18),
    cable: lam(0x2a2a26, 0.1),
    lamp: new THREE.MeshBasicMaterial({ color: 0xffe2a8 }),
  };
  for (const m of Object.values(MAT)) m.userData.painted = true;
  return MAT;
}

// ---- her shape, sliced -----------------------------------------------------

/**
 * Every triangle of her outside -- her airframe and, apart, her glass -- in
 * her own frame, binned by where along her it lies.
 */
function hullOf(p) {
  const body = [], glass = [];
  p.updateMatrixWorld(true);
  const inv = new THREE.Matrix4().copy(p.matrixWorld).invert();
  const v = new THREE.Vector3();
  // Not her skin: her turrets and their guns, her airscrews, what hangs in
  // her bay or under her wings, and her crew.
  const skip = new Set();
  for (const t of p.userData.turrets || []) skip.add(t.ring);
  for (const h of p.userData.props || []) skip.add(h);
  for (const c of [...(p.userData.rack || []), ...(p.userData.stores || [])]) skip.add(c);
  const meshes = [];
  const walk = (o) => {
    if (skip.has(o) || o.userData.airman || o.userData.interior) return;
    if (o.isMesh) meshes.push(o);
    for (const c of o.children) walk(c);
  };
  walk(p);
  for (const o of meshes) {
    if (!o.geometry?.attributes.position) continue;
    const m = o.material;
    if (Array.isArray(m)) continue;
    const isGlass = m.transparent;
    // Her airframe is the painted pieces, single-sided; not the inside of
    // her bay, which is drawn both sides.
    if (!isGlass && (!o.geometry.attributes.color || m.side === THREE.DoubleSide)) continue;
    const out = isGlass ? glass : body;
    // Her whole airframe, as the model has it, even where her cabin has had
    // its inside taken out of it (see clearInside).
    const geo = o.userData.fullGeometry || o.geometry;
    const pos = geo.attributes.position;
    const idx = geo.index;
    const mw = new THREE.Matrix4().multiplyMatrices(inv, o.matrixWorld);
    const n = idx ? idx.count : pos.count;
    for (let i = 0; i < n; i++) {
      v.fromBufferAttribute(pos, idx ? idx.getX(i) : i).applyMatrix4(mw);
      out.push(v.x, v.y, v.z);
    }
  }
  return { body: new Slicer(body), glass: new Slicer(glass) };
}

class Slicer {
  constructor(tris) {
    this.t = Float32Array.from(tris);
    let lo = Infinity, hi = -Infinity;
    for (let i = 2; i < this.t.length; i += 3) { lo = Math.min(lo, this.t[i]); hi = Math.max(hi, this.t[i]); }
    this.lo = lo; this.hi = hi;
    this.bins = new Map();
    for (let f = 0; f < this.t.length / 9; f++) {
      const z0 = Math.min(this.t[f * 9 + 2], this.t[f * 9 + 5], this.t[f * 9 + 8]);
      const z1 = Math.max(this.t[f * 9 + 2], this.t[f * 9 + 5], this.t[f * 9 + 8]);
      for (let b = Math.floor(z0 / 0.2); b <= Math.floor(z1 / 0.2); b++) {
        let a = this.bins.get(b);
        if (!a) this.bins.set(b, a = []);
        a.push(f);
      }
    }
  }

  /** Where her skin crosses the plane across her at `z`: segments [x0, y0, x1, y1, ...]. */
  slice(z) {
    const out = [];
    const t = this.t;
    for (const f of this.bins.get(Math.floor(z / 0.2)) || []) {
      const pts = [];
      for (let k = 0; k < 3; k++) {
        const a = f * 9 + k * 3, b = f * 9 + ((k + 1) % 3) * 3;
        const za = t[a + 2] - z, zb = t[b + 2] - z;
        if ((za < 0) === (zb < 0)) continue;
        const s = za / (za - zb);
        pts.push(t[a] + (t[b] - t[a]) * s, t[a + 1] + (t[b + 1] - t[a + 1]) * s);
      }
      if (pts.length === 4) out.push(pts[0], pts[1], pts[2], pts[3]);
    }
    return out;
  }
}

/** Every distance along (dx, dy) from (ox, oy) at which a segment is crossed, within `cap`. */
function hitsAlong(segs, ox, oy, dx, dy, cap) {
  const out = [];
  for (let i = 0; i < segs.length; i += 4) {
    const ax = segs[i] - ox, ay = segs[i + 1] - oy, ex = segs[i + 2] - segs[i], ey = segs[i + 3] - segs[i + 1];
    const den = dx * ey - dy * ex;
    if (Math.abs(den) < 1e-9) continue;
    const t = (ax * ey - ay * ex) / den;
    const u = (ax * dy - ay * dx) / den;
    if (t > 0.02 && u >= 0 && u <= 1 && t <= cap) out.push(t);
  }
  return out;
}

/**
 * How far along (dx, dy) from (ox, oy) her skin is: the outermost surface
 * within `cap` that two rays a hand's breadth apart either side both cross.
 * Not simply the nearest -- a model's wing, its spars and its engine bearers
 * run straight through its fuselage, and from inside her the first thing
 * above her floor is as likely to be the top of a wing as her own deckhead.
 * Not simply the outermost either: an aerial, or a fin standing on her back,
 * is out beyond her deckhead -- but it is thin, and one of the two rays goes
 * by it. A fuselage wall is not thin.
 */
function cast(segs, ox, oy, dx, dy, cap = 2.8) {
  const w = 0.12;
  const a = hitsAlong(segs, ox - dy * w, oy + dx * w, dx, dy, cap);
  const b = hitsAlong(segs, ox + dy * w, oy - dx * w, dx, dy, cap);
  let best = -Infinity;
  for (const t of a) if (t > best && b.some((u) => Math.abs(u - t) < 0.25)) best = t;
  return best > 0 ? best : Infinity;
}

/** The nearest of `segs` along (dx, dy): for her glazing, which is skin. */
function nearest(segs, ox, oy, dx, dy) {
  let best = Infinity;
  for (let i = 0; i < segs.length; i += 4) {
    const ax = segs[i] - ox, ay = segs[i + 1] - oy, ex = segs[i + 2] - segs[i], ey = segs[i + 3] - segs[i + 1];
    const den = dx * ey - dy * ex;
    if (Math.abs(den) < 1e-9) continue;
    const t = (ax * ey - ay * ex) / den;
    const u = (ax * dy - ay * dx) / den;
    if (t > 0.02 && u >= 0 && u <= 1 && t < best) best = t;
  }
  return best;
}

/**
 * Her fuselage, slice by slice: where its middle is, how far her skin is in
 * each direction round it, which of that is glass, and her keel and her
 * deckhead. From her middle forward and aft until she is too small inside
 * to be worth a slice.
 */
function sections(hull, cl, mid) {
  const out = [];
  const dirs = Array.from({ length: RAYS }, (_, k) => {
    const a = (k / RAYS) * Math.PI * 2;
    return [Math.sin(a), Math.cos(a)];
  });
  const one = (z, guess) => {
    // Her outline is her skin and her glazing together; which of it is
    // glass is asked of the glazing alone.
    const g = hull.glass.slice(z);
    const segs = hull.body.slice(z).concat(g);
    if (segs.length < 12) return null;
    // Straight up and down, and where a pair of rays finds nothing (a glazed
    // nose is one thin sheet, and one of them can miss its frame), the
    // outermost thing one ray finds.
    const lone = (dy) => { const h = hitsAlong(segs, 0, guess, 0, dy, 2.8); return h.length ? Math.max(...h) : Infinity; };
    let up = cast(segs, 0, guess, 0, 1), down = cast(segs, 0, guess, 0, -1);
    if (!Number.isFinite(up)) up = lone(1);
    if (!Number.isFinite(down)) down = lone(-1);
    if (!Number.isFinite(up) || !Number.isFinite(down)) return null;
    const top = guess + up, bottom = guess - down;
    if (top - bottom > 7 || top - bottom < 0.55) return null;
    const yc = (top + bottom) / 2;
    const r = [], glass = [];
    for (const [dx, dy] of dirs) {
      const t = cast(segs, 0, yc, dx, dy);
      const tg = g.length ? nearest(g, 0, yc, dx, dy) : Infinity;
      r.push(t);
      glass.push(tg < t + 0.03);
    }
    // Made sound: a ray that went out through a gap in her skin, or stopped
    // on a wing root that runs through her, is put back near its neighbours.
    const fin = r.filter(Number.isFinite).sort((a, b) => a - b);
    if (fin.length < RAYS * 0.6) return null;
    const med = fin[Math.floor(fin.length / 2)];
    const clamp = r.map((v) => Math.max(med * 0.5, Math.min(med * 1.5, Number.isFinite(v) ? v : med)));
    const sm = clamp.map((_, k) => {
      const w = [-2, -1, 0, 1, 2].map((d) => clamp[(k + d + RAYS) % RAYS]).sort((a, b) => a - b);
      return w[2];
    });
    return { z, yc, r: sm, glass, top, bottom, width: sm[RAYS / 4] + sm[(3 * RAYS) / 4] };
  };
  // Her middle, found: from her centreline as the catalogue has it, and up
  // and down from there until a slice of her is found round it -- and along
  // her a little, in case the first slice falls in an open bay.
  let first = null;
  for (const dz of [0, 1.5, -1.5, 3, -3]) {
    for (const dy of [0, 0.6, -0.6, 1.2, -1.2, 1.8, -1.8, 2.4]) {
      first = one(mid + dz, cl + dy);
      if (first && first.top - first.bottom > 1.1) break;
      first = null;
    }
    if (first) break;
  }
  if (!first) return out;
  out.push(first);
  for (const dir of [1, -1]) {
    let guess = first.yc, misses = 0;
    for (let z = first.z + dir * STEP; ; z += dir * STEP) {
      const s = one(z, guess);
      // A slice that falls in a gap in her skin, or whose middle jumps -- up
      // into a fin or down onto a tailplane -- is passed over; three of them
      // running, or one where she is too small to be inside, and she ends.
      const bad = !s || Math.abs(s.yc - guess) > 0.6;
      if (!bad && s.top - s.bottom < 0.75) break;
      if (bad) { if (++misses > 3) break; continue; }
      misses = 0;
      guess = s.yc;
      out.push(s);
    }
  }
  out.sort((a, b) => a.z - b.z);
  // Any slice passed over is filled in from the two either side of it, so
  // the slices lie a step apart all the way along her.
  const even = [];
  for (let i = 0; i < out.length; i++) {
    even.push(out[i]);
    const b = out[i + 1];
    if (!b) break;
    const a = out[i];
    const n = Math.round((b.z - a.z) / STEP);
    for (let k = 1; k < n; k++) {
      const t = k / n;
      const lerp = (x, y) => x + (y - x) * t;
      even.push({
        z: a.z + k * STEP, yc: lerp(a.yc, b.yc), top: lerp(a.top, b.top), bottom: lerp(a.bottom, b.bottom),
        r: a.r.map((v, j) => lerp(v, b.r[j])), glass: (t < 0.5 ? a : b).glass, width: lerp(a.width, b.width),
      });
    }
  }
  return even;
}

// ---- building it -------------------------------------------------------------

/** A box, its middle at (x, y, z). */
function box(g, m, w, h, d, x, y, z) {
  const b = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), m);
  b.position.set(x, y, z);
  g.add(b);
  return b;
}
function cyl(g, m, r, h, x, y, z, seg = 10) {
  const c = new THREE.Mesh(new THREE.CylinderGeometry(r, r, h, seg), m);
  c.position.set(x, y, z);
  g.add(c);
  return c;
}

/**
 * Build her inside. `p` is the model (her outside, in her own frame), `spec`
 * the hand-built heavy's catalogue of her (HEAVY[kind]), `bay` her bomb bay
 * ({ z0, z1, y, deep }) if she has one, and `keep` anything aboard her
 * already (her turret gunners) that the walker should not walk through.
 */
export function buildInterior({ kind, p, spec, bay = null, seed = 1, fits = null, record = null }) {
  const M = mats();
  const hull = hullOf(p);
  const mid = bay ? (bay.z0 + bay.z1) / 2 : 0;
  const S = sections(hull, spec.cl || 0, mid);
  const group = new THREE.Group();
  group.userData.interior = true;
  if (S.length < 6) return { group, lining: null, walk: null, crew: [] };
  const z0 = S[0].z, z1 = S[S.length - 1].z;
  const at = (z) => {
    const i = Math.max(0, Math.min(S.length - 1, Math.round((z - z0) / STEP)));
    return S[i];
  };
  const point = (s, k, inset) => {
    const a = (k / RAYS) * Math.PI * 2;
    const r = s.r[k] - inset;
    return [Math.sin(a) * r, s.yc + Math.cos(a) * r, s.z];
  };

  // What the model has inside her where her inside now is -- the wing's skins
  // carried through her fuselage, the roots of her engine bearers -- is taken
  // out of this copy of her, so it does not stand through her cabin.
  const cuts = clearInside(p, S);

  // ---- the lining, with her glazing left open --------------------------------
  // Shaded a little darker low down and toward her ends, and panel by panel,
  // so it reads as plating and not as one painted tube.
  const lp = [], lc = [];
  const shade = (s, k, i) => {
    const y = Math.cos((k / RAYS) * Math.PI * 2);
    const panel = ((Math.floor(i / 4) * 7 + Math.floor(k / 3) * 3) % 5) * 0.018;
    return 0.78 + 0.2 * (y * 0.5 + 0.5) - panel;
  };
  for (let i = 0; i + 1 < S.length; i++) {
    for (let k = 0; k < RAYS; k++) {
      const k2 = (k + 1) % RAYS;
      if (S[i].glass[k] || S[i].glass[k2] || S[i + 1].glass[k] || S[i + 1].glass[k2]) continue;
      const a = point(S[i], k, LINE), b = point(S[i], k2, LINE), c = point(S[i + 1], k2, LINE), d = point(S[i + 1], k, LINE);
      lp.push(...a, ...c, ...b, ...a, ...d, ...c);
      const ca = shade(S[i], k, i), cb = shade(S[i], k2, i), cc = shade(S[i + 1], k2, i), cd = shade(S[i + 1], k, i);
      for (const v of [ca, cc, cb, ca, cd, cc]) lc.push(v, v, v * 0.97);
    }
  }
  const lg = new THREE.BufferGeometry();
  lg.setAttribute('position', new THREE.Float32BufferAttribute(lp, 3));
  lg.setAttribute('color', new THREE.Float32BufferAttribute(lc, 3));
  lg.computeVertexNormals();
  const lining = new THREE.Mesh(lg, M.lining);
  group.add(lining);

  // ---- her frames and stringers -----------------------------------------------
  // A frame every half metre: a web standing in from her skin and a flange
  // along its inner edge, so it has a thickness from every side. Stringers
  // run along her between them, thinner still.
  const fp = [];
  const quad = (a, b, c, d) => fp.push(...a, ...b, ...c, ...a, ...c, ...d);
  const FW = 0.045, FD = 0.028;
  for (let i = 0; i < S.length; i += 2) {
    const z = S[i].z;
    for (let k = 0; k < RAYS; k++) {
      const k2 = (k + 1) % RAYS;
      if (S[i].glass[k] && S[i].glass[k2]) continue;
      const a = point(S[i], k, LINE), b = point(S[i], k2, LINE);
      const c = point(S[i], k2, LINE + FW), d = point(S[i], k, LINE + FW);
      quad(a, b, c, d);
      const at = (q, dz) => [q[0], q[1], z + dz];
      quad(at(d, -FD), at(c, -FD), at(c, FD), at(d, FD));
    }
  }
  for (const k of [2, 5, 8, 11, 21, 24, 27, 30]) {
    for (let i = 0; i + 1 < S.length; i++) {
      if (S[i].glass[k] || S[i + 1].glass[k]) continue;
      const a = point(S[i], k, LINE), b = point(S[i + 1], k, LINE);
      const c = point(S[i + 1], k, LINE + 0.025), d = point(S[i], k, LINE + 0.025);
      quad(a, b, c, d);
    }
  }
  const fg = new THREE.BufferGeometry();
  fg.setAttribute('position', new THREE.Float32BufferAttribute(fp, 3));
  fg.computeVertexNormals();
  group.add(new THREE.Mesh(fg, M.frame));

  // ---- the floor -------------------------------------------------------------
  // A little way up her from her keel, smoothed along her: closed over any
  // dip shorter than three metres (her keel drops away under a bay's after
  // end or a step, and the floor went down into it as a pit), then kept to a
  // walkable slope.
  const raw = S.map((s) => s.bottom + Math.max(0.12, (s.top - s.bottom) * 0.11));
  let floor = raw.map((_, i) => {
    let a = 0, n = 0;
    for (let j = Math.max(0, i - 3); j <= Math.min(raw.length - 1, i + 3); j++) { a += raw[j]; n++; }
    return Math.max(raw[i] - 0.05, a / n);
  });
  let over = false;
  if (bay) {
    const roof = bay.y + (bay.deep || 1);
    const s = at((bay.z0 + bay.z1) / 2);
    // Over it, if it is low in her belly and a man can still stand on top
    // of it; otherwise through it.
    // A Superfortress's crew went over hers, on their hands and knees, by
    // the pressurised tunnel along her back: her bay is full of the one
    // weapon and there is no catwalk through it.
    over = !!bay.tunnel || (roof - s.bottom < (s.top - s.bottom) * 0.55 && s.top - (roof + 0.04) > 1.2);
    if (over) {
      for (let i = 0; i < S.length; i++) {
        const z = S[i].z;
        // Up onto it and down off it by a ramp two metres long.
        const k = z < bay.z0 ? 1 - Math.min(1, (bay.z0 - z) / 2.0) : z > bay.z1 ? 1 - Math.min(1, (z - bay.z1) / 2.0) : 1;
        floor[i] = Math.max(floor[i], floor[i] + (roof + 0.04 - floor[i]) * Math.max(0, k));
      }
    }
  }

  {
    const W = Math.round(1.5 / STEP);
    const dil = floor.map((_, i) => {
      let m = -Infinity;
      for (let j = Math.max(0, i - W); j <= Math.min(floor.length - 1, i + W); j++) m = Math.max(m, floor[j]);
      return m;
    });
    floor = floor.map((f, i) => {
      let m = Infinity;
      for (let j = Math.max(0, i - W); j <= Math.min(floor.length - 1, i + W); j++) m = Math.min(m, dil[j]);
      // Not so far that it takes away the room a man had to stand in.
      return Math.max(f, Math.min(m, S[i].top - 1.85));
    });
  }

  // Where along her the catalogue's stations are: the loft's length stretched
  // onto hers.
  const I = spec.inside || {};
  const B = spec.body || { z0: -10, z1: 10 };
  const map = (zL) => z0 + ((zL - B.z0) / (B.z1 - B.z0)) * (z1 - z0);
  const inside = (z) => Math.max(z0 + 0.3, Math.min(z1 - 0.3, z));
  const idxAt = (z) => Math.max(0, Math.min(S.length - 1, Math.round((z - z0) / STEP)));

  // The flight deck, where it is raised: her floor brought up to it under
  // her pilots, with steps up onto it from aft -- a deck rather than a box
  // standing across her.
  const deckZ = inside(map(I.deckZ === undefined ? B.z1 - 3 : I.deckZ));
  const steps = [];
  let hips;
  {
    const i = idxAt(deckZ), s = S[i];
    hips = Math.max(floor[i] + 0.45, Math.min(s.top - 1.0, floor[i] + 1.4));
    const top = hips - 0.45;
    const rise = top - floor[i];
    if (rise > 0.12) {
      const n = Math.max(1, Math.ceil(rise / 0.26));
      const foot = deckZ - 0.6;
      for (let j = 0; j < S.length; j++) {
        const z = S[j].z;
        if (z >= foot && z <= deckZ + 0.9) floor[j] = Math.max(floor[j], top);
      }
      // The steps, each a tread deep, from her floor aft of it up to the deck.
      for (let k = 0; k < n; k++) {
        const z = foot - (k + 0.5) * 0.28;
        const y = floor[idxAt(foot - n * 0.28 - 0.2)] + (rise * (n - k)) / (n + 1);
        steps.push({ z, y });
      }
      for (let j = 0; j < S.length; j++) {
        const z = S[j].z;
        if (z < foot && z >= foot - n * 0.28) {
          const st = steps[Math.min(n - 1, Math.floor((foot - z) / 0.28))];
          floor[j] = Math.max(floor[j], st.y);
        }
      }
    }
  }
  const inBay = (z) => bay && !over && z > bay.z0 && z < bay.z1;
  // Walked through on her catwalk: the ends of her bay's well, which close
  // it fore and aft, are where her bulkheads' doors are.
  if (bay && !over) openWellEnds(p);
  // How wide she is at the floor: in from her skin a hand's breadth.
  // Off her own section, not a ray across her: a wing that runs through
  // her fuselage would otherwise make her floor as wide as the wing.
  // The narrower of a ray straight across her and the widest her section
  // is at that height.
  const sectionHalf = (s, y) => {
    let h = 0;
    for (let k = 0; k < RAYS; k++) {
      const [x0, y0] = point(s, k, LINE), [x1, y1] = point(s, (k + 1) % RAYS, LINE);
      if ((y0 - y) * (y1 - y) > 0 || y0 === y1) continue;
      const x = x0 + ((y - y0) / (y1 - y0)) * (x1 - x0);
      h = Math.max(h, Math.abs(x));
    }
    return h || 0.2;
  };
  const half = S.map((s, i) => {
    const segs = hull.body.slice(s.z);
    const l = cast(segs, 0, floor[i] + 0.04, -1, 0), r = cast(segs, 0, floor[i] + 0.04, 1, 0);
    const across = Math.min(Number.isFinite(l) ? l : 9, Number.isFinite(r) ? r : 9) - LINE;
    let h = Math.min(across, sectionHalf(s, floor[i] + 0.04)) - 0.02;
    if (inBay(s.z)) h = Math.min(h, 0.16);
    return Math.max(0.12, h);
  });
  const ceil = S.map((s) => s.top - LINE - 0.03);
  {
    const pts = [], tread = [];
    for (let i = 0; i + 1 < S.length; i++) {
      const a = [-half[i], floor[i], S[i].z], b = [half[i], floor[i], S[i].z];
      const c = [half[i + 1], floor[i + 1], S[i + 1].z], d = [-half[i + 1], floor[i + 1], S[i + 1].z];
      pts.push(...a, ...c, ...b, ...a, ...d, ...c);
      const w0 = Math.min(0.16, half[i]), w1 = Math.min(0.16, half[i + 1]);
      tread.push(-w0, floor[i] + 0.006, S[i].z, w1, floor[i + 1] + 0.006, S[i + 1].z, w0, floor[i] + 0.006, S[i].z,
        -w0, floor[i] + 0.006, S[i].z, -w1, floor[i + 1] + 0.006, S[i + 1].z, w1, floor[i + 1] + 0.006, S[i + 1].z);
    }
    for (const [arr, m] of [[pts, M.floor], [tread, M.tread]]) {
      const g = new THREE.BufferGeometry();
      g.setAttribute('position', new THREE.Float32BufferAttribute(arr, 3));
      g.computeVertexNormals();
      group.add(new THREE.Mesh(g, m));
    }
  }
  // The steps up to her flight deck: a riser under each tread's nose.
  for (const st of steps) {
    const i = idxAt(st.z);
    box(group, M.tread, half[i] * 2, 0.03, 0.29, 0, st.y + 0.015, st.z);
    box(group, M.frame, half[i] * 2, 0.26, 0.025, 0, st.y - 0.11, st.z - 0.14);
  }
  // A kick plate along each edge of her floor, where it meets her side.
  {
    const kp = [];
    for (let i = 0; i + 1 < S.length; i++) {
      for (const sd of [-1, 1]) {
        const x0 = sd * half[i], x1 = sd * half[i + 1];
        kp.push(x0, floor[i], S[i].z, x1, floor[i + 1], S[i + 1].z, x1, floor[i + 1] + 0.12, S[i + 1].z,
          x0, floor[i], S[i].z, x1, floor[i + 1] + 0.12, S[i + 1].z, x0, floor[i] + 0.12, S[i].z);
      }
    }
    const g = new THREE.BufferGeometry();
    g.setAttribute('position', new THREE.Float32BufferAttribute(kp, 3));
    g.computeVertexNormals();
    group.add(new THREE.Mesh(g, M.olive));
  }
  const floorAt = (z) => {
    const f = (z - z0) / STEP;
    const i = Math.max(0, Math.min(S.length - 2, Math.floor(f)));
    const t = Math.max(0, Math.min(1, f - i));
    return floor[i] + (floor[i + 1] - floor[i]) * t;
  };

  const walls = [];      // bulkheads: { z, door } -- the door's half width
  // A bay too narrow for a catwalk between its bombs is not walked through:
  // the crews of the twin-engined bombers lived forward of theirs.
  const shut = bay && !over && bay.x < 0.5;
  const humps = [];      // spars across the floor: { z, h, len }
  const things = [];     // what stands on the floor: { x, z, r }
  const crew = [];

  // Every man put aboard is tried against her skin: moved in from her side,
  // down from her deckhead, made smaller, until nothing of him is outside
  // her -- and left out altogether if that cannot be done.
  // Worked out once, by build/fit-crew.mjs, and kept in crewFits.js: what
  // each man in turn needed, or null where he could not be fitted. With
  // `record`, worked out here instead and written into it.
  let nth = 0;
  const within = record ? insideOf(hull) : null;
  const place = (man, fit) => {
    const home = man.position, s0 = man.children[0].scale.x;
    const sideIn = Math.sign(home.x) || 0;
    man.position.set(home.x - sideIn * fit[0], home.y + fit[1], home.z + fit[2]);
    man.children[0].scale.setScalar(s0 * fit[3]);
  };
  const fitMan = (man) => {
    const k = nth++;
    if (!record) {
      const fit = fits ? fits[k] : [0, 0, 0, 1];
      if (fit === null) return;
      place(man, fit || [0, 0, 0, 1]);
      group.add(man);
      crew.push(man);
      return;
    }
    group.add(man);
    const home = man.position.clone(), s0 = man.children[0].scale.x;
    for (const fit of FIT_TRIES) {
      man.position.copy(home);
      man.children[0].scale.setScalar(s0);
      place(man, fit);
      if (outside(man, within, p, 3) === 0) { crew.push(man); record.push(fit); return; }
    }
    group.remove(man);
    record.push(null);
  };

  // ---- the spars, to step over ---------------------------------------------
  for (const zL of I.spars || []) {
    const z = inside(map(zL));
    if (inBay(z)) continue;
    const i = idxAt(z);
    const h = 0.24, len = 0.24;
    box(group, M.frame, half[i] * 2, h, len, 0, floor[i] + h / 2, z);
    humps.push({ z, h, len });
  }

  // ---- the bulkheads, each with its door -------------------------------------
  const bulkhead = (z) => {
    const s = at(z);
    const i = idxAt(z);
    const shape = new THREE.Shape();
    for (let k = 0; k <= RAYS; k++) {
      const [x, y] = point(s, k % RAYS, LINE - 0.01);
      if (k === 0) shape.moveTo(x, y); else shape.lineTo(x, y);
    }
    const dw = Math.min(0.3, half[i] - 0.04);
    const dh = Math.min(1.75, ceil[i] - floor[i] - 0.06);
    if (dw < 0.18 || dh < 0.9) return;
    const hole = new THREE.Path();
    hole.moveTo(-dw, floor[i]); hole.lineTo(dw, floor[i]); hole.lineTo(dw, floor[i] + dh); hole.lineTo(-dw, floor[i] + dh); hole.lineTo(-dw, floor[i]);
    shape.holes.push(hole);
    const g = new THREE.ShapeGeometry(shape, 2);
    const m = new THREE.Mesh(g, M.olive);
    m.position.z = z;
    group.add(m);
    // The door's frame, and a sill to step over.
    for (const sd of [-1, 1]) box(group, M.metal, 0.05, dh, 0.07, sd * (dw + 0.025), floor[i] + dh / 2, z);
    box(group, M.metal, dw * 2 + 0.1, 0.05, 0.07, 0, floor[i] + dh + 0.025, z);
    box(group, M.metal, dw * 2, 0.04, 0.07, 0, floor[i] + 0.02, z);
    walls.push({ z, door: dw - 0.06 });
  };
  for (const zL of I.bulkheads || []) bulkhead(inside(map(zL)));
  if (shut) {
    walls.push({ z: bay.z0, door: 0 }, { z: bay.z1, door: 0 });
    for (const z of [bay.z0, bay.z1]) {
      const i = idxAt(z);
      box(group, M.olive, half[i] * 2 + 0.1, Math.max(0.3, ceil[i] - floor[i]), 0.04, 0, (ceil[i] + floor[i]) / 2, z);
    }
  }

  // ---- the flight deck --------------------------------------------------------
  {
    const i = idxAt(deckZ);
    const two = ['fortress', 'silverplate', 'stratofortress', 'betty'].includes(kind) && half[i] > 0.5;
    const px = Math.min(Math.abs(I.pilotX || 0.3), half[i] - 0.25) || 0;
    const seats = two ? [-px, px] : [I.pilotX ? Math.sign(I.pilotX) * px : 0];
    for (const x of seats) {
      box(group, M.seat, 0.46, 0.08, 0.46, x, hips - 0.08, deckZ);
      box(group, M.seat, 0.46, 0.62, 0.07, x, hips + 0.25, deckZ - 0.26);
      // The armour plate behind him.
      box(group, M.armour, 0.5, 0.7, 0.03, x, hips + 0.25, deckZ - 0.31);
      // The seat's pedestal, down to her deck.
      box(group, M.dark, 0.3, 0.37, 0.3, x, hips - 0.27, deckZ);
      // The column and the wheel.
      cyl(group, M.dark, 0.03, 0.77, x, hips - 0.065, deckZ + 0.5);
      const wheel = new THREE.Mesh(new THREE.TorusGeometry(0.15, 0.018, 6, 16), M.dark);
      wheel.position.set(x, hips + 0.32, deckZ + 0.48);
      group.add(wheel);
      const man = airman({ pose: 'pilot', seed: seed++ });
      man.position.set(x, hips, deckZ + 0.04);
      fitMan(man);
      things.push({ x, z: deckZ + 0.1, r: 0.38 });
    }
    // The panel across in front of them, and its dials.
    const pw = Math.min(half[i] * 1.8, 1.6);
    const panel = box(group, M.panel, pw, 0.42, 0.06, 0, hips + 0.5, deckZ + 0.78);
    panel.rotation.x = -0.25;
    for (let d = 0; d < 12; d++) {
      const dial = cyl(group, M.dial, 0.035, 0.02, -pw / 2 + 0.12 + (d % 6) * (pw - 0.24) / 5, hips + 0.42 + Math.floor(d / 6) * 0.17, deckZ + 0.745 - Math.floor(d / 6) * 0.04, 10);
      dial.rotation.x = Math.PI / 2 - 0.25;
    }
    // The engineer, on his folding seat facing his own panel.
    if (I.engineer && half[i] > 0.45) {
      const ex = Math.max(-half[i] + 0.3, Math.min(half[i] - 0.3, -(seats[0] || 0) + Math.sign(I.engineer) * 0.25));
      const ez = deckZ - 0.5;
      const ei = idxAt(ez);
      box(group, M.seat, 0.36, 0.06, 0.36, ex, floor[ei] + 0.5, ez);
      const man = airman({ pose: 'seated', seed: seed++ });
      man.position.set(ex, floor[ei] + 0.58, ez);
      man.rotation.y = ex > 0 ? Math.PI / 2 : -Math.PI / 2;
      fitMan(man);
      box(group, M.panel, 0.06, 0.6, 0.55, Math.sign(ex) * (half[ei] - 0.02), floor[ei] + 1.05, ez);
      things.push({ x: ex, z: ez, r: 0.35 });
    }
  }

  // ---- the bomb aimer, flat on his front in her nose ----------------------------
  if (I.aimerZ !== undefined) {
    const az = inside(Math.min(map(I.aimerZ), z1 - 0.9));
    const i = idxAt(az);
    if (half[i] > 0.25) {
      box(group, M.canvas, Math.min(0.56, half[i] * 1.8), 0.06, 1.2, 0, floor[i] + 0.03, az - 0.2);
      const man = airman({ pose: 'prone', seed: seed++ });
      man.position.set(0, floor[i] + 0.16, az - 0.55);
      fitMan(man);
      // The sight, ahead of his face.
      box(group, M.dark, 0.16, 0.24, 0.16, 0, floor[i] + 0.2, az + 0.5);
      box(group, M.panel, 0.3, 0.2, 0.05, half[i] - 0.15, floor[i] + 0.45, az);
      things.push({ x: 0, z: az - 0.4, r: 0.45 }, { x: 0, z: az + 0.3, r: 0.3 });
    }
  }

  // ---- the navigator and the wireless operator, at their tables ---------------
  const station = (zL, xL, what) => {
    if (zL === undefined) return;
    const z = inside(map(zL));
    if (inBay(z)) return;
    const i = idxAt(z);
    // Not where there is no room for a table and a man at it.
    if (half[i] < 0.55 || ceil[i] - floor[i] < 1.25) return;
    const sd = (xL || -0.4) < 0 ? -1 : 1;
    const wall = sd * (half[i] - 0.02);
    const fy = floor[i];
    // The table against her side and the man at it, facing it.
    box(group, M.floor, 0.5, 0.04, 0.8, wall - sd * 0.25, fy + 0.75, z);
    if (what === 'nav') box(group, M.chart, 0.42, 0.005, 0.6, wall - sd * 0.25, fy + 0.775, z);
    else {
      for (let k = 0; k < 2; k++) {
        box(group, M.panel, 0.3, 0.28, 0.5, wall - sd * 0.15, fy + 0.95 + k * 0.31, z);
        for (let d = 0; d < 3; d++) cyl(group, M.dial, 0.04, 0.02, wall - sd * 0.31, fy + 0.95 + k * 0.31, z - 0.15 + d * 0.15, 8).rotation.z = Math.PI / 2;
      }
    }
    const mx = wall - sd * 0.72;
    box(group, M.seat, 0.36, 0.06, 0.36, mx, fy + 0.46, z);
    const man = airman({ pose: 'seated', seed: seed++ });
    man.position.set(mx, fy + 0.54, z);
    man.rotation.y = sd > 0 ? Math.PI / 2 : -Math.PI / 2;
    fitMan(man);
    things.push({ x: wall - sd * 0.25, z, r: 0.3 }, { x: mx, z, r: 0.32 });
  };
  station(I.navZ, I.navX, 'nav');
  station(I.radioZ, I.radioX, 'radio');

  // ---- what lines her sides aft ---------------------------------------------------
  // Oxygen bottles in pairs, an extinguisher by the door, ammunition boxes
  // under where her turrets are.
  for (let z = (bay ? bay.z1 + 0.8 : mid); z < deckZ - 1.2; z += 2.6) {
    const i = idxAt(z);
    if (inBay(z) || half[i] < 0.35) continue;
    for (const sd of [-1, 1]) cyl(group, M.oxygen, 0.07, 0.6, sd * (half[i] - 0.06), floor[i] + 0.55, z, 8);
  }
  for (let z = (bay ? bay.z0 - 1.0 : mid - 1); z > z0 + 1; z -= 2.8) {
    const i = idxAt(z);
    if (half[i] < 0.35) continue;
    for (const sd of [-1, 1]) cyl(group, M.oxygen, 0.07, 0.6, sd * (half[i] - 0.06), floor[i] + 0.55, z, 8);
  }
  {
    const z = inside(z0 + (z1 - z0) * 0.3);
    const i = idxAt(z);
    cyl(group, M.red, 0.07, 0.42, half[i] - 0.08, floor[i] + 0.5, z, 10);
  }
  for (const t of p.userData.turrets || []) {
    // The gunner in a turret over her floor has his legs down into her: he
    // is walked round, like anyone else aboard.
    if (t.at[2] > z0 && t.at[2] < z1 && t.name !== 'ball') {
      const i = idxAt(t.at[2]);
      // (Where she is too narrow to go round him, he is squeezed past.)
      if (t.at[1] > floor[i] && t.at[1] < ceil[i] + 1.2 && half[i] > 0.6) things.push({ x: t.at[0], z: t.at[2] - 0.35 * Math.cos(t.home), r: 0.32 });
    }
    // Its ammunition, against her side where she is wide enough for it.
    const z = inside(t.at[2] + (t.home > 1.5 ? 0.6 : -0.6));
    const i = idxAt(z);
    if (inBay(z) || half[i] < 0.5) continue;
    const x = Math.sign(t.at[0] || 1) * (half[i] - 0.17);
    box(group, M.olive, 0.3, 0.3, 0.45, x, floor[i] + 0.15, z);
    things.push({ x, z, r: 0.22 });
  }

  // ---- overhead: her lamps, and the cable runs along her deckhead -------------
  for (let z = z0 + 1.2; z < z1 - 1.2; z += 2.75) {
    const i = idxAt(z), s = S[i];
    if (s.glass[0] || s.glass[1] || s.glass[RAYS - 1]) continue;
    const y = s.yc + s.r[0] - LINE - 0.05;
    // Not where it would be at a man's head.
    if (y - floor[i] < 1.95) continue;
    box(group, M.dark, 0.16, 0.04, 0.12, 0, y, z);
    box(group, M.lamp, 0.1, 0.02, 0.07, 0, y - 0.03, z);
  }
  {
    const cp = [];
    for (const k of [4, RAYS - 4]) {
      for (let i = 0; i + 1 < S.length; i++) {
        if (S[i].glass[k] || S[i + 1].glass[k]) continue;
        const a = point(S[i], k, LINE + 0.06), b = point(S[i + 1], k, LINE + 0.06);
        for (const [dx, dy] of [[0.025, 0], [0, 0.025]]) {
          cp.push(a[0] - dx, a[1] - dy, a[2], b[0] - dx, b[1] - dy, b[2], b[0] + dx, b[1] + dy, b[2],
            a[0] - dx, a[1] - dy, a[2], b[0] + dx, b[1] + dy, b[2], a[0] + dx, a[1] + dy, a[2]);
        }
      }
    }
    const g = new THREE.BufferGeometry();
    g.setAttribute('position', new THREE.Float32BufferAttribute(cp, 3));
    g.computeVertexNormals();
    group.add(new THREE.Mesh(g, M.cable));
  }

  // ---- where a man can go aboard her ------------------------------------------------
  // Aft of her bay, down her middle, where she is widest and tallest.
  // Behind her pilots, where that has room to stand in; aft of her bay
  // otherwise.
  const roomy = (i) => half[i] >= 0.25 && ceil[i] - floor[i] >= 1.2 && !inBay(S[i].z);
  const pilots = idxAt(deckZ - 1.4);
  let start = roomy(pilots) && !(shut && S[pilots].z > bay.z0 && S[pilots].z < bay.z1) ? pilots
    : idxAt(bay ? Math.max(z0 + 1, bay.z0 - 1.5) : z0 + (z1 - z0) * 0.4);
  for (let tries = 0; tries < S.length && !roomy(start); tries++) start = (start + 1) % S.length;
  // Not on top of anyone.
  // Nor in a gunner standing in his turret over her floor.
  const men = [];
  {
    p.updateMatrixWorld(true);
    const inv = new THREE.Matrix4().copy(p.matrixWorld).invert();
    const v = new THREE.Vector3();
    p.traverse((o) => { if (o.userData.airman) men.push(v.setFromMatrixPosition(o.matrixWorld).applyMatrix4(inv).clone()); });
  }
  const crowded = (i) => things.some((t) => Math.hypot(t.x, S[i].z - t.z) < t.r + 0.25)
    || men.some((m) => Math.abs(m.z - S[i].z) < 1.2 && Math.abs(m.x) < 0.5 && m.y > floor[i] - 0.5 && m.y < floor[i] + 2.4);
  for (let tries = 0; tries < 16 && crowded(start); tries++) {
    start = Math.max(0, start - 1);
  }
  const walk = {
    z0: z0 + 0.15, z1: z1 - 0.15,
    floorAt,
    half: (z) => half[idxAt(z)],
    ceil: (z) => ceil[idxAt(z)],
    humps, walls, things,
    start: [0, floor[start], S[start].z],
  };
  // Her airframe cut clear of her cabin is worn only while a man is aboard
  // her: seen from outside, the cut left holes in her skin and the ends of
  // what had run through her showing black. Her whole one goes back on now.
  const cutOpen = (on) => { for (const c of cuts) c.o.geometry = on ? c.cut : c.full; };
  cutOpen(false);
  return { group, lining, walk, crew, cutOpen };
}

/**
 * Take out of `p`'s own airframe every face that lies inside her cabin: her
 * wing's skins carried through her fuselage, a spar's caps, an engine
 * bearer's root -- a model's outside is built of closed pieces, and where
 * they run into one another the joins are inside her, standing through
 * the space her crew live in. Each mesh so touched gets a geometry of its
 * own; the one every other copy of her shares is left as it was.
 */
function clearInside(p, S) {
  const done = [];
  if (S.length < 3) return done;
  const z0 = S[0].z;
  const TAU = Math.PI * 2;
  const inside = (x, y, z) => {
    const i = Math.round((z - z0) / STEP);
    if (i < 1 || i >= S.length - 1) return false;
    const s = S[i];
    const dy = y - s.yc;
    let a = Math.atan2(x, dy);
    if (a < 0) a += TAU;
    const f = (a / TAU) * RAYS;
    const k = Math.floor(f) % RAYS, t = f - Math.floor(f);
    // Not behind her glazing, where there is no lining in front of her
    // own framing: that stays as the model has it.
    if (s.glass[k] || s.glass[(k + 1) % RAYS]) return false;
    const r = s.r[k] * (1 - t) + s.r[(k + 1) % RAYS] * t;
    return Math.hypot(x, dy) < r - LINE - 0.02;
  };
  p.updateMatrixWorld(true);
  const inv = new THREE.Matrix4().copy(p.matrixWorld).invert();
  const skip = new Set();
  for (const t of p.userData.turrets || []) skip.add(t.ring);
  for (const h of p.userData.props || []) skip.add(h);
  for (const c of [...(p.userData.rack || []), ...(p.userData.stores || [])]) skip.add(c);
  for (const d of p.userData.parts || []) if (d.node) skip.add(d.node);
  const meshes = [];
  const walk = (o) => {
    if (skip.has(o) || o.userData.airman || o.userData.interior) return;
    if (o.isMesh) meshes.push(o);
    for (const c of o.children) walk(c);
  };
  walk(p);
  // Her cabin's extent, for a quick look at whether a face is near it at all.
  let rMax = 0;
  for (const s of S) for (const r of s.r) rMax = Math.max(rMax, r);
  const zA = S[1].z, zB = S[S.length - 2].z;
  let yA = Infinity, yB = -Infinity;
  for (const s of S) { yA = Math.min(yA, s.bottom); yB = Math.max(yB, s.top); }
  const P = [new THREE.Vector3(), new THREE.Vector3(), new THREE.Vector3()];
  for (const o of meshes) {
    const m = o.material;
    if (Array.isArray(m) || m.transparent || m.side === THREE.DoubleSide) continue;
    const geo = o.geometry;
    const pos = geo?.attributes.position;
    if (!pos) continue;
    const idx = geo.index;
    const n = idx ? idx.count : pos.count;
    const mw = new THREE.Matrix4().multiplyMatrices(inv, o.matrixWorld);
    // The same mesh of the same machine is cut the same way every time he
    // goes aboard her: kept, the second time costs nothing.
    const key = `${S.length}:${z0.toFixed(3)}:${mw.elements.map((v) => v.toFixed(4)).join(',')}`;
    let cuts = CUT_CACHE.get(geo);
    if (!cuts) CUT_CACHE.set(geo, (cuts = new Map()));
    if (cuts.has(key)) {
      const g = cuts.get(key);
      if (g) { o.userData.fullGeometry = geo; o.geometry = g; done.push({ o, full: geo, cut: g }); }
      continue;
    }
    // Every attribute, written out face by face: a face that crosses her
    // cabin is cut into quarters, and those again, down to a hand's breadth,
    // and the pieces of it inside her left out. A wing's skin that runs
    // through her from one nacelle to the other is one face ten metres long,
    // and dropping it whole would take her wing's root with it.
    const names = Object.keys(geo.attributes);
    const sizes = names.map((k) => geo.attributes[k].itemSize);
    // Faces left whole keep their own vertices; a face cut up adds its
    // pieces' vertices after them.
    const keep = [];
    const extra = names.map(() => []);
    let added = 0;
    const base = pos.count;
    let touched = 0;
    // A vertex as every attribute's values, in the mesh's own frame.
    const vert = (i) => names.map((k) => {
      const at = geo.attributes[k];
      const v = [];
      for (let c = 0; c < at.itemSize; c++) v.push(at.array[i * at.itemSize + c]);
      return v;
    });
    const mid = (a, b) => a.map((va, j) => va.map((x, c) => (x + b[j][c]) / 2));
    const put = (a, b, c) => {
      for (const v of [a, b, c]) v.forEach((va, j) => { for (const x of va) extra[j].push(x); });
      keep.push(base + added, base + added + 1, base + added + 2);
      added += 3;
    };
    const ip = names.indexOf('position');
    const pa = new THREE.Vector3(), pb = new THREE.Vector3(), pc = new THREE.Vector3();
    // What is to be done with a face: 0 leave it, 1 cut it up, 2 drop it.
    const judge = (depth) => {
      const lo = (k) => Math.min(pa[k], pb[k], pc[k]), hi = (k) => Math.max(pa[k], pb[k], pc[k]);
      // Not near her cabin at all.
      if (hi('z') < zA || lo('z') > zB || lo('x') > rMax || hi('x') < -rMax || hi('y') < yA || lo('y') > yB) return 0;
      const e = Math.max(pa.distanceTo(pb), pb.distanceTo(pc), pc.distanceTo(pa));
      const cin = inside((pa.x + pb.x + pc.x) / 3, (pa.y + pb.y + pc.y) / 3, (pa.z + pb.z + pc.z) / 3);
      const ia = inside(pa.x, pa.y, pa.z), ib = inside(pb.x, pb.y, pb.z), ic = inside(pc.x, pc.y, pc.z);
      const ms = [inside((pa.x + pb.x) / 2, (pa.y + pb.y) / 2, (pa.z + pb.z) / 2),
        inside((pb.x + pc.x) / 2, (pb.y + pc.y) / 2, (pb.z + pc.z) / 2),
        inside((pc.x + pa.x) / 2, (pc.y + pa.y) / 2, (pc.z + pa.z) / 2)];
      const n = cin + ia + ib + ic + ms[0] + ms[1] + ms[2];
      // Wholly inside (as far as seven points of it can tell), small enough
      // that that is the truth of it: gone without being cut up.
      if (n === 7 && e < 2.5) return 2;
      if (e > 0.18 && depth < 9 && (n > 0 || e > 1.2)) return 1;
      return cin ? 2 : 0;
    };
    const cut = (a, b, c, depth) => {
      pa.fromArray(a[ip]).applyMatrix4(mw); pb.fromArray(b[ip]).applyMatrix4(mw); pc.fromArray(c[ip]).applyMatrix4(mw);
      const j = judge(depth);
      if (j === 0) { put(a, b, c); return; }
      if (j === 2) return;
      const ab = mid(a, b), bc = mid(b, c), ca = mid(c, a);
      cut(a, ab, ca, depth + 1); cut(ab, b, bc, depth + 1); cut(ca, bc, c, depth + 1); cut(ab, bc, ca, depth + 1);
    };
    for (let f = 0; f + 2 < n; f += 3) {
      const ia = idx ? idx.getX(f) : f, ib = idx ? idx.getX(f + 1) : f + 1, ic = idx ? idx.getX(f + 2) : f + 2;
      pa.fromBufferAttribute(pos, ia).applyMatrix4(mw);
      pb.fromBufferAttribute(pos, ib).applyMatrix4(mw);
      pc.fromBufferAttribute(pos, ic).applyMatrix4(mw);
      const j = judge(0);
      if (j === 0) { keep.push(ia, ib, ic); continue; }
      touched++;
      if (j === 2) continue;
      const A = vert(ia), Bv = vert(ib), C = vert(ic);
      const ab = mid(A, Bv), bc = mid(Bv, C), ca = mid(C, A);
      cut(A, ab, ca, 1); cut(ab, Bv, bc, 1); cut(ca, bc, C, 1); cut(ab, bc, ca, 1);
    }
    if (!touched) { cuts.set(key, null); continue; }
    o.userData.fullGeometry = geo;
    const g = new THREE.BufferGeometry();
    names.forEach((k, j) => {
      const src = geo.attributes[k];
      const arr = new src.array.constructor(src.array.length + extra[j].length);
      arr.set(src.array);
      arr.set(extra[j], src.array.length);
      g.setAttribute(k, new THREE.BufferAttribute(arr, sizes[j], src.normalized));
    });
    g.setIndex(keep);
    cuts.set(key, g);
    o.geometry = g;
    done.push({ o, full: geo, cut: g });
  }
  return done;
}
/** Cut geometries by the source geometry they were cut from (see clearInside). */
const CUT_CACHE = new WeakMap();

/** Her bay's well (`userData.bayWell`) without its end walls: a copy of it, faces across her taken out. */
function openWellEnds(p) {
  p.traverse((o) => {
    if (!o.isMesh || !o.userData.bayWell || o.userData.opened) return;
    const geo = o.geometry.index ? o.geometry.toNonIndexed() : o.geometry.clone();
    const pos = geo.attributes.position;
    const a = new THREE.Vector3(), b = new THREE.Vector3(), c = new THREE.Vector3();
    const keep = [];
    for (let f = 0; f < pos.count; f += 3) {
      a.fromBufferAttribute(pos, f); b.fromBufferAttribute(pos, f + 1); c.fromBufferAttribute(pos, f + 2);
      const n = b.sub(a).cross(c.sub(a)).normalize();
      if (Math.abs(n.z) < 0.7) keep.push(f, f + 1, f + 2);
    }
    geo.setIndex(keep);
    o.geometry = geo;
    o.userData.opened = true;
  });
}

const clampTo = (v, lo, hi) => Math.max(lo, Math.min(hi, v));

/**
 * One step of a man walking her, in her own frame: `w` is him ({ x, z, y,
 * yaw, pitch, bob }), `W` her `walk`, `move` what he wants ({ fwd, side,
 * turn, run }, each -1 to 1). He is kept to her floor -- in from her sides,
 * through her bulkheads only by their doors, round what stands in his way,
 * up over her spars, and stooping where her deckhead comes down -- and `w.y`
 * is left at his eye.
 */
export function walkStep(w, W, move, dt) {
  w.yaw += (move.turn || 0) * dt * 1.8;
  let fwd = move.fwd || 0, side = move.side || 0;
  const len = Math.hypot(fwd, side);
  if (len > 1) { fwd /= len; side /= len; }
  const speed = move.run ? 2.6 : 1.4;
  const sn = Math.sin(w.yaw), cs = Math.cos(w.yaw);
  // Facing +z at yaw nought; his right is -x.
  let nx = w.x + (fwd * sn - side * cs) * speed * dt;
  let nz = clampTo(w.z + (fwd * cs + side * sn) * speed * dt, W.z0, W.z1);
  // A bulkhead is passed through its door and nowhere else.
  for (const b of W.walls) {
    if ((w.z - b.z) * (nz - b.z) < 0 && Math.abs(nx) > b.door) nz = w.z;
  }
  // What stands on her floor: walked round, not through.
  const R = 0.2;
  for (const t of W.things) {
    let dx = nx - t.x;
    const dz = nz - t.z, m = t.r + R;
    if (Math.hypot(dx, dz) >= m) continue;
    // Met head on, he steps to one side of him rather than stopping dead.
    if (Math.abs(dx) < m * 0.25) dx = (dx >= 0 ? 1 : -1) * m * 0.25;
    const d = Math.hypot(dx, dz);
    nx = t.x + (dx / d) * m; nz = t.z + (dz / d) * m;
  }
  const half = Math.max(0, W.half(nz) - R);
  nx = clampTo(nx, -half, half);
  nz = clampTo(nz, W.z0, W.z1);
  const moved = Math.hypot(nx - w.x, nz - w.z);
  w.x = nx; w.z = nz;
  // His feet on her floor, or on a spar he is stepping over; his eye a man's
  // height above them, or as high as her deckhead lets him stand.
  let feet = W.floorAt(w.z);
  for (const h of W.humps) if (Math.abs(w.z - h.z) < h.len / 2 + 0.15) feet += h.h;
  const eye = clampTo(W.ceil(w.z) - feet - 0.1, 0.45, 1.62);
  w.bob = (w.bob || 0) + moved * 7;
  const want = feet + eye + Math.sin(w.bob) * 0.025;
  w.y += (want - w.y) * Math.min(1, dt * 10);
}

/**
 * Whether a point (in the model's own frame) is inside her: her skin and
 * her glazing, sliced across her where the point is, are met by a ray out
 * from it in every one of eight directions. A point that some ray gets out
 * from without meeting either is outside her -- a man clipping through her
 * side, or a gunner whose elbow is out through his turret.
 */
export function insideTest(p) {
  return insideOf(hullOf(p));
}

/** How many sampled points of a man are outside `p`. */
export { outside as pointsOutside };

// What a man is tried at, in turn, until he fits: in from her side, down,
// and smaller.
const FIT_TRIES = [];
for (const k of [1, 0.9, 0.8, 0.7, 0.62]) {
  for (const dz of [0, -0.25, 0.25, -0.5]) {
    for (const dy of [0, -0.06, -0.14, -0.24, -0.36, 0.08]) for (const dx of [0, 0.08, 0.2]) FIT_TRIES.push([dx, dy, dz, k]);
  }
}

function insideOf(h) {
  const cache = new Map();
  const dirs = Array.from({ length: 8 }, (_, k) => [Math.sin((k / 8) * Math.PI * 2), Math.cos((k / 8) * Math.PI * 2)]);
  return (x, y, z) => {
    const key = Math.round(z * 20);
    let segs = cache.get(key);
    if (!segs) {
      segs = h.body.slice(key / 20).concat(h.glass.slice(key / 20));
      cache.set(key, segs);
    }
    if (segs.length < 8) return false;
    // A point inside her has her all round it; a gap in her skin -- a hatch,
    // the seam of a door -- lets one ray out, or two. A point outside her has
    // the whole of the open sky on one side of it, and three rays and more
    // get away.
    let away = 0;
    for (const [dx, dy] of dirs) if (!hitsAlong(segs, x, y, dx, dy, 12).length && ++away >= 3) return false;
    return true;
  };
}

/** How many of the points of a man, sampled, are outside her (in `p`'s frame). */
function outside(man, inside, p, every = 9) {
  const v = new THREE.Vector3();
  man.updateMatrixWorld(true);
  p.updateMatrixWorld(true);
  const inv = new THREE.Matrix4().copy(p.matrixWorld).invert();
  let out = 0;
  man.traverse((o) => {
    if (!o.isMesh || !o.geometry.attributes.color) return;
    const pos = o.geometry.attributes.position;
    for (let i = 0; i < pos.count; i += every) {
      v.fromBufferAttribute(pos, i).applyMatrix4(o.matrixWorld).applyMatrix4(inv);
      if (!inside(v.x, v.y, v.z)) out++;
    }
  });
  return out;
}
