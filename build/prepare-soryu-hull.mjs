// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// The Soryu, made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-soryu-hull.mjs
//
// Writes client/js/render/soryuHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Soryu', id: 'soryu', src: 'assets/models/IJN-Soryu-blender.glb',
  credit: 'IJN Soryu, made for Steel Currents', loa: 227.5, draught: 7.62, asMade: true, deckFallback: 7,
  carrier: { deck: 'Flight_Deck', minY: 10.8, profile: [[-112, 12.75], [112, 12.75]], tol: 0.02, island: { x0: -17.4, x1: -10.4, z0: 27.2, z1: 38.6, face: -10.8, snug: true } },
});
