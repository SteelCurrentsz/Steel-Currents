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
//      cut, `slab` metres long, where she is plain deck and plating: so her
//      planking runs on, and her side, its paint and its weathering, are
//      drawn as the model draws them, not stretched.
//   3. No.2's barbette and turret, as the model draws them, are drawn again
//      abaft her after superstructure, turned to face aft and raised to fire
//      over No.3, as No.2 fires over No.1: her No.4.
//   4. She is centred again on her new length.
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
 * of her deck about each; `turret` the model's piece that draws No.2.
 */
export function satsumaReshape({ cut, slab, insert, no2, no4, barbette = 0, deck2, deck4, turret, ring = [], drop = [], clear = [], fixed = [], wire = -1, loa }) {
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
    const copies = Math.round(insert / slab);
    if (Math.abs(copies * slab - insert) > 1e-6) throw new Error('the slice must go into the gap a whole number of times');
    let moved = 0, filled = 0;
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
        for (let k = 1; k <= copies; k++) {
          const w = copyTri(t, (x, y, zz, nx, ny, nz) => [x, y, zz - k * slab, nx, ny, nz]);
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

    // ---- 4: centred on her new length --------------------------------------
    for (let i = 2; i < P.length; i += 3) P[i] += insert / 2;
    console.log(`Satsuma: parted at ${cut} m (${s1} faces cut, ${s2} at the slice), ${moved} faces moved ${insert} m aft,`
      + ` ${filled} drawn into the gap in ${copies} slices, ${no4Faces} drawn as her No.4`);
    return { loa };
  };
}
