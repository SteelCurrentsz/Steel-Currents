// The Satsuma's colours put on a ship whose own build script paints her off
// her model's palette rather than through build/kriss-hull.mjs: the super
// carriers (prepare-nimitz-hull.mjs, prepare-ford-hull.mjs,
// prepare-kuznetsov-hull.mjs), which keep their own flight decks, lifts and
// markings.
//
//   * every grey of her palette -- plating, decks, fittings, guns -- becomes
//     the Satsuma's grey, steel or dark by how light it is; a colour (a deck
//     marking, a light, her number) and near white and near black stay her own;
//   * her side is cut straight along her boot topping's top, and painted the
//     Satsuma's black between her waterline and it, and her bottom the
//     Satsuma's red under it;
//   * a point shared by faces of two paints is split, one for each, so a
//     paint's edge is a line and not a smear across a face.
import { SATSUMA_PAINTS, BOOT } from './kriss-paints.mjs';

const toLin = (c) => (c <= 0.04045 ? c / 12.92 : ((c + 0.055) / 1.055) ** 2.4);
const lin = (h) => [(h >> 16) & 255, (h >> 8) & 255, h & 255].map((v) => Math.round(toLin(v / 255) * 255));

/**
 * Her palette in the Satsuma's colours. `cent` her palette's colours in sRGB,
 * 0..1; `PALETTE` the same, linear 0..255, which is changed in place. Returns
 * the indices of the boot topping's black and the bottom's red, added to it.
 * `lift`: how much her own build brightens the model's colours. `as`: a paint
 * by hand for any index of her palette ({ 0: 'steel' }), where the model's
 * own shade would put the wrong one of the Satsuma's on her, or a colour of
 * the model's (a rust-brown deck) is to be one of the Satsuma's.
 */
export function satsumaPalette(cent, PALETTE, { sat = 0.09, light = 0.8, black = 0.1, lift = 1, as = {} } = {}) {
  const S = SATSUMA_PAINTS;
  const was = [];
  cent.forEach((c, k) => {
    // As light as her own build shows it (`lift`, its brightening of the model).
    const lum = Math.min(1, ((c[0] + c[1] + c[2]) / 3) * lift), s = Math.max(...c) - Math.min(...c);
    if (!as[k] && (s >= sat || lum >= light || lum <= black)) { was.push(`${k}:own(${lum.toFixed(2)}/${s.toFixed(2)}#${c.map((v) => Math.round(v * 255).toString(16).padStart(2, '0')).join('')})`); return; }
    const to = as[k] || (lum > 0.5 ? 'grey' : lum > 0.34 ? 'steel' : 'dark');
    PALETTE[k] = lin(S[to]);
    was.push(`${k}:${to}(${lum.toFixed(2)})`);
  });
  console.log('satsuma palette:', was.join(' '));
  if (process.env.PALONLY) process.exit(0);
  return { boot: PALETTE.push(lin(S.boot)) - 1, bottom: PALETTE.push(lin(S.bottom)) - 1 };
}

/**
 * Her boot topping and her bottom, on `hull` ({ P, N, T, C, S }), with her
 * half-breadths off her lines (`LINES.half`) to tell her side by. Returns the hull
 * with its points split by paint, and their colours off `PALETTE`.
 */
