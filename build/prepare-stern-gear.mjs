// The propellers and rudders every ship's stern is fitted with, ripped out of
// the best of the owner's own models:
//
//   node build/prepare-stern-gear.mjs            (ONLY=spade: the spade rudder alone, the rest kept)
//
//   propellers   the Type VIIC's (three broad blades and a boss with its cone)
//                and the Sovremenny's (five slim ones), each off the model
//                before any thinning (SCREWDUMP in kriss-hull.mjs);
//   rudders      the Admiral Hipper's (a cruiser's, on the centreline) and the
//                Admiral Kuznetsov's (a spade, one of a pair; hers is the game's
//                own drawing, build/ships/kuznetsov.py), off their hulls
//                as the game draws them, for ships whose models have none.
//
// Every blade of a propeller is the same blade in life, so the best one of
// each is taken, unrolled to a unit propeller (tip at 1, turning about z,
// thrusting to +z when it turns the way x runs to y) and set round its own
// boss as many times as a ship's own propellers had blades. Written to
// client/js/render/sternGearShapes.js; client/js/render/sternGear.js fits them.
import { execFileSync } from 'node:child_process';
import { mkdtempSync, readFileSync, writeFileSync, existsSync } from 'node:fs';
import { tmpdir } from 'node:os';
import path from 'node:path';

const dir = process.env.DUMPS || mkdtempSync(path.join(tmpdir(), 'screws-'));
const raw = (id) => {
  const f = path.join(dir, `${id}.json`);
  if (!existsSync(f)) {
    execFileSync('node', ['--max-old-space-size=6144', `build/prepare-${id}-hull.mjs`], { env: { ...process.env, SCREWDUMP: f }, stdio: 'inherit' });
  }
  return JSON.parse(readFileSync(f, 'utf8'));
};

/** Her axis: the point about which her blades are most nearly N alike. */
function axisOf(V, N) {
  const mid = (j) => (V.reduce((a, p) => Math.min(a, p[j]), 1e9) + V.reduce((a, p) => Math.max(a, p[j]), -1e9)) / 2;
  let c = [mid(0), mid(1)];
  const far = (q) => Math.max(...V.map((p) => Math.hypot(p[0] - q[0], p[1] - q[1])));
  const co = Math.cos((2 * Math.PI) / N), si = Math.sin((2 * Math.PI) / N);
  const err = (q) => {
    const R = far(q), O = V.filter((p) => Math.hypot(p[0] - q[0], p[1] - q[1]) > 0.4 * R);
    let e = 0;
    for (const p of O) {
      const x = p[0] - q[0], y = p[1] - q[1], X = x * co - y * si + q[0], Y = x * si + y * co + q[1];
      let b = 1e9;
      for (const w of O) { const d = (w[0] - X) ** 2 + (w[1] - Y) ** 2 + (w[2] - p[2]) ** 2; if (d < b) b = d; }
      e += Math.sqrt(b);
    }
    return e / O.length;
  };
  let st = 0.3, e = err(c);
  while (st > 0.001) {
    let moved = false;
    for (const [dx, dy] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) {
      const q = [c[0] + dx * st, c[1] + dy * st], f = err(q);
      if (f < e) { e = f; c = q; moved = true; break; }
    }
    if (!moved) st /= 2;
  }
  return c;
}

