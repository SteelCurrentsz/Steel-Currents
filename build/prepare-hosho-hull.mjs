// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// The Hosho, made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-hosho-hull.mjs
//
// Writes client/js/render/hoshoHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Hosho', id: 'hosho', src: 'assets/models/IJN-Hosho-blender.glb',
  credit: 'IJN Hosho, made for Steel Currents', loa: 180.8, draught: 6.17, asMade: true, deckFallback: 7.5,
  // Level for nearly all of her, then down a long slope over her stern.
  carrier: { deck: 'Flight_Deck', minY: 9, profile: [[-91.20, 9.550], [-90.40, 9.550], [-90.00, 9.670], [-88.00, 9.985], [-86.00, 10.299], [-84.00, 10.614], [-82.00, 10.928], [-80.00, 11.243], [-79.00, 11.400], [-78.00, 11.456], [-77.00, 11.512], [-76.00, 11.568], [-75.00, 11.624], [-74.00, 11.680], [-73.00, 11.723], [-72.00, 11.765], [-71.00, 11.807], [-70.00, 11.850], [-69.00, 11.850], [-60.00, 11.850], [91.20, 11.850]], tol: 0.02, island: { x0: 900, x1: 901, z0: 900, z1: 901, face: 900 } },
});
