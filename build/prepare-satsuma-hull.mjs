// donotredo: the Shikishima is finished and checked (no holes, no misshapes,
// nothing extra). Leave her model and this file as they are when the ships
// are redone before release.
//
// IJN Satsuma, the "super Yamato", off the Yamato's own model -- "Yamato" by
// vvmilleriii (https://skfb.ly/pzJ8Q), under Creative Commons Attribution
// 4.0 -- drawn bigger alike in every direction (see satsuma.js), and cut
// through build/kriss-hull.mjs by the Yamato's own description
// (build/yamato-config.mjs) with every length in it grown with her.
//
// She is drawn as the Yamato's model draws itself (yamatoSkin.data.js, at
// her size): what is cut here is what the game reckons her by -- her lines,
// her decks, where her mountings stand -- and her main battery is the owner's
// own 51 cm twin turret (build/prepare-shikishima-gun.mjs), not the Yamato's
// 46 cm triples, which are cut here only for where they stood.
//
//   node build/prepare-satsuma-hull.mjs
import { prepare } from './kriss-hull.mjs';
import { yamatoConfig } from './yamato-config.mjs';

/** How much bigger than the Yamato she is, every way: as satsuma.js has it. */
export const GROW = 283 / 263;

const Y = yamatoConfig();
const grow = (v) => v * GROW;
/** A box in the Yamato's metres, in hers. */
const box = (b) => Object.fromEntries(Object.entries(b).map(([k, v]) => [k, Array.isArray(v) ? v.map(grow) : v]));
const kinds = Object.fromEntries(Object.entries(Y.kinds).map(([k, spec]) => {
  const s = { ...spec };
  if (s.boxes) s.boxes = s.boxes.map(box);
  if (s.auto) s.auto = { ...s.auto, regions: s.auto.regions.map(box), size: s.auto.size.map(grow) };
  if (s.gun) {
    const g = { ...s.gun };
    if (g.minLen) g.minLen = grow(g.minLen);
    if (g.ahead) g.ahead = grow(g.ahead);
    // Her barrels are the Yamato's grown: their test, in her metres.
    if (g.test) { const t = g.test; g.test = (p) => t({ ...p, px0: p.px0 / GROW, px1: p.px1 / GROW, py0: p.py0 / GROW, py1: p.py1 / GROW, pz0: p.pz0 / GROW, pz1: p.pz1 / GROW, face: p.face / GROW }); }
    s.gun = g;
  }
  return [k, s];
}));

await prepare({
  ...Y,
  name: 'Satsuma', script: 'build/prepare-satsuma-hull.mjs',
  out: 'client/js/render/satsumaHull.data.js',
  loa: grow(Y.loa), draught: grow(Y.draught),
  paintLines: Y.paintLines.map(grow),
  deckFallback: grow(Y.deckFallback),
  amax: Y.amax * GROW * GROW,
  rigging: { ...Y.rigging, y: grow(Y.rigging.y) },
  // Her skin is the Yamato's, drawn bigger: nothing of it written again.
  skin: null,
  kinds,
});
