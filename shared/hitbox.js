// What a round strikes: every ship's own shape, cut from the model she is
// drawn with (build/prepare-hitboxes.mjs), laid in the sea the way she is
// drawn lying in it.
//
// She used to be a box two metres wider than her beam and as tall as her
// masts all the way along, so a shell going over her forecastle went off in
// the air above it and she was hurt by it. Now a round has hit her when its
// line meets steel of hers that can be seen, and at that point, and otherwise
// it has not: between her funnels, over her quarterdeck and past her stem it
// goes on into the sea.
//
// Her shape is upright columns, 15 to 40 cm square, each a list of the heights
// she is solid between. Her turrets, secondaries, light guns and tubes are
// pieces of their own, body and barrels, standing at the bearing and the
// elevation they are laid at.
//
// The frame is the model's: x across and z forward as localToWorld has them, y
// up from the model's own zero, a metre under the water she floats in at rest
// (as hullPointY has it).

/** The step heights are kept to, metres. */
export const Y_STEP = 0.1;

// ---------------------------------------------------------------------------
// Written down and read back
// ---------------------------------------------------------------------------

const toB64 = (bytes) => {
  let s = '';
  for (let i = 0; i < bytes.length; i += 8192) s += String.fromCharCode.apply(null, bytes.subarray(i, i + 8192));
  return btoa(s);
};

/**
 * A grid as text. Its columns in order, stern to stem and then the next line
 * of them across her -- along her a column is most like the last -- each as
 * how it differs from the one before: a count of columns the same as the
 * last, then one that is not.
 */
export function encodeGrid(G) {
  const out = [];
  const put = (v) => { while (v > 127) { out.push((v & 127) | 128); v = Math.floor(v / 128); } out.push(v); };
  const zig = (v) => put(v < 0 ? -v * 2 - 1 : v * 2);
  let was = [];
  let same = 0;
  const N = G.nx * G.nz;
  for (let q = 0; q < N; q++) {
    const c = G.cols[(q % G.nz) * G.nx + Math.floor(q / G.nz)];
    if (c.length === was.length && c.every((v, i) => v === was[i])) { same++; continue; }
    put(same); same = 0;
    put(c.length / 2);
    if (c.length === was.length) c.forEach((v, i) => zig(v - was[i]));
    else c.forEach((v, i) => zig(v - (i ? c[i - 1] : was[0] || 0)));
    was = c;
  }
  put(same);
  const head = new Uint8Array(new Float32Array([G.cell, G.nx, G.nz, G.x0, G.y0, G.z0]).buffer);
  const all = new Uint8Array(head.length + out.length);
  all.set(head); all.set(out, head.length);
  return toB64(all);
}

/** And read back: where each column's heights start in one long list of them. */
export function decodeGrid(text) {
  const raw = atob(text);
  const b = new Uint8Array(raw.length);
  for (let i = 0; i < raw.length; i++) b[i] = raw.charCodeAt(i);
  const [cell, nx, nz, x0, y0, z0] = new Float32Array(b.buffer, 0, 6);
  const n = nx * nz;
  let p = 24;
  const get = () => { let v = 0, m = 1, q; do { q = b[p++]; v += (q & 127) * m; m *= 128; } while (q & 128); return v; };
  const zig = () => { const v = get(); return v & 1 ? -(v + 1) / 2 : v / 2; };
  const cols = new Array(n);
  let was = [], top = 0, len = 0, r = 0;
  const lay = (q) => { cols[(q % nz) * nx + Math.floor(q / nz)] = was; len += was.length; };
  for (let k = 0; k < n;) {
    for (let s = get(); s > 0; s--) lay(k++);
    if (k >= n) break;
    const c = get() * 2;
    const now = new Array(c);
    if (c === was.length) for (let i = 0; i < c; i++) now[i] = was[i] + zig();
    else for (let i = 0; i < c; i++) now[i] = zig() + (i ? now[i - 1] : was[0] || 0);
    was = now;
    if (c) top = Math.max(top, now[c - 1]);
    lay(k++);
  }
  const at = new Uint32Array(n + 1), runs = new Int16Array(len);
  len = 0;
  for (let k = 0; k < n; k++) { at[k] = len; for (const v of cols[k]) runs[len++] = v; }
  at[n] = len;
  // How far from its frame's middle anything of it is, for a quick no.
  const y1 = y0 + top * Y_STEP;
  for (const x of [x0, x0 + nx * cell]) for (const y of [y0, y1]) for (const z of [z0, z0 + nz * cell]) r = Math.max(r, Math.hypot(x, y, z));
  return { cell, nx, nz, x0, y0, z0, y1, r, at, runs };
}

