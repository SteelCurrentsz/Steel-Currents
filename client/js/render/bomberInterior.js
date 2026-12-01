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
  const lam = (color, extra = {}) => new THREE.MeshLambertMaterial({ color, side: THREE.DoubleSide, ...extra });
  MAT = {
    // The inside of an aeroplane of the war: zinc chromate over bare alloy,
    // a dull green-grey, and darker where it is structure.
    lining: lam(0x5f6853),
    frame: lam(0x4c5444),
    floor: lam(0x6a5b42),
    tread: lam(0x3e3a33),
    metal: lam(0x7d848a),
    dark: lam(0x24272a),
    panel: lam(0x1b1d1f),
    dial: lam(0xd8d3bf),
    seat: lam(0x4a3a2b),
    oxygen: lam(0xb39a32),
    red: lam(0x8a1d16),
    chart: lam(0xd9d1b6),
    canvas: lam(0x6a6449),
    olive: lam(0x48503a),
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
    const pos = o.geometry.attributes.position;
    const idx = o.geometry.index;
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

  // ---- the lining, with her glazing left open --------------------------------
  const lp = [];
  for (let i = 0; i + 1 < S.length; i++) {
    for (let k = 0; k < RAYS; k++) {
      const k2 = (k + 1) % RAYS;
      if (S[i].glass[k] || S[i].glass[k2] || S[i + 1].glass[k] || S[i + 1].glass[k2]) continue;
      const a = point(S[i], k, LINE), b = point(S[i], k2, LINE), c = point(S[i + 1], k2, LINE), d = point(S[i + 1], k, LINE);
      lp.push(...a, ...c, ...b, ...a, ...d, ...c);
    }
  }
  const lg = new THREE.BufferGeometry();
  lg.setAttribute('position', new THREE.Float32BufferAttribute(lp, 3));
  lg.computeVertexNormals();
  const lining = new THREE.Mesh(lg, M.lining);
  group.add(lining);

  // ---- her frames and stringers -----------------------------------------------
  const fp = [];
  for (let i = 0; i < S.length; i += 2) {
    for (let k = 0; k < RAYS; k++) {
      const k2 = (k + 1) % RAYS;
      const a = point(S[i], k, LINE + 0.005), b = point(S[i], k2, LINE + 0.005);
      const c = point(S[i], k2, LINE + 0.07), d = point(S[i], k, LINE + 0.07);
      fp.push(...a, ...b, ...c, ...a, ...c, ...d);
    }
  }
  for (const k of [3, 6, 10, 22, 26, 29]) {
    for (let i = 0; i + 1 < S.length; i++) {
      const a = point(S[i], k, LINE + 0.005), b = point(S[i + 1], k, LINE + 0.005);
      const c = point(S[i + 1], k, LINE + 0.04), d = point(S[i], k, LINE + 0.04);
      fp.push(...a, ...b, ...c, ...a, ...c, ...d);
    }
  }
  const fg = new THREE.BufferGeometry();
  fg.setAttribute('position', new THREE.Float32BufferAttribute(fp, 3));
  fg.computeVertexNormals();
  group.add(new THREE.Mesh(fg, M.frame));

  // ---- the floor -------------------------------------------------------------
  // A quarter of the way up her from her keel, smoothed along her; over a
  // bay that sits low in her belly it is lifted clear of it, and through one
  // that does not it narrows to a catwalk between the bombs.
  const raw = S.map((s) => s.bottom + Math.max(0.12, (s.top - s.bottom) * 0.11));
  const floor = raw.map((_, i) => {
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
    over = roof - s.bottom < (s.top - s.bottom) * 0.55 && s.top - (roof + 0.04) > 1.2;
    if (over) {
      for (let i = 0; i < S.length; i++) {
        const z = S[i].z;
        // Up onto it and down off it by a ramp two metres long.
        const k = z < bay.z0 ? 1 - Math.min(1, (bay.z0 - z) / 2.0) : z > bay.z1 ? 1 - Math.min(1, (z - bay.z1) / 2.0) : 1;
        floor[i] = Math.max(floor[i], floor[i] + (roof + 0.04 - floor[i]) * Math.max(0, k));
      }
    }
  }
  const inBay = (z) => bay && !over && z > bay.z0 && z < bay.z1;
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
  const idxAt = (z) => Math.max(0, Math.min(S.length - 1, Math.round((z - z0) / STEP)));
  const floorAt = (z) => {
    const f = (z - z0) / STEP;
    const i = Math.max(0, Math.min(S.length - 2, Math.floor(f)));
    const t = Math.max(0, Math.min(1, f - i));
    return floor[i] + (floor[i + 1] - floor[i]) * t;
  };

  // Where along her the catalogue's stations are: the loft's length stretched
  // onto hers.
  const I = spec.inside || {};
  const B = spec.body || { z0: -10, z1: 10 };
  const map = (zL) => z0 + ((zL - B.z0) / (B.z1 - B.z0)) * (z1 - z0);
  const inside = (z) => Math.max(z0 + 0.3, Math.min(z1 - 0.3, z));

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
  const deckZ = inside(map(I.deckZ === undefined ? B.z1 - 3 : I.deckZ));
  {
    const i = idxAt(deckZ);
    const s = S[i];
    // He sits with his head in her canopy.
    const hips = Math.max(floor[i] + 0.45, Math.min(s.top - 1.0, floor[i] + 1.4));
    const two = ['fortress', 'silverplate', 'stratofortress', 'betty'].includes(kind) && half[i] > 0.5;
    const px = Math.min(Math.abs(I.pilotX || 0.3), half[i] - 0.25) || 0;
    const seats = two ? [-px, px] : [I.pilotX ? Math.sign(I.pilotX) * px : 0];
    // The deck they sit on, if it is above the floor.
    if (hips - 0.45 > floor[i] + 0.12) {
      const dh = hips - 0.45 - floor[i];
      box(group, M.floor, half[i] * 2, dh, 1.3, 0, floor[i] + dh / 2, deckZ + 0.15);
      // A step up onto it, which he walks up as he walks up onto a spar.
      humps.push({ z: deckZ + 0.15, h: dh, len: 1.3 });
    }
    for (const x of seats) {
      box(group, M.seat, 0.46, 0.08, 0.46, x, hips - 0.08, deckZ);
      box(group, M.seat, 0.46, 0.62, 0.07, x, hips + 0.25, deckZ - 0.26);
      // The armour plate behind him.
      box(group, M.metal, 0.5, 0.7, 0.03, x, hips + 0.25, deckZ - 0.31);
      // The column and the wheel.
      cyl(group, M.dark, 0.03, 0.62, x, hips - 0.02, deckZ + 0.5);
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
  for (let tries = 0; tries < 12 && things.some((t) => Math.hypot(t.x, S[start].z - t.z) < t.r + 0.25); tries++) {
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
  return { group, lining, walk, crew };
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