export function satsumaWaterline(hull, LINES, PALETTE, idx, { boot = BOOT, near = 1.5, deck = null } = {}) {
  let { P, N, T, C, S } = hull;
  // Cut along her waterline and her boot topping's top, low faces only: a
  // face across either is two paints.
  for (const level of [0, boot]) {
    const made = new Map();
    const cross = (a, b) => {
      const key = a < b ? `${a},${b}` : `${b},${a}`;
      if (made.has(key)) return made.get(key);
      const s = (level - P[a * 3 + 1]) / (P[b * 3 + 1] - P[a * 3 + 1]);
      const w = P.length / 3;
      P.push(P[a * 3] + (P[b * 3] - P[a * 3]) * s, level, P[a * 3 + 2] + (P[b * 3 + 2] - P[a * 3 + 2]) * s);
      const n = [0, 1, 2].map((k) => N[a * 3 + k] + (N[b * 3 + k] - N[a * 3 + k]) * s);
      const l = Math.hypot(...n) || 1;
      N.push(n[0] / l, n[1] / l, n[2] / l);
      made.set(key, w);
      return w;
    };
    const T2 = [], C2 = [], S2 = [];
    let cuts = 0;
    for (let t = 0; t < T.length / 3; t++) {
      const v = [T[t * 3], T[t * 3 + 1], T[t * 3 + 2]];
      const sd = v.map((i) => Math.sign(P[i * 3 + 1] - level));
      if (!(sd.includes(1) && sd.includes(-1)) || Math.min(...v.map((i) => P[i * 3 + 1])) > level + 3) {
        T2.push(...v); C2.push(C[t]); S2.push(S[t]); continue;
      }
      cuts++;
      const up = [], dn = [];
      for (let k = 0; k < 3; k++) {
        const a = v[k], b = v[(k + 1) % 3];
        if (sd[k] >= 0) up.push(a);
        if (sd[k] <= 0) dn.push(a);
        if (sd[k] * sd[(k + 1) % 3] < 0) { const w = cross(a, b); up.push(w); dn.push(w); }
      }
      for (const poly of [up, dn]) {
        for (let k = 1; k + 1 < poly.length; k++) { T2.push(poly[0], poly[k], poly[k + 1]); C2.push(C[t]); S2.push(S[t]); }
      }
    }
    T = T2; C = C2; S = S2;
    console.log(`boot topping: ${cuts} faces of her side cut along ${level} m`);
  }
  // Her side, by her plating's half-breadth at the face's station and height.
  const L = LINES;
  const plating = (z, y) => {
    const k = Math.round((z - L.z0) / L.dz), j = Math.round((y - L.y0) / L.dy);
    if (k < 0 || k >= L.nz || j < 0 || j >= L.ny) return 0;
    return L.half[k * L.ny + j];
  };
  let nb = 0, nr = 0;
  for (let t = 0; t < T.length / 3; t++) {
    const v = [T[t * 3], T[t * 3 + 1], T[t * 3 + 2]];
    const ys = v.map((i) => P[i * 3 + 1]);
    const cx = v.reduce((s, i) => s + P[i * 3], 0) / 3, cz = v.reduce((s, i) => s + P[i * 3 + 2], 0) / 3;
    const cy = (ys[0] + ys[1] + ys[2]) / 3;
    if (Math.max(...ys) <= 0.02 && cy < -0.02) { C[t] = idx.bottom; nr++; continue; }
    if (Math.min(...ys) < -0.02 || Math.max(...ys) > boot + 0.02) continue;
    // On her side, and no further in than `near` from her
    // outermost plating at that station, over the band, a metre either way along her.
    let w = 0;
    for (let dz = -1; dz <= 1; dz++) for (const yy of [0, 0.5]) w = Math.max(w, plating(cz + dz, yy));
    const a = v[0] * 3, b = v[1] * 3, c = v[2] * 3;
    const ux = P[b] - P[a], uy = P[b + 1] - P[a + 1], uz = P[b + 2] - P[a + 2];
    const vx = P[c] - P[a], vy = P[c + 1] - P[a + 1], vz = P[c + 2] - P[a + 2];
    const nx = uy * vz - uz * vy, ny = uz * vx - ux * vz, nz = ux * vy - uy * vx;
    // Anything of her side not looking up: her plating, and the steps and
    // slants in it (the Ford's, along her quarter, look down).
    const side = ny < 0.7 * (Math.hypot(nx, ny, nz) || 1);
    // And whatever faces up in the band right at her plating: the top of a
    // step in her side (the Ford's, along her port quarter).
    if (w > 0 && ((side && Math.abs(cx) > w - near) || Math.abs(cx) > w - 0.3)) { C[t] = idx.boot; nb++; }
  }
  console.log(`boot topping: ${nb} faces black, ${nr} red under her waterline`);
  // Her flight deck (`deck`, its height): the model lays black sheets in its
  // plane under its plates, some a thousand square metres a face, which fight
  // the deck for every pixel and showed from above as a black wedge with the
  // plates' edges striped across it. They take the deck's own colour.
  if (deck != null) {
    const black = (k) => PALETTE[k][0] + PALETTE[k][1] + PALETTE[k][2] < 6;
    const area = new Map(), flat = [];
    for (let t = 0; t < T.length / 3; t++) {
      const v = [T[t * 3], T[t * 3 + 1], T[t * 3 + 2]];
      if (v.some((i) => Math.abs(P[i * 3 + 1] - deck) > 0.04)) continue;
      const a = v[0] * 3, b = v[1] * 3, c = v[2] * 3;
      const ux = P[b] - P[a], uz = P[b + 2] - P[a + 2], vx = P[c] - P[a], vz = P[c + 2] - P[a + 2];
      const ar = Math.abs(ux * vz - uz * vx) / 2;
      flat.push(t);
      if (!black(C[t])) area.set(C[t], (area.get(C[t]) || 0) + ar);
    }
    const own = [...area].sort((x, y) => y[1] - x[1])[0][0];
    let n = 0;
    for (const t of flat) if (black(C[t])) { C[t] = own; n++; }
    console.log(`flight deck: ${n} black faces in its plane given its own paint`);
  }
  // Split every point shared by faces of two paints.
  const P2 = [], N2 = [], T3 = [], at = new Map();
  for (let t = 0; t < T.length / 3; t++) {
    for (let k = 0; k < 3; k++) {
      const v = T[t * 3 + k], key = v * 256 + C[t];
      let w = at.get(key);
      if (w === undefined) {
        w = P2.length / 3; at.set(key, w);
        P2.push(P[v * 3], P[v * 3 + 1], P[v * 3 + 2]); N2.push(N[v * 3], N[v * 3 + 1], N[v * 3 + 2]);
      }
      T3.push(w);
    }
  }
  const out = { ...hull, P: P2, N: N2, T: T3, C, S };
  const col = new Uint8Array(P2.length);
  for (let t = 0; t < T3.length / 3; t++) for (let k = 0; k < 3; k++) col.set(PALETTE[C[t]], T3[t * 3 + k] * 3);
  return { hull: out, col };
}
