// USS Montana made from the Iowa's model (see build/prepare-montana-hull.mjs
// and shared/montanaLines.js), worked on the model in the Iowa's metres
// before any of her is cut (kriss-hull.mjs `reshape`), so her cut and her
// mountings come out of it as the Iowa's do out of hers.
//
// The model is in pieces -- some eighteen thousand of them, each a run of
// faces joined at their corners: a deck plate, a length of rail, a gun tub, a
// leg of a mast -- and every piece is moved whole or drawn out whole:
//
//   1. Broader. Every point of her goes BROAD times as far out from her
//      centreline, but for what is round and turns, which keeps its shape and
//      is carried out with the deck under it. Each of her mountings -- a
//      turret, a 5"/38 twin, a quad Bofors, an Oerlikon, a screw -- is moved
//      whole, out to BROAD times as far as its seat stands from her
//      centreline (`seats`); and about each seat, out to `r[0]` from it, her
//      decks, her tubs and her barbettes are moved with it, unwidened, and
//      from `r[0]` to `r[1]` drawn out by less and less of it, so that a
//      barbette stays round under its turret and a tub round about its gun.
//   2. Longer. She is parted at each of CUTS, square across, and everything
//      abaft it moved that many metres aft. The cuts are where nothing of her
//      but plain plating, deck and rails runs across (see
//      build/prepare-montana-hull.mjs), so every face across one is a plain
//      run of plate, rail or wire, and is drawn long. A mounting goes with its
//      seat, and so does anything lying wholly within the inner radius of a
//      seat -- the round plate a gun stands on -- so a cut beside a gun
//      leaves it round; and what stands across a cut and must not be drawn
//      out stays whole on its side of it (`keep`).
//   3. Centred again on her new length.
//
// Every face of hers is one of the model's own, moved, or drawn longer
// across a cut.
import { BROAD, CUTS, LONGER, SHIFT, BARBETTE3, montanaZ } from '../shared/montanaLines.js';

const inBox = (b, lo, hi, slack) => ['x', 'y', 'z'].every((ax, c) => !b[ax] || (lo[c] >= b[ax][0] - slack && hi[c] <= b[ax][1] + slack));
const smooth = (a, b, v) => { const t = Math.min(1, Math.max(0, (v - a) / (b - a))); return t * t * (3 - 2 * t); };

/**
 * `seats`: [{ x, z, r: [inner, outer] }] -- every mounting's seat, and how far
 * about it what it stands on is kept round. `rigid`: [{ box, x, z }] -- what
 * lies wholly in `box` is a mounting found by a box (a turret, a screw), moved
 * whole as if seated at (x, z). `mounts`: [{ nodes, seats }] -- pieces made
 * only of the model's pieces `nodes` are a mounting each, moved whole with the
 * nearest of `seats` (within 3 m). `keep`: [{ box, z }] -- what lies wholly in
 * `box` is moved as if it stood at z along her.
 */
