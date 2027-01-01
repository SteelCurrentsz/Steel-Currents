// Coarser copies of a mesh, drawn only where nobody could tell.
//
// A ship is a few hundred thousand triangles, and in a fleet action most of
// the ships in view are miles off: a battleship at ten kilometres is a strip
// of pixels a few dozen long, and every one of her triangles still went
// through the GPU to land in it. Twenty-five a side was more than ten million
// triangles a frame, nearly all of them smaller than the pixels they fell in.
//
// So each big mesh is given coarser copies of itself, made by welding together
// the vertices that fall in the same small cube of space. What a copy costs in
// accuracy is measured when it is made -- the furthest any vertex of the
// original has been moved -- and a copy is drawn only when that distance,
// seen from where the camera is, comes out at under half a pixel. Nothing
// moves on the screen by as much as one pixel, so nothing is lost: a ship
// close enough to show her rivets is drawn with all of them.
//
// Corners stay corners. Vertices are only welded with others facing the same
// way, so a deck edge is still a deck edge and a flat side is lit as a flat
// side; and a vertex keeps its own colour and its own place on the plating
// texture within whatever it was welded to.
//
// A ship's buffers change in battle -- a dent, a scorch, a fitting torn away.
// The moment one does, its copies are out of date and it is drawn in full
// again until a fresh set has been made, which is done a few milliseconds a
// frame behind the picture, never in front of it.

import * as THREE from '../../../vendor/three.module.js';
import { lodWork, lodWorker } from './lodwork.js';

/** How far, in pixels of the drawing buffer, a copy may put anything. */
export const LOD_PX = 0.4;
let lodPx = LOD_PX;
/** How far a copy may put anything, in pixels -- higher is coarser and cheaper. */
export function setLodPx(px) { lodPx = Number.isFinite(px) && px > 0 ? px : LOD_PX; }
// Only meshes this big are worth the copies. (It was 3000, and every light gun of a carrier's
// forty or a hundred was under it: drawn in full from any distance.)
const MIN_TRIS = 800;
// The cubes the copies are welded in, as fractions of the mesh's radius.
const CELLS = [1 / 900, 1 / 520, 1 / 320, 1 / 190, 1 / 110, 1 / 62, 1 / 36, 1 / 12];
// A copy has to be this much smaller than the one before it to be kept.
const SHRINK = 0.72;
// How long a buffer has to be left alone before its copies are made again.
const SETTLE = 0.6;
// The most a frame gives to making copies, in milliseconds.
const BUDGET = 2.5;
const KNOWN = new Set(['position', 'normal', 'uv', 'color']);

const entries = new WeakMap();
const queue = [];
let job = null;
// Copies of buffers that are the same, made once: every Fletcher in a fleet is
// the same Fletcher until somebody hits her.
const shared = new Map();

function triCount(g) {
  return (g.index ? g.index.count : g.attributes.position.count) / 3;
}

/** What a buffer is made of right now, cheap enough to ask every frame. */
function signature(g) {
  const a = g.attributes;
  let n = 0;
  let v = 0;
  for (const k in a) { n++; v = v * 31 + a[k].version + 1; }
  if (g.index) v = v * 31 + g.index.version + 7;
  return v * 1000 + n + (g.drawRange.start % 997) * 7 + (g.drawRange.count === Infinity ? 1 : g.drawRange.count % 991);
}

function same(e, g) {
  const a = g.attributes;
  let i = 0;
  for (const k in a) { if (e.refs[i++] !== a[k]) return false; }
  return i === e.refs.length && e.index === g.index;
}

function refsOf(g) {
  const r = [];
  for (const k in g.attributes) r.push(g.attributes[k]);
  return r;
}

/** Whether this is a buffer copies can be made of at all. */
function eligible(g) {
  if (!g.isBufferGeometry || g.groups.length || g.morphAttributes.position) return false;
  if (g.drawRange.start !== 0 || g.drawRange.count !== Infinity) return false;
  const a = g.attributes;
  if (!a.position || a.position.isInterleavedBufferAttribute || a.position.itemSize !== 3) return false;
  for (const k in a) {
    if (!KNOWN.has(k) || a[k].isInterleavedBufferAttribute || a[k].isInstancedBufferAttribute) return false;
  }
  if (a.normal && a.normal.itemSize !== 3) return false;
  return triCount(g) >= MIN_TRIS;
}

