// USS Montana (BB-67) drawn from the Iowa: her model (see
// build/prepare-montana-hull.mjs) lengthened and broadened to the Montana
// class's 921 ft 3 in by 121 ft 2 in, against the Iowa's 887 ft 3 in by
// 108 ft 2 in. Shared by her build and her datasheet, so that anything placed
// on the Iowa -- a gun's seat, a funnel's mouth, a catapult -- is placed on
// her where her model moved it.
//
//   * Broader: her hull and her decks drawn out across by BROAD about her
//     centreline. What turns or is round -- her mountings and their tubs,
//     her barbettes -- keeps its shape and is carried out with the deck
//     under it: its middle goes to BROAD times as far out.
//   * Longer: she is parted square across at each of CUTS, where nothing of
//     her but plain plating, deck and rails runs through, and drawn out there
//     by that many metres, the faces across the cut drawn long; everything
//     abaft each cut moved aft. Then centred again on her new length.

/** Her beam against the Iowa's. */
export const BROAD = 121.2 / 108.2;
/**
 * Where she is lengthened, [Iowa z, metres], aftmost last: all of it
 * amidships, between her two funnels just forward of the after one, the one
 * station there that only plain plating, deck, deck-edge runs and the plates
 * under her midships 5"/38s (moved whole with their guns) cross.
 */
export const CUTS = [[-8.8, 10.4]];
/** How much longer she is than the Iowa. */
export const LONGER = CUTS.reduce((s, [, d]) => s + d, 0);
/** Her length over all, and the Iowa's. */
export const LOA = 270.4 + LONGER, IOWA_LOA = 270.4;

/** A length along the Iowa, abaft the middle of her, along her. */
export const montanaZ = (z) => CUTS.reduce((s, [c, d]) => (z < c ? s - d : s), z) + LONGER / 2;
/** Where something seated on the Iowa that far out stands on her. */
export const montanaX = (x) => x * BROAD;
