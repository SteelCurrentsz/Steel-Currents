// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// The Essex, made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-essex-hull.mjs
//
// Writes client/js/render/essexHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Essex', id: 'essex', src: 'assets/models/USS-Essex-blender.glb',
  credit: 'USS Essex, made for Steel Currents', loa: 266, draught: 8.66, asMade: true, deckFallback: 8.0,
  carrier: { deck: 'Flight_Deck', minY: 14.5, profile: [[-133, 16.72], [133, 16.72]], tol: 0.04, island: { x0: -20.5, x1: -8.2, z0: -19.0, z1: 37.4, face: -10.7, snug: true } },
});
