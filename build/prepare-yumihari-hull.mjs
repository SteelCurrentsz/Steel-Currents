// IJN Yumihari off the Kongo's model -- "IJN Kongo" by oiopu
// (https://skfb.ly/o88Sz), under Creative Commons Attribution 4.0 -- through
// build/kriss-hull.mjs, as build/prepare-kongo-hull.mjs cuts the Kongo, but
// with the model made over first (kriss-hull.mjs `reshape`):
//
//   1. Her superstructure comes off: her pagoda, her funnels, her mainmast and
//      its crane, her deckhouses, her boats and their stowage, her
//      searchlights and directors, and every gun of hers but her main
//      battery and her casemate guns (her 14 cm now) -- her 12.7 cm, her 25 mm
//      and her 13.2 mm. Over her forecastle deck between No.1 and the break of
//      her quarterdeck (ZONE) everything standing more than a hand over the
//      deck goes, but for the barbettes of No.2 and No.3; the deck is the model's own, unbroken
//      under all of it. Her rigging, which hung from her masts, goes with them.
//   2. Her four turrets are drawn larger, for 41 cm twins in place of the
//      Kongo's 35.6 cm: each gunhouse and its barrels grown by GUN about its
//      own pivot, standing on its barbette as before.
//   3. She is made longer and wider: every point of her out from her
//      centreline by WIDEN, and plugs let into her where nothing stands
//      (PLUGS, as yumihariHull.js once did it as she loaded): her run abaft
//      No.4, her quarterdeck between her catapult's place and the break, and
//      her forecastle forward of No.1. Within a plug she is stretched smoothly,
//      most in its middle, so her waterline and sheer carry through; her
//      turrets and her screws are only moved, not stretched.
//   4. No.3 goes aft, gunhouse and barbette, from amidships to just forward of
//      No.4, superfiring over her as No.2 over No.1 (TURRETS `to`), and what
//      stood on her deck there comes off.
//   5. The Amagi's bridge stands on her forecastle deck aft of No.2, cut out
//      of the owner's Amagi model by build/amagi-bridge.mjs (BRIDGE), and
//      abaft it the Owari's trunked funnel, cut out of the owner's Kii-class
//      Owari model by build/owari-funnel.mjs, standing on her deck (FUNNEL),
//      its after leg sloped straight down to her deck (SLANT) and its front
//      drawn forward into her bridge (FRONT).
//
//   npm i --no-save meshoptimizer@0.22 sharp     (see build/sculpt-source.mjs)
//   node build/prepare-yumihari-hull.mjs
import { readFileSync, writeFileSync } from 'node:fs';
import path from 'node:path';
import { prepare, ROOT } from './kriss-hull.mjs';
import { plantGuns, trimPiece } from './borrow-guns.mjs';
import { SATSUMA_PAINTS, satsumaPaint, BOOT } from './kriss-paints.mjs';
import { amagiBridge, amagiAft, AMAGI_DECK, AMAGI_AFT_DECK, AMAGI_LIGHT_AA } from './amagi-bridge.mjs';
import { owariFunnel } from './owari-funnel.mjs';

const SRC = 'assets/models/ijn_kongo-balanced-compressed.glb';
const PI = Math.PI;

const NAMES = (() => {
  const b = readFileSync(path.join(ROOT, SRC));
  const j = JSON.parse(b.subarray(20, 20 + b.readUInt32LE(12)).toString('utf8'));
  return j.nodes.map((n) => n.name || '');
})();
// What the Kongo is cut without (see prepare-kongo-hull.mjs): her broken
// ends and her flags, and her catapult's girder and cradles; and, for her,
// every gun but her main battery and her casemate battery, her boats and
// their crane, and her deckhouses.
const DROP = NAMES.filter((n) => /_0$/.test(n) && (
  /_crack_|Razlom|^flag_mesh|^CatapultShape_|^Cradle[12]Shape_/.test(n)
  || /127mm40|Type96|Type93|_Boats_|Cutter|Motor_Launch|Boat_Stowage|^CraneShape|DeckHouse|AircraftDeckRails/.test(n)));

// Her hull plating and deck, the model's four sections and the strips that
// join them; and her turrets, No.1 to No.4, with where each trains about
// (the Kongo's seats, in the model's frame as it is reshaped here).
const HULL = new Set([6, 10, 147, 155, 442, 446, 661]);
// No.3 does not stay where the Kongo had her, amidships: she is moved aft
// with her barbette to just forward of No.4 and superfiring over her, as
// No.2 over No.1 (`to`: where she trains about, in her cut frame).
const TURRETS = [
  { node: 242, x: 0, z: 61.339 },
  { node: 246, x: 0, z: 48.562 },
  { node: 481, x: 0, z: -24.168, to: -55.4 },
  { node: 678, x: 0, z: -65.932 },
];
/** No.3's barbette, the piece of the Kongo's after hull (node 442) round her old seat, which goes aft with her. */
const BARBETTE3 = { node: 442, z: -24.168, r: 5.6 };
const SCREWS = [756, 728, 708, 724];
// The Kongo's fourteen casemate guns, seven a side in her side under her
// forecastle deck: kept for her 14 cm, and widened with her side as it is
// (they stand where she is not lengthened), so each sits in its port as the
// Kongo's does.
const CASEMATES = [250, 254, 258, 262, 274, 278, 485, 489, 501, 505, 509, 513, 517, 521];
// Her forecastle deck, 6.2 m over her waterline, from the break of her
// quarterdeck to No.1; and No.2's barbette that stands on it (No.3's goes
// aft with her).
// Her rail along its edges stays (`rail`: within that of her side, no
// higher than that over her deck).
const ZONE = { z: [-46, 56], deck: 6.2, over: 0.3, rail: [0.7, 1.3] };
const BARBETTES = [{ z: 48.562, r: 6.2 }];

