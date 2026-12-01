// Turn the owner's model of an airman into what client/js/render/airman.js
// draws: the man cut at his joints into the pieces a seated pilot, a gunner
// at his guns, a bomb aimer flat on his front and a dead man are made of,
// each painted the colour of the model's own paint under it and cut down to
// what a bomber full of them can afford.
//
//   npm i --no-save meshoptimizer@0.22 sharp     (see build/sculpt-source.mjs)
//   SCULPT_TOOLS=<that node_modules> node build/prepare-airman.mjs
//
// Reads assets/models/russian_pilot-maximum-compressed.glb, as the owner
// uploaded it: "Russian pilot" (https://skfb.ly/osGUs) by Chernov-Egor, under
// Creative Commons Attribution 4.0 and credited on the game's Credits screen.
// A man in a flying suit, helmet and parachute harness, standing in an
// A-pose, facing +Z, in centimetres, with no skeleton: so he is given one
// here, the same way the infantry's soldier was (build/prepare-infantry.mjs).
//
// His arms come hanging out from his sides at the angle he was modelled
// with. They are turned down to hang straight, about his shoulders, so that
// every pose the game puts him in starts from a man standing at attention.
//
// Writes client/js/render/airmanParts.js, which is committed, so a fresh
// clone runs without this script. Not a `.data.js`: at sixty-odd kilobytes
// he goes in with the game's own code rather than as a file of his own, and
// the published build is held to so many files by its host.
import { writeFileSync } from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { flatten, bounds, part, pack } from './glbkit.mjs';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const SRC = path.join(ROOT, 'assets/models/russian_pilot-maximum-compressed.glb');
const OUT = path.join(ROOT, 'client/js/render/airmanParts.js');

const m = await flatten(SRC);
const all = Array.from({ length: m.T.length / 3 }, (_, i) => i);
const { lo, hi } = bounds(m.P, m.T);
console.log('airman:', all.length, 'faces; box', lo.map((v) => v.toFixed(1)), hi.map((v) => v.toFixed(1)));
// Five foot eleven in his boots, his feet on the bottom of the box.
const H = 1.8;
const S = H / (hi[1] - lo[1]);
const at = (v) => [m.P[v * 3] * S, (m.P[v * 3 + 1] - lo[1]) * S, m.P[v * 3 + 2] * S];
const mid = (t) => {
  const s = [0, 0, 0];
  for (let k = 0; k < 3; k++) { const p = at(m.T[t * 3 + k]); for (let c = 0; c < 3; c++) s[c] += p[c] / 3; }
  return s;
};

// ---- where he bends ---------------------------------------------------------
// Measured off the model at his scale. Facing +Z with +Y up, his right hand
// is out on -X (as the infantry's soldier's is).
const ZC = -0.065;
const NECK = 1.56, HIP = 0.88, KNEE = 0.48;
const SHOULDER = [0.19, 1.43];
// His hands: the far ends of his arms, either side.
const reach = { L: [0, 0, 0], R: [0, 0, 0] };
{
  const far = { L: 0, R: 0 };
  for (let v = 0; v < m.P.length / 3; v++) {
    const p = at(v);
    const sd = p[0] < 0 ? 'R' : 'L';
    if (Math.abs(p[0]) > far[sd]) far[sd] = Math.abs(p[0]);
  }
  for (const sd of ['L', 'R']) {
    const pts = [];
    for (let v = 0; v < m.P.length / 3; v++) {
      const p = at(v);
      if ((p[0] < 0 ? 'R' : 'L') === sd && Math.abs(p[0]) > far[sd] - 0.07) pts.push(p);
    }
    reach[sd] = [0, 1, 2].map((c) => pts.reduce((a, p) => a + p[c], 0) / pts.length);
  }
}
// Each arm as the line from his shoulder to his hand, and the turn that
// brings it to hang straight down.
const ARM = {};
for (const sd of ['L', 'R']) {
  const sx = sd === 'L' ? 1 : -1;
  const s0 = [sx * SHOULDER[0], SHOULDER[1]];
  const d = [reach[sd][0] - s0[0], reach[sd][1] - s0[1]];
  const len = Math.hypot(d[0], d[1]);
  ARM[sd] = { s0, dir: [d[0] / len, d[1] / len], len, turn: -Math.atan2(d[0], -d[1]) };
  console.log(`  ${sd} arm: ${len.toFixed(3)} m, out ${(Math.atan2(Math.abs(d[0]), -d[1]) * 180 / Math.PI).toFixed(1)}° from his side`);
}
// The elbow, a little under half way down: the forearm carries the hand.
const ELBOW = 0.44;

