// DONOTREDO: the Nagato is remade (Dec 2026 remake pass): her own model in the
// Satsuma's colours and look, the model's game traces and strays taken off,
// and checked (no holes, no misshapes, nothing extra; every mounting trains
// about its own seat). Leave her model and this file as they are.
// (Polished 21 Dec 2026 at the owner's asking: built unthinned, her boot
// topping cut clean, the undercut under her upper casemates skirted, the
// slot under her waterline strip aft plated and her small open loops closed.)
//
// IJN Nagato off the owner's model of her -- "IJN Nagato (War Thunder)
// Spearhead" by KojfDiscord (https://sketchfab.com/3d-models/ijn-nagato-war-thunder-spearhead-72d62280a7da4e8c88f1d34431eb379e), under Creative Commons
// Attribution 4.0, credited on the game's Credits screen -- through
// build/kriss-hull.mjs: her hull, her pagoda, her single trunked funnel, her
// mainmast, her catapult and her boats as one painted mesh, and every gun of
// hers the model draws cut free of her, as she was armed in 1944 after her
// rebuilding: her four twin 41 cm, her eighteen 14 cm in their casemates --
// fourteen on her main deck, two pairs of them abaft her funnel, and three a
// side a deck higher under her pagoda -- her four twin 12.7 cm in their
// shields and her twenty-six 25 mm mountings.
//
//   npm i --no-save meshoptimizer@0.22 sharp     (see build/sculpt-source.mjs)
//   node build/prepare-nagato-hull.mjs
import { prepare } from './kriss-hull.mjs';
import { SATSUMA_PAINTS, inSatsuma, ijnBBPaint, BOOT } from './kriss-paints.mjs';

// (Round, half a metre through at least: the strips laid along them are no
// barrels, and read as barrels they lifted the bores' line off the barrels.)
const BARREL = (p) => p.pz1 - p.pz0 > 4 && p.px1 - p.px0 < 1.6 && p.py1 - p.py0 < 1.6 && p.px1 - p.px0 > 0.5 && p.py1 - p.py0 > 0.5;
const H = Math.PI / 2;

// Under her upper casemates (the three 14 cm a side under her pagoda, z 8-31)
// the model's wall stops at a ledge and runs back down to the deck in a slope
// under it, facing down and out: from outside, a dark slot along her side
// (the owner's shot). Every such face (leaning out as it rises, 20 cm tall or
// more) hangs a plate straight down from each of its edges to under her deck,
// in its own paint: together they stand under the slope's outline, so the
// ledge reads as a plinth, its ends closed too.
// Her railings, nets and grilles, drawn as see-through cards.
const CARD_NODES = [11, 25, 31, 93, 97, 107, 108, 109];