// The Amagi's bridge (build/amagi-bridge.mjs), stood on her forecastle deck
// aft of No.2, its foot on her deck: three metres further aft of her than it
// stands of the Amagi's (No.2 at 50.57 there, 48.56 here), since her No.2's
// gunhouse is the bigger -- 7.6 m from her pivot to her furthest corner, so
// the bridge's forward overhang stands clear of it however she is trained.
// Its faces drawn as one piece of her, the Kongo's deckhouse's (which is
// dropped, so it is the bridge's and her funnel's alone).
const BRIDGE = { dz: 48.562 - 50.57 - 3.0, dy: ZONE.deck - AMAGI_DECK, node: NAMES.findIndex((n) => /DeckHouse/.test(n) && /_0$/.test(n)) };
const bridge = await amagiBridge({ dz: BRIDGE.dz, dy: BRIDGE.dy });
// The Amagi's after superstructure -- the house round her mainmast, its
// platforms, its tripod and its top (build/amagi-bridge.mjs amagiAft) --
// stood on her upper deck abaft her catapult (seaplaneFits.js), clear of the
// Jake's tail on it, 15 m short of No.3's pivot. The Amagi's twin 100 mm on
// its platforms stay with her; the Owari's twin 12.7 cm stand where they
// stood (HA_AFT).
const AFT_HOUSE = { dz: -20.3, dy: ZONE.deck - AMAGI_AFT_DECK };
const aftHouse = await amagiAft({ dz: AFT_HOUSE.dz, dy: AFT_HOUSE.dy });
/** Where the Amagi's twin 100 mm stand on its platforms, in her frame. */
const HA_AFT = { x: 5.465, z: +(-10.967 + AFT_HOUSE.dz).toFixed(3) };
// The Owari's funnel and only it -- not the deckhouse it stands on in the
// Owari, nor the one forward of it -- abaft her bridge, its forward leg a
// little abaft the bridge's deckhouse (which ends 27.2 m forward of the
// Amagi's middle), the foot of its legs on her forecastle deck; the boat
// crane heel on its back cut off clear of its plating (`heel`, see PATCH).
const FUNNEL = { z: 27.2 + BRIDGE.dz - 10.3, y: ZONE.deck };
const funnel = await owariFunnel({ z: FUNNEL.z, y: FUNNEL.y, heel: -0.1145 });
for (let i = 0; i < funnel.P.length; i += 3) if (funnel.P[i + 1] < FUNNEL.y + 0.2) funnel.P[i + 1] = FUNNEL.y - 0.05;
/**
 * A ray forward along her: where, at (x, y), the first of the faces `T` of
 * the points `P` that `keep([a, b, c])` (their corners) picks is met
 * (its least z), or Infinity.
 */
function backRay(P, T, keep) {
  const near = [];
  for (let t = 0; t < T.length; t += 3) {
    const v = [T[t], T[t + 1], T[t + 2]].map((i) => [P[i * 3], P[i * 3 + 1], P[i * 3 + 2]]);
    if (keep(v)) near.push(v);
  }
  return (x, y) => {
    let best = Infinity;
    for (const [a, b, c] of near) {
      if (x < Math.min(a[0], b[0], c[0]) || x > Math.max(a[0], b[0], c[0]) || y < Math.min(a[1], b[1], c[1]) || y > Math.max(a[1], b[1], c[1])) continue;
      const d = (b[1] - c[1]) * (a[0] - c[0]) + (c[0] - b[0]) * (a[1] - c[1]);
      if (Math.abs(d) < 1e-12) continue;
      const l1 = ((b[1] - c[1]) * (x - c[0]) + (c[0] - b[0]) * (y - c[1])) / d;
      const l2 = ((c[1] - a[1]) * (x - c[0]) + (a[0] - c[0]) * (y - c[1])) / d;
      const l3 = 1 - l1 - l2;
      if (l1 < -1e-9 || l2 < -1e-9 || l3 < -1e-9) continue;
      best = Math.min(best, l1 * a[2] + l2 * b[2] + l3 * c[2]);
    }
    return best;
  };
}
/**
 * Lays a new skin over part of the funnel's back, in place of the faces
 * there: over heights `ya` to `yb`, from `xl(y)` to `xr(y)` across her, a
 * surface run in from the funnel all round it (a Coons patch on its four
 * edges, as `ray` finds them; its foot `foot(u)` instead where given, u from
 * 0 at `xl` to 1 at `xr`), in a fine mesh, and a `margin` past its sides and
 * head where it lies on the funnel as it is, so it meets the funnel without
 * a step. The faces whose middles lie inside it and are behind it by less
 * than `depth` are taken off. Its z at (x, y) is returned.
 */
