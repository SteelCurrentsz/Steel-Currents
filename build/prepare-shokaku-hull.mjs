// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// The Shokaku, made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-shokaku-hull.mjs
//
// Writes client/js/render/shokakuHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Shokaku', id: 'shokaku', src: 'assets/models/IJN-Shokaku-blender.glb',
  credit: 'IJN Shokaku, made for Steel Currents', loa: 257.5, draught: 9.5, asMade: true, deckFallback: 9,
  carrier: { deck: 'Flight_Deck', minY: 12.8, profile: [[-119, 14.773], [119, 14.773]], tol: 0.02, island: { x0: -21.0, x1: -11.0, z0: 24.0, z1: 54.0, face: -11.4, snug: true } },
});
