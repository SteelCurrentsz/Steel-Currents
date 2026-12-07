// USS Montana (BB-67) drawn from the Iowa: her model (see
// build/prepare-montana-hull.mjs) lengthened and broadened to the Montana
// class's 921 ft 3 in by 121 ft 2 in, against the Iowa's 887 ft 3 in by
// 108 ft 2 in. Shared by her build and her datasheet, so that anything placed
// on the Iowa -- a gun's seat, a funnel's mouth, a catapult -- is placed on
// her where her model moved it.
//
//   * Her superstructure is the Iowa's as it stands, not broadened and not
//     lengthened (SUPER): everything up off her main deck from the front of
//     her bridge to abaft her after superstructure, guns and all.
//   * Broader: her hull and her main deck drawn out across by BROAD about her
//     centreline. What turns or is round -- her mountings and their tubs,
//     her barbettes -- keeps its shape and is carried out with the deck
//     under it: its middle goes to BROAD times as far out.
//   * Longer: she is parted square across at each of CUTS, the two ends of
//     her superstructure, where nothing of her but plain plating, deck and
//     rails runs through, and drawn out there by that many metres; everything
//     abaft each cut moved aft. Then centred again on her new length, so her
//     superstructure stands where the Iowa's does.
//
// Her guns' seats, worked out by her build, are in montanaSeats.js.

/** Her beam against the Iowa's. */
export const BROAD = 121.2 / 108.2;
/**
 * Where she is lengthened, [Iowa z, metres], aftmost last: at the front of
 * her bridge, where nothing but the 01 deckhouse's plain sides, deck and rails
 * runs across, and between her after superstructure and Turret III. Her
 * midsection, hull and main deck, is the longer by both; her superstructure
 * between them is the Iowa's.
 */
export const CUTS = [[27.45, 5.2], [-57.95, 5.2]];
/**
 * Her superstructure, the Iowa's breadth: what stands up off her main deck
 * (from `floor`, and above `deck`) from the after cut forward to Turret II
 * (her 01 deckhouse runs on from her bridge to Turret II's barbette, and the
 * forward cut draws out its plain plating, deck and rails in front of her
 * bridge; her bridge, funnels, masts and all abaft them are the Iowa's),
 * inside `beam` of her centreline and clear of her deck edge by `edge`. Her
 * main deck's plating, her side and what is at her deck edge are drawn out
 * round it.
 */
export const SUPER = { z: [-57.95, 50], floor: 3.9, deck: 4.9, beam: 15.7, edge: 0.6 };
/** How much longer she is than the Iowa. */
export const LONGER = CUTS.reduce((s, [, d]) => s + d, 0);
/** Her length over all, and the Iowa's. */
export const LOA = 270.4 + LONGER, IOWA_LOA = 270.4;

/** A length along the Iowa, abaft the middle of her, along her. */
export const montanaZ = (z) => CUTS.reduce((s, [c, d]) => (z < c ? s - d : s), z) + LONGER / 2;
/** Where something seated on the Iowa that far out stands on her. */
export const montanaX = (x) => x * BROAD;