function skin(P, T, ray, { ya, yb, xl, xr, foot, step = 0.05, margin = 0.12, depth = Infinity }) {
  const L = (y) => ray(xl(y), y), R = (y) => ray(xr(y), y);
  const U = (u) => ray(xl(yb) + (xr(yb) - xl(yb)) * u, yb);
  const Bt = foot || ((u) => ray(xl(ya) + (xr(ya) - xl(ya)) * u, ya));
  const [c00, c10, c01, c11] = [Bt(0), Bt(1), U(0), U(1)];
  const surf = (u, y) => {
    const v = (y - ya) / (yb - ya);
    return (1 - u) * L(y) + u * R(y) + (1 - v) * Bt(u) + v * U(u)
      - ((1 - u) * (1 - v) * c00 + u * (1 - v) * c10 + (1 - u) * v * c01 + u * v * c11);
  };
  const inside = (x, y) => y >= ya && y <= yb && x >= xl(y) && x <= xr(y);
  const S = (x, y) => surf((x - xl(y)) / (xr(y) - xl(y)), y);
  // The mesh: rows up it, each from a margin past `xl` to a margin past `xr`.
  const nu = Math.max(4, Math.ceil((xr(ya) - xl(ya)) / step)), nm = Math.max(1, Math.round(margin / step));
  const ys = [];
  for (let y = ya; y <= yb + margin + 1e-9; y += step) ys.push(y);
  const grid = ys.map((y) => {
    const row = [];
    const [a, b] = [xl(Math.min(y, yb)), xr(Math.min(y, yb))];
    for (let i = -nm; i <= nu + nm; i++) {
      const x = i < 0 ? a + (i * margin) / nm : i > nu ? b + ((i - nu) * margin) / nm : a + ((b - a) * i) / nu;
      row.push([x, y, y <= yb && i >= 0 && i <= nu ? surf(i / nu, y) : ray(x, y)]);
    }
    return row;
  });
  const keep = [];
  for (let t = 0; t < T.length; t += 3) {
    const v = [T[t], T[t + 1], T[t + 2]];
    const cx = (P[v[0] * 3] + P[v[1] * 3] + P[v[2] * 3]) / 3, cy = (P[v[0] * 3 + 1] + P[v[1] * 3 + 1] + P[v[2] * 3 + 1]) / 3, cz = (P[v[0] * 3 + 2] + P[v[1] * 3 + 2] + P[v[2] * 3 + 2]) / 3;
    if (inside(cx, cy) && cz < S(cx, cy) + depth) continue;
    keep.push(v[0], v[1], v[2]);
  }
  T.length = 0; for (const i of keep) T.push(i);
  const o = P.length / 3, w = grid[0].length;
  for (const row of grid) for (const q of row) P.push(q[0], q[1], q[2]);
  const at = (j, i) => o + j * w + i;
  for (let j = 0; j + 1 < ys.length; j++) for (let i = 0; i + 1 < w; i++) {
    if (![grid[j][i], grid[j][i + 1], grid[j + 1][i], grid[j + 1][i + 1]].every((q) => Number.isFinite(q[2]))) continue;
    // Wound to face aft (-z): (x right, y up) seen from abaft.
    T.push(at(j, i), at(j + 1, i), at(j, i + 1), at(j, i + 1), at(j + 1, i), at(j + 1, i + 1));
  }
  return S;
}
// The back of its trunk where the Owari's boat crane heel stood on it (PATCH):
// owari-funnel.mjs closes the hole the heel leaves with a fan, and the Owari
// cases it over (prepare-owari-hull.mjs AFT_CASING). Here the heel is cut
// off clear of the plating (`heel` above), and the plating under it is made
// whole again: the faces inside `x`, `y` taken off and the trunk's own
// curve laid in their place, run in from the plating all round the box
// (a Coons patch on its four edges, as the ray along her finds them), so it
// meets the plating about it without a step.
const PATCH = { x: 1.85, y: [FUNNEL.y + 10.05, FUNNEL.y + 12.45] };
{
  const P = funnel.P, T = funnel.T, [ya, yb] = PATCH.y, X = PATCH.x, back = FUNNEL.z - 4;
  const ray = backRay(P, T, (v) => Math.max(...v.map((q) => q[2])) <= back
    && Math.min(...v.map((q) => q[1])) <= yb + 1 && Math.max(...v.map((q) => q[1])) >= ya - 1
    && Math.min(...v.map((q) => q[0])) <= X + 1 && Math.max(...v.map((q) => q[0])) >= -X - 1);
  skin(P, T, ray, { ya, yb, xl: () => -X, xr: () => X, depth: back - 4 });
}
// The back of its after leg carried down to her deck in a straight slope
// (SLANT), its own plating drawn out. Below `top` (where the leg's back
// already leans aft) every point is moved aft by how far the leg's back
// must go at its height to lie on the line from its own place at `top`
// down to `end` on her deck, in full as far in as `rigid` (so the leg's
// back and its corners go together, and its pipes with them) and less and
// less further in, to nothing by `free` (short of the arch, which stays as
// it was) -- one smooth stretch of the space it stands in, so its plating
// is drawn out without a crease. The two prongs of the leg stand either side
// of a passage under the funnel's back; drawn out, it would be a slot down
// the slope, so the slope is skinned over whole (skin, below).
const SLANT = { top: FUNNEL.y + 7.0, end: FUNNEL.z - 14.9, rigid: FUNNEL.z - 8.0, free: FUNNEL.z - 3.6, skin: 0.5, flat: 1.4 };
{
  const P = funnel.P, T = funnel.T, B = 0.25;
  const ray = backRay(P, T, (v) => Math.max(...v.map((q) => q[2])) < FUNNEL.z && Math.min(...v.map((q) => q[1])) < SLANT.top + 1);
  // The leg's back at each height: its hindmost point, smoothed.
  const raw = new Map();
  for (let i = 0; i < P.length; i += 3) {
    if (P[i + 2] >= FUNNEL.z || P[i + 1] > SLANT.top + 0.5) continue;
    const k = Math.round((P[i + 1] - FUNNEL.y) / B);
    raw.set(k, Math.min(raw.get(k) ?? Infinity, P[i + 2]));
  }
  const kMax = Math.round((SLANT.top - FUNNEL.y) / B) + 2;
  const sm = new Map();
  for (let k = 0; k <= kMax; k++) {
    const a = [k - 1, k, k + 1].map((j) => raw.get(Math.max(0, j))).filter((v) => v !== undefined);
    sm.set(k, a.reduce((p, q) => p + q, 0) / a.length);
  }
  const back = (y) => {
    const h = Math.max(0, (y - FUNNEL.y) / B), a = Math.floor(h), f = h - a;
    const va = sm.get(Math.min(a, kMax)), vb = sm.get(Math.min(a + 1, kMax));
    return va + (vb - va) * f;
  };
  const zTop = back(SLANT.top);
  const line = (y) => zTop - ((zTop - SLANT.end) * (SLANT.top - y)) / (SLANT.top - FUNNEL.y + 0.05);
  const fade = 0.6;
  const d = (y) => (y >= SLANT.top ? 0 : Math.min(0, line(y) - back(y)) * (y > SLANT.top - fade ? (SLANT.top - y) / fade : 1));
  const w = (z) => { const u = Math.min(1, Math.max(0, (z - SLANT.rigid) / (SLANT.free - SLANT.rigid))); return 1 - u * u * (3 - 2 * u); };
  // The leg's back, where it is a back (within `flat` of its hindmost at
  // that height): the leg is two narrow prongs either side of an arched
  // passage, their backs running in from her sides at her deck to meet over
  // it. How far out the back runs at each height, the mean of her two sides,
  // smoothed: the slope's edge, a hand inside it.
  const flat = SLANT.flat, rows = [];
  for (let y = FUNNEL.y - 0.05; y <= SLANT.top + SLANT.skin + 1e-9; y += B) {
    let l = null, r = null;
    for (let x = -4.5; x <= 0 && l === null; x += 0.025) if (ray(x, y) < back(y) + flat) l = x;
    for (let x = 4.5; x >= 0 && r === null; x -= 0.025) if (ray(x, y) < back(y) + flat) r = x;
    rows.push({ y, e: l !== null && r !== null ? (r - l) / 2 : null });
  }
  for (let j = 0; j < rows.length; j++) if (rows[j].e === null) rows[j].e = rows[j - 1]?.e ?? 3.75;
  const edge = rows.map((r, j) => {
    const a = rows.slice(Math.max(0, j - 2), j + 3).map((q) => q.e);
    return { y: r.y, e: a.reduce((p, q) => p + q, 0) / a.length - 0.12 };
  });
  const edgeAt = (y) => {
    const h = Math.min(edge.length - 1.001, Math.max(0, (y - edge[0].y) / B)), j = Math.floor(h), f = h - j;
    return edge[j].e + (edge[j + 1].e - edge[j].e) * f;
  };
  for (let i = 0; i < P.length; i += 3) P[i + 2] += d(P[i + 1]) * w(P[i + 2]);
  // Then the slope laid over it whole, its edges a hand inside the leg's
  // own and straight from foot to head, its foot a straight line across on
  // her deck, its head on the funnel's back above `top`: the passage under
  // the funnel's back closed, and the prongs' backs, drawn out, made one
  // smooth plate with it (SLANT.skin).
  {
    const ya = FUNNEL.y - 0.05, yb = SLANT.top + SLANT.skin;
    const xl = (y) => -edgeAt(y), xr = (y) => edgeAt(y);
    const ray2 = backRay(P, T, (v) => Math.max(...v.map((q) => q[2])) < FUNNEL.z && Math.min(...v.map((q) => q[1])) < yb + 1);
    // Its edges where the prongs' backs are, how far they stand off the
    // line smoothed along it, so the slope is not creased by every rivet on
    // their edges; its foot the line on her deck.
    const off = (x) => { const a = []; for (let y = ya; y <= yb + 1e-9; y += 0.1) a.push(Math.max(0, Math.min(SLANT.flat, ray2(x(y), y) - line(y)))); return a; };
    const sm2 = (a) => a.map((_, j) => { const b = a.slice(Math.max(0, j - 5), j + 6); return b.reduce((p, q) => p + q, 0) / b.length; });
    const [ol, or] = [sm2(off(xl)), sm2(off(xr))];
    const along = (a) => (y) => { const h = Math.min(a.length - 1.001, Math.max(0, (y - ya) / 0.1)), j = Math.floor(h); return a[j] + (a[j + 1] - a[j]) * (h - j); };
    const [fl, fr] = [along(ol), along(or)];
    const sideRay = (x, y) => (Math.abs(x - xl(y)) < 1e-9 ? line(y) + fl(y) : Math.abs(x - xr(y)) < 1e-9 ? line(y) + fr(y) : ray2(x, y));
    skin(P, T, sideRay, { ya, yb, xl, xr, foot: (u) => line(ya) + fl(ya) + (fr(ya) - fl(ya)) * u, depth: 1.2 });
    console.log(`her funnel's after leg sloped to ${SLANT.end.toFixed(2)}, skinned from ±${edgeAt(ya).toFixed(2)} at her deck to ±${edgeAt(yb).toFixed(2)} at ${yb.toFixed(2)}`);
  }
}
// The face of its forward leg, where the Owari's deckhouse stood against it
// and the cut that took it off left it ragged (owari-funnel.mjs cuts at 0.142
// of the Owari model forward of its middle, up to that deckhouse's roof):
// squared off a hand abaft the cut and plated over, strip by strip up it.
const LEG_FACE = { z: FUNNEL.z + 0.142 * 62 - 0.25, top: FUNNEL.y + 8.6, step: 0.2 };
const legPlate = [];
{
  const bins = new Map();
  for (let i = 0; i < funnel.P.length; i += 3) {
    if (funnel.P[i + 2] < LEG_FACE.z || funnel.P[i + 1] > LEG_FACE.top) continue;
    funnel.P[i + 2] = LEG_FACE.z;
    const k = Math.round((funnel.P[i + 1] - FUNNEL.y) / LEG_FACE.step);
    const b = bins.get(k) || [Infinity, -Infinity];
    bins.set(k, [Math.min(b[0], funnel.P[i]), Math.max(b[1], funnel.P[i])]);
  }
  const ks = [...bins.keys()].sort((a, b) => a - b);
  for (let j = 0; j + 1 < ks.length; j++) {
    const [a, b] = [ks[j], ks[j + 1]];
    const [ya, yb] = [FUNNEL.y + a * LEG_FACE.step, FUNNEL.y + b * LEG_FACE.step];
    const [xa, xb] = [bins.get(a), bins.get(b)];
    // Each side of her middle on its own: the leg is two, port and starboard,
    // where it parts round the funnel's arch.
    legPlate.push([[xa[0], ya], [xa[1], ya], [xb[1], yb], [xb[0], yb]]);
  }
}
// Its front raked forward into the back of her bridge (FRONT), as the
// owner's picture of her draws it: its front face stands as the Owari's down
// to `high`, under the band round its top, and from there runs down in a
// straight slant to `to`, a hand inside the after face of the bridge's lower
// house, at `low`, the house's roof (its first platform); under that it is
// inside the house. Every point of its forward part is moved: those on its
// front face (and the plate on its leg's face) onto the slant, those further
// in less, to none at the arch's inner face, so the funnel's own plating and
// pipes run down the slant into the bridge and nothing is left open between
// them.
// Under the roof the house's after face is further forward than at it --
// 23.5 m and more where the house is as wide as the funnel, between its
// lower deckhouse and its roof -- so there the front is drawn on to `deep`,
// well inside it, over the half metre under the roof.
const FRONT = { to: 22.8, deep: 24.2, low: 14.5, high: 17.6 };
const frontShift = (() => {
  const P = funnel.P, B = 0.25, face = new Map(), inner = new Map();
  for (let i = 0; i < P.length; i += 3) {
    if (P[i + 2] <= FUNNEL.z) continue;
    const k = Math.round((P[i + 1] - FUNNEL.y) / B);
    face.set(k, Math.max(face.get(k) ?? -Infinity, P[i + 2]));
  }
  for (let i = 0; i < P.length; i += 3) {
    const k = Math.round((P[i + 1] - FUNNEL.y) / B);
    if (Math.abs(P[i]) < 1 && P[i + 2] > FUNNEL.z && P[i + 2] < face.get(k) - 0.5) inner.set(k, Math.max(inner.get(k) ?? -Infinity, P[i + 2]));
  }
  const at = (m, y) => {
    const h = (y - FUNNEL.y) / B, a = Math.floor(h), f = h - a;
    const va = m.get(a) ?? m.get(a + 1), vb = m.get(a + 1) ?? va;
    return va === undefined ? undefined : va + (vb - va) * f;
  };
  // The slant: where its front face is at a height.
  const zHigh = at(face, FRONT.high);
  const line = (y) => (y <= FRONT.low - 0.5 ? FRONT.deep
    : y <= FRONT.low ? FRONT.deep + (FRONT.to - FRONT.deep) * (y - FRONT.low + 0.5) / 0.5
      : FRONT.to + (zHigh - FRONT.to) * (y - FRONT.low) / (FRONT.high - FRONT.low));
  /** How far a point at (y, z) of the funnel moves forward. */
  const shift = (y, z) => {
    if (y >= FRONT.high || z <= FUNNEL.z) return 0;
    const zf = at(face, y), zi = Math.min(at(inner, y) ?? FUNNEL.z + 3, zf - 2);
    const t = Math.min(1, Math.max(0, (z - zi) / (zf - zi)));
    return Math.max(0, line(y) - zf) * t;
  };
  for (let i = 0; i < P.length; i += 3) P[i + 2] += shift(P[i + 1], P[i + 2]);
  // What stood proud of its front -- the end of the stay the model runs down
  // its side, folded round its corner -- would stand out of the slant in
  // strings: off it, so the slant is plating alone where it meets the bridge.
  const T = funnel.T, keep = [];
  let proud = 0;
  for (let t = 0; t < T.length; t += 3) {
    const c = [0, 1, 2].map((k) => (P[T[t] * 3 + k] + P[T[t + 1] * 3 + k] + P[T[t + 2] * 3 + k]) / 3);
    const out = c[1] > FRONT.low - 0.6 && c[1] < FRONT.high && c[2] > line(c[1]) + 0.05;
    if (out) { proud++; continue; }
    keep.push(T[t], T[t + 1], T[t + 2]);
  }
  funnel.T = keep;
  console.log(`her funnel's front raked into her bridge, ${proud} faces proud of it off`);
  return shift;
})();