function entryOf(g) {
  let e = entries.get(g);
  if (e) return e;
  e = { sig: signature(g), refs: refsOf(g), index: g.index, levels: null, key: null,
    changed: now(), queued: false, dead: false, whole: now(), coarse: 0, resting: false, off: false, built: !!g.userData.lodMade };
  entries.set(g, e);
  onCardNow.add(g);
  // Let go of, or taken off the card to be made bigger (a hull cut finer round
  // a hit): these copies are done with either way. If it is drawn again it
  // starts afresh -- left dead, a ship was drawn in full from her first hit on,
  // however far off she was.
  const gone = () => {
    if (e.resting) return;   // only off the card for now: see rest
    g.removeEventListener('dispose', gone);
    e.dead = true;
    onCardNow.delete(g);
    release(e);
    // Nor waiting its turn: a slow device's line of them held on to every
    // buffer a hit ship had outgrown.
    if (e.queued) { const i = queue.findIndex((q) => q.e === e); if (i >= 0) queue.splice(i, 1); e.queued = false; }
    if (entries.get(g) === e) entries.delete(g);
  };
  g.addEventListener('dispose', gone);
  return e;
}

function now() { return performance.now() / 1000; }

function release(e) {
  if (!e.levels) return;
  if (e.gen !== gen) { e.levels = null; e.key = null; return; }   // (gone already)
  if (e.key !== null) {
    const s = shared.get(e.key);
    if (s && --s.users <= 0) {
      shared.delete(e.key);
      for (const l of s.levels) l.geo?.dispose();
    }
  } else {
    for (const l of e.levels) l.geo?.dispose();
  }
  e.levels = null;
  e.key = null;
}

/**
 * The geometry to draw `object` with this frame. `g` is its own; `d` is how
 * far the nearest of it can be from the eye, `k` how many pixels a metre is at
 * a metre, `scale` how much bigger it is in the world than in its buffer.
 */
export function pickLod(object, g, d, k, scale) {
  if (!enabled || d <= 0 || object.userData.noLod) return g;
  let e = entries.get(g);
  if (!e) {
    if (!eligible(g)) { entries.set(g, NONE); return g; }
    e = entryOf(g);
  }
  if (e === NONE) return g;
  let drawn = choose(e, g, d, k, scale);
  // Going up again, a ship comes a few megabytes a frame, with the best of her
  // copies in the place of what is still to come: all at once was a hitch.
  if (drawn === g && e.off) {
    const n = bytesOf(g), fine = lifted && lifted + n > LIFT && e.levels ? e.levels.find((l) => l.geo) : null;
    if (fine) { fine.at = clock; e.coarse = clock; return fine.geo; }
    lifted += n;
    e.off = false;
  }
  if (drawn === g) e.whole = clock; else e.coarse = clock;
  // (Whoever sent it up: her lamps are planned off a picture of the whole of her.)
  if (!e.off) onCardNow.add(g);
  return drawn;
}

function choose(e, g, d, k, scale) {
  // Changed since its copies were made: drawn in full until it has settled
  // and a fresh set is ready.
  const sig = signature(g);
  if (sig !== e.sig || !same(e, g)) {
    e.sig = sig;
    e.refs = refsOf(g);
    e.index = g.index;
    e.changed = now();
    release(e);
    if (!eligible(g)) { entries.set(g, NONE); return g; }
  }
  if (e.levels && e.gen !== gen) release(e);
  if (!e.levels) {
    if (!e.queued && now() - e.changed >= (e.built ? SETTLE : 0)) { e.queued = true; queue.push({ g, e }); }
    return g;
  }
  // The coarsest copy that is still under half a pixel out from here.
  const px = (k * scale) / d;
  let pick = null, best = null;
  for (const l of e.levels) {
    if (l.err * px > lodPx) break;
    best = l;
    if (l.geo) pick = l;
  }
  if (!best) return g;
  // Let go of since it was last wanted: it is made again, and she is drawn
  // with the next finer one there is till then.
  if (!best.geo && !best.asked) { best.asked = true; queue.unshift({ g, e, l: best }); }
  if (!pick) return g;
  pick.at = clock;
  pick.used = true;
  return pick.geo;
}