function skirtUndercut(model, { z: [z0, z1], x: [x0, x1], y: [y0, y1], foot, avoid }) {
  const { P, T } = model;
  const add = new Map();
  const mid = (t) => [0, 1, 2].map((k) => (P[T[t * 3] * 3 + k] + P[T[t * 3 + 1] * 3 + k] + P[T[t * 3 + 2] * 3 + k]) / 3);
  // The slopes are the casemates' own pieces: a plate taking their node would
  // be cut away with the gun (and set its seat on the deck). Each takes the
  // node, group and paint of the nearest face of her that is no gun's and not
  // her shell's skeleton node.
  const near = [];
  for (let t = 0; t < T.length / 3; t++) {
    if (avoid.has(model.L[t])) continue;
    const c = mid(t);
    if (c[2] > z0 - 2 && c[2] < z1 + 2 && Math.abs(c[0]) > x0 - 1 && Math.abs(c[0]) < x1 + 1 && c[1] > y0 - 0.5 && c[1] < y1 + 0.5) near.push([t, c]);
  }
  const like = (p) => {
    let best = -1, bd = Infinity;
    for (const [t, c] of near) { const d = (c[0] - p[0]) ** 2 + (c[1] - p[1]) ** 2 + (c[2] - p[2]) ** 2; if (d < bd) { bd = d; best = t; } }
    return best;
  };
  for (let t = 0; t < T.length / 3; t++) {
    const v = [0, 1, 2].map((k) => T[t * 3 + k] * 3);
    const q = v.map((i) => [P[i], P[i + 1], P[i + 2]]);
    const cx = (q[0][0] + q[1][0] + q[2][0]) / 3, cy = (q[0][1] + q[1][1] + q[2][1]) / 3, cz = (q[0][2] + q[1][2] + q[2][2]) / 3;
    if (cz < z0 || cz > z1 || Math.abs(cx) < x0 || Math.abs(cx) > x1 || cy < y0 || cy > y1) continue;
    const ys = q.map((p) => p[1]);
    if (Math.max(...ys) - Math.min(...ys) < 0.2) continue;
    // Leaning out as it rises: its slope across her and its slope up have
    // opposite signs, whichever way the face is wound.
    const u = [0, 1, 2].map((k) => q[1][k] - q[0][k]), w = [0, 1, 2].map((k) => q[2][k] - q[0][k]);
    const n = [u[1] * w[2] - u[2] * w[1], u[2] * w[0] - u[0] * w[2], u[0] * w[1] - u[1] * w[0]];
    const l = Math.hypot(...n) || 1, nx = (n[0] / l) * Math.sign(cx), ny = n[1] / l;
    if (Math.abs(ny) < 0.15 || Math.abs(ny) > 0.97 || Math.abs(nx) < 0.2 || nx * ny > 0) continue;
    for (const [i, j] of [[0, 1], [1, 2], [2, 0]]) {
      const [a, b] = [q[i], q[j]];
      if (a[1] < foot + 0.05 && b[1] < foot + 0.05) continue;
      if (Math.hypot(a[0] - b[0], a[2] - b[2]) < 0.01) continue;
      const key = [a, b].map((p) => p.map((c) => c.toFixed(3)).join()).sort().join('|');
      if (!add.has(key)) add.set(key, { t, a, b });
    }
  }
  for (const { a, b } of add.values()) {
    const t = like([(a[0] + b[0]) / 2, (a[1] + b[1]) / 2 - 0.3, (a[2] + b[2]) / 2]);
    const Q = [a, b, [b[0], foot, b[2]], [a[0], foot, a[2]]];
    const ex = b[0] - a[0], ez = b[2] - a[2], l = Math.hypot(ex, ez) || 1;
    let n = [ez / l, 0, -ex / l];
    if (n[0] * Math.sign(a[0]) < 0) n = n.map((c) => -c);
    const w = P.length / 3;
    for (const p of Q) { P.push(...p); model.N.push(...n); if (model.NS) model.NS.push(...n); model.UV.push(0, 0); }
    for (const tri of [[0, 1, 2], [0, 2, 3], [0, 2, 1], [0, 3, 2]]) {
      T.push(...tri.map((k) => w + k));
      model.G.push(model.G[t]); model.L.push(model.L[t]); model.M.push(model.M[t]);
    }
  }
  console.log(`skirt: ${add.size} plates under the undercut of her upper casemates`);
}
// Small openings right through her plating that the model leaves open (her
// scuttles aft, whose glass it doesn't draw: a dark square slit with a lid
// swung off it, and a way in for the light): every loop of open edges on
// her hull pieces no more than `span` across, near enough flat, is closed
// with a face, both sides, painted as the plate round it.
function closeOpenings(model, { nodes, span = 0.6, flat = 0.03 }) {
  const { P, T } = model;
  const nf = T.length / 3;
  const key = (v) => `${Math.round(P[v * 3] * 1000)},${Math.round(P[v * 3 + 1] * 1000)},${Math.round(P[v * 3 + 2] * 1000)}`;
  const pos = new Map();
  const count = new Map();
  for (let t = 0; t < nf; t++) {
    for (let k = 0; k < 3; k++) {
      const a = T[t * 3 + k], b = T[t * 3 + (k + 1) % 3];
      const A = key(a), B = key(b);
      if (A === B) continue;
      pos.set(A, a); pos.set(B, b);
      const e = A < B ? `${A}|${B}` : `${B}|${A}`;
      const q = count.get(e);
      if (q) q.n++; else count.set(e, { n: 1, A, B, t });
    }
  }
  const adj = new Map();
  for (const q of count.values()) {
    if (q.n !== 1 || !nodes.has(model.L[q.t])) continue;
    (adj.get(q.A) || adj.set(q.A, []).get(q.A)).push(q);
    (adj.get(q.B) || adj.set(q.B, []).get(q.B)).push(q);
  }
  const used = new Set();
  const at = (K) => { const v = pos.get(K); return [P[v * 3], P[v * 3 + 1], P[v * 3 + 2]]; };
  let closed = 0;
  for (const start of count.values()) {
    if (start.n !== 1 || used.has(start) || !nodes.has(model.L[start.t])) continue;
    // Walk the open edges round from this one, never more than 16 of them.
    const loop = [start.A];
    const path = [start];
    let cur = start.B, ok = false;
    for (let s = 0; s < 16; s++) {
      if (cur === start.A) { ok = true; break; }
      loop.push(cur);
      const next = (adj.get(cur) || []).filter((q) => !path.includes(q) && !used.has(q));
      if (next.length !== 1) break;
      path.push(next[0]);
      cur = next[0].A === cur ? next[0].B : next[0].A;
    }
    if (!ok || loop.length < 3) continue;
    const Q = loop.map(at);
    const c = [0, 1, 2].map((k) => Q.reduce((s, p) => s + p[k], 0) / Q.length);
    if (Q.some((p) => Math.hypot(p[0] - c[0], p[1] - c[1], p[2] - c[2]) > span / 2)) continue;
    // Newell's normal: the loop's plane, and its area.
    const n = [0, 0, 0];
    for (let i = 0; i < Q.length; i++) {
      const p = Q[i], q = Q[(i + 1) % Q.length];
      n[0] += (p[1] - q[1]) * (p[2] + q[2]); n[1] += (p[2] - q[2]) * (p[0] + q[0]); n[2] += (p[0] - q[0]) * (p[1] + q[1]);
    }
    const area = Math.hypot(...n) / 2;
    if (area < 0.002) continue;
    const u = n.map((a) => a / (2 * area));
    if (Q.some((p) => Math.abs((p[0] - c[0]) * u[0] + (p[1] - c[1]) * u[1] + (p[2] - c[2]) * u[2]) > flat)) continue;
    for (const q of path) used.add(q);
    const t = start.t;
    const w = P.length / 3;
    P.push(...c); model.N.push(...u); if (model.NS) model.NS.push(...u); model.UV.push(0, 0);
    for (const p of Q) { P.push(...p); model.N.push(...u); if (model.NS) model.NS.push(...u); model.UV.push(0, 0); }
    for (let i = 0; i < Q.length; i++) {
      const a = w + 1 + i, b = w + 1 + (i + 1) % Q.length;
      for (const tri of [[w, a, b], [w, b, a]]) {
        T.push(...tri);
        model.G.push(model.G[t]); model.L.push(model.L[t]); model.M.push(model.M[t]);
      }
    }
    closed++;
    if (process.env.OPENINGS) console.log(`  opening ${Q.length} edges ${(area * 1e4).toFixed(0)} cm2 at ${c.map((v) => v.toFixed(2)).join(', ')} node ${model.L[t]}`);
  }
  console.log(`openings: ${closed} small openings through her plating closed`);
}
// The model's pieces that draw each kind of gun: a box takes only these.
// (101: the strips along the tops of the after turrets' barrels, left in
// her hull, level, as the barrels rose.)
const MAIN = [16, 17, 18, 101, 106];
const SEC = [15, 28, 80, 87, 88, 89];
const HA = [90, 91, 92];
const AA = [33, 34, 35, 36, 37, 38, 39, 40, 41, 99, 104];
/** A box round a mounting standing at (x, z), `r` metres each way, from y0 to y1. */
const at = (x, z, y0, y1, r = 1.3) => ({ x: [x - r, x + r], y: [y0, y1], z: [z - r, z + r] });
/** A casemate: its shield and its gun, run fore and aft over z0..z1 in her side at x. */
const cas = (x, z0, z1, y0, y1) => ({ x: [x - 1.4, x + 1.4], y: [y0 - 0.4, y1 + 0.4], z: [z0 - 0.3, z1 + 0.3] });
const side = (x) => Math.sign(x);