export function montanaReshape({ seats, rigid = [], mounts = [], keep = [], superstructure = null, turret2 = null }) {
  return (m) => {
    const { P, NS, T } = m;
    const nv = P.length / 3, nf = T.length / 3;

    // ---- her pieces: runs of faces joined at their corners -------------------
    const id = new Map(), pid = new Int32Array(nv);
    for (let i = 0; i < nv; i++) {
      const k = `${Math.round(P[i * 3] * 1000)},${Math.round(P[i * 3 + 1] * 1000)},${Math.round(P[i * 3 + 2] * 1000)}`;
      let q = id.get(k);
      if (q === undefined) id.set(k, q = id.size);
      pid[i] = q;
    }
    const par = Int32Array.from({ length: id.size }, (_, i) => i);
    const find = (a) => { while (par[a] !== a) { par[a] = par[par[a]]; a = par[a]; } return a; };
    for (let t = 0; t < nf; t++) {
      const a = find(pid[T[t * 3]]);
      for (let k = 1; k < 3; k++) { const b = find(pid[T[t * 3 + k]]); if (b !== a) par[b] = a; }
    }
    const piece = new Map();
    for (let t = 0; t < nf; t++) {
      const r = find(pid[T[t * 3]]);
      let p = piece.get(r);
      if (!p) piece.set(r, p = { lo: [Infinity, Infinity, Infinity], hi: [-Infinity, -Infinity, -Infinity], nodes: new Set() });
      p.nodes.add(m.L[t]);
      for (let k = 0; k < 3; k++) {
        const v = T[t * 3 + k];
        for (let c = 0; c < 3; c++) { p.lo[c] = Math.min(p.lo[c], P[v * 3 + c]); p.hi[c] = Math.max(p.hi[c], P[v * 3 + c]); }
      }
    }

    // ---- what is moved whole ---------------------------------------------------
    // A piece moved whole carries where it is seated: { x, z } for its
    // breadth and its length alike, or { z } for its length only.
    let whole = 0, kept = 0;
    // A mounting drawn in the model's own pieces is many runs of faces --
    // gunhouse, barrels, sights -- touching: gathered into one, then seated
    // by where the whole of it stands.
    for (const kind of mounts) {
      const runs = [...piece.values()].filter((p) => !p.seat && [...p.nodes].every((n) => kind.nodes.includes(n)));
      const up = runs.map((_, i) => i);
      const top = (a) => { while (up[a] !== a) { up[a] = up[up[a]]; a = up[a]; } return a; };
      const touch = (a, b) => [0, 1, 2].every((c) => a.lo[c] - 0.1 <= b.hi[c] && b.lo[c] - 0.1 <= a.hi[c]);
      for (let i = 0; i < runs.length; i++) for (let j = i + 1; j < runs.length; j++) if (touch(runs[i], runs[j])) up[top(j)] = top(i);
      const groups = new Map();
      runs.forEach((p, i) => { const g = top(i); if (!groups.has(g)) groups.set(g, { runs: [], lo: [Infinity, Infinity, Infinity], hi: [-Infinity, -Infinity, -Infinity] }); const q = groups.get(g); q.runs.push(p); for (let c = 0; c < 3; c++) { q.lo[c] = Math.min(q.lo[c], p.lo[c]); q.hi[c] = Math.max(q.hi[c], p.hi[c]); } });
      for (const g of groups.values()) {
        // Seated where its middle is, or failing that its foot: a gun with
        // its barrels run out over one side has its middle off its seat.
        let best = null, bd = Infinity;
        for (const s of kind.seats) {
          const inside = s.x >= g.lo[0] - 0.5 && s.x <= g.hi[0] + 0.5 && s.z >= g.lo[2] - 0.5 && s.z <= g.hi[2] + 0.5;
          const d = Math.hypot(s.x - (g.lo[0] + g.hi[0]) / 2, s.z - (g.lo[2] + g.hi[2]) / 2);
          if (inside && d < bd) { bd = d; best = s; }
        }
        if (!best) continue;
        // A mounting up on her superstructure goes with it, not out with her
        // side.
        best.high = g.lo[1] > (superstructure ? superstructure.deck : Infinity);
        for (const p of g.runs) p.seat = best;
        whole += g.runs.length;
      }
    }
    // What lies wholly within a seat's inner radius -- the plate under a gun,
    // its tub -- goes with that seat. It is not drawn across there anyway.
    for (const p of piece.values()) {
      if (p.seat) continue;
      const s = seats.find((q) => [p.lo[0], p.hi[0]].every((x) => [p.lo[2], p.hi[2]].every((z) => Math.hypot(x - q.x, z - q.z) <= q.r[0] + 0.3)));
      if (s) { p.seat = s; whole++; }
    }
    for (const p of piece.values()) {
      if (p.seat) continue;
      const box = rigid.find((b) => inBox(b.box, p.lo, p.hi, 0.5));
      if (box) { p.seat = { x: box.x, z: box.z }; whole++; continue; }
      const k = keep.find((b) => inBox(b.box, p.lo, p.hi, 0.3));
      if (k) { p.along = k.z; kept++; }
    }
    // And anything short that a cut runs through with a corner of it close
    // by -- a boat on her deck whose bow or stern just reaches across -- goes
    // whole to the side of the cut its middle is on: drawn out, its end would
    // be a wedge ten metres long. Plain plating and rails running across have
    // no corner near the cut, or are long, and are drawn out.
    const short = new Set();
    for (let i = 0; i < nv; i++) {
      const z = P[i * 3 + 2];
      if (!CUTS.some(([c]) => Math.abs(z - c) < 0.35)) continue;
      const p = piece.get(find(pid[i]));
      if (!p || p.seat || p.along !== undefined || short.has(p)) continue;
      if (p.hi[2] - p.lo[2] < 15 && CUTS.some(([c]) => p.lo[2] < c - 0.02 && p.hi[2] > c + 0.02)) short.add(p);
    }
    // And what stands up on her superstructure and reaches aft over a cut
    // from forward of it -- roof plates overhanging her deckhouse, the arm and
    // braces off her forward funnel's after face -- though none of its corners
    // is near: it is fitted to what is forward of the cut and stays with it.
    const high = new Set();
    for (const p of piece.values()) {
      if (p.seat || p.along !== undefined || short.has(p)) continue;
      if (p.lo[1] >= 13 && p.hi[2] - p.lo[2] < 20 && CUTS.some(([c]) => p.lo[2] < c && p.hi[2] > c)) high.add(p);
    }
    // And what stands high just abaft a cut, wholly on that side of it but
    // within 3 m: it is fitted to her forward funnel and its deckhouse, all of
    // which is forward of the cut there -- a spar off the funnel's after side.
    for (const p of piece.values()) {
      if (p.seat || p.along !== undefined || short.has(p)) continue;
      if (p.lo[1] >= 17 && CUTS.some(([c]) => p.hi[2] <= c && p.lo[2] >= c - 3)) high.add(p);
    }
    // With them what is small and sits on them, wholly to one side: the post
    // on the arm's end.
    const touch = (a, b) => [0, 1, 2].every((c) => a.lo[c] - 0.05 <= b.hi[c] && b.lo[c] - 0.05 <= a.hi[c]);
    for (let grew = true; grew;) {
      grew = false;
      for (const p of piece.values()) {
        if (p.seat || p.along !== undefined || short.has(p) || high.has(p)) continue;
        if (Math.max(p.hi[0] - p.lo[0], p.hi[1] - p.lo[1], p.hi[2] - p.lo[2]) > 2 || p.lo[1] < 13) continue;
        if ([...high].some((q) => touch(p, q))) { high.add(p); grew = true; }
      }
    }
    // A wire run down to them from abaft the cut keeps hold of them: its end
    // on them goes with them, and the wire is drawn out.
    const near = (v, q) => [0, 1, 2].every((c) => P[v * 3 + c] >= q.lo[c] - 0.1 && P[v * 3 + c] <= q.hi[c] + 0.1);
    const held = new Map();
    for (const p of piece.values()) {
      if (p.seat || p.along !== undefined || high.has(p)) continue;
      const d = [0, 1, 2].map((c) => p.hi[c] - p.lo[c]).sort((a, b) => a - b);
      if (d[1] > 0.15 || d[2] < 1) continue;
      const on = [...high].filter((q) => touch(p, q));
      if (on.length) held.set(p, on);
    }
    for (const p of high) {
      p.along = Math.max(...[...high].filter((q) => touch(p, q) || q === p).map((q) => q.hi[2]));
      kept++;
    }
    for (const p of short) {
      p.along = (p.lo[2] + p.hi[2]) / 2;
      kept++;
    }

    // ---- her after group: moved aft whole ------------------------------------------
    // Turret III and what stands abaft it on her quarterdeck (SHIFT): each
    // seat in it, and every piece of no great size lying wholly in it.
    const inBand = (x, z) => z >= SHIFT.z[0] && z <= SHIFT.z[1] && Math.abs(x) <= SHIFT.x;
    let shifted = 0;
    for (const p of piece.values()) {
      if (p.lo[1] < SHIFT.floor) continue;
      if (p.seat) { if (inBand(p.seat.x ?? 0, p.seat.z)) { p.shift = SHIFT.d; shifted++; } continue; }
      if (p.along !== undefined) continue;
      if (Math.max(p.hi[0] - p.lo[0], p.hi[2] - p.lo[2]) > 20) continue;
      if (inBand(p.lo[0], p.lo[2]) && inBand(p.hi[0], p.hi[2])) { p.shift = SHIFT.d; shifted++; }
    }
    if (process.env.SHIFTDUMP) {
      const out = [...piece.values()].filter((p) => p.shift && !p.seat).map((p) => [p.lo, p.hi].map((v) => v.map((c) => c.toFixed(2)).join(',')).join(' .. '));
      console.log(out.length, out.filter((_, i) => i % Math.ceil(out.length / 60) === 0).join('\n'));
    }

    // ---- her superstructure: the Iowa's breadth --------------------------------
    // What stands up off her main deck in `superstructure.z` ([aft, fore]) is
    // the Iowa's breadth, not broadened: her hull and her main deck are drawn
    // out under and round it. Within 0.6 m of the Iowa's deck edge a point goes
    // out by more and more of her broadening, all of it at the edge, so her
    // rails, chocks and deck-edge guns go out with her side; and forward of
    // `z[1]` the whole of her is broadened again over 4 m. Every point by the
    // same rule, so nothing joined is torn apart -- and anything small (under
    // 3 m) by the rule at its middle, whole, so a fitting is not sheared.
    const SUP = superstructure;
    const half = new Map(), bin = (z) => Math.round(z * 2);
    if (SUP) for (let i = 0; i < nv; i++) {
      const y = P[i * 3 + 1];
      if (y < SUP.floor - 0.6 || y > SUP.deck + 0.3) continue;
      const k = bin(P[i * 3 + 2]), x = Math.abs(P[i * 3]);
      if (x > (half.get(k) ?? 0)) half.set(k, x);
    }
    // Her edge at each half metre, gaps filled from the nearest measured.
    if (SUP) {
      const ks = [...half.keys()].sort((a, b) => a - b);
      for (let k = ks[0]; k <= ks[ks.length - 1]; k++) {
        if (half.has(k)) continue;
        let d = 1; while (!half.has(k - d) && !half.has(k + d)) d++;
        half.set(k, Math.max(half.get(k - d) ?? 0, half.get(k + d) ?? 0));
      }
    }
    // How much of her broadening a point at (x, y, z) takes: 0 to 1.
    const share = (x, y, z) => {
      if (!SUP || y < SUP.floor || z < SUP.z[0]) return 1;
      const inside = z <= SUP.z[1] ? 1 : 1 - smooth(SUP.z[1], SUP.z[1] + 4, z);
      if (!inside) return 1;
      const e = half.get(bin(z)) ?? 0;
      return 1 - inside * (1 - smooth(e - 0.6, e - 0.1, Math.abs(x)));
    };
    // A mounting up on her superstructure goes with it; one on her main deck
    // goes out with her side.
    const seatShare = (s) => (s.high ? share(s.x, Infinity, s.z) : 1);

    // ---- 1: broader --------------------------------------------------------------
    const moved = new Uint8Array(nv);
    const off = (x, y, z) => {
      // How far out a point goes: BROAD times as far, but about a seat less of
      // that, down to its seat's own move within the seat's inner radius.
      let w = 1, sx = 0;
      for (const s of seats) {
        const d = Math.hypot(x - s.x, z - s.z);
        if (d >= s.r[1]) continue;
        const ws = smooth(s.r[0], s.r[1], d);
        if (ws < w) { w = ws; sx = s.x * seatShare(s); }
      }
      const f = share(x, y, z);
      return [(BROAD - 1) * (w * x * f + (1 - w) * sx), w * f];
    };
    for (let i = 0; i < nv; i++) {
      const p = piece.get(find(pid[i]));
      if (!p || moved[i]) continue;
      moved[i] = 1;
      let dx, w;
      if (p.seat) { dx = (BROAD - 1) * p.seat.x * seatShare(p.seat); w = 0; }
      // Small things (a boat, a locker, a cradle) move whole, by where they stand,
      // so one lying across her deck edge isn't sheared.
      else if (Math.max(p.hi[0] - p.lo[0], p.hi[1] - p.lo[1]) < 4 && p.hi[2] - p.lo[2] < 12) {
        dx = off((p.lo[0] + p.hi[0]) / 2, p.lo[1], (p.lo[2] + p.hi[2]) / 2)[0]; w = 0;
      } else [dx, w] = off(P[i * 3], P[i * 3 + 1], P[i * 3 + 2]);
      P[i * 3] += dx;
      // Her normals with her: drawn out across, a face leans less across.
      const k = 1 + (BROAD - 1) * w;
      const nx = NS[i * 3] / k, ny = NS[i * 3 + 1], nz = NS[i * 3 + 2], l = Math.hypot(nx, ny, nz) || 1;
      NS[i * 3] = nx / l; NS[i * 3 + 1] = ny / l; NS[i * 3 + 2] = nz / l;
    }

    // ---- 2: longer, 3: centred again ---------------------------------------------
    const aft = (z) => CUTS.reduce((s, [c, d]) => (z < c ? s - d : s), 0) + LONGER / 2;
    for (let i = 0; i < nv; i++) {
      const p = piece.get(find(pid[i]));
      if (!p) continue;
      let z = p.seat ? p.seat.z : p.along !== undefined ? p.along : P[i * 3 + 2];
      const on = held.get(p)?.find((q) => near(i, q));
      if (on) z = on.along;
      P[i * 3 + 2] += aft(z) - (p.shift ?? 0);
    }
    // ---- 4: her No.3's barbette, drawn as Turret II's ---------------------------
    // Turret II's barbette as the model has it (BARBETTE3): a plated ring
    // `r` across its radius from her deck up to `wall` over it, a collar `r2`
    // across up to `top` over it, and plated over until her No.3 is drawn on
    // it; painted as his, standing as high over her deck as his over his.
    {
      const { UV, N } = m;
      const b = BARBETTE3, z2 = montanaZ(b.from);
      const deckAt = (z0) => {
        // Her main deck about the ring there: the lowest flat face over 2 m,
        // under each of eight points round it.
        const at = (px, pz) => {
          let y = Infinity;
          for (let t = 0; t < nf; t++) {
            const v = [T[t * 3], T[t * 3 + 1], T[t * 3 + 2]];
            const ny = v.reduce((s, i) => s + NS[i * 3 + 1], 0) / 3;
            if (Math.abs(ny) < 0.95) continue; // (her decks are wound either way up)
            const [a, b2, c] = v.map((i) => [P[i * 3], P[i * 3 + 1], P[i * 3 + 2]]);
            const d = (b2[0] - a[0]) * (c[2] - a[2]) - (c[0] - a[0]) * (b2[2] - a[2]);
            if (Math.abs(d) < 1e-9) continue;
            const u = ((px - a[0]) * (c[2] - a[2]) - (c[0] - a[0]) * (pz - a[2])) / d;
            const w = ((b2[0] - a[0]) * (pz - a[2]) - (px - a[0]) * (b2[2] - a[2])) / d;
            if (u < 0 || w < 0 || u + w > 1) continue;
            const h = a[1] + u * (b2[1] - a[1]) + w * (c[1] - a[1]);
            if (h > 2 && h < 7) y = Math.min(y, h);
          }
          return y;
        };
        let y = Infinity;
        for (let k = 0; k < 8; k++) y = Math.min(y, at(Math.sin(k * Math.PI / 4) * (b.r2 + 0.4), z0 + Math.cos(k * Math.PI / 4) * (b.r2 + 0.4)));
        return y;
      };
      const d2 = deckAt(z2), d3 = deckAt(b.z);
      if (!Number.isFinite(d2 + d3)) throw new Error(`No.3's barbette: no deck found (${d2}, ${d3})`);
      // His paint: a face of his barbette's side.
      let ref = -1;
      for (let t = 0; t < nf && ref < 0; t++) {
        const v = [T[t * 3], T[t * 3 + 1], T[t * 3 + 2]];
        if (Math.abs(v.reduce((s, i) => s + NS[i * 3 + 1], 0) / 3) > 0.2) continue;
        if (v.every((i) => Math.abs(Math.hypot(P[i * 3], P[i * 3 + 2] - z2) - b.r) < 0.15 && P[i * 3 + 1] > d2 + 0.3 && P[i * 3 + 1] < d2 + b.wall)) ref = t;
      }
      if (ref < 0) throw new Error("No.3's barbette: Turret II's side not found");
      const SEG = 64, nv0 = P.length / 3;
      const pt = (r, a, y, nx, ny, nz) => {
        P.push(Math.sin(a) * r, y, b.z + Math.cos(a) * r); NS.push(nx, ny, nz);
        if (N) N.push(nx, ny, nz);
        if (UV) UV.push((a * r) / 4, y / 4);
        return P.length / 3 - 1;
      };
      const face = (i, j, k) => { T.push(i, j, k); for (const q of ['G', 'L', 'M']) if (m[q]) m[q].push(m[q][ref]); };
      // A band of her side, from y0 to y1 at radius r, looking out.
      const band = (r, y0, y1) => {
        for (let s = 0; s < SEG; s++) {
          const a0 = (s / SEG) * 2 * Math.PI, a1 = ((s + 1) / SEG) * 2 * Math.PI;
          const q = [[a0, y0], [a1, y0], [a1, y1], [a0, y1]].map(([a, y]) => pt(r, a, y, Math.sin(a), 0, Math.cos(a)));
          face(q[0], q[2], q[1]); face(q[0], q[3], q[2]);
        }
      };
      // A flat ring from r0 out to r1 at y, looking up (or down).
      const ring = (r0, r1, y, up) => {
        for (let s = 0; s < SEG; s++) {
          const a0 = (s / SEG) * 2 * Math.PI, a1 = ((s + 1) / SEG) * 2 * Math.PI;
          const q = [[r0, a0], [r1, a0], [r1, a1], [r0, a1]].map(([r, a]) => pt(r, a, y, 0, up ? 1 : -1, 0));
          if (up) { face(q[0], q[1], q[2]); face(q[0], q[2], q[3]); } else { face(q[0], q[2], q[1]); face(q[0], q[3], q[2]); }
        }
      };
      band(b.r, d3 - 0.05, d3 + b.wall + b.rise);
      ring(b.r, b.r2, d3 + b.wall + b.rise, false);
      band(b.r2, d3 + b.wall + b.rise, d3 + b.top + b.rise);
      ring(0.001, b.r2, d3 + b.top + b.rise, true);
      console.log(`montana: No.3's barbette at ${b.z}, ${b.r}/${b.r2} m, her deck ${d3.toFixed(2)} (his ${d2.toFixed(2)}), ${P.length / 3 - nv0} points`);

      // ---- 5: her No.3, Turret II drawn again ----------------------------------------
      // Every face the cut takes for Turret II (`turret2`, her metres), turned
      // end for end about his pivot onto hers, raised as her barbette is.
      if (turret2) {
        const box = turret2, lift = d3 - d2 + b.rise;
        const inB = (bx, x, y, zz, e = 0.02) => [x, y, zz].every((v, c) => { const r = bx['xyz'[c]]; return !r || (v >= r[0] - e && v <= r[1] + e); });
        const his = [], lo = new Map(), hi = new Map();
        for (let t = 0; t < nf; t++) {
          const r = find(pid[T[t * 3]]);
          if (!lo.has(r)) { lo.set(r, [Infinity, Infinity, Infinity]); hi.set(r, [-Infinity, -Infinity, -Infinity]); }
          const l = lo.get(r), h = hi.get(r);
          for (let j = 0; j < 3; j++) { const i = T[t * 3 + j]; for (let k = 0; k < 3; k++) { l[k] = Math.min(l[k], P[i * 3 + k]); h[k] = Math.max(h[k], P[i * 3 + k]); } }
        }
        // Nothing wholly below his gunhouse's floor: the rails and bits on her
        // deck about his barbette, which hers is drawn over.
        const under = (t) => box.back && hi.get(find(pid[T[t * 3]]))[1] <= box.back.floor;
        for (let t = 0; t < nf; t++) {
          const v = [T[t * 3], T[t * 3 + 1], T[t * 3 + 2]];
          if (!v.every((i) => inB(box, P[i * 3], P[i * 3 + 1], P[i * 3 + 2]))) continue;
          const c = [0, 1, 2].map((k) => v.reduce((s, i) => s + P[i * 3 + k], 0) / 3);
          if (box.not && box.not.some((n) => inB(n, ...c, 0))) continue;
          // Not the plating on her deck forward of his gunhouse, under his
          // barrels: only what turns with him.
          if (c[2] - z2 > 4.5 && c[1] < 8.5) continue;
          if (under(t)) continue;
          his.push(t);
        }
        // and the pieces his gunhouse's back is drawn in, which run on abaft
        // the box (it stops short of them, as they don't turn on the Iowa):
        // every piece the box reaches into that lies wholly within `back`.
        if (box.back) {
          const took = new Set(his), reach = new Set();
          for (let t = 0; t < nf; t++) {
            const v = [T[t * 3], T[t * 3 + 1], T[t * 3 + 2]];
            if (v.some((i) => inB(box, P[i * 3], P[i * 3 + 1], P[i * 3 + 2]))) reach.add(find(pid[v[0]]));
          }
          // (not Turret I's roof fittings, ahead, that reach down into it)
          const more = new Set([...reach].filter((r) => inBox(box.back, lo.get(r), hi.get(r), 0.02) &&
            lo.get(r)[2] < z2 + 12));
          let n = 0;
          for (let t = 0; t < nf; t++) {
            if (took.has(t) || !more.has(find(pid[T[t * 3]]))) continue;
            const c = [0, 1, 2].map((k) => [0, 1, 2].reduce((s, j) => s + P[T[t * 3 + j] * 3 + k], 0) / 3);
            if (c[2] - z2 > 4.5 && c[1] < 8.5) continue;
            if (box.not && box.not.some((q) => inB(q, ...c, 0))) continue;
            if (under(t)) continue;
            his.push(t); n++;
          }
          console.log(`montana: No.3 takes ${n} faces more, of ${more.size} pieces of his gunhouse`);
        }
        const map = new Map();
        const at = (i) => {
          if (map.has(i)) return map.get(i);
          P.push(-P[i * 3], P[i * 3 + 1] + lift, b.z - (P[i * 3 + 2] - z2));
          NS.push(-NS[i * 3], NS[i * 3 + 1], -NS[i * 3 + 2]);
          if (N) N.push(-N[i * 3], N[i * 3 + 1], -N[i * 3 + 2]);
          if (UV) UV.push(UV[i * 2], UV[i * 2 + 1]);
          map.set(i, P.length / 3 - 1);
          return P.length / 3 - 1;
        };
        for (const t of his) {
          T.push(at(T[t * 3]), at(T[t * 3 + 1]), at(T[t * 3 + 2]));
          for (const q of ['G', 'L', 'M']) if (m[q]) m[q].push(m[q][t]);
        }
        console.log(`montana: No.3, ${his.length} faces of Turret II's, at ${b.z}, raised ${lift.toFixed(2)} m`);
      }

      // ---- 6: her No.4's roof cleared -----------------------------------------
      // What lay wholly in `clear` on the Iowa, on Turret III's roof: moved
      // with her No.4, so found by its pieces.
      const gone = new Set();
      for (const [r, p] of piece) if (p.shift && b.clear.some((q) => inBox(q, p.lo, p.hi, 0.02))) gone.add(r);
      // Kept faces packed down in place.
      let off = 0, w = 0;
      const all = T.length / 3;
      for (let t = 0; t < all; t++) {
        if (t < nf && gone.has(find(pid[T[t * 3]]))) { off++; continue; }
        T[w * 3] = T[t * 3]; T[w * 3 + 1] = T[t * 3 + 1]; T[w * 3 + 2] = T[t * 3 + 2];
        for (const q of ['G', 'L', 'M']) if (m[q]) m[q][w] = m[q][t];
        w++;
      }
      T.length = w * 3;
      for (const q of ['G', 'L', 'M']) if (m[q]) m[q].length = w;
      console.log(`montana: No.4's roof cleared, ${gone.size} pieces, ${off} faces`);
    }

    console.log(`montana: ${piece.size} pieces, ${whole} moved whole with a mounting, ${kept} kept whole across a cut; `
      + `${BROAD.toFixed(4)} times as broad, ${LONGER} m longer at ${CUTS.map(([c, d]) => `${c} (${d} m)`).join(' and ')}`);
    // Where each seat went, for her datasheet.
    for (const s of seats) s.to = { x: s.x + (BROAD - 1) * s.x * seatShare(s), z: s.z + aft(s.z) - (inBand(s.x, s.z) ? SHIFT.d : 0) };
    console.log(`montana: ${shifted} pieces of her after group moved ${SHIFT.d} m further aft`);
    return { loa: 270.4 + LONGER };
  };
}
