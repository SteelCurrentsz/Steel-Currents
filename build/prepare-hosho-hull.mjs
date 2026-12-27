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
  carrier: { deck: 'Flight_Deck', minY: 9, profile: [[-91.2, 9.416], [-90.2, 9.615], [-86.191, 10.413], [-82.182, 11.052], [-79, 11.4], [-78.173, 11.462], [-74.164, 11.672], [-74, 11.68], [-72, 11.789], [-70.156, 11.85], [-70, 11.85], [-66.147, 11.85], [-66, 11.85], [91.2, 11.85]], tol: 0.02, island: { x0: 900, x1: 901, z0: 900, z1: 901, face: 900 } },
});