// How long a copy is kept that nothing is drawn with, in seconds. Every ship
// has four or five, and is only ever drawn with one or two of them at the
// range she is at: the rest were a third of a gigabyte in a fleet action.
const KEEP = 12;
/**
 * And how long a ship's own plating stays on the card once she is far enough
 * off to be drawn with her copies alone, or has not been drawn at all for a
 * good while. It is by far the most of what the
 * card holds, and three.js never takes it off by itself. It is only off the
 * card: the game keeps it, and it goes up again when she is next drawn whole.
 */
const REST = 15, UNSEEN = 30;
const MIDDLING = 1 / 320;
/** The most of it sent up again in one frame, in bytes. */
const LIFT = 6e6;
let lifted = 0;
function bytesOf(g) {
  let n = g.index ? g.index.array.byteLength : 0;
  for (const k in g.attributes) n += g.attributes[k].array.byteLength;
  return n;
}
/** What may be on the card whole: drawn, or about to be, since it was last taken off. */
const onCardNow = new Set();
function rest() {
  for (const g of onCardNow) {
    const e = entries.get(g);
    if (!e || e === NONE || e.dead) { onCardNow.delete(g); continue; }
    if (clock - e.whole < (e.coarse > e.whole ? REST : UNSEEN) || !e.levels?.some((l) => l.geo)) continue;
    e.resting = true;
    try { g.dispose(); } finally { e.resting = false; }
    e.off = true;
    onCardNow.delete(g);
  }
}
let clock = now();
let sweptAt = 0;
function sweep() {
  clock = now();
  lifted = 0;
  if (clock - sweptAt < 2) return;
  sweptAt = clock;
  rest();
  for (const s of shared.values()) {
    // One is always kept, the last drawn or, with none drawn yet, a middling
    // one: it is what she is drawn with while her own plating goes up again.
    let stay = null;
    for (const l of s.levels) if (l.geo && l.used && (!stay || l.at > stay.at)) stay = l;
    if (!stay) for (const l of s.levels) if (l.geo && (!stay || l.f <= MIDDLING)) stay = l;
    for (const l of s.levels) if (l !== stay && l.geo && clock - l.at > KEEP) { l.geo.dispose(); l.geo = null; }
  }
}
const NONE = { none: true };
let enabled = true;
/** For the console and the tests: draw everything in full (false), or not. */
export function setLods(on) { enabled = !!on; }

/** Make copies for a few milliseconds. Called once a frame, after it is drawn. */
export function pumpLods(budget = BUDGET) {
  sweep();
  const until = performance.now() + budget;
  while (performance.now() < until) {
    if (!job) {
      const next = queue.shift();
      if (!next) return;
      const { g, e, l } = next;
      if (l) {
        // One copy of hers again, while hers are still copies of her as she is.
        l.asked = false;
        if (l.geo || !e.levels || !e.levels.includes(l) || e.gen !== gen || signature(g) !== e.sig || !same(e, g)) continue;
        const w = workerOf();
        job = { g, e, l, it: w ? sendAway(g, w, l.f) : again(g, l.f), sig: e.sig };
        continue;
      }
      e.queued = false;
      if (e.dead || e.levels || signature(g) !== e.sig || !same(e, g)) continue;
      const w = workerOf();
      job = { g, e, it: w ? sendAway(g, w) : makeLevels(g), sig: e.sig };
    }
    const r = job.it.next();
    if (!r.done) { if (r.value === true) return; continue; }
    const { g, e, l, sig } = job;
    job = null;
    if (l) {
      const [made] = r.value || [];
      if (!made) continue;
      // (Hers have been let go of, or the card has, while it was made.)
      if (l.geo || e.gen !== gen || !e.levels || !e.levels.includes(l)) made.geo.dispose();
      else { l.geo = made.geo; l.at = clock; }
      continue;
    }
    // Changed while it was being worked on: what was made is of something
    // that is not there any more.
    if (e.dead || signature(g) !== sig || !same(e, g)) {
      if (r.value && r.value.key !== null) unshare(r.value.key);
      continue;
    }
    e.levels = r.value ? r.value.levels : [];
    e.key = r.value ? r.value.key : null;
    e.gen = gen;
    e.built = g.userData.lodMade = true;
  }
}

