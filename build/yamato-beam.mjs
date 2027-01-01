// The Yamato's, the Shikishima's and the Satsuma's bulges drawn in to their true
// beam, on their data as it was checked: node build/yamato-beam.mjs [--dry]
//
// The model is 40.4 m across her bulges and 38.1 m at her waterline; she was
// 38.9 and 36.9. Her side comes in by 0.75 m each way under water, less and less
// up to 3.5 m over it, so no deck, no gun, no sponson and nothing near her
// centreline moves. The Shikishima is drawn off the same skin, grown; the Satsuma
// off her own. Run once: a file already done is left. Then the hitboxes.
import fs from 'node:fs';
import { readHull, writeHull } from './heal-hull.mjs';

const MARK = '// Bulges drawn in to her true beam by build/yamato-beam.mjs.\n';
const dry = process.argv.includes('--dry');
const GROW = 283 / 263, IN = 0.75, HALF = 20.2, FROM = 9, FOOT = -1, TOP = 3.5;
// Each file's own metres against the Yamato's, across and up.
const FILES = { yamatoHull: [1, 1], yamatoSkin: [1, 1], satsumaHull: [GROW, GROW], satsuma2Hull: [44 / 38.9, 11.4 / 10.4], satsuma2Skin: [44 / 38.9, 11.4 / 10.4] };

/** How far out what stood at x, y now is, and how that changes across and up her (for its light). */
function drawn(x, y, [kx, ky]) {
  const a = Math.abs(x) / kx, h = y / ky, t = Math.max(0, Math.min(1, (TOP - h) / (TOP - FOOT)));
  const up = t * t * (3 - 2 * t), out = Math.max(0, a - FROM) / (HALF - FROM);
  if (!up || !out) return [x, 1, 0];
  const s = Math.sign(x);
  return [s * (a - IN * up * out) * kx, 1 - (IN * up) / (HALF - FROM), (s * IN * out * 6 * t * (1 - t) * kx) / ((TOP - FOOT) * ky)];
}
/** A normal there, as the plate now lies. */
function lit(n, dx, dy) {
  const x = n[0] / dx, y = n[1] - dy * x, z = n[2], l = Math.hypot(x, y, z) || 1;
  return [x / l, y / l, z / l].map((v) => Math.round(v * 127));
}

for (const [name, k] of Object.entries(FILES)) {
  const file = new URL(`../client/js/render/${name}.data.js`, import.meta.url).pathname;
  let src = fs.readFileSync(file, 'utf8'), n = 0;
  if (src.includes(MARK)) { console.log(name, 'is done'); continue; }
  if (/Hull$/.test(name)) {
    const b64 = /HULL_B64 = ["'`]([A-Za-z0-9+/=]+)/.exec(src)[1], H = readHull(b64);
    for (const s of H.slices) for (let v = 0; v < s.P.length; v += 3) {
      const [x, dx, dy] = drawn(s.P[v] / 100, s.P[v + 1] / 100, k);
      if (dx === 1) continue;
      s.P[v] = Math.round(x * 100); n++;
      lit([s.N[v], s.N[v + 1], s.N[v + 2]], dx, dy).forEach((q, i) => { s.N[v + i] = q; });
    }
    src = src.replace(b64, () => writeHull(H));
    // Her lines: her half-breadth a metre along and half a metre up her.
    const m = /export const LINES = (\{.*?\});/.exec(src), L = JSON.parse(m[1]);
    L.half = L.half.map((h, i) => +drawn(h, L.y0 + (i % L.ny) * L.dy, k)[0].toFixed(2));
    src = src.replace(m[1], () => JSON.stringify(L));
  } else {
    const S = await import(file), hull = S.GROUPS.findIndex((g) => g.key === 'hull');
    for (const c of S.CHUNKS) {
      if (c.g !== hull) continue;
      const buf = Uint8Array.from(Buffer.from(c.b64, 'base64')), q = new Uint16Array(buf.buffer, 0, c.nv * 3), nor = new Int8Array(buf.buffer, c.nv * 6, c.nv * 4);
      let hit = false;
      for (let v = 0; v < c.nv; v++) {
        const w = c.hi[0] - c.lo[0], at = (a) => c.lo[a] + (q[v * 3 + a] / 65535) * (c.hi[a] - c.lo[a]);
        const [x, dx, dy] = drawn(at(0), at(1), k);
        if (dx === 1) continue;
        const u = Math.round(((x - c.lo[0]) / w) * 65535);
        if (u < 0 || u > 65535) throw new Error(`${name}: a point goes out of its piece`);
        q[v * 3] = u; hit = true; n++;
        lit([nor[v * 4], nor[v * 4 + 1], nor[v * 4 + 2]], dx, dy).forEach((r, i) => { nor[v * 4 + i] = r; });
      }
      if (hit) src = src.replace(c.b64, () => Buffer.from(buf).toString('base64'));
    }
  }
  console.log(name, n, 'corners drawn in');
  if (!dry) fs.writeFileSync(file, src.replace(/^(\/\/.*\n)+/, (h) => h + MARK));
}