/** One blade off a whole propeller, as a unit propeller's: { P: [[x,y,z]], T: [[a,b,c]] }. */
function bladeOf({ P, T }, N, { root, sector }) {
  const V = []; for (let i = 0; i < P.length; i += 3) V.push([P[i], P[i + 1], P[i + 2]]);
  const c = axisOf(V, N), R = Math.max(...V.map((p) => Math.hypot(p[0] - c[0], p[1] - c[1])));
  let U = V.map((p) => [(p[0] - c[0]) / R, (p[1] - c[1]) / R, p[2] / R]);
  const r = (p) => Math.hypot(p[0], p[1]);
  // Joined by where they stand, so a texture seam does not part a blade.
  const ids = new Map(), at = U.map((p) => { const k = p.map((q) => Math.round(q * 2000)).join(); if (!ids.has(k)) ids.set(k, ids.size); return ids.get(k); });
  const W = []; at.forEach((k, i) => { W[k] = U[i]; });
  let F = []; for (let i = 0; i < T.length; i += 3) F.push([at[T[i]], at[T[i + 1]], at[T[i + 2]]]);
  F = F.filter((t) => t[0] !== t[1] && t[1] !== t[2] && t[0] !== t[2] && Math.max(...t.map((k) => r(W[k]))) > root * 1.04);
  // The blade standing on what is left once her boss is off.
  const par = W.map((_, i) => i), find = (a) => { while (par[a] !== a) a = par[a] = par[par[a]]; return a; };
  for (const t of F) for (let j = 0; j < 3; j++) { const a = t[j], b = t[(j + 1) % 3]; if (r(W[a]) > root * 1.02 && r(W[b]) > root * 1.02) par[find(a)] = find(b); }
  const runs = new Map();
  for (const t of F) { const o = t.find((k) => r(W[k]) > root * 1.04), k = find(o); if (!runs.has(k)) runs.set(k, []); runs.get(k).push(t); }
  const list = [...runs.values()].sort((a, b) => b.length - a.length);
  console.log(`  R ${R.toFixed(3)} m, runs of faces: ${list.slice(0, 8).map((l) => l.length).join(' ')}`);
  const mine = list[sector || 0];
  U = []; const re = new Map(); const TT = mine.map((t) => t.map((k) => { if (!re.has(k)) { re.set(k, U.length); U.push([...W[k]]); } return re.get(k); }));
  // Turned so she stands about +y, her middle at z 0, handed the right way.
  let sx = 0, sy = 0; for (const p of U) { sx += p[0]; sy += p[1]; }
  const t0 = Math.atan2(sx, sy), cs = Math.cos(t0), sn = Math.sin(t0);
  for (const p of U) { const x = p[0] * cs - p[1] * sn, y = p[0] * sn + p[1] * cs; p[0] = x; p[1] = y; }
  const zs = U.filter((p) => r(p) < root * 1.5).map((p) => p[2]); const zm = (Math.min(...zs) + Math.max(...zs)) / 2;
  let slope = 0; for (const p of U) { p[2] -= zm; if (r(p) > 0.4) slope += -p[0] * p[2]; } // theta runs x to y: -x at the top
  if (slope < 0) { for (const p of U) p[0] = -p[0]; for (const t of TT) t.reverse(); }
  // Her root carried down inside the boss, so nothing shows between them.
  for (const p of U) { const q = r(p); if (q < root * 1.06) { const k = (root * 0.62) / q; p[0] *= k; p[1] *= k; } }
  // Wound to look out: the volume she holds is positive.
  let vol = 0; for (const [a, b, d] of TT) { const A = U[a], B = U[b], C = U[d]; vol += A[0] * (B[1] * C[2] - B[2] * C[1]) - A[1] * (B[0] * C[2] - B[2] * C[0]) + A[2] * (B[0] * C[1] - B[1] * C[0]); }
  if (vol < 0) for (const t of TT) t.reverse();
  const w = Math.max(...U.map((p) => Math.abs(Math.atan2(p[0], p[1])))) * 180 / Math.PI;
  console.log(`  blade ${U.length} points ${TT.length} faces, ${(w * 2).toFixed(0)} deg across, z ${Math.min(...U.map((p) => p[2])).toFixed(2)}..${Math.max(...U.map((p) => p[2])).toFixed(2)}`);
  return { P: U, T: TT };
}

/** Her rudder: every face of a hull lying wholly in a box, about its own middle. */
async function rudderOf(id, box) {
  const { buildShipModel, loadShips } = await import('../client/js/render/ships.js');
  await loadShips([id]);
  const g = buildShipModel(id).group; g.updateMatrixWorld(true);
  const P = [], T = [], ids = new Map();
  g.traverse((o) => {
    if (!o.isMesh || o.name === 'cards' || o.userData.mergeKey === 'in') return;
    const a = o.geometry.attributes.position, I = o.geometry.index, n = I ? I.count : a.count, e = o.matrixWorld.elements;
    for (let i = 0; i < n; i += 3) {
      const t = [0, 1, 2].map((j) => { const k = I ? I.getX(i + j) : i + j, x = a.getX(k), y = a.getY(k), z = a.getZ(k); return [e[0] * x + e[4] * y + e[8] * z + e[12], e[1] * x + e[5] * y + e[9] * z + e[13], e[2] * x + e[6] * y + e[10] * z + e[14]]; });
      if (!t.every((p) => p.every((q, j) => q >= box[j][0] && q <= box[j][1]))) continue;
      const f = t.map((p) => { const k = p.map((q) => Math.round(q * 500)).join(); if (!ids.has(k)) { ids.set(k, P.length); P.push(p); } return ids.get(k); });
      if (f[0] !== f[1] && f[1] !== f[2] && f[0] !== f[2]) T.push(f);
    }
  });
  // A unit rudder: 1 deep, 1 long, its thickness in its own length; top at 0,
  // leading edge at 0, running aft (-z).
  const lo = [0, 1, 2].map((j) => Math.min(...P.map((p) => p[j]))), hi = [0, 1, 2].map((j) => Math.max(...P.map((p) => p[j])));
  const d = hi.map((h, j) => h - lo[j]), cx = (lo[0] + hi[0]) / 2;
  console.log(`${id}'s rudder: ${P.length} points ${T.length} faces, ${d.map((q) => q.toFixed(2)).join(' x ')} m`);
  return { P: P.map((p) => [(p[0] - cx) / d[2], (p[1] - hi[1]) / d[1], (p[2] - hi[2]) / d[2]]), T };
}

