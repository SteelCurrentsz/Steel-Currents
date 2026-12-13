// IJN Owari: the Ise made over -- off the same model of her sister ("Japanese
// Battleship Hyuga" by kriss50, https://skfb.ly/ptuAM, CC BY 4.0), cut as
// build/ise-config.mjs cuts the Ise, with:
//
//   - her funnel, its platform, her boats, their chocks and davits, the boat
//     crane and the twin 25 mm about the funnel taken off her;
//   - the trunked funnel of the owner's Owari model (build/owari-funnel.mjs,
//     the holes its cut leaves closed, and a plated casing up its back
//     over the patches) stood in its place on a plain deckhouse (BASE)
//     whose sides slant in from the boat deck's to its after leg, in place
//     of the boat deck's after end and the Ise's slanted plates;
//   - forward of it, against its forward leg, the Owari model's deckhouse
//     with its two 25 mm tubs, between her funnel and her pagoda;
//   - a round barbette under No.2, which the model leaves open under the
//     forward half of its turret (BARBETTE2);
//   - four more twin 12.7 cm, the Ise's own mounting: one a side abreast her
//     mainmast, and one a side on her upper deck outside her funnel's
//     deckhouse;
//   - twenty-four triple 25 mm, twelve a side: abreast No.5, either side of
//     her funnel over her battery, on her forecastle well forward of No.1,
//     one in each tub of that deckhouse, three on her boat deck either side
//     of it, one before her pagoda and one abreast No.2's deckhouse. The
//     triple the Hyuga carries (krissShip draws the Satsuma's on it).
//
// Her twin 41 cm are the Ise's turrets as they are (shared/ships.js arms
// them); her radar is build/prepare-owari-radar.mjs's.
//
//   node build/prepare-owari-hull.mjs
import { readFileSync, writeFileSync } from 'node:fs';
import path from 'node:path';
import { prepare, ROOT } from './kriss-hull.mjs';
import { iseConfig } from './ise-config.mjs';
import { owariFunnel, owariTower, tubSeat } from './owari-funnel.mjs';
import { plantGuns } from './borrow-guns.mjs';

const OUT = 'client/js/render/owariHull.data.js';
/**
 * Where her funnel stands: the middle of it, along her, and the foot of its
 * legs -- on the Ise's boat deck, 9.5 m up, as the Kii's stand on her
 * deckhouse. The deckhouse forward of it stands on the same deck.
 */
const FUNNEL = { z: 5, y: 9.5 };
/**
 * The deckhouse her funnel stands on, in place of the Ise's boat deck's
 * after end and the slanted plates about her old funnel's foot: a plain
 * house from her upper deck (`deck`) to the boat deck's height (`top`), from
 * her funnel's after face (`z0`) forward to where the Ise's boat deck runs
 * whole (`z1`), so that both her funnel's legs stand on it. Its sides slant
 * in from the boat deck's (`half` each side, at `z1`) to no broader than her
 * funnel's after leg (`aft`, at `z0`), and her upper deck runs on outside
 * them, room for a twin 12.7 cm each side (AFT_TWINS).
 */
const BASE = { z0: -3.84, z1: 10.45, aft: 4.25, half: 8.9, deck: 7.1, top: 9.54 };
/** Its half breadth `z` metres along her. */
const baseHalf = (z) => BASE.aft + ((BASE.half - BASE.aft) * (Math.min(BASE.z1, Math.max(BASE.z0, z)) - BASE.z0)) / (BASE.z1 - BASE.z0);
/**
 * No.2's barbette: the model stands her turret on a plate with nothing under
 * the forward half of it -- open down to her forecastle deck, four metres --
 * and the rest of it on a narrowing skirt. A round barbette under it, from
 * her forecastle deck (`y[0]`) to just under the plate (`y[1]`), on the
 * plate's own circle (`c`, `r`, a hand inside its edge), roofed over at the
 * top where the plate is missing. Her turret turns on its middle, abaft the
 * plate's (MOUNTS main, z 46.6), within it.
 */
const BARBETTE2 = { c: [0, 47.75], r: 4.7, y: [7.3, 11.15], n: 64 };
/**
 * A plated casing up the back of her funnel's trunk, under its cap's rim:
 * where the Owari model's boat crane heel and stays stood on it, which are
 * cut away (owari-funnel.mjs) and leave its plating patched there. Its
 * half breadth, its foot and head, and its back and face along her.
 */
const AFT_CASING = { x: 1.3, y: [19.5, 22.95], z: [-2.22, -1.7] };
/** The model's pieces her funnel, the deckhouse and their faces are drawn as: her superstructure's. */
const SUPER = 241;

