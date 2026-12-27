// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// The Midway, made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-midwaycv-hull.mjs
//
// Writes client/js/render/midwaycvHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Midway', id: 'midwaycv', src: 'assets/models/USS-Midway-blender.glb',
  credit: 'USS Midway, made for Steel Currents', loa: 295, draught: 10, asMade: true, deckFallback: 7.0,
  carrier: { deck: 'Flight_Deck', minY: 13.6, profile: [[-142, 15.6], [142, 15.6]], tol: 0.02, island: { x0: -21.4, x1: -13.4, z0: -34, z1: 48.8, face: -16.2, snug: true } },
});
