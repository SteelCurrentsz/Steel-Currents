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
//   * Longer: she is parted square across at CUTS, between her after
//     superstructure and Turret III, where nothing of her but plain plating,
//     deck and rails runs through, and drawn out there; everything abaft it
//     moved aft. Her bow, forward turrets and superstructure keep the Iowa's
//     places from her stem. Then centred again on her new length.
//
// Her guns' seats, worked out by her build, are in montanaSeats.js.

/** Her beam against the Iowa's. */
export const BROAD = 121.2 / 108.2;
/**
 * Where she is lengthened, [Iowa z, metres], aftmost last: between her after
 * superstructure and Turret III, all 10.4 m, so her superstructure stands
 * where the Iowa's does, as far from her stem and from Turret II. (Cutting
 * also at the front of her bridge, 27.45, put it 5.2 m further aft.)
 */
export const CUTS = [[-57.95, 10.4]];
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
/**
 * Her after group, moved aft by `d` on her new length (beyond what CUTS does):
 * Turret III and all that stands on her quarterdeck abaft it, the Oerlikons'
 * screen and the hatches abaft that -- whatever lies wholly within `z` along the
 * Iowa and `x` of her centreline, up off her keel past `floor`, no more than
 * 20 m long or across -- each as far
 * from the others as on the Iowa. Turret III becomes her No.4, and the deck
 * it leaves is No.3's, raised on the barbette in BARBETTE3 to fire over it.
 */
export const SHIFT = { z: [-105, -58], x: 11, floor: 3.5, d: 12.05 };
/**
 * Her No.3, Turret II drawn again, trained astern, on a barbette drawn as his
 * (his pivot at `from` along the Iowa): plated `r` across its radius from her
 * deck up to `wall` over it, a collar `r2` across up to `top` over it (his
 * gunhouse's floor, 7.52 m on the Iowa over her deck at 4.26), all
 * raised `rise` over his so that her No.3's barrels clear her No.4's roof, its
 * rangefinder's ears and the box on it as his clear Turret I's (her No.4's
 * quad Bofors and the two posts by it, which stood in their way, are taken
 * off: `bofors`, the Iowa's
 * metres). At `z` along her: as far from No.4 as Turret II from Turret I
 * (22.45 m), and as far from her after superstructure as Turret III stood on
 * the Iowa.
 */
export const BARBETTE3 = {
  z: -61.3, from: 38.0, r: 6.3, r2: 6.6, wall: 2.1, top: 3.26, rise: 2.0,
  bofors: [
    { x: [-3.5, 3.5], y: [8.65, 13.5], z: [-63.7, -55.0] },
    // and their brackets on the roof's after edge
    { x: [-4.7, 4.7], y: [8.55, 13.5], z: [-57.6, -55.0] },
  ],
};
/** How much longer she is than the Iowa. */
export const LONGER = CUTS.reduce((s, [, d]) => s + d, 0);
/** Her length over all, and the Iowa's. */
export const LOA = 270.4 + LONGER, IOWA_LOA = 270.4;

/** A length along the Iowa, abaft the middle of her, along her. */
export const montanaZ = (z) => CUTS.reduce((s, [c, d]) => (z < c ? s - d : s), z) + LONGER / 2;
/** Where a mounting seated that far along the Iowa stands along her: her after group moved aft. */
export const montanaMount = (z) => montanaZ(z) - (z >= SHIFT.z[0] && z <= SHIFT.z[1] ? SHIFT.d : 0);
/** Where something seated on the Iowa that far out stands on her. */
export const montanaX = (x) => x * BROAD;
