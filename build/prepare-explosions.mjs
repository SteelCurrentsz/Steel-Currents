// The film the game's explosions and fires are played from: runs build/explosion-sim.c
// (a gas simulation of each kind of blast) and packs its frames into
// client/js/render/explosionFilm.data.js, the fire's into fireFilm.data.js, and a
// gun's smoke into gunFilm.data.js.
//
//   node build/prepare-explosions.mjs              run the simulations and pack
//   RAW=<dir> node build/prepare-explosions.mjs    pack what <dir>/F0..F4 already hold
//   ONLY=fire (or gun, or fuel,ground,air: the blasts are packed together)   just that
//   N=192 (grid; the fire's is 160), SEED=1
//
// The full run is about an hour on four cores. Needs gcc and ImageMagick.
//
// Each kind is 64 frames, 8 x 8 on a sheet, and three sheets a kind:
//   a  how much of the view the smoke covers | the light of the fire in it | lit from above
//   b  lit from the right | from the left | from in front (half the size)
//   m  how far what is there moves by the next frame, across and up (small)
// and a table of how many metres across each frame is and where its middle
// stands, so a frame a tenth of a second in is as sharp as the last.
//
// The fire's goes round and round: the simulation films a quarter as long again
// as is kept, and that is faded into the beginning, so the last frame runs on
// into the first.
import { execFileSync } from 'node:child_process';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';

const ROOT = path.resolve(import.meta.dirname, '..');
const OUT = path.join(ROOT, 'client/js/render/explosionFilm.data.js');
const FIRE_OUT = path.join(ROOT, 'client/js/render/fireFilm.data.js');
const GUN_OUT = path.join(ROOT, 'client/js/render/gunFilm.data.js');
const KINDS = ['fuel', 'ground', 'air', 'fire', 'gun'];
const only = process.env.ONLY ? process.env.ONLY.split(',') : KINDS;
const FR = 64, P = 256, GRID = 8, MP = 32;
const Q = +(process.env.QUALITY || 84);
/** The brightest the fire is kept at, and the power it is stored to. */
const EM = 6, EP = 2.6;
/** The furthest a point moves in one frame that is kept, in frames' widths. */
const MV = 0.12;

const work = process.env.RAW || fs.mkdtempSync(path.join(os.tmpdir(), 'blast-'));
if (!process.env.RAW) {
  const bin = path.join(work, 'sim');
  execFileSync('gcc', ['-O3', '-march=native', '-ffast-math', '-fopenmp', path.join(ROOT, 'build/explosion-sim.c'), '-o', bin, '-lm']);
  KINDS.forEach((k, i) => {
    if (!only.includes(k)) return;
    fs.mkdirSync(path.join(work, `F${i}`), { recursive: true });
    execFileSync(bin, [i, process.env.N || (k === 'fire' ? 160 : 192), FR, P, process.env.SEED || (k === 'gun' ? 2 : 1), path.join(work, `F${i}`)].map(String), { stdio: 'inherit' });
  });
}

/** Light values where there is smoke, spread out over where there is none, so no dark rim is filtered in. */
function spread(src, alpha, n) {
  let v = Float32Array.from(src), w = Float32Array.from(alpha, (a) => (a > 0.02 ? 1 : 0));
  const pv = [v], pw = [w];
  for (let s = n; s > 1; s /= 2) {
    const h = s / 2, a = pv.at(-1), b = pw.at(-1), c = new Float32Array(h * h), d = new Float32Array(h * h);
    for (let y = 0; y < h; y++) for (let x = 0; x < h; x++) {
      let sv = 0, sw = 0;
      for (const [i, j] of [[0, 0], [1, 0], [0, 1], [1, 1]]) { const q = (2 * y + j) * s + 2 * x + i; sv += a[q] * b[q]; sw += b[q]; }
      c[y * h + x] = sw ? sv / sw : 0; d[y * h + x] = sw ? 1 : 0;
    }
    pv.push(c); pw.push(d);
  }
  for (let l = pv.length - 2; l >= 0; l--) {
    const s = Math.sqrt(pv[l].length), h = s / 2;
    for (let q = 0; q < s * s; q++) if (!pw[l][q]) pv[l][q] = pv[l + 1][Math.floor(q / s / 2) * h + Math.floor((q % s) / 2)];
  }
  return pv[0];
}
const byte = (x) => Math.max(0, Math.min(255, Math.round(x * 255)));
const jpeg = (buf, w, name, quality, to = w) => {
  const raw = path.join(work, `${name}.rgb`), jpg = path.join(work, `${name}.jpg`);
  fs.writeFileSync(raw, buf);
  execFileSync('convert', ['-size', `${w}x${w}`, '-depth', '8', `rgb:${raw}`, ...(to < w ? ['-filter', 'Box', '-resize', `${to}x${to}`] : []), '-sampling-factor', '1x1', '-quality', String(quality), '-strip', jpg]);
  fs.rmSync(raw);
  return fs.readFileSync(jpg);
};

