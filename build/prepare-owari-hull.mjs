// IJN Owari: the Ise made over -- off the same model of her sister ("Japanese
// Battleship Hyuga" by kriss50, https://skfb.ly/ptuAM, CC BY 4.0), cut as
// build/ise-config.mjs cuts the Ise, with:
//
//   - her funnel, its platform, her boats, their chocks and davits, the boat
//     crane and the twin 25 mm about the funnel taken off her;
//   - the trunked funnel of the owner's Owari model (build/owari-funnel.mjs)
//     stood in its place, on a casing carried up to its feet from her deck;
//   - a twin 12.7 cm each side abreast her mainmast, the Ise's own mounting;
//   - twelve triple 25 mm, six a side: abreast No.5, either side of her
//     funnel over her battery, and either side of No.1. The triple the
//     Hyuga carries (krissShip draws the Satsuma's on it).
//
// Her twin 41 cm are the Ise's turrets as they are (shared/ships.js arms
// them); her radar is build/prepare-owari-radar.mjs's.
//
//   node build/prepare-owari-hull.mjs
import { readFileSync, writeFileSync } from 'node:fs';
import path from 'node:path';
import { prepare, ROOT } from './kriss-hull.mjs';
import { iseConfig } from './ise-config.mjs';
import { owariFunnel } from './owari-funnel.mjs';
import { plantGuns } from './borrow-guns.mjs';

const OUT = 'client/js/render/owariHull.data.js';
/** Where her funnel stands: the middle of it, along her, and the foot of its legs. */
const FUNNEL = { z: 5, y: 12.45 };
/** The deck her funnel's casing stands on, under its feet. */
const CASING_FOOT = 7.0;
/** The model's pieces her funnel, its casing and their faces are drawn as: her superstructure's. */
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
  return false;
}

/** The outline round a set of points [x, z], anticlockwise seen from above. */
function outline(pts) {
  const p = [...pts].sort((a, b) => a[0] - b[0] || a[1] - b[1]);
  const cross = (o, a, b) => (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0]);
  const lo = [], hi = [];
  for (const q of p) { while (lo.length > 1 && cross(lo[lo.length - 2], lo[lo.length - 1], q) <= 0) lo.pop(); lo.push(q); }
  for (const q of p.reverse()) { while (hi.length > 1 && cross(hi[hi.length - 2], hi[hi.length - 1], q) <= 0) hi.pop(); hi.push(q); }
  return lo.slice(0, -1).concat(hi.slice(0, -1));
}

const funnel = await owariFunnel({ z: FUNNEL.z, y: FUNNEL.y });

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
  // Her new funnel and its casing, her superstructure's.
  const addV = (x, y, z) => {
    m.P.push(x, y, z); m.N.push(0, 1, 0); m.NS.push(NaN, NaN, NaN); m.UV.push(0, 0);
    return m.P.length / 3 - 1;
  };
  const face = (a, b, c) => { T.push(a, b, c); G.push(G0); L.push(SUPER); M.push(M0); };
  const base = m.P.length / 3;
  for (let i = 0; i < funnel.P.length; i += 3) addV(funnel.P[i], funnel.P[i + 1], funnel.P[i + 2]);
  for (let t = 0; t < funnel.T.length; t += 3) face(base + funnel.T[t], base + funnel.T[t + 1], base + funnel.T[t + 2]);
  // The casing: round the feet of its legs, from her deck up into them.
  const feet = [];
  for (let i = 0; i < funnel.P.length; i += 3) if (funnel.P[i + 1] < FUNNEL.y + 0.15) feet.push([funnel.P[i], funnel.P[i + 2]]);
  const ring = outline(feet).map(([x, z]) => [x * 0.99, z]);
  const top = FUNNEL.y + 0.05;
  const lo = ring.map(([x, z]) => addV(x, CASING_FOOT, z)), hi = ring.map(([x, z]) => addV(x, top, z));
  for (let k = 0; k < ring.length; k++) {
    const k1 = (k + 1) % ring.length;
    // Outward: the ring runs anticlockwise seen from above (x right, z up the page).
    face(lo[k], hi[k], hi[k1]); face(lo[k], hi[k1], lo[k1]);
  }
  const mid = addV(ring.reduce((s, p) => s + p[0], 0) / ring.length, top, ring.reduce((s, p) => s + p[1], 0) / ring.length);
  for (let k = 0; k < ring.length; k++) face(mid, hi[(k + 1) % ring.length], hi[k]);
  console.log(`the Owari: ${gone} faces of the Ise's funnel and boats off, ${funnel.T.length / 3} of her funnel and ${ring.length * 3} of its casing on`);
  m.T = T; m.G = G; m.L = L; m.M = M;
}

const ise = iseConfig();
await prepare({
  ...ise,
  name: 'Owari', script: 'build/prepare-owari-hull.mjs', out: OUT,
  credit: `${ise.credit}; her funnel off "Kii-class battleship Owari", the owner's model`,
  reshape,
  kinds: {
    ...ise.kinds,
    aa2: { ...ise.kinds.aa2, auto: { ...ise.kinds.aa2.auto, nodes: ise.kinds.aa2.auto.nodes.filter((n) => !FUNNEL_TWINS.includes(n)) } },
  },
});

// Her added guns, the same each side: port +x, trained out on her beam.
const pair = (x, z) => [[x, z, Math.PI / 2], [-x, z, -Math.PI / 2]];
/** Her triple 25 mm over her battery, on the deck ise.js carries out over it (iseLines CASEMATES), not the model's trench under it. */
const OVER_BATTERY = { y: 7.0, z: [3, 16] };
await plantGuns(OUT, {
  ha2: { from: ['ise', 'ha'], at: pair(10.5, -43), r: 0.8 },
  aa: { from: ['hyuga', 'aa'], at: [
    ...pair(11.0, -52.5), ...pair(11.0, -48.6),
    ...pair(11.6, 5.0), ...pair(11.6, 9.7), ...pair(11.6, 14.0),
    ...pair(6.0, 67.5),
  ], r: 0.6 },
});
{
  const file = path.join(ROOT, OUT);
  let src = readFileSync(file, 'utf8');
  const MOUNTS = JSON.parse(src.match(/^export const MOUNTS = (.*);$/m)[1]);
  const GUNS = JSON.parse(src.match(/^export const GUNS = (.*);$/m)[1]);
  for (const kind of ['aa', 'ha2']) {
    for (const s of MOUNTS[kind]) {
      if (kind === 'aa' && s.z >= OVER_BATTERY.z[0] && s.z <= OVER_BATTERY.z[1]) s.y = OVER_BATTERY.y;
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
