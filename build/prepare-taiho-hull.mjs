// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// The Taiho, made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-taiho-hull.mjs
//
// Writes client/js/render/taihoHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Taiho', id: 'taiho', src: 'assets/models/IJN-Taiho-blender.glb',
  credit: 'IJN Taiho, made for Steel Currents', loa: 260.6, draught: 9.59, asMade: true, deckFallback: 9,
  carrier: { deck: 'Flight_Deck', minY: 10.9, profile: [[-128.2, 11.1], [-120, 12.0], [-112, 12.95], [131.05, 12.95]], tol: 0.02, island: { x0: -24.5, x1: -11.6, z0: -7.2, z1: 48.0, face: -13.2, snug: true } },
});