const film = {}, sheets = {};
KINDS.forEach((kind, ki) => {
  if (!only.includes(kind)) return;
  const loop = kind === 'fire', stands = loop || kind === 'ground';
  const dir = path.join(work, `F${ki}`);
  const [head, ...rows] = fs.readFileSync(path.join(dir, 'frames.txt'), 'utf8').trim().split('\n').map((l) => l.split(' ').map(Number));
  const [tend, pw] = head;
  if (rows.length < FR) throw new Error(`${kind}: ${rows.length} frames of ${FR}`);
  const S = GRID * P, M = GRID * MP;
  const a = Buffer.alloc(S * S * 3), b = Buffer.alloc(S * S * 3), m = Buffer.alloc(M * M * 3, 128);
  for (let f = 0; f < FR; f++) {
    const read = (n) => { const file = fs.readFileSync(path.join(dir, `f${String(n).padStart(3, '0')}.raw`)); return new Float32Array(file.buffer.slice(file.byteOffset, file.byteOffset + P * P * 32)); };
    const raw = read(f);
    if (loop && f < rows.length - FR) {
      const over = read(FR + f), u = (f + 0.5) / (rows.length - FR), k = u * u * (3 - 2 * u);
      for (let q = 0; q < raw.length; q++) raw[q] = raw[q] * k + over[q] * (1 - k);
    }
    const ch = (c, un) => Float32Array.from({ length: P * P }, (_, q) => (un ? raw[q * 8 + c] / Math.max(raw[q * 8], 0.02) : raw[q * 8 + c]));
    const al = ch(0), em = ch(1), [top, right, left, front] = [2, 3, 4, 5].map((c) => spread(ch(c, true), al, P));
    const ox = (f % GRID) * P, oy = Math.floor(f / GRID) * P;
    for (let y = 0; y < P; y++) for (let x = 0; x < P; x++) {
      const q = y * P + x, o = ((oy + y) * S + ox + x) * 3;
      // Nothing at all at the frame's own edge, whatever is next to it on the sheet.
      const e = Math.min(1, Math.min(x, P - 1 - x, y, stands ? 9 : P - 1 - y) / 4);
      a[o] = byte(al[q] * e); a[o + 1] = byte(Math.pow(Math.min(1, em[q] / EM), 1 / EP) * e); a[o + 2] = byte(Math.sqrt(top[q]));
      b[o] = byte(Math.sqrt(right[q])); b[o + 1] = byte(Math.sqrt(left[q])); b[o + 2] = byte(Math.sqrt(front[q]));
    }
    // How it moves: the gas's own way over the frame, less the frame's.
    const [t0, E0, Y0] = rows[f], [t1, E1, Y1] = rows[loop ? f + 1 : Math.min(FR - 1, f + 1)], dt = t1 - t0;
    const vx = spread(ch(6, true), al, P), vy = spread(ch(7, true), al, P), k = P / MP;
    for (let y = 0; y < MP; y++) for (let x = 0; x < MP; x++) {
      let sx = 0, sy = 0;
      for (let j = 0; j < k; j++) for (let i = 0; i < k; i++) { const q = (y * k + j) * P + x * k + i; sx += vx[q]; sy += vy[q]; }
      sx /= k * k; sy /= k * k;
      const px = ((x + 0.5) / MP * 2 - 1) * E0, py = Y0 + (1 - (y + 0.5) / MP * 2) * E0;
      const dx = ((px + sx * dt) / E1 - px / E0) / 2, dy = ((py + sy * dt - Y1) / E1 - (py - Y0) / E0) / 2;
      const o = ((Math.floor(f / GRID) * MP + y) * M + (f % GRID) * MP + x) * 3;
      m[o] = byte(0.5 + 0.5 * Math.max(-1, Math.min(1, dx / MV))); m[o + 1] = byte(0.5 + 0.5 * Math.max(-1, Math.min(1, dy / MV)));
    }
  }
  const last = rows[FR - 1][1];
  film[kind] = loop ? { tend: +rows[FR][0].toFixed(3), metres: +last.toFixed(2), mid: [+(rows[0][2] / last).toFixed(4)] } : { tend, pow: pw, metres: +last.toFixed(2),
    // Half its height and width, and how high its middle is, against the last frame's.
    size: rows.map((r) => +(r[1] / last).toFixed(4)), mid: rows.map((r) => +(r[2] / last).toFixed(4)) };
  sheets[kind] = { a: jpeg(a, S, `${kind}-a`, Q), b: jpeg(b, S, `${kind}-b`, Q, S / 2), m: jpeg(m, M, `${kind}-m`, 95) };
  console.log(kind, Object.entries(sheets[kind]).map(([n, j]) => `${n} ${(j.length / 1024).toFixed(0)}k`).join(' '), `metres ${last.toFixed(1)}`);
});
const write = (out, kinds) => {
  if (!kinds.every((k) => sheets[k])) return;
  fs.writeFileSync(out, `// Generated by build/prepare-explosions.mjs from the gas simulation in
// build/explosion-sim.c. Do not hand-edit -- regenerate instead.
export const FILM = ${JSON.stringify({ grid: GRID, frames: FR, em: EM, ep: EP, mv: MV, kinds: Object.fromEntries(kinds.map((k) => [k, film[k]])) })};
export const SHEETS = {
${kinds.map((k) => `  ${k}: { ${Object.entries(sheets[k]).map(([n, j]) => `${n}: "data:image/jpeg;base64,${j.toString('base64')}"`).join(',\n    ')} },`).join('\n')}
};
`);
  console.log('wrote', out, `${(fs.statSync(out).size / 1048576).toFixed(1)} MB`);
};
write(OUT, ['fuel', 'ground', 'air']);
write(FIRE_OUT, ['fire']);
write(GUN_OUT, ['gun']);