// ---------------------------------------------------------------------------
// The fleet's
// ---------------------------------------------------------------------------

let TEXT = null;
const SHAPES = new Map();

/** Hand over what build/prepare-hitboxes.mjs wrote. Whoever runs a battle does, before it starts. */
export function setHitboxes(all) { TEXT = all; SHAPES.clear(); }
export const hitboxesReady = () => !!TEXT;

/**
 * A class's shape, or null where there is none: a class with no model cut
 * (Monster One, who is no ship), or a battle hosted where the file could not
 * be had.
 */
export function shapeOf(cls, classes = null) {
  if (!TEXT || !cls) return null;
  let H = SHAPES.get(cls.id);
  if (H !== undefined && (!H || H.cls === cls)) return H;
  H = TEXT[cls.id] ? read(TEXT[cls.id]) : cls.custom && classes ? compose(cls, classes) : null;
  if (H) finish(H, cls);
  SHAPES.set(cls.id, H);
  return H;
}

function read(T) {
  const grids = T.grids.map(decodeGrid);
  return {
    hull: grids[T.hull] || null,
    deck: T.deck, half: T.half,
    mounts: T.mounts.map(([k, i, x, y, z, rest, body, gun = -1, gx = 0, gy = 0, gz = 0, up = 0]) => ({
      k, i, x, y, z, rest, body: grids[body] || null, gun: grids[gun] || null, gx, gy, gz, up,
    })),
  };
}

/** What is wanted of a shape quickly: how far out it goes, and its mountings' reach. */
function finish(H, cls) {
  H.cls = cls;
  H.r = H.hull ? H.hull.r : 0;
  for (const m of H.mounts) {
    m.r = Math.max(m.body ? m.body.r : 0, m.gun ? m.gun.r + Math.hypot(m.gx, m.gy, m.gz) : 0);
    H.r = Math.max(H.r, Math.hypot(m.x, m.y, m.z) + m.r);
  }
}

/** A table along her, stern to stem, read between its entries. */
function along(T, z, L) {
  const u = Math.min(1, Math.max(0, z / L + 0.5)) * (T.length - 1);
  const i = Math.min(T.length - 2, Math.floor(u));
  return T[i] + (T[i + 1] - T[i]) * (u - i);
}

/**
 * A design off the Modding screen: one ship's hull under another's upperworks,
 * with others' guns, put together as she is drawn (render/composite.js).
 */
