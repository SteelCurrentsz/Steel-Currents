// The film the game's splashes are played from: runs build/splash-sim.c (water
// thrown up out of the sea, and the air it drags about) and packs its frames
// into client/js/render/splashFilm.data.js.
//
//   node build/prepare-splashes.mjs              run the simulations and pack
//   RAW=<dir> node build/prepare-splashes.mjs    pack what <dir>/W0..W3 already hold
//   ONLY=bow ...      the sea thrown off ships' bows alone (W4..W7), into bowFilm.data.js;
//                     ONLY=splash the rest alone
//   N=3 (millions of parcels), GRID=72 (the air's), SEED=1, QUALITY=84
//
// The full run is about twenty minutes on four cores. Needs gcc and ImageMagick.
//
// The bow's four (two from abeam of her, two from ahead) are on one set of sheets, two
// by two, with none from above: 176 pixels, N=1.6, about ten minutes.
//
// Each kind is 48 frames, 8 x 6, two kinds side by side on a sheet, and four sheets a pair:
//   a  how much of the view the water covers | lit from above | from in front
//   b  lit from the right | from the left | how much of it is heavy drops, not mist (half the size)
//   t  from straight above: cover | lit from above | lit from the right
//   m  how far what is there moves by the next frame, across and up (small)
// and a table of how many metres across each frame is, so the crown in the
// first tenth of a second is as sharp as the column.
import { execFile, execFileSync } from 'node:child_process';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';

const ROOT = path.resolve(import.meta.dirname, '..');
const OUT = path.join(ROOT, 'client/js/render/splashFilm.data.js');
const FR = 48, GX = 8, GY = 6, TP = 112, MP = 32;
const BOW_OUT = path.join(ROOT, 'client/js/render/bowFilm.data.js');
// What it is, how many pixels across, how many times as high as wide, and which kind it is to the simulation.
const KINDS = [['shellA', 160, 2, 0], ['shellB', 160, 2, 1], ['bomb', 224, 1, 2], ['charge', 224, 1, 3],
  ['abeamA', 176, 1, 4], ['abeamB', 176, 1, 5], ['aheadA', 176, 1, 6], ['aheadB', 176, 1, 7]]
  .filter(([, , , i]) => !process.env.ONLY || (process.env.ONLY === 'bow') === (i >= 4));
const has = (kind) => KINDS.some((k) => k[0] === kind);
const Q = +(process.env.QUALITY || 84);
/** The furthest a point moves in one frame that is kept, in frames' widths and heights. */
const MV = 0.15;

const work = process.env.RAW || fs.mkdtempSync(path.join(os.tmpdir(), 'splash-'));
if (!process.env.RAW) {
  const bin = path.join(work, 'sim');
  execFileSync('gcc', ['-O3', '-march=native', '-ffast-math', '-fopenmp', '-w', path.join(ROOT, 'build/splash-sim.c'), '-o', bin, '-lm']);
  await Promise.all(KINDS.map(([, px, , i]) => new Promise((done, fail) => {
    fs.mkdirSync(path.join(work, `W${i}`), { recursive: true });
    execFile(bin, [i, process.env.N || (i >= 4 ? 1.6 : 3), FR, px, process.env.SEED || 1, path.join(work, `W${i}`)].map(String),
      { env: { GRID: '72', ...process.env, OMP_NUM_THREADS: '1' }, maxBuffer: 1 << 26 }, (e) => (e ? fail(e) : done()));
  })));
}

/** Values where there is water, spread out over where there is none, so no dark rim is filtered in. */
function spread(src, alpha, w, h) {
  let lv = [{ w, h, v: Float32Array.from(src), a: Float32Array.from(alpha, (x) => (x > 0.02 ? 1 : 0)) }];
  while (lv.at(-1).w > 1 || lv.at(-1).h > 1) {
    const p = lv.at(-1), W = Math.ceil(p.w / 2), H = Math.ceil(p.h / 2), v = new Float32Array(W * H), a = new Float32Array(W * H);
    for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) {
      let sv = 0, sa = 0;
      for (let j = 2 * y; j < Math.min(p.h, 2 * y + 2); j++) for (let i = 2 * x; i < Math.min(p.w, 2 * x + 2); i++) { const q = j * p.w + i; sv += p.v[q] * p.a[q]; sa += p.a[q]; }
      v[y * W + x] = sa ? sv / sa : 0; a[y * W + x] = sa ? 1 : 0;
    }
    lv.push({ w: W, h: H, v, a });
  }
  for (let l = lv.length - 2; l >= 0; l--) { const p = lv[l], u = lv[l + 1]; for (let q = 0; q < p.v.length; q++) if (!p.a[q]) p.v[q] = u.v[Math.floor(Math.floor(q / p.w) / 2) * u.w + Math.floor((q % p.w) / 2)]; }
  return lv[0].v;
}
const byte = (x) => Math.max(0, Math.min(255, Math.round(x * 255)));
const root = (x) => byte(Math.sqrt(Math.max(0, x)));
const jpeg = (buf, w, h, name, quality, to = 1) => {
  const raw = path.join(work, `${name}.rgb`), jpg = path.join(work, `${name}.jpg`);
  fs.writeFileSync(raw, buf);
  execFileSync('convert', ['-size', `${w}x${h}`, '-depth', '8', `rgb:${raw}`, ...(to < 1 ? ['-filter', 'Box', '-resize', `${w * to}x${h * to}!`] : []), '-sampling-factor', '1x1', '-quality', String(quality), '-strip', jpg]);
  fs.rmSync(raw);
  return fs.readFileSync(jpg);
};