/** How much bigger her turrets are than the Kongo's: 41 cm for 35.6 cm. */
const GUN = 1.12;
/** How much wider she is than the Kongo, at every height. */
const WIDEN = 1.06;
/** Her plugs, in the Kongo's stations: [from z, to z, metres let in]. */
const PLUGS = [
  [-108, -72, 9],
  [-50.5, -41, 5],
  [67, 108, 14],
];
const KONGO_LOA = 222.05;
const ADDED = PLUGS.reduce((s, p) => s + p[2], 0);
const AFT = PLUGS.filter((p) => p[1] <= 0).reduce((s, p) => s + p[2], 0);
const SHIFT = (AFT - (ADDED - AFT)) / 2;
export const LOA = KONGO_LOA + ADDED;

/** Where a point at Kongo station z lies along her. */
export function stretchZ(z) {
  let out = z;
  for (const [a, b, d] of PLUGS) {
    const u = Math.max(0, Math.min(1, (z - a) / (b - a)));
    const s = u - Math.sin(2 * PI * u) / (2 * PI);
    out += a >= 0 ? d * s : -d * (1 - s);
  }
  return out + SHIFT;
}
/** How much she is drawn out at Kongo station z. */
function stretchRate(z) {
  let r = 1;
  for (const [a, b, d] of PLUGS) {
    if (z <= a || z >= b) continue;
    r += (d / (b - a)) * (1 - Math.cos(2 * PI * (z - a) / (b - a)));
  }
  return r;
}

