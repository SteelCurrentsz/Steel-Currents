// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// (Remodeled) HMS N3, made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-n3-hull.mjs
//
// Writes client/js/render/n3Hull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'N3', id: 'n3', src: 'assets/models/HMS-N3-blender.glb',
  credit: 'HMS N3, made for Steel Currents', loa: 249.9, draught: 10.06, deckFallback: 6.0, deckFromAbove: true, asMade: true,
});