const film = {}, bufs = {}, sheets = {};
KINDS.forEach(([kind, P, tall, ki]) => {
  const dir = path.join(work, `W${ki}`), PH = P * tall, S = GX * P, SH = GY * PH;
  const [head, ...rows] = fs.readFileSync(path.join(dir, 'frames.txt'), 'utf8').trim().split('\n').map((l) => l.split(' ').map(Number));
  if (rows.length < FR) throw new Error(`${kind}: ${rows.length} frames of ${FR}`);
  const [tend, pw] = head, VW = Math.floor(P / 5), VH = VW * tall, MH = MP * tall;
  const a = Buffer.alloc(S * SH * 3), b = Buffer.alloc(S * SH * 3), t = Buffer.alloc(GX * TP * GY * TP * 3), m = Buffer.alloc(GX * MP * GY * MH * 3, 128);
  const read = (n) => { const f = fs.readFileSync(path.join(dir, n)); return new Float32Array(f.buffer.slice(f.byteOffset, f.byteOffset + f.length)); };
  for (let f = 0; f < FR; f++) {
    const id = String(f).padStart(3, '0'), cx = f % GX, cy = Math.floor(f / GX);
    const raw = read(`s${id}.raw`), n = P * PH;
    const ch = (c) => Float32Array.from({ length: n }, (_, q) => (c ? raw[q * 6 + c] / Math.max(raw[q * 6], 0.02) : raw[q * 6]));
    const al = ch(0), [top, right, left, front, heavy] = [1, 2, 3, 4, 5].map((c) => spread(ch(c), al, P, PH));
    for (let y = 0; y < PH; y++) for (let x = 0; x < P; x++) {
      const q = y * P + x, o = ((cy * PH + y) * S + cx * P + x) * 3;
      // Nothing at all at the frame's own edge, whatever is next to it on the sheet; the foot stays, it stands on the sea.
      const e = Math.min(1, Math.min(x, P - 1 - x, y) / 4);
      a[o] = byte(al[q] * e); a[o + 1] = root(top[q]); a[o + 2] = root(front[q]);
      b[o] = root(right[q]); b[o + 1] = root(left[q]); b[o + 2] = byte(heavy[q]);
    }
    // From above, shrunk to its own sheet.
    const tr = read(`t${id}.raw`), ta = Float32Array.from({ length: P * P }, (_, q) => tr[q * 4]);
    const [tt, ts] = [1, 2].map((c) => spread(Float32Array.from(ta, (v, q) => tr[q * 4 + c] / Math.max(v, 0.02)), ta, P, P));
    for (let y = 0; y < TP; y++) for (let x = 0; x < TP; x++) {
      let A = 0, T = 0, R = 0, c = 0;
      for (let j = Math.floor(y * P / TP); j < Math.max(Math.floor(y * P / TP) + 1, (y + 1) * P / TP); j++) for (let i = Math.floor(x * P / TP); i < Math.max(Math.floor(x * P / TP) + 1, (x + 1) * P / TP); i++) { if (i >= P || j >= P) continue; const q = j * P + i; A += ta[q]; T += tt[q]; R += ts[q]; c++; }
      const o = ((cy * TP + y) * GX * TP + cx * TP + x) * 3, e = Math.min(1, Math.min(x, TP - 1 - x, y, TP - 1 - y) / 3);
      t[o] = byte(A / c * e); t[o + 1] = root(T / c); t[o + 2] = root(R / c);
    }
    // How it moves: the water's own way over the frame, less the frame's.
    const mv = read(`m${id}.raw`), has = new Float32Array(VW * VH), vx = new Float32Array(VW * VH), vy = new Float32Array(VW * VH);
    for (let q = 0; q < VW * VH; q++) if (mv[q * 2] < 1e8) { has[q] = 1; vx[q] = mv[q * 2]; vy[q] = mv[q * 2 + 1]; }
    const sx = spread(vx, has, VW, VH), sy = spread(vy, has, VW, VH);
    const [t0, E0] = rows[f], [t1, E1] = rows[Math.min(FR - 1, f + 1)], dt = t1 - t0;
    for (let y = 0; y < MH; y++) for (let x = 0; x < MP; x++) {
      let u = 0, v = 0, c = 0;
      const X = (x + 0.5) / MP * VW - 0.5, Y = (y + 0.5) / MH * VH - 0.5;
      for (let j = -1; j <= 1; j++) for (let i = -1; i <= 1; i++) { const q = Math.max(0, Math.min(VH - 1, Math.round(Y + j))) * VW + Math.max(0, Math.min(VW - 1, Math.round(X + i))); u += sx[q]; v += sy[q]; c++; }
      u /= c; v /= c;
      const px = ((x + 0.5) / MP * 2 - 1) * E0, py = (1 - (y + 0.5) / MH) * 2 * tall * E0;
      const dx = ((px + u * dt) / E1 - px / E0) / 2, dy = (Math.max(0, py + v * dt) / E1 - py / E0) / (2 * tall);
      const o = ((cy * MH + y) * GX * MP + cx * MP + x) * 3;
      m[o] = byte(0.5 + 0.5 * Math.max(-1, Math.min(1, dx / MV))); m[o + 1] = byte(0.5 + 0.5 * Math.max(-1, Math.min(1, dy / MV)));
    }
  }
  // How high it stands at its highest: what the game's own size is measured by.
  const high = Math.max(...rows.map((r) => r[2]));
  film[kind] = { tend, pow: pw, tall, high: +high.toFixed(2), half: rows.map((r) => +r[1].toFixed(2)) };
  bufs[kind] = { a: [a, S, SH], b: [b, S, SH], t: [t, GX * TP, GY * TP], m: [m, GX * MP, GY * MH] };
  console.log(kind, `high ${high.toFixed(1)} m, ${rows.at(-1)[1].toFixed(1)} m half across at the last`);
});
// Two films side by side on a sheet: all the splashes there are, in two draws.
for (const [reel, one, two] of [['shells', 'shellA', 'shellB'], ['blasts', 'bomb', 'charge']]) {
  if (!has(one)) continue;
  sheets[reel] = {};
  for (const n of ['a', 'b', 't', 'm']) {
    const [l, w, h] = bufs[one][n], [r] = bufs[two][n], out = Buffer.alloc(w * 2 * h * 3);
    for (let y = 0; y < h; y++) { l.copy(out, y * w * 6, y * w * 3, (y + 1) * w * 3); r.copy(out, y * w * 6 + w * 3, y * w * 3, (y + 1) * w * 3); }
    sheets[reel][n] = jpeg(out, w * 2, h, `${reel}-${n}`, n === 'm' ? 95 : Q, n === 'b' ? 0.5 : 1);
  }
  console.log(reel, Object.entries(sheets[reel]).map(([n, j]) => `${n} ${(j.length / 1024).toFixed(0)}k`).join(' '));
}
const HEAD = `// Generated by build/prepare-splashes.mjs from the water simulation in
// build/splash-sim.c. Do not hand-edit -- regenerate instead.
`;
if (has('abeamA')) {
  // Two by two, the pair from abeam over the pair from ahead.
  const out = {};
  for (const n of ['a', 'b', 'm']) {
    const four = ['abeamA', 'abeamB', 'aheadA', 'aheadB'].map((k) => bufs[k][n]), [, w, h] = four[0], big = Buffer.alloc(w * 2 * h * 2 * 3);
    four.forEach(([src], i) => { for (let y = 0; y < h; y++) src.copy(big, ((y + (i >> 1) * h) * w * 2 + (i & 1) * w) * 3, y * w * 3, (y + 1) * w * 3); });
    out[n] = jpeg(big, w * 2, h * 2, `bow-${n}`, n === 'm' ? 95 : Q, n === 'b' ? 0.5 : 1);
  }
  console.log('bow', Object.entries(out).map(([n, j]) => `${n} ${(j.length / 1024).toFixed(0)}k`).join(' '));
  const kinds = Object.fromEntries(['abeamA', 'abeamB', 'aheadA', 'aheadB'].map((k) => [k, film[k]]));
  // `root`: where her side is on a picture from ahead, metres from its middle (SIDE_X in the simulation).
  fs.writeFileSync(BOW_OUT, `${HEAD}export const FILM = ${JSON.stringify({ gx: GX, gy: GY, frames: FR, mv: MV, root: -4.5, kinds })};
export const SHEETS = { ${Object.entries(out).map(([n, j]) => `${n}: "data:image/jpeg;base64,${j.toString('base64')}"`).join(',\n  ')} };
`);
  console.log('wrote', BOW_OUT, `${(fs.statSync(BOW_OUT).size / 1048576).toFixed(1)} MB`);
}
if (!has('shellA')) process.exit(0);
fs.writeFileSync(OUT, `// Generated by build/prepare-splashes.mjs from the water simulation in
// build/splash-sim.c. Do not hand-edit -- regenerate instead.
export const FILM = ${JSON.stringify({ gx: GX, gy: GY, frames: FR, mv: MV, kinds: film })};
export const SHEETS = {
${Object.keys(sheets).map((k) => `  ${k}: { ${Object.entries(sheets[k]).map(([n, j]) => `${n}: "data:image/jpeg;base64,${j.toString('base64')}"`).join(',\n    ')} },`).join('\n')}
};
`);
console.log('wrote', OUT, `${(fs.statSync(OUT).size / 1048576).toFixed(1)} MB`);