function reshape(m) {
  const { P, NS } = m;
  const nf = m.T.length / 3;
  const turretOf = new Map(TURRETS.map((t) => [t.node, t]));
  // ---- 1: her superstructure off -----------------------------------------
  const inZone = (z) => z > ZONE.z[0] && z < ZONE.z[1];
  // Her deck edge, a metre a station: how far out her plating is at her deck.
  const edge = new Map();
  for (let t = 0; t < nf; t++) {
    if (!HULL.has(m.L[t])) continue;
    for (let k = 0; k < 3; k++) {
      const v = m.T[t * 3 + k];
      const y = P[v * 3 + 1];
      if (y < ZONE.deck - 1 || y > ZONE.deck + 0.05) continue;
      const zi = Math.round(P[v * 3 + 2]);
      edge.set(zi, Math.max(edge.get(zi) || 0, Math.abs(P[v * 3])));
    }
  }
  const onRail = (x, y, z) => y < ZONE.deck + ZONE.rail[1] && Math.abs(x) > (edge.get(Math.round(z)) || 99) - ZONE.rail[0];
  const nearBarbette = (x, z) => BARBETTES.some((b) => Math.hypot(x, z - b.z) < b.r);
  const inBarbette3 = (t) => m.L[t] === BARBETTE3.node && [0, 1, 2].every((k) => {
    const v = m.T[t * 3 + k];
    return Math.hypot(P[v * 3], P[v * 3 + 2] - BARBETTE3.z) < BARBETTE3.r && P[v * 3 + 1] > ZONE.deck - 0.2;
  });
  const barbette3 = new Set();
  const keep = [];
  let gone = 0;
  for (let t = 0; t < nf; t++) {
    const l = m.L[t];
    const vs = [m.T[t * 3], m.T[t * 3 + 1], m.T[t * 3 + 2]];
    let drop = false;
    if (inBarbette3(t)) for (const v of vs) barbette3.add(v);
    else if (!turretOf.has(l) && !CASEMATES.includes(l)) {
      let tall = 0, hi = -Infinity, lo = Infinity, span = 0;
      for (const v of vs) {
        const x = P[v * 3], y = P[v * 3 + 1], z = P[v * 3 + 2];
        hi = Math.max(hi, y); lo = Math.min(lo, y);
        if (inZone(z) && y > ZONE.deck + ZONE.over && !nearBarbette(x, z) && !onRail(x, y, z)) tall++;
      }
      for (let e = 0; e < 3; e++) {
        const a = vs[e] * 3, b = vs[(e + 1) % 3] * 3;
        span = Math.max(span, Math.hypot(P[a] - P[b], P[a + 1] - P[b + 1], P[a + 2] - P[b + 2]));
      }
      // Anything standing over her deck there; and her rigging, long thin
      // faces high over her deck that ran to her masts.
      drop = tall > 0 || (span > 5 && hi > ZONE.deck + 1.5 && !HULL.has(l));
    }
    if (drop) { gone++; continue; }
    keep.push(t);
  }
  const pick = (arr) => keep.map((t) => arr[t]);
  m.T = keep.flatMap((t) => [m.T[t * 3], m.T[t * 3 + 1], m.T[t * 3 + 2]]);
  m.G = pick(m.G); m.L = pick(m.L); m.M = pick(m.M);
  console.log(`superstructure: ${gone} faces off her`);

  // Which piece each point is of.
  const nodeOf = new Int32Array(P.length / 3).fill(-1);
  for (let t = 0; t < m.T.length / 3; t++) for (let k = 0; k < 3; k++) nodeOf[m.T[t * 3 + k]] = m.L[t];

  // ---- 2: her turrets grown to 41 cm --------------------------------------
  for (const tu of TURRETS) {
    let foot = Infinity;
    for (let v = 0; v < nodeOf.length; v++) if (nodeOf[v] === tu.node) foot = Math.min(foot, P[v * 3 + 1]);
    tu.foot = foot;
    for (let v = 0; v < nodeOf.length; v++) {
      if (nodeOf[v] !== tu.node) continue;
      P[v * 3] = tu.x + (P[v * 3] - tu.x) * GUN;
      P[v * 3 + 1] = foot + (P[v * 3 + 1] - foot) * GUN;
      P[v * 3 + 2] = tu.z + (P[v * 3 + 2] - tu.z) * GUN;
    }
  }

  // ---- 3: longer and wider ------------------------------------------------
  // Each turret and screw is moved whole, by where its middle goes.
  const whole = new Map();
  for (const tu of TURRETS) whole.set(tu.node, { dx: 0, dz: (tu.to ?? stretchZ(tu.z)) - tu.z });
  const no3 = whole.get(481);
  for (const s of SCREWS) {
    let sx = 0, sz = 0, n = 0;
    for (let v = 0; v < nodeOf.length; v++) if (nodeOf[v] === s) { sx += P[v * 3]; sz += P[v * 3 + 2]; n++; }
    if (n) whole.set(s, { dx: (sx / n) * (WIDEN - 1), dz: stretchZ(sz / n) - sz / n });
  }
  for (let v = 0; v < nodeOf.length; v++) {
    const w = barbette3.has(v) ? no3 : whole.get(nodeOf[v]);
    const z = P[v * 3 + 2];
    if (w) { P[v * 3] += w.dx; P[v * 3 + 2] += w.dz; continue; }
    const rate = stretchRate(z);
    P[v * 3] *= WIDEN;
    P[v * 3 + 2] = stretchZ(z);
    // Her normals go by the inverse of the stretch.
    const nx = NS[v * 3] / WIDEN, ny = NS[v * 3 + 1], nz = NS[v * 3 + 2] / rate;
    if (Number.isFinite(nx)) {
      const len = Math.hypot(nx, ny, nz) || 1;
      NS[v * 3] = nx / len; NS[v * 3 + 1] = ny / len; NS[v * 3 + 2] = nz / len;
    }
  }
  // ---- 4: clear where No.3 now stands ------------------------------------
  // What stood on her forecastle deck there -- ventilators, a hatch -- comes
  // off, inside her barbette's round and a little out from it.
  {
    const to = TURRETS[2].to, out = [];
    let cleared = 0;
    for (let t = 0; t < m.T.length / 3; t++) {
      const vs = [m.T[t * 3], m.T[t * 3 + 1], m.T[t * 3 + 2]];
      const l = m.L[t];
      if (!turretOf.has(l) && !HULL.has(l) && !vs.some((v) => barbette3.has(v))
        && vs.some((v) => Math.hypot(P[v * 3], P[v * 3 + 2] - to) < 6.2 && P[v * 3 + 1] > ZONE.deck + ZONE.over)) { cleared++; continue; }
      out.push(t);
    }
    const pick = (arr) => out.map((t) => arr[t]);
    m.T = out.flatMap((t) => [m.T[t * 3], m.T[t * 3 + 1], m.T[t * 3 + 2]]);
    m.G = pick(m.G); m.L = pick(m.L); m.M = pick(m.M);
    console.log(`No.3: ${barbette3.size} points of her barbette moved aft with her, ${cleared} faces cleared from her new seat`);
  }
  // ---- 5: the Amagi's bridge on her ---------------------------------------
  {
    const t0 = m.L.indexOf(442);
    const G0 = m.G[t0], M0 = m.M[t0];
    const base = m.P.length / 3;
    for (let i = 0; i < bridge.P.length; i += 3) {
      m.P.push(bridge.P[i], bridge.P[i + 1], bridge.P[i + 2]); m.N.push(0, 1, 0); m.NS.push(NaN, NaN, NaN); m.UV.push(0, 0);
    }
    for (let t = 0; t < bridge.T.length; t += 3) {
      m.T.push(base + bridge.T[t], base + bridge.T[t + 1], base + bridge.T[t + 2]);
      m.G.push(G0); m.L.push(BRIDGE.node); m.M.push(M0);
    }
    console.log(`the Amagi's bridge: ${bridge.T.length / 3} faces on her, piece ${BRIDGE.node}`);
    {
      const b = m.P.length / 3;
      for (let i = 0; i < aftHouse.P.length; i += 3) {
        m.P.push(aftHouse.P[i], aftHouse.P[i + 1], aftHouse.P[i + 2]); m.N.push(0, 1, 0); m.NS.push(NaN, NaN, NaN); m.UV.push(0, 0);
      }
      for (let t = 0; t < aftHouse.T.length; t += 3) {
        m.T.push(b + aftHouse.T[t], b + aftHouse.T[t + 1], b + aftHouse.T[t + 2]);
        m.G.push(G0); m.L.push(BRIDGE.node); m.M.push(M0);
      }
      console.log(`the Amagi's after superstructure: ${aftHouse.T.length / 3} faces on her`);
    }
    // The Owari's funnel.
    const base2 = m.P.length / 3;
    const addV = (x, y, z) => { m.P.push(x, y, z); m.N.push(0, 1, 0); m.NS.push(NaN, NaN, NaN); m.UV.push(0, 0); return m.P.length / 3 - 1; };
    const face = (a, b, c) => { m.T.push(a, b, c); m.G.push(G0); m.L.push(BRIDGE.node); m.M.push(M0); };
    for (let i = 0; i < funnel.P.length; i += 3) addV(funnel.P[i], funnel.P[i + 1], funnel.P[i + 2]);
    for (let t = 0; t < funnel.T.length; t += 3) face(base2 + funnel.T[t], base2 + funnel.T[t + 1], base2 + funnel.T[t + 2]);
    const quad = (q, out) => {
      const [a, b, c, d] = q.map((p) => addV(...p));
      const u = [0, 1, 2].map((k) => q[1][k] - q[0][k]), w = [0, 1, 2].map((k) => q[2][k] - q[0][k]);
      const n = [u[1] * w[2] - u[2] * w[1], u[2] * w[0] - u[0] * w[2], u[0] * w[1] - u[1] * w[0]];
      if (n[0] * out[0] + n[1] * out[1] + n[2] * out[2] > 0) { face(a, b, c); face(a, c, d); } else { face(a, c, b); face(a, d, c); }
    };
    for (const q of legPlate) quad(q.map(([x, y]) => [x, y, LEG_FACE.z + 0.01 + frontShift(y, LEG_FACE.z)]), [0, 0, 1]);
    console.log(`the Owari's funnel: ${funnel.T.length / 3} faces on her, at ${FUNNEL.z.toFixed(2)}`);
    // One long tub round each side's four triples at her bridge's foot
    // (DECK_AA): the wall the Amagi's tub has, swept round the four.
    for (const side of [1, -1]) {
      const ring = tubRing(DECK_AA.at.map(([x, z]) => [side * x, z]));
      const prof = TUB.profile;
      for (let e = 0; e < prof.length; e++) {
        const [r1, y1] = prof[e], [r2, y2] = prof[(e + 1) % prof.length];
        // The profile runs round clockwise seen from aft of her: its outward
        // side is to the right of each edge.
        const nr = y2 - y1, ny = -(r2 - r1);
        for (let i = 0; i < ring.length; i++) {
          const a = ring[i], b = ring[(i + 1) % ring.length];
          const at = (q, r, y) => [q.p[0] + r * Math.cos(q.th), ZONE.deck + y, q.p[1] + r * Math.sin(q.th)];
          const th = (a.th + b.th) / 2;
          quad([at(a, r1, y1), at(b, r1, y1), at(b, r2, y2), at(a, r2, y2)], [nr * Math.cos(th), ny, nr * Math.sin(th)]);
        }
      }
      console.log(`a tub round her ${side > 0 ? 'starboard' : 'port'} triples at her bridge: ${ring.length} stations`);
    }
  }
  return { loa: LOA };
}

