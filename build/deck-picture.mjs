// A carrier's flight deck drawn from a picture of it from overhead.
//
// The super carriers' build scripts paint every face one colour off the
// model's texture under it, and a flight deck's markings painted that way, a
// small face at a time, come out ragged and speckled. Instead the model's own
// deck texture is read into a picture of her flight deck from overhead, every
// `px` metres a pixel; her flight deck's faces come out of her hull and are
// drawn with that picture (supercarrier.js, `deckGeo`/`deckMat`), and her
// lifts' tops likewise (`liftTop`).
//
// The Ford's script (prepare-ford-hull.mjs) has its own copy of this, written
// first; the Charles de Gaulle's (prepare-cdg-hull.mjs) uses this module.

const toLin = (c) => (c <= 0.04045 ? c / 12.92 : ((c + 0.055) / 1.055) ** 2.4);
const toSrgb = (c) => (c <= 0.0031308 ? c * 12.92 : 1.055 * c ** (1 / 2.4) - 0.055);

/**
 * The picture of her flight deck: `model` ({ P, UV, T, M }), `tris` the
 * triangles of her flight deck (any level: only her top level, with an area to
 * it, is drawn), `PAINT` her materials ({ f, tex: { data, w, h } }).
 * Returns { rgb (sRGB 0..1), hit, W, H, x0, z0, y, px }.
 * `normals`: also read each material's normal map (`nrm` beside `tex`, glTF
 * tangent space) into `nrm`, her deck's own frame (x, y up, z), so the relief
 * the model's picture carries (seams, tie-downs, wire tracks) is drawn too.
 */
