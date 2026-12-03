// IJN Satsuma (the class `satsuma2`): bigger again than the Shikishima (the
// class `satsuma`, see build/prepare-satsuma-hull.mjs), on the same hull --
// the Yamato's own model, "Yamato" by vvmilleriii (https://skfb.ly/pzJ8Q),
// under Creative Commons Attribution 4.0 -- with her lines kept, but drawn
// longer and wider than the Shikishima's rather than bigger alike every way:
// longer for the fourth twin 51 cm turret she is to carry (eight guns in four
// twins, where the Shikishima has six in three), and a little wider for it.
//
//                Satsuma    Shikishima   Yamato
//   over all     305 m      283 m        263 m
//   beam          44.0 m     41.9 m       38.9 m
//   draught       11.4 m     11.2 m       10.4 m
//
// Cut through build/kriss-hull.mjs by the Yamato's own description
// (build/yamato-config.mjs), every box in it moved to her size -- along her,
// across her and up her each by its own measure.
//
//   node build/prepare-satsuma2-hull.mjs
import { prepare } from './kriss-hull.mjs';
import { yamatoConfig } from './yamato-config.mjs';

const Y = yamatoConfig();
/** Her size against the Yamato's: along her, across her, and up her. */
export const SATSUMA2_GROW = { z: 305 / 263, x: 44.0 / 38.9, y: 11.4 / 10.4 };
const G = SATSUMA2_GROW;
const ax = { x: G.x, y: G.y, z: G.z };
/** A box in the Yamato's metres, in hers. */
const box = (b) => Object.fromEntries(Object.entries(b).map(([k, v]) => [k, Array.isArray(v) && ax[k] ? v.map((n) => n * ax[k]) : v]));
const across = (G.x + G.z) / 2;
const kinds = Object.fromEntries(Object.entries(Y.kinds).map(([k, spec]) => {
  const s = { ...spec };
  if (s.boxes) s.boxes = s.boxes.map(box);
  if (s.auto) s.auto = { ...s.auto, regions: s.auto.regions.map(box), size: s.auto.size.map((n) => n * across) };
  if (s.gun) {
    const g = { ...s.gun };
    if (g.minLen) g.minLen *= G.z;
    // Her barrels are the Yamato's drawn to her size: their test, in the Yamato's metres.
    if (g.test) { const t = g.test; g.test = (p) => t({ ...p, px0: p.px0 / G.x, px1: p.px1 / G.x, py0: p.py0 / G.y, py1: p.py1 / G.y, pz0: p.pz0 / G.z, pz1: p.pz1 / G.z, face: p.face / G.z }); }
    s.gun = g;
  }
  return [k, s];
}));

await prepare({
  ...Y,
  name: 'Satsuma', script: 'build/prepare-satsuma2-hull.mjs',
  out: 'client/js/render/satsuma2Hull.data.js',
  // Drawn to her length first, alike every way, and then brought to her beam
  // and her depth about her centreline and her waterline (`squash`): so the
  // draught given here is the one that, squashed, floats her at 11.4 m.
  loa: 305, draught: 11.4 * G.z / G.y,
  squash: [G.x / G.z, G.y / G.z],
  paintLines: Y.paintLines.map((n) => n * G.y),
  deckFallback: Y.deckFallback * G.y,
  amax: Y.amax * G.x * G.z,
  rigging: { ...Y.rigging, y: Y.rigging.y * G.y },
  // Her skin is to be drawn from the Yamato's when she is put together.
  skin: null,
  kinds,
});