// Her weather decks planked, as the Kongo's are.
const PLANKED = 8.9;
function paint(f) {
  if (f.kind) return satsumaPaint(f);
  // The Amagi's bridge and the Owari's funnel, grey all over as they are on them.
  if (f.node === BRIDGE.node) return 'grey';
  if (f.cy > 3.8 && f.cy < PLANKED && Math.abs(f.ny) > 0.97) return 'wood';
  const k = satsumaPaint(f);
  return k === 'wood' ? 'grey' : k;
}

// Her turrets where they now stand, in her cut frame.
const at = (z) => stretchZ(z);
const box = (z, y0, y1, node, aft, to = at(z)) => ({
  x: [-6.5, 6.5], y: [y0, y1], z: aft ? [to - 19, to + 10] : [to - 10, to + 19], nodes: [node],
});

const OUT = 'client/js/render/yumihariHull.data.js';
/** Her twin 12.7 cm: how far out from her middle (out towards her side, just inboard of and abaft a casemate each), and where along her. */
const HA_TWINS = { x: 10.0, z: [3.5, 16.3] };
/** And a fifth pair on her forecastle deck abreast the after end of her bridge, outboard of its lowest platform. */
const HA_BRIDGE = { x: 11.7, z: 27.5 };
/**
 * Her four triple 25 mm a side on her forecastle deck along the foot of her
 * bridge, forward of HA_BRIDGE, where the owner marked them on a picture of
 * her (read off it with a view of her laid over it): in echelon, each a
 * little forward of and further in than the one before, the forward three
 * partly under the edge of her bridge's lowest platform; each trained out 45
 * degrees off her bow, all alike.
 */