function compose(cls, classes) {
  const bp = cls.custom.blueprint;
  const get = (id) => (id && classes[id] ? shapeOf(classes[id]) : null);
  const A = get(bp.hull), B = get(bp.superstructure);
  if (!A || !B || !A.hull || !B.hull) return null;
  const cA = classes[bp.hull], cB = classes[bp.superstructure];
  const LA = cA.hull.length, LB = cB.hull.length;
  const s = cls.custom.superScale || 1;
  const seatsOf = (c) => (c.turrets || []).map((t) => [t.x || 0, t.z, Math.max(3, (c.gun.caliber / 1000) * 9 * 1.8)]);
  const seated = (S, x, z) => S.some(([a, b, r]) => (x - a) ** 2 + (z - b) ** 2 < r * r);
  const SA = seatsOf(cA), SB = seatsOf(cB);
  const G = A.hull, U = B.hull;
  // Room over and beside her own for what is set down on her.
  const nx = G.nx, nz = G.nz, at = new Uint32Array(nx * nz + 1), runs = [];
  let top = 0;
  for (let k = 0; k < nx * nz; k++) {
    at[k] = runs.length;
    const x = G.x0 + ((k % nx) + 0.5) * G.cell, z = G.z0 + (Math.floor(k / nx) + 0.5) * G.cell;
    const d = along(A.deck, z, LA);
    const c = [];
    const cut = Math.abs(x) < along(A.half, z, LA) * 0.88 && !seated(SA, x, z) ? (d + 0.6 - G.y0) / Y_STEP : Infinity;
    for (let i = G.at[k]; i < G.at[k + 1]; i += 2) if (G.runs[i] < cut) c.push([G.runs[i], Math.min(G.runs[i + 1], cut)]);
    const bx = x / s, bz = z / s;
    const i = Math.floor((bx - U.x0) / U.cell), j = Math.floor((bz - U.z0) / U.cell);
    if (i >= 0 && j >= 0 && i < U.nx && j < U.nz && !seated(SB, bx, bz)) {
      const dB = along(B.deck, bz, LB);
      if (Math.abs(bx) < along(B.half, bz, LB) * 0.88) {
        const q = j * U.nx + i;
        for (let n = U.at[q]; n < U.at[q + 1]; n += 2) {
          const lo = Math.max(U.y0 + U.runs[n] * Y_STEP, dB + 0.6), hi = U.y0 + U.runs[n + 1] * Y_STEP;
          if (hi > lo) c.push([(d + (lo - dB) * s - G.y0) / Y_STEP, (d + (hi - dB) * s - G.y0) / Y_STEP]);
        }
      }
    }
    c.sort((a, b) => a[0] - b[0]);
    const out = [];
    for (const [a, b] of c) {
      if (out.length && a <= out[out.length - 1]) out[out.length - 1] = Math.max(out[out.length - 1], b);
      else out.push(a, b);
    }
    for (const v of out) { runs.push(Math.round(v)); top = Math.max(top, v); }
  }
  at[nx * nz] = runs.length;
  const y1 = G.y0 + top * Y_STEP;
  const hull = { ...G, at, runs: Int16Array.from(runs), y1, r: Math.max(G.r, Math.hypot(G.x0, G.z0, y1)) };
  const mounts = [];
  const put = (S, k, i, was, x, y, z, rest) => {
    const m = S && S.mounts.find((q) => q.k === was.k && q.i === was.i);
    if (m) mounts.push({ ...m, k, i, x, y, z, rest });
  };
  // Her turrets on her own barbettes, whichever ship they came off.
  const gun = classes[bp.main.gun];
  let n = 0;
  (cA.turrets || []).forEach((t, i) => {
    const guns = bp.main.slots[i];
    if (!guns || !gun) return;
    const seat = A.mounts.find((q) => q.k === 'main' && q.i === i);
    put(get(bp.main.gun), 'main', n++, { k: 'main', i: Math.max(0, gun.turrets.findIndex((q) => q.guns === guns)) },
      seat ? seat.x : t.x || 0, seat ? seat.y : along(A.deck, t.z, LA) + 1, seat ? seat.z : t.z, t.rest ?? t.angle);
  });
  const swapped = bp.superstructure !== bp.hull;
  const stand = (S, k, i, was, gunAt, spec) => {
    const m = S && S.mounts.find((q) => q.k === was.k && q.i === was.i);
    if (!m) return;
    const d = along(A.deck, spec.z, LA);
    const own = Number.isFinite(spec.my) && Number.isFinite(gunAt) ? spec.my - (gunAt - m.y) : d;
    const y = spec.deck || (swapped && own - d > 2.5) ? d : Math.max(d - 0.5, own);
    put(S, k, i, was, spec.x || 0, y, spec.z, spec.rest ?? spec.angle);
  };
  if (cls.secondary && bp.sec.gun) {
    const S = get(bp.sec.gun), f = S && S.mounts.find((q) => q.k === 'sec');
    if (f) cls.secondary.mounts.forEach((m, i) => stand(S, 'sec', i, f, classes[bp.sec.gun].secondary?.mounts?.[0]?.my, m));
  }
  let a = 0;
  (cls.aa?.guns || []).forEach((g, q) => {
    const [id, i] = bp.aa[q].gun.split(':');
    const S = get(id), spec = classes[id]?.aa?.guns?.[Number(i)]?.mounts?.[0];
    let f = null, bd = 6;
    if (S && spec) for (const m of S.mounts) {
      const d = m.k === 'aa' ? Math.hypot(m.x - (spec.x || 0), m.z - spec.z) : Infinity;
      if (d < bd) { bd = d; f = m; }
    }
    for (const m of g.mounts) { if (f) stand(S, 'aa', a, f, spec.my, m); a++; }
  });
  if (cls.torpedoes && bp.torp.gun) {
    const S = get(bp.torp.gun), f = S && S.mounts.find((q) => q.k === 'torp');
    if (f) cls.torpedoes.mounts.forEach((m, i) => stand(S, 'torp', i, f, classes[bp.torp.gun].torpedoes?.mounts?.[0]?.my, m));
  }
  return { hull, mounts, deck: A.deck, half: A.half };
}

// ---------------------------------------------------------------------------
// A line against it
// ---------------------------------------------------------------------------