const pieceOf = (t) => {
  const [x, y] = mid(t);
  const sd = x < 0 ? 'R' : 'L';
  const a = ARM[sd];
  const rx = x - a.s0[0], ry = y - a.s0[1];
  const along = (rx * a.dir[0] + ry * a.dir[1]) / a.len;
  const off = Math.abs(rx * a.dir[1] - ry * a.dir[0]);
  // His arm: near the line from shoulder to hand, past his shoulder -- or,
  // right at the shoulder, out beyond his chest.
  if ((along > 0.06 && off < 0.085) || (along > -0.04 && along <= 0.06 && Math.abs(x) > 0.17 && y > 1.33)) {
    return (along > ELBOW ? 'farm' : 'uarm') + sd;
  }
  if (y > NECK && Math.abs(x) < 0.16) return 'head';
  if (y < HIP) return (y < KNEE ? 'shin' : 'thigh') + sd;
  return 'torso';
};
const groups = {};
for (const t of all) (groups[pieceOf(t)] ||= []).push(t);
for (const [k, v] of Object.entries(groups)) console.log(' ', k, v.length, 'faces');

// ---- the joints, with his arms hanging -----------------------------------------
const J = { neck: [0, NECK, ZC], waist: [0, HIP + 0.04, ZC] };
for (const sd of ['L', 'R']) {
  const sx = sd === 'L' ? 1 : -1;
  const a = ARM[sd];
  J[`shoulder${sd}`] = [a.s0[0], a.s0[1], ZC];
  J[`elbow${sd}`] = [a.s0[0], a.s0[1] - a.len * ELBOW, ZC];
  J[`hand${sd}`] = [a.s0[0], a.s0[1] - a.len * 0.93, ZC + 0.02];
  J[`hip${sd}`] = [sx * 0.105, HIP, ZC + 0.01];
  J[`knee${sd}`] = [sx * 0.115, KNEE, ZC + 0.02];
  J[`ankle${sd}`] = [sx * 0.115, 0.09, ZC];
}
for (const [k, v] of Object.entries(J)) console.log('  joint', k, v.map((n) => n.toFixed(3)).join(', '));
const pivotOf = {
  head: J.neck, torso: J.waist,
  uarmL: J.shoulderL, uarmR: J.shoulderR, farmL: J.elbowL, farmR: J.elbowR,
  thighL: J.hipL, thighR: J.hipR, shinL: J.kneeL, shinR: J.kneeR,
};

// Faces' budgets: a bomber has a dozen of him aboard.
const WANT = { head: 700, torso: 1300, uarm: 220, farm: 360, thigh: 300, shin: 420 };
const lines = [
  '// Generated by build/prepare-airman.mjs from "Russian pilot" (https://skfb.ly/osGUs)',
  '// by Chernov-Egor, CC BY 4.0. Do not hand-edit -- regenerate from the source asset.',
];
const pieces = [];
for (const [k, ts] of Object.entries(groups)) {
  const base = k.replace(/[LR]$/, '');
  const pv = pivotOf[k];
  const sd = k.slice(-1);
  const arm = base === 'uarm' || base === 'farm';
  const p = part(m, ts, WANT[base], (x, y, z) => {
    let q = [x * S, (y - lo[1]) * S, z * S];
    if (arm) {
      // Turned about his shoulder to hang straight down.
      const a = ARM[sd];
      const c = Math.cos(a.turn), s = Math.sin(a.turn);
      const rx = q[0] - a.s0[0], ry = q[1] - a.s0[1];
      q = [a.s0[0] + rx * c - ry * s, a.s0[1] + rx * s + ry * c, q[2]];
    }
    return [q[0] - pv[0], q[1] - pv[1], q[2] - pv[2]];
  });
  pieces.push(`  ${k}: "${pack(p)}"`);
}
lines.push(`export const AIRMAN = {\n${pieces.join(',\n')},\n};`);
const r3 = (v) => v.map((n) => +n.toFixed(3));
lines.push(`export const AIRMAN_JOINTS = {\n${Object.entries(J).map(([k, v]) => `  ${k}: [${r3(v).join(', ')}],`).join('\n')}\n};`);
lines.push(`export const AIRMAN_PIVOTS = {\n${Object.entries(pivotOf).map(([k, v]) => `  ${k}: [${r3(v).join(', ')}],`).join('\n')}\n};`);
lines.push('');
writeFileSync(OUT, lines.join('\n'));
console.log(`wrote ${path.relative(ROOT, OUT)}: ${(lines.join('\n').length / 1024).toFixed(0)} KB`);