/** The same face twice over (the Type VIIC's screw is three copies in one place) goes once. */
function once({ P, T }) {
  const seen = new Set();
  return { P, T: T.filter((t) => { const k = [...t].sort((a, b) => a - b).join(); if (seen.has(k)) return false; seen.add(k); return true; }) };
}

/**
 * Every face cut in four and every point eased to its neighbours (Loop's
 * rule): the Type VIIC's blade is the right shape in too few faces, and close
 * to she showed every corner of it. The open root stays an open root.
 */
function smooth({ P, T }) {
  const E = new Map(), key = (a, b) => (a < b ? a * 65536 + b : b * 65536 + a);
  for (const t of T) for (let j = 0; j < 3; j++) { const k = key(t[j], t[(j + 1) % 3]); if (!E.has(k)) E.set(k, { a: t[j], b: t[(j + 1) % 3], o: [] }); E.get(k).o.push(t[(j + 2) % 3]); }
  const near = P.map(() => new Set()), rim = P.map(() => []);
  for (const e of E.values()) { near[e.a].add(e.b); near[e.b].add(e.a); if (e.o.length !== 2) { rim[e.a].push(e.b); rim[e.b].push(e.a); } }
  const Q = P.map((p, i) => {
    if (rim[i].length) return rim[i].length === 2 ? p.map((q, j) => 0.75 * q + 0.125 * (P[rim[i][0]][j] + P[rim[i][1]][j])) : [...p];
    const n = near[i].size, b = n === 3 ? 3 / 16 : 3 / (8 * n);
    return p.map((q, j) => { let s = 0; for (const k of near[i]) s += P[k][j]; return q * (1 - n * b) + b * s; });
  });
  for (const e of E.values()) {
    e.i = Q.length;
    Q.push([0, 1, 2].map((j) => (e.o.length === 2 ? 0.375 * (P[e.a][j] + P[e.b][j]) + 0.125 * (P[e.o[0]][j] + P[e.o[1]][j]) : (P[e.a][j] + P[e.b][j]) / 2)));
  }
  const at = (a, b) => E.get(key(a, b)).i, F = [];
  for (const [a, b, c] of T) { const x = at(a, b), y = at(b, c), z = at(c, a); F.push([a, x, z], [x, b, y], [z, y, c], [x, y, z]); }
  // Easing draws her tip in a hair: she is a unit propeller again after it.
  const R = Math.max(...Q.map((p) => Math.hypot(p[0], p[1])));
  for (const p of Q) { const r = Math.hypot(p[0], p[1]), k = 1 + (1 / R - 1) * Math.min(1, Math.max(0, (r - 0.25) / 0.75)); p[0] *= k; p[1] *= k; }
  return { P: Q, T: F };
}

const pack = ({ P, T }) => ({
  p: Buffer.from(Int16Array.from(P.flat().map((q) => Math.round(q * 16000))).buffer).toString('base64'),
  t: Buffer.from(Uint16Array.from(T.flat()).buffer).toString('base64'),
});
const kept = process.env.ONLY === 'spade' ? (await import('../client/js/render/sternGearShapes.js')).SHAPES : null;
const blades = () => {
  console.log('type7c'); const broad = bladeOf(raw('type7c'), 3, { root: 0.21 });
  console.log('sovremenny'); const slim = bladeOf(raw('sovremenny'), 5, { root: 0.235 });
  return { broad: pack(smooth(once(broad))), slim: pack(once(slim)) };
};
const out = {
  ...(kept || { ...blades(), rudder: pack(await rudderOf('hipper', [[-0.65, 0.65], [-5.75, -1.55], [-89.1, -83]])) }),
  spade: pack(await rudderOf('kuznetsov', [[5.9, 7.3], [-9.5, -3.29], [-134.9, -126.5]])),
};
writeFileSync('client/js/render/sternGearShapes.js', `// Written by build/prepare-stern-gear.mjs: a unit propeller's blade (the Type
// VIIC's, the Sovremenny's) and a unit rudder (the Hipper's, the Kuznetsov's).
// p: points, sixteen thousandths, 16 bit; t: faces.
export const SHAPES = ${JSON.stringify(out, null, 1)};
`);
console.log('written', JSON.stringify(out).length, 'bytes');
