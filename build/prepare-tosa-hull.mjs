// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// The Tosa, made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-tosa-hull.mjs
//
// Writes client/js/render/tosaHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Tosa', id: 'tosa', src: 'assets/models/IJN-Tosa-blender.glb',
  credit: 'IJN Tosa, made for Steel Currents', loa: 234.1, draught: 9.4, deckFallback: 6.4, deckFromAbove: true,
});