// Her 14 cm, port and starboard: the main-deck casemates, the two pairs abaft
// her funnel, and the three a side a deck higher under her pagoda.
const CASEMATES = [];
for (const s of [1, -1]) {
  for (const [x, z0, z1] of [[11.7, 30.84, 37.69], [12.1, 22.71, 29.53], [12.38, 14.67, 21.52], [12.6, 6.56, 13.41]]) CASEMATES.push(cas(s * x, z0, z1, 3.2, 5.84));
  CASEMATES.push(cas(s * 11.97, -19.9, -12.83, 3.2, 5.84), cas(s * 11.97, -26.84, -19.95, 3.2, 5.84));
  for (const [x, z0, z1] of [[8.58, 27.29, 34.19], [9.16, 18.53, 25.38], [9.7, 10.33, 17.18]]) CASEMATES.push(cas(s * x, z0, z1, 6.22, 8.87));
}
const CAS_RESTS = CASEMATES.map((b) => {
  const x = (b.x[0] + b.x[1]) / 2, z = (b.z[0] + b.z[1]) / 2;
  return side(x) * (z < 0 ? 2.68 : 0.52);
});

// Her 25 mm: where the model stands each mounting, [x, z, y0, y1].
const LIGHT = [
  [1.5, 46.57, 13.6, 15.1], [-1.5, 46.57, 13.6, 15.1],
  [6.58, 38.11, 9.1, 10.6], [-6.58, 36.91, 9.1, 10.6],
  [3.81, 35.91, 20.8, 22.3], [-3.78, 35.91, 20.8, 22.3],
  [4.94, 33.36, 13.6, 15.1], [-4.91, 33.36, 13.6, 15.1],
  [4.59, 31.11, 27.4, 28.9], [-4.6, 31.11, 27.4, 28.9],
  [4.94, 27.71, 21.3, 22.8], [-4.94, 27.75, 21.3, 22.8],
  [0, 22.46, 15.0, 16.5],
  [12.35, -0.25, 6.2, 7.7], [-12.35, -0.21, 6.2, 7.7],
  [5.06, -0.71, 14.9, 16.4], [-5.01, -0.69, 14.9, 16.4],
  [3.2, -3.06, 17.4, 18.9], [-3.2, -3.04, 17.4, 18.9],
  [12.14, -11.61, 6.1, 7.6], [-12.14, -11.57, 6.1, 7.6],
  [1.5, -46.76, 11.3, 12.8], [-1.5, -46.76, 11.3, 12.8],
  [2.25, -94.0, 4.5, 6.0], [-2.29, -94.0, 4.5, 6.0],
  [0, -101.11, 4.7, 6.2],
];

