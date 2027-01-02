// Algérie (Remodeled)
// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// The Algérie, made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-algerie-hull.mjs
//
// Writes client/js/render/algerieHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Algerie', id: 'algerie', src: 'assets/models/Algerie-blender.glb',
  credit: 'Algérie, made for Steel Currents', loa: 186.2, draught: 7.1, deckFallback: 5.5, deckFromAbove: true,
});