function unshare(key) {
  const s = shared.get(key);
  if (s && --s.users <= 0) {
    shared.delete(key);
    for (const l of s.levels) l.geo?.dispose();
  }
}

/**
 * The graphics card has lost everything it held (a phone short of memory), and
 * the copies with it, as nothing of them is kept here: every one is made again
 * from the ship herself when she is next drawn far enough off to want it.
 */
export function forgetLods() {
  resetLods();
  gen++;
  for (const s of shared.values()) for (const l of s.levels) l.geo?.dispose();
  shared.clear();
}
/** Which card the copies are on, counted up each time one is lost. */
let gen = 0;

/** Throw away every copy that is waiting to be made. The next battle starts afresh. */
export function resetLods() {
  for (const q of queue) if (q.l) q.l.asked = false;
  queue.length = 0;
  job = null;
  onCardNow.clear();
  asked++;          // (whatever the worker still has is for nobody)
  answer = null;
}

// ---------------------------------------------------------- the work itself ---

const { fingerprint, levels: weld } = lodWork();

/** A mesh as the work wants it (lodwork.js): its own arrays, not copies of them. */
function plain(g) {
  if (!g.boundingSphere) g.computeBoundingSphere();
  if (!g.boundingBox) g.computeBoundingBox();
  const { min, max } = g.boundingBox;
  return {
    attrs: Object.entries(g.attributes).map(([name, a]) => ({ name, array: a.array, itemSize: a.itemSize, normalized: a.normalized, count: a.count })),
    index: g.index ? g.index.array : null,
    box: [min.x, min.y, min.z, max.x, max.y, max.z], radius: g.boundingSphere.radius, cells: CELLS, shrink: SHRINK,
  };
}

/**
 * A copy is only ever drawn, never read: once it is on the card its arrays
 * are let go, a quarter of a gigabyte of them in a fleet action, held twice
 * over for nothing. (Should the card lose them, they are made again: see
 * forgetLods.)
 */
function onCard() { this.array = new this.array.constructor(0); }

/** What the work made, as geometry to draw. */
function dress(g, made) {
  return made.map(({ attrs, index, err, f }) => {
    const geo = new THREE.BufferGeometry();
    for (const a of attrs) geo.setAttribute(a.name, new THREE.BufferAttribute(a.array, a.itemSize, a.normalized));
    geo.setIndex(new THREE.BufferAttribute(index, 1));
    for (const a of [...Object.values(geo.attributes), geo.index]) a.onUpload(onCard);
    geo.boundingSphere = g.boundingSphere.clone();
    geo.boundingBox = g.boundingBox.clone();
    return { geo, err, f, tris: index.length / 3, at: now(), asked: false };
  });
}

/** Copies somebody has already of the very same buffer. */
function haveOf(key) {
  const have = shared.get(key);
  if (!have) return null;
  have.users++;
  return { key, levels: have.levels };
}

function keep(key, levels) {
  if (!levels.length) return { key: null, levels };
  shared.set(key, { users: 1, levels });
  return { key, levels };
}

/**
 * Every copy of `g` worth having, finest first, each with how far it puts any
 * vertex from where it was. A generator: it gives the frame back between
 * pieces of the work.
 */