/** The Ise's twin 25 mm about her funnel, which go with it. */
const FUNNEL_TWINS = [151, 155, 161, 169];
/** The turrets' pieces, kept whatever stands round them. */
const TURRETS = [173, 177];

/**
 * Whether a face of the Ise, its middle at (x, y, z), of the model's piece
 * `l`, its longest side `e` metres, goes: her funnel and what stands about it.
 */
function goes(x, y, z, l, e) {
  // Her boats, their gear and the funnel's platform, wherever they are.
  if ([85, 107, 49, 47, 79, 75, 15, 37].includes(l)) return true;
  // Her funnel and all that stands over her boat deck about it, short of her
  // pagoda and No.3.
  if (z > -6.4 && z < (y > 14 ? 20.4 : 21.2) && Math.abs(x) < 8.3 && y > 12.55 && !TURRETS.includes(l)) return true;
  // The boats' chocks and davits, and the boats on her deck.
  if ([105, 71, 199].includes(l) && z > -6 && z < 21.2) return true;
  // The boat deck's small fittings forward of her funnel.
  if (l === SUPER && z > 8 && z < 21.2 && Math.abs(x) < 8.3 && y > 10.65 && e < 1.5) return true;
  // The boat crane, its post and the posts and chocks about her funnel.
  if (l === 235 && z > -6 && z < 21.2 && Math.abs(x) < 9 && y > 8.5 && y < 18.5) return true;
  // The stump of the Ise's funnel's uptakes on her boat deck, which stood
  // inside her funnel's foot and shows through the new one's arch, and the
  // ladder up it.
  if (z > -2.6 && z < 10.6 && Math.abs(x) < 2.3 && y > 9.6 && y < 12.6 && !TURRETS.includes(l)) return true;
  // The boat deck's after end and all that stood on it or slanted down from
  // it, where the deckhouse her funnel stands on goes (BASE).
  if (z > BASE.z0 - 0.06 && z < 10.15 && Math.abs(x) < BASE.half + 0.15 && y > 7.25 && y < 13.3 && !TURRETS.includes(l)) return true;
  // And the foot of the slanted plate down its starboard after corner,
  // left standing forward of it.
  if (l === SUPER && z > 9.4 && z < 14.1 && Math.abs(x) > 6.8 && Math.abs(x) < 8.8 && y > 9.6 && y < 11.1) return true;
  // The small fittings on her boat deck where her triple 25 mm stand
  // either side of the deckhouse forward of her funnel.
  if (z > 12.5 && z < 20.5 && Math.abs(x) > 4.7 && Math.abs(x) < 8.75 && y > 9.58 && y < 11 && e < 2 && !TURRETS.includes(l)) return true;
  // The small fittings on her boat deck where the deckhouse forward of her
  // funnel stands: not her pagoda's legs (235) or its long members.
  if (z > 13.6 && z < 22.0 && Math.abs(x) < 4.6 && y > 9.65 && y < 18 && l !== 235 && e < 3 && !TURRETS.includes(l)) return true;
  return false;
}

const funnel = await owariFunnel({ z: FUNNEL.z, y: FUNNEL.y });
const tower = await owariTower({ z: FUNNEL.z, y: FUNNEL.y });
// The feet of her funnel's legs and of the deckhouse forward of it set down a
// hand into the deck they stand on, so that nothing stands clear of it.
for (const piece of [funnel, tower]) {
  for (let i = 0; i < piece.P.length; i += 3) if (piece.P[i + 1] < FUNNEL.y + 0.2) piece.P[i + 1] = FUNNEL.y - 0.05;
}