export function deckPicture(model, tris, PAINT, { px = 0.1, above = 0.2, normals = false } = {}) {
  const P = model.P, UV = model.UV, T = model.T;
  const heights = new Map();
  const flat = [];
  for (const t of tris) {
    const v = [0, 1, 2].map((k) => T[t * 3 + k]);
    const ys = v.map((i) => P[i * 3 + 1]);
    if (Math.max(...ys) - Math.min(...ys) > 0.05) continue;
    const ux = P[v[1] * 3] - P[v[0] * 3], uz = P[v[1] * 3 + 2] - P[v[0] * 3 + 2];
    const wx = P[v[2] * 3] - P[v[0] * 3], wz = P[v[2] * 3 + 2] - P[v[0] * 3 + 2];
    const y = Math.round(ys[0] * 10) / 10;
    heights.set(y, (heights.get(y) || 0) + Math.abs(ux * wz - uz * wx) / 2);
    flat.push(t);
  }
  // Her flight deck is the highest of its levels with any size to it; the slab's
  // underside lies under it.
  const top = Math.max(...[...heights].filter(([, a]) => a > 1000).map(([y]) => y));
  // Lowest first, so a plate standing over another (a lift's top) is what is read.
  const on = flat.filter((t) => P[T[t * 3] * 3 + 1] > top - 0.5 && P[T[t * 3] * 3 + 1] < top + above)
    .sort((a, b) => P[T[a * 3] * 3 + 1] - P[T[b * 3] * 3 + 1]);
  let x0 = Infinity, x1 = -Infinity, z0 = Infinity, z1 = -Infinity;
  for (const t of on) for (let k = 0; k < 3; k++) {
    const i = T[t * 3 + k];
    x0 = Math.min(x0, P[i * 3]); x1 = Math.max(x1, P[i * 3]); z0 = Math.min(z0, P[i * 3 + 2]); z1 = Math.max(z1, P[i * 3 + 2]);
  }
  // Across the picture is along her (z), down it across her (x).
  const W = Math.ceil((z1 - z0) / px), H = Math.ceil((x1 - x0) / px);
  const rgb = new Float32Array(W * H * 3);
  const hit = new Uint8Array(W * H);
  const nrm = normals ? new Float32Array(W * H * 3) : null;
  if (nrm) for (let o = 0; o < W * H; o++) nrm[o * 3 + 1] = 1;
  const sampRaw = (tex, u, w, o) => {
    const fx = (((u % 1) + 1) % 1) * tex.w - 0.5, fy = (((w % 1) + 1) % 1) * tex.h - 0.5;
    const ix = Math.floor(fx), iy = Math.floor(fy), ax = fx - ix, ay = fy - iy;
    for (let k = 0; k < 3; k++) {
      const g = (xx, yy) => tex.data[((((yy % tex.h) + tex.h) % tex.h) * tex.w + (((xx % tex.w) + tex.w) % tex.w)) * 3 + k] / 255;
      o[k] = (g(ix, iy) * (1 - ax) + g(ix + 1, iy) * ax) * (1 - ay) + (g(ix, iy + 1) * (1 - ax) + g(ix + 1, iy + 1) * ax) * ay;
    }
  };
  const nc = [0, 0, 0];
  const samp = (tex, u, w, o) => {
    const fx = (((u % 1) + 1) % 1) * tex.w - 0.5, fy = (((w % 1) + 1) % 1) * tex.h - 0.5;
    const ix = Math.floor(fx), iy = Math.floor(fy), ax = fx - ix, ay = fy - iy;
    for (let k = 0; k < 3; k++) {
      const g = (xx, yy) => toLin(tex.data[((((yy % tex.h) + tex.h) % tex.h) * tex.w + (((xx % tex.w) + tex.w) % tex.w)) * 3 + k] / 255);
      o[k] = (g(ix, iy) * (1 - ax) + g(ix + 1, iy) * ax) * (1 - ay) + (g(ix, iy + 1) * (1 - ax) + g(ix + 1, iy + 1) * ax) * ay;
    }
  };
  const c = [0, 0, 0];
  for (const t of on) {
    const p = PAINT[model.M[t]];
    if (!p || !p.tex) continue;
    const v = [0, 1, 2].map((k) => T[t * 3 + k]);
    const ax = P[v[0] * 3], az = P[v[0] * 3 + 2], bx = P[v[1] * 3], bz = P[v[1] * 3 + 2], cx = P[v[2] * 3], cz = P[v[2] * 3 + 2];
    const det = (bz - az) * (cx - ax) - (bx - ax) * (cz - az);
    if (Math.abs(det) < 1e-9) continue;
    // Her texture's axes on the deck (x, z): which way u and v run, for the
    // normal map's tangent frame. glTF's green is up the picture, toward -v.
    let tu = null, tv = null;
    if (nrm && p.nrm) {
      const u0 = UV[v[0] * 2], w0 = UV[v[0] * 2 + 1];
      const du1 = UV[v[1] * 2] - u0, dv1 = UV[v[1] * 2 + 1] - w0, du2 = UV[v[2] * 2] - u0, dv2 = UV[v[2] * 2 + 1] - w0;
      const d = du1 * dv2 - du2 * dv1;
      if (Math.abs(d) > 1e-12) {
        const e1x = bx - ax, e1z = bz - az, e2x = cx - ax, e2z = cz - az;
        const Tx = (e1x * dv2 - e2x * dv1) / d, Tz = (e1z * dv2 - e2z * dv1) / d;
        const Bx = (e2x * du1 - e1x * du2) / d, Bz = (e2z * du1 - e1z * du2) / d;
        const lt = Math.hypot(Tx, Tz), lb = Math.hypot(Bx, Bz);
        if (lt > 1e-9 && lb > 1e-9) { tu = [Tx / lt, Tz / lt]; tv = [-Bx / lb, -Bz / lb]; }
      }
    }
    const i0 = Math.max(0, Math.floor((Math.min(az, bz, cz) - z0) / px)), i1 = Math.min(W - 1, Math.ceil((Math.max(az, bz, cz) - z0) / px));
    const j0 = Math.max(0, Math.floor((Math.min(ax, bx, cx) - x0) / px)), j1 = Math.min(H - 1, Math.ceil((Math.max(ax, bx, cx) - x0) / px));
    for (let j = j0; j <= j1; j++) for (let i = i0; i <= i1; i++) {
      const pz = z0 + (i + 0.5) * px, pxx = x0 + (j + 0.5) * px;
      const l1 = ((bz - pz) * (cx - pxx) - (bx - pxx) * (cz - pz)) / det;
      const l2 = ((cz - pz) * (ax - pxx) - (cx - pxx) * (az - pz)) / det;
      const l3 = 1 - l1 - l2;
      if (l1 < -1e-6 || l2 < -1e-6 || l3 < -1e-6) continue;
      const u = l1 * UV[v[0] * 2] + l2 * UV[v[1] * 2] + l3 * UV[v[2] * 2];
      const w = l1 * UV[v[0] * 2 + 1] + l2 * UV[v[1] * 2 + 1] + l3 * UV[v[2] * 2 + 1];
      samp(p.tex, u, w, c);
      const o = j * W + i;
      for (let k = 0; k < 3; k++) rgb[o * 3 + k] = toSrgb(c[k] * p.f[k]);
      hit[o] = 1;
      if (nrm) {
        let nx = 0, ny = 1, nz = 0;
        if (tu) {
          sampRaw(p.nrm, u, w, nc);
          const a = nc[0] * 2 - 1, b = nc[1] * 2 - 1, up = Math.max(0.05, nc[2] * 2 - 1);
          nx = a * tu[0] + b * tv[0]; nz = a * tu[1] + b * tv[1]; ny = up;
          const l = Math.hypot(nx, ny, nz);
          nx /= l; ny /= l; nz /= l;
        }
        nrm[o * 3] = nx; nrm[o * 3 + 1] = ny; nrm[o * 3 + 2] = nz;
      }
    }
  }
  console.log(`flight deck picture: ${W} x ${H} at ${px} m, ${on.length} faces at ${top} m`);
  return { rgb, hit, nrm, W, H, x0, z0, y: top, px, on };
}

