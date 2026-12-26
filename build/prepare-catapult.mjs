// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// The catapult every ship's working catapult is drawn as, made for the game in Blender
// (build/ships/catapult.py) after the Kure Type 2 No.5: its girder with the rails, the turntable
// it trains on and the car, in metres, for client/js/render/catapultModel.js.
//
//   NOFIT=1 python build/ships/run.py catapult assets/models/IJN-Catapult-blender.glb
//   node build/brand.mjs assets/models/IJN-Catapult-blender.glb
//   node build/prepare-catapult.mjs
//
// Writes client/js/render/catapultModel.data.js, which is committed.
import { readFileSync, writeFileSync } from 'node:fs';
import path from 'node:path';
import { flatten } from './glb-flatten.mjs';
import { packPieceCompact } from './sculpt.mjs';

const ROOT = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..');
const SRC = 'assets/models/IJN-Catapult-blender.glb';
const OUT = path.join(ROOT, 'client/js/render/catapultModel.data.js');

const m = await flatten(readFileSync(path.join(ROOT, SRC)), 99);
const name = (t) => m.j.nodes[m.L[t]].name || '';
/** One node's faces, its points numbered afresh. */
function piece(re) {
  const P = [], N = [], T = [], at = new Map();
  for (let t = 0; t < m.T.length / 3; t++) {
    if (!re.test(name(t))) continue;
    for (let k = 0; k < 3; k++) {
      const v = m.T[t * 3 + k];
      if (!at.has(v)) {
        at.set(v, P.length / 3);
        for (let c = 0; c < 3; c++) { P.push(m.P[v * 3 + c]); N.push(Number.isFinite(m.NS[v * 3 + c]) ? m.NS[v * 3 + c] : 0); }
      }
      T.push(at.get(v));
    }
  }
  if (!T.length) throw new Error(`no ${re} in ${SRC}`);
  return { P, N, T };
}
const span = (p, c) => {
  let a = Infinity, b = -Infinity;
  for (let i = c; i < p.length; i += 3) { a = Math.min(a, p[i]); b = Math.max(b, p[i]); }
  return [a, b];
};
const G = piece(/^Catapult_Girder/), TT = piece(/^Catapult_Turntable/), CAR = piece(/^Catapult_Car/);
const r3 = (v) => +v.toFixed(3);
const [back, front] = span(G.P, 2), [gBottom] = span(G.P, 1), [foot] = span(TT.P, 1), [x0, x1] = span(TT.P, 0), [c0, c1] = span(CAR.P, 2);
// The bottom of the car's cradle: the highest of it within a hand of its middle line.
let seat = -Infinity;
for (let i = 0; i < CAR.P.length; i += 3) if (Math.abs(CAR.P[i]) < 0.2) seat = Math.max(seat, CAR.P[i + 1]);
const out = {
  girder: packPieceCompact(G).toString('base64'),
  turntable: packPieceCompact(TT).toString('base64'),
  car: packPieceCompact(CAR).toString('base64'),
  back: r3(back), front: r3(front), foot: r3(foot), bottom: r3(gBottom), radius: r3((x1 - x0) / 2),
  seat: r3(seat), carHalf: r3((c1 - c0) / 2),
};
console.log(`girder ${G.T.length / 3} faces ${out.back}..${out.front}; turntable ${TT.T.length / 3}, r ${out.radius}; car ${CAR.T.length / 3}, seat ${out.seat}`);
writeFileSync(OUT, '// Steel Currents: Naval Battles. This model was made for the game and is the game\'s own.\n'
  + '// Written by build/prepare-catapult.mjs from ' + SRC + ' (build/ships/catapult.py): a catapult\n'
  + '// in metres, the rails\' top at y = 0. `girder` along +Z from `back` to `front` about the\n'
  + '// turntable\'s middle; `turntable` round x = z = 0, its underside at `foot`; `car` about its own\n'
  + '// middle, a float sat in its cradle at `seat`.\n'
  + `export const CATAPULT = ${JSON.stringify(out)};\n`);
console.log(`wrote ${path.relative(ROOT, OUT)}`);