function reshape(m) {
  // Take off what goes.
  const T = [], G = [], L = [], M = [];
  let gone = 0, G0 = 0, M0 = -1;
  for (let t = 0; t < m.T.length / 3; t++) {
    const v = [m.T[t * 3] * 3, m.T[t * 3 + 1] * 3, m.T[t * 3 + 2] * 3];
    const x = (m.P[v[0]] + m.P[v[1]] + m.P[v[2]]) / 3, y = (m.P[v[0] + 1] + m.P[v[1] + 1] + m.P[v[2] + 1]) / 3, z = (m.P[v[0] + 2] + m.P[v[1] + 2] + m.P[v[2] + 2]) / 3;
    let e = 0;
    for (let k = 0; k < 3; k++) {
      const a = v[k], b = v[(k + 1) % 3];
      e = Math.max(e, Math.hypot(m.P[a] - m.P[b], m.P[a + 1] - m.P[b + 1], m.P[a + 2] - m.P[b + 2]));
    }
    if (m.L[t] === SUPER && M0 < 0) { G0 = m.G[t]; M0 = m.M[t]; }
    if (goes(x, y, z, m.L[t], e)) { gone++; continue; }
    T.push(m.T[t * 3], m.T[t * 3 + 1], m.T[t * 3 + 2]); G.push(m.G[t]); L.push(m.L[t]); M.push(m.M[t]);
  }
  // Her new funnel and the deckhouse forward of it, her superstructure's.
  const addV = (x, y, z) => {
    m.P.push(x, y, z); m.N.push(0, 1, 0); m.NS.push(NaN, NaN, NaN); m.UV.push(0, 0);
    return m.P.length / 3 - 1;
  };
  const face = (a, b, c) => { T.push(a, b, c); G.push(G0); L.push(SUPER); M.push(M0); };
  const base = m.P.length / 3;
  for (let i = 0; i < funnel.P.length; i += 3) addV(funnel.P[i], funnel.P[i + 1], funnel.P[i + 2]);
  for (let t = 0; t < funnel.T.length; t += 3) face(base + funnel.T[t], base + funnel.T[t + 1], base + funnel.T[t + 2]);
  const base2 = m.P.length / 3;
  for (let i = 0; i < tower.P.length; i += 3) addV(tower.P[i], tower.P[i + 1], tower.P[i + 2]);
  for (let t = 0; t < tower.T.length; t += 3) face(base2 + tower.T[t], base2 + tower.T[t + 1], base2 + tower.T[t + 2]);
  // The deckhouse her funnel stands on (BASE): its sides, its after end and
  // its top, each a flat plate of her superstructure's.
  const quad = (q, out) => {
      const [a, b, c] = q.map((p) => addV(...p)), d = addV(...q[3]);
      const u = [0, 1, 2].map((k) => q[1][k] - q[0][k]), w = [0, 1, 2].map((k) => q[2][k] - q[0][k]);
      const n = [u[1] * w[2] - u[2] * w[1], u[2] * w[0] - u[0] * w[2], u[0] * w[1] - u[1] * w[0]];
      if (n[0] * out[0] + n[1] * out[1] + n[2] * out[2] > 0) { face(a, b, c); face(a, c, d); } else { face(a, c, b); face(a, d, c); }
  };
  {
    const { z0, z1, aft: a, half: h, deck, top } = BASE;
    for (const s of [1, -1]) quad([[s * a, deck, z0], [s * h, deck, z1], [s * h, top, z1], [s * a, top, z0]], [s * (z1 - z0), 0, -(h - a)]);
    quad([[-a, deck, z0], [a, deck, z0], [a, top, z0], [-a, top, z0]], [0, 0, -1]);
    quad([[-a, top, z0], [a, top, z0], [h, top, z1], [-h, top, z1]], [0, 1, 0]);
  }
  // The casing up the back of her funnel (AFT_CASING).
  {
    const { x: h, y: [y0, y1], z: [zb, zf] } = AFT_CASING;
    quad([[-h, y0, zb], [h, y0, zb], [h, y1, zb], [-h, y1, zb]], [0, 0, -1]);
    for (const s of [1, -1]) quad([[s * h, y0, zb], [s * h, y0, zf], [s * h, y1, zf], [s * h, y1, zb]], [s, 0, 0]);
    quad([[-h, y1, zb], [h, y1, zb], [h, y1, zf], [-h, y1, zf]], [0, 1, 0]);
    quad([[-h, y0, zb], [h, y0, zb], [h, y0, zf], [-h, y0, zf]], [0, -1, 0]);
  }
  // No.2's barbette (BARBETTE2).
  {
    const { c, r, y: [y0, y1], n } = BARBETTE2;
    const at = (k, h) => { const a = (2 * Math.PI * k) / n; return [c[0] + r * Math.sin(a), h, c[1] + r * Math.cos(a)]; };
    for (let k = 0; k < n; k++) {
      const a = (2 * Math.PI * (k + 0.5)) / n;
      quad([at(k, y0), at(k + 1, y0), at(k + 1, y1), at(k, y1)], [Math.sin(a), 0, Math.cos(a)]);
    }
    const mid = addV(c[0], y1, c[1]), ring = Array.from({ length: n }, (_, k) => addV(...at(k, y1)));
    for (let k = 0; k < n; k++) face(mid, ring[k], ring[(k + 1) % n]);
  }
  console.log(`the Owari: ${gone} faces of the Ise's funnel and boats off, ${funnel.T.length / 3} of her funnel and ${tower.T.length / 3} of the deckhouse forward of it on`);
  m.T = T; m.G = G; m.L = L; m.M = M;
}

