// donotredo: the Satsuma is finished and checked (no holes, no misshapes,
// nothing extra). Leave her model and this file as they are when the ships
// are redone before release.
//
// The Satsuma made from the Shikishima's model (see build/prepare-satsuma2-hull.mjs):
// her fore part left as the Shikishima's, and her after part lengthened, to
// carry a second twin 51 cm turret aft, superfiring over her No.3.
//
// Worked on the model in her own metres, before any of her is cut
// (kriss-hull.mjs `reshape`), so her cut and her skin come out of it alike:
//
//   1. She is cut through, square across, just forward of No.3's barbette,
//      and everything abaft the cut -- No.3, her quarterdeck, her stern, her
//      screws and rudders -- is moved `insert` metres aft. What stands
//      across the cut over her deck and stays where it is (`fixed`: her after
//      15.5 cm, its barrels laid aft over the cut, and its barbette) is
//      neither cut nor moved nor drawn into the gap.
//   2. The gap is closed with copies of the slice of her just forward of the
//      cut, `slab` metres long, where she is plain deck and plating: her
//      shape there, run on. Each copy of her side (`hull`) is painted as she
//      is `insert` metres further forward -- its picture taken off her own
//      faces there -- so her plating, its paint and its weathering run on
//      as the length of her forward of the cut, not one slice of them over
//      and over; and her deck as her deck was where it lies before she was
//      parted, abreast her No.3, run aft to the middle of the gap and back
//      (forward of her deck is her superstructure's and her deckhouses'
//      footings, not planking).
//   3. No.2's barbette and turret, as the model draws them, are drawn again
//      abaft her after superstructure, turned to face aft and raised to fire
//      over No.3, as No.2 fires over No.1: her No.4.
//   4. Her after 15.5 cm is raised (`lift`), its barbette drawn up taller,
//      to fire over her No.4 as the Shikishima's fires over No.3.
//   5. She is centred again on her new length.
//
// Every face of hers is still one of the model's own faces, or a piece of one
// cut square across; only where they are is changed.

/**
 * `cut` (her metres, before she is lengthened) is where she is parted, and
 * the forward end of the slice copied into the gap is `cut + slab`.
 * `no2` is No.2's seat ({ z, y }); `no4` where her No.4's seat comes
 * ({ z, y }, in her metres once lengthened, before she is centred again);
 * `loa` her length over all once lengthened; `barbette` the radius about
 * No.2 that its barbette stands inside, every point of it, in the model's
 * pieces `ring` (besides the turret's own piece); `drop` the model's pieces
 * she does not carry, and `clear` boxes ({ x, y, z, nodes }) of what she
 * does not carry drawn into her other pieces; `fixed` boxes, the same, of
 * what stays where it is; and `deck2` / `deck4` the height
 * of her deck about each; `turret` the model's piece that draws No.2;
 * `hull` the model's pieces her plating and her deck are (her deck
 * about `deckAt` m up); and `lift`
 * ({ x, z, r, from, top, by, nodes, whole, cap }) what is raised: the
 * pieces `whole` by `by`, and in `nodes` every point within `r` of (x, z)
 * over `from` (below `cap`) -- those over `top` by `by`, those between
 * drawn up.
 */
