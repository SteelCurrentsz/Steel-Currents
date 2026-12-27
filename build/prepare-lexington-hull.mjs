// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// The Lexington, made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-lexington-hull.mjs
//
// Writes client/js/render/lexingtonHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Lexington', id: 'lexington', src: 'assets/models/USS-Lexington-blender.glb',
  credit: 'USS Lexington, made for Steel Currents', loa: 270.66, draught: 9.3, asMade: true, deckFallback: 8.0,
  carrier: { deck: 'Flight_Deck', minY: 14.5, profile: [[-133, 16.73], [135, 16.73]], tol: 0.02, island: { x0: -21, x1: -8.2, z0: -33, z1: 65, face: -10.8, snug: true } },
});