/**
 * Her flight deck's faces out of `hull` ({ P, T, S? }): every face up at the
 * picture's height over it. Returns { hull, mesh } -- the hull without them,
 * and them as { pts (cm, x z), tri }.
 */
export function takeDeck(hull, pic, { near = 0.06 } = {}) {
  const P = hull.P, T = hull.T;
  const keep = [], out = [];
  for (let t = 0; t < T.length / 3; t++) {
    const v = [0, 1, 2].map((k) => T[t * 3 + k]);
    const flat = v.every((i) => Math.abs(P[i * 3 + 1] - pic.y) < near);
    const ux = P[v[1] * 3] - P[v[0] * 3], uz = P[v[1] * 3 + 2] - P[v[0] * 3 + 2];
    const wx = P[v[2] * 3] - P[v[0] * 3], wz = P[v[2] * 3 + 2] - P[v[0] * 3 + 2];
    const up = uz * wx - ux * wz > 0;
    const cx = (P[v[0] * 3] + P[v[1] * 3] + P[v[2] * 3]) / 3, cz = (P[v[0] * 3 + 2] + P[v[1] * 3 + 2] + P[v[2] * 3 + 2]) / 3;
    const i = Math.floor((cz - pic.z0) / pic.px), j = Math.floor((cx - pic.x0) / pic.px);
    const on = flat && up && i >= 0 && i < pic.W && j >= 0 && j < pic.H && pic.hit[j * pic.W + i];
    (on ? out : keep).push(t);
  }
  const mesh = flatMesh(P, T, out, 0, 0);
  // Every per-face array of hers (S, C, ...) keeps step with her faces.
  const nT = T.length / 3;
  const per = Object.keys(hull).filter((k) => k !== 'T' && hull[k] && hull[k].length === nT && typeof hull[k] !== 'string');
  const T2 = [], rest = Object.fromEntries(per.map((k) => [k, []]));
  for (const t of keep) { T2.push(T[t * 3], T[t * 3 + 1], T[t * 3 + 2]); for (const k of per) rest[k].push(hull[k][t]); }
  console.log(`flight deck: ${out.length} faces drawn with her deck's picture, ${keep.length} left in her hull`);
  return { hull: { ...hull, T: T2, ...rest }, mesh };
}

/** Faces `tris` of (P, T) as a flat mesh, points in cm about (ox, oz). */
function flatMesh(P, T, tris, ox, oz) {
  const map = new Map(), pts = [], tri = [];
  for (const t of tris) for (let k = 0; k < 3; k++) {
    const v = T[t * 3 + k];
    let w = map.get(v);
    if (w === undefined) { w = pts.length / 2; map.set(v, w); pts.push(Math.round((P[v * 3] - ox) * 100), Math.round((P[v * 3 + 2] - oz) * 100)); }
    tri.push(w);
  }
  return { pts, tri };
}

/**
 * A lift's top out of its slab, `m` ({ P, T, C, ... per-triangle arrays named
 * in `per` }), in the lift's own frame (top at y = 0). Returns the slab
 * without it and its top as { pts, tri } (base64, for `top` on a lift).
 */