const DECK_AA = { at: [[8.95, 31.9], [6.8, 34.7], [5.4, 37.2], [4.0, 39.7]], rest: 45 };
/**
 * On her quarterdeck abaft No.4, where the owner marked them on a picture of
 * her stern (read off it with a view of her fitted to its outline): a wide V
 * of seven triple 25 mm, its point on her centreline, and abaft it a narrow
 * V of ten single 25 mm, five a side, closing towards her stern. Those to
 * either side trained out 45 degrees off her stern, the one on her
 * centreline straight astern. The wide V stands as marked but 4.9 m further
 * aft (`shift`): as marked its forward pair stood inside No.4's gunhouse,
 * trained aft as she rests, and the next pair in the sweep of its front
 * corners; so moved, every triple is clear of her gunhouse wherever she
 * trains. Starboard of each pair given; the port is its mirror.
 */
/**
 * Their tub (DECK_AA): one wall round each side's four, as the owner asked,
 * in place of a tub to each. Its section is the Amagi's tub's
 * (prepare-amagi-hull.mjs aa), as it stands round a gun, r out from it: its
 * outer face, the rim along its top, the lip inside it. Swept round the four
 * guns at that distance from the nearest, their circles' outline.
 */
const TUB = {
  profile: [[1.56, -0.1], [1.56, 0.38], [1.46, 0.38], [1.46, 0.28], [1.3, 0.28], [1.3, 0.24], [1.4, 0.24], [1.4, -0.1]],
  step: Math.PI / 18,
};
/**
 * The outline round circles about `pts` ([x, z]): their convex hull's
 * corners, each with the directions out of it from the face before to the
 * face after, a station every `TUB.step`. A point r out at a station is
 * its corner plus r along its direction.
 */
function tubRing(pts) {
  const cross = (o, a, b) => (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0]);
  const ps = [...pts].sort((a, b) => a[0] - b[0] || a[1] - b[1]);
  const lo = [], hi = [];
  for (const p of ps) { while (lo.length > 1 && cross(lo[lo.length - 2], lo[lo.length - 1], p) <= 0) lo.pop(); lo.push(p); }
  for (const p of [...ps].reverse()) { while (hi.length > 1 && cross(hi[hi.length - 2], hi[hi.length - 1], p) <= 0) hi.pop(); hi.push(p); }
  const hull = [...lo.slice(0, -1), ...hi.slice(0, -1)];
  // Counter-clockwise in (x, z): each face's outward direction is its own
  // direction turned a right angle clockwise.
  const n = hull.length, out = [];
  const dirOut = (a, b) => Math.atan2(-(b[0] - a[0]), b[1] - a[1]);
  for (let i = 0; i < n; i++) {
    const p = hull[i];
    let t0 = dirOut(hull[(i + n - 1) % n], p), t1 = dirOut(p, hull[(i + 1) % n]);
    while (t1 < t0) t1 += 2 * Math.PI;
    const k = Math.max(1, Math.ceil((t1 - t0) / TUB.step));
    for (let j = 0; j <= k; j++) out.push({ p, th: t0 + (t1 - t0) * j / k });
  }
  return out;
}
const STERN_AA = {
  triples: [[4.37, -73.8], [3.28, -78.32], [2.0, -81.87]], centre: [0, -82.73], shift: -4.9,
  singles: [[5.22, -88.69], [4.52, -93.14], [3.74, -97.95], [3.01, -102.88], [2.11, -108.34]],
  rest: 135,
};
/**
 * Ten more single 25 mm on her forecastle forward of No.1, five a side in a
 * line closing slightly towards her bow, each trained straight out to its
 * own side: at the owner's marks (fitted to the photo by silhouette, each
 * pair averaged so the port gun is the mirror of the starboard). The same
 * single as every other on her, the Amagi's own (`aa2`).
 */
