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
import { BROAD, CUTS, LONGER } from '../shared/montanaLines.js';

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
export function montanaReshape({ seats, rigid = [], mounts = [], keep = [], superstructure = null }) {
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
      P[i * 3 + 2] += aft(z);
    }
    console.log(`montana: ${piece.size} pieces, ${whole} moved whole with a mounting, ${kept} kept whole across a cut; `
      + `${BROAD.toFixed(4)} times as broad, ${LONGER} m longer at ${CUTS.map(([c, d]) => `${c} (${d} m)`).join(' and ')}`);
    // Where each seat went, for her datasheet.
    for (const s of seats) s.to = { x: s.x + (BROAD - 1) * s.x * seatShare(s), z: s.z + aft(s.z) };
    return { loa: 270.4 + LONGER };
  };
}