export function liftTop(m, per = ['C']) {
  const P = m.P, T = m.T;
  const top = [], rest = { T: [] };
  for (const k of per) rest[k] = [];
  for (let t = 0; t < T.length / 3; t++) {
    const v = [0, 1, 2].map((k) => T[t * 3 + k]);
    const flat = v.every((i) => P[i * 3 + 1] > -0.06);
    const ux = P[v[1] * 3] - P[v[0] * 3], uz = P[v[1] * 3 + 2] - P[v[0] * 3 + 2];
    const wx = P[v[2] * 3] - P[v[0] * 3], wz = P[v[2] * 3 + 2] - P[v[0] * 3 + 2];
    if (flat && uz * wx - ux * wz > 0) top.push(t);
    else { rest.T.push(...v); for (const k of per) rest[k].push(m[k][t]); }
  }
  const { pts, tri } = flatMesh(P, T, top, 0, 0);
  return {
    slab: { ...m, ...rest },
    top: {
      pts: Buffer.from(new Int16Array(pts).buffer).toString('base64'),
      tri: Buffer.from(new Uint16Array(tri).buffer).toString('base64'),
    },
  };
}

/**
 * The picture as a JPEG data URL, for `DECK_MARKS`: her deck's grime neutral
 * grey, her markings their own paint, its colours run out past its edges a
 * few pixels so a face reaching a hair beyond what was read is not black.
 * `lift`: a floor for the deck grey's lightness (sRGB), as the build lifts it.
 */
