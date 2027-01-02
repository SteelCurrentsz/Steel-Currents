// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// The Conde, made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-conde-hull.mjs
//
// Writes client/js/render/condeHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Condé', id: 'conde', src: 'assets/models/Conde-blender.glb',
  credit: 'Condé, made for Steel Currents', loa: 228.0, draught: 7.45, deckFallback: 5.2, deckFromAbove: true,
});
