// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// The Cleveland, made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-cleveland-hull.mjs
//
// Writes client/js/render/clevelandHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Cleveland', id: 'cleveland', src: 'assets/models/USS-Cleveland-blender.glb',
  credit: 'USS Cleveland, made for Steel Currents', loa: 186.2, draught: 7.3, deckFallback: 5.5,
});
