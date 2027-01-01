// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// IJN Ryujo, made for the game in Blender (build/ships/), cut for it: her flight deck's
// plates taken up and their outline kept, for carrier.js to lay her planking over, down the
// round of it at her stern, with her two lifts cut through.
//
//   node build/prepare-ryujo-hull.mjs
//
// Writes client/js/render/ryujoHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Ryujo', id: 'ryujo', src: 'assets/models/IJN-Ryujo-blender.glb',
  credit: 'IJN Ryujo, made for Steel Currents', loa: 179.9, draught: 7.08, asMade: true, deckFallback: 3.6,
  // Level for nearly all of her, then rounded down over her stern.
  carrier: { deck: 'Flight_Deck', minY: 12.8, profile: [[-91.00, 13.420], [-90.00, 13.420], [-89.50, 13.506], [-89.00, 13.593], [-88.50, 13.680], [-88.00, 13.763], [-87.50, 13.840], [-87.00, 13.912], [-86.50, 13.982], [-86.00, 14.048], [-85.50, 14.108], [-85.00, 14.160], [-84.50, 14.208], [-84.00, 14.254], [-83.50, 14.295], [-83.00, 14.328], [-82.50, 14.350], [-82.00, 14.365], [-81.50, 14.379], [-81.00, 14.390], [-80.50, 14.397], [-80.00, 14.400], [-79.50, 14.400], [-79.00, 14.400], [-60.00, 14.400], [71.00, 14.400]], tol: 0.02, island: { x0: 900, x1: 901, z0: 900, z1: 901, face: 900 } },
});