export function satsumaReshape({ deckAt = Infinity, cut, slab, insert, no2, no4, barbette = 0, deck2, deck4, turret, ring = [], drop = [], clear = [], fixed = [], hull = [], lift = null, wire = -1, loa, also = [] }) {
  return (m) => {
    const { P, NS, UV } = m;
    const N = m.N;
    const addV = (x, y, z, nx, ny, nz, u, v) => {
      P.push(x, y, z); NS.push(nx, ny, nz); UV.push(u, v); if (N) N.push(0, 1, 0);
      return P.length / 3 - 1;
    };
    const tri = (t) => [m.T[t * 3], m.T[t * 3 + 1], m.T[t * 3 + 2]];
    const meta = (t) => ({ G: m.G[t], L: m.L[t], M: m.M[t], S: still ? still[t] : 0 });
    let still = null, still2 = null;
    let T2 = [], G2 = [], L2 = [], M2 = [];
    const push = (a, b, c, d) => { T2.push(a, b, c); G2.push(d.G); L2.push(d.L); M2.push(d.M); if (still2) still2.push(d.S || 0); };
    const commit = () => {
      m.T = T2; m.G = G2; m.L = L2; m.M = M2; T2 = []; G2 = []; L2 = []; M2 = [];
      if (still2) { still = still2; still2 = []; }
    };

    // ---- 0: what she does not carry ---------------------------------------
    // (The Shikishima's after 15.5 cm turret and its barbette stand where
    // her No.4 comes.)
    const inside = (b, t) => {
      if (b.nodes && !b.nodes.includes(m.L[t])) return false;
      const c = [0, 1, 2].map((k) => tri(t).reduce((q, i) => q + P[i * 3 + k] / 3, 0));
      return ['x', 'y', 'z'].every((a, k) => !b[a] || (c[k] >= b[a][0] && c[k] <= b[a][1]));
    };
    {
      const gone = new Set(drop);
      const n0 = m.T.length / 3;
      for (let t = 0; t < n0; t++) {
        if (gone.has(m.L[t]) || clear.some((b) => inside(b, t))) continue;
        const v = tri(t); push(v[0], v[1], v[2], meta(t));
      }
      commit();
    }
    // ---- her after 15.5 cm raised ------------------------------------------
    if (lift) {
      const up = new Set(), whole = new Set(lift.whole || []), nodes = new Set(lift.nodes || []);
      for (let t = 0; t < m.T.length / 3; t++) {
        const L = m.L[t];
        if (!whole.has(L) && !nodes.has(L)) continue;
        for (const i of tri(t)) {
          const x = P[i * 3], y = P[i * 3 + 1], z = P[i * 3 + 2];
          if (whole.has(L) || (Math.hypot(x - lift.x, z - lift.z) < lift.r && y > lift.from && y < (lift.cap ?? Infinity))) up.add(i);
        }
      }
      const k = (lift.top - lift.from + lift.by) / (lift.top - lift.from);
      for (const i of up) {
        const y = P[i * 3 + 1];
        P[i * 3 + 1] = y >= lift.top ? y + lift.by : lift.from + (y - lift.from) * k;
      }
      console.log(`Satsuma: ${up.size} points of her after 15.5 cm raised ${lift.by} m`);
    }
    // A run of her rigging or her rails longer than the slice is drawn out
    // over the gap, not cut into it.
    const zs = (t) => tri(t).map((i) => P[i * 3 + 2]);
    const long = (t) => m.L[t] === wire && Math.max(...zs(t)) - Math.min(...zs(t)) > slab;
    // What stays where it is: marked once, and the mark carried with each
    // face through the cuts (a fixed face is never cut).
    still = Uint8Array.from({ length: m.T.length / 3 }, (_, t) => (fixed.some((b) => inside(b, t)) ? 1 : 0));
    still2 = [];

    // ---- split every face across z = plane ---------------------------------
    const lerpV = (a, b, plane) => {
      const za = P[a * 3 + 2], zb = P[b * 3 + 2], u = (plane - za) / (zb - za);
      const L = (arr, n, k) => arr[a * n + k] + (arr[b * n + k] - arr[a * n + k]) * u;
      let nx = L(NS, 3, 0), ny = L(NS, 3, 1), nz = L(NS, 3, 2);
      const l = Math.hypot(nx, ny, nz);
      if (l > 1e-9) { nx /= l; ny /= l; nz /= l; }
      return addV(L(P, 3, 0), L(P, 3, 1), plane, nx, ny, nz, L(UV, 2, 0), L(UV, 2, 1));
    };
    function split(plane) {
      const edge = new Map();
      const mid = (a, b) => {
        const k = a < b ? `${a}_${b}` : `${b}_${a}`;
        if (!edge.has(k)) edge.set(k, lerpV(a, b, plane));
        return edge.get(k);
      };
      const n = m.T.length / 3;
      let made = 0;
      for (let t = 0; t < n; t++) {
        const v = tri(t), d = meta(t);
        const s = v.map((i) => Math.sign(P[i * 3 + 2] - plane));
        if (!(s.includes(1) && s.includes(-1)) || long(t) || still[t]) { push(v[0], v[1], v[2], d); continue; }
        made++;
        // Walk the polygon round, putting in a point where an edge crosses.
        const fore = [], aft = [];
        for (let k = 0; k < 3; k++) {
          const a = v[k], b = v[(k + 1) % 3], sa = s[k], sb = s[(k + 1) % 3];
          if (sa >= 0) fore.push(a);
          if (sa <= 0) aft.push(a);
          if (sa * sb < 0) { const c = mid(a, b); fore.push(c); aft.push(c); }
        }
        for (const poly of [fore, aft]) for (let k = 1; k + 1 < poly.length; k++) push(poly[0], poly[k], poly[k + 1], d);
      }
      commit();
      return made;
    }
    const zc = (t) => (P[m.T[t * 3] * 3 + 2] + P[m.T[t * 3 + 1] * 3 + 2] + P[m.T[t * 3 + 2] * 3 + 2]) / 3;
    const copyTri = (t, f) => {
      const out = tri(t).map((i) => {
        const [x, y, z, nx, ny, nz] = f(P[i * 3], P[i * 3 + 1], P[i * 3 + 2], NS[i * 3], NS[i * 3 + 1], NS[i * 3 + 2]);
        return addV(x, y, z, nx, ny, nz, UV[i * 2], UV[i * 2 + 1]);
      });
      return out;
    };

    // ---- 1 and 2: part her, move her after part aft, fill the gap ----------
    const s1 = split(cut), s2 = split(cut + slab);
    const n = m.T.length / 3;
    // Her plating and her deck as they are (before anything is moved), to
    // take each copy's picture off: by the metre along her.
    const HULL = new Set(hull), byZ = new Map();
    const fnorm = (t) => {
      const [a, b, c] = tri(t);
      const ux = P[b * 3] - P[a * 3], uy = P[b * 3 + 1] - P[a * 3 + 1], uz = P[b * 3 + 2] - P[a * 3 + 2];
      const vx = P[c * 3] - P[a * 3], vy = P[c * 3 + 1] - P[a * 3 + 1], vz = P[c * 3 + 2] - P[a * 3 + 2];
      const nx = uy * vz - uz * vy, ny = uz * vx - ux * vz, nz = ux * vy - uy * vx, l = Math.hypot(nx, ny, nz) || 1;
      return [nx / l, ny / l, nz / l];
    };
    const NRM = new Map();
    for (let t = 0; t < n; t++) {
      if (!HULL.has(m.L[t]) || still[t]) continue;
      NRM.set(t, fnorm(t));
      const z = zs(t);
      for (let b = Math.floor(Math.min(...z)); b <= Math.floor(Math.max(...z)); b++) {
        if (!byZ.has(b)) byZ.set(b, []);
        byZ.get(b).push(t);
      }
    }
    // Her picture at (x, y, z) on a face lying as `nrm` does: off the face of
    // hers there that lies the same way and is nearest.
    let found = 0, missed = 0;
    // (Failing a face lying the same way there -- a ledge of hers that runs
    // out forward -- off her side there, as it is seen from abeam.)
    const pictureAt = (x, y, z, nrm, mat, reach = 3) => {
      const best = faceAt(x, y, z, nrm, mat, false, reach) || faceAt(x, y, z, nrm, mat, true, reach);
      if (best) found++; else missed++;
      return best;
    };
    const faceAt = (x, y, z, nrm, mat, abeam, reach = 3) => {
      const flat = !abeam && Math.abs(nrm[1]) > 0.7;
      // across (a, b) the face is seen; `c` the way it is seen along.
      const [ia, ib, ic] = flat ? [0, 2, 1] : [1, 2, 0];
      const p = [x, y, z];
      let best = null, bd = reach;
      for (const t of byZ.get(Math.floor(z)) || []) {
        if (m.M[t] !== mat) continue;
        const fn = NRM.get(t);
        if (abeam ? Math.abs(fn[0]) < 0.3 || Math.sign(fn[0]) !== Math.sign(x) : flat ? Math.abs(fn[1]) < 0.5 || Math.sign(fn[1]) !== Math.sign(nrm[1]) : Math.abs(fn[0]) < 0.3 || Math.sign(fn[0]) !== Math.sign(nrm[0])) continue;
        const [a, b, c] = tri(t);
        const A = [P[a * 3 + ia], P[a * 3 + ib]], B = [P[b * 3 + ia], P[b * 3 + ib]], C = [P[c * 3 + ia], P[c * 3 + ib]];
        const d = (B[1] - C[1]) * (A[0] - C[0]) + (C[0] - B[0]) * (A[1] - C[1]);
        if (Math.abs(d) < 1e-12) continue;
        const w1 = ((B[1] - C[1]) * (p[ia] - C[0]) + (C[0] - B[0]) * (p[ib] - C[1])) / d;
        const w2 = ((C[1] - A[1]) * (p[ia] - C[0]) + (A[0] - C[0]) * (p[ib] - C[1])) / d;
        const w3 = 1 - w1 - w2;
        if (w1 < -1e-4 || w2 < -1e-4 || w3 < -1e-4) continue;
        const along = w1 * P[a * 3 + ic] + w2 * P[b * 3 + ic] + w3 * P[c * 3 + ic];
        const off = Math.abs(along - p[ic]);
        if (off < bd) {
          bd = off;
          best = [w1 * UV[a * 2] + w2 * UV[b * 2] + w3 * UV[c * 2], w1 * UV[a * 2 + 1] + w2 * UV[b * 2 + 1] + w3 * UV[c * 2 + 1]];
          // and its picture anywhere across the plane it lies in
          best.across = (q) => {
            const v1 = ((B[1] - C[1]) * (q[ia] - C[0]) + (C[0] - B[0]) * (q[ib] - C[1])) / d;
            const v2 = ((C[1] - A[1]) * (q[ia] - C[0]) + (A[0] - C[0]) * (q[ib] - C[1])) / d;
            const v3 = 1 - v1 - v2;
            return [v1 * UV[a * 2] + v2 * UV[b * 2] + v3 * UV[c * 2], v1 * UV[a * 2 + 1] + v2 * UV[b * 2 + 1] + v3 * UV[c * 2 + 1]];
          };
        }
      }
      return best;
    };
    const copies = Math.round(insert / slab);
    if (Math.abs(copies * slab - insert) > 1e-6 || copies % 2) throw new Error('the slice must go into the gap an even number of times');
    let moved = 0, filled = 0;
    const sideAt = new Map();
    for (let t = 0; t < n; t++) {
      const v = tri(t), d = meta(t), z = zc(t);
      if (still[t]) { push(v[0], v[1], v[2], d); continue; }
      if (long(t)) {
        const w = copyTri(t, (x, y, zz, nx, ny, nz) => [x, y, zz < cut ? zz - insert : zz, nx, ny, nz]);
        push(w[0], w[1], w[2], d); moved++;
        continue;
      }
      if (z < cut) {
        // Abaft the cut: her own points, moved aft (each her own copy, so a
        // point on the cut shared with the fore part is not dragged with it).
        const w = copyTri(t, (x, y, zz, nx, ny, nz) => [x, y, zz - insert, nx, ny, nz]);
        push(w[0], w[1], w[2], d); moved++;
        continue;
      }
      push(v[0], v[1], v[2], d);
      if (z < cut + slab) {
        const paint = HULL.has(m.L[t]) ? fnorm(t) : null;
        // Her side, bilge and bottom in each slice drawn a little long, 1.5 cm
        // past either end, so the slices overlap: the slice is cut out of
        // her at two places, and where she curves the two sections are not
        // the same line, so slices butted end to end left a hairline crack
        // at every joint, seen from afar as a pale seam down her side.
        const lap = paint && paint[1] < 0.7 ? 1 + 0.03 / slab : 1, mid = cut + slab / 2;
        for (let k = 1; k <= copies; k++) {
          const w = copyTri(t, (x, y, zz, nx, ny, nz) => [x, y, mid + (zz - mid) * lap - k * slab, nx, ny, nz]);
          if (paint) {
            // Her side painted as she is `insert` metres forward of where it
            // lies; her deck as hers was there before she was lengthened
            // (the deck about her No.3, under her No.4's barbette in her),
            // run aft from the cut to halfway and back again, so that it
            // meets her deck unbroken at either end of the gap.
            // (her deck, not the ledge along the top of her belt)
            const deck = paint[1] > 0.7 && Math.min(...tri(t).map((i) => P[i * 3 + 1])) > deckAt - 1.5;
            const src = (zp) => { const q = cut - zp; return cut - Math.min(q, insert - q); };
            // (A face of her deck painted whole off the one face of hers
            // under its middle, not each corner off its own: the deck's
            // picture is in pieces, and a face across two would be smeared
            // over what lies between them.)
            let uv;
            if (deck) {
              const c = [0, 1, 2].map((k) => w.reduce((q, i) => q + P[i * 3 + k] / 3, 0));
              const zc0 = src(c[2]);
              const at = pictureAt(c[0], c[1], zc0, paint, m.M[t]);
              uv = at ? w.map((i) => at.across([P[i * 3], P[i * 3 + 1], P[i * 3 + 2] - c[2] + zc0])) : [null];
            } else {
              // Her side corner by corner, off her plating `insert` forward
              // of it: one picture for each point, whichever face it is a
              // corner of, so that her slices meet without a step in their
              // pictures (where two faces either side of a slice took the
              // same point off two pieces of her picture, the step drew a
              // pale seam down her side at every slice, seen from afar).
              uv = w.map((i) => {
                const key = `${m.M[t]}|${Math.round(P[i * 3] * 1000)},${Math.round(P[i * 3 + 1] * 1000)},${Math.round(P[i * 3 + 2] * 1000)}`;
                if (!sideAt.has(key)) sideAt.set(key, pictureAt(P[i * 3], P[i * 3 + 1], P[i * 3 + 2] + insert, paint, m.M[t]));
                return sideAt.get(key);
              });
            }
            // (A face whose corners fell on pieces of her picture far apart
            // -- her bilge keel's, run out from her plating forward of it --
            // stretched across all between them, a smear of stripes: such a
            // face keeps the slice's own picture.)
            const spread = (q) => Math.max(...[[0, 1], [1, 2], [0, 2]].map(([a, b]) => Math.hypot(q[a][0] - q[b][0], q[a][1] - q[b][1])));
            if (!deck && uv.every(Boolean) && spread(uv) > 3 * spread(w.map((i) => [UV[i * 2], UV[i * 2 + 1]])) + 0.01) uv = [null];
            if (uv.every(Boolean)) w.forEach((i, j) => { UV[i * 2] = uv[j][0]; UV[i * 2 + 1] = uv[j][1]; });
          }
          push(w[0], w[1], w[2], d); filled++;
        }
      }
    }
    commit();

    // ---- 3: No.2 drawn again as her No.4 -----------------------------------
    // Whatever of No.2 stands over her deck within its barbette, and the
    // whole of the turret's own piece: turned end for end about its seat,
    // set on No.4's, its barbette drawn up from her deck there to the seat.
    const top2 = no2.y, top4 = no4.y;
    const raise = (y) => (y >= top2 ? y + (top4 - top2) : deck4 + ((y - deck2) * (top4 - deck4)) / (top2 - deck2));
    const n2 = m.T.length / 3;
    let no4Faces = 0;
    for (let t = 0; t < n2; t++) {
      const v = tri(t);
      let cy = 0;
      for (const i of v) cy += P[i * 3 + 1] / 3;
      const mine = m.L[t] === turret || (ring.includes(m.L[t]) && cy > deck2 + 0.05
        && v.every((i) => Math.hypot(P[i * 3], P[i * 3 + 2] - no2.z) < barbette));
      if (!mine) continue;
      const w = copyTri(t, (x, y, z, nx, ny, nz) => [-x, raise(y), no4.z - (z - no2.z), -nx, ny, -nz]);
      push(w[0], w[1], w[2], meta(t)); no4Faces++;
    }
    for (let t = 0; t < n2; t++) { const v = tri(t); push(v[0], v[1], v[2], meta(t)); }
    // (No.4's faces first: the list is otherwise in the model's order.)
    commit();

    console.log(`Satsuma: the gap painted off her own plating and deck forward of it at ${found} points (${missed} not found, left as the slice is)`);
    // ---- 5: centred on her new length --------------------------------------
    for (let i = 2; i < P.length; i += 3) P[i] += insert / 2;

    // ---- 6: what more she carries -------------------------------------------
    // Each of `also` ({ x, z, r, nodes, pick, to, move, within }, her metres
    // once centred): every face of the model's pieces `nodes` standing wholly
    // within `r` of (x, z) that `pick` (its points, its centre) takes, drawn
    // again moved by each [dx, dy, dz] of `to` -- or, with `move`, moved
    // there and no longer where it was; and with `within`, only those of
    // them within that of (x, z) drawn again (the rest only taken away).
    let alsoFaces = 0;
    for (const a of also) {
      const nodes = new Set(a.nodes);
      const n6 = m.T.length / 3, gone = new Set();
      for (let t = 0; t < n6; t++) {
        if (!nodes.has(m.L[t]) || still[t]) continue;
        const v = tri(t).map((i) => [P[i * 3], P[i * 3 + 1], P[i * 3 + 2]]);
        if (!v.every((p) => Math.hypot(p[0] - a.x, p[2] - a.z) < a.r)) continue;
        const c = [0, 1, 2].map((k) => (v[0][k] + v[1][k] + v[2][k]) / 3);
        if (a.pick && !a.pick(v, c)) continue;
        if (a.move) gone.add(t);
        if (a.within && !v.every((p) => Math.hypot(p[0] - a.x, p[2] - a.z) < a.within)) continue;
        for (const [dx, dy, dz] of a.to) {
          const w = copyTri(t, (x, y, z, nx, ny, nz) => [x + dx, y + dy, z + dz, nx, ny, nz]);
          T2.push(...w); G2.push(m.G[t]); L2.push(m.L[t]); M2.push(m.M[t]); still2.push(0);
          alsoFaces++;
        }
      }
      const T3 = T2, G3 = G2, L3 = L2, M3 = M2, S3 = still2;
      T2 = []; G2 = []; L2 = []; M2 = []; still2 = [];
      for (let t = 0; t < n6; t++) if (!gone.has(t)) { const v = tri(t); push(v[0], v[1], v[2], meta(t)); }
      T2.push(...T3); G2.push(...G3); L2.push(...L3); M2.push(...M3); still2.push(...S3);
      commit();
    }
    if (also.length) console.log(`Satsuma: ${alsoFaces} faces of what more she carries drawn`);
    console.log(`Satsuma: parted at ${cut} m (${s1} faces cut, ${s2} at the slice), ${moved} faces moved ${insert} m aft,`
      + ` ${filled} drawn into the gap in ${copies} slices, ${no4Faces} drawn as her No.4`);
    return { loa };
  };
}
