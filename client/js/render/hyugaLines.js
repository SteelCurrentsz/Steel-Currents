// The lines of the Hyuga's forecastle side, which hyuga.js plates flush up to
// her forecastle deck and build/prepare-hyuga-hull.mjs paints her hull and
// clears the model's old edge under (see FLUSH): figures only, so a build
// script can read them without drawing her.

/** Linear along a polyline of [z, v], held at its ends. */
export function along(line, z) {
  if (z <= line[0][0]) return line[0][1];
  for (let i = 1; i < line.length; i++) {
    const [z0, v0] = line[i - 1], [z1, v1] = line[i];
    if (z <= z1) return v0 + ((v1 - v0) * (z - z0)) / (z1 - z0);
  }
  return line[line.length - 1][1];
}
/**
 * Her side carried up flush to her forecastle deck. The model draws her
 * forecastle as a deckhouse standing in from her side, from the break abaft
 * her bridge to her bow, its wall wandering in and out round the 14 cm
 * casemates the Ise keeps and she was given up, with her upper deck running
 * on outside it as a ledge: a long step down her side. Here her side goes up
 * from the top of her hull to her forecastle deck, and the deck runs out
 * over the ledge to it, from the break, where its edge slants out to her
 * side as the Ise's does, to her bow, where the model's wall meets her side.
 */
export const FLUSH = {
  z0: 8, z1: 73.2,
  // The break's slanting edge, from where it meets the model's wall at `z0`
  // (x at z0, and out per metre forward), and her upper deck under it.
  slant: { x: 13.94, k: 0.5375, deck: 5.02 },
  // Her side: the outermost of her hull from 4.4 m, where it begins to round
  // over into the ledge, up -- vertical over her tumblehome amidships, and
  // out over her flare forward -- and stands on it there.
  foot: 4.4,
  side: [[6, 15.96], [8, 15.94], [11, 15.92], [12, 15.85], [13.7, 15.77], [13.8, 15.61], [13.9, 15.43], [14.05, 15.26], [15, 15.11], [17, 15.07], [19, 15.0],
    [21, 14.93], [23, 14.87], [25, 14.75], [27, 14.64], [29, 14.52], [31, 14.37], [33, 14.22], [35, 14.05], [37, 13.87],
    [39, 13.69], [40, 13.57], [42, 13.34], [44, 13.09], [45, 12.94], [47, 12.64], [49, 12.34], [50, 12.16], [52, 11.82],
    [54, 11.48], [55, 11.32], [56, 11.13], [57, 10.95], [58, 10.82], [58.5, 10.8], [59, 10.66], [60, 10.46], [62, 10.13], [64, 9.81],
    [66, 9.45], [68, 9.09], [69, 8.9], [71, 8.535], [72, 8.355], [73.2, 8.14]],
  // Her forecastle deck's height at its edge: a hand lower about the 12.7 cm
  // tub abreast her bridge, whose floor stands lower.
  deck: [[8, 7.21], [21.2, 7.21], [21.4, 7.125], [27.6, 7.125], [27.8, 7.22], [35, 7.24], [40, 7.25], [45, 7.26], [50, 7.32],
    [55, 7.38], [60, 7.43], [65, 7.48], [70, 7.52], [74, 7.56]],
  // The new deck's inner edge, in under the model's own, inboard of its wall.
  inner: [[8, 13.6], [12, 13.2], [19, 13.2], [20, 12.4], [27, 12.1], [29, 11.8], [36, 11.7], [37, 10.8], [44, 10.6],
    [49, 10.3], [50, 10.2], [52, 9.6], [55, 8.8], [56, 8.3], [58, 7.9], [61, 7.7], [74, 7.3]],
  under: 0.01, t: 0.08, lip: 0.1,
  // Her rail along the new edge, on to the model's own at her bow (`to`, [z, x]).
  rail: { in: 0.12, every: 1.6, h: [0.5, 1.0], post: 0.025, bar: 0.016, to: [74.67, 8.015] },
};
/** Her side's line under the new deck's edge: the slant, then her side. */
export const flushEdge = (z) => Math.min(along(FLUSH.side, z) + 0.015, FLUSH.slant.x + FLUSH.slant.k * (z - FLUSH.z0));