/**
 * The first of a grid a line from A to B meets: `{ t, n }`, how far along it
 * (0 to 1) and which way the face it met looks (0 a side, 1 an end, 2 up, -2
 * down), or null.
 */
export function lineIntoGrid(G, ax, ay, az, bx, by, bz) {
  const dx = bx - ax, dy = by - ay, dz = bz - az;
  // The part of it over the grid at all.
  let t0 = 0, t1 = 1, face = null;
  const slab = (o, d, lo, hi, n) => {
    if (Math.abs(d) < 1e-9) return o >= lo && o <= hi;
    let a = (lo - o) / d, b = (hi - o) / d;
    if (a > b) { const q = a; a = b; b = q; }
    if (a > t0) { t0 = a; face = n; }
    if (b < t1) t1 = b;
    return t0 <= t1;
  };
  const c = G.cell;
  if (!slab(ay, dy, G.y0, G.y1, dy < 0 ? 2 : -2)) return null;
  if (!slab(ax, dx, G.x0, G.x0 + G.nx * c, 0)) return null;
  if (!slab(az, dz, G.z0, G.z0 + G.nz * c, 1)) return null;
  let i = Math.min(G.nx - 1, Math.max(0, Math.floor((ax + dx * t0 - G.x0) / c)));
  let k = Math.min(G.nz - 1, Math.max(0, Math.floor((az + dz * t0 - G.z0) / c)));
  const si = dx > 0 ? 1 : -1, sk = dz > 0 ? 1 : -1;
  const di = Math.abs(dx) < 1e-9 ? Infinity : c / Math.abs(dx), dk = Math.abs(dz) < 1e-9 ? Infinity : c / Math.abs(dz);
  let ni = di === Infinity ? Infinity : (G.x0 + (i + (dx > 0 ? 1 : 0)) * c - ax) / dx;
  let nk = dk === Infinity ? Infinity : (G.z0 + (k + (dz > 0 ? 1 : 0)) * c - az) / dz;
  let t = t0;
  if (face === null) face = Math.abs(dx) > Math.abs(dz) ? 0 : 1;
  for (;;) {
    const out = Math.min(ni, nk, t1);
    const q = k * G.nx + i, a = G.at[q], b = G.at[q + 1];
    if (b > a) {
      const y = (ay + dy * t - G.y0) / Y_STEP, w = (ay + dy * out - G.y0) / Y_STEP;
      if (dy <= 0) {
        for (let j = b - 2; j >= a; j -= 2) {
          if (G.runs[j] > y) continue;
          if (G.runs[j + 1] >= y) return { t, n: face };
          if (G.runs[j + 1] >= w) return { t: Math.min(out, t + (out - t) * (y - G.runs[j + 1]) / (y - w)), n: 2 };
          break;
        }
      } else {
        for (let j = a; j < b; j += 2) {
          if (G.runs[j + 1] < y) continue;
          if (G.runs[j] <= y) return { t, n: face };
          if (G.runs[j] <= w) return { t: Math.min(out, t + (out - t) * (G.runs[j] - y) / (w - y)), n: -2 };
          break;
        }
      }
    }
    if (out >= t1) return null;
    if (ni <= nk) { t = ni; ni += di; i += si; face = 0; if (i < 0 || i >= G.nx) return null; } else { t = nk; nk += dk; k += sk; face = 1; if (k < 0 || k >= G.nz) return null; }
  }
}

/** How high she stands over a point of her plan, in the model's frame, or -Infinity off her. */
export function topAt(H, x, z) {
  const G = H.hull;
  if (!G) return -Infinity;
  const i = Math.floor((x - G.x0) / G.cell), k = Math.floor((z - G.z0) / G.cell);
  if (i < 0 || k < 0 || i >= G.nx || k >= G.nz) return -Infinity;
  const q = k * G.nx + i;
  return G.at[q + 1] > G.at[q] ? G.y0 + G.runs[G.at[q + 1] - 1] * Y_STEP : -Infinity;
}

/** Whether there is steel of her at a point of the model's frame. */
export function solidAt(G, x, y, z) {
  const i = Math.floor((x - G.x0) / G.cell), k = Math.floor((z - G.z0) / G.cell);
  if (i < 0 || k < 0 || i >= G.nx || k >= G.nz) return false;
  const q = k * G.nx + i, v = (y - G.y0) / Y_STEP;
  for (let j = G.at[q]; j < G.at[q + 1]; j += 2) if (G.runs[j] <= v && G.runs[j + 1] >= v) return true;
  return false;
}

