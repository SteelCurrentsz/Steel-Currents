// A ship's hull drawn out to her real beam, used round a kriss-hull description
// (as raise-freeboard.mjs `raised`): for a model whose length is right and whose
// breadth is not. Her upperworks and her turrets on the centreline, inside
// `from`, stay as they are; from there out she is drawn wider by more and more,
// without a kink anywhere, till her side at `half` stands `by` metres further out.
//
//   from  metres off her centreline inside which nothing moves
//   half  her half-breadth as the model has it
//   by    metres each side is carried out
//   whole a piece no broader than this is moved, not stretched, so boats, tubs
//         and lockers keep their shape
//
// A mounting in one of her `kinds` boxes is carried out whole with its box.
export function broadened(cfg, { from, half, by, whole = 2.6 }) {
  const out = (x) => {
    const a = Math.abs(x);
    return a <= from ? x : Math.sign(x) * (a + by * ((a - from) / (half - from)) ** 1.5);
  };
  const shift = (x) => out(x) - x;
  const kinds = {}, held = [];
  for (const [k, kind] of Object.entries(cfg.kinds)) {
    kinds[k] = { ...kind, boxes: kind.boxes.map((b) => {
      const d = shift((b.x[0] + b.x[1]) / 2);
      held.push({ box: b, d });
      return { ...b, x: b.x.map((x) => x + d) };
    }) };
  }
  const prior = cfg.reshape;
  return {
    ...cfg, kinds,
    reshape: (model) => {
      const r = prior ? prior(model) : undefined;
      const { P, T } = model, nv = P.length / 3;
      const par = new Int32Array(nv), id = new Map();
      for (let i = 0; i < nv; i++) {
        const k = `${Math.round(P[i * 3] * 1000)},${Math.round(P[i * 3 + 1] * 1000)},${Math.round(P[i * 3 + 2] * 1000)}`;
        if (!id.has(k)) id.set(k, i);
        par[i] = id.get(k);
      }
      const find = (a) => { while (par[a] !== a) { par[a] = par[par[a]]; a = par[a]; } return a; };
      for (let t = 0; t < T.length; t += 3) for (const q of [T[t + 1], T[t + 2]]) { const a = find(T[t]), b = find(q); if (a !== b) par[b] = a; }
      const runs = new Map();
      for (let i = 0; i < nv; i++) {
        const k = find(i);
        let b = runs.get(k);
        if (!b) runs.set(k, b = { lo: [1e9, 1e9, 1e9], hi: [-1e9, -1e9, -1e9] });
        for (let c = 0; c < 3; c++) { b.lo[c] = Math.min(b.lo[c], P[i * 3 + c]); b.hi[c] = Math.max(b.hi[c], P[i * 3 + c]); }
      }
      let guns = 0, moved = 0;
      for (const b of runs.values()) {
        const h = held.find(({ box }) => ['x', 'y', 'z'].every((ax, c) => b.lo[c] >= box[ax][0] - 0.05 && b.hi[c] <= box[ax][1] + 0.05));
        const wide = b.hi[0] - b.lo[0];
        if (h) { b.d = h.d; guns++; } else if (wide > 0.02 && wide < whole && b.hi[2] - b.lo[2] < 12) { b.d = shift((b.lo[0] + b.hi[0]) / 2); moved++; }
      }
      for (let i = 0; i < nv; i++) { const d = runs.get(find(i)).d; P[i * 3] = d === undefined ? out(P[i * 3]) : P[i * 3] + d; }
      console.log(`beam: her sides ${by} m further out (${runs.size} pieces: ${guns} of her guns, ${moved} moved whole)`);
      return r;
    },
  };
}
