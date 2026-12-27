// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// The Hornet, made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-hornet-hull.mjs
//
// Writes client/js/render/hornetHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Hornet', id: 'hornet', src: 'assets/models/USS-Hornet-blender.glb',
  credit: 'USS Hornet, made for Steel Currents', loa: 251.4, draught: 8.35, asMade: true, deckFallback: 7.65,
  carrier: { deck: 'Flight_Deck', minY: 14, profile: [[-130, 16.125], [130, 16.125]], tol: 0.02, island: { x0: -20, x1: -6.6, z0: -24.6, z1: 50.3, face: -8.9, snug: true } },
});
