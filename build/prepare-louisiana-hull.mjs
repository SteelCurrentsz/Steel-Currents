// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// USS Louisiana (BB-71), made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-louisiana-hull.mjs
//
// Writes client/js/render/louisianaHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Louisiana', id: 'louisiana', src: 'assets/models/USS-Louisiana-blender.glb',
  credit: 'USS Louisiana, made for Steel Currents', loa: 280.78, draught: 10.98, deckFallback: 6.0, deckFromAbove: true,
});
