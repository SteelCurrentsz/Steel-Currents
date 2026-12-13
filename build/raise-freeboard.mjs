// A ship's hull made taller above her waterline, her draught left as it is:
// used as (or in) a kriss-hull `reshape`, in her own metres, her waterline at
// y = 0. Her side between her waterline and `deck` (her lowest deck edge) is
// drawn out to `deck + by`, and everything above it -- decks, turrets,
// superstructure -- is lifted `by` whole, so nothing over her deck changes
// shape. Nothing under her waterline moves.
//
//   by    metres she is made taller
//   deck  height of her lowest deck edge, over which nothing is stretched
export function raiseFreeboard(model, { by, deck }) {
  const P = model.P;
  for (let i = 1; i < P.length; i += 3) {
    const y = P[i];
    if (y > 0) P[i] = y + by * Math.min(1, y / deck);
  }
  console.log(`freeboard: her hull ${by} m taller above her waterline (stretched up to ${deck} m, lifted whole over it)`);
}

/**
 * Her whole kriss-hull description made taller with her: the reshape added,
 * and every height it gives in her own metres -- each box's or region's `y`,
 * a deck run's `y`, `rigging.y`, `deckFallback` -- moved as her model is, so
 * her mountings are still cut where they now stand.
 */
export function raised(cfg, { by, deck }) {
  const f = (y) => (y > 0 ? +(y + by * Math.min(1, y / deck)).toFixed(3) : y);
  const walk = (v) => {
    if (Array.isArray(v)) return v.map(walk);
    if (!v || typeof v !== 'object') return v;
    const out = {};
    for (const [k, x] of Object.entries(v)) {
      if (k === 'y' && typeof x === 'number') out[k] = f(x);
      else if (k === 'y' && Array.isArray(x) && x.length === 2 && x.every((n) => typeof n === 'number')) out[k] = x.map(f);
      else out[k] = walk(x);
    }
    return out;
  };
  const prior = cfg.reshape;
  return {
    ...walk(cfg),
    ...(cfg.deckFallback ? { deckFallback: f(cfg.deckFallback) } : {}),
    reshape: (model) => { const r = prior ? prior(model) : undefined; raiseFreeboard(model, { by, deck }); return r; },
  };
}