const ise = iseConfig();
await prepare({
  ...ise,
  name: 'Owari', script: 'build/prepare-owari-hull.mjs', out: OUT,
  credit: `${ise.credit}; her funnel off "Kii-class battleship Owari", the owner's model`,
  // The blast bags and the sleeves round the bores go up with the barrels
  // (kriss-hull `bagsUp`).
  bagsUp: true, // every gun kind
  reshape,
  // A slot through her abaft the funnel, sky seen through it from either
  // beam, plated across on her centreline (kriss-hull `plates`).
  plates: [{ x: 0, y: [7.9, 9.7], z: [-5.4, -3.8] }],
  kinds: {
    ...ise.kinds,
    aa2: { ...ise.kinds.aa2, auto: { ...ise.kinds.aa2.auto, nodes: ise.kinds.aa2.auto.nodes.filter((n) => !FUNNEL_TWINS.includes(n)) } },
  },
});

// Her added guns, the same each side: port +x, trained out on her beam.
const pair = (x, z) => [[x, z, Math.PI / 2], [-x, z, -Math.PI / 2]];
/** The tubs on the deckhouse forward of her funnel, a triple 25 mm in each. */
const TUB = tubSeat({ z: FUNNEL.z, y: FUNNEL.y });
/** The two triple 25 mm a side on her boat deck either side of that deckhouse, on its plating (BASE.top). */
const BOAT_DECK = { x: 6.3, z: [10.8, 14.5, 18.5] };
/** Her twin 12.7 cm abreast her funnel's after leg, on her upper deck outside the deckhouse it stands on. */
const AFT_TWINS = { x: 8.0, z: -1.0 };
/** Her triple 25 mm forward of her funnel: on the deck before her pagoda, and on her upper deck abreast No.2's deckhouse (clear of No.1's guns). */
const FORWARD = [[8.5, 30.5], [9.2, 45.0]];
/** Her triple 25 mm over her battery, on the deck ise.js carries out over it (iseLines CASEMATES), not the model's trench under it. */
const OVER_BATTERY = { y: 7.0, z: [3, 16] };
await plantGuns(OUT, {
  ha2: { from: ['ise', 'ha'], at: [...pair(10.5, -43), ...pair(AFT_TWINS.x, AFT_TWINS.z)], r: 0.8 },
  aa: { from: ['hyuga', 'aa'], at: [
    ...pair(11.0, -52.5), ...pair(11.0, -48.6),
    ...pair(11.6, 5.0), ...pair(11.6, 9.7), ...pair(11.6, 14.0),
    ...pair(5.0, 76.5),
    ...pair(TUB.x, TUB.z),
    ...BOAT_DECK.z.flatMap((z) => pair(BOAT_DECK.x, z)),
    ...FORWARD.flatMap(([x, z]) => pair(x, z)),
  ], r: 0.6 },
});
{
  const file = path.join(ROOT, OUT);
  let src = readFileSync(file, 'utf8');
  const MOUNTS = JSON.parse(src.match(/^export const MOUNTS = (.*);$/m)[1]);
  const GUNS = JSON.parse(src.match(/^export const GUNS = (.*);$/m)[1]);
  for (const kind of ['aa', 'ha2']) {
    for (const s of MOUNTS[kind]) {
      if (kind === 'aa' && Math.abs(Math.abs(s.x) - TUB.x) < 0.01 && s.z === TUB.z) s.y = TUB.y;
      else if (kind === 'aa' && Math.abs(Math.abs(s.x) - BOAT_DECK.x) < 0.01 && BOAT_DECK.z.includes(s.z)) s.y = BASE.top;
      else if (kind === 'aa' && Math.abs(s.x) > 10 && s.z >= OVER_BATTERY.z[0] && s.z <= OVER_BATTERY.z[1]) s.y = OVER_BATTERY.y;
    }
    // Each the same height as its fellow on her other side: the higher of the two.
    for (const s of MOUNTS[kind]) {
      const t = MOUNTS[kind].find((u) => u.x === -s.x && u.z === s.z);
      if (t) s.y = t.y = Math.max(s.y, t.y);
    }
    for (const s of MOUNTS[kind]) s.my = +(s.y + GUNS[kind].trunnion[1]).toFixed(2);
  }
  src = src.replace(/^export const MOUNTS = .*;$/m, () => `export const MOUNTS = ${JSON.stringify(MOUNTS)};`);
  writeFileSync(file, src);
}
