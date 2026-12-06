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
//      its after leg sloped straight down to her deck (SLANT) and the gap
//      forward of it to her bridge plated over (FAIRING).
//
//   npm i --no-save meshoptimizer@0.22 sharp     (see build/sculpt-source.mjs)
//   node build/prepare-yumihari-hull.mjs
import { readFileSync } from 'node:fs';
import path from 'node:path';
import { prepare, ROOT } from './kriss-hull.mjs';
import { SATSUMA_PAINTS, satsumaPaint, BOOT } from './kriss-paints.mjs';
import { amagiBridge, AMAGI_DECK } from './amagi-bridge.mjs';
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
// The Owari's funnel and only it -- not the deckhouse it stands on in the
// Owari, nor the one forward of it -- abaft her bridge, its forward leg a
// little abaft the bridge's deckhouse (which ends 27.2 m forward of the
// Amagi's middle), the foot of its legs on her forecastle deck; and the
// plated casing up the back of its trunk the Owari has
// (prepare-owari-hull.mjs AFT_CASING, here off her funnel's foot and middle).
const FUNNEL = { z: 27.2 + BRIDGE.dz - 10.3, y: ZONE.deck };
const funnel = await owariFunnel({ z: FUNNEL.z, y: FUNNEL.y });
for (let i = 0; i < funnel.P.length; i += 3) if (funnel.P[i + 1] < FUNNEL.y + 0.2) funnel.P[i + 1] = FUNNEL.y - 0.05;
// The back of its after leg carried down to her deck in a straight slope
// (SLANT), its own plating drawn out: below `top` (where the leg's back
// already leans aft) every point of the leg is moved aft, those on its back
// face onto the line from the face's own place at `top` down to `end` on her
// deck, those further in less, to none at the arch's inner face, so the arch
// stays as it was and the slope is the funnel's own skin.
const SLANT = { top: FUNNEL.y + 7.0, end: FUNNEL.z - 14.9 };
const backPlate = [];
{
  // Moved by how far the leg's hindmost point at each height has to go, so
  // the leg keeps its shape; where its prongs stand apart the back is then
  // closed: a plate on the line from one side of the leg to the other, and
  // its two sides from the line forward into the leg (backPlate), so the
  // slope is one closed, smooth wedge.
  const P = funnel.P, B = 0.25, back = new Map(), inner = new Map();
  for (let i = 0; i < P.length; i += 3) {
    if (P[i + 2] >= FUNNEL.z) continue;
    const k = Math.round((P[i + 1] - FUNNEL.y) / B);
    back.set(k, Math.min(back.get(k) ?? Infinity, P[i + 2]));
  }
  for (let i = 0; i < P.length; i += 3) {
    const k = Math.round((P[i + 1] - FUNNEL.y) / B);
    if (Math.abs(P[i]) < 1 && P[i + 2] < FUNNEL.z && P[i + 2] > back.get(k) + 0.5) inner.set(k, Math.min(inner.get(k) ?? Infinity, P[i + 2]));
  }
  const at = (m, y) => {
    const h = (y - FUNNEL.y) / B, a = Math.floor(h), f = h - a;
    const va = m.get(a) ?? m.get(a + 1), vb = m.get(a + 1) ?? va;
    return va === undefined ? undefined : va + (vb - va) * f;
  };
  const zTop = at(back, SLANT.top);
  const line = (y) => zTop - ((zTop - SLANT.end) * (SLANT.top - y)) / (SLANT.top - FUNNEL.y + 0.05);
  const span = new Map();
  for (let i = 0; i < P.length; i += 3) {
    const x = P[i], y = P[i + 1], z = P[i + 2];
    if (y >= SLANT.top || z >= FUNNEL.z) continue;
    const zb = at(back, y), zi = at(inner, y) ?? zb + 5;
    const t = Math.min(1, Math.max(0, 1 - (z - zb) / Math.max(0.5, zi - zb)));
    if (z - zb < 1.5) { const k = Math.round((y - FUNNEL.y) / B); const s = span.get(k) || [Infinity, -Infinity]; span.set(k, [Math.min(s[0], x), Math.max(s[1], x)]); }
    P[i + 2] = z + Math.min(0, line(y) - zb) * t;
  }
  const ks = [...span.keys()].sort((a, b) => a - b);
  for (let j = 0; j + 1 < ks.length; j++) {
    const [ya, yb] = [FUNNEL.y - 0.05 + Math.max(0, ks[j]) * B, Math.min(SLANT.top, FUNNEL.y + ks[j + 1] * B)];
    // Its sides straight, from the leg's breadth at its foot to its breadth
    // at `top`, where the wedge meets the funnel's back.
    const [lo, hi] = [span.get(ks[0]), span.get(ks[ks.length - 1])];
    const wid = (y) => { const u = Math.min(1, Math.max(0, (y - FUNNEL.y) / (SLANT.top - FUNNEL.y))); return [lo[0] + (hi[0] - lo[0]) * u, lo[1] + (hi[1] - lo[1]) * u]; };
    const [[x0, x1], [x0b, x1b]] = [wid(ya), wid(yb)];
    const za = line(ya) + 0.04, zb = line(yb) + 0.04, fa = at(back, ya) + 0.6, fb = at(back, yb) + 0.6;
    backPlate.push({ q: [[x0, ya, za], [x1, ya, za], [x1b, yb, zb], [x0b, yb, zb]], out: [0, 0.7, -0.7] });
    backPlate.push({ q: [[x0, ya, za], [x0, ya, fa], [x0b, yb, fb], [x0b, yb, zb]], out: [-1, 0, 0] });
    backPlate.push({ q: [[x1, ya, za], [x1, ya, fa], [x1b, yb, fb], [x1b, yb, zb]], out: [1, 0, 0] });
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
// The gap between her funnel's forward leg and the back of her bridge
// plated over (`fwd`): a casing from inside the front of the funnel's trunk
// (`z0`) into the bridge's open space under its first platform (`z1`), its
// roof (`y0`) just under that platform, so no sky shows between them, as
// broad as the funnel's own front at each height (FRONT_HALF).
const FAIRING = {
  fwd: { z0: FUNNEL.z + 6.5, y0: FUNNEL.y + 11.3, z1: 27.2 + BRIDGE.dz + 4.3 },
};
const FUNNEL_HALF = (() => {
  const w = new Map();
  for (let i = 0; i < funnel.P.length; i += 3) {
    const k = Math.round(funnel.P[i + 1] - FUNNEL.y);
    w.set(k, Math.max(w.get(k) || 0, Math.abs(funnel.P[i])));
  }
  return (y) => {
    const h = Math.max(0, y - FUNNEL.y), k = Math.floor(h), f = h - k;
    const a = w.get(k) ?? w.get(0), b = w.get(k + 1) ?? a;
    return a + (b - a) * f - 0.05;
  };
})();
// The funnel's forward part (its forward leg and the front of its trunk) is
// narrower than the funnel at its broadest: the casing forward of it is as
// broad as that, so its sides run on from the funnel's own.
const FRONT_HALF = (() => {
  const w = new Map();
  for (let i = 0; i < funnel.P.length; i += 3) {
    if (funnel.P[i + 2] < FUNNEL.z + 5) continue;
    const k = Math.round(funnel.P[i + 1] - FUNNEL.y);
    w.set(k, Math.max(w.get(k) || 0, Math.abs(funnel.P[i])));
  }
  return (y) => {
    const h = Math.max(0, y - FUNNEL.y), k = Math.floor(h), f = h - k;
    const a = w.get(k) ?? w.get(0), b = w.get(k + 1) ?? a;
    return a + (b - a) * f - 0.1;
  };
})();
/** A fairing from `za` to `zb` along her, its roof `roof(z)` high, from her deck up: its roof and its two sides, in points shared along each so it shades smooth. { P, T, out }: its points, its faces, and which way each face looks out. */
function fairing(za, zb, roof, n = 40, m = 10, k = 12, crown = 0, HALF = FUNNEL_HALF) {
  const P = [], T = [];
  const pt = (x, y, z) => { P.push(x, y, z); return P.length / 3 - 1; };
  const zs = Array.from({ length: n + 1 }, (_, i) => za + ((zb - za) * i) / n);
  // Its roof, across her from side to side.
  // Rounded over from side to side, `crown` metres higher in its middle
  // than at its sides (never more than a third of its height there).
  const rise = (z) => Math.min(crown, (roof(z) - FUNNEL.y) / 3);
  const top = zs.map((z) => {
    const y = roof(z), h = HALF(y - rise(z)), c = rise(z);
    return Array.from({ length: k + 1 }, (_, j) => { const t = -1 + (2 * j) / k; return pt(h * t, y - c + c * Math.sqrt(1 - t * t), z); });
  });
  for (let i = 0; i < n; i++) for (let j = 0; j < k; j++) T.push([top[i][j], top[i + 1][j], top[i + 1][j + 1], top[i][j + 1], [0, 1, 0]]);
  // Its sides, her deck to its roof.
  for (const sg of [1, -1]) {
    const side = zs.map((z) => { const yt = roof(z) - rise(z); return Array.from({ length: m + 1 }, (_, j) => { const y = FUNNEL.y - 0.05 + ((yt - FUNNEL.y + 0.05) * j) / m; return pt(sg * HALF(y), y, z); }); });
    for (let i = 0; i < n; i++) for (let j = 0; j < m; j++) T.push([side[i][j], side[i + 1][j], side[i + 1][j + 1], side[i][j + 1], [sg, 0, 0]]);
  }
  return { P, T };
}
const fairings = [
  fairing(FAIRING.fwd.z0, FAIRING.fwd.z1, () => FAIRING.fwd.y0, 16, 12, 12, 0.6, FRONT_HALF),
];
const AFT_CASING = { x: 1.3, y: [FUNNEL.y + 10.0, FUNNEL.y + 13.45], z: [FUNNEL.z - 7.22, FUNNEL.z - 6.7] };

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
    // The Owari's funnel, and the casing up its back.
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
    // The wedge closing the back of its sloped after leg (SLANT), seen from
    // both sides: from outside and from under the funnel's arch.
    for (const { q, out } of backPlate) { quad(q, out); quad(q, out.map((v) => -v)); }
    for (const q of legPlate) quad(q.map(([x, y]) => [x, y, LEG_FACE.z + 0.01]), [0, 0, 1]);
    // The fairings carrying her funnel down into her (FAIRING).
    for (const f of fairings) {
      const o = m.P.length / 3;
      for (let i = 0; i < f.P.length; i += 3) addV(f.P[i], f.P[i + 1], f.P[i + 2]);
      for (const [a, b, c, d, out] of f.T) {
        const A = [a, b, c].map((v) => [f.P[v * 3], f.P[v * 3 + 1], f.P[v * 3 + 2]]);
        let u = [0, 1, 2].map((q) => A[1][q] - A[0][q]), w = [0, 1, 2].map((q) => A[2][q] - A[0][q]);
        let nrm = [u[1] * w[2] - u[2] * w[1], u[2] * w[0] - u[0] * w[2], u[0] * w[1] - u[1] * w[0]];
        if (Math.hypot(...nrm) < 1e-9) { const D = [f.P[d * 3], f.P[d * 3 + 1], f.P[d * 3 + 2]]; u = [0, 1, 2].map((q) => A[2][q] - A[0][q]); w = [0, 1, 2].map((q) => D[q] - A[0][q]); nrm = [u[1] * w[2] - u[2] * w[1], u[2] * w[0] - u[0] * w[2], u[0] * w[1] - u[1] * w[0]]; }
        const fl = nrm[0] * out[0] + nrm[1] * out[1] + nrm[2] * out[2] < 0;
        if (fl) { face(o + a, o + c, o + b); face(o + a, o + d, o + c); } else { face(o + a, o + b, o + c); face(o + a, o + c, o + d); }
      }
    }
    const { x: h, y: [y0, y1], z: [zb, zf] } = AFT_CASING;
    quad([[-h, y0, zb], [h, y0, zb], [h, y1, zb], [-h, y1, zb]], [0, 0, -1]);
    for (const sg of [1, -1]) quad([[sg * h, y0, zb], [sg * h, y0, zf], [sg * h, y1, zf], [sg * h, y1, zb]], [sg, 0, 0]);
    quad([[-h, y1, zb], [h, y1, zb], [h, y1, zf], [-h, y1, zf]], [0, 1, 0]);
    quad([[-h, y0, zb], [h, y0, zb], [h, y0, zf], [-h, y0, zf]], [0, -1, 0]);
    console.log(`the Owari's funnel: ${funnel.T.length / 3} faces on her, at ${FUNNEL.z.toFixed(2)}`);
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

if (process.argv[1] && process.argv[1].endsWith('prepare-yumihari-hull.mjs')) {
  await prepare({
    name: 'Yumihari', script: 'build/prepare-yumihari-hull.mjs',
    src: SRC,
    out: 'client/js/render/yumihariHull.data.js',
    credit: '"IJN Kongo" by oiopu (https://skfb.ly/o88Sz), CC BY 4.0; her bridge off "Japanese Battlecruiser Amagi" by MPonceE (https://skfb.ly/6Utus), CC BY 4.0; her funnel off the owner\'s Kii-class battleship Owari model',
    what: 'The Kongo\'s model, her superstructure off, lengthened and widened, her turrets grown for 41 cm, No.3 moved aft, the Amagi\'s bridge and the Owari\'s funnel on her',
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
}