await prepare({
  name: 'Nagato', script: 'build/prepare-nagato-hull.mjs',
  src: 'assets/models/ijn_nagato_war_thunder_spearhead-maximum-compressed.glb',
  out: process.env.OUT || 'client/js/render/nagatoHull.data.js',
  credit: '"IJN Nagato" by KojfDiscord (https://sketchfab.com/3d-models/ijn-nagato-war-thunder-spearhead-72d62280a7da4e8c88f1d34431eb379e), CC BY 4.0',
  // The blast bags and the sleeves round the bores go up with the barrels
  // (kriss-hull `bagsUp`).
  bagsUp: true, // every gun kind
  // 224.94 m over all after her rebuilding of 1934-36, 9.49 m deep.
  loa: 224.94, draught: 9.49, bow: '+z',
  hull: [4, 47, 60, 85],
  paints: SATSUMA_PAINTS, deckPaints: ['wood'], paint: inSatsuma((f) => (f.up && f.cy > 2 && !f.kind ? 'wood' : ijnBBPaint(f))), paintLines: [0, BOOT],
  // Thinned no further than a hundred and fifty thousand faces (fewer, and
  // her small fittings came out crumpled), her mountings no further than 8000.
  // Unthinned (247k faces): thinned to 150k her casemates' walls and her
  // boot topping came out folded and torn.
  deckFallback: 8.0, decimate: false, mountTris: 8000, amax: 2.0,
  // Every face of her cut along her paint lines (her bulge's plating ran
  // through her boot topping in grey wedges and slits), and big faces cut by
  // where their edges lie.
  cutAll: true, weldHalves: true,
  // Her waterline strip aft stands a few centimetres inside her plating
  // under it, and the flat slot between them along y 0.33 was open into her
  // (light got in under her quarters): plated across.
  slots: [{ y: 0.33, gap: 0.3 }],
  reshape: (model) => {
    closeOpenings(model, { nodes: new Set([4, 47, 60, 85]) });
    if (process.env.OPENINGS) process.exit(0);
    skirtUndercut(model, { z: [6, 32], x: [8.6, 10.9], y: [6.25, 9.2], foot: 6.02, avoid: new Set([...MAIN, ...SEC, ...HA, ...AA, ...CARD_NODES, 47]) });
  },
  // The flag the model flies goes (a flat sheet of 388 faces).
  removeFaces: [{ node: 11, x: [-0.2, 0.2], y: [12.8, 15.4], z: [-112.7, -108.9] }],
  floaters: {},
  wireTubes: {},
  // Her shell's node (47) carries her compartments' walls too, plates of a
  // few faces between her decks that slant out through her bow: they go.
  innards: { runs: [47], small: 8, below: 7 },
  rigging: { faces: 400 },
  wireCards: true,
  // Her railings, nets, aerials and ensign, which the model draws as cut-out
  // cards: kept with their pictures.
  cards: { nodes: CARD_NODES },
  kinds: {
    // Her four twin 12.7 cm/40 Type 89, two a side: abreast her pagoda, and
    // abreast her mainmast a deck lower.
    ha: { nodes: HA, boxes: [
      { x: [5.8, 10.7], y: [11.0, 14.7], z: [21.1, 27.7] },
      { x: [-10.6, -5.8], y: [11.0, 14.7], z: [21.1, 27.7] },
      { x: [3.3, 9.8], y: [8.2, 11.9], z: [-18.9, -14.1] },
      { x: [-9.8, -3.3], y: [8.2, 11.9], z: [-18.9, -14.1] },
    ], gun: { whole: true, tris: 1600, error: 0.02, rests: [H, -H, H, -H] } },
    // Her twenty-six 25 mm Type 96: a pair on the roof of No.2 and of No.3,
    // the rest about her pagoda, her funnel, her mainmast and her quarterdeck.
    aa: { nodes: AA, boxes: LIGHT.map(([x, z, y0, y1]) => at(x, z, y0, y1)),
      gun: { whole: true, tris: 700, error: 0.03, rests: LIGHT.map(([x]) => (Math.abs(x) < 0.5 ? 0 : side(x) * H)) } },
    // Her eighteen 14 cm/50 3rd Year Type in their casemates, nine a side.
    sec: { nodes: SEC, boxes: CASEMATES, gun: { whole: true, tris: 900, error: 0.01, rests: CAS_RESTS } },
    // Her four twin 41 cm/45 3rd Year Type: No.1 on her forecastle and No.2
    // superfiring over it, and No.3 superfiring over No.4 aft. The lower of
    // each pair is taken first, so the upper keeps only what stands over it.
    main: { nodes: MAIN, boxes: [
      { x: [-7, 7], y: [6.8, 10.9], z: [54.0, 80.0] },
      { x: [-7, 7], y: [9.6, 16.0], z: [40.0, 66.0] },
      { x: [-7, 7], y: [4.8, 8.8], z: [-81.0, -55.0] },
      { x: [-7, 7], y: [8.0, 12.5], z: [-70.0, -40.0] },
    // Each trains about the middle of its barbette, measured off the model:
    // the foot of the gunhouse the model draws is up at its face, and a turret
    // turned about that swung its back across her deck.
    ], gun: { guns: 2, minLen: 5, tris: 5000, barrelTris: 1200, rests: [0, 0, Math.PI, Math.PI], test: BARREL,
      pivots: [[0, 62.7], [0, 48.3], [0, -62.9], [0, -50.3]],
      // Her four gunhouses are one drawing: each's face is No.1's. Read for
      // themselves, the superfiring pair's came out 1.5 and 3.3 m back, and
      // the sloped plates of their fronts went up with the guns as bags.
      faces: [4.79, 4.79, 4.78, 4.78] } },
  },
});
