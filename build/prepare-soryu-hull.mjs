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
  credit: 'IJN Soryu, made for Steel Currents', loa: 226.4, draught: 7.62, asMade: true, deckFallback: 7.5,
  carrier: { deck: 'Flight_Deck', minY: 11.5, profile: [[-117, 13.5], [107, 13.5]], tol: 0.02, island: { x0: -15.8, x1: -7.4, z0: 28.0, z1: 46.0, face: -8.95, snug: true } },
});
