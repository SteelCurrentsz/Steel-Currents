// The lines of the Ise's casemate deck, which ise.js draws over her battery
// and build/prepare-ise-hull.mjs paints her hull under (see CASEMATES):
// figures only, so a build script can read them without drawing her.

/**
 * The inner wall of her battery: from the deck the guns stand on to the deck
 * over them, inboard of every gun's shield however it is trained -- a metre
 * and a half in from the middle of each -- from where the battery opens abaft
 * her funnel to where it closes at No.2's barbette. [z, x] along her, port
 * side; the starboard is its mirror.
 */
export const BATTERY_WALL = {
  y0: 4.3,
  line: [[-9.2, 9.5], [4.8, 9.7], [10.0, 11.0], [19.2, 11.0], [26.5, 10.9], [34.2, 10.5], [41.2, 9.9], [49.0, 8.9], [54.8, 7.2], [57.8, 6.4]],
};
/**
 * Her casemate deck. The model draws her forecastle deck, from abaft her
 * funnel to her bow, narrower than her hull: it stops a metre or two in from
 * her side, and her side stops at her upper deck under it, so that her
 * battery stood in an open trench down her length, the guns in the open with
 * the inner wall behind them standing free. She was not built so: her side
 * went straight up to her forecastle deck, and her 14 cm fired out of ports
 * in it. So it is drawn here: her forecastle deck carried out to her side
 * (`roof`, [z, y] of its planking, a centimetre or two under the model's own
 * where the two overlap), her side carried up to it (`side`, [z, x] of her
 * plating at her upper deck, where her hull's round of gunwale stops), a
 * slant she ends on abaft it (`well`), and a port in her side for each gun,
 * as long as its barrel sweeps her side over its arc (worked out from her
 * mountings, see `ports`) and from `sill` up to the deck over it.
 */
export const CASEMATES = {
  z0: -1.65, z1: 69.6, foot: 4.0, sill: 5.3, t: 0.08, under: 0.008,
  // Her forecastle deck's planking, half a centimetre under the model's own:
  // it is drawn barely over her 14 cm's shields, at 6.97 m abreast her bridge.
  roof: [[-9.2, 7.115], [-4.6, 7.115], [-4.0, 6.982], [19, 6.975], [20, 6.965], [25.5, 6.965], [26.5, 6.985], [30, 6.993],
    [35, 7.003], [40, 7.004], [42, 7.016], [44, 7.041], [46, 7.06], [48, 7.081], [50, 7.105], [52, 7.125], [54, 7.159],
    [56, 7.18], [58, 7.193], [60, 7.212], [62, 7.226], [64, 7.246], [66, 7.264], [68, 7.28], [69.6, 7.29]],
  // Her side where the round of her gunwale gives out, the top of her
  // hull's plating at the upper deck. Under it the round is painted steel
  // and not planked (see build/prepare-ise-hull.mjs), so it reads as her
  // side's tumblehome and not as a ledge along it.
  side: [[-9.2, 14.45], [10, 14.45], [14, 14.37], [18, 14.2], [22, 14.1], [26, 13.95], [30, 13.77], [34, 13.44], [38, 13.1],
    [41, 12.85], [44, 12.52], [47, 11.99], [49, 11.68], [52, 11.2], [55, 10.85], [58, 10.38], [60, 10.05], [62, 9.73],
    [64, 9.39], [66, 9.02], [68, 8.66], [69.6, 8.14]],
  // Inboard of the roof: the battery's inner wall, and forward of it her
  // forecastle deck's own edge, where the model draws its wall.
  inner: 8.25,
  // A lip along the deck's new edge, as the model draws along her
  // forecastle's edge forward of it, which it runs into at `z1`.
  lip: 0.1,
  // Forward of the inner wall's end abreast No.2, the battery's inboard side
  // (`wall`), at the model's forecastle edge there (`deck`). And the plate
  // the model draws as her side from there to her bow, with that lip on top
  // of it [z, x, y]: from `a` aft to `b` along its foot, then up to `c`, and
  // its top from `d` to `c`. It is drawn by ise.js forward of `z1` (aft of
  // that it stands inside the battery and in her deck), and taken off her
  // model (see build/prepare-ise-hull.mjs).
  fore: { wall: 8.35, deck: 8.2,
    plate: { a: [55.82, 8.39, 4.79], b: [71.13, 8.11, 4.88], c: [77.44, 8.0, 7.47], d: [55.82, 8.39, 7.28] } },
  // The rail round her deck's new edge, in from her side: its stanchions
  // and its two courses, which run on into the model's at `to` [z, x], its
  // first stanchion forward of the battery.
  rail: { in: 0.12, every: 1.6, h: [0.5, 1.0], post: 0.025, bar: 0.016, to: [70.49, 8.06] },
  // The model ends her forecastle deck abaft her battery on a slant, out
  // from her after deckhouse at `a` through `b` [z, x], with nothing under
  // its edge: a sheet over her upper deck with the hollow under it open. It
  // is closed down to her upper deck (`floor`, its top at `y`) as far as
  // `z0`, where the slant meets the battery's inner wall; forward of that the
  // battery's deck runs out to the slant and its side stands along it, until
  // the slant meets her side -- as her sister the Hyuga's does. Her two after
  // 14 cm a side, trained aft, fire out of ports in it. The model's ladder
  // down off that edge, its rail and its lip are taken off her (see
  // build/prepare-ise-hull.mjs).
  well: { a: [-10.39, 4.65], b: [0.73, 10.96], y: 6.975, floor: 4.7 },
};
/** Her deck's edge over the battery at z, x: her side, or abaft it the slant (`well`). */
export function edgeAt(z) {
  const W = CASEMATES.well;
  return Math.min(along(CASEMATES.side, z), W.a[1] + ((W.b[1] - W.a[1]) * (z - W.a[0])) / (W.b[0] - W.a[0]));
}
/** A [z, v] table read at z. */
export function along(t, z) {
  if (z <= t[0][0]) return t[0][1];
  for (let i = 1; i < t.length; i++) {
    if (z <= t[i][0]) { const [za, a] = t[i - 1], [zb, b] = t[i]; return a + ((b - a) * (z - za)) / (zb - za); }
  }
  return t[t.length - 1][1];
}