/**
 * A world point in the frame of a ship lying at `P` ({ x, y, z, h, p, r }: the
 * renderer's position, heading, pitch and roll, turned in that order).
 */
export function intoShip(P, x, y, z) {
  const sh = Math.sin(P.h), ch = Math.cos(P.h), sp = Math.sin(P.p), cp = Math.cos(P.p), sr = Math.sin(P.r), cr = Math.cos(P.r);
  x -= P.x; y -= P.y; z -= P.z;
  const x1 = x * ch - z * sh, z1 = x * sh + z * ch;
  const y2 = y * cp + z1 * sp, z2 = -y * sp + z1 * cp;
  return { x: x1 * cr + y2 * sr, y: -x1 * sr + y2 * cr, z: z2 };
}

/** And back out. */
export function outOfShip(P, x, y, z) {
  const sh = Math.sin(P.h), ch = Math.cos(P.h), sp = Math.sin(P.p), cp = Math.cos(P.p), sr = Math.sin(P.r), cr = Math.cos(P.r);
  const x1 = x * cr - y * sr, y1 = x * sr + y * cr;
  const y2 = y1 * cp - z * sp, z2 = y1 * sp + z * cp;
  return { x: P.x + x1 * ch + z2 * sh, y: P.y + y2, z: P.z - x1 * sh + z2 * ch };
}

/**
 * The first of her a line meets, both ends in her own frame. `lay(k, i)` says
 * how a mounting of hers stands: `{ a, e }`, its bearing and elevation, null
 * for as it is stowed, or false if it is not there any more. `keep(z)` is
 * false along a length of her that is gone. Returns
 * `{ t, x, y, z, n, k, i }` -- `k`, `i` the mounting it met, if one -- or null.
 */
export function lineIntoShape(H, a, b, lay = null, keep = null) {
  const dx = b.x - a.x, dy = b.y - a.y, dz = b.z - a.z;
  const L2 = dx * dx + dy * dy + dz * dz || 1e-9;
  const near = (x, y, z, r) => {
    const t = Math.min(1, Math.max(0, ((x - a.x) * dx + (y - a.y) * dy + (z - a.z) * dz) / L2));
    return (a.x + dx * t - x) ** 2 + (a.y + dy * t - y) ** 2 + (a.z + dz * t - z) ** 2 <= r * r;
  };
  if (!near(0, 0, 0, H.r)) return null;
  let best = null;
  const take = (h, k = null, i = -1) => {
    if (!h || (best && h.t >= best.t)) return;
    const z = a.z + dz * h.t;
    if (keep && !keep(z)) return;
    best = { t: h.t, x: a.x + dx * h.t, y: a.y + dy * h.t, z, n: h.n, k, i };
  };
  if (H.hull) {
    let from = 0;
    // Through a length that is gone, and on into what is left of her.
    for (let go = 0; go < 60; go++) {
      const h = lineIntoGrid(H.hull, a.x + dx * from, a.y + dy * from, a.z + dz * from, b.x, b.y, b.z);
      if (!h) break;
      h.t = from + h.t * (1 - from);
      if (keep && !keep(a.z + dz * h.t)) { from = h.t + H.hull.cell / Math.sqrt(L2); if (from >= 1) break; continue; }
      take(h);
      break;
    }
  }
  for (const m of H.mounts) {
    if (!near(m.x, m.y, m.z, m.r)) continue;
    const l = lay ? lay(m.k, m.i) : null;
    if (l === false) continue;
    const yaw = l ? l.a : m.rest, up = l && l.e != null ? l.e : m.up;
    const s = Math.sin(yaw), c = Math.cos(yaw);
    const turn = (p) => { const x = p.x - m.x, z = p.z - m.z; return [x * c - z * s, p.y - m.y, x * s + z * c]; };
    const p = turn(a), q = turn(b);
    if (m.body) take(lineIntoGrid(m.body, ...p, ...q), m.k, m.i);
    if (m.gun) {
      const se = Math.sin(up), ce = Math.cos(up);
      const tip = ([x, y, z]) => { x -= m.gx; y -= m.gy; z -= m.gz; return [x, y * ce - z * se, y * se + z * ce]; };
      take(lineIntoGrid(m.gun, ...tip(p), ...tip(q)), m.k, m.i);
    }
  }
  return best;
}
