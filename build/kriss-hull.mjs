// One pipeline for the owner's whole-ship models that come as one Sketchfab
// export each -- kriss50's above all -- in the steps build/prepare-brooklyn-
// hull.mjs takes the Brooklyn through, but driven by a description of each
// ship rather than copied out for every one: build/prepare-fubuki-hull.mjs and
// its sisters are each a few dozen lines that say where the ship's model is,
// how long she is, how deep she floats, how she is painted and where on her
// every gun stands.
//
//   npm i --no-save meshoptimizer@0.22 sharp     (see build/sculpt-source.mjs)
//   node build/prepare-<ship>-hull.mjs
//
// The models these come from are not drawn a mounting to a piece, as the
// Brooklyn's was: they are drawn a material, or a handful of parts, to a
// piece, so one piece of the model holds every gunhouse of hers and another
// every rail. A mounting is found instead by where it is: every run of faces
// that hang together and stand inside the box the ship's description gives
// for it, in her own frame, in metres -- her bow +Z, her waterline y = 0.
//
// SHOT=prefix writes a plan and an elevation of her, framed and floated, the
// faces each mounting took coloured by its kind, with a metre grid, as
// prefix-top.png and prefix-side.png; LIST=1 lists every piece of her where it
// stands; both stop there.
//
// Writes the ship's hull data module, which is committed, so a fresh clone
// runs without any of this.
import { appendFileSync, readFileSync, writeFileSync } from 'node:fs';
import { createRequire } from 'node:module';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { simplifier, decimate as decimateWith } from './sculpt-source.mjs';
import { heightmap, heightBytes, pack, packPieceCompact, stations, faceNormal } from './sculpt.mjs';
import { measureLines } from './sculpt-parts.mjs';
import { mirrorSides, sealFromOutside } from './seal.mjs';
import { flatten } from './glb-flatten.mjs';
import { stampData } from './brand.mjs';
const RING_SEATS = JSON.parse(readFileSync(new URL('./ring-seats.json', import.meta.url), 'utf8'));

export const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const require = createRequire(process.env.SCULPT_TOOLS ? path.join(process.env.SCULPT_TOOLS, 'index.js') : import.meta.url);

const hex = (h) => [(h >> 16) & 255, (h >> 8) & 255, h & 255].map((v) => v / 255);
const toLin = (c) => (c <= 0.04045 ? c / 12.92 : ((c + 0.055) / 1.055) ** 2.4);

/** Whether a point is inside a box `{ x: [lo, hi], y: [lo, hi], z: [lo, hi] }`, any side of which may be left open. */
const inBox = (b, x, y, z, slack = 0) => (!b.x || (x >= b.x[0] - slack && x <= b.x[1] + slack))
  && (!b.y || (y >= b.y[0] - slack && y <= b.y[1] + slack))
  && (!b.z || (z >= b.z[0] - slack && z <= b.z[1] + slack));

/**
 * Build a ship off her model. `cfg`:
 *
 *   name, src, out       what she is called in the log, her model, her data module
 *   credit               the line her data module is headed with
 *   loa, draught         her length over all and how deep she floats, metres
 *   bow                  which way the model's bow points: '+x', '-x', '+z', '-z'
 *   lift                 metres her model's waterline is to be raised, if it floats wrong
 *   hull                 the model's nodes that draw her hull plating; by default
 *                        every node that reaches a metre under her waterline
 *   pinUnder             true: her hull under her waterline is not thinned (a lofted bottom)
 *   stationSeal         split the faces beside her 2 m station cuts at the same points (no T-junction slits)
 *   stepSeal             [{ z, y, c }]: walls closing the open step where hull sections of different depth meet
 *   pinBelow             with pinUnder, the height (m) under which she is not thinned (0: her waterline)
 *   pinBoxes             [box]: her hull's points in these boxes are not thinned (a small loose plate the
 *                        thinning's pruning would otherwise take off whole, leaving a hole in her deck);
 *                        a box with `whole: true` keeps its faces out of the thinning altogether (an
 *                        anchor cable's links, each a ring of its own, which pruning takes even pinned)
 *   pinFine              metres: her hull's points on edges shorter than this are not thinned (railings
 *                        a few centimetres round were folded flat into sheets)
 *   mirrorBox            [{ x, y, z }]: her hull's faces in each box copied across
 *                        her centreline, where the model left the other side's out
 *                        (`cx`: her centreline's x, where the model stands off x = 0)
 *   rigging              { y, len, faces }: runs of faces over y, longer than len
 *                        and of no more than `faces`, are wires, and come off her
 *   paints               { key: 0xrrggbb }: her colours
 *   paint(f)             the key a face is painted: f has cy (its height), up (it
 *                        looks at the sky), down, shell (it is her side), node, mat,
 *                        deckY (her weather deck's height there, or null)
 *   paintLines           heights her shell is cut straight along, where her paint changes
 *   kinds                { kind: { boxes: [box...], gun: {...}, nodes?: [...], keep?: false } }:
 *                        every mounting of a kind, a box each, and how it is cut
 *                        (see gunKind); `screw` is her screws
 *   drop                 the model's nodes, by name (or a pattern their names match),
 *                        that are strays and not hers at all
 *   remove               boxes whose faces are not hers and are taken off her
 *   measure              { name: [box...] }: the extent of what stands in each box
 *                        (a catapult, a lift), taken off her and written out
 *   keepIn               boxes of hers that are never a mounting's, whatever stands in them
 *   hullTris             how far her hull is decimated
 *   deckFallback         her deck's height where her lines find none
 *   extra                anything else her data module carries
 *   cards                { nodes }: the model's pieces drawn as cut-out cards, kept textured
 *   wireCards            her rigging written as a card of its own rather than into her hull
 *   wireTubes            { r, max, faces }: every wire run drawn again as a round tube
 *                        along its own line and sag (see tubeWires): flat ribbons
 *                        broke into dashes in the sky from most bearings
 *   plates               [{ x|y|z: n, the other two [a, b], like } | { poly, like }]: flat
 *                        plates closing gaps the model leaves open right through her (see below)
 *   fillTris             { max }: a face the model leaves out (three open edges in a loop)
 *                        put back, wound against its neighbours (see below)
 *   slots                [{ y, gap }]: the flat slot at height y between two runs of her
 *                        plating meeting on outlines of their own, plated across (see below)
 *   noWires              true or { keep: [box] }: her rigging (every run the rigging pass
 *                        takes for a wire, and wires painted on cards) taken off her
 *                        altogether, and what it carried left adrift goes after it
 *   unfight              { lift, tol }: a flat face lying in a face of another paint under it
 *                        (a plate on her planking) lifted on points of its own, so they don't fight
 *   floaters             { gap, near, keep }: take off whatever the export left adrift
 *   innards              { keep, runs, small, below }: take off a War Thunder damage model's skeleton (bulkheads, decks)
 *   wound                the model's faces are wound to look out already: leave them
 *   cutAll               cut every face of her along her paint lines, not her shell's alone
 *   lockSeams            decimate without moving any point where two of her colours meet
 *   edgeSeal             { y: [a, b], tol, snap }: open edges between two heights given each other's
 *                        corners, so no hairline is left where plates meet (see below)
 *   faceOut              [box]: side plating in the box looking inboard turned to look out
 *   shiftX               metres to move her across, onto her hull's own middle
 *   brand                true: a model made for the game: its mark is put in her data module
 *   mountTris            the fewest faces a mounting is thinned to (its barrels a third of it)
 */
/** Points across a mounting's muzzles sorted into `n` bunches: whatever lies nearer together than the bunches do. */
function bunches(tips, n) {
  for (let d = 0.5; d > 0.01; d *= 0.9) {
    const of = tips.map((_, i) => i), top = (i) => { while (of[i] !== i) i = of[i]; return i; };
    for (let i = 0; i < tips.length; i++) for (let k = 0; k < i; k++) if (Math.hypot(tips[i][0] - tips[k][0], tips[i][1] - tips[k][1]) < d) of[top(i)] = top(k);
    const by = new Map();
    tips.forEach((q, i) => { const r = top(i); if (!by.has(r)) by.set(r, []); by.get(r).push(q); });
    if (by.size === n) return [...by.values()].sort((a, b) => a[0][0] - b[0][0] || b[0][1] - a[0][1]);
    if (by.size > n) break;
  }
  throw new Error(`the muzzles do not fall into ${n}`);
}

export async function prepare(cfg) {
  const MeshoptSimplifier = await simplifier();
  MeshoptSimplifier.useExperimentalFeatures = true;
  const SRC = path.isAbsolute(cfg.src) ? cfg.src : path.join(ROOT, cfg.src);
  const OUT_DATA = path.isAbsolute(cfg.out) ? cfg.out : path.join(ROOT, cfg.out);
  const model = await flatten(readFileSync(SRC), cfg.groupDepth ?? 3);
  const { j } = model;
  // `skin`: every face of the model as it came, traced through every cut
  // and every face taken off her, so the model itself -- its own faces, its
  // own normals and its own pictures -- can be drawn over what is cut here.
  model.O = Array.from({ length: model.T.length / 3 }, (_, i) => i);
  const SOURCE = { T: model.T.slice(), M: model.M.slice(), nv: model.P.length / 3 };
  /** The model's pieces an `auto` kind is cut from: by number, or by a pattern their names match. */
  const autoNodes = (A) => A.nodes || (A.sets ? A.sets.flat() : null) || (A.names ? j.nodes.map((n, i) => (new RegExp(A.names).test(n?.name || '') ? i : -1)).filter((i) => i >= 0) : null);
  let LOA = cfg.loa;
  const DRAUGHT = cfg.draught;

  // ---- her frame ---------------------------------------------------------------
  // Turned so her bow is +Z, keeping her a right-handed ship.
  {
    const P = model.P;
    for (let i = 0; i < P.length; i += 3) {
      const x = P[i], z = P[i + 2];
      if (cfg.bow === '+x') { P[i] = -z; P[i + 2] = x; } else if (cfg.bow === '-x') { P[i] = z; P[i + 2] = -x; } else if (cfg.bow === '-z') { P[i] = -x; P[i + 2] = -z; }
    }
    const NS = model.NS;
    for (let i = 0; i < NS.length; i += 3) {
      const x = NS[i], z = NS[i + 2];
      if (cfg.bow === '+x') { NS[i] = -z; NS[i + 2] = x; } else if (cfg.bow === '-x') { NS[i] = z; NS[i + 2] = -x; } else if (cfg.bow === '-z') { NS[i] = -x; NS[i + 2] = -z; }
    }
  }
  // `yaw`: a model drawn turned a degree or so off its own axis, its bow off
  // to one side of its stern, is turned back square (radians, about her
  // height, positive turning her bow to port). CENTRELINE=1 lists how far off
  // her middle her sides are, station by station, to find it.
  if (cfg.yaw) {
    const P = model.P, c = Math.cos(cfg.yaw), s = Math.sin(cfg.yaw);
    for (let i = 0; i < P.length; i += 3) {
      const x = P[i], z = P[i + 2];
      P[i] = x * c + z * s; P[i + 2] = -x * s + z * c;
    }
    const NS = model.NS;
    for (let i = 0; i < NS.length; i += 3) {
      const x = NS[i], z = NS[i + 2];
      NS[i] = x * c + z * s; NS[i + 2] = -x * s + z * c;
    }
  }
  // Pieces scaled away to nothing, left over in the export.
  {
    const box = new Map();
    for (let t = 0; t < model.T.length / 3; t++) {
      const l = model.L[t];
      let b = box.get(l);
      if (!b) box.set(l, b = [Infinity, -Infinity, Infinity, -Infinity, Infinity, -Infinity]);
      for (let k = 0; k < 3; k++) {
        const v = model.T[t * 3 + k];
        for (let c = 0; c < 3; c++) { b[c * 2] = Math.min(b[c * 2], model.P[v * 3 + c]); b[c * 2 + 1] = Math.max(b[c * 2 + 1], model.P[v * 3 + c]); }
      }
    }
    const gone = new Set([...box].filter(([, b]) => b[1] - b[0] < 1e-6 && b[3] - b[2] < 1e-6 && b[5] - b[4] < 1e-6).map(([l]) => l));
    // And strays the export left lying about her, named in her description.
    // A number is a node of the model by its index (a duplicated copy, whose
    // name is no different from the piece it doubles).
    for (const l of box.keys()) if (cfg.drop && cfg.drop.some((d) => (typeof d === 'number' ? d === l : d instanceof RegExp ? d.test(j.nodes[l]?.name || '') : d === j.nodes[l]?.name))) gone.add(l);
    if (gone.size) {
      const T2 = [], O2 = [], G2 = [], L2 = [], M2 = [];
      for (let t = 0; t < model.T.length / 3; t++) {
        if (gone.has(model.L[t])) continue;
        T2.push(model.T[t * 3], model.T[t * 3 + 1], model.T[t * 3 + 2]); G2.push(model.G[t]); O2.push(model.O[t]); L2.push(model.L[t]); M2.push(model.M[t]);
      }
      model.T = T2; model.O = O2; model.G = G2; model.L = L2; model.M = M2;
      console.log(`dropped ${gone.size} empty pieces`);
    }
  }
  // `clearSheets`: her rails, nets and gratings drawn as sheets in a texture
  // that is clear between the bars. Painted solid, a rail is a grey wall
  // round every deck of her: every face in a see-through (MASK or BLEND)
  // material is sampled through its texture's alpha and dropped where little
  // of it is there.
  if (cfg.clearSheets) {
    const sharp = require('sharp');
    const alphas = new Map();
    const alphaOf = async (mi) => {
      if (alphas.has(mi)) return alphas.get(mi);
      const mat = j.materials?.[mi] || {};
      let a = null;
      if (mat.alphaMode === 'BLEND' || mat.alphaMode === 'MASK') {
        const sg = (mat.extensions && mat.extensions.KHR_materials_pbrSpecularGlossiness) || {};
        const tx = sg.diffuseTexture || (mat.pbrMetallicRoughness || {}).baseColorTexture;
        if (tx) {
          const img = j.images[j.textures[tx.index].source];
          const { data, info } = await sharp(Buffer.from(model.views[img.bufferView])).ensureAlpha().raw().toBuffer({ resolveWithObject: true });
          a = { data, w: info.width, h: info.height };
        }
      }
      alphas.set(mi, a);
      return a;
    };
    const at = (a, u, v) => {
      const x = Math.floor((((u % 1) + 1) % 1) * a.w) % a.w, y = Math.floor((((v % 1) + 1) % 1) * a.h) % a.h;
      return a.data[(y * a.w + x) * 4 + 3] / 255;
    };
    const T2 = [], O2 = [], G2 = [], L2 = [], M2 = [];
    let clear = 0;
    for (let t = 0; t < model.T.length / 3; t++) {
      const a = await alphaOf(model.M[t]);
      if (a) {
        const U = model.UV, [p, q, r] = [model.T[t * 3], model.T[t * 3 + 1], model.T[t * 3 + 2]];
        let sum = 0, n = 0;
        for (const [wa, wb, wc] of [[1 / 3, 1 / 3, 1 / 3], [0.7, 0.15, 0.15], [0.15, 0.7, 0.15], [0.15, 0.15, 0.7],
          [0.45, 0.45, 0.1], [0.1, 0.45, 0.45], [0.45, 0.1, 0.45]]) {
          sum += at(a, U[p * 2] * wa + U[q * 2] * wb + U[r * 2] * wc, U[p * 2 + 1] * wa + U[q * 2 + 1] * wb + U[r * 2 + 1] * wc);
          n++;
        }
        if (sum / n < 0.5) { clear++; continue; }
      }
      T2.push(model.T[t * 3], model.T[t * 3 + 1], model.T[t * 3 + 2]); O2.push(model.O[t]); G2.push(model.G[t]); L2.push(model.L[t]); M2.push(model.M[t]);
    }
    model.T = T2; model.O = O2; model.G = G2; model.L = L2; model.M = M2;
    console.log(`clearSheets: ${clear} faces of see-through sheets dropped`);
  }
  let lo = [Infinity, Infinity, Infinity], hi = [-Infinity, -Infinity, -Infinity];
  for (let t = 0; t < model.T.length; t++) {
    const i = model.T[t] * 3;
    for (let c = 0; c < 3; c++) { lo[c] = Math.min(lo[c], model.P[i + c]); hi[c] = Math.max(hi[c], model.P[i + c]); }
  }
  // `endsBelow`: her length over all is her hull's, stem to stern, not the
  // reach of a jackstaff or an ensign staff leaning out past them. Measured
  // over what stands lower than that many metres over her keel, which takes
  // in the head of her stem and her transom and leaves out the staffs over
  // them; and the beam and middle she is centred on are her hull's too.
  let SCALE = LOA / (hi[2] - lo[2]);
  let XC = (lo[0] + hi[0]) / 2, ZC = (lo[2] + hi[2]) / 2;
  if (cfg.endsBelow) {
    for (let pass = 0; pass < 3; pass++) {
      const top = lo[1] + cfg.endsBelow / SCALE;
      let z0 = Infinity, z1 = -Infinity, x0 = Infinity, x1 = -Infinity;
      for (let t = 0; t < model.T.length; t++) {
        const i = model.T[t] * 3;
        if (model.P[i + 1] > top) continue;
        z0 = Math.min(z0, model.P[i + 2]); z1 = Math.max(z1, model.P[i + 2]);
        x0 = Math.min(x0, model.P[i]); x1 = Math.max(x1, model.P[i]);
      }
      SCALE = LOA / (z1 - z0);
      XC = (x0 + x1) / 2; ZC = (z0 + z1) / 2;
      lo[0] = x0; hi[0] = x1;
    }
    console.log(`ends: over all ${((hi[2] - lo[2]) * SCALE).toFixed(2)} m with her staffs, ${LOA} m stem to stern`);
  }
  // `shiftX`: a model whose centreline is not the middle of everything it
  // draws -- an island and its sponsons hung out over one side wider than the
  // galleries on the other -- is moved that many metres across, onto her
  // hull's own middle.
  if (cfg.shiftX) XC += cfg.shiftX / SCALE;
  // Floated at her draught: her keel -- the lowest of her -- that far under.
  const SINK = DRAUGHT + lo[1] * SCALE + (cfg.lift || 0);
  for (let i = 0; i < model.P.length; i += 3) {
    model.P[i] = (model.P[i] - XC) * SCALE;
    model.P[i + 1] = model.P[i + 1] * SCALE - SINK;
    model.P[i + 2] = (model.P[i + 2] - ZC) * SCALE;
  }
  // `squash: [across, up]`: a model drawn fatter than the ship -- broader and
  // taller for her length than she was -- is brought to her own beam and
  // depth, about her centreline and her waterline, her length left as it is.
  if (cfg.squash) {
    const [sx, sy] = cfg.squash;
    for (let i = 0; i < model.P.length; i += 3) { model.P[i] *= sx; model.P[i + 1] *= sy; }
  }
  // `reshape(model)`: a ship built off another's model, changed before any
  // of her is cut -- a piece of her moved, taken off or drawn again
  // somewhere else (the Satsuma's, see build/satsuma-reshape.mjs) -- in her
  // own metres. What it does is her model from here on, for her cut and her
  // skin alike: every face it leaves her is one of her model's own.
  if (cfg.reshape) {
    // It may make her longer: her length over all is then what it says.
    const r = cfg.reshape(model);
    if (r && r.loa) LOA = r.loa;
  }
  // `plates: [{ x: n | [a, b], y: n | [a, b], z: n | [a, b], like }]`: a flat
  // plate, both faces, closing a gap the model leaves open right through her
  // (a passage through a bridge, sky showing through). One of x, y, z is a
  // number (the plane it stands in), the other two its extent; it is painted
  // and grouped as the model's face nearest `like` (or its own middle).
  if (cfg.plates) {
    const { P, T } = model;
    for (const pl of cfg.plates) {
      // `poly: [[x, y, z], ...]`: a flat plate of any outline (fanned from
      // its first corner), both faces -- a face the model leaves out of her
      // plating (the California's stem and transom at her waterline).
      if (pl.poly) {
        const Q = pl.poly, c = [0, 1, 2].map((k) => Q.reduce((q, v) => q + v[k], 0) / Q.length);
        const like = pl.like || c;
        let best = -1, bd = Infinity;
        for (let t = 0; t < T.length / 3; t++) {
          let d = 0;
          for (let k = 0; k < 3; k++) d += ((P[T[t * 3] * 3 + k] + P[T[t * 3 + 1] * 3 + k] + P[T[t * 3 + 2] * 3 + k]) / 3 - like[k]) ** 2;
          if (d < bd) { bd = d; best = t; }
        }
        const u = Q[1].map((q, k) => q - Q[0][k]), v = Q[2].map((q, k) => q - Q[0][k]);
        const n = [u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0]], nl = Math.hypot(...n) || 1;
        const w = P.length / 3;
        for (const q of Q) { P.push(...q); model.N.push(...n.map((a) => a / nl)); if (model.NS) model.NS.push(...n.map((a) => a / nl)); model.UV.push(0, 0); }
        for (let i = 1; i + 1 < Q.length; i++) for (const tri of [[0, i, i + 1], [0, i + 1, i]]) {
          T.push(...tri.map((k) => w + k));
          model.G.push(model.G[best]); model.L.push(model.L[best]); model.M.push(model.M[best]);
        }
        continue;
      }
      const ax = ['x', 'y', 'z'].find((k) => typeof pl[k] === 'number');
      const [u, v] = ['x', 'y', 'z'].filter((k) => k !== ax);
      const mid = { [ax]: pl[ax], [u]: (pl[u][0] + pl[u][1]) / 2, [v]: (pl[v][0] + pl[v][1]) / 2 };
      const like = pl.like || [mid.x, mid.y, mid.z];
      let best = -1, bd = Infinity;
      for (let t = 0; t < T.length / 3; t++) {
        let d = 0;
        for (let c = 0; c < 3; c++) d += ((P[T[t * 3] * 3 + c] + P[T[t * 3 + 1] * 3 + c] + P[T[t * 3 + 2] * 3 + c]) / 3 - like[c]) ** 2;
        if (d < bd) { bd = d; best = t; }
      }
      const w = P.length / 3;
      const n = [0, 0, 0]; n[['x', 'y', 'z'].indexOf(ax)] = 1;
      for (const [a, b] of [[0, 0], [1, 0], [1, 1], [0, 1]]) {
        const q = { [ax]: pl[ax], [u]: pl[u][a], [v]: pl[v][b] };
        P.push(q.x, q.y, q.z); model.N.push(...n); if (model.NS) model.NS.push(...n);
        model.UV.push(a, b);
      }
      for (const tri of [[0, 1, 2], [0, 2, 3], [0, 2, 1], [0, 3, 2]]) {
        T.push(...tri.map((k) => w + k));
        model.G.push(model.G[best]); model.L.push(model.L[best]); model.M.push(model.M[best]);
      }
    }
    console.log(`plates: ${cfg.plates.length} put in`);
  }
  // `slots: [{ y, gap }]`: where two runs of her plating meet at height y on
  // outlines of their own (her waterline band over her bottom), the one
  // standing out past the other, the flat slot between them is open right
  // into her. Each side, station by station, the two outermost open edges
  // lying at y are plated across where they stand apart (no more than `gap`,
  // 1 m, so nothing inboard is taken for her side).
  if (cfg.slots) {
    const { P, T } = model;
    for (const sl of cfg.slots) {
      const Y = sl.y, GAP = sl.gap ?? 1.0, TOL = 0.012;
      const key = (i) => `${Math.round(P[i * 3] * 1000)},${Math.round(P[i * 3 + 1] * 1000)},${Math.round(P[i * 3 + 2] * 1000)}`;
      const use = new Map();
      const nT = T.length / 3;
      for (let t = 0; t < nT; t++) for (let e = 0; e < 3; e++) {
        const a = T[t * 3 + e], b = T[t * 3 + (e + 1) % 3];
        if (Math.abs(P[a * 3 + 1] - Y) > TOL || Math.abs(P[b * 3 + 1] - Y) > TOL) continue;
        const A = key(a), B = key(b); if (A === B) continue;
        const k = A < B ? A + '|' + B : B + '|' + A;
        const q = use.get(k); if (q) q.n++; else use.set(k, { n: 1, a, b, t });
      }
      const open = [...use.values()].filter((q) => q.n === 1);
      let made = 0, area = 0;
      for (const sg of [-1, 1]) {
        const E = open.filter((q) => (P[q.a * 3] + P[q.b * 3]) * sg > 0).map((q) => ({ x0: P[q.a * 3] * sg, z0: P[q.a * 3 + 2], x1: P[q.b * 3] * sg, z1: P[q.b * 3 + 2], t: q.t }));
        const zs = [...new Set(E.flatMap((e) => [e.z0, e.z1]).map((z) => Math.round(z * 1000) / 1000))].sort((p, q) => p - q);
        const at = (z) => {
          const xs = [];
          for (const e of E) {
            const lo = Math.min(e.z0, e.z1), hi = Math.max(e.z0, e.z1);
            if (hi - lo < 1e-4 || z < lo - 1e-4 || z > hi + 1e-4) continue;
            const f = Math.max(0, Math.min(1, (z - e.z0) / (e.z1 - e.z0)));
            xs.push({ x: e.x0 + (e.x1 - e.x0) * f, t: e.t });
          }
          xs.sort((p, q) => q.x - p.x);
          const o = xs[0], i = xs.find((q) => q.x < o.x - 0.004);
          return o && i && o.x - i.x <= GAP ? [o.x, i.x, o.t] : null;
        };
        for (let k = 0; k + 1 < zs.length; k++) {
          const za = zs[k], zb = zs[k + 1];
          if (zb - za < 1e-3) continue;
          // Read just inside each station, so an edge ending there counts on
          // the side it runs.
          const A = at(za + 1e-4), B = at(zb - 1e-4);
          if (!A || !B) continue;
          const w = P.length / 3;
          for (const [x, z] of [[A[0], za], [A[1], za], [B[1], zb], [B[0], zb]]) {
            P.push(x * sg, Y, z); model.N.push(0, -1, 0); if (model.NS) model.NS.push(0, -1, 0); model.UV.push(0, 0);
          }
          for (const tri of [[0, 1, 2], [0, 2, 3], [0, 2, 1], [0, 3, 2]]) {
            T.push(...tri.map((q) => w + q));
            model.G.push(model.G[A[2]]); model.L.push(model.L[A[2]]); model.M.push(model.M[A[2]]);
          }
          made++; area += (zb - za) * ((A[0] - A[1]) + (B[0] - B[1])) / 2;
        }
      }
      console.log(`slots: at ${Y} m, ${open.length} open edges, ${made} strips, ${area.toFixed(1)} m² plated`);
    }
  }
  // `posts: [{ x, z, y: [a, b], r, sides, like }]`: an upright round post
  // the model leaves out (a mast's leg its platforms hang off in the air),
  // capped both ends, painted and grouped as the model's face nearest `like`
  // (or its own middle).
  if (cfg.posts) {
    const { P, T } = model;
    for (const po of cfg.posts) {
      const S = po.sides || 16, [y0, y1] = po.y;
      const like = po.like || [po.x, (y0 + y1) / 2, po.z];
      let best = -1, bd = Infinity;
      for (let t = 0; t < T.length / 3; t++) {
        let d = 0;
        for (let c = 0; c < 3; c++) d += ((P[T[t * 3] * 3 + c] + P[T[t * 3 + 1] * 3 + c] + P[T[t * 3 + 2] * 3 + c]) / 3 - like[c]) ** 2;
        if (d < bd) { bd = d; best = t; }
      }
      const tri = (a, b, c) => { T.push(a, b, c); model.G.push(model.G[best]); model.L.push(model.L[best]); model.M.push(model.M[best]); };
      const put = (x, y, z, n, u, v) => { P.push(x, y, z); model.N.push(...n); if (model.NS) model.NS.push(...n); model.UV.push(u, v); return P.length / 3 - 1; };
      // Its side: each strip of its own points, so it shades round.
      for (let s = 0; s < S; s++) {
        const q = [s, s + 1].map((k) => { const a = (k / S) * 2 * Math.PI; return [Math.cos(a), Math.sin(a)]; });
        const [a, b] = q.map(([c, sn], k) => [put(po.x + po.r * c, y0, po.z + po.r * sn, [c, 0, sn], (s + k) / S, 0),
          put(po.x + po.r * c, y1, po.z + po.r * sn, [c, 0, sn], (s + k) / S, 1)]);
        tri(a[0], a[1], b[1]); tri(a[0], b[1], b[0]);
      }
      // Its ends.
      for (const [y, up] of [[y0, -1], [y1, 1]]) {
        const c = put(po.x, y, po.z, [0, up, 0], 0.5, 0.5);
        const ring = Array.from({ length: S }, (_, k) => { const a = (k / S) * 2 * Math.PI; return put(po.x + po.r * Math.cos(a), y, po.z + po.r * Math.sin(a), [0, up, 0], 0.5, 0.5); });
        for (let k = 0; k < S; k++) (up > 0 ? tri(c, ring[(k + 1) % S], ring[k]) : tri(c, ring[k], ring[(k + 1) % S]));
      }
    }
    console.log(`posts: ${cfg.posts.length} put in`);
  }
  // `fillTris: { max }`: a face the model leaves out of a panel drawn in
  // two triangles (a sliver slit up a deckhouse wall, a wedge at her stem)
  // is an open loop of three edges each used by one face alone; the face is
  // put back, wound against its neighbours, on their own points so it joins
  // their run. Edges longer than `max` (30 m) are left alone.
  if (cfg.fillTris) {
    const { P, T } = model, MAX = cfg.fillTris.max ?? 30;
    const vk = (i) => `${Math.round(P[i * 3] * 1000)},${Math.round(P[i * 3 + 1] * 1000)},${Math.round(P[i * 3 + 2] * 1000)}`;
    const rep = new Map(), K = new Int32Array(P.length / 3);
    const keys = [];
    for (let i = 0; i < P.length / 3; i++) { const k = vk(i); let r = rep.get(k); if (r === undefined) { r = keys.length; rep.set(k, r); keys.push(i); } K[i] = r; }
    const nT = T.length / 3, use = new Map();
    for (let t = 0; t < nT; t++) for (let e = 0; e < 3; e++) {
      const a = K[T[t * 3 + e]], b = K[T[t * 3 + (e + 1) % 3]]; if (a === b) continue;
      const k = a < b ? a * 4294967296 + b : b * 4294967296 + a;
      const q = use.get(k); if (q) q.n++; else use.set(k, { n: 1, a, b, t, va: T[t * 3 + e], vb: T[t * 3 + (e + 1) % 3] });
    }
    const nb = new Map(); const open = [];
    for (const q of use.values()) if (q.n === 1) {
      const pa = keys[q.a] * 3, pb = keys[q.b] * 3;
      if (Math.hypot(P[pa] - P[pb], P[pa + 1] - P[pb + 1], P[pa + 2] - P[pb + 2]) > MAX) continue;
      open.push(q);
      for (const [x, y] of [[q.a, q.b], [q.b, q.a]]) { let m = nb.get(x); if (!m) nb.set(x, (m = new Map())); m.set(y, q); }
    }
    const faces = new Set(); for (let t = 0; t < nT; t++) faces.add([K[T[t * 3]], K[T[t * 3 + 1]], K[T[t * 3 + 2]]].sort((p, q) => p - q).join(','));
    let put = 0;
    for (const q of open) {
      const ma = nb.get(q.a), mb = nb.get(q.b);
      for (const [c, qb] of mb) {
        if (c === q.a || !ma.has(c)) continue;
        const id = [q.a, q.b, c].sort((p, r) => p - r).join(',');
        if (faces.has(id)) continue;
        const vc = K[qb.va] === c ? qb.va : qb.vb;
        const A = keys[q.a] * 3, B = keys[q.b] * 3, C = keys[c] * 3;
        const u = [P[B] - P[A], P[B + 1] - P[A + 1], P[B + 2] - P[A + 2]], v = [P[C] - P[A], P[C + 1] - P[A + 1], P[C + 2] - P[A + 2]];
        const area2 = Math.hypot(u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0]);
        if (area2 < 1e-6) continue;
        // A panel's missing half has a whole panel beside it across one of
        // its edges; an opening in a lattice drawn as one sheet is ringed by
        // bars, faces far narrower across than the opening is: left open.
        const hOff = (t, i, j) => {
          // How far face t's corner off the edge i-j stands from it.
          const pi = keys[i] * 3, pj = keys[j] * 3, e = [P[pj] - P[pi], P[pj + 1] - P[pi + 1], P[pj + 2] - P[pi + 2]], el = Math.hypot(...e) || 1;
          let h = 0;
          for (let k = 0; k < 3; k++) { const w = T[t * 3 + k] * 3, d = [P[w] - P[pi], P[w + 1] - P[pi + 1], P[w + 2] - P[pi + 2]]; h = Math.max(h, Math.hypot(d[1] * e[2] - d[2] * e[1], d[2] * e[0] - d[0] * e[2], d[0] * e[1] - d[1] * e[0]) / el); }
          return [h, el];
        };
        let whole = false;
        for (const [qq, i, j] of [[q, q.a, q.b], [qb, q.b, c], [ma.get(c), c, q.a]]) {
          const [hn, el] = hOff(qq.t, i, j);
          if (hn >= 0.5 * (area2 / el)) whole = true;
        }
        if (!whole) continue;
        faces.add(id);
        // Against q's own face: it runs va -> vb, so the new one vb -> va.
        T.push(q.vb, q.va, vc);
        model.G.push(model.G[q.t]); model.L.push(model.L[q.t]); model.M.push(model.M[q.t]);
        put++;
        if (process.env.FILLTRIS) console.log(`  filled (${[A, B, C].map((i) => `${P[i].toFixed(2)},${P[i + 1].toFixed(2)},${P[i + 2].toFixed(2)}`).join(') (')}) node ${model.L[q.t]}`);
      }
    }
    console.log(`fillTris: ${open.length} open edges, ${put} faces put back`);
  }
  if (cfg.reshape || cfg.plates || cfg.slots || cfg.fillTris || cfg.posts) {
    model.O = Array.from({ length: model.T.length / 3 }, (_, i) => i);
    SOURCE.T = model.T.slice(); SOURCE.M = model.M.slice(); SOURCE.nv = model.P.length / 3;
  }
  const BEAM = (hi[0] - lo[0]) * SCALE * (cfg.squash ? cfg.squash[0] : 1);
  if (process.env.MIDSHIPS) {
    // Her sides a metre either side of her waterline, every twenty metres.
    const out = [];
    for (let z = -100; z <= 100; z += 20) {
      let a = Infinity, b = -Infinity;
      for (let i = 0; i < model.P.length; i += 3) {
        if (Math.abs(model.P[i + 2] - z) > 3 || model.P[i + 1] < -1 || model.P[i + 1] > 1) continue;
        a = Math.min(a, model.P[i]); b = Math.max(b, model.P[i]);
      }
      out.push(`${z}: ${((a + b) / 2).toFixed(2)} (${(b - a).toFixed(2)})`);
    }
    console.log('midships', out.join('  '));
    process.exit(0);
  }
  if (process.env.CENTRELINE) {
    // Her sides at the waterline, a metre up, at every tenth of her length.
    const out = [];
    for (let f = -0.4; f <= 0.41; f += 0.1) {
      const z = f * LOA;
      let a = Infinity, b = -Infinity;
      // Where her faces' edges cross the station.
      for (let t = 0; t < model.T.length; t += 3) {
        for (let e = 0; e < 3; e++) {
          const i = model.T[t + e] * 3, k = model.T[t + (e + 1) % 3] * 3;
          const zi = model.P[i + 2], zk = model.P[k + 2];
          if ((zi - z) * (zk - z) > 0 || zi === zk) continue;
          const u = (z - zi) / (zk - zi);
          const y = model.P[i + 1] + (model.P[k + 1] - model.P[i + 1]) * u;
          if (y < 0.3 || y > 1.5) continue;
          const x = model.P[i] + (model.P[k] - model.P[i]) * u;
          a = Math.min(a, x); b = Math.max(b, x);
        }
      }
      out.push(`${z.toFixed(0)}: ${((a + b) / 2).toFixed(3)} (${(b - a).toFixed(2)})`);
    }
    console.log('centreline', out.join('  '));
    process.exit(0);
  }
  console.log(`${cfg.name}: x${SCALE.toFixed(2)}, ${LOA} m long, ${BEAM.toFixed(2)} m across, keel ${((lo[1] * SCALE - SINK) * (cfg.squash ? cfg.squash[1] : 1)).toFixed(2)}, truck ${((hi[1] * SCALE - SINK) * (cfg.squash ? cfg.squash[1] : 1)).toFixed(2)}`);

  // ---- her rigging -----------------------------------------------------------------
  // Stays, aerials and halyards drawn as runs of a few faces, a hand's breadth
  // thick and metres long, over her deck: decimated, a scatter of shards in the
  // sky. Every such run comes off her.
  const RIG = { y: 6, len: 3, faces: 24, across: 0.25, skin: 0.3, ...(cfg.rigging || {}), ...(process.env.RIGOVR ? JSON.parse(process.env.RIGOVR) : {}) };
  const WIRE = -7;
  {
    const P = model.P, T = model.T;
    const id = new Map(), up = [];
    const find = (a) => { while (up[a] !== a) { up[a] = up[up[a]]; a = up[a]; } return a; };
    const node = (v, l) => {
      const k = `${l},${Math.round(P[v * 3] * 1000)},${Math.round(P[v * 3 + 1] * 1000)},${Math.round(P[v * 3 + 2] * 1000)}`;
      let i = id.get(k);
      if (i === undefined) { i = up.length; id.set(k, i); up.push(i); }
      return i;
    };
    const nf = T.length / 3;
    const first = new Int32Array(nf);
    for (let t = 0; t < nf; t++) {
      const a = node(T[t * 3], model.L[t]), b = node(T[t * 3 + 1], model.L[t]), c = node(T[t * 3 + 2], model.L[t]);
      up[find(b)] = find(a); up[find(c)] = find(a);
      first[t] = a;
    }
    const parts = new Map();
    for (let t = 0; t < nf; t++) {
      const r = find(first[t]);
      let p = parts.get(r);
      if (!p) parts.set(r, p = { n: 0, area: 0, lo: [Infinity, Infinity, Infinity], hi: [-Infinity, -Infinity, -Infinity] });
      p.n++;
      {
        const a = T[t * 3] * 3, b = T[t * 3 + 1] * 3, c = T[t * 3 + 2] * 3;
        const ux = P[b] - P[a], uy = P[b + 1] - P[a + 1], uz = P[b + 2] - P[a + 2];
        const vx = P[c] - P[a], vy = P[c + 1] - P[a + 1], vz = P[c + 2] - P[a + 2];
        p.area += Math.hypot(uy * vz - uz * vy, uz * vx - ux * vz, ux * vy - uy * vx) / 2;
      }
      for (let k = 0; k < 3; k++) {
        const v = T[t * 3 + k];
        for (let c = 0; c < 3; c++) { p.lo[c] = Math.min(p.lo[c], P[v * 3 + c]); p.hi[c] = Math.max(p.hi[c], P[v * 3 + c]); }
      }
    }
    // A run lying slant across all three axes is thin or not by how far its
    // points stand off the line between its two ends, not by its box (a long
    // wire sags: a fiftieth or so of its length).
    const pts = new Map();
    for (let t = 0; t < nf; t++) {
      const r = find(first[t]), p = parts.get(r);
      if (p.n > RIG.faces) continue;
      let a = pts.get(r); if (!a) pts.set(r, a = []);
      for (let k = 0; k < 3; k++) { const v = T[t * 3 + k]; a.push([P[v * 3], P[v * 3 + 1], P[v * 3 + 2]]); }
    }
    const across = (a) => {
      const d2 = (u, v) => (u[0] - v[0]) ** 2 + (u[1] - v[1]) ** 2 + (u[2] - v[2]) ** 2;
      let A = a[0]; for (const q of a) if (d2(q, a[0]) > d2(A, a[0])) A = q;
      let B = A; for (const q of a) if (d2(q, A) > d2(B, A)) B = q;
      const L = Math.sqrt(d2(A, B)) || 1e-9, u = [(B[0] - A[0]) / L, (B[1] - A[1]) / L, (B[2] - A[2]) / L];
      let w = 0;
      for (const q of a) {
        const d = [q[0] - A[0], q[1] - A[1], q[2] - A[2]], s = d[0] * u[0] + d[1] * u[1] + d[2] * u[2];
        w = Math.max(w, Math.hypot(d[0] - u[0] * s, d[1] - u[1] * s, d[2] - u[2] * s));
      }
      return w;
    };
    const wire = new Set();
    for (const [r, p] of parts) {
      const len = Math.hypot(p.hi[0] - p.lo[0], p.hi[1] - p.lo[1], p.hi[2] - p.lo[2]);
      const thin = Math.min(p.hi[0] - p.lo[0], p.hi[1] - p.lo[1], p.hi[2] - p.lo[2]) < 0.25 || (pts.has(r) && across(pts.get(r)) < Math.max(RIG.across, (RIG.sag ?? 0.03) * len));
      if (process.env.RIGDUMP && pts.has(r) && len > RIG.len && p.lo[1] > RIG.y) console.log(`  rig? ${p.n}t len ${len.toFixed(1)} across ${across(pts.get(r)).toFixed(3)} skin/len ${(p.area / len).toFixed(3)} y ${p.lo[1].toFixed(1)}..${p.hi[1].toFixed(1)} x ${p.lo[0].toFixed(1)}..${p.hi[0].toFixed(1)} z ${p.lo[2].toFixed(1)}..${p.hi[2].toFixed(1)}`);
      const upright = (p.hi[1] - p.lo[1]) > 0.95 * len;
      // A wire is thin all round: as much skin as a rod a hand across, not a
      // plate of deck or a sheet of plating, which are thin one way only.
      const rod = p.area < RIG.skin * len;
      // `upright`: stays standing near upright are wires too (a model whose poles are all thicker than its stays).
      // `not`: boxes where nothing is a wire (strips laid along a gun's
      // barrels, the Nagato's: as wires no mounting could take them, and
      // they stayed level as the barrels rose).
      const mid = [0, 1, 2].map((c) => (p.lo[c] + p.hi[c]) / 2);
      if (RIG.not && RIG.not.some((B) => inBox(B, ...mid))) continue;
      // `flatBelow`: a level run lower than that, shorter than `flatLen` (12 m),
      // is a yard or a rail round a platform, not rigging (with loose limits, for ships whose stays are thick).
      const flat = RIG.flatBelow && p.hi[1] - p.lo[1] < 0.3 && p.hi[1] < RIG.flatBelow && len < (RIG.flatLen ?? 12);
      if (len > RIG.len && p.n <= RIG.faces && thin && rod && p.lo[1] > RIG.y && (!upright || RIG.upright) && !flat) wire.add(r);
      if (process.env.RIGDUMP && pts.has(r) && len > RIG.len && p.lo[1] > RIG.y) console.log(`    -> ${wire.has(r) ? 'WIRE' : 'kept'} (thin ${thin}, rod ${rod}, upright ${upright})`);
    }
    // Kept on her, as her model draws it, but marked: no mounting is made of
    // a wire, and nothing is seated on one.
    let cut = 0;
    for (let t = 0; t < nf; t++) if (wire.has(find(first[t]))) { model.L[t] = WIRE; cut++; }
    console.log(`rigging: ${wire.size} wires, ${cut} faces, kept off her decks`);
    if (process.env.RIGDUMP) process.exit(0);
  }

  // ---- what floats free of her ------------------------------------------------------
  // `floaters: { gap, keep }`: a piece of the model that touches nothing of
  // hers -- a plate left hanging in the air by the export, a fitting drawn a
  // hand's breadth off the deck it belongs on -- is not part of the ship. Every
  // run of faces is tried against every other for contact (any of its points
  // within `gap` of another's faces); the runs that hang together that way
  // and reach her hull, or into the water, are her, and whatever does not is
  // taken off. Wires are left to the rigging above. `keep`: boxes whose runs
  // stay whatever they touch. FLOATERS=1 lists what is taken (below too).
  // `adrift(skip)`: the faces of every group adrift, leaving out the faces in
  // `skip` (taken off already) -- run again once her removals are made, as an
  // aerial taken off leaves the insulators and lead-ins it carried hanging.
  const adrift = (skip = null, say = 'floating', touch = false) => {
    const F = { gap: 0.12, near: 0.5, keep: [], ...(cfg.floaters || {}) };
    // `touch`: only what touches holds (standing near her does not).
    if (touch) F.near = F.gap;
    const PAD = Math.max(F.gap, F.near);
    const P = model.P, T = model.T, nf = T.length / 3;
    const id = new Map(), up = [];
    const find = (a) => { while (up[a] !== a) { up[a] = up[up[a]]; a = up[a]; } return a; };
    const node = (v, l) => {
      const k = `${l},${Math.round(P[v * 3] * 1000)},${Math.round(P[v * 3 + 1] * 1000)},${Math.round(P[v * 3 + 2] * 1000)}`;
      let i = id.get(k);
      if (i === undefined) { i = up.length; id.set(k, i); up.push(i); }
      return i;
    };
    const first = new Int32Array(nf);
    for (let t = 0; t < nf; t++) {
      const a = node(T[t * 3], model.L[t]), b = node(T[t * 3 + 1], model.L[t]), c = node(T[t * 3 + 2], model.L[t]);
      up[find(b)] = find(a); up[find(c)] = find(a);
      first[t] = a;
    }
    // Each run of faces, numbered.
    const runOf = new Int32Array(nf).fill(-1);
    const runs = [];
    {
      const ix = new Map();
      for (let t = 0; t < nf; t++) {
        if (skip && skip.has(t)) continue;
        // Wires too: a ladder's rungs hang off its rails, which the rigging
        // above took for wires -- they join what they touch, and stay, as a
        // stay does that runs to a mast. A wire that touches nothing is a
        // sliver the export left in the air, and goes.
        const r = find(first[t]);
        let i = ix.get(r);
        if (i === undefined) { i = runs.length; ix.set(r, i); runs.push({ tris: [], lo: [Infinity, Infinity, Infinity], hi: [-Infinity, -Infinity, -Infinity], node: model.L[t] }); }
        runOf[t] = i;
        const q = runs[i];
        q.tris.push(t);
        for (let k = 0; k < 3; k++) { const v = T[t * 3 + k]; for (let c = 0; c < 3; c++) { q.lo[c] = Math.min(q.lo[c], P[v * 3 + c]); q.hi[c] = Math.max(q.hi[c], P[v * 3 + c]); } }
      }
    }
    // Every face in the cells of a grid it reaches into.
    const CELL = 1.0;
    const grid = new Map();
    const ck = (i, j, k) => (i + 2048) * 16777216 + (j + 2048) * 4096 + (k + 2048);
    for (let t = 0; t < nf; t++) {
      if (runOf[t] < 0) continue;
      let x0 = Infinity, x1 = -Infinity, y0 = Infinity, y1 = -Infinity, z0 = Infinity, z1 = -Infinity;
      for (let k = 0; k < 3; k++) {
        const v = T[t * 3 + k] * 3;
        x0 = Math.min(x0, P[v]); x1 = Math.max(x1, P[v]); y0 = Math.min(y0, P[v + 1]); y1 = Math.max(y1, P[v + 1]); z0 = Math.min(z0, P[v + 2]); z1 = Math.max(z1, P[v + 2]);
      }
      for (let i = Math.floor((x0 - PAD) / CELL); i <= Math.floor((x1 + PAD) / CELL); i++)
        for (let j = Math.floor((y0 - PAD) / CELL); j <= Math.floor((y1 + PAD) / CELL); j++)
          for (let k = Math.floor((z0 - PAD) / CELL); k <= Math.floor((z1 + PAD) / CELL); k++) {
            const key = ck(i, j, k);
            let a = grid.get(key);
            if (!a) grid.set(key, a = []);
            a.push(t);
          }
    }
    // The square of how far a point is from a face (Ericson, Real-Time Collision Detection 5.1.5).
    const dist2 = (px, py, pz, t) => {
      const a = T[t * 3] * 3, b = T[t * 3 + 1] * 3, c = T[t * 3 + 2] * 3;
      const ax = P[a], ay = P[a + 1], az = P[a + 2];
      const abx = P[b] - ax, aby = P[b + 1] - ay, abz = P[b + 2] - az;
      const acx = P[c] - ax, acy = P[c + 1] - ay, acz = P[c + 2] - az;
      const apx = px - ax, apy = py - ay, apz = pz - az;
      const d1 = abx * apx + aby * apy + abz * apz, d2 = acx * apx + acy * apy + acz * apz;
      const at = (u, v) => { const qx = ax + abx * u + acx * v - px, qy = ay + aby * u + acy * v - py, qz = az + abz * u + acz * v - pz; return qx * qx + qy * qy + qz * qz; };
      if (d1 <= 0 && d2 <= 0) return at(0, 0);
      const bpx = px - P[b], bpy = py - P[b + 1], bpz = pz - P[b + 2];
      const d3 = abx * bpx + aby * bpy + abz * bpz, d4 = acx * bpx + acy * bpy + acz * bpz;
      if (d3 >= 0 && d4 <= d3) return at(1, 0);
      const vc = d1 * d4 - d3 * d2;
      if (vc <= 0 && d1 >= 0 && d3 <= 0) return at(d1 / (d1 - d3), 0);
      const cpx = px - P[c], cpy = py - P[c + 1], cpz = pz - P[c + 2];
      const d5 = abx * cpx + aby * cpy + abz * cpz, d6 = acx * cpx + acy * cpy + acz * cpz;
      if (d6 >= 0 && d5 <= d6) return at(0, 1);
      const vb = d5 * d2 - d1 * d6;
      if (vb <= 0 && d2 >= 0 && d6 <= 0) return at(0, d2 / (d2 - d6));
      const va = d3 * d6 - d5 * d4;
      if (va <= 0 && d4 - d3 >= 0 && d5 - d6 >= 0) { const w = (d4 - d3) / ((d4 - d3) + (d5 - d6)); return at(1 - w, w); }
      const den = 1 / (va + vb + vc);
      return at(vb * den, vc * den);
    };
    // Runs that touch, joined.
    const rup = runs.map((_, i) => i);
    const rfind = (a) => { while (rup[a] !== a) { rup[a] = rup[rup[a]]; a = rup[a]; } return a; };
    const g2 = F.gap * F.gap;
    for (let ri = 0; ri < runs.length; ri++) {
      const verts = new Set();
      for (const t of runs[ri].tris) for (let k = 0; k < 3; k++) verts.add(T[t * 3 + k]);
      const tried = new Set();
      for (const v of verts) {
        const px = P[v * 3], py = P[v * 3 + 1], pz = P[v * 3 + 2];
        const cell = grid.get(ck(Math.floor(px / CELL), Math.floor(py / CELL), Math.floor(pz / CELL)));
        if (!cell) continue;
        for (const t of cell) {
          const rj = runOf[t];
          if (rj === ri || tried.has(rj) || rfind(rj) === rfind(ri)) continue;
          if (dist2(px, py, pz, t) <= g2) { rup[rfind(rj)] = rfind(ri); tried.add(rj); }
        }
      }
    }
    // Her: whatever hangs together with her hull or reaches into the water.
    const anchored = new Set();
    // Once her flight deck is taken up for carrier.js's own (run again, with
    // `skip`), what stood on it -- a mounting, a gallery, a boat on chocks --
    // touches nothing of hers; it stands on the deck laid at the same height,
    // so a run whose foot is within `near` of her deck, inside its outline,
    // is anchored.
    const onFlightDeck = (q) => {
      if (!skip || !DECK_AT || !DECK) return false;
      const mz = (q.lo[2] + q.hi[2]) / 2, mx = (q.lo[0] + q.hi[0]) / 2;
      if (Math.abs(q.lo[1] - DECK_AT(mz)) > F.near) return false;
      const i = Math.round((mz - DECK.z0) / DECK.dz), out = (mx > 0 ? DECK.port : DECK.stbd)[i];
      return out > 0 && Math.abs(mx) < out + F.near;
    };
    runs.forEach((q, i) => {
      if ((cfg.hull && cfg.hull.includes(q.node)) || q.lo[1] < -0.5 || onFlightDeck(q) || F.keep.some((b) => inBox(b, (q.lo[0] + q.hi[0]) / 2, (q.lo[1] + q.hi[1]) / 2, (q.lo[2] + q.hi[2]) / 2))) anchored.add(rfind(i));
    });
    // A group that touches nothing of hers but stands within `near` of her --
    // the plate across a turret's face that its barrels pass through, a fuze
    // setter a hand off its gun -- is a detail drawn standing off, and is
    // hers: only what is adrift, clear of her all round, goes.
    {
      const n2 = F.near * F.near;
      const groups = new Map();
      runs.forEach((q, i) => { const r = rfind(i); if (!anchored.has(r)) { if (!groups.has(r)) groups.set(r, []); groups.get(r).push(i); } });
      // With `noWires`, once her rigging is off, a small group (an insulator,
      // a block) touching nothing is what the rigging held: standing near
      // her does not keep it.
      // Aloft only (over `above`, 15 m): low down, a fitting a hand off her deck is hers.
      const bare = skip && cfg.noWires ? (cfg.noWires.small ?? 300) : 0, aloft = (cfg.noWires && cfg.noWires.above) ?? 15;
      for (const [r, members] of groups) {
        if (bare && members.reduce((s, ri) => s + runs[ri].tris.length, 0) < bare && members.every((ri) => runs[ri].lo[1] > aloft)) continue;
        let near = false;
        for (const ri of members) {
          for (const t0 of runs[ri].tris) {
            for (let k = 0; k < 3 && !near; k++) {
              const v = T[t0 * 3 + k];
              const px = P[v * 3], py = P[v * 3 + 1], pz = P[v * 3 + 2];
              const cell = grid.get(ck(Math.floor(px / CELL), Math.floor(py / CELL), Math.floor(pz / CELL)));
              if (!cell) continue;
              for (const t of cell) if (anchored.has(rfind(runOf[t])) && dist2(px, py, pz, t) <= n2) { near = true; break; }
            }
            if (near) break;
          }
          if (near) break;
        }
        if (near) anchored.add(r);
      }
    }
    // ADRIFTBOX='{"x":[..],"y":[..],"z":[..]}': list every run kept in that box, and why it is kept.
    if (process.env.ADRIFTBOX && skip) {
      const B = JSON.parse(process.env.ADRIFTBOX);
      runs.forEach((q, i) => {
        const mid = [0, 1, 2].map((c) => (q.lo[c] + q.hi[c]) / 2);
        if (!inBox(B, ...mid) || !anchored.has(rfind(i))) return;
        let n = 0; runs.forEach((_, j) => { if (rfind(j) === rfind(i)) n++; });
        console.log(`  kept run ${i}: ${q.tris.length}t node ${q.node} group of ${n} runs x ${q.lo[0].toFixed(2)}..${q.hi[0].toFixed(2)} y ${q.lo[1].toFixed(2)}..${q.hi[1].toFixed(2)} z ${q.lo[2].toFixed(2)}..${q.hi[2].toFixed(2)}`);
      });
    }
    const loose = new Map();
    runs.forEach((q, i) => {
      const r = rfind(i);
      if (anchored.has(r)) return;
      let g = loose.get(r);
      if (!g) loose.set(r, g = { n: 0, runs: 0, lo: [Infinity, Infinity, Infinity], hi: [-Infinity, -Infinity, -Infinity], nodes: new Set(), tris: [] });
      g.n += q.tris.length; g.runs++; g.nodes.add(q.node); g.tris.push(...q.tris);
      for (let c = 0; c < 3; c++) { g.lo[c] = Math.min(g.lo[c], q.lo[c]); g.hi[c] = Math.max(g.hi[c], q.hi[c]); }
    });
    // FLOATDUMP=file: every loose run's faces, so a barrel that went with them can be put back (build/put-back.mjs).
    if (say && process.env.FLOATDUMP) appendFileSync(process.env.FLOATDUMP, runs.filter((_, i) => !anchored.has(rfind(i))).map((q) => JSON.stringify({ script: process.argv[1].split('/').pop(), pass: say, node: q.node, lo: q.lo, hi: q.hi, f: q.tris.map((t) => [0, 1, 2].map((k) => { const v = T[t * 3 + k] * 3; return [P[v], P[v + 1], P[v + 2]].map((x) => +x.toFixed(4)); })) }) + '\n').join(''));
    if (say) for (const g of loose.values()) console.log(`  ${say}: ${g.n}t in ${g.runs} runs, nodes ${[...g.nodes].join('/')} x ${g.lo[0].toFixed(2)}..${g.hi[0].toFixed(2)} y ${g.lo[1].toFixed(2)}..${g.hi[1].toFixed(2)} z ${g.lo[2].toFixed(2)}..${g.hi[2].toFixed(2)}`);
    const out = new Set();
    for (let t = 0; t < nf; t++) if (runOf[t] >= 0 && loose.has(rfind(runOf[t]))) out.add(t);
    return { faces: out, pieces: loose.size, groups: [...loose.values()] };
  };
  if (cfg.floaters || process.env.FLOATERS) {
    const { faces: lost, pieces } = adrift();
    const T = model.T, nf = T.length / 3;
    const T2 = [], O2 = [], G2 = [], L2 = [], M2 = [];
    let gone = 0;
    for (let t = 0; t < nf; t++) {
      if (lost.has(t)) { gone++; continue; }
      T2.push(T[t * 3], T[t * 3 + 1], T[t * 3 + 2]); G2.push(model.G[t]); O2.push(model.O[t]); L2.push(model.L[t]); M2.push(model.M[t]);
    }
    model.T = T2; model.O = O2; model.G = G2; model.L = L2; model.M = M2;
    console.log(`floaters: ${pieces} pieces, ${gone} faces, taken off her`);
  }

  // ---- her flight deck (a carrier) --------------------------------------------------
  // The model's flight deck is flat plates over the top of her: everything of
  // them at the height of her deck comes off and its outline is kept -- how
  // far out each way it runs at every half metre of her length -- and
  // carrier.js lays her runway afresh over it, her lift wells cut through it.
  // Whatever stands on it or lies in it, inboard of a band along its edge and
  // outside her island, is carved off: her runway is clear end to end.
  let DECK = null;
  let DECK_AT = () => (DECK ? DECK.y : 0);
  if (cfg.carrier) {
    const C = cfg.carrier;
    const P = model.P, T = model.T, nf = T.length / 3;
    const nrm = (t) => {
      const a = T[t * 3] * 3, b = T[t * 3 + 1] * 3, c = T[t * 3 + 2] * 3;
      const ux = P[b] - P[a], uy = P[b + 1] - P[a + 1], uz = P[b + 2] - P[a + 2];
      const vx = P[c] - P[a], vy = P[c + 1] - P[a + 1], vz = P[c + 2] - P[a + 2];
      const n = [uy * vz - uz * vy, uz * vx - ux * vz, ux * vy - uy * vx];
      const l = Math.hypot(...n);
      return [n[0] / (l || 1), n[1] / (l || 1), n[2] / (l || 1), l / 2];
    };
    // Its height: where the most of her area that looks at the sky is.
    const hist = new Map();
    for (let t = 0; t < nf; t++) {
      const [, ny, , area] = nrm(t);
      if (Math.abs(ny) < 0.98) continue;
      const y = (P[T[t * 3] * 3 + 1] + P[T[t * 3 + 1] * 3 + 1] + P[T[t * 3 + 2] * 3 + 1]) / 3;
      if (y < (C.minY ?? 8)) continue;
      const k = Math.round(y * 20);
      hist.set(k, (hist.get(k) || 0) + area);
    }
    let FD = 0, best = 0;
    for (const [k, a] of hist) if (a > best) { best = a; FD = k / 20; }
    const ISL = C.island;
    const inIsland = (x, z) => x > ISL.x0 && x < ISL.x1 && z > ISL.z0 && z < ISL.z1;
    // `profile`: a flight deck that is not all at one height -- one carried
    // out over her stern and sloping down to it -- as [z, y] pairs from aft
    // forward, her height between them taken straight; past either end, the
    // height at that end. Her plates are found along it, and carved and laid
    // over at it.
    const PRO = C.profile || null;
    const deckAt = (z) => {
      if (!PRO) return FD;
      if (z <= PRO[0][0]) return PRO[0][1];
      for (let i = 1; i < PRO.length; i++) {
        if (z <= PRO[i][0]) return PRO[i - 1][1] + ((PRO[i][1] - PRO[i - 1][1]) * (z - PRO[i - 1][0])) / (PRO[i][0] - PRO[i - 1][0]);
      }
      return PRO[PRO.length - 1][1];
    };
    if (PRO) FD = Math.max(...PRO.map((q) => q[1]));
    const onDeck = new Set();
    for (let t = 0; t < nf; t++) {
      const off = [0, 1, 2].map((k) => { const v = T[t * 3 + k] * 3; return P[v + 1] - deckAt(P[v + 2]); });
      // `tol`: how far off her profile a plate of her flight deck may lie.
      const TOL = C.tol ?? 0.08;
      if (Math.min(...off) < -TOL || Math.max(...off) > TOL) continue;
      if (Math.abs(nrm(t)[1]) < 0.9) continue;
      // `half`: no plate further out than this off her centreline is her
      // flight deck -- the Ryujo's wireless masts, hinged down level with it
      // and reaching far out over her side, are not.
      // `only`: the nodes her flight deck's plates are drawn in, where the model says
      // which those are (one made for the game): nothing else at its height is
      // taken for it, and nothing is carved off it.
      if (C.only && !C.only.has(model.L[t])) continue;
      if (C.half && [0, 1, 2].some((k) => Math.abs(P[T[t * 3 + k] * 3]) > C.half)) continue;
      onDeck.add(t);
    }
    if (!PRO) {
      FD = 0;
      for (const t of onDeck) for (let k = 0; k < 3; k++) FD = Math.max(FD, P[T[t * 3 + k] * 3 + 1]);
    }
    const PLAN = { z0: -Math.ceil(LOA / 2 + 2), dz: 0.5 };
    PLAN.nz = Math.ceil((-PLAN.z0 * 2) / PLAN.dz) + 1;
    const plan = { ...PLAN, port: new Float32Array(PLAN.nz), stbd: new Float32Array(PLAN.nz) };
    for (const t of onDeck) {
      const pts = [0, 1, 2].map((k) => { const v = T[t * 3 + k] * 3; return [P[v], P[v + 1], P[v + 2]]; });
      const zs = pts.map((q) => q[2]);
      const k0 = Math.ceil((Math.min(...zs) - PLAN.z0) / PLAN.dz), k1 = Math.floor((Math.max(...zs) - PLAN.z0) / PLAN.dz);
      for (let k = Math.max(0, k0); k <= Math.min(PLAN.nz - 1, k1); k++) {
        const z = PLAN.z0 + k * PLAN.dz;
        for (let e = 0; e < 3; e++) {
          const a = pts[e], b = pts[(e + 1) % 3];
          if ((a[2] - z) * (b[2] - z) > 0 || a[2] === b[2]) continue;
          const x = a[0] + (b[0] - a[0]) * ((z - a[2]) / (b[2] - a[2]));
          plan.port[k] = Math.max(plan.port[k], x);
          plan.stbd[k] = Math.max(plan.stbd[k], -x);
        }
      }
    }
    // A plate drawn short of her centreline on one side leaves a station
    // reading no deck that side: it is filled from the stations round it.
    for (const side of ['port', 'stbd']) {
      const a = plan[side];
      for (let k = 1; k < a.length - 1; k++) {
        if (a[k] > 0.5) continue;
        let lo = k - 1, hi = k + 1;
        while (hi < a.length && a[hi] <= 0.5) hi++;
        if (lo >= 0 && hi < a.length && a[lo] > 0.5 && hi - lo < 12) for (let q = k; q < hi; q++) a[q] = a[lo] + ((a[hi] - a[lo]) * (q - lo)) / (hi - lo);
        k = hi;
      }
    }
    // A deck drawn in a few large plates -- cambered, sloping off at her bow --
    // is not all found flat at one height: her description gives the least
    // her runway runs out to either side (`outline(z)`, metres off her
    // centreline; it is asked for each side, `outline(z, 'port' | 'stbd')`),
    // and her plan is never narrower than that.
    if (C.outline) {
      for (let k = 0; k < plan.nz; k++) {
        for (const side of ['port', 'stbd']) {
          const h = C.outline(plan.z0 + k * plan.dz, side);
          if (h > 0) plan[side][k] = Math.max(plan[side][k], h);
        }
      }
    }
    const planAt = (side, z) => { const k = Math.round((z - plan.z0) / plan.dz); return k < 0 || k >= plan.nz ? 0 : plan[side][k]; };
    let FD_AFT = 0, FD_FWD = 0;
    for (let k = 0; k < plan.nz; k++) if (plan.port[k] > 0.5 && plan.stbd[k] > 0.5) { FD_AFT = plan.z0 + k * plan.dz; break; }
    for (let k = plan.nz - 1; k >= 0; k--) if (plan.port[k] > 0.5 && plan.stbd[k] > 0.5) { FD_FWD = plan.z0 + k * plan.dz; break; }
    // Abreast her island her runway stops at its face -- to starboard, or to
    // port for an island on her port side (`island.port`, the Akagi's), its
    // `face` then the least x of it.
    {
      const SIDE = ISL.port ? -1 : 1;
      const face = new Float32Array(plan.nz).fill(99);
      // `snug`: her runway runs right up to her island's walls -- read off
      // what stands on her deck (her walls' feet, FD + 0.15 to FD + 2.5),
      // not off a yard or bracket hung out over it higher up, by points
      // that are themselves inside her face, a metre either way. Read the
      // old way, a bracket 4 m up stopped the Enterprise's runway a metre
      // short of her island for twelve metres, and the deck under it, taken
      // up with her flight deck, left a slot down to her gallery.
      const SN = ISL.snug, Y0 = SN ? 0.15 : 0.8, Y1 = SN ? 2.5 : 6;
      for (let t = 0; t < nf; t++) {
        const v = [0, 1, 2].map((k) => T[t * 3 + k] * 3);
        const cx = (P[v[0]] + P[v[1]] + P[v[2]]) / 3, cy = (P[v[0] + 1] + P[v[1] + 1] + P[v[2] + 1]) / 3, cz = (P[v[0] + 2] + P[v[1] + 2] + P[v[2] + 2]) / 3;
        if (!inIsland(cx, cz) || SIDE * cx > SIDE * ISL.face || cy < FD + Y0 || cy > FD + Y1) continue;
        for (const q of v) {
          if (SN && SIDE * P[q] > SIDE * ISL.face) continue;
          const kk = Math.round((P[q + 2] - plan.z0) / plan.dz);
          if (kk >= 0 && kk < plan.nz) face[kk] = Math.min(face[kk], -SIDE * P[q]);
        }
      }
      for (let k = 0; k < plan.nz; k++) {
        const z = plan.z0 + k * plan.dz;
        if (z <= ISL.z0 + 1 || z >= ISL.z1 - 1) continue;
        let f = 99;
        const W = SN ? 2 : 12;
        for (let d = -W; d <= W; d++) if (k + d >= 0 && k + d < plan.nz) f = Math.min(f, face[k + d]);
        const edge = ISL.port ? plan.port : plan.stbd;
        if (f < edge[k]) edge[k] = Math.max(f - 0.05, 4);
      }
    }
    const BAND = 0.6;
    const GUN_NODES = new Set(Object.values(cfg.kinds || {}).flatMap((k) => (k.auto && autoNodes(k.auto)) || []));
    const T2 = [], O2 = [], G2 = [], L2 = [], M2 = [];
    let gone = 0;
    for (let t = 0; t < nf; t++) {
      const v = [0, 1, 2].map((k) => T[t * 3 + k] * 3);
      const cx = (P[v[0]] + P[v[1]] + P[v[2]]) / 3, cy = (P[v[0] + 1] + P[v[1] + 1] + P[v[2] + 1]) / 3, cz = (P[v[0] + 2] + P[v[1] + 2] + P[v[2] + 2]) / 3;
      // Never her guns: a mounting stood on a sponson flush with her flight
      // deck is inside its outline, and is hers to keep.
      if (GUN_NODES.has(model.L[t])) { T2.push(T[t * 3], T[t * 3 + 1], T[t * 3 + 2]); G2.push(model.G[t]); O2.push(model.O[t]); L2.push(model.L[t]); M2.push(model.M[t]); continue; }
      let carve = onDeck.has(t);
      if (!carve && !C.only && !inIsland(cx, cz) && cz > FD_AFT - 0.5 && cz < FD_FWD + 0.5 && cy > deckAt(cz) - 0.35) {
        const out = cx > 0 ? planAt('port', cz) : planAt('stbd', cz);
        carve = out > BAND && Math.abs(cx) < out - BAND;
      }
      if (carve) { gone++; continue; }
      T2.push(T[t * 3], T[t * 3 + 1], T[t * 3 + 2]); G2.push(model.G[t]); O2.push(model.O[t]); L2.push(model.L[t]); M2.push(model.M[t]);
    }
    model.T = T2; model.O = O2; model.G = G2; model.L = L2; model.M = M2;
    const round = (a) => Array.from(a, (v) => +v.toFixed(2));
    DECK = { y: +FD.toFixed(3), flat: { aft: FD_AFT, fwd: FD_FWD }, drop: { aft: 0, fwd: 0 }, z0: plan.z0, dz: plan.dz, nz: plan.nz, port: round(plan.port), stbd: round(plan.stbd),
      ...(PRO ? { profile: PRO.map(([z, y]) => [z, +y.toFixed(3)]) } : {}) };
    DECK_AT = deckAt;
    console.log(`flight deck: ${FD.toFixed(2)} m, ${FD_AFT} to ${FD_FWD}; ${onDeck.size} plates taken up, ${gone} faces carved off her runway;`,
      [-0.4, -0.2, 0, 0.2, 0.4].map((f) => `${(f * LOA).toFixed(0)}:${planAt('stbd', f * LOA).toFixed(1)}|${planAt('port', f * LOA).toFixed(1)}`).join(' '));
  }

  if (process.env.FACES) {
    // FACES=node: that piece's faces, their middles, by the metre along her.
    const n = +process.env.FACES, by = new Map();
    for (let t = 0; t < model.T.length / 3; t++) {
      if (model.L[t] !== n) continue;
      const v = [0, 1, 2].map((k) => model.T[t * 3 + k] * 3);
      const c = [0, 1, 2].map((k) => (model.P[v[0] + k] + model.P[v[1] + k] + model.P[v[2] + k]) / 3);
      const z = Math.round(c[2] / 2) * 2;
      if (!by.has(z)) by.set(z, []);
      by.get(z).push(c.map((q) => q.toFixed(1)).join(','));
    }
    for (const [z, l] of [...by].sort((a, b) => a[0] - b[0])) console.log(z, l.length, [...new Set(l)].slice(0, 6).join(' | '));
    process.exit(0);
  }
  if (process.env.LIST) {
    const by = new Map();
    for (let t = 0; t < model.T.length / 3; t++) {
      const n = model.L[t];
      let b = by.get(n);
      if (!b) by.set(n, b = { n: 0, m: new Set(), lo: [Infinity, Infinity, Infinity], hi: [-Infinity, -Infinity, -Infinity] });
      b.n++; b.m.add(model.M[t]);
      for (let k = 0; k < 3; k++) { const v = model.T[t * 3 + k]; for (let c = 0; c < 3; c++) { b.lo[c] = Math.min(b.lo[c], model.P[v * 3 + c]); b.hi[c] = Math.max(b.hi[c], model.P[v * 3 + c]); } }
    }
    for (const [n, b] of [...by].sort((a, c) => (c[1].lo[2] + c[1].hi[2]) - (a[1].lo[2] + a[1].hi[2]))) {
      console.log(`${n} ${j.nodes[n]?.name ?? "wire"} ${b.n}t mat ${[...b.m].join('/')} x ${b.lo[0].toFixed(1)}..${b.hi[0].toFixed(1)} y ${b.lo[1].toFixed(1)}..${b.hi[1].toFixed(1)} z ${b.lo[2].toFixed(1)}..${b.hi[2].toFixed(1)}`);
    }
    process.exit(0);
  }

  // ---- her runs of faces -----------------------------------------------------------
  // Every run of faces that hang together, within a piece of the model: what
  // a mounting is made of.
  const parts = (() => {
    const P = model.P, T = model.T;
    const id = new Map(), up = [];
    const find = (a) => { while (up[a] !== a) { up[a] = up[up[a]]; a = up[a]; } return a; };
    const node = (v, l) => {
      const k = `${l},${Math.round(P[v * 3] * 1000)},${Math.round(P[v * 3 + 1] * 1000)},${Math.round(P[v * 3 + 2] * 1000)}`;
      let i = id.get(k);
      if (i === undefined) { i = up.length; id.set(k, i); up.push(i); }
      return i;
    };
    const nf = T.length / 3;
    const first = new Int32Array(nf);
    for (let t = 0; t < nf; t++) {
      const a = node(T[t * 3], model.L[t]), b = node(T[t * 3 + 1], model.L[t]), c = node(T[t * 3 + 2], model.L[t]);
      up[find(b)] = find(a); up[find(c)] = find(a);
      first[t] = a;
    }
    const byRoot = new Map();
    const list = [];
    for (let t = 0; t < nf; t++) {
      if (model.L[t] === WIRE) continue;
      const r = find(first[t]);
      let p = byRoot.get(r);
      if (!p) { p = { tris: [], node: model.L[t], lo: [Infinity, Infinity, Infinity], hi: [-Infinity, -Infinity, -Infinity] }; byRoot.set(r, p); list.push(p); }
      p.tris.push(t);
      for (let k = 0; k < 3; k++) {
        const v = T[t * 3 + k];
        for (let c = 0; c < 3; c++) { p.lo[c] = Math.min(p.lo[c], P[v * 3 + c]); p.hi[c] = Math.max(p.hi[c], P[v * 3 + c]); }
      }
    }
    for (const p of list) p.mid = [0, 1, 2].map((c) => (p.lo[c] + p.hi[c]) / 2);
    return list;
  })();

  // RUNS=metres: every run of faces at least that long one way and thin the
  // others (a pole, a boom, a rail), with its piece and its two ends.
  if (process.env.RUNS) {
    const min = +process.env.RUNS;
    for (const p of parts) {
      const ext = [0, 1, 2].map((c) => p.hi[c] - p.lo[c]);
      const sorted = [...ext].sort((a, b) => b - a);
      // Thin along its own line, at whatever slope: few faces for its length.
      const diag = Math.hypot(...ext);
      if (diag < min || (sorted[1] > 2.5 && p.tris.length > diag * 4)) continue;
      console.log(`${j.nodes[p.node]?.name} ${p.tris.length}t x ${p.lo[0].toFixed(2)}..${p.hi[0].toFixed(2)} y ${p.lo[1].toFixed(2)}..${p.hi[1].toFixed(2)} z ${p.lo[2].toFixed(2)}..${p.hi[2].toFixed(2)}`);
    }
    process.exit(0);
  }

  // CLUSTERS=1: the runs of faces off her hull, gathered where they stand
  // within a hand of each other, and listed with their boxes -- what her
  // mountings' boxes are drawn round. CLUSTERS_Y: only what stands over it.
  if (process.env.CLUSTERS) {
    const gap = +(process.env.CLUSTERS_GAP || 0.15);
    const big = +(process.env.CLUSTERS_BIG || LOA * 0.12);
    const yMin = +(process.env.CLUSTERS_Y ?? -99);
    let cl = parts.filter((p) => Math.max(p.hi[0] - p.lo[0], p.hi[1] - p.lo[1], p.hi[2] - p.lo[2]) < +(process.env.CLUSTERS_PART || big) && p.lo[1] > yMin && !(cfg.hull || []).includes(p.node))
      .map((p) => ({ n: p.tris.length, lo: [...p.lo], hi: [...p.hi], nodes: new Set([p.node]) }));
    const near = (A, B) => [0, 1, 2].every((c) => A.lo[c] - gap <= B.hi[c] && B.lo[c] - gap <= A.hi[c]);
    for (let merged = true; merged;) {
      merged = false;
      for (let a = 0; a < cl.length; a++) {
        for (let b = a + 1; b < cl.length; b++) {
          if (!near(cl[a], cl[b])) continue;
          const A = cl[a], B = cl[b];
          A.n += B.n; for (const nn of B.nodes) A.nodes.add(nn);
          for (let c = 0; c < 3; c++) { A.lo[c] = Math.min(A.lo[c], B.lo[c]); A.hi[c] = Math.max(A.hi[c], B.hi[c]); }
          cl.splice(b, 1); b--; merged = true;
        }
      }
    }
    cl = cl.filter((c) => c.n >= +(process.env.CLUSTERS_MIN || 40) && Math.max(c.hi[0] - c.lo[0], c.hi[2] - c.lo[2]) < big);
    cl.sort((a, b) => b.hi[2] + b.lo[2] - a.hi[2] - a.lo[2]);
    for (const c of cl) console.log(`${c.n}t nodes ${[...c.nodes].join('/')} x ${c.lo[0].toFixed(2)}..${c.hi[0].toFixed(2)} y ${c.lo[1].toFixed(2)}..${c.hi[1].toFixed(2)} z ${c.lo[2].toFixed(2)}..${c.hi[2].toFixed(2)}  (${(c.hi[0] - c.lo[0]).toFixed(1)}x${(c.hi[1] - c.lo[1]).toFixed(1)}x${(c.hi[2] - c.lo[2]).toFixed(1)})`);
    process.exit(0);
  }

  // PARTS_AT=x0,x1,y0,y1,z0,z1: every run of faces whose middle is in that box.
  if (process.env.PARTS_AT) {
    const [a, b, c, d, e, f] = process.env.PARTS_AT.split(',').map(Number);
    for (const p of parts) {
      if (process.env.PARTS_TOUCH ? !(p.lo[0] <= b && p.hi[0] >= a && p.lo[1] <= d && p.hi[1] >= c && p.lo[2] <= f && p.hi[2] >= e)
        : !inBox({ x: [a, b], y: [c, d], z: [e, f] }, ...p.mid)) continue;
      console.log(`node ${p.node} ${p.tris.length}t x ${p.lo[0].toFixed(2)}..${p.hi[0].toFixed(2)} y ${p.lo[1].toFixed(2)}..${p.hi[1].toFixed(2)} z ${p.lo[2].toFixed(2)}..${p.hi[2].toFixed(2)}`);
    }
    process.exit(0);
  }

  // ---- her shell -------------------------------------------------------------------
  const nTri0 = model.T.length / 3;
  const HULL_PIECES = new Set(cfg.hull || []);
  if (!cfg.hull) {
    // Every piece that reaches a metre under her waterline and runs a third of her length.
    const ext = new Map();
    for (let t = 0; t < nTri0; t++) {
      const l = model.L[t];
      let e = ext.get(l);
      if (!e) ext.set(l, e = [Infinity, Infinity, -Infinity]);
      for (let k = 0; k < 3; k++) {
        const v = model.T[t * 3 + k];
        e[0] = Math.min(e[0], model.P[v * 3 + 1]); e[1] = Math.min(e[1], model.P[v * 3 + 2]); e[2] = Math.max(e[2], model.P[v * 3 + 2]);
      }
    }
    for (const [l, e] of ext) if (e[0] < -1 && e[2] - e[1] > LOA * 0.08) HULL_PIECES.add(l);
  }
  console.log('hull pieces:', [...HULL_PIECES].join(','));
  // Her hull on her centreline: the middle of her plating at her waterline,
  // over the middle half of her length, should be x = 0. A model centred on
  // everything it draws -- a boom or a crane out over one side -- is not, and
  // is said so here, for `shiftX` to put right (by the amount given).
  {
    let x0 = Infinity, x1 = -Infinity;
    for (let t = 0; t < model.T.length / 3; t++) {
      if (!HULL_PIECES.has(model.L[t])) continue;
      for (let k = 0; k < 3; k++) {
        const v = model.T[t * 3 + k] * 3;
        if (Math.abs(model.P[v + 1]) > 1 || Math.abs(model.P[v + 2]) > LOA / 4) continue;
        x0 = Math.min(x0, model.P[v]); x1 = Math.max(x1, model.P[v]);
      }
    }
    const off = (x0 + x1) / 2;
    // CENTRE=1: the same, station by station, to tell a model set off to one
    // side from one turned a little about her middle.
    if (process.env.CENTRE) for (let z = -LOA / 2 + 10; z < LOA / 2 - 5; z += 10) {
      let a = Infinity, b = -Infinity;
      for (let t = 0; t < model.T.length / 3; t++) {
        if (!HULL_PIECES.has(model.L[t])) continue;
        for (let k = 0; k < 3; k++) {
          const v = model.T[t * 3 + k] * 3;
          if (Math.abs(model.P[v + 1] - +(process.env.CENTRE_Y || 0)) > 1 || Math.abs(model.P[v + 2] - z) > 2) continue;
          a = Math.min(a, model.P[v]); b = Math.max(b, model.P[v]);
        }
      }
      console.log(`  centre at z ${z.toFixed(0)}: ${((a + b) / 2).toFixed(2)} (${a.toFixed(2)}..${b.toFixed(2)})`);
    }
    if (Number.isFinite(off) && Math.abs(off) > 0.08) console.log(`OFF CENTRE: her hull's middle at her waterline is ${off.toFixed(2)} m across; shiftX ${((cfg.shiftX || 0) + off).toFixed(2)} puts her on it`);
  }
  // BYNODE=1: each piece of the model's runs of faces, gathered where they
  // stand within BYNODE_GAP of each other -- but only with runs of the same
  // piece -- and counted by size: the model draws a kind of gun to a piece, so
  // its mountings show up as a row of clusters alike.
  // PROBE='{"x":[..],"y":[..],"z":[..]}': every run of faces standing in the
  // box, its piece and its extent, to find what a mounting is drawn as.
  if (process.env.PROBE) {
    const B = JSON.parse(process.env.PROBE);
    // PROBE_PTS=1: every face reaching into the box instead, its piece and
    // its corners, to see how two pieces meet (or don't) at a seam.
    if (process.env.PROBE_PTS) {
      const span = (c) => B[['x', 'y', 'z'][c]] || [-1e9, 1e9];
      for (let t = 0; t < model.T.length / 3; t++) {
        const v = [0, 1, 2].map((k) => model.T[t * 3 + k] * 3);
        const lo = [0, 1, 2].map((c) => Math.min(...v.map((i) => model.P[i + c])));
        const hi = [0, 1, 2].map((c) => Math.max(...v.map((i) => model.P[i + c])));
        if (![0, 1, 2].every((c) => lo[c] <= span(c)[1] && hi[c] >= span(c)[0])) continue;
        console.log(`  face node ${model.L[t]} ` + v.map((i) => `(${model.P[i].toFixed(3)},${model.P[i + 1].toFixed(3)},${model.P[i + 2].toFixed(3)})`).join(' '));
      }
      process.exit(0);
    }
    for (const p of parts) {
      const hit = process.env.PROBE_ANY ? [0, 1, 2].every((c) => p.lo[c] <= (B[['x', 'y', 'z'][c]] || [-1e9, 1e9])[1] && p.hi[c] >= (B[['x', 'y', 'z'][c]] || [-1e9, 1e9])[0]) : inBox(B, ...p.mid);
      if (!hit || p.tris.length < +(process.env.PROBE_MIN || 20)) continue;
      console.log(`  run node ${p.node}${HULL_PIECES.has(p.node) ? '(hull)' : ''} ${p.tris.length}t x ${p.lo[0].toFixed(2)}..${p.hi[0].toFixed(2)} y ${p.lo[1].toFixed(2)}..${p.hi[1].toFixed(2)} z ${p.lo[2].toFixed(2)}..${p.hi[2].toFixed(2)}`);
    }
    process.exit(0);
  }
  // `innards`: take off the damage model's skeleton that War Thunder ships
  // carry inside them -- a node of plates standing right across her
  // (bulkheads), decks running most of her length low down and a plate down
  // her keel. Where she narrows at her ends its bulkheads come out through
  // her plating, as streaks down her side and across her boot topping. A node
  // is her skeleton when most of it is such plates and ten or more of them
  // stand across her. INNARDS=1 lists what is found and stops.
  const innardTris = [];
  if (cfg.innards || process.env.INNARDS) {
    const lo = [Infinity, Infinity, Infinity], hi = [-Infinity, -Infinity, -Infinity];
    for (const p of parts) for (let c = 0; c < 3; c++) { lo[c] = Math.min(lo[c], p.lo[c]); hi[c] = Math.max(hi[c], p.hi[c]); }
    const beam = hi[0] - lo[0], len = hi[2] - lo[2];
    const by = new Map(), tot = new Map();
    for (const p of parts) {
      tot.set(p.node, (tot.get(p.node) || 0) + p.tris.length);
      const d = [0, 1, 2].map((c) => p.hi[c] - p.lo[c]);
      const bulk = d[2] < 0.5 && d[0] > 0.3 * beam && d[1] > 3 && p.lo[1] < 0;
      const deck = d[1] < 0.5 && d[2] > 0.4 * len && d[0] > 0.2 * beam && p.hi[1] < 4;
      const keel = d[0] < 0.7 && d[2] > 0.6 * len && d[1] > 5 && p.lo[1] < -2;
      // `small`, `below`: in those nodes too, the plates of her compartments --
      // runs of no more than `small` faces a metre and a half or more across,
      // wholly below `below` (her deck edge), which her plating never is.
      if ((cfg.innards?.runs || []).includes(p.node) && cfg.innards.small && p.tris.length <= cfg.innards.small
        && Math.max(...d) > 1.5 && p.hi[1] < (cfg.innards.below ?? 0) && !(bulk || deck || keel)) { innardTris.push(...p.tris); continue; }
      if (!bulk && !deck && !keel) continue;
      // `runs: [node]`: a node her skeleton shares with her outside -- only its
      // bulkheads, low decks and keel plates go.
      if ((cfg.innards?.runs || []).includes(p.node)) innardTris.push(...p.tris);
      const q = by.get(p.node) || { bulk: 0, deck: 0, keel: 0, t: 0 };
      if (bulk) q.bulk++; if (deck) q.deck++; if (keel) q.keel++; q.t += p.tris.length;
      by.set(p.node, q);
    }
    const bones = [...by].filter(([node, q]) => q.bulk >= 10 && q.t >= 0.7 * tot.get(node) && !(cfg.innards?.keep || []).includes(node)).map(([node]) => node);
    for (const [node, q] of by) console.log(`  ${bones.includes(node) ? 'skeleton' : 'innards?'} node ${node}${HULL_PIECES.has(node) ? '(hull)' : ''} of ${tot.get(node)}t: ${q.bulk} bulkheads, ${q.deck} decks, ${q.keel} keel plates, ${q.t}t`);
    if (process.env.INNARDS) process.exit(0);
    cfg.removeFaces = [...(cfg.removeFaces || []), ...bones.map((node) => ({ node }))];
  }
  if (process.env.BYNODE) {
    const gap = +(process.env.BYNODE_GAP || 0.12);
    const by = new Map();
    for (const p of parts) {
      if (HULL_PIECES.has(p.node) || p.lo[1] < 3) continue;
      if (!by.has(p.node)) by.set(p.node, []);
      by.get(p.node).push({ n: p.tris.length, lo: [...p.lo], hi: [...p.hi] });
    }
    for (const [node, list] of [...by].sort((a, b) => a[0] - b[0])) {
      let cl = list;
      const near = (A, B) => [0, 1, 2].every((c) => A.lo[c] - gap <= B.hi[c] && B.lo[c] - gap <= A.hi[c]);
      for (let merged = true; merged;) {
        merged = false;
        for (let a = 0; a < cl.length; a++) for (let b = a + 1; b < cl.length; b++) {
          if (!near(cl[a], cl[b])) continue;
          const A = cl[a], B = cl[b];
          A.n += B.n;
          for (let c = 0; c < 3; c++) { A.lo[c] = Math.min(A.lo[c], B.lo[c]); A.hi[c] = Math.max(A.hi[c], B.hi[c]); }
          cl.splice(b, 1); b--; merged = true;
        }
      }
      const tot = cl.reduce((q, c) => q + c.n, 0);
      console.log(`== node ${node} (${j.nodes[node]?.name}): ${cl.length} clusters, ${tot}t`);
      if (cl.length > +(process.env.BYNODE_MAX || 400)) continue;
      cl.sort((a, b) => b.hi[2] + b.lo[2] - a.hi[2] - a.lo[2]);
      for (const c of cl) if (c.n >= +(process.env.BYNODE_MIN || 30)) console.log(`   ${c.n}t x ${c.lo[0].toFixed(2)}..${c.hi[0].toFixed(2)} y ${c.lo[1].toFixed(2)}..${c.hi[1].toFixed(2)} z ${c.lo[2].toFixed(2)}..${c.hi[2].toFixed(2)}  (${(c.hi[0] - c.lo[0]).toFixed(1)}x${(c.hi[1] - c.lo[1]).toFixed(1)}x${(c.hi[2] - c.lo[2]).toFixed(1)})`);
    }
    process.exit(0);
  }

  const WATERLINE = 0.0;
  const PAINT_LINES = cfg.paintLines || [WATERLINE];
  const HB = new Float32Array(Math.ceil(LOA) + 4);
  const HBS = [new Float32Array(HB.length), new Float32Array(HB.length)];
  // And at her paint lines alone, each side: a belt or plating piece over
  // her side there is judged by her breadth there, not by a sponson, a boom
  // or a flare higher up -- the Algerie's belt, a metre inside her breadth
  // at two metres up, kept her grey straight through her boot topping.
  const HBW = [new Float32Array(HB.length), new Float32Array(HB.length)];
  // And her breadth over her waterline, up to her highest weather deck --
  // at a flared bow her deck is far broader than her waterline: where her
  // weather deck is looked for, and how much camber it may have.
  const DB = new Float32Array(HB.length);
  const DECK_TOP = WATERLINE + Math.max(5, 0.06 * LOA);
  for (let t = 0; t < nTri0; t++) {
    if (!HULL_PIECES.has(model.L[t])) continue;
    // Along each edge, every half metre: a model that draws her side in
    // triangles tens of metres long has points only at their ends, and her
    // breadth read off those alone left stations between them at nothing.
    for (let k = 0; k < 3; k++) {
      const a = model.T[t * 3 + k] * 3, b = model.T[t * 3 + (k + 1) % 3] * 3, P = model.P;
      const n = Math.max(1, Math.ceil(Math.hypot(P[b] - P[a], P[b + 1] - P[a + 1], P[b + 2] - P[a + 2]) / 0.5));
      for (let s = 0; s <= n; s++) {
        const f = s / n, y = P[a + 1] + (P[b + 1] - P[a + 1]) * f;
        if (y < -DRAUGHT * 0.8 || y > DECK_TOP) continue;
        const i = Math.round(P[a + 2] + (P[b + 2] - P[a + 2]) * f + LOA / 2);
        const x = P[a] + (P[b] - P[a]) * f;
        if (i >= 0 && i < HB.length && y > WATERLINE + 0.8) DB[i] = Math.max(DB[i], Math.abs(x));
        if (i >= 0 && i < HB.length && y > WATERLINE - 0.3 && y < Math.max(WATERLINE, ...PAINT_LINES) + 0.3) { const S = x < 0 ? HBW[0] : HBW[1]; S[i] = Math.max(S[i], Math.abs(x)); }
        if (y > 2) continue;
        if (i >= 0 && i < HB.length) { HB[i] = Math.max(HB[i], Math.abs(x)); const S = x < 0 ? HBS[0] : HBS[1]; S[i] = Math.max(S[i], Math.abs(x)); }
      }
    }
  }
  const hbAt = (z) => HB[Math.max(0, Math.min(HB.length - 1, Math.round(z + LOA / 2)))];
  // Her half-breadth on the side x is on: a model is seldom drawn quite the
  // same both sides, and a belt on her narrower side, judged by her wider,
  // was taken for something inboard of her plating.
  const hbSide = (z, x) => { const S = HBS[x < 0 ? 0 : 1], i = Math.max(0, Math.min(S.length - 1, Math.round(z + LOA / 2))); return S[i] || HB[i]; };
  const SIDE_IN = cfg.sideIn ?? Math.max(0.6, BEAM * 0.06);
  const TOP_LINE = Math.max(WATERLINE, ...PAINT_LINES);
  function isShell(t) {
    const [a, b, c] = [model.T[t * 3], model.T[t * 3 + 1], model.T[t * 3 + 2]];
    const P = model.P;
    // A piece of the model that is not her hull but is plated on outside it
    // at her waterline -- an armour belt, a bulge -- is her side as much as
    // her hull is: cut along her paint lines and painted as her side, or each
    // of its faces takes one paint off its middle and her boot topping goes
    // to a sawtooth.
    if (!HULL_PIECES.has(model.L[t])) {
      const lo = Math.min(P[a * 3 + 1], P[b * 3 + 1], P[c * 3 + 1]);
      if (lo > TOP_LINE + 0.4 || Math.max(P[a * 3 + 1], P[b * 3 + 1], P[c * 3 + 1]) < -1.5) return false;
      const cx = (P[a * 3] + P[b * 3] + P[c * 3]) / 3, cz = (P[a * 3 + 2] + P[b * 3 + 2] + P[c * 3 + 2]) / 3;
      const W = HBW[cx < 0 ? 0 : 1][Math.max(0, Math.min(HB.length - 1, Math.round(cz + LOA / 2)))];
      // Looking out from her, it may stand a little further in: her run aft
      // narrows quickly under her counter.
      const ux = P[b * 3] - P[a * 3], uy = P[b * 3 + 1] - P[a * 3 + 1], uz = P[b * 3 + 2] - P[a * 3 + 2];
      const vx = P[c * 3] - P[a * 3], vy = P[c * 3 + 1] - P[a * 3 + 1], vz = P[c * 3 + 2] - P[a * 3 + 2];
      const nx = uy * vz - uz * vy, ny = uz * vx - ux * vz, nz = ux * vy - uy * vx;
      const out = Math.abs(nx) > 0.3 * Math.hypot(nx, ny, nz);
      return Math.abs(cx) > hbSide(cz, cx) - SIDE_IN * 0.5 || (W > 0 && Math.abs(cx) > W - (out ? 0.6 : 0.25));
    }
    const ux = P[b * 3] - P[a * 3], uy = P[b * 3 + 1] - P[a * 3 + 1], uz = P[b * 3 + 2] - P[a * 3 + 2];
    const vx = P[c * 3] - P[a * 3], vy = P[c * 3 + 1] - P[a * 3 + 1], vz = P[c * 3 + 2] - P[a * 3 + 2];
    const nx = uy * vz - uz * vy, ny = uz * vx - ux * vz, nz = ux * vy - uy * vx;
    const cx = (P[a * 3] + P[b * 3] + P[c * 3]) / 3, cy = (P[a * 3 + 1] + P[b * 3 + 1] + P[c * 3 + 1]) / 3, cz = (P[a * 3 + 2] + P[b * 3 + 2] + P[c * 3 + 2]) / 3;
    // A face looking up is a deck -- but not one reaching down to her paint
    // lines, where it is her side wound the wrong way round (some models'
    // plating is), and has to be cut along her paint lines as her side is,
    // or it takes one paint off its middle and her boot topping goes ragged.
    const lowY = Math.min(P[a * 3 + 1], P[b * 3 + 1], P[c * 3 + 1]);
    if (ny > 0.5 * Math.hypot(nx, ny, nz) && lowY > TOP_LINE + 0.4) return false;
    // Up to a little over her top paint line: at a flared bow her deck's
    // breadth stands well outside her plating there, and a face just under
    // her boot topping's upper edge, not taken for her side, went grey -- a
    // sliver of grey in her boot topping.
    return cy < Math.max(WATERLINE + 0.5, TOP_LINE + 0.15) || Math.abs(cx) > hbSide(cz, cx) - SIDE_IN || (Math.abs(cz) > 0.84 * LOA / 2 && cy < 3);
  }
  // Which mounting every face is: a run of faces is a mounting's if it stands
  // in that mounting's box.
  const KINDS = {};
  const kindOf = new Map();
  // And which of that kind's mountings: carried through every cut below.
  const mountIx = new Map();
  const NOT_HERS = new Set();
  for (const t of innardTris) NOT_HERS.add(t);
  if (innardTris.length) console.log(`innards: ${innardTris.length} faces of her skeleton taken off her`);
  const keepIn = cfg.keepIn || [];
  const kept = (p) => keepIn.some((b) => inBox(b, ...p.mid));
  const claim = (b, p, opt = {}) => {
    if (opt.nodes && !opt.nodes.includes(p.node)) return false;
    if (!opt.hullToo && HULL_PIECES.has(p.node) && !(b.nodes && b.nodes.includes(p.node))) return false;
    if (b.nodes && !b.nodes.includes(p.node)) return false;
    if (b.minFaces && p.tris.length < b.minFaces) return false;
    // `maxFaces`: only runs of at most that many faces: a strip, not a plate.
    if (b.maxFaces && p.tris.length > b.maxFaces) return false;
    // `minSpan`: only runs reaching at least that far across the sea's plane
    // (a stay's run, and not a ladder's upright rail).
    if (b.minSpan && Math.hypot(p.hi[0] - p.lo[0], p.hi[2] - p.lo[2]) < b.minSpan) return false;
    // And bits too small to be any of it: a bollard, a rivet.
    if (b.minSize && Math.max(p.hi[0] - p.lo[0], p.hi[1] - p.lo[1], p.hi[2] - p.lo[2]) < b.minSize) return false;
    // `minRise`: only runs climbing at least that far: a stay or shroud, and
    // not the level yard it is made fast to.
    if (b.minRise && p.hi[1] - p.lo[1] < b.minRise) return false;
    // A box may leave out what stands in the boxes under it: a ventilator
    // beside a gunhouse, a rack of charges under a gun's barrels.
    // A `not` box with `nodes` leaves out only those nodes' runs in it.
    if (b.not && b.not.some((n) => (!n.nodes || n.nodes.includes(p.node)) && inBox(n, ...p.mid))) return false;
    return inBox(b, ...p.mid) && inBox(b, ...p.lo, b.slack ?? 0.4) && inBox(b, ...p.hi, b.slack ?? 0.4);
  };
  const taken = new Set();
  const faceTaken = new Set();
  // `removeFaces`: every face lying wholly in a box, whatever run it is part
  // of -- an aerial the model drew joined on to her hull, which the rigging
  // pass cannot take as a wire of its own.
  for (const box of cfg.removeFaces || []) {
    const P = model.P, T = model.T;
    let n = 0;
    for (let t = 0; t < T.length / 3; t++) {
      const v = [0, 1, 2].map((k) => T[t * 3 + k] * 3);
      if (!v.every((i) => inBox(box, P[i], P[i + 1], P[i + 2]))) continue;
      // `node`: only the faces of that piece of the model.
      if (box.node !== undefined && model.L[t] !== box.node) continue;
      // `minLen`: only faces at least that long, a wire's and not a plate's.
      if (box.minLen && Math.max(...[[0, 1], [1, 2], [2, 0]].map(([a, b]) => Math.hypot(P[v[a]] - P[v[b]], P[v[a] + 1] - P[v[b] + 1], P[v[a] + 2] - P[v[b] + 2]))) < box.minLen) continue;
      // `minY`: only faces wholly at least that high.
      if (box.minY !== undefined && Math.min(P[v[0] + 1], P[v[1] + 1], P[v[2] + 1]) < box.minY) continue;
      // `facing: 'x' | 'y' | 'z'`: only faces whose normal lies within
      // twenty-five degrees of that axis (a transverse bulkhead's, 'z').
      if (box.facing) {
        const e1 = [0, 1, 2].map((k) => P[v[1] + k] - P[v[0] + k]), e2 = [0, 1, 2].map((k) => P[v[2] + k] - P[v[0] + k]);
        const nn = [e1[1] * e2[2] - e1[2] * e2[1], e1[2] * e2[0] - e1[0] * e2[2], e1[0] * e2[1] - e1[1] * e2[0]];
        const a2 = Math.hypot(...nn);
        if (!a2 || Math.abs(nn['xyz'.indexOf(box.facing)]) / a2 < 0.9) continue;
      }
      if (box.upright || box.thin) {
        const e1 = [0, 1, 2].map((k) => P[v[1] + k] - P[v[0] + k]), e2 = [0, 1, 2].map((k) => P[v[2] + k] - P[v[0] + k]);
        const n = [e1[1] * e2[2] - e1[2] * e2[1], e1[2] * e2[0] - e1[0] * e2[2], e1[0] * e2[1] - e1[1] * e2[0]];
        const area2 = Math.hypot(...n);
        // `upright`: only faces standing within thirty degrees of upright.
        if (box.upright && (!area2 || Math.abs(n[1]) / area2 > 0.5)) continue;
        // `thin`: only faces narrower than that, a bar's and not a deck's.
        if (box.thin) {
          const long = Math.max(...[[0, 1], [1, 2], [2, 0]].map(([a, b]) => Math.hypot(P[v[a]] - P[v[b]], P[v[a] + 1] - P[v[b] + 1], P[v[a] + 2] - P[v[b] + 2])));
          if (!long || area2 / long >= box.thin) continue;
        }
      }
      NOT_HERS.add(t); n++;
    }
    console.log(`removeFaces: ${n} faces taken off her`);
  }
  for (const box of cfg.remove || []) {
    for (const p of parts) if (!taken.has(p) && !kept(p) && claim(box, p, { hullToo: box.hullToo })) { for (const t of p.tris) NOT_HERS.add(t); taken.add(p); }
    // `wires`: and whatever thin runs in it the rigging pass took for wires --
    // a boat's gunwales and keel are as thin as a stay.
    if (box.wires) {
      const P = model.P, T = model.T;
      for (let t = 0; t < T.length / 3; t++) {
        if (model.L[t] !== WIRE) continue;
        const v = [0, 1, 2].map((k) => T[t * 3 + k] * 3);
        if (v.every((i) => inBox(box, P[i], P[i + 1], P[i + 2], 0.1))) NOT_HERS.add(t);
      }
    }
  }
  // `noWires`: no rigging at all, at the owner's asking -- every wire the
  // rigging pass found comes off her (not drawn again as tubes), bar any in
  // `keep` boxes; the floaters pass below then takes what they held up.
  if (cfg.noWires) {
    const P = model.P, T = model.T, keep = cfg.noWires.keep || [];
    let n = 0;
    for (let t = 0; t < T.length / 3; t++) {
      if (model.L[t] !== WIRE || NOT_HERS.has(t)) continue;
      const v = [0, 1, 2].map((k) => T[t * 3 + k] * 3);
      if (keep.some((B) => v.every((i) => inBox(B, P[i], P[i + 1], P[i + 2])))) continue;
      NOT_HERS.add(t); n++;
    }
    console.log(`noWires: ${n} faces of rigging taken off her`);
    // What was taken for a wire but carried something -- a tripod's leg
    // under a control top, a pole under a yard -- is structure: whatever big
    // (`big`, 400 faces) it leaves adrift brings back every wire run it
    // touches, until nothing big hangs in the air.
    if (cfg.floaters) {
      const big = cfg.noWires.big ?? 400, GAP = 0.15;
      // The runs of rigging taken off, each by the points it shares.
      const taken = [...NOT_HERS].filter((t) => model.L[t] === WIRE);
      const id = new Map(), up = [];
      const find = (a) => { while (up[a] !== a) { up[a] = up[up[a]]; a = up[a]; } return a; };
      const key = (v) => `${Math.round(P[v * 3] * 1000)},${Math.round(P[v * 3 + 1] * 1000)},${Math.round(P[v * 3 + 2] * 1000)}`;
      const nodeOf = (v) => { const k = key(v); let i = id.get(k); if (i === undefined) { i = up.length; id.set(k, i); up.push(i); } return i; };
      for (const t of taken) { const a = nodeOf(T[t * 3]); up[find(nodeOf(T[t * 3 + 1]))] = find(a); up[find(nodeOf(T[t * 3 + 2]))] = find(a); }
      const runOfFace = new Map(), facesOfRun = new Map();
      for (const t of taken) { const r = find(nodeOf(T[t * 3])); runOfFace.set(t, r); if (!facesOfRun.has(r)) facesOfRun.set(r, []); facesOfRun.get(r).push(t); }
      // Each run's box and its upper end.
      const runBox = new Map();
      for (const [r, ts] of facesOfRun) {
        const lo = [Infinity, Infinity, Infinity], hi = [-Infinity, -Infinity, -Infinity]; let top = null;
        for (const t of ts) for (let k = 0; k < 3; k++) {
          const v = T[t * 3 + k], p = [P[v * 3], P[v * 3 + 1], P[v * 3 + 2]];
          for (let c = 0; c < 3; c++) { lo[c] = Math.min(lo[c], p[c]); hi[c] = Math.max(hi[c], p[c]); }
          if (!top || p[1] > top[1]) top = p;
        }
        runBox.set(r, { lo, hi, top, len: Math.hypot(hi[0] - lo[0], hi[1] - lo[1], hi[2] - lo[2]) });
      }
      let back = 0;
      for (let round = 0; round < 6; round++) {
        const { groups } = adrift(NOT_HERS, null, true);
        // A leg: a steep run whose upper end stands under the foot of
        // something big left hanging (within 2.5 m below it, inside its plan).
        const want = new Set();
        for (const g of groups) {
          if (g.n < big) continue;
          for (const [r, q] of runBox) {
            if (!NOT_HERS.has(facesOfRun.get(r)[0])) continue;
            if (q.hi[1] - q.lo[1] < 0.85 * q.len) continue;
            const [x, y, z] = q.top;
            if (y < g.lo[1] - 2.5 || y > g.lo[1] + 1.5) continue;
            if (x < g.lo[0] - 1 || x > g.hi[0] + 1 || z < g.lo[2] - 1 || z > g.hi[2] + 1) continue;
            want.add(r);
          }
        }
        if (process.env.WIREBOX) {
          const B = JSON.parse(process.env.WIREBOX);
          for (const g of groups) { const c = [0, 1, 2].map((k) => (g.lo[k] + g.hi[k]) / 2); if (inBox(B, ...c)) console.log(`  round ${round}: adrift ${g.n}t x ${g.lo[0].toFixed(1)}..${g.hi[0].toFixed(1)} y ${g.lo[1].toFixed(1)}..${g.hi[1].toFixed(1)} z ${g.lo[2].toFixed(1)}..${g.hi[2].toFixed(1)}`); }
        }
        let more = 0;
        for (const r of want) for (const t of facesOfRun.get(r)) if (NOT_HERS.delete(t)) more++;
        if (!more) break;
        back += more;
        console.log(`noWires: ${want.size} runs (${more} faces) put back, as they carried something big`);
      }
    }
  }
  // And what her removals left hanging -- the insulators of an aerial taken
  // off, a lead-in's foot -- goes after them. FLOATERS=1 lists both passes
  // and stops.
  if (cfg.floaters || process.env.FLOATERS) {
    const { faces, pieces } = adrift(NOT_HERS, 'left adrift');
    if (process.env.FLOATERS) process.exit(0);
    for (const t of faces) NOT_HERS.add(t);
    if (pieces) console.log(`floaters: ${pieces} more pieces, ${faces.size} faces, left adrift by her removals`);
  }
  const MEASURED = {};
  for (const [name, boxes] of Object.entries(cfg.measure || {})) {
    MEASURED[name] = boxes.map((box) => {
      let x0 = Infinity, x1 = -Infinity, y0 = Infinity, y1 = -Infinity, z0 = Infinity, z1 = -Infinity, n = 0;
      for (const p of parts) {
        if (taken.has(p) || kept(p) || !claim(box, p, { hullToo: box.hullToo })) continue;
        taken.add(p);
        for (const t of p.tris) NOT_HERS.add(t);
        n += p.tris.length;
        x0 = Math.min(x0, p.lo[0]); x1 = Math.max(x1, p.hi[0]); y0 = Math.min(y0, p.lo[1]); y1 = Math.max(y1, p.hi[1]); z0 = Math.min(z0, p.lo[2]); z1 = Math.max(z1, p.hi[2]);
      }
      if (!n) throw new Error(`${name}: nothing of her in ${JSON.stringify(box)}`);
      return { x: +((x0 + x1) / 2).toFixed(3), z: +((z0 + z1) / 2).toFixed(3), y0: +y0.toFixed(3), y1: +y1.toFixed(3), w: +(x1 - x0).toFixed(2), len: +(z1 - z0).toFixed(2) };
    });
    console.log(`${name}:`, MEASURED[name].map((c) => `(${c.x}, ${c.z}) y ${c.y0}..${c.y1} ${c.w}x${c.len}`).join(' '));
  }
  // A kind may find its mountings for itself (`auto`): every cluster of the
  // runs of faces in its regions -- parts within `gap` of each other -- whose
  // size, across and up, is a mounting's. Her galleries' Oerlikons, a few
  // dozen of them, each its own box.
  const findAuto = (kind, spec) => {
    const A = spec.auto;
    const gap = A.gap ?? 0.15;
    // Not a part `removeFaces` has wholly taken off her.
    let cl = parts.filter((p) => !taken.has(p) && !kept(p) && !HULL_PIECES.has(p.node) && !p.tris.every((t) => NOT_HERS.has(t))
      && A.regions.some((r) => inBox(r, ...p.mid)) && Math.max(p.hi[0] - p.lo[0], p.hi[2] - p.lo[2]) < A.size[1])
      .map((p) => ({ ps: [p], lo: [...p.lo], hi: [...p.hi] }));
    // `nodes`: only the model's pieces that draw this kind of gun, so a gun
    // stood against a deckhouse is not taken for part of it. Or `names`: the
    // pieces whose names match it, where the model names its pieces for the
    // guns they are -- the World of Warships exports do ("ggs123_127mm...").
    // `byNode`: a mounting is a piece of the model to itself, and is never
    // run together with the one beside it -- a superfiring turret's barrels
    // reach out over the roof of the one under it.
    // Or `group(name)`: the mounting a piece belongs to, by its name, where
    // the model draws one mounting in several pieces named alike.
    // Or `sets`: the model's nodes a mounting is drawn in, a list to each
    // mounting (a gunhouse and its barrels as two pieces); `ordered: true`
    // keeps the mountings in that list's order, not bow first.
    const key = (n) => (A.sets ? A.sets.findIndex((s) => s.includes(n)) : A.group ? A.group(j.nodes[n]?.name || '') : n);
    const near = (X, Y) => (!(A.byNode || A.group || A.sets) || key(X.ps[0].node) === key(Y.ps[0].node)) && [0, 1, 2].every((c) => X.lo[c] - gap <= Y.hi[c] && Y.lo[c] - gap <= X.hi[c]);
    const only = autoNodes(A);
    if (only) cl = cl.filter((c) => only.includes(c.ps[0].node));
    for (let merged = true; merged;) {
      merged = false;
      for (let a = 0; a < cl.length; a++) {
        for (let b = a + 1; b < cl.length; b++) {
          if (!near(cl[a], cl[b])) continue;
          const X = cl[a], Y = cl[b];
          X.ps.push(...Y.ps);
          for (let c = 0; c < 3; c++) { X.lo[c] = Math.min(X.lo[c], Y.lo[c]); X.hi[c] = Math.max(X.hi[c], Y.hi[c]); }
          cl.splice(b, 1); b--; merged = true;
        }
      }
    }
    // `each`: the faces one mounting has. A cluster with the faces of two or
    // more -- mountings stood close enough to touch -- is split into that many
    // by where its runs stand.
    if (A.each) {
      const out = [];
      for (const c of cl) {
        const n = c.ps.reduce((q, p) => q + p.tris.length, 0);
        const k = Math.round(n / A.each);
        if (k < 2) { out.push(c); continue; }
        const mid = (p) => [(p.lo[0] + p.hi[0]) / 2, (p.lo[1] + p.hi[1]) / 2, (p.lo[2] + p.hi[2]) / 2];
        const axis = [0, 1, 2].reduce((b, a) => (c.hi[a] - c.lo[a] > c.hi[b] - c.lo[b] ? a : b), 0);
        let ctr = [...Array(k)].map((_, i) => c.lo[axis] + ((i + 0.5) * (c.hi[axis] - c.lo[axis])) / k);
        let groups = null;
        for (let it = 0; it < 20; it++) {
          groups = ctr.map(() => []);
          for (const p of c.ps) {
            const v = mid(p)[axis];
            let bi = 0;
            for (let i = 1; i < k; i++) if (Math.abs(v - ctr[i]) < Math.abs(v - ctr[bi])) bi = i;
            groups[bi].push(p);
          }
          ctr = groups.map((g, i) => (g.length ? g.reduce((q, p) => q + mid(p)[axis] * p.tris.length, 0) / g.reduce((q, p) => q + p.tris.length, 0) : ctr[i]));
        }
        for (const g of groups) {
          if (!g.length) continue;
          const lo = [Infinity, Infinity, Infinity], hi = [-Infinity, -Infinity, -Infinity];
          for (const p of g) for (let a = 0; a < 3; a++) { lo[a] = Math.min(lo[a], p.lo[a]); hi[a] = Math.max(hi[a], p.hi[a]); }
          out.push({ ps: g, lo, hi });
        }
      }
      cl = out;
    }
    if (process.env.AUTO_DEBUG === kind) for (const c of cl) console.log(`  ${kind} cluster ${c.ps.reduce((q, p) => q + p.tris.length, 0)}t x ${c.lo[0].toFixed(1)}..${c.hi[0].toFixed(1)} y ${c.lo[1].toFixed(1)}..${c.hi[1].toFixed(1)} z ${c.lo[2].toFixed(1)}..${c.hi[2].toFixed(1)}`);
    cl = cl.filter((c) => {
      const w = Math.max(c.hi[0] - c.lo[0], c.hi[2] - c.lo[2]), h = c.hi[1] - c.lo[1];
      const n = c.ps.reduce((q, p) => q + p.tris.length, 0);
      return w >= A.size[0] && w <= A.size[1] && h >= (A.height ? A.height[0] : 0) && h <= (A.height ? A.height[1] : 99) && n >= (A.minFaces ?? 40) && n <= (A.maxFaces ?? Infinity);
    });
    if (A.sets && A.ordered) cl.sort((a, b) => key(a.ps[0].node) - key(b.ps[0].node));
    else cl.sort((a, b) => (b.lo[2] + b.hi[2]) - (a.lo[2] + a.hi[2]) || (a.lo[0] + a.hi[0]) - (b.lo[0] + b.hi[0]));
    spec.boxes = cl.map((c) => ({ x: [c.lo[0], c.hi[0]], y: [c.lo[1], c.hi[1]], z: [c.lo[2], c.hi[2]], parts: c.ps }));
    console.log(`${kind}: found ${spec.boxes.length} mountings by themselves`);
  };
  for (const [kind, spec] of Object.entries(cfg.kinds || {})) {
    if (spec.auto) findAuto(kind, spec);
    KINDS[kind] = spec.boxes.map((box) => {
      if (box.parts) {
        const s = new Set();
        for (const p of box.parts) { if (taken.has(p)) continue; taken.add(p); for (const t of p.tris) s.add(t); }
        return s;
      }
      const s = new Set();
      const mine = [];
      for (const p of parts) {
        // `also`: more boxes whose runs are this mounting's too -- the rafts
        // and hoods on a turret's roof, of pieces that draw others on her deck.
        const opt = { hullToo: box.hullToo ?? spec.hullToo, nodes: spec.nodes };
        if (taken.has(p) || kept(p) || !(claim(box, p, opt) || (box.also || []).some((b) => claim(b, p, { ...opt, hullToo: b.hullToo ?? opt.hullToo })))) continue;
        taken.add(p);
        for (const t of p.tris) s.add(t);
        mine.push(p);
      }
      // `tight: d` (on the box or the gun spec): only runs joined to the
      // mounting's biggest run, run to run within d metres, are hers; a deck
      // fitting her box took in by itself (a ring, a grille, a rail) goes back
      // to her hull, where it would otherwise train out over the sea with her.
      const tight = box.tight ?? spec.tight;
      if (tight && mine.length > 1) {
        const near = (a, b) => [0, 1, 2].every((k) => a.lo[k] - tight <= b.hi[k] && b.lo[k] - tight <= a.hi[k]);
        const big = mine.reduce((a, b) => (b.tris.length > a.tris.length ? b : a));
        const got = new Set([big]);
        for (let grew = true; grew;) {
          grew = false;
          for (const p of mine) if (!got.has(p) && [...got].some((q) => near(p, q))) { got.add(p); grew = true; }
        }
        let back = 0;
        for (const p of mine) if (!got.has(p)) { taken.delete(p); for (const t of p.tris) s.delete(t); back += p.tris.length; }
        if (back) console.log(`  ${kind}: ${back} faces of loose fittings in a box left to her hull`);
      }
      // `faces`: and every face standing wholly in the box, of a run that
      // reaches out of it -- a model whose gunhouses are run in with her
      // decks, one run of faces from her stem to her stern.
      if (box.faces) {
        const P = model.P, T = model.T;
        for (const p of parts) {
          if (taken.has(p) || kept(p) || !(p.lo[0] <= box.x[1] && p.hi[0] >= box.x[0] && p.lo[1] <= box.y[1] && p.hi[1] >= box.y[0] && p.lo[2] <= box.z[1] && p.hi[2] >= box.z[0])) continue;
          for (const t of p.tris) {
            if (faceTaken.has(t)) continue;
            const v = [0, 1, 2].map((k) => T[t * 3 + k] * 3);
            if (!v.every((i) => inBox(box, P[i], P[i + 1], P[i + 2], 0.02))) continue;
            const c = [0, 1, 2].map((a) => (P[v[0] + a] + P[v[1] + a] + P[v[2] + a]) / 3);
            if (box.not && box.not.some((n) => inBox(n, ...c))) continue;
            faceTaken.add(t); s.add(t);
          }
        }
      }
      if (s.size < (spec.min ?? 20)) throw new Error(`${kind}: only ${s.size} faces of her in ${JSON.stringify(box)}`);
      return s;
    });
    KINDS[kind].forEach((set, i) => { for (const t of set) { kindOf.set(t, kind); mountIx.set(t, i); } });
    console.log(`${kind}: ${KINDS[kind].length} mountings, ${KINDS[kind].map((s) => s.size).join('/')} faces`);
  }

  // ---- her cards ---------------------------------------------------------------------
  // `cards: { nodes, color }`: pieces the model draws as flat cards with a
  // texture cut out of them -- railings, nets, aerial wires laid as strips
  // with only the wire left opaque in the picture. Drawn solid, a railing is a
  // bulwark and a wire is a ribbon a metre wide. So they come off her hull and
  // are written as they are, with their texture coordinates and the picture
  // itself, to be drawn cut out (see krissShip.js). Any of them that is part of
  // a mounting stays with the mounting, which trains.
  const CARDS = [];
  const CARD_WIRES = [];
  // AUTOCARDS=1: every face whose own picture is mostly clear (a rail, a net,
  // a grating painted on a strip) goes to her cards; CARDOUT=file writes the
  // strips. build/cut-cards.mjs puts them into a hull already mended by hand.
  const clearFace = new Set();
  if (process.env.AUTOCARDS && !cfg.cards) {
    const sharp = require('sharp'), pics = new Map();
    const pic = async (mi) => { if (pics.has(mi)) return pics.get(mi); const mat = j.materials?.[mi] || {}; let a = null;
      if (mat.alphaMode === 'BLEND' || mat.alphaMode === 'MASK') { const sg = (mat.extensions && mat.extensions.KHR_materials_pbrSpecularGlossiness) || {}, tx = (mat.pbrMetallicRoughness || {}).baseColorTexture || sg.diffuseTexture, fc = (sg.diffuseFactor || (mat.pbrMetallicRoughness || {}).baseColorFactor || [1, 1, 1, 1])[3] ?? 1;
        if (tx && fc > 0.5) { const img = j.images[j.textures[tx.index].source]; const { data, info } = await sharp(Buffer.from(model.views[img.bufferView])).ensureAlpha().raw().toBuffer({ resolveWithObject: true }); a = { data, w: info.width, h: info.height }; } }
      pics.set(mi, a); return a; };
    const by = {};
    for (let t = 0; t < model.T.length / 3; t++) { const a = await pic(model.M[t]); if (!a || kindOf.has(t) || NOT_HERS.has(t)) continue; const U = model.UV, q = [0, 1, 2].map((k) => model.T[t * 3 + k] * 2); let on = 0, n = 0;
      for (let i = 0; i <= 14; i++) for (let k = 0; k <= 14 - i; k++) { const w = [(i + 0.33) / 15, (k + 0.33) / 15]; w.push(1 - w[0] - w[1]); const u = w[0] * U[q[0]] + w[1] * U[q[1]] + w[2] * U[q[2]], v = w[0] * U[q[0] + 1] + w[1] * U[q[1] + 1] + w[2] * U[q[2] + 1]; const x = Math.floor((((u % 1) + 1) % 1) * a.w) % a.w, y = Math.floor((((v % 1) + 1) % 1) * a.h) % a.h; n++; if (a.data[(y * a.w + x) * 4 + 3] > 115) on++; }
      const r = by[model.L[t]] || (by[model.L[t]] = [0, 0]); r[1]++; if (on / n < 0.75) { clearFace.add(t); r[0]++; } }
    if (clearFace.size) { cfg.cards = { nodes: [] }; console.log('AUTOCARDS', clearFace.size, JSON.stringify(by)); }
  }
  if (cfg.cards) {
    const want = new Set(cfg.cards.nodes);
    const byMat = new Map();
    for (let t = 0; t < model.T.length / 3; t++) {
      if ((!want.has(model.L[t]) && !clearFace.has(t)) || kindOf.has(t) || NOT_HERS.has(t)) continue;
      const mat = model.M[t];
      let c = byMat.get(mat);
      if (!c) byMat.set(mat, c = { at: new Map(), P: [], UV: [], I: [] });
      for (let k = 0; k < 3; k++) {
        const v = model.T[t * 3 + k];
        let w = c.at.get(v);
        if (w === undefined) {
          w = c.P.length / 3;
          c.at.set(v, w);
          c.P.push(model.P[v * 3], model.P[v * 3 + 1], model.P[v * 3 + 2]);
          c.UV.push(model.UV[v * 2], model.UV[v * 2 + 1]);
        }
        c.I.push(w);
      }
      NOT_HERS.add(t);
    }
    // With `wireTubes`, a long narrow card that climbs (a stay, a shroud) or
    // runs long and high (an aerial) is a wire painted on a strip: seen from
    // anywhere but square on, a few dashes in the sky. It comes off the card
    // and is drawn as a wire, a tube along the strip's middle (tubeWires).
    if ((cfg.wireTubes || cfg.noWires) && !clearFace.size) for (const c of byMat.values()) {
      const n = c.P.length / 3, up = new Int32Array(n).map((_, i) => i);
      const find = (x) => { while (up[x] !== x) { up[x] = up[up[x]]; x = up[x]; } return x; };
      for (let i = 0; i < c.I.length; i += 3) { up[find(c.I[i + 1])] = find(c.I[i]); up[find(c.I[i + 2])] = find(c.I[i]); }
      const pcs = new Map();
      for (let i = 0; i < c.I.length; i += 3) {
        const r = find(c.I[i]); let q = pcs.get(r); if (!q) pcs.set(r, q = { tris: [], a: 0, vs: new Set() });
        q.tris.push(i);
        const A = c.I[i] * 3, B = c.I[i + 1] * 3, C = c.I[i + 2] * 3;
        const u = [c.P[B] - c.P[A], c.P[B + 1] - c.P[A + 1], c.P[B + 2] - c.P[A + 2]], v = [c.P[C] - c.P[A], c.P[C + 1] - c.P[A + 1], c.P[C + 2] - c.P[A + 2]];
        q.a += Math.hypot(u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0]) / 2;
        for (let k = 0; k < 3; k++) q.vs.add(c.I[i + k]);
      }
      const drop = new Set();
      const seen = new Set();
      for (const q of pcs.values()) {
        const pts = [...q.vs].map((v) => [c.P[v * 3], c.P[v * 3 + 1], c.P[v * 3 + 2]]);
        const d2 = (a, b) => (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2 + (a[2] - b[2]) ** 2;
        let A = pts[0]; for (const p of pts) if (d2(p, pts[0]) > d2(A, pts[0])) A = p;
        let B = A; for (const p of pts) if (d2(p, A) > d2(B, A)) B = p;
        const L = Math.sqrt(d2(A, B)), w = q.a / Math.max(L, 1e-6);
        let lo = Infinity, hi = -Infinity; for (const p of pts) { lo = Math.min(lo, p[1]); hi = Math.max(hi, p[1]); }
        const wire = L > 2 && w < 0.5 && q.tris.length <= 24 && (hi - lo > 0.5 || (L > 8 && lo > ((cfg.wireTubes || {}).high ?? 18)));
        if (!wire) continue;
        for (const t of q.tris) drop.add(t);
        if (cfg.noWires) continue;
        // Each end the middle of the strip's end; drawn once, however many
        // faces (a front and a back) the model gave it.
        const mid = (E) => { const near = pts.filter((p) => d2(p, E) < (w * 1.6) ** 2); return [0, 1, 2].map((d) => near.reduce((s, p) => s + p[d], 0) / near.length); };
        const e1 = mid(A), e2 = mid(B);
        const key = [...e1, ...e2].map((v) => Math.round(v * 20)).join(',');
        const key2 = [...e2, ...e1].map((v) => Math.round(v * 20)).join(',');
        if (seen.has(key) || seen.has(key2)) continue;
        seen.add(key);
        CARD_WIRES.push([e1, e2]);
      }
      if (drop.size) { const I = []; for (let i = 0; i < c.I.length; i += 3) if (!drop.has(i)) I.push(c.I[i], c.I[i + 1], c.I[i + 2]); c.I = I; }
    }
    if (CARD_WIRES.length) console.log(`cards: ${CARD_WIRES.length} wires painted on strips, drawn as wires`);
    if (process.env.CARDOUT) { const st = []; for (const t of clearFace) for (let k = 0; k < 3; k++) { const v = model.T[t * 3 + k] * 3; st.push(+model.P[v].toFixed(3), +model.P[v + 1].toFixed(3), +model.P[v + 2].toFixed(3)); } require('fs').writeFileSync(process.env.CARDOUT, JSON.stringify({ strips: st, wires: CARD_WIRES })); }
    for (const [mat, c] of byMat) {
      const m = j.materials[mat] || {};
      const sg = m.extensions && m.extensions.KHR_materials_pbrSpecularGlossiness;
      const ti = (m.pbrMetallicRoughness && m.pbrMetallicRoughness.baseColorTexture && m.pbrMetallicRoughness.baseColorTexture.index)
        ?? (sg && sg.diffuseTexture && sg.diffuseTexture.index);
      const factor = (sg && sg.diffuseFactor) || (m.pbrMetallicRoughness && m.pbrMetallicRoughness.baseColorFactor) || [1, 1, 1, 1];
      let tex = null;
      if (ti !== undefined) {
        const img = j.images[j.textures[ti].source];
        const bytes = model.views[img.bufferView];
        tex = `data:${img.mimeType};base64,${Buffer.from(bytes).toString('base64')}`;
      }
      if (!c.I.length) continue;
      const buf = Buffer.concat([
        Buffer.from(Float32Array.from(c.P).buffer), Buffer.from(Float32Array.from(c.UV).buffer),
        Buffer.from(Uint32Array.from(c.I).buffer),
      ]);
      CARDS.push({ tex, opacity: +(factor[3] ?? 1).toFixed(3), verts: c.P.length / 3, tris: c.I.length / 3, b64: buf.toString('base64') });
    }
    console.log('cards:', CARDS.map((c) => `${c.tris}t${c.tex ? '' : ' untextured'} opacity ${c.opacity}`).join(', '));
    if (process.env.CARDDUMP) for (const [mat, c] of byMat) {
      const n = c.P.length / 3, up = new Int32Array(n).map((_, i) => i);
      const find = (x) => { while (up[x] !== x) { up[x] = up[up[x]]; x = up[x]; } return x; };
      for (let i = 0; i < c.I.length; i += 3) { up[find(c.I[i + 1])] = find(c.I[i]); up[find(c.I[i + 2])] = find(c.I[i]); }
      const pc = new Map();
      for (let i = 0; i < c.I.length; i += 3) { const r = find(c.I[i]); let q = pc.get(r); if (!q) pc.set(r, q = { n: 0, a: 0, lo: [1e9, 1e9, 1e9], hi: [-1e9, -1e9, -1e9] }); q.n++; { const A = c.I[i] * 3, B = c.I[i + 1] * 3, C = c.I[i + 2] * 3; const u = [c.P[B] - c.P[A], c.P[B + 1] - c.P[A + 1], c.P[B + 2] - c.P[A + 2]], v = [c.P[C] - c.P[A], c.P[C + 1] - c.P[A + 1], c.P[C + 2] - c.P[A + 2]]; q.a += Math.hypot(u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0]) / 2; } for (let k = 0; k < 3; k++) for (let d = 0; d < 3; d++) { const v = c.P[c.I[i + k] * 3 + d]; q.lo[d] = Math.min(q.lo[d], v); q.hi[d] = Math.max(q.hi[d], v); } }
      for (const q of pc.values()) console.log(`  card mat ${mat} ${q.n}t w ${(q.a / Math.hypot(q.hi[0] - q.lo[0], q.hi[1] - q.lo[1], q.hi[2] - q.lo[2])).toFixed(2)} x ${q.lo[0].toFixed(2)}..${q.hi[0].toFixed(2)} y ${q.lo[1].toFixed(2)}..${q.hi[1].toFixed(2)} z ${q.lo[2].toFixed(2)}..${q.hi[2].toFixed(2)}`);
    }
  }

  // ---- a look at her -----------------------------------------------------------------
  if (process.env.SHOT) await shoot(process.env.SHOT, model, kindOf, NOT_HERS, LOA);

  // Cut along her waterline and wherever her paint changes.
  for (const LEVEL of PAINT_LINES) {
    const { P, UV, T } = model;
    const nf = T.length / 3;
    const made = new Map();
    const cross = (a, b) => {
      const key = a < b ? `${a},${b}` : `${b},${a}`;
      if (made.has(key)) return made.get(key);
      const s = (LEVEL - P[a * 3 + 1]) / (P[b * 3 + 1] - P[a * 3 + 1]);
      const w = P.length / 3;
      P.push(P[a * 3] + (P[b * 3] - P[a * 3]) * s, LEVEL, P[a * 3 + 2] + (P[b * 3 + 2] - P[a * 3 + 2]) * s);
      model.N.push(0, 1, 0);
      UV.push(UV[a * 2] + (UV[b * 2] - UV[a * 2]) * s, UV[a * 2 + 1] + (UV[b * 2 + 1] - UV[a * 2 + 1]) * s);
      made.set(key, w);
      return w;
    };
    let split = 0;
    const T2 = [], O2 = [], G2 = [], L2 = [], M2 = [], K2 = new Map(), X2 = new Set();
    const put = (t, a, b, c) => {
      const nt = T2.length / 3;
      T2.push(a, b, c); G2.push(model.G[t]); O2.push(model.O[t]); L2.push(model.L[t]); M2.push(model.M[t]);
      if (kindOf.has(t)) K2.set(nt, [kindOf.get(t), mountIx.get(t)]);
      if (NOT_HERS.has(t)) X2.add(nt);
    };
    for (let t = 0; t < nf; t++) {
      const v = [T[t * 3], T[t * 3 + 1], T[t * 3 + 2]];
      const sd = v.map((i) => Math.sign(P[i * 3 + 1] - LEVEL));
      if (kindOf.has(t) || NOT_HERS.has(t) || (!cfg.cutAll && !isShell(t)) || !(sd.includes(1) && sd.includes(-1))) { put(t, ...v); continue; }
      split++;
      const upp = [], down = [];
      for (let k = 0; k < 3; k++) {
        const a = v[k], b = v[(k + 1) % 3];
        if (sd[k] >= 0) upp.push(a);
        if (sd[k] <= 0) down.push(a);
        if (sd[k] * sd[(k + 1) % 3] < 0) { const w = cross(a, b); upp.push(w); down.push(w); }
      }
      for (const poly of [upp, down]) for (let k = 1; k + 1 < poly.length; k++) put(t, poly[0], poly[k], poly[k + 1]);
    }
    model.T = T2; model.O = O2; model.G = G2; model.L = L2; model.M = M2;
    remap(K2, X2);
    console.log(`${LEVEL} m: ${split} triangles of her shell cut along it`);
  }
  // `cutPlanes`: [{ n: [nx, ny, nz], d, box }] -- every face of her, her
  // mountings' too, crossing the plane n.p = d inside `box` is cut along it:
  // the edges of a camouflage pattern, so a face is painted one colour or
  // the other and the line between them is straight and sharp.
  for (const pl of cfg.cutPlanes || []) {
    const { P, UV, T } = model;
    const nf = T.length / 3;
    const made = new Map();
    const sdist = (i) => pl.n[0] * P[i * 3] + pl.n[1] * P[i * 3 + 1] + pl.n[2] * P[i * 3 + 2] - pl.d;
    const cross = (a, b) => {
      const key = a < b ? `${a},${b}` : `${b},${a}`;
      if (made.has(key)) return made.get(key);
      const da = sdist(a), db = sdist(b), s = da / (da - db);
      const w = P.length / 3;
      P.push(P[a * 3] + (P[b * 3] - P[a * 3]) * s, P[a * 3 + 1] + (P[b * 3 + 1] - P[a * 3 + 1]) * s, P[a * 3 + 2] + (P[b * 3 + 2] - P[a * 3 + 2]) * s);
      model.N.push(0, 1, 0);
      UV.push(UV[a * 2] + (UV[b * 2] - UV[a * 2]) * s, UV[a * 2 + 1] + (UV[b * 2 + 1] - UV[a * 2 + 1]) * s);
      made.set(key, w);
      return w;
    };
    let split = 0;
    const T2 = [], O2 = [], G2 = [], L2 = [], M2 = [], K2 = new Map(), X2 = new Set();
    const put = (t, a, b, c) => {
      const nt = T2.length / 3;
      T2.push(a, b, c); G2.push(model.G[t]); O2.push(model.O[t]); L2.push(model.L[t]); M2.push(model.M[t]);
      if (kindOf.has(t)) K2.set(nt, [kindOf.get(t), mountIx.get(t)]);
      if (NOT_HERS.has(t)) X2.add(nt);
    };
    for (let t = 0; t < nf; t++) {
      const v = [T[t * 3], T[t * 3 + 1], T[t * 3 + 2]];
      const sd = v.map((i) => Math.sign(sdist(i)));
      // Inside `box` if any of it is: a long face of her side can have its
      // middle well clear of the box and still run through the edge.
      const lo = [0, 1, 2].map((c) => Math.min(...v.map((i) => P[i * 3 + c])));
      const hi = [0, 1, 2].map((c) => Math.max(...v.map((i) => P[i * 3 + c])));
      const meets = !pl.box || ['x', 'y', 'z'].every((ax, c) => !pl.box[ax] || (hi[c] >= pl.box[ax][0] - 0.5 && lo[c] <= pl.box[ax][1] + 0.5));
      if (NOT_HERS.has(t) || !(sd.includes(1) && sd.includes(-1)) || !meets) { put(t, ...v); continue; }
      split++;
      const upp = [], down = [];
      for (let k = 0; k < 3; k++) {
        const a = v[k], b = v[(k + 1) % 3];
        if (sd[k] >= 0) upp.push(a);
        if (sd[k] <= 0) down.push(a);
        if (sd[k] * sd[(k + 1) % 3] < 0) { const w = cross(a, b); upp.push(w); down.push(w); }
      }
      for (const poly of [upp, down]) for (let k = 1; k + 1 < poly.length; k++) put(t, poly[0], poly[k], poly[k + 1]);
    }
    model.T = T2; model.O = O2; model.G = G2; model.L = L2; model.M = M2;
    remap(K2, X2);
    if (process.env.VERBOSE) console.log(`plane ${pl.n.map((v) => v.toFixed(2))} ${pl.d.toFixed(2)}: ${split} triangles cut along it`);
  }
  if (cfg.cutPlanes) console.log(`pattern: ${cfg.cutPlanes.length} edges cut, ${model.T.length / 3} triangles`);
  function remap(K2, X2) {
    kindOf.clear(); mountIx.clear();
    for (const [t, [k, i]] of K2) { kindOf.set(t, k); mountIx.set(t, i); }
    NOT_HERS.clear();
    for (const t of X2) NOT_HERS.add(t);
  }
  // Every mounting's faces again, now they are renumbered.
  const rebuildKinds = () => {
    for (const k of Object.keys(KINDS)) KINDS[k] = cfg.kinds[k].boxes.map(() => new Set());
    for (const [t, k] of kindOf) KINDS[k][mountIx.get(t)].add(t);
  };
  rebuildKinds();

  // `seams: { gap, y }`: two of her hull pieces meeting along a seam each on
  // points of their own, where one's open edge runs straight past a point
  // the other's edge bends out to. Between them is a sliver of a slit, open
  // to her insides: the Hornet's bottom plating and her side met so along
  // y -1.9 nearly her whole length, up to 0.15 m apart (18 Dec 2026). Each
  // such edge is split at every point of another piece's open edge lying
  // within `gap` of it (0.3 m), and the new point put on that point, so the
  // two edges are one line. `y: [lo, hi]` keeps it to that band of heights.
  if (cfg.seams) {
    const GAP = cfg.seams.gap ?? 0.3;
    const [YLO, YHI] = cfg.seams.y || [-Infinity, Infinity];
    const { P, UV } = model;
    const T = model.T, nf = T.length / 3;
    const ids = new Map(), idOf = new Int32Array(P.length / 3).fill(-1), first = [];
    const id = (v) => {
      if (idOf[v] >= 0) return idOf[v];
      const k = `${Math.round(P[v * 3] * 1000)},${Math.round(P[v * 3 + 1] * 1000)},${Math.round(P[v * 3 + 2] * 1000)}`;
      let i = ids.get(k);
      if (i === undefined) { i = ids.size; ids.set(k, i); first.push(v); }
      return (idOf[v] = i);
    };
    const hullFace = (t) => HULL_PIECES.has(model.L[t]) && !kindOf.has(t) && !NOT_HERS.has(t);
    // Her open edges: those only one face of her hull has.
    const edges = new Map();
    for (let t = 0; t < nf; t++) {
      if (!hullFace(t)) continue;
      for (let k = 0; k < 3; k++) {
        const a = id(T[t * 3 + k]), b = id(T[t * 3 + (k + 1) % 3]);
        const e = a < b ? `${a},${b}` : `${b},${a}`;
        const r = edges.get(e);
        if (r) r.n++; else edges.set(e, { n: 1, t, k });
      }
    }
    // The points on open edges, filed by half metre, with their piece.
    const CELL = 0.5, grid = new Map(), seen = new Set();
    for (const r of edges.values()) {
      if (r.n !== 1) continue;
      for (const q of [0, 1]) {
        const v = T[r.t * 3 + (r.k + q) % 3], i = id(v);
        if (seen.has(i)) continue;
        seen.add(i);
        const y = P[v * 3 + 1];
        if (y < YLO || y > YHI) continue;
        const c = `${Math.floor(P[v * 3] / CELL)},${Math.floor(y / CELL)},${Math.floor(P[v * 3 + 2] / CELL)}`;
        (grid.get(c) || grid.set(c, []).get(c)).push({ v, i, node: model.L[r.t] });
      }
    }
    // Points of two pieces' open edges all but on each other (within
    // `snap`, 3 cm) are made one: a hairline between edges that match to a
    // few millimetres still showed as a thread of light.
    const SNAP = cfg.seams.snap ?? 0.03;
    {
      const byId = new Map();
      for (let v = 0; v < P.length / 3; v++) if (idOf[v] >= 0 && seen.has(idOf[v])) (byId.get(idOf[v]) || byId.set(idOf[v], []).get(idOf[v])).push(v);
      const moved = new Set();
      let snapped = 0;
      for (const list of grid.values()) {
        for (const p of list) {
          if (moved.has(p.i)) continue;
          const x = P[p.v * 3], y = P[p.v * 3 + 1], z = P[p.v * 3 + 2];
          for (let cx = Math.floor((x - SNAP) / CELL); cx <= Math.floor((x + SNAP) / CELL); cx++) {
            for (let cy = Math.floor((y - SNAP) / CELL); cy <= Math.floor((y + SNAP) / CELL); cy++) {
              for (let cz = Math.floor((z - SNAP) / CELL); cz <= Math.floor((z + SNAP) / CELL); cz++) {
                for (const q of grid.get(`${cx},${cy},${cz}`) || []) {
                  if (q.node === p.node || q.i === p.i || moved.has(q.i)) continue;
                  if (Math.hypot(P[q.v * 3] - x, P[q.v * 3 + 1] - y, P[q.v * 3 + 2] - z) > SNAP) continue;
                  for (const w of byId.get(q.i) || [q.v]) { P[w * 3] = x; P[w * 3 + 1] = y; P[w * 3 + 2] = z; }
                  moved.add(q.i); snapped++;
                }
              }
            }
          }
        }
      }
      if (snapped) console.log(`seams: ${snapped} points of one piece's open edge put on the next piece's`);
    }
    // For each open edge, the other pieces' points along it.
    const splits = new Map();
    let points = 0;
    for (const r of edges.values()) {
      if (r.n !== 1) continue;
      const a = T[r.t * 3 + r.k], b = T[r.t * 3 + (r.k + 1) % 3];
      const ax = P[a * 3], ay = P[a * 3 + 1], az = P[a * 3 + 2];
      const dx = P[b * 3] - ax, dy = P[b * 3 + 1] - ay, dz = P[b * 3 + 2] - az;
      const L2 = dx * dx + dy * dy + dz * dz;
      if (L2 < 1e-6) continue;
      if (Math.max(ay, ay + dy) < YLO || Math.min(ay, ay + dy) > YHI) continue;
      const lo = [Math.min(ax, ax + dx) - GAP, Math.min(ay, ay + dy) - GAP, Math.min(az, az + dz) - GAP];
      const hi = [Math.max(ax, ax + dx) + GAP, Math.max(ay, ay + dy) + GAP, Math.max(az, az + dz) + GAP];
      const on = [];
      for (let cx = Math.floor(lo[0] / CELL); cx <= Math.floor(hi[0] / CELL); cx++) {
        for (let cy = Math.floor(lo[1] / CELL); cy <= Math.floor(hi[1] / CELL); cy++) {
          for (let cz = Math.floor(lo[2] / CELL); cz <= Math.floor(hi[2] / CELL); cz++) {
            for (const p of grid.get(`${cx},${cy},${cz}`) || []) {
              if (p.node === model.L[r.t] || p.i === id(a) || p.i === id(b)) continue;
              const px = P[p.v * 3] - ax, py = P[p.v * 3 + 1] - ay, pz = P[p.v * 3 + 2] - az;
              const s = (px * dx + py * dy + pz * dz) / L2;
              if (s <= 0.01 || s >= 0.99) continue;
              const off = Math.hypot(px - s * dx, py - s * dy, pz - s * dz);
              // Near the edge, and not further off it than a quarter of its length.
              if (off > GAP || off * off > L2 / 16) continue;
              if (!on.some((o) => o.i === p.i)) on.push({ v: p.v, i: p.i, s });
            }
          }
        }
      }
      if (!on.length) continue;
      on.sort((p, q) => p.s - q.s);
      splits.set(r.t * 3 + r.k, on);
      points += on.length;
    }
    if (splits.size) {
      const T2 = [], O2 = [], G2 = [], L2a = [], M2 = [], K2 = new Map(), X2 = new Set();
      const put = (t, a, b, c) => {
        const nt = T2.length / 3;
        T2.push(a, b, c); G2.push(model.G[t]); O2.push(model.O[t]); L2a.push(model.L[t]); M2.push(model.M[t]);
        if (kindOf.has(t)) K2.set(nt, [kindOf.get(t), mountIx.get(t)]);
        if (NOT_HERS.has(t)) X2.add(nt);
      };
      for (let t = 0; t < nf; t++) {
        const v = [T[t * 3], T[t * 3 + 1], T[t * 3 + 2]];
        const k = [0, 1, 2].find((q) => splits.has(t * 3 + q));
        if (k === undefined) { put(t, ...v); continue; }
        // One edge split (the first, if a face has two open edges split: the
        // other is left to a later build); a fan from the far corner.
        const a = v[k], b = v[(k + 1) % 3], c = v[(k + 2) % 3];
        const chain = [a];
        for (const p of splits.get(t * 3 + k)) {
          const w = P.length / 3;
          P.push(P[p.v * 3], P[p.v * 3 + 1], P[p.v * 3 + 2]);
          model.N.push(model.N[a * 3], model.N[a * 3 + 1], model.N[a * 3 + 2]);
          if (model.NS && model.NS.length === w * 3) model.NS.push(model.NS[p.v * 3], model.NS[p.v * 3 + 1], model.NS[p.v * 3 + 2]);
          UV.push(UV[a * 2] + (UV[b * 2] - UV[a * 2]) * p.s, UV[a * 2 + 1] + (UV[b * 2 + 1] - UV[a * 2 + 1]) * p.s);
          chain.push(w);
        }
        chain.push(b);
        for (let q = 0; q + 1 < chain.length; q++) put(t, chain[q], chain[q + 1], c);
      }
      model.T = T2; model.O = O2; model.G = G2; model.L = L2a; model.M = M2;
      remap(K2, X2);
      rebuildKinds();
    }
    console.log(`seams: ${splits.size} open edges of her hull split at ${points} points of the piece beside them`);
  }

  // Her decks and her sides cut small, so her paint goes face by face.
  {
    const AMAX = cfg.amax ?? 0.6;
    const { P, UV } = model;
    const area = (T, t) => {
      if (kindOf.has(t) || NOT_HERS.has(t)) return 0;
      const a = T[t * 3] * 3, b = T[t * 3 + 1] * 3, c = T[t * 3 + 2] * 3;
      const ux = P[b] - P[a], uy = P[b + 1] - P[a + 1], uz = P[b + 2] - P[a + 2];
      const vx = P[c] - P[a], vy = P[c + 1] - P[a + 1], vz = P[c + 2] - P[a + 2];
      const nx = uy * vz - uz * vy, ny = uz * vx - ux * vz, nz = ux * vy - uy * vx, l = Math.hypot(nx, ny, nz);
      return ny > 0.85 * l || HULL_PIECES.has(model.L[t]) ? l / 2 : 0;
    };
    const len2 = (a, b) => (P[a * 3] - P[b * 3]) ** 2 + (P[a * 3 + 1] - P[b * 3 + 1]) ** 2 + (P[a * 3 + 2] - P[b * 3 + 2]) ** 2;
    const key = (a, b) => (a < b ? a * 4194304 + b : b * 4194304 + a);
    // `weldHalves`: an edge is cut where it lies, not by its points' numbers.
    // Two plates meeting along the same line on points of their own (a seam
    // in the model's texture) were cut one side and not the other, and the
    // point added on the one stood in the other's edge: a hairline crack
    // along her side. (Each side still gets its own point at the middle.)
    const posIds = new Map(), posOf = [];
    const pos = (v) => {
      if (!cfg.weldHalves) return v;
      if (posOf[v] !== undefined) return posOf[v];
      const k = `${Math.round(P[v * 3] * 2000)},${Math.round(P[v * 3 + 1] * 2000)},${Math.round(P[v * 3 + 2] * 2000)}`;
      let id = posIds.get(k);
      if (id === undefined) { id = posIds.size; posIds.set(k, id); }
      return (posOf[v] = id);
    };
    const cutKey = (a, b) => key(pos(a), pos(b));
    let made = 0;
    for (let pass = 0; pass < 16; pass++) {
      const T = model.T, nf = T.length / 3;
      const cut = new Map(), mids = new Map();
      for (let t = 0; t < nf; t++) {
        if (area(T, t) <= AMAX) continue;
        const v = [T[t * 3], T[t * 3 + 1], T[t * 3 + 2]];
        let e = 0;
        for (let k = 1; k < 3; k++) if (len2(v[k], v[(k + 1) % 3]) > len2(v[e], v[(e + 1) % 3])) e = k;
        cut.set(cutKey(v[e], v[(e + 1) % 3]), -1);
      }
      if (!cut.size) break;
      const mid = (a, b) => {
        const k = key(a, b);
        let w = mids.get(k);
        if (w >= 0) return w;
        w = P.length / 3;
        P.push((P[a * 3] + P[b * 3]) / 2, (P[a * 3 + 1] + P[b * 3 + 1]) / 2, (P[a * 3 + 2] + P[b * 3 + 2]) / 2);
        model.N.push(0, 1, 0);
        UV.push((UV[a * 2] + UV[b * 2]) / 2, (UV[a * 2 + 1] + UV[b * 2 + 1]) / 2);
        mids.set(k, w);
        return w;
      };
      const T2 = [], O2 = [], G2 = [], L2 = [], M2 = [], K2 = new Map(), X2 = new Set();
      const put = (t, a, b, c) => {
        const nt = T2.length / 3;
        T2.push(a, b, c); G2.push(model.G[t]); O2.push(model.O[t]); L2.push(model.L[t]); M2.push(model.M[t]);
        if (kindOf.has(t)) K2.set(nt, [kindOf.get(t), mountIx.get(t)]);
        if (NOT_HERS.has(t)) X2.add(nt);
      };
      for (let t = 0; t < nf; t++) {
        const v = [T[t * 3], T[t * 3 + 1], T[t * 3 + 2]];
        const on = [0, 1, 2].map((k) => cut.has(cutKey(v[k], v[(k + 1) % 3])));
        const n = on.filter(Boolean).length;
        if (!n) { put(t, ...v); continue; }
        let r = on.indexOf(true);
        if (n === 2 && !on[(r + 1) % 3]) r = (r + 2) % 3;
        const [a, b, c] = [v[r], v[(r + 1) % 3], v[(r + 2) % 3]];
        const ab = mid(a, b);
        if (n === 1) { put(t, a, ab, c); put(t, ab, b, c); } else if (n === 2) {
          const bc = mid(b, c);
          put(t, ab, b, bc); put(t, a, ab, bc); put(t, a, bc, c);
        } else {
          const bc = mid(b, c), ca = mid(c, a);
          put(t, a, ab, ca); put(t, ab, b, bc); put(t, ca, bc, c); put(t, ab, bc, ca);
        }
        made += n;
      }
      model.T = T2; model.O = O2; model.G = G2; model.L = L2; model.M = M2;
      remap(K2, X2);
    }
    rebuildKinds();
    console.log(`decks: cut to ${AMAX} m2 a face, ${made} edges halved, ${model.T.length / 3} triangles`);
  }

  // ---- her paint ---------------------------------------------------------------------
  // MARK=n,m: those pieces of the model painted red, to find them in a picture.
  const MARK = (process.env.MARK || '').split(',').filter(Boolean).map(Number);
  const PAINTS = MARK.length ? { ...cfg.paints, mark: 0xff2020 } : cfg.paints;
  const PAINT_IDS = Object.keys(PAINTS);
  const PI = Object.fromEntries(PAINT_IDS.map((k, i) => [k, i]));
  const nTri = model.T.length / 3;
  const lab = new Uint8Array(nTri);
  // Her weather deck, metre by metre along her: the height where most of
  // the area that looks up lies in the strip along her side (the outer
  // half of her breadth, where few deckhouses reach), whatever piece of the
  // model draws it. A face's `deckY` (null where she has no deck to read):
  // for a paint that planks her weather deck and not the roofs over it.
  const DECK_Y = (() => {
    // Only the top of what looks up, cell by cell (a quarter metre across,
    // a metre along): a deck the model draws inside her, under her weather
    // deck, is never seen from over her and is not counted.
    const n = HB.length, bins = Array.from({ length: n }, () => new Map());
    const top = new Map();
    const P = model.P;
    // Her sheer, station by station: the top of the plating that stands at
    // her side. Her weather deck is not over it -- what is (a boat deck, a
    // bridge's wings reaching out over her side) is not her weather deck.
    const SHEER = new Float32Array(n).fill(-Infinity);
    for (let t = 0; t < nTri; t++) {
      if (kindOf.has(t) || NOT_HERS.has(t)) continue;
      const v = [model.T[t * 3] * 3, model.T[t * 3 + 1] * 3, model.T[t * 3 + 2] * 3];
      const [a, b, c] = v;
      const ux = P[b] - P[a], uy = P[b + 1] - P[a + 1], uz = P[b + 2] - P[a + 2];
      const vx = P[c] - P[a], vy = P[c + 1] - P[a + 1], vz = P[c + 2] - P[a + 2];
      const nx = uy * vz - uz * vy, ny = uz * vx - ux * vz, nz = ux * vy - uy * vx;
      const l = Math.hypot(nx, ny, nz);
      if (!l || Math.abs(ny) > 0.35 * l) continue;
      for (const q of v) {
        const i = Math.round(P[q + 2] + LOA / 2);
        if (i < 0 || i >= n || P[q + 1] > DECK_TOP || P[q + 1] < WATERLINE) continue;
        const hb = DB[i] || HB[i];
        if (Math.abs(P[q]) > hb - 0.35) SHEER[i] = Math.max(SHEER[i], P[q + 1]);
      }
    }
    // Smoothed a little: a station whose points fell between her frames
    // takes its neighbours' height.
    const sheerAt = (i) => { let m = -Infinity; for (let k = Math.max(0, i - 2); k <= Math.min(n - 1, i + 2); k++) m = Math.max(m, SHEER[k]); return m; };
    const SHEER_S = Array.from({ length: n }, (_, i) => sheerAt(i));
    for (let t = 0; t < nTri; t++) {
      if (kindOf.has(t)) continue;
      const a = model.T[t * 3] * 3, b = model.T[t * 3 + 1] * 3, c = model.T[t * 3 + 2] * 3;
      const ux = P[b] - P[a], uy = P[b + 1] - P[a + 1], uz = P[b + 2] - P[a + 2];
      const vx = P[c] - P[a], vy = P[c + 1] - P[a + 1], vz = P[c + 2] - P[a + 2];
      const nx = uy * vz - uz * vy, ny = uz * vx - ux * vz, nz = ux * vy - uy * vx;
      const l = Math.hypot(nx, ny, nz);
      if (!l || Math.abs(ny) < 0.85 * l) continue;
      const cx = (P[a] + P[b] + P[c]) / 3, cy = (P[a + 1] + P[b + 1] + P[c + 1]) / 3, cz = (P[a + 2] + P[b + 2] + P[c + 2]) / 3;
      // Not the ledge along the top of a belt, a metre over the water.
      if (cy < WATERLINE + (cfg.deckMin ?? 1.5)) continue;
      const i = Math.round(cz + LOA / 2);
      if (i < 0 || i >= n) continue;
      // The outer part of her breadth only: a boat deck or a shelter deck
      // amidships reaches out over much of her, seldom to her side.
      const hb = DB[i] || HB[i];
      if (Math.abs(cx) < 0.68 * hb || Math.abs(cx) > hb + 0.2) continue;
      if (Number.isFinite(SHEER_S[i]) && cy > SHEER_S[i] + 0.3) continue;
      const key = i * 4096 + Math.round(cx * 4) + 2048;
      const o = top.get(key);
      if (!o || cy > o.y + 0.15) top.set(key, { i, y: cy, a: l / 2 });
      else if (Math.abs(cy - o.y) <= 0.15) o.a += l / 2;
    }
    for (const { i, y, a } of top.values()) {
      const h = Math.round(y * 10);
      bins[i].set(h, (bins[i].get(h) || 0) + Math.min(a, 1));
    }
    const out = new Array(n).fill(null);
    for (let i = 0; i < n; i++) {
      // Three metres' worth, so one station's stray platform does not win.
      const m = new Map();
      for (let j = Math.max(0, i - 1); j <= Math.min(n - 1, i + 1); j++) for (const [h, w] of bins[j]) m.set(h, (m.get(h) || 0) + w);
      let best = null, bw = 0.15;
      for (const [h, w] of m) {
        // Spread over its neighbours a decimetre either side: a deck with camber.
        const s = w + 0.5 * ((m.get(h - 1) || 0) + (m.get(h + 1) || 0));
        if (s > bw) { bw = s; best = h / 10; }
      }
      out[i] = best;
    }
    // And the middle of seven metres of it: a station or two that read
    // something lower and broader beside her deck go with their neighbours,
    // and a real step in her deck (a forecastle's break) stays where it is.
    const med = out.map((_, i) => {
      const w = out.slice(Math.max(0, i - 3), i + 4).filter((v) => v !== null).sort((a, b) => a - b);
      return out[i] === null || !w.length ? out[i] : w[w.length >> 1];
    });
    // A run of stations standing well over the deck on both sides of it is
    // something built on her deck and out to her side -- a hangar, a bridge
    // -- whose roof was read: her deck runs on under it, at the lower of the
    // two heights either side (a forecastle's break may fall under it).
    for (let pass = 0; pass < 4; pass++) {
      const runs = [];
      for (let i = 0; i < n; i++) {
        if (med[i] === null) continue;
        const r = runs[runs.length - 1];
        if (r && r.b === i - 1 && Math.abs(med[i] - med[i - 1]) < 0.8) r.b = i;
        else runs.push({ a: i, b: i });
      }
      let changed = false;
      for (let k = 1; k + 1 < runs.length; k++) {
        const r = runs[k], lv = med[r.a], before = med[runs[k - 1].b], after = med[runs[k + 1].a];
        // And a short run well under the deck both sides of it is a well or a
        // hatch read in place of her deck (the Algerie's quarterdeck): her
        // deck runs on over it, at the lower of the two heights either side.
        const dip = r.b - r.a + 1 <= 0.08 * LOA && lv < before - 1.2 && lv < after - 1.2;
        if (!dip && (r.b - r.a + 1 > 0.3 * LOA || lv < before + 1.2 || lv < after + 1.2)) continue;
        const to = Math.min(before, after);
        for (let i = r.a; i <= r.b; i++) med[i] = to;
        changed = true;
      }
      if (!changed) break;
    }
    // deckRuns: [{ z: [from, to], y }]: her deck's height given by hand over
    // a run of stations, where the reading took a ledge (the top of her
    // bulges, the New Mexico's) for her deck.
    for (const r of cfg.deckRuns || []) {
      for (let i = 0; i < n; i++) if (i - LOA / 2 >= r.z[0] && i - LOA / 2 <= r.z[1]) med[i] = r.y;
    }
    return med;
  })();
  if (process.env.DECKPROF) console.log('DECKPROF', DECK_Y.map((v, i) => `${(i - LOA / 2).toFixed(0)}:${v === null ? '-' : v.toFixed(1)}`).join(' '));
  const deckYAt = (z) => DECK_Y[Math.max(0, Math.min(DECK_Y.length - 1, Math.round(z + LOA / 2)))];
  const faceInfo = (t) => {
    const P = model.P, a = model.T[t * 3] * 3, b = model.T[t * 3 + 1] * 3, c = model.T[t * 3 + 2] * 3;
    const cx = (P[a] + P[b] + P[c]) / 3, cy = (P[a + 1] + P[b + 1] + P[c + 1]) / 3, cz = (P[a + 2] + P[b + 2] + P[c + 2]) / 3;
    const ux = P[b] - P[a], uy = P[b + 1] - P[a + 1], uz = P[b + 2] - P[a + 2];
    const vx = P[c] - P[a], vy = P[c + 1] - P[a + 1], vz = P[c + 2] - P[a + 2];
    const nx = uy * vz - uz * vy, ny = uz * vx - ux * vz, nz = ux * vy - uy * vx;
    const l = Math.hypot(nx, ny, nz) || 1;
    return {
      cx, cy, cz, ny: ny / l, up: Math.abs(ny) > 0.75 * l, down: ny < -0.9 * l, shell: isShell(t), node: model.L[t], mat: model.M[t],
      kind: kindOf.get(t) || null, hull: HULL_PIECES.has(model.L[t]), half: DB[Math.max(0, Math.min(DB.length - 1, Math.round(cz + LOA / 2)))] || hbAt(cz), deckY: deckYAt(cz),
    };
  };
  for (let t = 0; t < nTri; t++) {
    const k = MARK.includes(model.L[t]) ? 'mark' : cfg.paint(faceInfo(t));
    if (!(k in PI)) throw new Error(`no paint ${k}`);
    lab[t] = PI[k];
  }
  // `unfight: { lift, tol }`: a face of her hull lying in the plane of
  // another, over it -- a steel plate, a hatch's top or a fitting's foot the
  // model lays right on her planking, a door on a wall, a platform drawn
  // twice -- fought it for the screen and flickered in patches. Of each such
  // pair the one that ranks lower (her deck's own paint, `cfg.deckPaints[0]`,
  // ranks first, then the bigger face) is given points of its own and stood
  // `lift` metres (2 cm: her points are kept to the centimetre) off it, up
  // if it lies flat, else out along its face.
  if (cfg.unfight) {
    const LIFT = cfg.unfight.lift ?? 0.02, TOL = cfg.unfight.tol ?? 0.006;
    const P = model.P, T = model.T, UV = model.UV, DECK_PI = PI[(cfg.deckPaints || [])[0]];
    const info = new Array(nTri), C = 1.0, cells = new Map();
    for (let t = 0; t < nTri; t++) {
      if (kindOf.get(t)) continue;
      const a = T[t * 3] * 3, b = T[t * 3 + 1] * 3, c = T[t * 3 + 2] * 3;
      const ux = P[b] - P[a], uy = P[b + 1] - P[a + 1], uz = P[b + 2] - P[a + 2], vx = P[c] - P[a], vy = P[c + 1] - P[a + 1], vz = P[c + 2] - P[a + 2];
      const nx = uy * vz - uz * vy, ny = uz * vx - ux * vz, nz = ux * vy - uy * vx, l = Math.hypot(nx, ny, nz);
      if (l < 1e-6) continue;
      const n = [nx / l, ny / l, nz / l];
      // Its plane, the way round that has the larger part of it positive, and the axis it is seen along.
      const ax = Math.abs(n[0]) >= Math.abs(n[1]) && Math.abs(n[0]) >= Math.abs(n[2]) ? 0 : Math.abs(n[1]) >= Math.abs(n[2]) ? 1 : 2;
      const sg = n[ax] < 0 ? -1 : 1;
      const d = sg * (n[0] * P[a] + n[1] * P[a + 1] + n[2] * P[a + 2]);
      const lo = [0, 1, 2].map((k) => Math.min(P[a + k], P[b + k], P[c + k])), hi = [0, 1, 2].map((k) => Math.max(P[a + k], P[b + k], P[c + k]));
      info[t] = { area: l / 2, n, ax, sg, d, lo, hi };
      const span = [0, 1, 2].map((k) => Math.floor(hi[k] / C) - Math.floor(lo[k] / C) + 1);
      if (span[0] * span[1] * span[2] > 600) continue;
      const nk = n.map((v) => Math.round(v * sg * 20)).join(',');
      for (let i = Math.floor(lo[0] / C); i <= Math.floor(hi[0] / C); i++) for (let j = Math.floor(lo[1] / C); j <= Math.floor(hi[1] / C); j++) for (let k = Math.floor(lo[2] / C); k <= Math.floor(hi[2] / C); k++) for (const h of [0, 0.5]) {
        // Two grids of plane offsets, the second half a step on, so faces either side of a step's edge meet in one.
        const key = `${nk}|${h}:${Math.floor(d / 0.05 + h)}|${i},${j},${k}`;
        let Lc = cells.get(key); if (!Lc) cells.set(key, (Lc = [])); Lc.push(t);
      }
    }
    // Is (p, q) -- a point in the two axes other than face t's own -- well inside face t?
    const inside = (t, p, q) => {
      const ax = info[t].ax, u = (ax + 1) % 3, v = (ax + 2) % 3;
      const a = T[t * 3] * 3, b = T[t * 3 + 1] * 3, c = T[t * 3 + 2] * 3;
      const den = (P[b + v] - P[c + v]) * (P[a + u] - P[c + u]) + (P[c + u] - P[b + u]) * (P[a + v] - P[c + v]);
      if (Math.abs(den) < 1e-12) return false;
      const s = ((P[b + v] - P[c + v]) * (p - P[c + u]) + (P[c + u] - P[b + u]) * (q - P[c + v])) / den;
      const r = ((P[c + v] - P[a + v]) * (p - P[c + u]) + (P[a + u] - P[c + u]) * (q - P[c + v])) / den;
      return s > 0.02 && r > 0.02 && s + r < 0.98;
    };
    const samples = (t, ax) => {
      const u = (ax + 1) % 3, v = (ax + 2) % 3, a = T[t * 3] * 3, b = T[t * 3 + 1] * 3, c = T[t * 3 + 2] * 3;
      const cu = (P[a + u] + P[b + u] + P[c + u]) / 3, cv = (P[a + v] + P[b + v] + P[c + v]) / 3;
      return [[cu, cv], ...[a, b, c].map((p) => [cu + (P[p + u] - cu) * 0.6, cv + (P[p + v] - cv) * 0.6])];
    };
    const rank = (t) => [lab[t] === DECK_PI ? 0 : 1, -info[t].area, t];
    const before = (s, t) => { const A = rank(s), B = rank(t); for (let k = 0; k < 3; k++) if (A[k] !== B[k]) return A[k] < B[k]; return false; };
    const under = new Map(); // a face -> how many faces it lies on
    const base = new Set(); // faces something lies on
    const seen = new Set();
    let pairs = 0;
    for (const Lc of cells.values()) for (let i = 0; i < Lc.length; i++) for (let j = i + 1; j < Lc.length; j++) {
      const s = Lc[i], t = Lc[j];
      const key = s < t ? s * nTri + t : t * nTri + s;
      if (seen.has(key)) continue; seen.add(key);
      const A = info[s], B = info[t];
      if (A.ax !== B.ax || Math.abs(A.d - B.d) > TOL) continue;
      const dot = A.n[0] * B.n[0] + A.n[1] * B.n[1] + A.n[2] * B.n[2];
      if (Math.abs(dot) < 0.9995) continue;
      // A plate's two sides drawn back to back on the same corners in one paint are made one face later.
      if (dot < 0 && lab[s] === lab[t] && [0, 1, 2].every((k) => [0, 1, 2].some((m) => [0, 1, 2].every((c) => Math.abs(P[T[s * 3 + k] * 3 + c] - P[T[t * 3 + m] * 3 + c]) < 1e-3)))) continue;
      if ([0, 1, 2].some((k) => A.hi[k] < B.lo[k] - TOL || B.hi[k] < A.lo[k] - TOL)) continue;
      // Every corner of each within TOL of the other's plane.
      let flat = true;
      for (const [f, g] of [[s, t], [t, s]]) for (let k = 0; k < 3 && flat; k++) {
        const v = T[f * 3 + k] * 3, G = info[g];
        if (Math.abs(G.sg * (G.n[0] * P[v] + G.n[1] * P[v + 1] + G.n[2] * P[v + 2]) - G.d) > TOL) flat = false;
      }
      if (!flat) continue;
      if (!samples(t, A.ax).some(([p, q]) => inside(s, p, q)) && !samples(s, A.ax).some(([p, q]) => inside(t, p, q))) continue;
      pairs++;
      const top = before(s, t) ? t : s;
      under.set(top, (under.get(top) || 0) + 1);
      base.add(top === s ? t : s);
    }
    // A plate goes up whole: every face of it, joined corner to corner in its
    // plane, by one lift (lifted alone, a
    // face left a slit at its edge the deck under it showed through), but
    // never the faces it lies on.
    {
      const byPoint = new Map();
      for (let t = 0; t < nTri; t++) if (info[t]) for (let k = 0; k < 3; k++) { const v = T[t * 3 + k]; let L = byPoint.get(v); if (!L) byPoint.set(v, (L = [])); L.push(t); }
      const done = new Set();
      for (const t0 of [...under.keys()]) {
        if (done.has(t0)) continue;
        const A = info[t0], comp = [t0], stack = [t0];
        done.add(t0);
        while (stack.length) {
          const t = stack.pop();
          for (let k = 0; k < 3; k++) for (const u of byPoint.get(T[t * 3 + k]) || []) {
            if (done.has(u)) continue;
            const B = info[u];
            if (B.ax !== A.ax || Math.abs(B.d - A.d) > TOL || Math.abs(A.n[0] * B.n[0] + A.n[1] * B.n[1] + A.n[2] * B.n[2]) < 0.9995) continue;
            if (base.has(u) && !under.has(u)) continue;
            done.add(u); comp.push(u); stack.push(u);
          }
        }
        // One lift, however many faces it lies on: by their number (as it was
        // until 23 Dec 2026) the bare backs of the California's planked decks,
        // one sheet over 145 small faces, went up 2.9 m and hung over her
        // forecastle, through her turret.
        const k = 1;
        for (const t of comp) under.set(t, k);
      }
    }
    const own = new Map(); // `${point},${lift}` -> its new point
    for (const [t, k] of under) {
      // A flat face (a deck's, wound either way up: some are turned over later) goes up; any other out along its face.
      const n = info[t].ax === 1 ? [0, 1, 0] : info[t].n, by = LIFT * k;
      for (let q = 0; q < 3; q++) {
        const v = T[t * 3 + q], key = `${v},${k},${n.map((x) => x.toFixed(3))}`;
        let w = own.get(key);
        if (w === undefined) {
          w = P.length / 3; own.set(key, w);
          P.push(P[v * 3] + n[0] * by, P[v * 3 + 1] + n[1] * by, P[v * 3 + 2] + n[2] * by);
          model.N.push(model.N[v * 3], model.N[v * 3 + 1], model.N[v * 3 + 2]);
          if (model.NS && model.NS.length === w * 3) model.NS.push(model.NS[v * 3], model.NS[v * 3 + 1], model.NS[v * 3 + 2]);
          UV.push(UV[v * 2], UV[v * 2 + 1]);
        }
        T[t * 3 + q] = w;
      }
    }
    console.log(`unfight: ${pairs} faces lying in one another, ${under.size} stood ${LIFT} m off them`);
  }
  const PAL = { lab, cent: PAINT_IDS.map((k) => hex(PAINTS[k])) };
  const PALETTE = PAL.cent.map((c) => c.map((v) => Math.round(toLin(v) * 255)));

  /** A mesh of the triangles `pick` picks, painted by palette index a triangle. */
  function subMeshOf(pick) {
    const map = new Map();
    const P = [], T = [], C = [], LF = [];
    for (let t = 0; t < nTri; t++) {
      if (!pick(t)) continue;
      for (let k = 0; k < 3; k++) {
        const v = model.T[t * 3 + k];
        let w = map.get(v);
        if (w === undefined) { w = P.length / 3; map.set(v, w); P.push(model.P[v * 3], model.P[v * 3 + 1], model.P[v * 3 + 2]); }
        T.push(w);
      }
      C.push(PAL.lab[t]);
      LF.push(model.L[t]);
    }
    return { P, T, C, LF };
  }

  // ---- welding, decimating, and her normals ---------------------------------------
  function weldPainted(m) {
    const at = new Map();
    const posId = (v) => {
      const key = `${Math.round(m.P[v * 3] * 2000)},${Math.round(m.P[v * 3 + 1] * 2000)},${Math.round(m.P[v * 3 + 2] * 2000)}`;
      let id = at.get(key);
      if (id === undefined) { id = at.size; at.set(key, id); }
      return id;
    };
    const nf = m.T.length / 3;
    const ids = new Int32Array(m.T.length);
    for (let i = 0; i < m.T.length; i++) ids[i] = posId(m.T[i]);
    const seen = new Map();
    const keep = new Uint8Array(nf), two = m.S0 ? Uint8Array.from(m.S0) : new Uint8Array(nf);
    const upness = (t) => {
      const [x, y, z] = faceNormal(m, m.T[t * 3], m.T[t * 3 + 1], m.T[t * 3 + 2]);
      return y / (Math.hypot(x, y, z) || 1);
    };
    for (let t = 0; t < nf; t++) {
      const a = ids[t * 3], b = ids[t * 3 + 1], c = ids[t * 3 + 2];
      if (a === b || b === c || a === c) continue;
      const key = [a, b, c].sort((x, y) => x - y).join(',');
      const was = seen.get(key);
      if (was !== undefined) {
        const better = upness(t) > upness(was) + 0.01
          || (Math.abs(upness(t) - upness(was)) <= 0.01 && m.turned && m.turned[was] && !m.turned[t]);
        if (better) { keep[was] = 0; keep[t] = 1; two[t] = 1; seen.set(key, t); } else two[was] = 1;
        continue;
      }
      seen.set(key, t);
      keep[t] = 1;
    }
    const map = new Map();
    const P = [], paint = [], T = [], pid = [];
    for (let t = 0; t < nf; t++) {
      if (!keep[t]) continue;
      const pk = m.C[t] * 2 + two[t];
      for (let k = 0; k < 3; k++) {
        const v = m.T[t * 3 + k];
        const key = ids[t * 3 + k] * 128 + pk;
        let w = map.get(key);
        if (w === undefined) { w = P.length / 3; map.set(key, w); P.push(m.P[v * 3], m.P[v * 3 + 1], m.P[v * 3 + 2]); paint.push(pk); pid.push(ids[t * 3 + k]); }
        T.push(w);
      }
    }
    // A point where two colours meet: each colour is welded apart, so left
    // free the two sides of a paint edge are thinned out each its own way and
    // part, the edge going ragged and a slit opening along it.
    const colours = new Map();
    for (let w = 0; w < pid.length; w++) {
      const c = paint[w] >> 1, had = colours.get(pid[w]);
      colours.set(pid[w], had === undefined ? c : had === c ? c : -1);
    }
    const seam = Uint8Array.from(pid, (q) => (colours.get(q) === -1 ? 1 : 0));
    return { P, N: new Array(P.length).fill(0), T, paint, seam };
  }
  function reduce(m, target, error, flags = [], pinned = null) {
    const w = weldPainted(m);
    // Her model exactly as drawn: nothing thinned out of it unless a ship asks.
    const ratio = cfg.decimate && !(process.env.FINE && m.T.length / 3 > 40000) ? Math.min(1, target / (w.T.length / 3)) : 1;
    let lock = null;
    if (pinned || cfg.lockSeams) {
      lock = new Uint8Array(w.P.length / 3);
      for (let v = 0; v < lock.length; v++) {
        lock[v] = (pinned && pinned(w.P[v * 3], w.P[v * 3 + 1], w.P[v * 3 + 2])) || (cfg.lockSeams && w.seam[v]) ? 1 : 0;
      }
      // `pinFine: m` (hull only): every point on an edge shorter than m kept.
      // Thinned, a railing's tubes a few centimetres round were folded flat
      // into sheets between its stanchions (the Revenge's).
      if (pinned && cfg.pinFine) {
        const L2 = cfg.pinFine ** 2, P = w.P, T = w.T;
        const d2 = (a, b) => (P[a * 3] - P[b * 3]) ** 2 + (P[a * 3 + 1] - P[b * 3 + 1]) ** 2 + (P[a * 3 + 2] - P[b * 3 + 2]) ** 2;
        let n = 0;
        for (let t = 0; t < T.length; t += 3) for (let k = 0; k < 3; k++) {
          const a = T[t + k], b = T[t + (k + 1) % 3];
          if (d2(a, b) < L2) { n += !lock[a] + !lock[b]; lock[a] = lock[b] = 1; }
        }
        console.log(`pinFine: ${n} points on edges under ${cfg.pinFine} m kept`);
      }
    }
    // `pinBoxes` (hull only): faces wholly inside a `whole` box are not handed to the
    // thinning at all, so its pruning can't take small loose bits there (an
    // anchor cable's links, each a ring of its own); they are put back after,
    // on the same points (every point in a box is locked, so it stays put).
    let whole = null;
    const wholeBoxes = (cfg.pinBoxes || []).filter((b) => b.whole);
    if (pinned && wholeBoxes.length && ratio < 1) {
      const inAny = (v) => wholeBoxes.some((b) => inBox(b, w.P[v * 3], w.P[v * 3 + 1], w.P[v * 3 + 2]));
      const keepT = [], restT = [];
      for (let t = 0; t < w.T.length; t += 3) {
        const tri = [w.T[t], w.T[t + 1], w.T[t + 2]];
        (tri.every(inAny) ? keepT : restT).push(...tri);
      }
      whole = keepT;
      w.T = restT;
    }
    const d = ratio < 1 ? decimateWith(MeshoptSimplifier, w, ratio, error, 0, flags, lock) : w;
    if (whole && whole.length) {
      // `thin: r` on the box: its faces thinned by themselves to r of them,
      // never past 2 cm and never pruned, the points they share with the rest
      // of her held.
      const thin = wholeBoxes[0].thin;
      let k2 = { P: w.P, T: whole, paint: w.paint };
      if (thin && thin < 1) {
        const shared = new Uint8Array(w.P.length / 3);
        for (const v of w.T) shared[v] = 1;
        k2 = decimateWith(MeshoptSimplifier, { P: w.P, N: w.N, T: whole, paint: w.paint }, thin, 1e-4, 0, [], shared); // 1e-4 of her size: 2 cm
      }
      // A point is welded once a paint, so it is found again by where it is
      // and its paint (by place alone a plank took its steel twin's paint).
      const at = new Map(), key = (m, v) => `${m.P[v * 3]},${m.P[v * 3 + 1]},${m.P[v * 3 + 2]},${m.paint[v]}`;
      for (let v = 0; v < d.P.length / 3; v++) at.set(key(d, v), v);
      for (const v of k2.T) {
        const k = key(k2, v);
        let u = at.get(k);
        if (u === undefined) {
          u = d.P.length / 3; at.set(k, u);
          d.P.push(k2.P[v * 3], k2.P[v * 3 + 1], k2.P[v * 3 + 2]); d.N.push(0, 0, 0); d.paint.push(k2.paint[v]);
        }
        d.T.push(u);
      }
      console.log(`pinBoxes: ${whole.length / 3} faces kept out of her thinning, ${k2.T.length / 3} put back`);
    }
    const C = [], S = [];
    for (let t = 0; t < d.T.length / 3; t++) { const pk = d.paint[d.T[t * 3]]; C.push(pk >> 1); S.push(pk & 1); }
    return { P: d.P, T: d.T, C, S };
  }
  function creaseNormals(m, deg = 38) {
    const { P, T, C } = m;
    const nf = T.length / 3;
    const fn = new Float32Array(nf * 3);
    for (let t = 0; t < nf; t++) {
      const [x, y, z] = faceNormal(m, T[t * 3], T[t * 3 + 1], T[t * 3 + 2]);
      fn[t * 3] = x; fn[t * 3 + 1] = y; fn[t * 3 + 2] = z;
    }
    const cos = Math.cos((deg * Math.PI) / 180);
    const unit = (t) => { const l = Math.hypot(fn[t * 3], fn[t * 3 + 1], fn[t * 3 + 2]) || 1; return [fn[t * 3] / l, fn[t * 3 + 1] / l, fn[t * 3 + 2] / l]; };
    const round = new Map();
    for (let t = 0; t < nf; t++) for (let k = 0; k < 3; k++) {
      const v = T[t * 3 + k];
      if (!round.has(v)) round.set(v, []);
      round.get(v).push(t);
    }
    const P2 = [], N2 = [], T2 = new Array(T.length), keyOf = new Map();
    for (let t = 0; t < nf; t++) {
      const ut = unit(t);
      for (let k = 0; k < 3; k++) {
        const v = T[t * 3 + k];
        let nx = 0, ny = 0, nz = 0;
        for (const u of round.get(v)) {
          if (C[u] !== C[t]) continue;
          const uu = unit(u);
          if (uu[0] * ut[0] + uu[1] * ut[1] + uu[2] * ut[2] < cos) continue;
          nx += fn[u * 3]; ny += fn[u * 3 + 1]; nz += fn[u * 3 + 2];
        }
        const l = Math.hypot(nx, ny, nz) || 1;
        nx /= l; ny /= l; nz /= l;
        const key = `${v},${C[t]},${Math.round(nx * 40)},${Math.round(ny * 40)},${Math.round(nz * 40)}`;
        let w = keyOf.get(key);
        if (w === undefined) { w = P2.length / 3; keyOf.set(key, w); P2.push(P[v * 3], P[v * 3 + 1], P[v * 3 + 2]); N2.push(nx, ny, nz); }
        T2[t * 3 + k] = w;
      }
    }
    return { P: P2, N: N2, T: T2, C, S: m.S };
  }

  // ---- her rigging, as wires ------------------------------------------------------
  // A model's stays and aerials are often a flat ribbon a face wide, which is
  // seen only from abeam of it: from anywhere else it breaks up into dashes
  // hanging in the sky. Each run is drawn again as a round tube along its own
  // line, following its sag: points binned along the run, the middle of each
  // bin a point of the tube, as thick as the run is (`r` at least, `max` at
  // most). A run that is no line (a spreader, a frame) stays as it was.
  function tubeWires(m, opt) {
    const rMin = opt.r ?? 0.02, rMax = opt.max ?? 0.06, SIDES = 6;
    // A ring of SIDES points round `at`, square across the line a -> b.
    const ring = (P, a, b, at, r) => {
      let t = [b[0] - a[0], b[1] - a[1], b[2] - a[2]]; const tl = Math.hypot(...t) || 1; t = t.map((c) => c / tl);
      const n = Math.abs(t[1]) < 0.9 ? [0, 1, 0] : [1, 0, 0];
      let e1 = [t[1] * n[2] - t[2] * n[1], t[2] * n[0] - t[0] * n[2], t[0] * n[1] - t[1] * n[0]]; const l1 = Math.hypot(...e1); e1 = e1.map((c) => c / l1);
      const e2 = [t[1] * e1[2] - t[2] * e1[1], t[2] * e1[0] - t[0] * e1[2], t[0] * e1[1] - t[1] * e1[0]];
      for (let k = 0; k < SIDES; k++) {
        const ang = (k / SIDES) * Math.PI * 2, c = Math.cos(ang) * r, sn = Math.sin(ang) * r;
        P.push(at[0] + e1[0] * c + e2[0] * sn, at[1] + e1[1] * c + e2[1] * sn, at[2] + e1[2] * c + e2[2] * sn);
      }
    };
    const nv = m.P.length / 3;
    const up = new Int32Array(nv).map((_, i) => i);
    const find = (a) => { while (up[a] !== a) { up[a] = up[up[a]]; a = up[a]; } return a; };
    const at = new Map();
    for (let v = 0; v < nv; v++) {
      const k = `${Math.round(m.P[v * 3] * 500)},${Math.round(m.P[v * 3 + 1] * 500)},${Math.round(m.P[v * 3 + 2] * 500)}`;
      const w = at.get(k); if (w === undefined) at.set(k, v); else up[find(v)] = find(w);
    }
    for (let t = 0; t < m.T.length / 3; t++) { const a = m.T[t * 3]; up[find(m.T[t * 3 + 1])] = find(a); up[find(m.T[t * 3 + 2])] = find(a); }
    const runs = new Map();
    for (let t = 0; t < m.T.length / 3; t++) {
      const r = find(m.T[t * 3]); let q = runs.get(r); if (!q) runs.set(r, q = { tris: [], verts: new Set() });
      q.tris.push(t); for (let k = 0; k < 3; k++) q.verts.add(m.T[t * 3 + k]);
    }
    const P = [], T = [], C = [];
    let tubed = 0, kept = 0;
    const keep = (q) => {
      const map = new Map();
      for (const t of q.tris) {
        for (let k = 0; k < 3; k++) {
          const v = m.T[t * 3 + k]; let w = map.get(v);
          if (w === undefined) { w = P.length / 3; map.set(v, w); P.push(m.P[v * 3], m.P[v * 3 + 1], m.P[v * 3 + 2]); }
          T.push(w);
        }
        C.push(m.C[t]);
      }
      kept++;
    };
    for (const q of runs.values()) {
      const pts = [...q.verts].map((v) => [m.P[v * 3], m.P[v * 3 + 1], m.P[v * 3 + 2]]);
      const d2 = (a, b) => (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2 + (a[2] - b[2]) ** 2;
      let A = pts[0]; for (const p of pts) if (d2(p, pts[0]) > d2(A, pts[0])) A = p;
      let B = A; for (const p of pts) if (d2(p, A) > d2(B, A)) B = p;
      const L = Math.sqrt(d2(A, B));
      if (L < 0.5) { keep(q); continue; }
      const u = [(B[0] - A[0]) / L, (B[1] - A[1]) / L, (B[2] - A[2]) / L];
      const nb = Math.max(1, Math.min(32, Math.round(L / 1.2)));
      const bins = [...Array(nb + 1)].map(() => ({ s: [0, 0, 0], n: 0 }));
      for (const p of pts) {
        const sAlong = (p[0] - A[0]) * u[0] + (p[1] - A[1]) * u[1] + (p[2] - A[2]) * u[2];
        const b = bins[Math.max(0, Math.min(nb, Math.round((sAlong / L) * nb)))];
        b.s[0] += p[0]; b.s[1] += p[1]; b.s[2] += p[2]; b.n++;
      }
      // The line: the middle of each bin that has points, ends pinned to the run's own ends.
      let line = bins.map((b, i) => (b.n ? [b.s[0] / b.n, b.s[1] / b.n, b.s[2] / b.n] : null));
      line[0] = A; line[nb] = B;
      line = line.filter(Boolean);
      // How far the run's points stand off that line: its thickness, or, if
      // far, the run is no wire.
      // Each point's offset from the line, across it: its spread both ways
      // across the line says how thick the run is, its thin way how thick a
      // wire (a ribbon a face wide is a fine wire, not a broad one).
      let n0 = Math.abs(u[1]) < 0.9 ? [0, 1, 0] : [1, 0, 0];
      let f1 = [u[1] * n0[2] - u[2] * n0[1], u[2] * n0[0] - u[0] * n0[2], u[0] * n0[1] - u[1] * n0[0]]; const fl = Math.hypot(...f1); f1 = f1.map((c) => c / fl);
      const f2 = [u[1] * f1[2] - u[2] * f1[1], u[2] * f1[0] - u[0] * f1[2], u[0] * f1[1] - u[1] * f1[0]];
      let sxx = 0, syy = 0, sxy = 0;
      const off = pts.map((p) => {
        let best = Infinity, bo = [0, 0, 0];
        for (let i = 0; i + 1 < line.length; i++) {
          const a = line[i], b = line[i + 1];
          const ab = [b[0] - a[0], b[1] - a[1], b[2] - a[2]], l2 = ab[0] ** 2 + ab[1] ** 2 + ab[2] ** 2 || 1e-9;
          const t = Math.max(0, Math.min(1, ((p[0] - a[0]) * ab[0] + (p[1] - a[1]) * ab[1] + (p[2] - a[2]) * ab[2]) / l2));
          const o = [p[0] - a[0] - ab[0] * t, p[1] - a[1] - ab[1] * t, p[2] - a[2] - ab[2] * t];
          const dd = Math.hypot(...o);
          if (dd < best) { best = dd; bo = o; }
        }
        const x = bo[0] * f1[0] + bo[1] * f1[1] + bo[2] * f1[2], y = bo[0] * f2[0] + bo[1] * f2[1] + bo[2] * f2[2];
        sxx += x * x; syy += y * y; sxy += x * y;
        return best;
      }).sort((a, b) => a - b);
      const p90 = off[Math.floor(off.length * 0.9)] || 0;
      if (p90 > Math.max(0.25, L * 0.04)) { keep(q); continue; }
      const nP = pts.length || 1;
      const tr = (sxx + syy) / nP, det = (sxx * syy - sxy * sxy) / (nP * nP);
      const minor = Math.max(0, tr / 2 - Math.sqrt(Math.max(0, (tr * tr) / 4 - det)));
      const r = Math.max(rMin, Math.min(rMax, Math.sqrt(2 * minor)));
      if (process.env.TUBEDUMP) console.log(`  tube L ${L.toFixed(1)} r ${r.toFixed(3)} raw ${Math.sqrt(2 * minor).toFixed(3)} p90 ${p90.toFixed(2)} at ${line[0].map((c) => c.toFixed(1))} -> ${line[line.length - 1].map((c) => c.toFixed(1))}`);
      const tally = new Map(); for (const t of q.tris) tally.set(m.C[t], (tally.get(m.C[t]) || 0) + 1);
      const col = [...tally].sort((a, b) => b[1] - a[1])[0][0];
      // A ring of SIDES points round each point of the line, square across it.
      const base = P.length / 3;
      for (let i = 0; i < line.length; i++) {
        const a = line[Math.max(0, i - 1)], b = line[Math.min(line.length - 1, i + 1)];
        let t = [b[0] - a[0], b[1] - a[1], b[2] - a[2]]; const tl = Math.hypot(...t) || 1; t = t.map((c) => c / tl);
        let n = Math.abs(t[1]) < 0.9 ? [0, 1, 0] : [1, 0, 0];
        let e1 = [t[1] * n[2] - t[2] * n[1], t[2] * n[0] - t[0] * n[2], t[0] * n[1] - t[1] * n[0]]; const l1 = Math.hypot(...e1); e1 = e1.map((c) => c / l1);
        const e2 = [t[1] * e1[2] - t[2] * e1[1], t[2] * e1[0] - t[0] * e1[2], t[0] * e1[1] - t[1] * e1[0]];
        for (let k = 0; k < SIDES; k++) {
          const ang = (k / SIDES) * Math.PI * 2, c = Math.cos(ang) * r, sn = Math.sin(ang) * r;
          P.push(line[i][0] + e1[0] * c + e2[0] * sn, line[i][1] + e1[1] * c + e2[1] * sn, line[i][2] + e1[2] * c + e2[2] * sn);
        }
      }
      for (let i = 0; i + 1 < line.length; i++) for (let k = 0; k < SIDES; k++) {
        const a = base + i * SIDES + k, b = base + i * SIDES + ((k + 1) % SIDES), c = a + SIDES, d = b + SIDES;
        T.push(a, b, d, a, d, c); C.push(col, col);
      }
      tubed++;
    }
    // The wires painted on the model's cards, straight, in her dark paint.
    const dark = Math.max(0, PAINT_IDS.indexOf(PAINT_IDS.includes('dark') ? 'dark' : 'steel'));
    for (const [a, b] of CARD_WIRES) {
      const base = P.length / 3;
      ring(P, a, b, a, rMin); ring(P, a, b, b, rMin);
      for (let k = 0; k < SIDES; k++) {
        const p = base + k, q = base + ((k + 1) % SIDES);
        T.push(p, q, q + SIDES, p, q + SIDES, p + SIDES); C.push(dark, dark);
      }
    }
    console.log(`rigging: ${tubed} wires drawn as tubes, ${kept} runs kept as they were`);
    return { P, T, C, LF: C.map(() => WIRE) };
  }

  // ---- her hull --------------------------------------------------------------------
  const hullRaw = subMeshOf((t) => !kindOf.has(t) && !NOT_HERS.has(t) && model.L[t] !== WIRE);
  // mirrorBox: [{ x, y, z }]: every face of her hull wholly in the box is
  // copied across her centreline, where the model left the other side's
  // out (the Tennessee's port bulge, open along its top); where the other
  // side has it already the copy lies on it and is welded away.
  for (const B of cfg.mirrorBox || []) {
    const { P, T, C, LF } = hullRaw;
    const nf = T.length / 3;
    let n = 0;
    for (let t = 0; t < nf; t++) {
      const v = [T[t * 3], T[t * 3 + 1], T[t * 3 + 2]];
      if (!v.every((i) => inBox(B, P[i * 3], P[i * 3 + 1], P[i * 3 + 2]))) continue;
      const w = P.length / 3;
      for (const i of [v[0], v[2], v[1]]) P.push(2 * (B.cx || 0) - P[i * 3], P[i * 3 + 1], P[i * 3 + 2]);
      T.push(w, w + 1, w + 2); C.push(C[t]); LF.push(LF[t]); n++;
    }
    console.log(`mirrorBox: ${n} faces copied across her centreline`);
    // MIRRORDBG=1: the faces that reach into the box without lying wholly in it.
    if (process.env.MIRRORDBG) for (let t = 0; t < nf; t++) {
      const v = [T[t * 3], T[t * 3 + 1], T[t * 3 + 2]];
      const ins = v.filter((i) => inBox(B, P[i * 3], P[i * 3 + 1], P[i * 3 + 2])).length;
      if (ins && ins < 3) console.log('  part', v.map((i) => [0, 1, 2].map((k) => P[i * 3 + k].toFixed(2)).join(',')).join('  '));
    }
  }
  const wireRaw = subMeshOf((t) => !kindOf.has(t) && !NOT_HERS.has(t) && model.L[t] === WIRE);
  // With `noWires`, what is left of her rigging is what was put back as structure (a tripod's legs): drawn as tubes.
  const tubes = cfg.wireTubes || (cfg.noWires && {});
  const wires = creaseNormals(reduce(tubes ? tubeWires(wireRaw, tubes) : wireRaw, Infinity, 0), tubes ? 70 : 38);
  console.log('hull:', hullRaw.T.length / 3, 'triangles before decimation');
  // `wound`: the model's own winding is right already, every face looking
  // out -- and a hull pierced all along her sides, as a U-boat's casing is
  // with its limber holes, lets the rays orient() casts escape through them
  // and would have it turn good faces inside out.
  hullRaw.S0 = cfg.wound ? new Uint8Array(hullRaw.T.length / 3) : orient(hullRaw);
  // `faceOut: [box]`: her side plating in the box, wherever orient() judged a
  // face of it to look in at her hold, turned to look out (a sliver on the
  // Hannover's port quarter, seen as a dark slit in her side).
  for (const box of cfg.faceOut || []) {
    let n = 0;
    const P = hullRaw.P, T = hullRaw.T;
    for (let t = 0; t < T.length / 3; t++) {
      const a = T[t * 3], b = T[t * 3 + 1], c = T[t * 3 + 2];
      const cx = (P[a * 3] + P[b * 3] + P[c * 3]) / 3, cy = (P[a * 3 + 1] + P[b * 3 + 1] + P[c * 3 + 1]) / 3, cz = (P[a * 3 + 2] + P[b * 3 + 2] + P[c * 3 + 2]) / 3;
      if (!inBox(box, cx, cy, cz)) continue;
      const f = faceNormal(hullRaw, a, b, c), l = Math.hypot(...f);
      if (!(l > 1e-12) || (f[0] / l) * Math.sign(cx) > -(box.facing ?? 0.5)) continue;
      T[t * 3 + 1] = c; T[t * 3 + 2] = b;
      if (hullRaw.S0) hullRaw.S0[t] = 0;
      n++;
    }
    console.log(`faceOut: ${n} faces of her side turned to look out in ${JSON.stringify(box)}`);
  }
  {
    // Her decks, every one of them looking up.
    let flipped = 0;
    const deckKeys = new Set((cfg.deckPaints || ['deck']).map((k) => PI[k]).filter((v) => v !== undefined));
    for (let t = 0; t < hullRaw.T.length / 3; t++) {
      const c = hullRaw.C[t];
      if (!deckKeys.has(c)) continue;
      const y = faceNormal(hullRaw, hullRaw.T[t * 3], hullRaw.T[t * 3 + 1], hullRaw.T[t * 3 + 2])[1];
      // A deck wound the wrong way round, so it looks down at her hold --
      // the model's own winding, or a deck under a boat or a gun that no
      // look from outside could see: turned to look up, as the deck it is.
      // She is drawn from both sides, so nothing goes missing by it.
      if (y < 0) {
        const a = hullRaw.T[t * 3 + 1];
        hullRaw.T[t * 3 + 1] = hullRaw.T[t * 3 + 2]; hullRaw.T[t * 3 + 2] = a;
        flipped++;
      }
    }
    console.log(`decks: ${flipped} wound upside down turned over`);
  }
  // `pinUnder`: every point of her under her waterline kept where it is.
  // A bottom lofted afresh (loft-bottom.mjs) is a smooth skin of a few
  // thousand faces; thinned with the rest of her, it was folded into lumps
  // and her two sides came out half a metre apart (the Revenge's bilge).
  let hull = creaseNormals(reduce(hullRaw, cfg.hullTris || 60000, cfg.hullError || 0.002, ['Prune'],
    (x, y, z) => PAINT_LINES.some((l) => Math.abs(y - l) < 1e-3) || (cfg.pinUnder && y < (cfg.pinBelow ?? 0) - 1e-3)
      || (cfg.pinBoxes || []).some((b) => inBox(b, x, y, z))));
  // `seaLit: { ny, y: [from, to], out }`: the light the sea throws up under a
  // great overhang -- plating between those heights, further out than `out`, that
  // faces down is lit as if it leaned little further than `ny`. Without it a
  // carrier's flared side, which in truth is seen by the light off the water,
  // is drawn black from end to end.
  if (cfg.seaLit) {
    const { ny, y: [y0, y1], out } = cfg.seaLit, { P, N } = hull;
    for (let v = 0; v < N.length; v += 3) {
      if (N[v + 1] >= ny || N[v + 1] < -0.97 || P[v + 1] < y0 || P[v + 1] > y1 || Math.abs(P[v]) < out) continue;
      // Still darker the more it leans, so its shape is seen.
      const q = ny + (N[v + 1] - ny) * 0.17, l = Math.hypot(N[v], N[v + 2]) || 1, k = Math.sqrt(1 - q * q) / l;
      N[v] *= k; N[v + 1] = q; N[v + 2] *= k;
    }
  }
  console.log('hull:', hull.T.length / 3, 'triangles,', hull.P.length / 3, 'points');

  // Her underwater body cut across every two metres, so the damage board finds her.
  {
    const STEP = 2;
    let cuts = 0, sealed = 0;
    for (let c = -Math.floor(LOA / 2 / STEP) * STEP; c < LOA / 2; c += STEP) {
      const { P, N, T, C, S } = hull;
      const made = new Map();
      const cross = (a, b) => {
        const key = a < b ? `${a},${b}` : `${b},${a}`;
        if (made.has(key)) return made.get(key);
        const s = (c - P[a * 3 + 2]) / (P[b * 3 + 2] - P[a * 3 + 2]);
        const w = P.length / 3;
        P.push(P[a * 3] + (P[b * 3] - P[a * 3]) * s, P[a * 3 + 1] + (P[b * 3 + 1] - P[a * 3 + 1]) * s, c);
        const n = [0, 1, 2].map((k) => N[a * 3 + k] + (N[b * 3 + k] - N[a * 3 + k]) * s);
        const l = Math.hypot(...n) || 1;
        N.push(n[0] / l, n[1] / l, n[2] / l);
        made.set(key, w);
        return w;
      };
      // Only a face that lies across the station is looked at; what it is cut into
      // takes its place, the rest of it at the end of her list.
      const put = (t, list) => list.forEach((q, n) => {
        if (!n) { T[t * 3] = q[0]; T[t * 3 + 1] = q[1]; T[t * 3 + 2] = q[2]; } else { T.push(...q); C.push(C[t]); S.push(S[t]); }
      });
      const beside = [];
      for (let t = 0, nt = T.length / 3; t < nt; t++) {
        const za = P[T[t * 3] * 3 + 2], zb = P[T[t * 3 + 1] * 3 + 2], zc = P[T[t * 3 + 2] * 3 + 2];
        if (!((za > c || zb > c || zc > c) && (za < c || zb < c || zc < c))) continue;
        const v = [T[t * 3], T[t * 3 + 1], T[t * 3 + 2]];
        if (!v.some((i) => P[i * 3 + 1] < 0.5)) { beside.push(t); continue; }
        const sd = v.map((i) => Math.sign(P[i * 3 + 2] - c));
        cuts++;
        const fore = [], aft = [], list = [];
        for (let k = 0; k < 3; k++) {
          const a = v[k], b = v[(k + 1) % 3];
          if (sd[k] >= 0) fore.push(a);
          if (sd[k] <= 0) aft.push(a);
          if (sd[k] * sd[(k + 1) % 3] < 0) { const w = cross(a, b); fore.push(w); aft.push(w); }
        }
        for (const poly of [fore, aft]) for (let k = 1; k + 1 < poly.length; k++) list.push([poly[0], poly[k], poly[k + 1]]);
        put(t, list);
      }
      // `stationSeal`: a face above her underwater body that shares an edge
      // the cut split is split at the same point, so no point of the cut lies
      // on an edge it is not part of (packed, such a T left a slit of a few
      // millimetres along her side that the eye caught as sparkle).
      if (!cfg.stationSeal || !made.size) continue;
      for (const t of beside) {
        const v = [T[t * 3], T[t * 3 + 1], T[t * 3 + 2]], poly = [];
        for (let k = 0; k < 3; k++) {
          const a = v[k], b = v[(k + 1) % 3];
          poly.push(a);
          const m = made.get(a < b ? `${a},${b}` : `${b},${a}`);
          if (m !== undefined && m !== a && m !== b) poly.push(m);
        }
        if (poly.length === 3) continue;
        // Fanned from a point of the cut: the face is flat and convex.
        const i0 = poly.findIndex((q) => !v.includes(q)), ring = [...poly.slice(i0), ...poly.slice(0, i0)], list = [];
        for (let k = 1; k + 1 < ring.length; k++) list.push([ring[0], ring[k], ring[k + 1]]);
        put(t, list);
        sealed++;
      }
    }
    console.log(`stations: ${cuts} triangles of her underwater body cut every ${STEP} m${cfg.stationSeal ? `, ${sealed} beside them split to meet them` : ''}`);
  }
  // `edgeSeal: { y: [a, b], tol }`: where one plate's edge runs past a corner of
  // the next one's that it has no corner for, the data's centimetres left a
  // hairline open between them (an indexed cut can't see it: the two sides
  // carry points of their own). Every open edge between the heights `y` takes
  // each open corner lying within `tol` (0.03) of it as a corner of its own (open
  // corners within `snap`, 0.015, of each other are made one first),
  // all of them on the centimetres she is packed in, so the edges are one.
  // (A list of them is done in turn.)
  for (const seal of [cfg.edgeSeal || []].flat()) {
    const [Y0, Y1] = seal.y, TOL = seal.tol ?? 0.03, SNAP = seal.snap ?? 0.015, CELL = 1;
    const { P, N } = hull;
    const key = (v) => `${P[v * 3]},${P[v * 3 + 1]},${P[v * 3 + 2]}`;
    const inY = (v) => P[v * 3 + 1] >= Y0 && P[v * 3 + 1] <= Y1;
    for (let i = 0; i < P.length; i++) P[i] = Math.round(P[i] * 100) / 100 + 0;
    const openEdges = () => {
      const E = new Map(), { T } = hull;
      for (let t = 0; t < T.length / 3; t++) for (let k = 0; k < 3; k++) {
        const a = T[t * 3 + k], b = T[t * 3 + (k + 1) % 3];
        if (!inY(a) || !inY(b)) continue;
        const A = key(a), B = key(b);
        if (A === B) continue;
        const e = A < B ? `${A}|${B}` : `${B}|${A}`;
        E.set(e, (E.get(e) || 0) + 1);
      }
      return E;
    };
    const grid = (E) => {
      const G = new Map(), had = new Set();
      for (const [e, n] of E) if (n === 1) for (const q of e.split('|')) {
        if (had.has(q)) continue;
        had.add(q);
        const p = q.split(',').map(Number), c = p.map((v) => Math.floor(v / CELL)).join();
        if (!G.has(c)) G.set(c, []);
        G.get(c).push(p);
      }
      return G;
    };
    const near = (G, lo, hi) => {
      const out = [];
      for (let x = Math.floor(lo[0] / CELL); x <= Math.floor(hi[0] / CELL); x++) for (let y = Math.floor(lo[1] / CELL); y <= Math.floor(hi[1] / CELL); y++) for (let z = Math.floor(lo[2] / CELL); z <= Math.floor(hi[2] / CELL); z++) out.push(...(G.get(`${x},${y},${z}`) || []));
      return out;
    };
    // Open corners a hair apart made one.
    {
      const G = grid(openEdges()), to = new Map();
      for (const L of G.values()) for (const p of L) {
        if (to.has(p.join())) continue;
        for (const q of near(G, p.map((v) => v - SNAP), p.map((v) => v + SNAP))) if (q !== p && !to.has(q.join()) && Math.hypot(...q.map((v, c) => v - p[c])) <= SNAP) to.set(q.join(), p);
        to.set(p.join(), p);
      }
      for (let v = 0; v < P.length / 3; v++) { const p = inY(v) && to.get(key(v)); if (p) for (let c = 0; c < 3; c++) P[v * 3 + c] = p[c]; }
    }
    let put = 0, was = 0, left = 0;
    for (let pass = 0; pass < 4; pass++) {
      const E = openEdges(), G = grid(E), { T, C, S } = hull, T2 = [], C2 = [], S2 = [];
      left = [...E.values()].filter((n) => n === 1).length;
      if (!pass) was = left;
      let here = 0;
      for (let t = 0; t < T.length / 3; t++) {
        const todo = [[T[t * 3], T[t * 3 + 1], T[t * 3 + 2]]];
        // A face with two corners in one place is no face.
        while (todo.length) {
          const v = todo.pop(), K = v.map(key);
          if (K[0] === K[1] || K[1] === K[2] || K[0] === K[2]) continue;
          let hit = null;
          for (let k = 0; k < 3 && !hit; k++) {
            const a = v[k], b = v[(k + 1) % 3], A = K[k], B = K[(k + 1) % 3];
            if (E.get(A < B ? `${A}|${B}` : `${B}|${A}`) !== 1 && !v.fresh) continue;
            if (v.fresh && v.fresh[k] === false) continue;
            const p = [0, 1, 2].map((c) => P[a * 3 + c]), d = [0, 1, 2].map((c) => P[b * 3 + c] - p[c]), L = Math.hypot(...d);
            if (L < 0.03 || !inY(a) || !inY(b)) continue;
            let best = null, bs = 2;
            for (const q of near(G, p.map((x, c) => Math.min(x, x + d[c]) - TOL), p.map((x, c) => Math.max(x, x + d[c]) + TOL))) {
              const j = q.join(); if (K.includes(j) || v.used?.includes(j)) continue;
              const s = q.reduce((u, x, c) => u + (x - p[c]) * d[c], 0) / (L * L);
              if (s * L < 0.01 || (1 - s) * L < 0.01) continue;
              if (Math.hypot(...q.map((x, c) => x - p[c] - d[c] * s)) > TOL) continue;
              if (s < bs) { bs = s; best = q; }
            }
            if (best) hit = { k, a, b, o: v[(k + 2) % 3], q: best, s: bs };
          }
          if (!hit) { T2.push(...v); C2.push(C[t]); S2.push(S[t]); continue; }
          const w = P.length / 3, n = [0, 1, 2].map((c) => N[hit.a * 3 + c] + (N[hit.b * 3 + c] - N[hit.a * 3 + c]) * hit.s), l = Math.hypot(...n) || 1;
          P.push(...hit.q); N.push(...n.map((x) => x / l)); here++;
          const isOpen = (k) => (v.fresh ? v.fresh[k] !== false : E.get(K[k] < K[(k + 1) % 3] ? `${K[k]}|${K[(k + 1) % 3]}` : `${K[(k + 1) % 3]}|${K[k]}`) === 1);
          // [a, w, o] is done along a-w (the nearest corner was taken); [w, b, o] goes on along w-b.
          const one = [hit.a, w, hit.o], two = [w, hit.b, hit.o];
          one.fresh = [false, false, isOpen((hit.k + 2) % 3)]; two.fresh = [true, isOpen((hit.k + 1) % 3), false];
          // Never the same corner twice: on an edge a few centimetres long two corners
          // either side of it could go on taking turns for ever.
          one.used = two.used = [...(v.used || []), hit.q.join()];
          todo.push(one, two);
        }
      }
      hull = { P, N, T: T2, C: C2, S: S2 };
      put += here;
      if (!here) break;
    }
    console.log(`edgeSeal: ${put} corners shared along her edges, y ${Y0} to ${Y1}; open edges ${was} before, ${[...openEdges().values()].filter((n) => n === 1).length} after`);
  }
  // `stepSeal: [{ z, y, c }]`: a model built in sections whose bottoms stand
  // at different depths (the Aki's keel steps 1.1 m at z 38.9) leaves the
  // step between them open, a slot across her bottom. At each `z` the open
  // edges of the section ending there on each side are read as two outlines
  // round `c` ([x, y], default [0, -3]) under `y` (default 0.3), and the band
  // between them is closed by a wall in that plane, its points taken at
  // every outline point's bearing so its edges lie along both outlines.
  if (cfg.stepSeal) {
    const { P, N, T, C, S } = hull;
    const q = (i) => `${Math.round(P[i * 3] * 1000)},${Math.round(P[i * 3 + 1] * 1000)},${Math.round(P[i * 3 + 2] * 1000)}`;
    // Every edge with the faces on it (their third points).
    const E = new Map();
    for (let t = 0; t < T.length / 3; t++) for (let k = 0; k < 3; k++) {
      const a = T[t * 3 + k], b = T[t * 3 + (k + 1) % 3], qa = q(a), qb = q(b);
      if (qa === qb) continue;
      const key = qa < qb ? qa + '|' + qb : qb + '|' + qa;
      const e = E.get(key), f = { t, o: T[t * 3 + (k + 2) % 3] };
      if (e) e.f.push(f); else E.set(key, { a, b, f: [f] });
    }
    for (const W of cfg.stepSeal) {
      const [cx, cy] = W.c || [0, -3], top = W.y ?? 0.3;
      const sides = [[], []];
      for (const e of E.values()) {
        const za = P[e.a * 3 + 2], zb = P[e.b * 3 + 2];
        if (Math.abs(za - W.z) > 0.03 || Math.abs(zb - W.z) > 0.03) continue;
        if (Math.max(P[e.a * 3 + 1], P[e.b * 3 + 1]) > top) continue;
        // Open where every face on it lies to one side of the plane (a copy
        // lying on her own plating doubles a face but not the side it is on).
        const sd = new Set(e.f.map((f) => Math.sign(P[f.o * 3 + 2] - W.z)).filter((x) => x));
        if (sd.size !== 1) continue;
        sides[sd.has(1) ? 1 : 0].push({ a: e.a, b: e.b, t: e.f[0].t });
      }
      if (!sides[0].length || !sides[1].length) { console.log(`stepSeal: nothing open at z ${W.z}`); continue; }
      if (process.env.STEPDBG) for (const [k, side] of sides.entries()) for (const e of side) console.log('  step', W.z, k ? 'fore' : 'aft', [e.a, e.b].map((i) => [0, 1, 2].map((j) => P[i * 3 + j].toFixed(3)).join(',')).join(' -> '));
      const ang = (i) => Math.atan2(P[i * 3 + 1] - cy, P[i * 3] - cx);
      const thetas = new Set();
      for (const side of sides) for (const e of side) { thetas.add(ang(e.a)); thetas.add(ang(e.b)); }
      for (let a = -Math.PI; a < Math.PI; a += Math.PI / 720) thetas.add(a);
      const TH = [...thetas].sort((a, b) => a - b);
      // Furthest crossing of a side's outline along a bearing, and its face.
      const reach = (side, th) => {
        const dx = Math.cos(th), dy = Math.sin(th);
        let best = null;
        for (const e of side) {
          const ax = P[e.a * 3] - cx, ay = P[e.a * 3 + 1] - cy, bx = P[e.b * 3] - cx, by = P[e.b * 3 + 1] - cy;
          const ex = bx - ax, ey = by - ay, den = dx * ey - dy * ex;
          if (Math.abs(den) < 1e-12) continue;
          const u = (ax * ey - ay * ex) / den, v = (ax * dy - ay * dx) / den;
          if (u <= 0 || v < -1e-6 || v > 1 + 1e-6) continue;
          if (!best || u > best.r) best = { r: u, e };
        }
        return best;
      };
      const R = TH.map((th) => [reach(sides[0], th), reach(sides[1], th)]);
      const pt = (th, r) => {
        const w = P.length / 3;
        P.push(cx + Math.cos(th) * r, cy + Math.sin(th) * r, W.z);
        N.push(0, 0, 1);
        return w;
      };
      let n = 0;
      for (let i = 0; i < TH.length; i++) {
        const j = (i + 1) % TH.length;
        const [a0, a1] = R[i], [b0, b1] = R[j];
        if (!a0 || !a1 || !b0 || !b1) continue;
        // Nothing to close where the two outlines meet along both bearings.
        if (Math.abs(a0.r - a1.r) < 0.003 && Math.abs(b0.r - b1.r) < 0.003) continue;
        // The outer outline's face lends the wall its paint; it looks toward
        // the section that ends inside it.
        const outer = a0.r + b0.r >= a1.r + b1.r ? 0 : 1;
        const lend = (outer === 0 ? a0 : a1).e.t;
        const p0 = pt(TH[i], a0.r), p1 = pt(TH[i], a1.r), p2 = pt(TH[j], b1.r), p3 = pt(TH[j], b0.r);
        // Wound to look toward the inner section's side (+z when the after
        // section is the outer one).
        const fwd = outer === 0;
        if (fwd) { T.push(p0, p3, p2, p0, p2, p1); } else { T.push(p0, p1, p2, p0, p2, p3); }
        for (const w of [p0, p1, p2, p3]) N[w * 3 + 2] = fwd ? 1 : -1;
        C.push(C[lend], C[lend]); S.push(S[lend], S[lend]);
        n++;
      }
      console.log(`stepSeal: z ${W.z}: ${sides[0].length} edges aft, ${sides[1].length} fore, ${n} pieces of wall`);
    }
  }
  // Sealed: what the decimator kept on one side and not the other is copied
  // across, and every face seen from behind from outside is drawn from both sides.
  {
    // Nothing copied across her centreline: an island, a crane or a boat on
    // one side only stays on that side, as her model has it.
    const m = cfg.mirror ? mirrorSides(hull, { loa: LOA, y0: -DRAUGHT - 3, y1: 70 }) : { copied: 0 };
    const s = sealFromOutside(hull);
    console.log(`sealed: ${m.copied} faces copied across her centreline, ${s.made} drawn from both sides`);
  }
  const deckKeys = new Set((cfg.deckPaints || ['deck']).map((k) => PI[k]).filter((v) => v !== undefined));
  const surfaceOf = (t) => {
    const [x, y, z] = faceNormal(hull, hull.T[t * 3], hull.T[t * 3 + 1], hull.T[t * 3 + 2]);
    // Whatever is painted deck is drawn as deck: the paint and the surface
    // agree -- wound either way, as a model's deck laid looking down is seen
    // from over her all the same (drawn from both sides), and drawn as her
    // plating it showed her teak's colour under her plating's seams, grey.
    if (Math.abs(y) > 0.3 * Math.hypot(x, y, z) && deckKeys.has(hull.C[t])) return 1;
    return hull.S[t] ? 2 : 0;
  };
  // Her surface, as a height map.
  let hx = 0;
  for (let i = 0; i < hull.P.length; i += 3) hx = Math.max(hx, Math.abs(hull.P[i]));
  const HM = { x0: -Math.ceil(hx + 1), z0: -Math.ceil(LOA / 2 + 2), step: 0.5 };
  HM.nx = Math.ceil((-HM.x0 * 2) / HM.step) + 1;
  HM.nz = Math.ceil((-HM.z0 * 2) / HM.step) + 1;
  // Nothing is seated on a wire or a rail: faces narrower than a quarter metre from
  // over her are no part of it (her aerials, kept whole now she is thinned
  // less, stood fittings on them in the sky).
  const hm = heightmap(hull, HM, { minWidth: 0.25 });
  if (DECK) {
    // With her runway on it: what stands on her flight deck stands on that.
    for (let jz = 0; jz < HM.nz; jz++) {
      const z = HM.z0 + jz * HM.step;
      if (z < DECK.flat.aft || z > DECK.flat.fwd) continue;
      const k = Math.round((z - DECK.z0) / DECK.dz);
      for (let i = 0; i < HM.nx; i++) {
        const x = HM.x0 + i * HM.step;
        const out = x > 0 ? DECK.port[k] : DECK.stbd[k];
        if (out > 0 && Math.abs(x) <= out) hm[jz * HM.nx + i] = Math.max(hm[jz * HM.nx + i], DECK_AT(z));
      }
    }
  }
  // Her lines.
  const DECK_FALL = cfg.deckFallback ?? DRAUGHT * 1.6;
  const st = stations(hull, { length: LOA, beamCap: Math.min(3.0, DECK_FALL * 0.5), edgeCap: DECK_FALL, slice: true, beamFloor: -(DRAUGHT - 0.4) });
  const y0 = -Math.ceil(DRAUGHT + 1);
  const LINES = measureLines(hull, st, { z0: -Math.ceil(LOA / 2 + 1), dz: 1, nz: Math.ceil(LOA) + 4, y0, dy: 0.5, ny: Math.ceil((DECK_FALL + 14 - y0) / 0.5), deckMin: cfg.deckMin ?? 2.0 }, DECK_FALL);
  {
    const { keel, half, ny } = LINES;
    let mended = 0;
    for (let k = 1; k + 1 < keel.length; k++) {
      const a = keel[k - 1], b = keel[k + 1];
      if (keel[k] < Math.max(a, b) + 3 || a > 0 || b > 0) continue;
      keel[k] = +((a + b) / 2).toFixed(2);
      for (let jj = 0; jj < ny; jj++) half[k * ny + jj] = +((half[(k - 1) * ny + jj] + half[(k + 1) * ny + jj]) / 2).toFixed(2);
      mended++;
    }
    const { deck } = LINES;
    for (let k = 1; k + 1 < deck.length; k++) {
      if (!(deck[k] < deck[k - 1] - 1.5)) continue;
      let e = k;
      while (e < deck.length && deck[e] < deck[k - 1] - 1.5) e++;
      if (e >= deck.length || e - k > 16 || deck[e] < deck[k - 1] - 0.5) continue;
      for (let q = k; q < e; q++) { deck[q] = +(deck[k - 1] + ((deck[e] - deck[k - 1]) * (q - k + 1)) / (e - k + 1)).toFixed(2); mended++; }
      k = e;
    }
    console.log(`lines: ${mended} stations mended`);
  }
  if (cfg.deckFromAbove) {
    // Her deck as it is seen from over her: the lowest of what stands open to
    // the sky across her outboard half, both sides -- a model drawn with decks
    // inside her offers those to a look along her sections first.
    const { deck } = LINES;
    const seen = new Uint8Array(deck.length);
    let took = 0;
    for (let k = 0; k < deck.length; k++) {
      const z = LINES.z0 + k * LINES.dz;
      const hw = st.halfB[st.zBin(z)];
      if (!(hw > 1.5)) continue;
      const jz = Math.round((z - HM.z0) / HM.step);
      if (jz < 0 || jz >= HM.nz) continue;
      let low = Infinity;
      for (let x = hw * 0.4; x <= hw - 0.6; x += 0.5) {
        for (const sx of [-x, x]) {
          const i = Math.round((sx - HM.x0) / HM.step);
          if (i < 0 || i >= HM.nx) continue;
          const y = hm[jz * HM.nx + i];
          if (y > 0.5) low = Math.min(low, y);
        }
      }
      if (Number.isFinite(low)) { deck[k] = +low.toFixed(2); took++; seen[k] = 1; }
    }
    // At her stem and her counter, too fine to look down on, the nearest that could be.
    for (let k = 0; k < deck.length; k++) {
      if (seen[k]) continue;
      for (let d = 1; d < deck.length; d++) {
        const q = [k - d, k + d].find((j) => j >= 0 && j < deck.length && seen[j]);
        if (q !== undefined) { deck[k] = deck[q]; break; }
      }
    }
    // And where a house stands right across her -- her bridge -- the deck
    // under it is the deck either side of it.
    let bridged = 0;
    for (let k = 1; k + 1 < deck.length; k++) {
      if (!(deck[k] > deck[k - 1] + 1.5)) continue;
      let e = k;
      while (e < deck.length && deck[e] > deck[k - 1] + 1.5) e++;
      if (e >= deck.length || e - k > 24) continue;
      for (let q = k; q < e; q++) { deck[q] = +(deck[k - 1] + ((deck[e] - deck[k - 1]) * (q - k + 1)) / (e - k + 1)).toFixed(2); bridged++; }
      k = e;
    }
    console.log(`lines: ${took} stations of her deck taken from over her, ${bridged} under a house across her`);
  }
  if (DECK) {
    // How far out her plating actually is up the height of her hangar: at
    // every metre of her length and every half metre of height, the least of
    // the outermost crossings of her shell to port and to starboard.
    const Z0 = -Math.ceil(LOA / 2), NZ = Math.ceil(LOA) + 1, Y0 = 1, DY = 0.5, NY = Math.ceil((DECK.y - 1) / DY);
    const byZ = Array.from({ length: NZ }, () => []);
    const { P, T } = hull;
    for (let t = 0; t < T.length; t += 3) {
      const zs = [P[T[t] * 3 + 2], P[T[t + 1] * 3 + 2], P[T[t + 2] * 3 + 2]];
      const k0 = Math.max(0, Math.ceil(Math.min(...zs) - Z0)), k1 = Math.min(NZ - 1, Math.floor(Math.max(...zs) - Z0));
      for (let k = k0; k <= k1; k++) byZ[k].push(t);
    }
    const span = (k, y) => {
      const z = Z0 + k;
      let lo = Infinity, hi = -Infinity;
      for (const t of byZ[k]) {
        const a = T[t] * 3, b = T[t + 1] * 3, c = T[t + 2] * 3;
        const d = (P[b + 2] - P[c + 2]) * (P[a + 1] - P[c + 1]) + (P[c + 1] - P[b + 1]) * (P[a + 2] - P[c + 2]);
        if (Math.abs(d) < 1e-9) continue;
        const l1 = ((P[b + 2] - P[c + 2]) * (y - P[c + 1]) + (P[c + 1] - P[b + 1]) * (z - P[c + 2])) / d;
        const l2 = ((P[c + 2] - P[a + 2]) * (y - P[c + 1]) + (P[a + 1] - P[c + 1]) * (z - P[c + 2])) / d;
        if (l1 < 0 || l2 < 0 || l1 + l2 > 1) continue;
        const x = P[a] * l1 + P[b] * l2 + P[c] * (1 - l1 - l2);
        lo = Math.min(lo, x); hi = Math.max(hi, x);
      }
      return hi < lo ? 0 : Math.max(0, Math.min(hi, -lo));
    };
    const w = [];
    for (let k = 0; k < NZ; k++) for (let jy = 0; jy < NY; jy++) w.push(+span(k, Y0 + jy * DY).toFixed(2));
    LINES.inner = { z0: Z0, dz: 1, nz: NZ, y0: Y0, dy: DY, ny: NY, w };
  }
  if (cfg.wireCards) {
    // Her rigging as a card of its own, untextured: drawn as her model draws
    // it, but known for what it is -- a line of rigging, which neither a gun
    // nor a layer's eye is stopped by (see survey-arcs.mjs, structureAlong).
    if (wires.T.length) {
      const buf = Buffer.concat([
        Buffer.from(Float32Array.from(wires.P).buffer), Buffer.from(new Float32Array(wires.P.length / 3 * 2).buffer),
        Buffer.from(Uint32Array.from(wires.T).buffer),
      ]);
      CARDS.push({ tex: null, opacity: 1, verts: wires.P.length / 3, tris: wires.T.length / 3, b64: buf.toString('base64') });
      console.log(`rigging: ${wires.T.length / 3} triangles as a card of their own`);
    }
  } else {
    // Her rigging back on her, drawn from both sides, now her decks are measured.
    const base = hull.P.length / 3;
    hull.P.push(...wires.P); hull.N.push(...wires.N);
    for (const v of wires.T) hull.T.push(v + base);
    for (const c of wires.C) { hull.C.push(c); hull.S.push(1); }
  }
  const col = new Uint8Array(hull.P.length / 3 * 3);
  for (let t = 0; t < hull.T.length / 3; t++) for (let k = 0; k < 3; k++) col.set(PALETTE[hull.C[t]], hull.T[t * 3 + k] * 3);
  const uv = new Float32Array(hull.P.length / 3 * 2);
  const packed = pack(hull, col, uv, { buckets: cfg.buckets || 40, length: LOA, surfaceOf, kinds: 3, compact: true });
  console.log('packed hull', packed.blob.length, 'bytes in', packed.buckets, 'slices');

  // ---- her guns --------------------------------------------------------------------
  function groupMesh(set) {
    const m = subMeshOf((t) => set.has(t));
    const key = (v) => `${Math.round(m.P[v * 3] * 1000)},${Math.round(m.P[v * 3 + 1] * 1000)},${Math.round(m.P[v * 3 + 2] * 1000)}`;
    const id = new Map();
    const up = [];
    const find = (a) => { while (up[a] !== a) { up[a] = up[up[a]]; a = up[a]; } return a; };
    const node = (v) => { const k = key(v); let i = id.get(k); if (i === undefined) { i = up.length; id.set(k, i); up.push(i); } return i; };
    const nf = m.T.length / 3;
    const first = new Int32Array(nf);
    for (let t = 0; t < nf; t++) {
      const a = node(m.T[t * 3]), b = node(m.T[t * 3 + 1]), c = node(m.T[t * 3 + 2]);
      up[find(b)] = find(a); up[find(c)] = find(a);
      first[t] = a;
    }
    m.LF = [...first].map((a) => find(a));
    return m;
  }
  /** Where a mounting stands and which way it faces (see prepare-brooklyn-hull.mjs). */
  function seatOf(m, spec = {}) {
    // Its foot: the lowest of it, past the odd bolt or plate that hangs under
    // the rest -- the height three in a hundred of its points are under.
    const ys = [];
    for (let i = 1; i < m.P.length; i += 3) ys.push(m.P[i]);
    ys.sort((a, b) => a - b);
    // (or a third number to its `pivot`: the height the model stands it at)
    const y0 = (Array.isArray(spec.pivot) ? spec.pivot[2] : undefined) ?? ys[Math.floor(ys.length * (spec.footAt ?? 0.03))];
    let x0 = Infinity, x1 = -Infinity, z0 = Infinity, z1 = -Infinity;
    const foot = spec.foot ?? 0.5;
    for (let i = 0; i < m.P.length; i += 3) {
      // Or, for a gunhouse standing on a plinth that is not under its middle,
    // the band of its walls (`footBand`, metres over its foot).
    const band = spec.footBand || [-0.3, foot];
    if (m.P[i + 1] > y0 + band[1] || m.P[i + 1] < y0 + band[0]) continue;
      x0 = Math.min(x0, m.P[i]); x1 = Math.max(x1, m.P[i]); z0 = Math.min(z0, m.P[i + 2]); z1 = Math.max(z1, m.P[i + 2]);
    }
    let x = (x0 + x1) / 2, z = (z0 + z1) / 2;
    // Or where the ship's description puts it, [x, z]: the centre of a
    // barbette the model hides under a gunhouse that overhangs it.
    if (Array.isArray(spec.pivot)) [x, z] = spec.pivot;
    if (spec.pivot === 'box') {
      let a = Infinity, b = -Infinity, c = Infinity, d = -Infinity;
      for (let i = 0; i < m.P.length; i += 3) { a = Math.min(a, m.P[i]); b = Math.max(b, m.P[i]); c = Math.min(c, m.P[i + 2]); d = Math.max(d, m.P[i + 2]); }
      x = (a + b) / 2; z = (c + d) / 2;
    }
    let dx = 0, dz = 0;
    let far = 0;
    for (let i = 0; i < m.P.length; i += 3) far = Math.max(far, Math.hypot(m.P[i] - x, m.P[i + 2] - z));
    for (let i = 0; i < m.P.length; i += 3) {
      if (Math.hypot(m.P[i] - x, m.P[i + 2] - z) < far * 0.85) continue;
      dx += m.P[i] - x; dz += m.P[i + 2] - z;
    }
    let rest = Math.atan2(dx, dz);
    // A mounting laid fore and aft, as most are: put square on her line.
    if (spec.square) rest = Math.round(rest / (Math.PI / 2)) * (Math.PI / 2);
    // `flip`: a mounting whose own structure stands further out behind it
    // than its muzzles do ahead (a platform, a tub, seats and sights) faces
    // the other way from its furthest points.
    if (spec.flip) rest = Math.atan2(Math.sin(rest + Math.PI), Math.cos(rest + Math.PI));
    if (spec.rest === 'axis') {
      // A bank of tubes trained as the model has it: along the long way of
      // it, the way of the two that is nearer her bow.
      let sxx = 0, szz = 0, sxz = 0, n = 0, mx = 0, mz = 0;
      for (let i = 0; i < m.P.length; i += 3) { mx += m.P[i]; mz += m.P[i + 2]; n++; }
      mx /= n; mz /= n;
      for (let i = 0; i < m.P.length; i += 3) {
        const dx = m.P[i] - mx, dz = m.P[i + 2] - mz;
        sxx += dx * dx; szz += dz * dz; sxz += dx * dz;
      }
      const th = 0.5 * Math.atan2(2 * sxz, szz - sxx);
      rest = Math.abs(th) <= Math.PI / 2 ? th : th - Math.sign(th) * Math.PI;
      // A degree or two off her centreline is the model's drawing, not a
      // bank trained out: such a bank is laid fore and aft.
      if (Math.abs(rest) < 0.06) rest = 0;
      if (spec.flipAxis && spec.flipAxis(x, z)) rest += rest > 0 ? -Math.PI : Math.PI;
    } else if (spec.rest !== undefined) rest = spec.rest;
    // `ahead`: its ring's middle this far before the middle of its foot, the
    // way it faces (a gunhouse overhanging its barbette aft). Given so, not as
    // `pivots`, it holds however the ship is drawn out or squashed after.
    if (spec.ahead) { x += Math.sin(rest) * spec.ahead; z += Math.cos(rest) * spec.ahead; }
    return { x, z, y: y0, rest };
  }
  function toMount(m, s) {
    const c = Math.cos(-s.rest), sn = Math.sin(-s.rest);
    const P = m.P.slice();
    for (let i = 0; i < P.length; i += 3) {
      const x = P[i] - s.x, z = P[i + 2] - s.z;
      P[i] = x * c + z * sn;
      P[i + 1] -= s.y;
      P[i + 2] = -x * sn + z * c;
    }
    return { ...m, P };
  }
  function splitBarrels(m, guns, minLen, test = null, faceTest = null, faceAt = null) {
    let wide = 0;
    for (let i = 0; i < m.P.length; i += 3) wide = Math.max(wide, Math.abs(m.P[i]));
    let zMax = -Infinity, zMin = Infinity;
    for (let i = 2; i < m.P.length; i += 3) { zMax = Math.max(zMax, m.P[i]); zMin = Math.min(zMin, m.P[i]); }
    let face = zMin;
    for (let z = zMin; z < zMax; z += 0.1) {
      let w = 0;
      for (let i = 0; i < m.P.length; i += 3) if (Math.abs(m.P[i + 2] - z) < 0.06) w = Math.max(w, Math.abs(m.P[i]));
      if (w > wide * 0.6) face = z;
    }
    if (faceAt != null) face = faceAt;
    const pieces = new Map();
    for (let t = 0; t < m.T.length / 3; t++) {
      const lf = m.LF[t];
      if (!pieces.has(lf)) pieces.set(lf, []);
      pieces.get(lf).push(t);
    }
    const isBarrel = new Uint8Array(m.T.length / 3);
    // (1 a barrel's; 2, set for her skin alone, what goes up with the barrels.)
    for (const tris of pieces.values()) {
      let px0 = Infinity, px1 = -Infinity, pz0 = Infinity, pz1 = -Infinity, py0 = Infinity, py1 = -Infinity;
      for (const t of tris) for (let k = 0; k < 3; k++) {
        const v = m.T[t * 3 + k];
        px0 = Math.min(px0, m.P[v * 3]); px1 = Math.max(px1, m.P[v * 3]);
        py0 = Math.min(py0, m.P[v * 3 + 1]); py1 = Math.max(py1, m.P[v * 3 + 1]);
        pz0 = Math.min(pz0, m.P[v * 3 + 2]); pz1 = Math.max(pz1, m.P[v * 3 + 2]);
      }
      const narrow = px1 - px0 < Math.max(0.9, (wide * 2) / guns * 0.6);
      const along = pz1 - pz0 > (py1 - py0) * 1.5;
      if (process.env.PARTS && (process.env.PARTS === "1" || process.env.PARTS === CUR_KIND)) console.log(`  part ${tris.length}t x ${px0.toFixed(2)}..${px1.toFixed(2)} y ${py0.toFixed(2)}..${py1.toFixed(2)} z ${pz0.toFixed(2)}..${pz1.toFixed(2)} (face ${face.toFixed(2)})`);
      const is = test ? test({ px0, px1, py0, py1, pz0, pz1, face })
        : narrow && along && pz1 - pz0 > 0.8 && py1 - py0 < 1.2 && (pz1 > face + minLen || pz0 > face - 0.05);
      if (is) for (const t of tris) isBarrel[t] = 1;
    }
    // `faceTest`: barrels the model draws as one piece with their gunhouse
    // (the Surcouf's), taken face by face off where each face's middle is.
    if (faceTest) for (let t = 0; t < m.T.length / 3; t++) {
      let x = 0, y = 0, z = 0;
      for (let k = 0; k < 3; k++) { const v = m.T[t * 3 + k] * 3; x += m.P[v] / 3; y += m.P[v + 1] / 3; z += m.P[v + 2] / 3; }
      if (faceTest({ x, y, z })) isBarrel[t] = 1;
    }
    const part = (want) => {
      const map = new Map();
      const P = [], T = [], C = [];
      for (let t = 0; t < m.T.length / 3; t++) {
        if ((isBarrel[t] === 1 ? 1 : 0) !== want) continue;
        for (let k = 0; k < 3; k++) {
          const v = m.T[t * 3 + k];
          let w = map.get(v);
          if (w === undefined) { w = P.length / 3; map.set(v, w); P.push(m.P[v * 3], m.P[v * 3 + 1], m.P[v * 3 + 2]); }
          T.push(w);
        }
        C.push(m.C[t]);
      }
      return { P, T, C };
    };
    return { house: part(0), barrels: part(1), face, isBarrel };
  }
  function boresOf(bar, guns, face, given = null, pitchGiven = null) {
    const xs = [];
    for (let i = 0; i < bar.P.length; i += 3) if (bar.P[i + 2] > face + 0.5) xs.push(bar.P[i]);
    xs.sort((a, b) => a - b);
    const gaps = [];
    for (let i = 1; i < xs.length; i++) gaps.push([xs[i] - xs[i - 1], (xs[i] + xs[i - 1]) / 2]);
    // `cuts`: where across the mounting one barrel's lane ends and the next
    // begins, given, for barrels drawn so coarsely that the widest gap
    // between their points is inside one of them.
    const cuts = given || gaps.sort((a, b) => b[0] - a[0]).slice(0, guns - 1).map((g) => g[1]).sort((a, b) => a - b);
    const laneOf = (x) => cuts.filter((c) => x > c).length;
    const lanes = [...Array(guns)].map(() => ({ sz: 0, sy: 0, szz: 0, szy: 0, n: 0, sx: 0, tip: -Infinity, z0: Infinity }));
    for (let i = 0; i < bar.P.length; i += 3) {
      const x = bar.P[i], y = bar.P[i + 1], z = bar.P[i + 2];
      if (z < face + 0.3) continue;
      const l = lanes[laneOf(x)];
      l.sz += z; l.sy += y; l.szz += z * z; l.szy += z * y; l.n++; l.sx += x; l.tip = Math.max(l.tip, z); l.z0 = Math.min(l.z0, z);
    }
    if (lanes.some((l) => l.n < 3)) { if (process.env.PARTS) console.log("bores", face, cuts, lanes.map((l) => l.n), bar.P.length / 3); throw new Error(`${CUR_KIND}: a gun of ${guns} has a barrel with no points to it`); }
    const fits = lanes.map((l) => {
      const den = l.n * l.szz - l.sz * l.sz;
      const slope = Math.abs(den) > 1e-9 ? (l.n * l.szy - l.sz * l.sy) / den : 0;
      const icpt = (l.sy - slope * l.sz) / l.n;
      return { x: l.sx / l.n, slope, icpt, yAt: (z) => icpt + slope * z, tip: l.tip, long: l.tip - l.z0 > 0.5, my: l.sy / l.n, mz: l.sz / l.n };
    });
    // A barrel of which no more than its muzzle stands out past the face (a
    // coarse model's, whose breech end lies inside the mounting) has no
    // slope to read: it takes its fellows', through its own points.
    const good = fits.filter((f) => f.long);
    // `pitch`: the barrels' elevation given (radians), where they are drawn
    // in pairs one over the other and a lane's fit runs from one to the next.
    const slope = pitchGiven !== null ? Math.tan(pitchGiven)
      : (good.length ? good : fits).reduce((s, f) => s + f.slope, 0) / (good.length || guns);
    if (pitchGiven !== null || (good.length && good.length < fits.length)) {
      for (const f of fits) {
        if (f.long && pitchGiven === null) continue;
        const icpt = f.my - slope * f.mz;
        f.slope = slope; f.yAt = (z) => icpt + slope * z;
      }
    }
    return { fits, pitch: Math.atan(slope) };
  }
  /**
   * `lathe: { segments, bore }`: barrels the model draws as a handful of flat
   * sides, turned afresh -- each one round, `segments` sides to it, through
   * the radius the model's own barrel has at every station along it (the
   * farthest of its points off the bore's axis there, so its taper, its
   * chase and the swell at its muzzle are the model's), open at the muzzle
   * on a bore `bore` of its radius there, painted `dark` inside.
   */
  function lathed(barrels, fits, face, level, opt) {
    const SEG = opt.segments || 32;
    const dark = PI.dark ?? 0;
    const counts = new Map();
    for (const c of barrels.C) counts.set(c, (counts.get(c) || 0) + 1);
    const paint = [...counts].sort((a, b) => b[1] - a[1])[0][0];
    const P = [], T = [], C = [];
    for (const f of fits) {
      // This barrel's points, by their distance off its axis, station by station.
      const rings = [];
      for (let i = 0; i < barrels.P.length; i += 3) {
        const x = barrels.P[i], y = barrels.P[i + 1], z = barrels.P[i + 2];
        if (fits.some((g) => Math.abs(g.x - x) < Math.abs(f.x - x))) continue;
        const r = Math.hypot(x - f.x, y - f.yAt(z));
        const ring = rings.find((q) => Math.abs(q.z - z) < 0.04);
        if (ring) ring.r = Math.max(ring.r, r); else rings.push({ z, r });
      }
      rings.sort((a, b) => a.z - b.z);
      // A station whose points all lie inside the barrel (the end of a band
      // drawn on it) is no narrowing of it: take the line of its neighbours.
      const prof = rings.filter((q, i) => i === 0 || i === rings.length - 1
        || q.r >= Math.min(rings[i - 1].r, rings[i + 1].r) - 0.01);
      // `floor`: no station narrower than that share of the muzzle's (a
      // model's barrel of three flat sides read as a spike, its root a
      // point where the few points off its axis ran out).
      if (opt.floor) { const m = prof[prof.length - 1].r * opt.floor; for (const q of prof) q.r = Math.max(q.r, m); }
      const base = P.length / 3;
      const ring = (z, r, k) => {
        for (let s = 0; s < SEG; s++) {
          const a = (s / SEG) * Math.PI * 2;
          const p = level(f.x + Math.cos(a) * r, f.yAt(z) + Math.sin(a) * r, z);
          P.push(...p);
        }
        return base + k * SEG;
      };
      let k = 0;
      const ids = [];
      for (const q of prof) ids.push(ring(q.z, q.r, k++));
      const tip = prof[prof.length - 1];
      // The muzzle's face, in to the bore, and the bore a barrel's width deep.
      const boreR = tip.r * (opt.bore ?? 0.45);
      ids.push(ring(tip.z, boreR, k++));
      ids.push(ring(tip.z - Math.max(0.6, tip.r * 2), boreR, k++));
      for (let j = 0; j + 1 < ids.length; j++) {
        const inBore = j >= ids.length - 2;
        for (let s = 0; s < SEG; s++) {
          const a = ids[j] + s, b = ids[j] + ((s + 1) % SEG), c = ids[j + 1] + s, d = ids[j + 1] + ((s + 1) % SEG);
          T.push(a, b, d, a, d, c);
          C.push(inBore ? dark : paint, inBore ? dark : paint);
        }
      }
      // Its breech end closed, inside the gunhouse.
      const back = P.length / 3;
      P.push(...level(f.x, f.yAt(prof[0].z), prof[0].z));
      for (let s = 0; s < SEG; s++) { T.push(back, ids[0] + ((s + 1) % SEG), ids[0] + s); C.push(paint); }
    }
    return creaseNormals({ P, T, C });
  }
  const DEBUG = {};
  const SKIN_CUT = {};
  const paintOf = (m) => {
    const byV = new Uint8Array(m.P.length / 3);
    for (let t = 0; t < m.T.length / 3; t++) for (let k = 0; k < 3; k++) byV[m.T[t * 3 + k]] = m.C[t];
    return (i) => PALETTE[byV[i]];
  };
  /** One of each kind, in the frame of its mounting (see prepare-brooklyn-hull.mjs). */
  let CUR_KIND = '';
  // `pivots: { kind: [[x, z] | null, ...] }` on the ship: where each mounting
  // of a kind turns, in the order the build finds them (null: the middle of
  // its foot, as before). A turret turns on its barbette's ring, and a
  // gunhouse that overhangs aft has the middle of its foot well abaft it:
  // seated there, it swung off its ring when trained (see the ring survey,
  // build/turn-audit.html).
  // Over a kind's own `pivots`, a ship's entry wins where it is not null.
  // `rests: { kind: [rad | null] }` on the ship, KINDS order: which way each
  // mounting faces stowed, over the kind's own. A mounting is otherwise faced
  // towards its furthest point from its pivot, and a pivot moved to the middle
  // of its round base can make that the back of its gunhouse.
  const withPivots = (kind, spec) => {
    // Over both: the middles of the rings build/ring-audit.mjs measured (build/ring-seats.json, by data file).
    const rung = RING_SEATS[String(cfg.out).replace(/^.*\/|\.data\.js$/g, '')]?.[kind], given = cfg.pivots && cfg.pivots[kind];
    const p = rung ? rung.map((v, i) => v || given?.[i] || null) : given, r = cfg.rests && cfg.rests[kind];
    if (!spec || (!p && !r)) return spec;
    const own = spec.pivots || [], ownR = spec.rests || [];
    return { ...spec, ...(p ? { pivots: p.map((v, i) => v || own[i] || null) } : {}),
      ...(r ? { rests: r.map((v, i) => (v ?? ownR[i] ?? spec.rest)) } : {}) };
  };
  function gunKind(kind, spec) {
    CUR_KIND = kind;
    spec = withPivots(kind, spec);
    const { minLen = 1.5, tris: tris0 = 1400, barrelTris: barrelTris0 = 400, inside = 0.4, test = null, whole = false, tubes = 0, error = 0.003, template = 0 } = spec;
    // `mountTris`: no mounting thinned under that many faces (its barrels a
    // third of it) -- thinned to a thousand or two, a gun came out crumpled.
    const tris = Math.max(tris0, cfg.mountTris || 0), barrelTris = Math.max(barrelTris0, Math.round((cfg.mountTris || 0) / 3));
    // `guns` may be a list, one count a mounting: a battery of triples and
    // twins of the one gun (the Nevada's) cut as one kind.
    const guns = Array.isArray(spec.guns) ? spec.guns[template] : spec.guns;
    const g0 = KINDS[kind][template];
    const raw = groupMesh(g0);
    const s = seatOf(raw, { ...spec, rest: (spec.rests && spec.rests[template] !== undefined) ? spec.rests[template] : spec.rest,
      pivot: spec.pivots ? spec.pivots[template] : spec.pivot });
    const local = toMount(raw, s);
    if (tubes) {
      const hd = creaseNormals(reduce(local, tris, 0.002));
      let zMax = -Infinity;
      for (let i = 2; i < local.P.length; i += 3) zMax = Math.max(zMax, local.P[i]);
      const pts = [];
      for (let i = 0; i < local.P.length; i += 3) if (local.P[i + 2] > zMax - 0.3) pts.push([local.P[i], local.P[i + 1]]);
      pts.sort((a, b) => a[0] - b[0]);
      const gaps = [];
      for (let i = 1; i < pts.length; i++) gaps.push([pts[i][0] - pts[i - 1][0], (pts[i][0] + pts[i - 1][0]) / 2]);
      const cuts = gaps.sort((a, b) => b[0] - a[0]).slice(0, tubes - 1).map((g) => g[1]).sort((a, b) => a - b);
      const lanes = [...Array(tubes)].map(() => ({ x: 0, y: 0, n: 0 }));
      for (const [x, y] of pts) { const l = lanes[cuts.filter((c) => x > c).length]; l.x += x; l.y += y; l.n++; }
      // Each tube's axis: its mouth, and the breech end of it, back along the bank.
      let zMin = Infinity;
      for (let i = 2; i < local.P.length; i += 3) zMin = Math.min(zMin, local.P[i]);
      let muzzles = lanes.map((l) => [+(l.x / Math.max(1, l.n)).toFixed(3), +(l.y / Math.max(1, l.n)).toFixed(3), +zMax.toFixed(3)]);
      {
        // Better, the tubes themselves: the runs of faces that hang together
        // and lie the long way of the bank, long and narrow, each one's
        // middle its lane and its fore end its mouth.
        const P = local.P, T = local.T;
        const up = [], id = new Map();
        const find = (a) => { while (up[a] !== a) { up[a] = up[up[a]]; a = up[a]; } return a; };
        const node = (v) => {
          const k = `${Math.round(P[v * 3] * 500)},${Math.round(P[v * 3 + 1] * 500)},${Math.round(P[v * 3 + 2] * 500)}`;
          let i = id.get(k);
          if (i === undefined) { i = up.length; id.set(k, i); up.push(i); }
          return i;
        };
        const first = [];
        for (let t = 0; t < T.length; t += 3) {
          const a = node(T[t]), b = node(T[t + 1]), c = node(T[t + 2]);
          up[find(b)] = find(a); up[find(c)] = find(a);
          first.push(a);
        }
        const runs = new Map();
        for (let t = 0; t < T.length / 3; t++) {
          const r = find(first[t]);
          let q = runs.get(r);
          if (!q) runs.set(r, q = { lo: [Infinity, Infinity, Infinity], hi: [-Infinity, -Infinity, -Infinity] });
          for (let k = 0; k < 3; k++) {
            const v = T[t * 3 + k];
            for (let c = 0; c < 3; c++) { q.lo[c] = Math.min(q.lo[c], P[v * 3 + c]); q.hi[c] = Math.max(q.hi[c], P[v * 3 + c]); }
          }
        }
        const len = zMax - zMin;
        const long = [...runs.values()].filter((q) => q.hi[2] - q.lo[2] > Math.min(len * 0.45, 3.0) && q.hi[0] - q.lo[0] < 1.0 && q.hi[1] - q.lo[1] < 1.0)
          .sort((a, b) => (b.hi[2] - b.lo[2]) - (a.hi[2] - a.lo[2]));
        // One to a lane: the longest at each place across the bank.
        const picked = [];
        for (const q of long) {
          const x = (q.lo[0] + q.hi[0]) / 2;
          if (picked.every((o) => Math.abs((o.lo[0] + o.hi[0]) / 2 - x) > 0.3)) picked.push(q);
          if (picked.length === tubes) break;
        }
        if (picked.length === tubes) {
          // `mouth: 'fore'`: the bank's fore end. The Takao's tubes are drawn
          // in lengths, and the longest runs found ended mid-tube.
          const mouth = spec.mouth === 'fore' ? zMax : Math.max(...picked.map((q) => q.hi[2]));
          muzzles = picked.map((q) => [+((q.lo[0] + q.hi[0]) / 2).toFixed(3), +((q.lo[1] + q.hi[1]) / 2).toFixed(3), +mouth.toFixed(3)])
            .sort((a, b) => a[0] - b[0]);
        } else console.log(`${kind}: ${picked.length} of ${tubes} tubes found as runs of their own; mouths from the fore end`);
      }
      // `mouths`: said outright, for a bank under a house of its own (the Panzerschiffe's), whose walls read as tubes.
      if (spec.mouths) muzzles = spec.mouths;
      let roof = 0;
      for (let i = 1; i < hd.P.length; i += 3) roof = Math.max(roof, hd.P[i]);
      console.log(`${kind}: bank of ${tubes}, ${hd.T.length / 3} triangles, mouths ${muzzles.map((m) => m.join(',')).join(' ')}, breech ${zMin.toFixed(2)}`);
      DEBUG[kind] = { hd, bd: { P: [], N: [], T: [], C: [] }, trunnion: [0, 0, 0], pitch: 0 };
      return {
        house: packPieceCompact(hd, paintOf(hd), spec.fine).toString('base64'), guns: null,
        trunnion: [0, 0, 0], muzzles, pitch: 0, roof: +roof.toFixed(3), breech: +zMin.toFixed(3),
      };
    }
    // `elevate: { lift, pitch, trunnion, minRun }`: a rocket launcher, its
    // box of tubes elevating on its trunnions and the rest training (the
    // Hyuga's 12 cm, the Hood's UP). No barrels to find: what goes up is
    // every face wholly inside `lift` (mounting frame: x across, y over its
    // foot, z out along its rest), and with `minRun` only faces of runs of
    // at least that many. `pitch` is roughly how far up the model draws the
    // tubes; it is read again off the box itself (the side of least area in
    // the vertical plane through the bore), and the cut is levelled by it.
    // `trunnion: [y, z]` in the same frame (else the middle of the box).
    if (spec.elevate) {
      const E = spec.elevate;
      const P = local.P, T = local.T, nf = T.length / 3;
      const runN = new Map();
      for (let t = 0; t < nf; t++) runN.set(local.LF[t], (runN.get(local.LF[t]) || 0) + 1);
      const inR = (r, v) => !r || (v >= r[0] && v <= r[1]);
      const up = new Uint8Array(nf);
      for (let t = 0; t < nf; t++) {
        if (E.minRun && runN.get(local.LF[t]) < E.minRun) continue;
        let all = true;
        for (let k = 0; k < 3 && all; k++) {
          const v = T[t * 3 + k] * 3;
          all = inR(E.lift.x, P[v]) && inR(E.lift.y, P[v + 1]) && inR(E.lift.z, P[v + 2]);
        }
        up[t] = all ? 1 : 0;
      }
      // `whole`: only runs every face of which is inside (a frame reaching
      // across the box stays with the base).
      if (E.whole) {
        const out = new Set();
        for (let t = 0; t < nf; t++) if (!up[t]) out.add(local.LF[t]);
        for (let t = 0; t < nf; t++) if (out.has(local.LF[t])) up[t] = 0;
      }
      const pts = [];
      for (let t = 0; t < nf; t++) if (up[t]) for (let k = 0; k < 3; k++) { const v = T[t * 3 + k] * 3; pts.push([P[v], P[v + 1], P[v + 2]]); }
      if (!pts.length) throw new Error(`${kind}: nothing in the elevating box`);
      // The box's lie in the bore's vertical plane: the angle of least area.
      let best = null;
      for (let a = 0; a < Math.PI / 2; a += 0.0025) {
        const c = Math.cos(a), s = Math.sin(a);
        let u0 = Infinity, u1 = -Infinity, w0 = Infinity, w1 = -Infinity;
        for (const [, y, z] of pts) { const u = z * c + y * s, w = y * c - z * s; u0 = Math.min(u0, u); u1 = Math.max(u1, u); w0 = Math.min(w0, w); w1 = Math.max(w1, w); }
        const area = (u1 - u0) * (w1 - w0);
        if (!best || area < best.area) best = { a, area };
      }
      // The two sides of the box are the bore's line and across it: the one
      // nearer what the model was said to draw.
      const cands = [best.a, best.a + Math.PI / 2, best.a - Math.PI / 2].filter((a) => a > -0.2 && a < Math.PI / 2 + 0.2);
      const pitch = cands.reduce((p, a) => (Math.abs(a - (E.pitch ?? 0.7)) < Math.abs(p - (E.pitch ?? 0.7)) ? a : p));
      let ty, tz;
      if (E.trunnion) [ty, tz] = E.trunnion;
      else {
        let y0 = Infinity, y1 = -Infinity, z0 = Infinity, z1 = -Infinity;
        for (const [, y, z] of pts) { y0 = Math.min(y0, y); y1 = Math.max(y1, y); z0 = Math.min(z0, z); z1 = Math.max(z1, z); }
        ty = (y0 + y1) / 2; tz = (z0 + z1) / 2;
      }
      const c = Math.cos(pitch), sn = Math.sin(pitch);
      const level = (x, y, z) => { const dy = y - ty, dz = z - tz; return [x, dy * c - dz * sn, dy * sn + dz * c]; };
      const part = (want, lv) => {
        const map = new Map(), Pp = [], Tp = [], Cp = [];
        for (let t = 0; t < nf; t++) {
          if (up[t] !== want) continue;
          for (let k = 0; k < 3; k++) {
            const v = T[t * 3 + k];
            let w = map.get(v);
            if (w === undefined) { w = Pp.length / 3; map.set(v, w); Pp.push(...(lv ? lv(P[v * 3], P[v * 3 + 1], P[v * 3 + 2]) : [P[v * 3], P[v * 3 + 1], P[v * 3 + 2]])); }
            Tp.push(w);
          }
          Cp.push(local.C[t]);
        }
        return { P: Pp, T: Tp, C: Cp };
      };
      const hd = creaseNormals(reduce(part(0), tris, 0.003));
      const bd = creaseNormals(reduce(part(1, level), barrelTris, 0.002));
      // Its mouths: the fore face of the box, levelled, at its middle.
      let zf = -Infinity, ya = Infinity, yb = -Infinity, xa = Infinity, xb = -Infinity;
      for (let i = 0; i < bd.P.length; i += 3) zf = Math.max(zf, bd.P[i + 2]);
      for (let i = 0; i < bd.P.length; i += 3) {
        if (bd.P[i + 2] < zf - 0.15) continue;
        ya = Math.min(ya, bd.P[i + 1]); yb = Math.max(yb, bd.P[i + 1]); xa = Math.min(xa, bd.P[i]); xb = Math.max(xb, bd.P[i]);
      }
      const muzzles = [[+((xa + xb) / 2).toFixed(3), +((ya + yb) / 2).toFixed(3), +zf.toFixed(3)]];
      let roof = 0;
      for (let i = 1; i < hd.P.length; i += 3) roof = Math.max(roof, hd.P[i]);
      console.log(`${kind}: launcher, house ${hd.T.length / 3} triangles, tubes ${bd.T.length / 3}; trunnion ${ty.toFixed(2)}/${tz.toFixed(2)}, `
        + `stowed at ${(pitch * 180 / Math.PI).toFixed(1)} deg, mouths ${muzzles[0].join(',')} across ${(xb - xa).toFixed(2)} x ${(yb - ya).toFixed(2)}`);
      DEBUG[kind] = { hd, bd, trunnion: [0, ty, tz], pitch };
      return {
        house: packPieceCompact(hd, paintOf(hd)).toString('base64'),
        guns: packPieceCompact(bd, paintOf(bd)).toString('base64'),
        trunnion: [0, +ty.toFixed(3), +tz.toFixed(3)], muzzles, pitch: +pitch.toFixed(4), roof: +roof.toFixed(3),
        face: [+(xb - xa).toFixed(3), +(yb - ya).toFixed(3)],
      };
    }
    // `lifts: { nodes, trunnion: [y, z], pitch }`: a model that draws what
    // elevates as pieces of its own: exactly those nodes' faces go up, about
    // the trunnion given (mounting frame, metres over its foot), drawn at
    // `pitch`; trunnion and pitch may be lists, one entry a mounting. Nothing
    // is guessed off the shape of a barrel (the De Ruyter's). `stagger`: how far
    // some of its muzzles stand behind the foremost (an eight-barrelled pom-pom's).
    if (spec.lifts) {
      const E = spec.lifts, up = new Set(E.nodes);
      const at = (v) => (Array.isArray(v) && Array.isArray(v[0]) ? v[template] : v);
      const [ty, tz] = at(E.trunnion), pitch = Array.isArray(E.pitch) ? E.pitch[template] : E.pitch;
      const nodeOf = [...g0].sort((a, b) => a - b).map((t) => model.L[t]);
      const { P, T } = local, nf = T.length / 3;
      if (nodeOf.length !== nf) throw new Error(`${kind}: its faces and its nodes do not match`);
      const c = Math.cos(pitch), sn = Math.sin(pitch);
      const part = (want) => {
        const map = new Map(), Q = { P: [], T: [], C: [] };
        for (let t = 0; t < nf; t++) {
          if (up.has(nodeOf[t]) !== want) continue;
          for (let k = 0; k < 3; k++) {
            const v = T[t * 3 + k];
            if (!map.has(v)) {
              map.set(v, Q.P.length / 3);
              const x = P[v * 3], y = P[v * 3 + 1] - ty, z = P[v * 3 + 2] - tz;
              if (want) Q.P.push(x, y * c - z * sn, y * sn + z * c); else Q.P.push(x, y + ty, z + tz);
            }
            Q.T.push(map.get(v));
          }
          Q.C.push(local.C[t]);
        }
        return Q;
      };
      const bar = part(true);
      if (!bar.T.length) throw new Error(`${kind}: none of the nodes that elevate is in it`);
      // Each gun's muzzle: the fore end of its lane, at the middle of what is there.
      // `stagger`: how far abaft the longest reach one gun's muzzle may lie (a triple whose middle gun is set back).
      let zMax = -Infinity;
      for (let i = 2; i < bar.P.length; i += 3) zMax = Math.max(zMax, bar.P[i]);
      const tips = [];
      for (let i = 0; i < bar.P.length; i += 3) if (bar.P[i + 2] > zMax - 0.05 - (spec.stagger || 0)) tips.push([bar.P[i], bar.P[i + 1], bar.P[i + 2]]);
      // Three guns or more: the tips fall into as many bunches, port to starboard, wherever they stand.
      // `mouths`: where they are, told outright (a rack whose tubes all but touch).
      const lanes = guns < 3 || spec.mouths ? null : bunches(tips, guns);
      const muzzles = spec.mouths ? spec.mouths.map(([x, y]) => [x, y, +zMax.toFixed(3)]) : [...Array(guns)].map((_, i) => {
        const lane = lanes ? lanes[i] : tips.filter(([x]) => guns === 1 || (x > 0) === (i > 0));
        const mid = (k) => (Math.min(...lane.map((q) => q[k])) + Math.max(...lane.map((q) => q[k]))) / 2;
        const end = spec.stagger ? Math.max(...lane.map((q) => q[2])) : zMax;
        return [+mid(0).toFixed(3), +mid(1).toFixed(3), +end.toFixed(3)];
      });
      const hd = creaseNormals(reduce(part(false), tris, error)), bd = creaseNormals(reduce(bar, barrelTris, 0.002));
      let roof = 0;
      for (let i = 1; i < hd.P.length; i += 3) roof = Math.max(roof, hd.P[i]);
      const trunnion = [0, +ty.toFixed(3), +tz.toFixed(3)];
      console.log(`${kind} ${template}: by its parts, house ${hd.T.length / 3} triangles, guns ${bd.T.length / 3}; trunnion ${ty}/${tz}, drawn at ${(pitch * 180 / Math.PI).toFixed(1)} deg, muzzles ${muzzles.join(' ')}`);
      DEBUG[kind] = { hd, bd, trunnion, pitch };
      return {
        house: packPieceCompact(hd, paintOf(hd), spec.fine).toString('base64'), guns: packPieceCompact(bd, paintOf(bd), spec.fine).toString('base64'),
        trunnion, muzzles, pitch: +pitch.toFixed(4), roof: +roof.toFixed(3),
      };
    }
    if (whole) {
      const hd = creaseNormals(reduce(local, tris, error, spec.flags || []));
      let roof = 0, tip = null, far = -1;
      for (let i = 0; i < hd.P.length; i += 3) {
        roof = Math.max(roof, hd.P[i + 1]);
        const d = Math.hypot(hd.P[i + 1], hd.P[i + 2]);
        if (hd.P[i + 2] > 0 && d > far) { far = d; tip = [0, hd.P[i + 1], hd.P[i + 2]]; }
      }
      if (!tip) tip = [0, roof * 0.6, 0.5];
      const trunnion = [0, +(roof * 0.55).toFixed(3), 0];
      const muzzles = [[0, +(tip[1] - trunnion[1]).toFixed(3), +tip[2].toFixed(3)]];
      console.log(`${kind}: whole, ${hd.T.length / 3} triangles, muzzle ${muzzles[0].join(',')}, roof ${roof.toFixed(2)}`);
      DEBUG[kind] = { hd, bd: { P: [], N: [], T: [], C: [] }, trunnion, pitch: 0 };
      return { house: packPieceCompact(hd, paintOf(hd), spec.fine).toString('base64'), guns: null, trunnion, muzzles, pitch: 0, roof: +roof.toFixed(3) };
    }
    // `faceFirst`: the face given (`face`/`faces`) is the one barrels are
    // told by too, not only the bores and bags (a face read far forward,
    // past the barrels' roots, left them in the gunhouse).
    const given = (spec.faces && spec.faces[template] != null) ? spec.faces[template] : spec.face;
    const sp = splitBarrels({ ...local, LF: raw.LF }, guns, minLen, test, spec.faceTest || null, spec.faceFirst ? given : null);
    // `faceFromRoot: d`: each mounting's face d metres behind its own
    // barrels' roots, where its seat falls (her mountings' seats are not
    // all the same distance from their guns).
    let faceGiven = (spec.faces && spec.faces[template] != null) ? spec.faces[template] : (spec.face ?? sp.face);
    if (spec.faceFromRoot != null) {
      let root = Infinity;
      for (let i = 2; i < sp.barrels.P.length; i += 3) root = Math.min(root, sp.barrels.P[i]);
      if (root < Infinity) faceGiven = root - spec.faceFromRoot;
    }
    // Which of the mounting's faces are its barrels, for its skin.
    // And what stands before its face -- the canvas blast bags round the
    // barrels where they go through it -- goes up with them.
    {
      // A bag is round its barrel: nothing further off any barrel's axis
      // than `bagR` goes, whatever else stands before the face.
      const f = faceGiven;
      const fits = boresOf(sp.barrels, guns, f, spec.cuts || null, spec.pitch ?? null).fits;
      const R = spec.bagR ?? 1.3;
      // `bagReach`: a bag begins within that much of the face; what lies
      // further out under the barrels is on her deck (the Ise's fittings
      // under No.1's muzzles went up with the guns).
      const REACH = spec.bagReach ?? Infinity;
      const T = local.T, P = local.P;
      for (let t = 0; t < T.length / 3 && spec.bags !== false; t++) {
        if (sp.isBarrel[t]) continue;
        let fore = true;
        for (let k = 0; k < 3; k++) {
          const v = T[t * 3 + k] * 3, x = P[v], y = P[v + 1], z = P[v + 2];
          if (z < f + (spec.bagGap ?? 0.05) || z > f + REACH || !fits.some((b) => Math.hypot(x - b.x, y - b.yAt(z)) < R)) fore = false;
        }
        if (fore) sp.isBarrel[t] = 2;
      }
      // With `bagsUp`, a whole piece through the face round a barrel (a
      // sleeve or collar whose after end is inside the gunhouse) goes up too.
      if (spec.bagsUp ?? cfg.bagsUp) {
        const byPiece = new Map();
        for (let t = 0; t < T.length / 3; t++) {
          const lf = raw.LF[t];
          if (!byPiece.has(lf)) byPiece.set(lf, []);
          byPiece.get(lf).push(t);
        }
        for (const tris of byPiece.values()) {
          if (tris.some((t) => sp.isBarrel[t] === 1)) continue;
          let z0 = Infinity, z1 = -Infinity, x0 = Infinity, x1 = -Infinity, ok = true;
          for (const t of tris) for (let k = 0; k < 3 && ok; k++) {
            const v = T[t * 3 + k] * 3, x = P[v], y = P[v + 1], z = P[v + 2];
            z0 = Math.min(z0, z); z1 = Math.max(z1, z); x0 = Math.min(x0, x); x1 = Math.max(x1, x);
            if (!fits.some((b) => Math.hypot(x - b.x, y - b.yAt(z)) < R)) ok = false;
          }
          if (ok && z1 > f + 0.15 && z0 > f - (x1 - x0 < 1.5 ? 2.5 : 1.5) && z0 < f + REACH) for (const t of tris) sp.isBarrel[t] = 2;
        }
        // `hoodR: [rx, ry]`: a canvas hood (bloomer) drawn as a piece of its
        // own, standing high over its bore (the Wichita's: 1.5 m above it, 0.6
        // m across), goes up whole when it lies within rx across and ry up or
        // down of one bore; the plates between the hoods stay.
        if (spec.hoodR) {
          const [rx, ry] = spec.hoodR;
          let hoods = 0;
          for (const tris of byPiece.values()) {
            if (tris.some((t) => sp.isBarrel[t] === 1) || tris.every((t) => sp.isBarrel[t] === 2)) continue;
            let z0 = Infinity, z1 = -Infinity, bi = -1, ok = true;
            for (const t of tris) for (let k = 0; k < 3 && ok; k++) {
              const v = T[t * 3 + k] * 3, x = P[v], y = P[v + 1], z = P[v + 2];
              z0 = Math.min(z0, z); z1 = Math.max(z1, z);
              const i = fits.findIndex((b) => Math.abs(x - b.x) < rx && Math.abs(y - b.yAt(z)) < ry);
              if (i < 0 || (bi >= 0 && i !== bi)) ok = false; else bi = i;
            }
            if (ok && z1 > f + 0.15 && z0 > f - 2.5 && z0 < f + REACH) { for (const t of tris) sp.isBarrel[t] = 2; hoods++; }
          }
          if (process.env.BAGS) console.log(`${kind}: ${hoods} hoods go up with the barrels`);
        }
        // And a run of faces joined only to each other, drawn in one mesh
        // with the gunhouse: a sleeve or collar round a bore at the face
        // (the Tillman's 16-inch drew theirs so, and they stayed level as
        // the barrels rose out of them). Close round its barrel only: no
        // further off the bore than twice the barrel's own root, so the
        // seats and shields of an open mounting stay where they are.
        // (The barrel's root: the model's barrels may begin well out past
        // the face, the bags and sleeves between.)
        let rootZ = Infinity;
        for (let t = 0; t < T.length / 3; t++) if (sp.isBarrel[t] === 1) for (let k = 0; k < 3; k++) rootZ = Math.min(rootZ, P[T[t * 3 + k] * 3 + 2]);
        const near = fits.map(() => 0);
        for (let t = 0; t < T.length / 3; t++) {
          if (sp.isBarrel[t] !== 1) continue;
          for (let k = 0; k < 3; k++) {
            const v = T[t * 3 + k] * 3, x = P[v], y = P[v + 1], z = P[v + 2];
            if (z > Math.max(f, rootZ) + 1.5) continue;
            let bi = 0, bd = Infinity;
            fits.forEach((b, i) => { const d = Math.hypot(x - b.x, y - b.yAt(z)); if (d < bd) { bd = d; bi = i; } });
            near[bi] = Math.max(near[bi], bd);
          }
        }
        const lim = near.map((r) => Math.min(R, Math.max(0.12, r * 2.2)));
        if (process.env.BAGDUMP) {
          let bz0 = Infinity, bz1 = -Infinity, nb = 0;
          for (let t = 0; t < T.length / 3; t++) if (sp.isBarrel[t] === 1) { nb++; for (let k = 0; k < 3; k++) { const z = P[T[t * 3 + k] * 3 + 2]; bz0 = Math.min(bz0, z); bz1 = Math.max(bz1, z); } }
          console.log(`  ${kind}: face ${f.toFixed(2)} barrels ${nb} z ${bz0.toFixed(2)}..${bz1.toFixed(2)} near ${near.map((r) => r.toFixed(2)).join('/')}`);
        }
        const key = new Map(), up = [];
        const find = (a) => { while (up[a] !== a) { up[a] = up[up[a]]; a = up[a]; } return a; };
        for (let t = 0; t < T.length / 3; t++) up[t] = t;
        for (let t = 0; t < T.length / 3; t++) {
          if (sp.isBarrel[t]) continue;
          for (let k = 0; k < 3; k++) {
            const v = T[t * 3 + k] * 3;
            const kk = `${Math.round(P[v] * 500)},${Math.round(P[v + 1] * 500)},${Math.round(P[v + 2] * 500)}`;
            const o = key.get(kk);
            if (o === undefined) key.set(kk, t); else up[find(t)] = find(o);
          }
        }
        const runs = new Map();
        for (let t = 0; t < T.length / 3; t++) {
          if (sp.isBarrel[t]) continue;
          const r = find(t);
          if (!runs.has(r)) runs.set(r, []);
          runs.get(r).push(t);
        }
        let lifted = 0;
        for (const tris of runs.values()) {
          let z0 = Infinity, z1 = -Infinity, x0 = Infinity, x1 = -Infinity, ok = true;
          for (const t of tris) for (let k = 0; k < 3 && ok; k++) {
            const v = T[t * 3 + k] * 3, x = P[v], y = P[v + 1], z = P[v + 2];
            z0 = Math.min(z0, z); z1 = Math.max(z1, z); x0 = Math.min(x0, x); x1 = Math.max(x1, x);
            if (!fits.some((b, i) => Math.hypot(x - b.x, y - b.yAt(z)) < lim[i])) ok = false;
          }
          if (process.env.BAGDUMP && z1 > f + 0.15 && tris.length > 8) {
            let dm = 0;
            for (const t of tris) for (let k = 0; k < 3; k++) { const v = T[t * 3 + k] * 3; dm = Math.max(dm, Math.min(...fits.map((b) => Math.hypot(P[v] - b.x, P[v + 1] - b.yAt(P[v + 2]))))); }
            if (dm < 2) console.log(`  run ${tris.length} faces z ${(z0 - f).toFixed(2)}..${(z1 - f).toFixed(2)} off bore ${dm.toFixed(2)} lim ${lim.map((l) => l.toFixed(2)).join('/')} ${ok && z0 > f - 4 ? 'UP' : ''}`);
          }
          // Tight on its bore, a sleeve may run back deep into the gunhouse
          // (the Tillman's 2.7 m): its after end stays hidden in there.
          if (ok && z1 > f + 0.15 && z0 > f - 4 && z0 < f + REACH) { for (const t of tris) sp.isBarrel[t] = 2; lifted += tris.length; }
        }
        // And the rest of a bag some of whose faces went up: a cone of
        // canvas off a sloped face (the Yamato's 15.5 cm) has its after rim
        // behind the face line, and raised it tore, a fan of its faces left
        // hanging off the gunhouse. Joined to the bag, round a bore within
        // the bag's reach, and no deeper than a hand or so behind the face,
        // all of it goes.
        if (spec.bagRims !== false) {
          const up2 = [];
          const find2 = (a) => { while (up2[a] !== a) { up2[a] = up2[up2[a]]; a = up2[a]; } return a; };
          const key2 = new Map();
          for (let t = 0; t < T.length / 3; t++) up2[t] = t;
          for (let t = 0; t < T.length / 3; t++) {
            if (sp.isBarrel[t] === 1) continue;
            for (let k = 0; k < 3; k++) {
              const v = T[t * 3 + k] * 3;
              const kk = `${Math.round(P[v] * 500)},${Math.round(P[v + 1] * 500)},${Math.round(P[v + 2] * 500)}`;
              const o = key2.get(kk);
              if (o === undefined) key2.set(kk, t); else up2[find2(t)] = find2(o);
            }
          }
          const runs2 = new Map();
          for (let t = 0; t < T.length / 3; t++) {
            if (sp.isBarrel[t] === 1) continue;
            const r = find2(t);
            if (!runs2.has(r)) runs2.set(r, []);
            runs2.get(r).push(t);
          }
          const back = spec.bagBack ?? 0.8;
          let rims = 0;
          for (const tris of runs2.values()) {
            if (!tris.some((t) => sp.isBarrel[t] === 2) || tris.every((t) => sp.isBarrel[t] === 2)) continue;
            let ok = true;
            for (const t of tris) for (let k = 0; k < 3 && ok; k++) {
              const v = T[t * 3 + k] * 3, x = P[v], y = P[v + 1], z = P[v + 2];
              if (z < f - back || !fits.some((b) => Math.hypot(x - b.x, y - b.yAt(z)) < R)) ok = false;
            }
            if (!ok) continue;
            for (const t of tris) if (!sp.isBarrel[t]) { sp.isBarrel[t] = 2; rims++; }
          }
          // A bag drawn in one mesh with the gunhouse is welded to its face
          // plate, so it is no run of its own: its faces are taken one by
          // one -- round one bore, out past the face, and lying along the
          // bore (a cone's side), not across it as the plate does.
          for (let t = 0; t < T.length / 3; t++) {
            if (sp.isBarrel[t]) continue;
            const V = [0, 1, 2].map((k) => { const v = T[t * 3 + k] * 3; return [P[v], P[v + 1], P[v + 2]]; });
            const zs = V.map((p) => p[2]);
            if (Math.min(...zs) < f - back || Math.max(...zs) < f + 0.3 || Math.min(...zs) > f + REACH) continue;
            const bi = fits.findIndex((b) => V.every((p) => Math.hypot(p[0] - b.x, p[1] - b.yAt(p[2])) < R));
            if (bi < 0) continue;
            const u = V[1].map((c, k) => c - V[0][k]), w = V[2].map((c, k) => c - V[0][k]);
            const n = [u[1] * w[2] - u[2] * w[1], u[2] * w[0] - u[0] * w[2], u[0] * w[1] - u[1] * w[0]];
            const nl = Math.hypot(...n) || 1;
            if (Math.abs(n[2] / nl) > (spec.bagAlong ?? 0.6)) continue;
            sp.isBarrel[t] = 2; rims++;
          }
          lifted += rims;
          if (rims && process.env.BAGS) console.log(`${kind}: ${rims} faces of bags' rims go up with them`);
        }
        if (lifted && process.env.BAGS) console.log(`${kind}: ${lifted} faces of sleeves round the bores go up with the barrels`);
      }
    }
    (SKIN_CUT[kind] || (SKIN_CUT[kind] = {}))[template] = { tris: [...g0].sort((a, b) => a - b), isBarrel: sp.isBarrel };
    let { house, barrels } = sp;
    const face = faceGiven;
    const { fits, pitch } = boresOf(barrels, guns, face, spec.cuts || null, spec.pitch ?? null);
    // `slopedFace: { dz, k, r, gap }`: a sloped face, z = face + dz +
    // k * (y - trunnion's y). What of the bags lies behind it, hidden in the
    // gunhouse at rest, stays there (raised, it swung out through the face
    // under the guns); and with `r`, every face of the gunhouse mesh within
    // r of a bore, standing out past it by `gap` and short of the barrel's
    // root, goes up: bloomers welded to the face (the Iowa's), which no run
    // of their own let the bag rules find.
    if (spec.slopedFace && (spec.bagsUp ?? cfg.bagsUp)) {
      const { dz = 0, k = 0, r = 0, gap = 0.1, centroid = false } = spec.slopedFace;
      const ty0 = fits.reduce((a, f) => a + f.yAt(face - inside), 0) / guns;
      let rootZ = Infinity;
      for (let t = 0; t < local.T.length / 3; t++) if (sp.isBarrel[t] === 1) for (let q = 0; q < 3; q++) rootZ = Math.min(rootZ, local.P[local.T[t * 3 + q] * 3 + 2]);
      const plane = (y) => face + dz + k * (y - ty0);
      let kept = 0, up = 0;
      for (let t = 0; t < local.T.length / 3; t++) {
        if (sp.isBarrel[t] === 1) continue;
        let cy = 0, cz = 0, fore = true, round = true;
        for (let q = 0; q < 3; q++) {
          const v = local.T[t * 3 + q] * 3, x = local.P[v], y = local.P[v + 1], z = local.P[v + 2];
          cy += y / 3; cz += z / 3;
          if ((!centroid && z < plane(y) + gap) || z > rootZ + 0.3) fore = false;
          if (!fits.some((f) => Math.hypot(x - f.x, y - f.yAt(z)) < r)) round = false;
        }
        // `centroid`: a sleeve that begins at the face is told by its middle.
        if (centroid && cz < plane(cy) + gap) fore = false;
        if (sp.isBarrel[t] === 2 && cz < plane(cy)) { sp.isBarrel[t] = 0; kept++; }
        else if (!sp.isBarrel[t] && r && fore && round) { sp.isBarrel[t] = 2; up++; }
      }
      if (process.env.SLOPEDUMP) {
        const h = {};
        for (let t = 0; t < local.T.length / 3; t++) {
          let cx = 0, cy = 0, cz = 0;
          for (let q = 0; q < 3; q++) { const v = local.T[t * 3 + q] * 3; cx += local.P[v] / 3; cy += local.P[v + 1] / 3; cz += local.P[v + 2] / 3; }
          const d = Math.min(...fits.map((f) => Math.hypot(cx - f.x, cy - f.yAt(cz))));
          if (d > 1.5 || cz < face) continue;
          const key = `z${Math.floor(cz * 2) / 2} d${Math.floor(d * 4) / 4} ${sp.isBarrel[t]} ${(cz - plane(cy)).toFixed(1)}`;
          h[key] = (h[key] || 0) + 1;
        }
        console.log(rootZ, ty0, Object.entries(h).sort().map(([a2, b2]) => a2 + ':' + b2).join('\n'));
      }
      if (process.env.BAGS) console.log(`${kind}: sloped face: ${kept} faces of bags stay behind it, ${up} round the bores before it go up`);
    }
    // `cradle: [box]`: boxes in the trunnion's frame (x across, y up, z
    // out along the bore, metres off the trunnion) whose faces, every point
    // inside, go up with the barrels: a gun whose receiver and ammunition
    // box elevate with it in a yoke that only trains (the Burke's Mk 38).
    if (spec.cradle) {
      const tz0 = face - inside, ty0 = fits.reduce((a, f) => a + f.yAt(tz0), 0) / guns;
      const inB = (B, x, y, z) => x >= B.x[0] && x <= B.x[1] && y >= B.y[0] && y <= B.y[1] && z >= B.z[0] && z <= B.z[1];
      let up = 0;
      // Without `bagsUp` the bags marked for her skin alone stay behind.
      if (!(spec.bagsUp ?? cfg.bagsUp)) for (let t = 0; t < local.T.length / 3; t++) if (sp.isBarrel[t] === 2) sp.isBarrel[t] = 0;
      for (let t = 0; t < local.T.length / 3; t++) {
        if (sp.isBarrel[t]) continue;
        let all = true;
        for (let q = 0; q < 3 && all; q++) {
          const v = local.T[t * 3 + q] * 3;
          all = spec.cradle.some((B) => inB(B, local.P[v], local.P[v + 1] - ty0, local.P[v + 2] - tz0));
        }
        if (all) { sp.isBarrel[t] = 2; up++; }
      }
      if (process.env.CRADLEDUMP) {
        const h = {};
        for (let t = 0; t < local.T.length / 3; t++) {
          let cx = 0, cy = 0, cz = 0;
          for (let q = 0; q < 3; q++) { const v = local.T[t * 3 + q] * 3; cx += local.P[v] / 3; cy += local.P[v + 1] / 3; cz += local.P[v + 2] / 3; }
          const key = `y${(Math.floor((cy - ty0) * 5) / 5).toFixed(1)} z${(Math.floor((cz - tz0) * 2) / 2).toFixed(1)} x${(Math.floor(cx * 5) / 5).toFixed(1)} ${sp.isBarrel[t]}`;
          h[key] = (h[key] || 0) + 1;
        }
        console.log(Object.entries(h).sort().map(([a2, b2]) => a2 + ':' + b2).join('\n'));
      }
      if (process.env.BAGS) console.log(`${kind}: cradle: ${up} faces go up with the barrels`);
    }
    if (process.env.FRONTDUMP && process.env.FRONTDUMP == String(template) && CUR_KIND === kind) {
      const h = {};
      for (let t = 0; t < local.T.length / 3; t++) {
        let cx = 0, cy = 0, cz = 0;
        for (let q = 0; q < 3; q++) { const v = local.T[t * 3 + q] * 3; cx += local.P[v] / 3; cy += local.P[v + 1] / 3; cz += local.P[v + 2] / 3; }
        if (cz < face - 1 || cz > face + 3 || Math.abs(cx) > 2 || sp.isBarrel[t] === 1) continue;
        const k = `z${(Math.floor(cz * 4) / 4).toFixed(2)} x${(Math.round(cx * 4) / 4).toFixed(2)} y${(Math.round(cy * 4) / 4).toFixed(2)} b${sp.isBarrel[t]}`;
        h[k] = (h[k] || 0) + 1;
      }
      console.log('FRONT', face, JSON.stringify(boresOf(sp.barrels, guns, face, spec.cuts || null, spec.pitch ?? null).fits.map((f) => [f.x, f.yAt(face), f.yAt(face + 2)])));
      console.log(Object.entries(h).sort().map(([a, b]) => a + ':' + b).join('\n'));
    }
    // `bagsUp`: the blast bags found above go up with the barrels in her
    // drawn mounting too, not only in her skin (barrels that begin out at
    // the bags' ends lifted clear of them). The bores are read first, off
    // the barrels alone. On the ship's cfg it is every gun kind's.
    if ((spec.bagsUp ?? cfg.bagsUp) || spec.cradle) {
      const part = (want) => {
        const map = new Map(), P = [], T = [], C = [];
        for (let t = 0; t < local.T.length / 3; t++) {
          if ((sp.isBarrel[t] ? 1 : 0) !== want) continue;
          for (let k = 0; k < 3; k++) {
            const v = local.T[t * 3 + k];
            let w = map.get(v);
            if (w === undefined) { w = P.length / 3; map.set(v, w); P.push(local.P[v * 3], local.P[v * 3 + 1], local.P[v * 3 + 2]); }
            T.push(w);
          }
          C.push(local.C[t]);
        }
        return { P, T, C };
      };
      house = part(0); barrels = part(1);
      if (process.env.BAGDUMP) console.log(`  ${kind}: parts house ${house.T.length / 3} barrels ${barrels.T.length / 3}`);
    }
    const tz = face - inside;
    const ty = fits.reduce((a, f) => a + f.yAt(tz), 0) / guns;
    const trunnion = [0, ty, tz];
    const c = Math.cos(pitch), sn = Math.sin(pitch);
    const level = (x, y, z) => { const dy = y - ty, dz = z - tz; return [x, dy * c - dz * sn, dy * sn + dz * c]; };
    const bp = barrels.P.slice();
    for (let i = 0; i < bp.length; i += 3) { const [x, y, z] = level(bp[i], bp[i + 1], bp[i + 2]); bp[i] = x; bp[i + 1] = y; bp[i + 2] = z; }
    const muzzles = fits.map((f) => level(f.x, f.yAt(f.tip), f.tip).map((v) => +v.toFixed(3)));
    const hd = creaseNormals(reduce(house, tris, 0.003));
    let bd;
    if (spec.lathe && (spec.bagsUp ?? cfg.bagsUp)) {
      // Turned barrels and bags that go up with them: only the barrels
      // themselves are turned (turned, the bags swelled them into cones);
      // the bags ride with them as the model draws them.
      const only = (want) => {
        const map = new Map(), P2 = [], T2 = [], C2 = [];
        for (let t = 0; t < local.T.length / 3; t++) {
          if (sp.isBarrel[t] !== want) continue;
          for (let k = 0; k < 3; k++) {
            const v = local.T[t * 3 + k];
            let w = map.get(v);
            if (w === undefined) { w = P2.length / 3; map.set(v, w); P2.push(...level(local.P[v * 3], local.P[v * 3 + 1], local.P[v * 3 + 2])); }
            T2.push(w);
          }
          C2.push(local.C[t]);
        }
        return { P: P2, T: T2, C: C2 };
      };
      const own = { P: [], T: [], C: [] };
      {
        const map = new Map();
        for (let t = 0; t < local.T.length / 3; t++) {
          if (sp.isBarrel[t] !== 1) continue;
          for (let k = 0; k < 3; k++) {
            const v = local.T[t * 3 + k];
            let w = map.get(v);
            if (w === undefined) { w = own.P.length / 3; map.set(v, w); own.P.push(local.P[v * 3], local.P[v * 3 + 1], local.P[v * 3 + 2]); }
            own.T.push(w);
          }
          own.C.push(local.C[t]);
        }
      }
      const a = lathed(own, fits, face, level, spec.lathe);
      const bags = only(2);
      if (bags.T.length) {
        const b = creaseNormals(reduce(bags, Math.max(200, Math.round(barrelTris / 2)), 0.002));
        const n = a.P.length / 3;
        bd = { P: [...a.P, ...b.P], N: [...a.N, ...b.N], T: [...a.T, ...b.T.map((i) => i + n)], C: [...a.C, ...b.C] };
      } else bd = a;
    } else bd = spec.lathe ? lathed(barrels, fits, face, level, spec.lathe)
      : creaseNormals(reduce({ P: bp, T: barrels.T, C: barrels.C }, barrelTris, 0.002));
    let roof = 0;
    for (let i = 1; i < hd.P.length; i += 3) roof = Math.max(roof, hd.P[i]);
    console.log(`${kind}: house ${hd.T.length / 3} triangles, barrels ${bd.T.length / 3}; face ${face.toFixed(2)}, `
      + `trunnion ${trunnion.map((v) => v.toFixed(2)).join('/')}, stowed at ${(pitch * 180 / Math.PI).toFixed(1)} deg, `
      + `muzzles ${muzzles.map((m) => m.join(',')).join(' ')}, roof ${roof.toFixed(2)}`);
    DEBUG[kind] = { hd, bd, trunnion, pitch };
    return {
      house: packPieceCompact(hd, paintOf(hd)).toString('base64'),
      guns: packPieceCompact(bd, paintOf(bd)).toString('base64'),
      trunnion: trunnion.map((v) => +v.toFixed(3)), muzzles, pitch: +pitch.toFixed(4), roof: +roof.toFixed(3),
    };
  }
  const GUNS = {};
  for (const [kind, spec] of Object.entries(cfg.kinds || {})) {
    if (!spec.gun) continue;
    GUNS[kind] = gunKind(kind, spec.gun);
    // And every mounting of the kind as her model draws that one: no copy of
    // one of them stood in the place of another that differs from it.
    const tpl = spec.gun.template || 0;
    // `shared`: her mountings of the kind are one drawing, copied: each is
    // drawn as the one, and not written out again for every one of them.
    GUNS[kind].each = KINDS[kind].map((_, i) => {
      if (i === tpl || spec.gun.shared || (spec.gun.drawAs || {})[i] !== undefined) return null;
      // `per: { i: {...} }`: one mounting's own options over the kind's (a
      // mounting the model draws with no barrel stays `whole`).
      try { return gunKind(kind, { ...spec.gun, ...((spec.gun.per && spec.gun.per[i]) || {}), template: i }); } catch (e) {
        console.log(`${kind} ${i}: drawn as mounting ${tpl} (${e.message})`);
        return null;
      }
    });
    // `drawAs: { i: j }`: mounting i drawn as mounting j's cut, where i's own
    // barrels are welded into its gunhouse and j is the same turret (the
    // Nevada's No.2 as her No.3).
    for (const [i, j] of Object.entries(spec.gun.drawAs || {})) GUNS[kind].each[i] = +j === tpl ? null : GUNS[kind].each[j];
    CUR_KIND = kind;
  }
  function seats(kind) {
    const g0 = GUNS[kind];
    const spec = withPivots(kind, cfg.kinds[kind].gun);
    return KINDS[kind].map((gi, i) => {
      const s = seatOf(groupMesh(gi), { ...spec, rest: (spec.rests && spec.rests[i] !== undefined) ? spec.rests[i] : spec.rest,
        pivot: spec.pivots ? spec.pivots[i] : spec.pivot });
      const g = (g0.each && g0.each[i]) || g0;
      const c = Math.cos(g.pitch), sn = Math.sin(g.pitch);
      const out = g.muzzles.map(([x, y, z]) => {
        const yy = y * c + z * sn + g.trunnion[1], zz = -y * sn + z * c + g.trunnion[2];
        return [Math.hypot(x, zz), yy];
      });
      const reach = out.reduce((a, o) => a + o[0], 0) / out.length;
      // `sinks: [m, ...]`: mounting i set that many metres lower than the
      // model stands it -- a gun the model stands on a platform drawn only
      // as the frame round its floor, which stood in the air over her deck.
      if (spec.sinks && spec.sinks[i]) s.y -= spec.sinks[i];
      const my = out.reduce((a, o) => a + o[1], 0) / out.length + s.y;
      return { x: +s.x.toFixed(3), z: +s.z.toFixed(3), y: +s.y.toFixed(3), rest: +s.rest.toFixed(4), reach: +reach.toFixed(2), my: +my.toFixed(2) };
    });
  }
  const MOUNTS = Object.fromEntries(Object.keys(GUNS).map((k) => [k, seats(k)]));
  for (const [k, list] of Object.entries(MOUNTS)) {
    console.log(k, list.map((s) => `(${s.x}, ${s.z}) y ${s.y} rest ${(s.rest * 180 / Math.PI).toFixed(0)} reach ${s.reach} my ${s.my}`).join('\n   '));
  }
  // ---- her screws --------------------------------------------------------------------
  const SCREWS = (KINDS.screw || []).map((gi) => {
    const raw = groupMesh(gi);
    let x0 = Infinity, x1 = -Infinity, y0 = Infinity, y1 = -Infinity, z0 = Infinity, z1 = -Infinity;
    for (let i = 0; i < raw.P.length; i += 3) {
      x0 = Math.min(x0, raw.P[i]); x1 = Math.max(x1, raw.P[i]);
      y0 = Math.min(y0, raw.P[i + 1]); y1 = Math.max(y1, raw.P[i + 1]);
      z0 = Math.min(z0, raw.P[i + 2]); z1 = Math.max(z1, raw.P[i + 2]);
    }
    // SCREWDUMP=file: her first screw as the model drew it, unthinned (see
    // build/prepare-stern-gear.mjs), and stop.
    if (process.env.SCREWDUMP) {
      writeFileSync(process.env.SCREWDUMP, JSON.stringify({ P: Array.from(raw.P), T: Array.from(raw.T) }));
      process.exit(0);
    }
    const c = [(x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2];
    const P = raw.P.slice();
    for (let i = 0; i < P.length; i += 3) for (let k = 0; k < 3; k++) P[i + k] -= c[k];
    const m = creaseNormals(reduce({ P, T: raw.T, C: raw.C }, 400, 0.001));
    return {
      x: +c[0].toFixed(3), y: +c[1].toFixed(3), z: +c[2].toFixed(3), r: +(Math.max(x1 - x0, y1 - y0) / 2).toFixed(2),
      piece: packPieceCompact(m, paintOf(m)).toString('base64'),
    };
  });
  console.log('screws:', SCREWS.map((s) => `(${s.x}, ${s.y}, ${s.z}) r ${s.r}`).join(' '));

  // ---- a look at her, whole ----------------------------------------------------------
  if (process.env.DUMPBIN) {
    // DUMPBIN=prefix: her hull before and after its finishing, as raw points and triangles.
    const bin = (m, f) => {
      const P = Float32Array.from(m.P), T = Uint32Array.from(m.T);
      writeFileSync(f, Buffer.concat([Buffer.from(new Uint32Array([P.length, T.length]).buffer), Buffer.from(P.buffer), Buffer.from(T.buffer)]));
    };
    bin(hullRaw, `${process.env.DUMPBIN}-raw.bin`);
    bin(model, `${process.env.DUMPBIN}-all.bin`);
    bin(hull, `${process.env.DUMPBIN}-hull.bin`);
  }
  if (process.env.DUMP) dumpGlb(process.env.DUMP, hull, MOUNTS, DEBUG, PALETTE);

  // ---- her skin ----------------------------------------------------------------------
  if (cfg.skin) writeSkin(cfg, { model, SRC: SOURCE, KINDS, kindOf, NOT_HERS, WIRE, GUNS, MOUNTS, SCREWS, SKIN_CUT });

  // ---- write --------------------------------------------------------------------------
  writeFileSync(OUT_DATA,
    `// Generated by ${cfg.script} from the owner's model,\n`
    + `// ${cfg.credit}.\n`
    + `// Do not hand-edit -- regenerate from the source assets instead.\n`
    + `export const HULL_B64 = ${JSON.stringify(packed.blob.toString('base64'))};\n`
    + `// Her surface height, in centimetres, every ${HM.step} m.\n`
    + `export const SURFACE = ${JSON.stringify({ ...HM, b64: heightBytes(hm).toString('base64') })};\n`
    + `// One of each of her mountings as the model drew it, each in the frame of its own\n`
    + `// mounting: what trains, and the barrels about their trunnions.\n`
    + `export const GUNS = ${JSON.stringify(GUNS, (k, v) => (k === 'each' && Array.isArray(v) ? v.map((e, i) => (e && v.indexOf(e) < i ? v.indexOf(e) : e)) : v))};\n`
    + `// Where every one of her mountings stands, which way it faces, and its\n`
    + `// muzzles' reach and height stowed.\n`
    + `export const MOUNTS = ${JSON.stringify(MOUNTS)};\n`
    + `// Her screws, each about its hub.\n`
    + `export const SCREWS = ${JSON.stringify(SCREWS)};\n`
    + `// What the model draws that is built afresh -- catapults, lifts -- where it stood.\n`
    + `export const MEASURED = ${JSON.stringify(MEASURED)};\n`
    + `// Her lines as the model has them: keel, the deck over her insides, and\n`
    + `// her half-breadth at every half metre of height, a metre at a time.\n`
    + `export const LINES = ${JSON.stringify(LINES)};\n`
    + `// Her flight deck, a carrier's: its height and its outline (see carrier.js).\n`
    + `export const DECK = ${JSON.stringify(DECK)};\n`
    + `export const ISLAND = ${JSON.stringify(cfg.carrier ? cfg.carrier.island : null)};\n`
    + `export const EXTRA = ${JSON.stringify(cfg.extra || {})};\n`
    + `// Her cut-out cards -- railings, nets, aerial wires -- with their pictures.\n`
    + `export const CARDS = ${JSON.stringify(CARDS)};\n`);
  // `brand: true`: a model made for the game carries its mark in her data (see brand.mjs).
  if (cfg.brand) writeFileSync(OUT_DATA, stampData(readFileSync(OUT_DATA, 'utf8')));
  console.log('wrote', path.relative(ROOT, OUT_DATA), `${(readFileSync(OUT_DATA).length / 1e6).toFixed(2)} MB`);
}

// ---- her skin ----------------------------------------------------------------------
// The model as it came -- every face of it, its own normals, its own texture
// coordinates and its own pictures -- sorted into what the game draws apart:
// her hull, her rigging, and each of her mountings and its barrels, each in
// the frame krissShip.js stands it in (the frame of its own seat, and of its
// trunnion). Nothing of it is decimated, cut or repainted: what is not hers
// (strays, floaters, what her description takes off) is left out, and
// whatever the pipeline gives her and her model does not draw is built as
// before. See skin.js.
function writeSkin(cfg, { model, SRC, KINDS, kindOf, NOT_HERS, WIRE, GUNS, MOUNTS, SCREWS, SKIN_CUT }) {
  const OUT = path.isAbsolute(cfg.skin.out) ? cfg.skin.out : path.join(ROOT, cfg.skin.out);
  const { j, views } = model;
  const groups = [];
  const gid = new Map();
  const G = (key, frame = {}) => {
    if (!gid.has(key)) { gid.set(key, groups.length); groups.push({ key, ...frame }); }
    return gid.get(key);
  };
  const HULL = G('hull', { kind: 'hull' }), WIRES = G('wire', { kind: 'wire' });
  const mountOf = new Map();
  for (const kind of Object.keys(KINDS)) {
    KINDS[kind].forEach((set, i) => {
      if (kind === 'screw') {
        const sc = SCREWS[i];
        const g = G(`screw#${i}`, { kind: 'screw', at: [sc.x, sc.y, sc.z] });
        for (const t of set) mountOf.set(t, g);
        return;
      }
      if (!GUNS[kind] || !MOUNTS[kind]) return;
      const S = MOUNTS[kind][i];
      const piece = (GUNS[kind].each && GUNS[kind].each[i]) || GUNS[kind];
      const cut = SKIN_CUT[kind] && SKIN_CUT[kind][i];
      const house = G(`${kind}#${i}`, { kind: 'house', seat: S });
      const guns = cut ? G(`${kind}#${i}/guns`, { kind: 'guns', seat: S, trunnion: piece.trunnion, pitch: piece.pitch }) : house;
      if (cut) cut.tris.forEach((t, k) => mountOf.set(t, cut.isBarrel[k] ? guns : house));
      else for (const t of set) mountOf.set(t, house);
    });
  }
  const ntri = SRC.T.length / 3;
  const lab = new Int32Array(ntri).fill(-1);
  for (let t = 0; t < model.T.length / 3; t++) {
    const o = model.O[t];
    if (o === undefined || lab[o] >= 0 || NOT_HERS.has(t)) continue;
    let g;
    if (kindOf.has(t)) { g = mountOf.get(t); if (g === undefined) continue; } else g = model.L[t] === WIRE ? WIRES : HULL;
    lab[o] = g;
  }
  // Normals the model lacks, off its own faces.
  const P = model.P, NS = model.NS.slice(0, SRC.nv * 3), UV = model.UV;
  {
    const acc = new Float64Array(SRC.nv * 3);
    for (let t = 0; t < ntri; t++) {
      const [a, b, c] = [SRC.T[t * 3], SRC.T[t * 3 + 1], SRC.T[t * 3 + 2]];
      if (!Number.isNaN(NS[a * 3]) && !Number.isNaN(NS[b * 3]) && !Number.isNaN(NS[c * 3])) continue;
      const ux = P[b * 3] - P[a * 3], uy = P[b * 3 + 1] - P[a * 3 + 1], uz = P[b * 3 + 2] - P[a * 3 + 2];
      const vx = P[c * 3] - P[a * 3], vy = P[c * 3 + 1] - P[a * 3 + 1], vz = P[c * 3 + 2] - P[a * 3 + 2];
      const n = [uy * vz - uz * vy, uz * vx - ux * vz, ux * vy - uy * vx];
      for (const v of [a, b, c]) for (let k = 0; k < 3; k++) acc[v * 3 + k] += n[k];
    }
    for (let v = 0; v < SRC.nv; v++) {
      if (!Number.isNaN(NS[v * 3])) continue;
      const l = Math.hypot(acc[v * 3], acc[v * 3 + 1], acc[v * 3 + 2]) || 1;
      for (let k = 0; k < 3; k++) NS[v * 3 + k] = l === 1 && !acc[v * 3 + k] ? (k === 1 ? 1 : 0) : acc[v * 3 + k] / l;
    }
  }
  // A point of the model in the frame of its group.
  const place = (gr, p, n) => {
    if (gr.kind === 'screw') return [[p[0] - gr.at[0], p[1] - gr.at[1], p[2] - gr.at[2]], n];
    if (!gr.seat) return [p, n];
    const S = gr.seat, c = Math.cos(-S.rest), sn = Math.sin(-S.rest);
    const x = p[0] - S.x, z = p[2] - S.z;
    let q = [x * c + z * sn, p[1] - S.y, -x * sn + z * c];
    let m = [n[0] * c + n[2] * sn, n[1], -n[0] * sn + n[2] * c];
    if (gr.kind === 'guns') {
      const [, ty, tz] = gr.trunnion, pc = Math.cos(gr.pitch), ps = Math.sin(gr.pitch);
      const dy = q[1] - ty, dz = q[2] - tz;
      q = [q[0], dy * pc - dz * ps, dy * ps + dz * pc];
      m = [m[0], m[1] * pc - m[2] * ps, m[1] * ps + m[2] * pc];
    }
    return [q, m];
  };
  const tris = writeSkinModule(OUT, cfg, { groups, lab, T: SRC.T, M: SRC.M, P, NS, UV, j, views, place });
  const gone = lab.filter((l) => l < 0).length;
  console.log(`skin: ${tris} of ${ntri} faces in ${groups.length} groups; ${gone} left out;`,
    path.relative(ROOT, OUT), `${(readFileSync(OUT).length / 1e6).toFixed(2)} MB`);
}


/**
 * Write a skin data module (see skin.js): every face `lab` puts in a group,
 * per group and material, each point placed in its group's frame by
 * `place(group, point, normal)`, with the model's materials and pictures.
 * Returns how many faces went in.
 */
export function writeSkinModule(out, cfg, { groups, lab, T, M, P, NS, UV, j, views, place }) {
  const chunks = [];
  let tris = 0;
  for (let g = 0; g < groups.length; g++) {
    const byMat = new Map();
    for (let t = 0; t < lab.length; t++) {
      if (lab[t] !== g) continue;
      const m = M[t];
      if (!byMat.has(m)) byMat.set(m, []);
      byMat.get(m).push(t);
    }
    for (const [mat, list] of byMat) {
      const map = new Map(), pos = [], nor = [], uv = [], idx = [];
      for (const t of list) {
        for (let k = 0; k < 3; k++) {
          const v = T[t * 3 + k];
          let w = map.get(v);
          if (w === undefined) {
            w = pos.length / 3; map.set(v, w);
            const [q, n] = place(groups[g], [P[v * 3], P[v * 3 + 1], P[v * 3 + 2]], [NS[v * 3], NS[v * 3 + 1], NS[v * 3 + 2]]);
            pos.push(...q); nor.push(...n); uv.push(UV[v * 2], UV[v * 2 + 1]);
          }
          idx.push(w);
        }
      }
      tris += list.length;
      const nv = pos.length / 3;
      const lo = [Infinity, Infinity, Infinity], hi = [-Infinity, -Infinity, -Infinity], ulo = [Infinity, Infinity], uhi = [-Infinity, -Infinity];
      for (let i = 0; i < pos.length; i++) { lo[i % 3] = Math.min(lo[i % 3], pos[i]); hi[i % 3] = Math.max(hi[i % 3], pos[i]); }
      for (let i = 0; i < uv.length; i++) { ulo[i % 2] = Math.min(ulo[i % 2], uv[i]); uhi[i % 2] = Math.max(uhi[i % 2], uv[i]); }
      const wide = nv > 65535;
      const bytes = nv * 6 + nv * 4 + nv * 4 + idx.length * (wide ? 4 : 2);
      const buf = Buffer.alloc(bytes);
      let o = 0;
      // Positions and texture coordinates over the chunk's own box, sixteen
      // bits a value: a tenth of a millimetre on a mounting, a few on her hull.
      for (let i = 0; i < nv * 3; i++) { const c = i % 3, span = hi[c] - lo[c] || 1; buf.writeUInt16LE(Math.round(((pos[i] - lo[c]) / span) * 65535), o); o += 2; }
      for (let i = 0; i < nv; i++) {
        // A signed byte each, x, y, z, and one spare to keep the rest aligned.
        for (let c = 0; c < 3; c++) { buf.writeInt8(Math.max(-127, Math.min(127, Math.round(nor[i * 3 + c] * 127))), o); o += 1; }
        o += 1;
      }
      for (let i = 0; i < nv * 2; i++) { const c = i % 2, span = uhi[c] - ulo[c] || 1; buf.writeUInt16LE(Math.round(((uv[i] - ulo[c]) / span) * 65535), o); o += 2; }
      for (const w of idx) { if (wide) buf.writeUInt32LE(w, o); else buf.writeUInt16LE(w, o); o += wide ? 4 : 2; }
      chunks.push({
        g, mat, nv, ni: idx.length,
        lo, hi, ulo, uhi,
        b64: buf.toString('base64'),
      });
    }
  }
  let MATS = (j.materials || []).map((m) => {
    const pb = m.pbrMetallicRoughness || {};
    // A model drawn with no picture of its colour at all (only its relief,
    // a normal map) is painted `cfg.paint`, sRGB, as the ship it is on is.
    const bare = !pb.baseColorTexture && !pb.baseColorFactor && cfg.paint;
    return {
      name: m.name || '', tex: pb.baseColorTexture ? j.textures[pb.baseColorTexture.index].source : -1,
      normal: m.normalTexture ? j.textures[m.normalTexture.index].source : -1,
      color: bare ? [...cfg.paint.map((c) => +toLin(c / 255).toFixed(4)), 1] : pb.baseColorFactor || [1, 1, 1, 1],
      alpha: m.alphaMode || 'OPAQUE', cutoff: m.alphaCutoff ?? 0.5,
      double: !!m.doubleSided,
    };
  });
  let IMAGES = (j.images || []).map((im) => {
    const b = views[im.bufferView];
    return `data:${im.mimeType};base64,${Buffer.from(b.buffer, b.byteOffset, b.byteLength).toString('base64')}`;
  });
  // Pictures of its own made for it at build (see gun-finish.mjs).
  if (cfg.dress) ({ MATS, IMAGES } = cfg.dress(MATS, IMAGES));
  writeFileSync(out,
    `// Generated by ${cfg.script} from the owner's model,\n`
    + `// ${cfg.credit}.\n`
    + `// Do not hand-edit -- regenerate from the source assets instead.\n`
    + `// ${cfg.what || 'The model as it came, sorted into her hull, her rigging and her mountings'} (see skin.js).\n`
    + (cfg.more || '')
    + `export const GROUPS = ${JSON.stringify(groups)};\n`
    + `export const MATS = ${JSON.stringify(MATS)};\n`
    + `export const IMAGES = ${JSON.stringify(IMAGES)};\n`
    + `export const CHUNKS = ${JSON.stringify(chunks)};\n`);
  return tris;
}

// ---- which way her faces face (see prepare-brooklyn-hull.mjs) ---------------------
function orient(m, cell = 0.4) {
  const { P, T } = m;
  const lo = [Infinity, Infinity, Infinity], hi = [-Infinity, -Infinity, -Infinity];
  for (let i = 0; i < P.length; i += 3) for (let c = 0; c < 3; c++) { lo[c] = Math.min(lo[c], P[i + c]); hi[c] = Math.max(hi[c], P[i + c]); }
  for (let c = 0; c < 3; c++) { lo[c] -= 1; hi[c] += 1; }
  const n = [0, 1, 2].map((c) => Math.ceil((hi[c] - lo[c]) / cell));
  const nx0 = n[0], nxy = n[0] * n[1];
  const grid = new Uint8Array(n[0] * n[1] * n[2]);
  const nf = T.length / 3;
  for (let t = 0; t < nf; t++) {
    const a = T[t * 3] * 3, b = T[t * 3 + 1] * 3, c = T[t * 3 + 2] * 3;
    const len = Math.max(Math.hypot(P[b] - P[a], P[b + 1] - P[a + 1], P[b + 2] - P[a + 2]),
      Math.hypot(P[c] - P[a], P[c + 1] - P[a + 1], P[c + 2] - P[a + 2]), Math.hypot(P[c] - P[b], P[c + 1] - P[b + 1], P[c + 2] - P[b + 2]));
    const steps = Math.max(1, Math.ceil(len / (cell * 0.5)));
    for (let p = 0; p <= steps; p++) {
      for (let q = 0; q <= steps - p; q++) {
        const u = p / steps, v = q / steps, w = 1 - u - v;
        const i = Math.floor((P[a] * w + P[b] * u + P[c] * v - lo[0]) / cell);
        const jj = Math.floor((P[a + 1] * w + P[b + 1] * u + P[c + 1] * v - lo[1]) / cell);
        const k = Math.floor((P[a + 2] * w + P[b + 2] * u + P[c + 2] * v - lo[2]) / cell);
        grid[k * nxy + jj * nx0 + i] = 1;
      }
    }
  }
  const clear = (x, y, z, dx, dy, dz) => {
    let i = Math.floor((x - lo[0]) / cell), jj = Math.floor((y - lo[1]) / cell), k = Math.floor((z - lo[2]) / cell);
    const si = dx > 0 ? 1 : -1, sj = dy > 0 ? 1 : -1, sk = dz > 0 ? 1 : -1;
    const ti = Math.abs(cell / (dx || 1e-12)), tj = Math.abs(cell / (dy || 1e-12)), tk = Math.abs(cell / (dz || 1e-12));
    let mi = ((dx > 0 ? (i + 1) * cell + lo[0] - x : x - (i * cell + lo[0]))) * ti / cell;
    let mj = ((dy > 0 ? (jj + 1) * cell + lo[1] - y : y - (jj * cell + lo[1]))) * tj / cell;
    let mk = ((dz > 0 ? (k + 1) * cell + lo[2] - z : z - (k * cell + lo[2]))) * tk / cell;
    for (;;) {
      if (i < 0 || jj < 0 || k < 0 || i >= n[0] || jj >= n[1] || k >= n[2]) return true;
      if (grid[k * nxy + jj * nx0 + i]) return false;
      if (mi < mj && mi < mk) { i += si; mi += ti; } else if (mj < mk) { jj += sj; mj += tj; } else { k += sk; mk += tk; }
    }
  };
  const DIRS = [];
  for (let q = 0; q < 26; q++) {
    const yy = 1 - (2 * (q + 0.5)) / 26, r = Math.sqrt(1 - yy * yy), th = q * 2.39996;
    const d = [Math.cos(th) * r, yy, Math.sin(th) * r];
    if (Math.abs(d[2]) < 0.8) DIRS.push(d);
  }
  const S0 = new Uint8Array(nf), turned = new Uint8Array(nf);
  let flipped = 0, sheets = 0;
  const lift = cell * 1.6;
  for (let t = 0; t < nf; t++) {
    const a = T[t * 3], b = T[t * 3 + 1], c = T[t * 3 + 2];
    let [fx, fy, fz] = faceNormal(m, a, b, c);
    const l = Math.hypot(fx, fy, fz);
    if (!(l > 1e-12)) continue;
    fx /= l; fy /= l; fz /= l;
    let front = 0, back = 0;
    for (const [wa, wb, wc] of [[1 / 3, 1 / 3, 1 / 3], [0.7, 0.15, 0.15], [0.15, 0.7, 0.15], [0.15, 0.15, 0.7]]) {
      const x = P[a * 3] * wa + P[b * 3] * wb + P[c * 3] * wc;
      const y = P[a * 3 + 1] * wa + P[b * 3 + 1] * wb + P[c * 3 + 1] * wc;
      const z = P[a * 3 + 2] * wa + P[b * 3 + 2] * wb + P[c * 3 + 2] * wc;
      for (const [dx, dy, dz] of DIRS) {
        const dot = dx * fx + dy * fy + dz * fz;
        if (Math.abs(dot) < 0.25) continue;
        const sgn = dot > 0 ? 1 : -1;
        if (clear(x + sgn * fx * lift + dx * lift, y + sgn * fy * lift + dy * lift, z + sgn * fz * lift + dz * lift, dx, dy, dz)) {
          if (sgn > 0) front++; else back++;
        }
      }
    }
    if (front >= 3 && back >= 3) { S0[t] = 1; sheets++; } else if (back > front) {
      T[t * 3 + 1] = c; T[t * 3 + 2] = b;
      turned[t] = 1;
      flipped++;
    }
  }
  console.log(`faces: ${flipped} turned to face out, ${sheets} seen from both sides`);
  m.turned = turned;
  return S0;
}

// ---- a plan and an elevation of her, with a metre grid -----------------------------
const KIND_COLOURS = [[220, 40, 40], [40, 160, 40], [40, 80, 230], [230, 150, 20], [170, 40, 200], [20, 190, 190], [120, 90, 40], [240, 90, 160]];
async function shoot(prefix, model, kindOf, notHers, LOA) {
  const sharp = require('sharp');
  const kinds = [...new Set(kindOf.values())];
  const Q = model.P;
  const qlo = [Infinity, Infinity, Infinity], qhi = [-Infinity, -Infinity, -Infinity];
  for (const v of model.T) for (let c = 0; c < 3; c++) { qlo[c] = Math.min(qlo[c], Q[v * 3 + c]); qhi[c] = Math.max(qhi[c], Q[v * 3 + c]); }
  const Z0 = +(process.env.SHOT_Z0 ?? qlo[2]), Z1 = +(process.env.SHOT_Z1 ?? qhi[2]);
  const px = +(process.env.SHOT_PX || Math.min(14, 2600 / (Z1 - Z0)));
  const view = async (name, ax, depth, flipY) => {
    const aLo = qlo[ax] - 1, aHi = qhi[ax] + 1;
    const W = Math.ceil((Z1 - Z0) * px) + 80, H = Math.ceil((aHi - aLo) * px) + 60;
    const buf = new Uint8Array(W * H * 3).fill(255), zb = new Float32Array(W * H).fill(-Infinity);
    for (let t = 0; t < model.T.length / 3; t++) {
      const v = [0, 1, 2].map((k) => model.T[t * 3 + k] * 3);
      const pts = v.map((i) => [40 + (Q[i + 2] - Z0) * px, 30 + (flipY ? (aHi - Q[i + ax]) : (Q[i + ax] - aLo)) * px, Q[i + depth] * (depth === 0 ? -1 : 1)]);
      const [a, b, c] = v;
      const ux = Q[b] - Q[a], uy = Q[b + 1] - Q[a + 1], uz = Q[b + 2] - Q[a + 2], vx = Q[c] - Q[a], vy = Q[c + 1] - Q[a + 1], vz = Q[c + 2] - Q[a + 2];
      const n = [uy * vz - uz * vy, uz * vx - ux * vz, ux * vy - uy * vx]; const l = Math.hypot(...n) || 1;
      const shade = 0.4 + 0.6 * Math.abs(n[depth] / l);
      const k = kindOf.get(t);
      let col;
      if (k) col = KIND_COLOURS[kinds.indexOf(k) % KIND_COLOURS.length].map((x) => Math.round(x * shade));
      else if (notHers.has(t)) col = [Math.round(250 * shade), Math.round(230 * shade), 0];
      else { const g = Math.round(200 * shade); col = [g, g, g + 15]; }
      const xs = pts.map((p) => p[0]), ys = pts.map((p) => p[1]);
      const x0 = Math.max(0, Math.floor(Math.min(...xs))), x1 = Math.min(W - 1, Math.ceil(Math.max(...xs)));
      const y0 = Math.max(0, Math.floor(Math.min(...ys))), y1 = Math.min(H - 1, Math.ceil(Math.max(...ys)));
      const [p0, p1, p2] = pts;
      const d = (p1[1] - p2[1]) * (p0[0] - p2[0]) + (p2[0] - p1[0]) * (p0[1] - p2[1]);
      if (Math.abs(d) < 1e-9) continue;
      for (let y = y0; y <= y1; y++) for (let x = x0; x <= x1; x++) {
        const w0 = ((p1[1] - p2[1]) * (x - p2[0]) + (p2[0] - p1[0]) * (y - p2[1])) / d;
        const w1 = ((p2[1] - p0[1]) * (x - p2[0]) + (p0[0] - p2[0]) * (y - p2[1])) / d;
        const w2 = 1 - w0 - w1;
        if (w0 < -0.02 || w1 < -0.02 || w2 < -0.02) continue;
        const zz = w0 * p0[2] + w1 * p1[2] + w2 * p2[2] + (k ? 0.3 : 0);
        const kk = y * W + x;
        if (zz <= zb[kk]) continue;
        zb[kk] = zz; buf.set(col, kk * 3);
      }
    }
    let svg = `<svg width="${W}" height="${H}" xmlns="http://www.w3.org/2000/svg">`;
    const step = (Z1 - Z0) > 120 ? 5 : (Z1 - Z0) > 40 ? 2 : 1;
    for (let z = Math.ceil(Z0 / step) * step; z <= Z1; z += step) {
      const x = 40 + (z - Z0) * px;
      svg += `<line x1="${x}" y1="20" x2="${x}" y2="${H}" stroke="${z % (step * 2) ? '#0002' : '#0006'}" stroke-width="1"/>`;
      if (z % (step * 2) === 0) svg += `<text x="${x + 1}" y="14" font-size="11" font-family="sans-serif">${z}</text>`;
    }
    for (let a = Math.ceil(aLo); a <= aHi; a += 1) {
      const y = 30 + (flipY ? (aHi - a) : (a - aLo)) * px;
      svg += `<line x1="30" y1="${y}" x2="${W}" y2="${y}" stroke="${a ? (a % 2 ? '#0001' : '#0003') : '#f00a'}" stroke-width="1"/>`;
      if (a % 2 === 0) svg += `<text x="2" y="${y + 4}" font-size="10" font-family="sans-serif">${a}</text>`;
    }
    svg += `<text x="${W - 260}" y="${H - 6}" font-size="12" font-family="sans-serif">${kinds.map((k, i) => `${k}=${['red', 'green', 'blue', 'orange', 'purple', 'cyan', 'brown', 'pink'][i % 8]}`).join(' ')}</text></svg>`;
    await sharp(Buffer.from(buf), { raw: { width: W, height: H, channels: 3 } }).composite([{ input: Buffer.from(svg) }]).png().toFile(`${prefix}-${name}.png`);
  };
  await view('top', 0, 1, false);
  await view('side', 1, 0, true);
  console.log('shot', prefix);
  if (!process.env.SHOT_GO) process.exit(0);
}

function dumpGlb(file, hull, MOUNTS, DEBUG, PALETTE) {
  const P = [], N = [], C = [], T = [];
  const add = (m, place) => {
    const base = P.length / 3;
    const byV = new Uint8Array(m.P.length / 3);
    for (let t = 0; t < m.T.length / 3; t++) for (let k = 0; k < 3; k++) byV[m.T[t * 3 + k]] = m.C[t];
    for (let i = 0; i < m.P.length / 3; i++) {
      const [p, n] = place([m.P[i * 3], m.P[i * 3 + 1], m.P[i * 3 + 2]], [m.N[i * 3], m.N[i * 3 + 1], m.N[i * 3 + 2]]);
      P.push(...p); N.push(...n); C.push(...PALETTE[byV[i]].map((v) => v / 255));
    }
    for (const v of m.T) T.push(base + v);
  };
  add(hull, (p, n) => [p, n]);
  const rotY = (v, a) => [v[0] * Math.cos(a) + v[2] * Math.sin(a), v[1], -v[0] * Math.sin(a) + v[2] * Math.cos(a)];
  const rotX = (v, a) => [v[0], v[1] * Math.cos(a) - v[2] * Math.sin(a), v[1] * Math.sin(a) + v[2] * Math.cos(a)];
  for (const [kind, list] of Object.entries(MOUNTS)) {
    const d = DEBUG[kind];
    for (const s of list) {
      const at = (v) => { const r = rotY(v, s.rest); return [r[0] + s.x, r[1] + s.y, r[2] + s.z]; };
      add(d.hd, (p, n) => [at(p), rotY(n, s.rest)]);
      add(d.bd, (p, n) => {
        const q = rotX(p, -d.pitch);
        return [at([q[0] + d.trunnion[0], q[1] + d.trunnion[1], q[2] + d.trunnion[2]]), rotY(rotX(n, -d.pitch), s.rest)];
      });
    }
  }
  const f32 = (a) => Buffer.from(Float32Array.from(a).buffer);
  const bufs = [f32(P), f32(N), f32(C), Buffer.from(Uint32Array.from(T).buffer)];
  let off = 0;
  const views = bufs.map((b, i) => { const v = { buffer: 0, byteOffset: off, byteLength: b.length, target: i < 3 ? 34962 : 34963 }; off += b.length; return v; });
  const mn = [Infinity, Infinity, Infinity], mx = [-Infinity, -Infinity, -Infinity];
  for (let i = 0; i < P.length; i++) { mn[i % 3] = Math.min(mn[i % 3], P[i]); mx[i % 3] = Math.max(mx[i % 3], P[i]); }
  const js = Buffer.from(JSON.stringify({
    asset: { version: '2.0' }, scene: 0, scenes: [{ nodes: [0] }], nodes: [{ mesh: 0 }],
    meshes: [{ primitives: [{ attributes: { POSITION: 0, NORMAL: 1, COLOR_0: 2 }, indices: 3, material: 0 }] }],
    materials: [{ pbrMetallicRoughness: { metallicFactor: 0, roughnessFactor: 0.8 }, doubleSided: true }],
    buffers: [{ byteLength: off }], bufferViews: views,
    accessors: [
      { bufferView: 0, componentType: 5126, count: P.length / 3, type: 'VEC3', min: mn, max: mx },
      { bufferView: 1, componentType: 5126, count: P.length / 3, type: 'VEC3' },
      { bufferView: 2, componentType: 5126, count: P.length / 3, type: 'VEC3' },
      { bufferView: 3, componentType: 5125, count: T.length, type: 'SCALAR' },
    ],
  }));
  const jsPad = Buffer.concat([js, Buffer.alloc((4 - (js.length % 4)) % 4, 0x20)]);
  const body = Buffer.concat(bufs);
  const head = Buffer.alloc(12); head.write('glTF', 0); head.writeUInt32LE(2, 4); head.writeUInt32LE(12 + 8 + jsPad.length + 8 + body.length, 8);
  const c1 = Buffer.alloc(8); c1.writeUInt32LE(jsPad.length, 0); c1.writeUInt32LE(0x4e4f534a, 4);
  const c2 = Buffer.alloc(8); c2.writeUInt32LE(body.length, 0); c2.writeUInt32LE(0x004e4942, 4);
  writeFileSync(file, Buffer.concat([head, c1, jsPad, c2, body]));
  console.log('dumped', file);
}
