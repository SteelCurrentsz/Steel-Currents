// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// The Andrea Doria, made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-doria-hull.mjs
//
// Writes client/js/render/doriaHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Doria', id: 'doria', src: 'assets/models/RN-Andrea-Doria-blender.glb',
  credit: 'RN Andrea Doria, made for Steel Currents', loa: 186.9, draught: 9.4, deckFallback: 6.7, deckFromAbove: true,
});
