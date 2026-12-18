// How far out a ship's bottom really reaches at each height, read off the
// plating she is drawn with, for fitting her insides.
//
// Her lines (and the grid interior.js measures off her plating) give the
// outermost plating at a height. Low down that is her bilge keels, shaft
// struts and skeg, thin fins standing a metre or more clear of her bottom: the
// Hornet's measured 12 m out at her tank top's height where her bottom
// had already risen past it 7.5 m out, and her tank top showed under her as
// red slabs either side of her keel (18 Dec 2026).
//
// So her bottom is read along upright lines, every DX across her: the lowest
// plating each line crosses. Walking out from her keel, she reaches as far as
// her bottom stays at or under the height asked; the first line whose bottom
// is above it is the edge of her, whatever fin hangs further out.

const DX = 0.25;
const DZ = 1;
const DY = 0.25;
/** Kept off her plating: a hand, so nothing inside her is flush with it. */
const MARGIN = 0.3;

/**
 * A function (z, y) -> how far out from her centreline her bottom reaches at
 * that station and height, less a hand; Infinity at and above `below` and
 * where nothing of her was read.
 *
 * @param {THREE.BufferGeometry[]} geos her plating, in her own frame
 * @param {{ below?: number, out?: number }} opts heights to read up to, and how far out
 */
export function bottomHold(geos, { below = 2, out = 20 } = {}) {
  // Her plating below `below`, filed by metre of her length.
  const byZ = new Map();
  let zLo = Infinity;
  let zHi = -Infinity;
  let yLo = Infinity;
  for (const g of geos) {
    const p = g.attributes.position.array;
    const ix = g.index ? g.index.array : null;
    const n = ix ? ix.length : p.length / 3;
    for (let i = 0; i < n; i += 3) {
      const a = (ix ? ix[i] : i) * 3;
      const b = (ix ? ix[i + 1] : i + 1) * 3;
      const c = (ix ? ix[i + 2] : i + 2) * 3;
      const ly = Math.min(p[a + 1], p[b + 1], p[c + 1]);
      if (ly >= below) continue;
      if (ly < yLo) yLo = ly;
      const z0 = Math.min(p[a + 2], p[b + 2], p[c + 2]);
      const z1 = Math.max(p[a + 2], p[b + 2], p[c + 2]);
      const t = [p[a], p[a + 1], p[a + 2], p[b], p[b + 1], p[b + 2], p[c], p[c + 1], p[c + 2]];
      for (let k = Math.floor(z0 / DZ); k <= Math.floor(z1 / DZ); k++) {
        let list = byZ.get(k);
        if (!list) byZ.set(k, list = []);
        list.push(t);
        if (k < zLo) zLo = k;
        if (k > zHi) zHi = k;
      }
    }
  }
  if (!Number.isFinite(zLo)) return () => Infinity;

  /** The lowest of her plating the upright line at (x, z) crosses. */
  const lowest = (list, x, z) => {
    let best = Infinity;
    for (const t of list) {
      const d = (t[5] - t[8]) * (t[0] - t[6]) + (t[6] - t[3]) * (t[2] - t[8]);
      if (Math.abs(d) < 1e-12) continue;
      const l1 = ((t[5] - t[8]) * (x - t[6]) + (t[6] - t[3]) * (z - t[8])) / d;
      if (l1 < -1e-6 || l1 > 1 + 1e-6) continue;
      const l2 = ((t[8] - t[2]) * (x - t[6]) + (t[0] - t[6]) * (z - t[8])) / d;
      if (l2 < -1e-6 || l1 + l2 > 1 + 1e-6) continue;
      const y = t[1] * l1 + t[4] * l2 + t[7] * (1 - l1 - l2);
      if (y < best) best = y;
    }
    return best;
  };

  // For each metre of her, how far out she reaches at each height from her
  // lowest up to `below`.
  const y0 = Math.floor(yLo / DY) * DY;
  const ny = Math.max(1, Math.ceil((below - y0) / DY) + 1);
  const nx = Math.ceil(out / DX) + 1;
  const nz = zHi - zLo + 1;
  const reach = new Float32Array(nz * ny).fill(-1);
  const prof = new Float32Array(nx);
  for (let k = zLo; k <= zHi; k++) {
    const list = byZ.get(k);
    if (!list) continue;
    const z = (k + 0.5) * DZ;
    // Both sides at once: she is as far out as the narrower side says.
    for (let i = 0; i < nx; i++) prof[i] = Math.max(lowest(list, i * DX, z), lowest(list, -i * DX, z));
    let i = 0;
    for (let j = 0; j < ny; j++) {
      const y = y0 + j * DY;
      while (i < nx && prof[i] <= y) i++;
      reach[(k - zLo) * ny + j] = i === 0 ? 0 : Math.max(0, (i - 1) * DX - MARGIN);
    }
  }

  return (z, y) => {
    if (y >= below) return Infinity;
    const k = Math.floor(z / DZ) - zLo;
    if (k < 0 || k >= nz) return Infinity;
    // The narrower of the two metres either side, so a plate's edge between
    // them stays inside both.
    const j = Math.max(0, Math.min(ny - 1, Math.floor((y - y0) / DY)));
    let w = Infinity;
    for (const kk of [k - 1, k, k + 1]) {
      if (kk < 0 || kk >= nz) continue;
      const v = reach[kk * ny + j];
      if (v >= 0 && v < w) w = v;
    }
    return w;
  };
}