function* makeLevels(g) {
  const p = plain(g);
  const key = fingerprint(p);
  yield;
  const have = haveOf(key);
  if (have) return have;
  if (!(p.radius > 0)) return null;
  return keep(key, dress(g, yield* weld(p)));
}

/** Just the one of them, welded in cubes `f` of her radius. */
function* again(g, f) { return dress(g, yield* weld({ ...plain(g), only: f })); }

// The worker, made the first time it is wanted; false where there can be none.
let worker = null;
let asked = 0;
let answer = null;
function workerOf() {
  if (worker !== null) return worker;
  worker = false;
  if (typeof Worker === 'undefined' || typeof Blob === 'undefined' || typeof URL === 'undefined' || !URL.createObjectURL || typeof window === 'undefined') return worker;
  try {
    const url = URL.createObjectURL(new Blob([`(${lodWorker.toString()})(${lodWork.toString()});`], { type: 'text/javascript' }));
    const w = new Worker(url);
    w.onmessage = (e) => { if (e.data.id === asked) answer = e.data; };
    // It would not start, or fell over: the page does it from here on.
    w.onerror = (e) => { e.preventDefault?.(); worker = false; try { w.terminate(); } catch { /* gone */ } answer = { id: asked, fault: 'worker' }; };
    worker = w;
  } catch { worker = false; }
  return worker;
}

/**
 * The same made by the worker. Its arrays are copied out one a step (a
 * battleship's are twenty megabytes), and it waits, giving `true` back, while
 * the worker has it.
 */
function* sendAway(g, w, only = 0) {
  const p = plain(g), hand = [];
  if (!(p.radius > 0)) return null;
  for (const a of p.attrs) { a.array = a.array.slice(); hand.push(a.array.buffer); yield; }
  if (p.index) { p.index = p.index.slice(); hand.push(p.index.buffer); yield; }
  const id = ++asked;
  answer = null;
  if (only) p.only = only;
  w.postMessage({ id, g: p, make: !!only }, hand);
  while (!answer) yield true;
  if (only) {
    const { levels, fault } = answer;
    answer = null;
    return fault ? yield* again(g, only) : dress(g, levels);
  }
  if (answer.fault) return yield* makeLevels(g);
  const { key } = answer;
  answer = null;
  const have = haveOf(key);
  w.postMessage({ id, make: !have });
  if (have) return have;
  while (!answer) yield true;
  if (answer.fault) return yield* makeLevels(g);
  const { levels } = answer;
  answer = null;
  return haveOf(key) || keep(key, dress(g, levels));
}

/** For the console and the tests: how far the copies have got. */
export function lodStats() {
  return { queued: queue.length, working: !!job, shared: shared.size };
}

/**
 * Make the copies of every big mesh under `root` now, rather than a frame at
 * a time: for the loading screen, where there is no frame to hold up. Gives
 * up after `budget` milliseconds and leaves the rest to pumpLods.
 */
export function buildLodsNow(root, budget = Infinity) {
  const until = performance.now() + budget;
  root.traverse((o) => {
    if (!o.isMesh || o.isInstancedMesh || o.isSkinnedMesh || performance.now() > until) return;
    const g = o.geometry;
    if (!g || Array.isArray(o.material)) return;
    let e = entries.get(g);
    if (e === NONE || (e && (e.levels || (job && job.e === e)))) return;
    if (!e) {
      if (!eligible(g)) { entries.set(g, NONE); return; }
      e = entryOf(g);
    }
    // Whatever was waiting for it in the queue finds it done, and passes on.
    e.queued = false;
    const it = makeLevels(g);
    let r = it.next();
    while (!r.done) r = it.next();
    e.levels = r.value ? r.value.levels : [];
    e.key = r.value ? r.value.key : null;
    e.gen = gen;
    e.built = g.userData.lodMade = true;
  });
}

/** For the console: the copies a buffer has, finest first, as [triangles, error]. */
export function lodInfo(g) {
  const e = entries.get(g);
  if (!e || e === NONE) return null;
  return { levels: e.levels && e.levels.map((l) => [l.tris, +l.err.toFixed(3)]), queued: e.queued };
}
