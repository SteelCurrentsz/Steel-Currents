// Turn the owner's aerial bomb model (assets/models/AerialBomb-balanced-
// compressed.glb) into what client/js/render/bombModel.data.js ships: the bomb
// every dive bomber, bomb-carrying seaplane and bomber hangs and drops -- all
// but the atomic bomb, which keeps its own.
//
//   npm i --no-save meshoptimizer@0.22 sharp draco3d   (see build/sculpt-source.mjs)
//   SCULPT_TOOLS=<that node_modules> node build/prepare-bomb.mjs
//
// The model is a finned bomb lying nose to +X, Y up, sitting on a display
// stand: two legs on a foot bar, a cradle under its belly and a loop of tube
// round its nose, all in one welded skin with the bomb. The stand is all
// below the bomb's axis and forward of its tail, so it is cut off by keeping
// the tail whole and, forward of it, the bomb's upper half, turned over again
// for its belly (see below). Then it is
// decimated from a million triangles to a few hundred, turned nose first
// along +Z, centred on its middle and brought to a metre long.
//
// Writes client/js/render/bombModel.data.js, which is committed, so a fresh
// clone runs without this script.
import { writeFileSync } from 'node:fs';
import path from 'node:path';
import { ROOT, readCompressed, simplifier, decimate } from './sculpt-source.mjs';
import { subMesh } from './sculpt-parts.mjs';

const SRC = process.argv[2] || path.join(ROOT, 'assets/models/AerialBomb-balanced-compressed.glb');
const OUT = path.join(ROOT, 'client/js/render/bombModel.data.js');

// ---- where things are in the model, in its own units ------------------------
/** The bomb's axis: along X at this height, on z = 0. */
const AXIS_Y = 0.1625;
/** Its tail (the end of the fin box) and the tip of its nose fuse. */
const TAIL = -0.954;
const NOSE = 0.857;
/** Nothing of its body is further off its axis than this: what is, is its lug. */
const BODY_R = 0.229;
/** Aft of this there is no stand: the fins and the tail are kept whole. */
const STAND_AFT = -0.27;
/** How many triangles to keep, of the million. */
const TRIS = +(process.env.BOMB_TRIS || 700);

const raw = await readCompressed(SRC);
console.log(`${path.basename(SRC)}: ${raw.T.length / 3} triangles`);
const { P, T } = raw;

// The tail, fins and all, has nothing of the stand near it and is kept whole.
// Forward of it the bomb is round, and the stand is all under its axis: its
// cradle is welded into its belly and leaves holes there when it is cut
// away. So forward of the tail only the upper half is kept -- the lug on its
// back with it -- and the belly is that half turned over.
const centre = (t) => {
  let x = 0, y = 0, z = 0;
  for (let k = 0; k < 3; k++) {
    const v = T[t * 3 + k];
    x += P[v * 3] / 3; y += P[v * 3 + 1] / 3; z += P[v * 3 + 2] / 3;
  }
  return [x, y, z];
};
const tail = subMesh(raw, (t) => {
  const [x, y] = centre(t);
  // Aft of the stand, and nothing of its foot bar, which is lower than any fin.
  return x >= TAIL - 0.01 && x < STAND_AFT && y > AXIS_Y - 0.3;
});
const upper = subMesh(raw, (t) => {
  const [x, y] = centre(t);
  return x >= STAND_AFT && x <= NOSE + 0.01 && y >= AXIS_Y;
});
// The points on the cut, on the axis's plane exactly, so the two halves meet.
for (let i = 1; i < upper.P.length; i += 3) if (upper.P[i] < AXIS_Y + 0.004) upper.P[i] = AXIS_Y;
// Turned over without the lug, which is on its back and not its belly: all
// of the upper half that stands further off the axis than its body does.
const hull = subMesh(upper, (t) => {
  let y = 0, z = 0;
  for (let k = 0; k < 3; k++) {
    const v = upper.T[t * 3 + k];
    y += upper.P[v * 3 + 1] / 3; z += upper.P[v * 3 + 2] / 3;
  }
  return Math.hypot(y - AXIS_Y, z) < BODY_R;
});
const lower = {
  P: hull.P.map((v, i) => (i % 3 === 1 ? 2 * AXIS_Y - v : v)),
  N: hull.N.map((v, i) => (i % 3 === 1 ? -v : v)),
  // Turned over, so wound the other way to face out.
  T: hull.T.map((v, i) => hull.T[i - (i % 3) + [0, 2, 1][i % 3]]),
};
// One skin: the three welded where their points coincide.
const bomb = { P: [], N: [], T: [] };
const at = new Map();
for (const m of [tail, upper, lower]) {
  const map = [];
  for (let i = 0; i < m.P.length / 3; i++) {
    const key = `${Math.round(m.P[i * 3] * 2e4)},${Math.round(m.P[i * 3 + 1] * 2e4)},${Math.round(m.P[i * 3 + 2] * 2e4)}`;
    let w = at.get(key);
    if (w === undefined) {
      w = bomb.P.length / 3;
      at.set(key, w);
      bomb.P.push(m.P[i * 3], m.P[i * 3 + 1], m.P[i * 3 + 2]);
      bomb.N.push(m.N[i * 3], m.N[i * 3 + 1], m.N[i * 3 + 2]);
    }
    map.push(w);
  }
  for (const v of m.T) bomb.T.push(map[v]);
}
console.log(`the bomb off its stand: ${bomb.T.length / 3} triangles`);

const S = await simplifier();
const low = decimate(S, bomb, TRIS / (bomb.T.length / 3), 0.01);

// Nose first along +Z, Y up, centred on its middle, a metre long: model +X is
// game +Z, model +Z is game -X.
const L = NOSE - TAIL;
const MID = (NOSE + TAIL) / 2;
const pos = [];
const nrm = [];
for (let i = 0; i < low.P.length; i += 3) {
  pos.push(-low.P[i + 2] / L, (low.P[i + 1] - AXIS_Y) / L, (low.P[i] - MID) / L);
  const nx = -low.N[i + 2], ny = low.N[i + 1], nz = low.N[i];
  const n = Math.hypot(nx, ny, nz) || 1;
  nrm.push(nx / n, ny / n, nz / n);
}
let rBody = 0, rAll = 0;
for (let i = 0; i < pos.length; i += 3) {
  const r = Math.hypot(pos[i], pos[i + 1]);
  rAll = Math.max(rAll, r);
  if (pos[i + 2] > 0) rBody = Math.max(rBody, r);
}
console.log(`${low.T.length / 3} triangles; body radius ${rBody.toFixed(3)}, fins out to ${rAll.toFixed(3)} (a metre long)`);
const round = (a, d) => a.map((v) => +v.toFixed(d));
writeFileSync(OUT, '// Written by build/prepare-bomb.mjs from the owner\'s aerial bomb model\n'
  + '// (assets/models/AerialBomb-balanced-compressed.glb), off its stand: nose first\n'
  + '// along +Z, Y up, centred on its middle, a metre long. `radius` is how far out its body is, `span` its fins.\n'
  + `export const BOMB_MODEL = ${JSON.stringify({
    radius: +rBody.toFixed(4),
    span: +rAll.toFixed(4),
    position: round(pos, 4),
    normal: round(nrm, 3),
    index: low.T,
  })};\n`);
console.log(`wrote ${path.relative(ROOT, OUT)}`);