export async function deckMarks(pic, mesh, sharp, { floor = 0, full = false, quality = 88, relief = 1 } = {}) {
  const { W, H, rgb, hit } = pic;
  const img = Buffer.alloc(W * H * 3);
  const done = new Uint8Array(hit);
  const lum = (r, g, b) => 0.2126 * r + 0.7152 * g + 0.0722 * b;
  const satK = (r, g, b, lo = 0.08, band = 0.1) => Math.max(0, Math.min(1, (Math.max(r, g, b) - Math.min(r, g, b) - lo) / band));
  // `full`: her deck in all its own detail -- grime, wear, tyre marks, scorch,
  // seams and the faint blue of her tie-down lines -- with only the tint all
  // her plain deck shares taken off (so she stays the fleet's grey), and
  // dark stretches lifted by their surroundings' lightness, not pixel by
  // pixel, so the lift does not flatten them.
  let blur = null, tint = null;
  if (full) {
    // Lightness and tint over 1.5 m round each pixel (summed tables, hit
    // pixels only): her runway's brown and her parking deck's blue are each
    // their own stretch's, and a line a few pixels across hardly moves them.
    const R = Math.max(1, Math.round(1.5 / pic.px));
    const tables = [0, 1, 2, 3].map(() => new Float64Array((W + 1) * (H + 1)));
    const C = new Float64Array((W + 1) * (H + 1)), G = new Float64Array((W + 1) * (H + 1));
    for (let j = 0; j < H; j++) for (let i = 0; i < W; i++) {
      const o = j * W + i, q = (j + 1) * (W + 1) + i + 1;
      const r = rgb[o * 3], g = rgb[o * 3 + 1], b = rgb[o * 3 + 2], l = lum(r, g, b);
      // Paint (anything well coloured) is left out of the tint, so a broad
      // painted stretch is not taken for the tint and greyed.
      const grey = hit[o] && Math.max(r, g, b) - Math.min(r, g, b) < 0.12;
      const v = [hit[o] ? l : 0, grey ? r - l : 0, grey ? g - l : 0, grey ? b - l : 0, hit[o] ? 1 : 0];
      for (let k = 0; k < 4; k++) { const T = tables[k]; T[q] = v[k] + T[q - 1] + T[q - W - 1] - T[q - W - 2]; }
      C[q] = v[4] + C[q - 1] + C[q - W - 1] - C[q - W - 2];
      G[q] = (grey ? 1 : 0) + G[q - 1] + G[q - W - 1] - G[q - W - 2];
    }
    blur = new Float32Array(W * H);
    tint = new Float32Array(W * H * 3);
    for (let j = 0; j < H; j++) for (let i = 0; i < W; i++) {
      const a = Math.max(0, i - R), b = Math.min(W, i + R + 1), c = Math.max(0, j - R), d = Math.min(H, j + R + 1);
      const box = (T) => T[d * (W + 1) + b] - T[c * (W + 1) + b] - T[d * (W + 1) + a] + T[c * (W + 1) + a];
      const n = Math.max(1, box(C)), o = j * W + i;
      blur[o] = box(tables[0]) / n;
      const ng = Math.max(1, box(G));
      for (let k = 0; k < 3; k++) tint[o * 3 + k] = box(tables[k + 1]) / ng;
    }
  }
  for (let o = 0; o < W * H; o++) {
    if (!hit[o]) continue;
    let r = rgb[o * 3], g = rgb[o * 3 + 1], b = rgb[o * 3 + 2];
    const l = lum(r, g, b);
    // Grey where there is little colour, fading in over a band so no edge.
    if (full) {
      // Paint is told by its colour off the stretch's own tint; everything
      // else keeps its own variation, the stretch's tint taken off.
      const tr = tint[o * 3], tg = tint[o * 3 + 1], tb = tint[o * 3 + 2];
      const k = satK(r - tr, g - tg, b - tb, 0.04, 0.06);
      const up = blur[o] < floor ? (floor - blur[o]) * (1 - k) : 0;
      r += up - tr * (1 - k); g += up - tg * (1 - k); b += up - tb * (1 - k);
    } else {
      const k = satK(r, g, b);
      // Lifted toward `floor` where it is dark grey, as her own build lifted it.
      const up = l < floor ? (floor - l) * (1 - k) : 0;
      r = l + (r - l) * k + up; g = l + (g - l) * k + up; b = l + (b - l) * k + up;
    }
    img[o * 3] = Math.round(Math.max(0, Math.min(1, r)) * 255);
    img[o * 3 + 1] = Math.round(Math.max(0, Math.min(1, g)) * 255);
    img[o * 3 + 2] = Math.round(Math.max(0, Math.min(1, b)) * 255);
  }
  for (let pass = 0; pass < 6; pass++) {
    const next = new Uint8Array(done);
    for (let j = 0; j < H; j++) for (let i = 0; i < W; i++) {
      const o = j * W + i;
      if (done[o]) continue;
      const s = [0, 0, 0]; let n = 0;
      for (const [di, dj] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) {
        const ii = i + di, jj = j + dj;
        if (ii < 0 || jj < 0 || ii >= W || jj >= H || !done[jj * W + ii]) continue;
        for (let k = 0; k < 3; k++) s[k] += img[(jj * W + ii) * 3 + k];
        n++;
      }
      if (!n) continue;
      for (let k = 0; k < 3; k++) img[o * 3 + k] = Math.round(s[k] / n);
      next[o] = 1;
    }
    done.set(next);
  }
  const jpg = await sharp(img, { raw: { width: W, height: H, channels: 3 } }).jpeg({ quality, mozjpeg: true }).toBuffer();
  console.log(`flight deck picture: ${(jpg.length / 1e3).toFixed(0)} kB`);
  // Her deck's relief, where deckPicture read it: normals in her own frame
  // (x, y up, z) as 0..255, `relief` scaling how far they lean.
  let nrmUrl = null;
  if (pic.nrm) {
    const nb = Buffer.alloc(W * H * 3);
    for (let o = 0; o < W * H; o++) {
      let x = pic.nrm[o * 3] * relief, y = pic.nrm[o * 3 + 1], z = pic.nrm[o * 3 + 2] * relief;
      if (!hit[o]) { x = 0; y = 1; z = 0; }
      const l = Math.hypot(x, y, z) || 1;
      nb[o * 3] = Math.round((x / l * 0.5 + 0.5) * 255);
      nb[o * 3 + 1] = Math.round((y / l * 0.5 + 0.5) * 255);
      nb[o * 3 + 2] = Math.round((z / l * 0.5 + 0.5) * 255);
    }
    const nj = await sharp(nb, { raw: { width: W, height: H, channels: 3 } }).jpeg({ quality: 92, mozjpeg: true, chromaSubsampling: '4:4:4' }).toBuffer();
    console.log(`flight deck relief: ${(nj.length / 1e3).toFixed(0)} kB`);
    nrmUrl = `data:image/jpeg;base64,${nj.toString('base64')}`;
  }
  return {
    jpg,
    marks: {
      y: pic.y, x0: +pic.x0.toFixed(3), z0: +pic.z0.toFixed(3), w: +(W * pic.px).toFixed(3), h: +(H * pic.px).toFixed(3),
      pts: Buffer.from(new Int16Array(mesh.pts).buffer).toString('base64'),
      tri: Buffer.from(new Uint32Array(mesh.tri).buffer).toString('base64'),
      pic: `data:image/jpeg;base64,${jpg.toString('base64')}`,
      ...(nrmUrl ? { nrm: nrmUrl } : {}),
    },
  };
}
