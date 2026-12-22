// USS Iowa off the owner's model of her sister -- "USS Missouri (World of
// Warships)" by KojfDiscord (https://skfb.ly/ptpCu), under Creative Commons
// Attribution 4.0, credited on the game's Credits screen; the four Iowas were
// built to the one set of drawings, and the owner sails this model as the
// name ship -- through build/kriss-hull.mjs: her hull, her two tower masts,
// her funnels and her masts as one mesh, and every mounting of hers that
// trains cut free of her, each as the model drew it: her three triple
// 16-inch, her ten twin 5"/38 in their Mk 28 gunhouses, her quadruple Bofors
// and her Oerlikons; and her four screws.
//
// Remastered (December 2026):
//   * her model at very nearly its full detail -- thinned no further than a
//     few centimetres, so her rails, ladders and tub edges stand -- where
//     before it was thinned to a third, and her mountings undecimated;
//   * nothing of the model's that is not hers: none of its pictures (its
//     hull number and its sister's name among them) are used, and the one
//     sheet laid on as a decal, on Turret I's roof, is taken off;
//   * her gratings, her radar's mesh and her nets cut-out cards, not plates;
//   * each turret turned on the middle of its barbette, its barrels cut
//     free to elevate (the model's own barrels), and her 5"/38s the
//     same, where before each was one solid piece trained about the middle
//     of its foot;
//   * painted in a dazzle in the Tillman's colours (iowa-camo.mjs), every
//     edge of it cut sharp through her faces.
//
// The model draws every one of her secondaries and light guns as a piece of
// its own, so each kind is found by its pieces; her turrets are drawn in a
// great many small pieces among her decks, so each is found by a box round
// it, the superfiring turret's box leaving out the roof of the one under it.
//
//   npm i --no-save meshoptimizer@0.22 sharp     (see build/sculpt-source.mjs)
//   node build/prepare-iowa-hull.mjs
import { prepare } from './kriss-hull.mjs';
import { sealBottom } from './seal-bottom.mjs';
import { iowaConfig } from './iowa-config.mjs';

// Her 5"/38s turn on the middle of their rings in her hull (the ring
// survey, build/turn-audit.html), not the middle of their feet, which is
// abaft it: seated there they swung off their rings when trained.
await prepare({ ...iowaConfig(),
  // Her model's hull is drawn in sections whose bottoms don't meet: under her
  // waterline one faired skin, laced to her side and her ends (seal-bottom.mjs),
  // held through the thinning point for point.
  reshape: (model) => sealBottom(model, { aft: -75, fore: 100 }), pinUnder: true, weldHalves: true, stationSeal: true, edgeSeal: { y: [-12, 2.6] }, hullTris: 165000,
  pivots: { sec: [[8.67, 8.38], [-8.56, 8.37], [13.23, -0.42], [-13.18, -0.46], [-8.94, -8.89], [9.05, -8.89], [-13.35, -24.88], [13.4, -24.91], [9.39, -33.97], [-9.38, -33.98]] } });