const BOW_SINGLES = { at: [[5.2, 72.4], [5.1, 79.6], [4.9, 87.0], [4.6, 93.6], [4.7, 99.5]], rest: 90 };
if (process.argv[1] && process.argv[1].endsWith('prepare-yumihari-hull.mjs')) {
  await prepare({
    name: 'Yumihari', script: 'build/prepare-yumihari-hull.mjs',
    src: SRC,
    out: OUT,
    credit: '"IJN Kongo" by oiopu (https://skfb.ly/o88Sz), CC BY 4.0; her bridge and after superstructure off "Japanese Battlecruiser Amagi" by MPonceE (https://skfb.ly/6Utus), CC BY 4.0; her funnel off the owner\'s Kii-class battleship Owari model',
    // The blast bags and the sleeves round the bores go up with the barrels
    // (kriss-hull `bagsUp`).
    bagsUp: true,
    what: 'The Kongo\'s model, her superstructure off, lengthened and widened, her turrets grown for 41 cm, No.3 moved aft, the Amagi\'s bridge and after superstructure and the Owari\'s funnel on her',
    loa: KONGO_LOA, draught: 9.7, bow: '+z', endsBelow: 16,
    paints: SATSUMA_PAINTS, paint, paintLines: [0, BOOT], deckPaints: ['wood'],
    deckFallback: 7.5, amax: 2.0,
    decimate: false,
    drop: DROP,
    // Her hull pieces named: the strips that join her sections run a
    // shorter way along her once what stood on them is off.
    hull: [...HULL],
    reshape,
    kinds: {
      // Her four twin 41 cm: No.1 and No.2 forward, No.2 superfiring; No.3
      // and No.4 aft, facing aft. The Kongo's gunhouses, grown.
      main: { boxes: [
        box(61.339, 7.0, 12.0, 242, false),
        box(48.562, 10.0, 14.6, 246, false),
        box(-24.168, 8.2, 12.8, 481, true, -55.4),
        box(-65.932, 5.3, 10.2, 678, true),
      ], gun: { guns: 2, minLen: 4, tris: 4000, barrelTris: 900, rests: [0, 0, PI, PI],
        test: (p) => p.pz1 - p.pz0 > 9 && p.px1 - p.px0 < 1.6 && p.py1 - p.py0 < 2.3 && Math.abs(p.px0 + p.px1) / 2 < 2.3 } },
      // Her fourteen 14 cm, the Kongo's casemate guns, seven a side.
      sec: { auto: { regions: [{}], nodes: CASEMATES, byNode: true, size: [1.5, 8], minFaces: 100, gap: 0.02 },
        gun: { whole: true, tris: 600, error: 0.01 } },
      screw: { boxes: [
        { x: [4.4, 9.3], y: [-8, -3.7], z: [at(-79) - 1.6, at(-79) + 1.6] },
        { x: [-10, -5.0], y: [-8, -3.7], z: [at(-79) - 1.6, at(-79) + 1.6] },
        { x: [0.9, 5.7], y: [-9.2, -4.8], z: [at(-86.7) - 1.6, at(-86.7) + 1.6] },
        { x: [-6.3, -1.5], y: [-9.2, -4.8], z: [at(-86.7) - 1.6, at(-86.7) + 1.6] },
      ], min: 20, hullToo: true, nodes: [708, 724, 728, 756] },
    },
  });
  // Her four twin 12.7 cm, the Owari's own mounting (prepare-owari-hull.mjs
  // ha2), two a side on her forecastle deck abreast her funnel: one abreast
  // its after leg, one abreast its forward leg, each trained out on her beam
  // and the same each side (HA_TWINS).
  const pair = (x, z) => [[x, z, Math.PI / 2], [-x, z, -Math.PI / 2]];
  // And two more on the platforms of her after superstructure, where the
  // Amagi's twin 100 mm stood (HA_AFT).
  // And a fifth pair on her forecastle deck abreast the after end of her
  // bridge (HA_BRIDGE).
  //
  // Her 25 mm: the Amagi's own trainable triples and singles
  // (prepare-amagi-hull.mjs aa and aa2), each on the seat of one the Amagi's
  // model draws on her bridge and after superstructure (AMAGI_LIGHT_AA: the
  // model's own are left out of the cut), trained the way it lies; and her
  // four triples a side on her forecastle deck along her bridge's foot
  // (DECK_AA).
  const R = Math.PI / 180, seats = new Map(), light = { aa: [], aa2: [] };
  for (const [where, dz, dy] of [['bridge', BRIDGE.dz, BRIDGE.dy], ['aft', AFT_HOUSE.dz, AFT_HOUSE.dy]]) {
    for (const [kind, x, y, z, rest] of AMAGI_LIGHT_AA[where]) {
      const zz = +(z + dz).toFixed(3), yy = +(y + dy).toFixed(3);
      for (const [sx, sr] of [[x, rest], [-x, -rest]]) {
        light[kind].push([sx, zz, sr * R]);
        seats.set(`${kind} ${sx} ${zz}`, yy);
      }
    }
  }
  // Her quarterdeck's (STERN_AA): the triples without the tub, as on her bridge.
  const bare = new Set();
  for (const [x, z0] of STERN_AA.triples) {
    const z = +(z0 + STERN_AA.shift).toFixed(2);
    light.aa.push([x, z, STERN_AA.rest * R], [-x, z, -STERN_AA.rest * R]);
    bare.add(`${x} ${z}`).add(`${-x} ${z}`);
  }
  // And her bridge foot's (DECK_AA), without theirs too: their one long
  // tub a side is drawn with her (TUB).
  for (const [x, z] of DECK_AA.at) {
    light.aa.push([x, z, DECK_AA.rest * R], [-x, z, -DECK_AA.rest * R]);
    bare.add(`${x} ${z}`).add(`${-x} ${z}`);
  }
  {
    const [x, z0] = STERN_AA.centre, z = +(z0 + STERN_AA.shift).toFixed(2);
    light.aa.push([x, z, Math.PI]);
    bare.add(`${x} ${z}`);
  }
  for (const [x, z] of STERN_AA.singles) light.aa2.push([x, z, STERN_AA.rest * R], [-x, z, -STERN_AA.rest * R]);
  for (const [x, z] of BOW_SINGLES.at) light.aa2.push([x, z, BOW_SINGLES.rest * R], [-x, z, -BOW_SINGLES.rest * R]);
  await plantGuns(OUT, {
    ha2: { from: ['owari', 'ha2'], at: [...HA_TWINS.z.flatMap((z) => pair(HA_TWINS.x, z)), ...pair(HA_AFT.x, HA_AFT.z), ...pair(HA_BRIDGE.x, HA_BRIDGE.z)], r: 0.8 },
    aa: { from: ['amagi', 'aa'], at: light.aa, r: 0.5 },
    aa2: { from: ['amagi', 'aa2'], at: light.aa2, r: 0.4 },
  });
  // The triples on the Amagi's seats without the tub the Amagi's deck
  // triples stand in (its ring wall and its floor): on her platforms they
  // stand on the plating, inside its rails, as the model draws them.
  trimPiece(OUT, 'aa', 'aa3', (c, ys, rs) => (Math.hypot(c[0], c[2]) > 1.05 && c[1] < 0.45) || (Math.max(...ys) < -0.05 && Math.max(...rs) > 0.6),
    (m) => seats.has(`aa ${m.x} ${m.z}`) || bare.has(`${m.x} ${m.z}`));
  {
    const file = path.join(ROOT, OUT);
    let src = readFileSync(file, 'utf8');
    const MOUNTS = JSON.parse(src.match(/^export const MOUNTS = (.*);$/m)[1]);
    const GUNS = JSON.parse(src.match(/^export const GUNS = (.*);$/m)[1]);
    // The 25 mm on the Amagi's seats at their heights (her height map has
    // the platform over a gun, where there is one).
    for (const k of ['aa3', 'aa2']) for (const s of MOUNTS[k]) {
      const y = seats.get(`${k === 'aa3' ? 'aa' : k} ${s.x} ${s.z}`);
      if (y !== undefined) s.y = y;
    }
    // Those on her forecastle deck on it, not on the platform over them.
    for (const s of MOUNTS.aa3) if (s.y > ZONE.deck + 1 && !seats.has(`aa ${s.x} ${s.z}`)) s.y = ZONE.deck;
    // Each the same height as its fellow on her other side: the higher.
    for (const k of ['ha2', 'aa', 'aa3', 'aa2']) {
      for (const s of MOUNTS[k]) {
        const t = MOUNTS[k].find((u) => u.x === -s.x && u.z === s.z);
        if (t) s.y = t.y = Math.max(s.y, t.y);
      }
      for (const s of MOUNTS[k]) s.my = +(s.y + GUNS[k].trunnion[1]).toFixed(2);
      console.log(`${k}:`, MOUNTS[k].map((m) => `(${m.x}, ${m.z}) y ${m.y} rest ${m.rest} my ${m.my}`).join(' '));
    }
    // Every triple on her is the one without the tub now: the one with it
    // goes.
    if (!MOUNTS.aa.length) { delete MOUNTS.aa; delete GUNS.aa; }
    src = src.replace(/^export const MOUNTS = .*;$/m, () => `export const MOUNTS = ${JSON.stringify(MOUNTS)};`)
      .replace(/^export const GUNS = .*;$/m, () => `export const GUNS = ${JSON.stringify(GUNS)};`);
    writeFileSync(file, src);
  }
}
